"""Verify rendered reference-guide outputs and persist their checksums.

Created: 2026-08-11
"""

from __future__ import annotations

import argparse
import html
import hashlib
import json
import os
import re
import sys
import tempfile
import zipfile
import zlib
from dataclasses import dataclass
from pathlib import Path
from xml.etree import ElementTree

from assemble_reference_guide import verify_assembled_source
from validate_reference_guide import validate_source_package


REVIEW_MARKER = "has not yet been reviewed by experts"
MAX_DOCX_XML_BYTES = 64 * 1024 * 1024
MAX_DOCX_COMPRESSION_RATIO = 1_000
MAX_PDF_BYTES = 256 * 1024 * 1024
MAX_PDF_STREAM_BYTES = 32 * 1024 * 1024
MAX_PDF_EXPANDED_STREAM_BYTES = 128 * 1024 * 1024


class OutputValidationError(ValueError):
    """Raised when a rendered reference-guide output is missing or invalid."""


@dataclass(frozen=True)
class OutputVerificationResult:
    """Summary of verified rendered outputs."""

    version: str
    docx_sha256: str
    pdf_sha256: str
    pdf_pages: int
    titles: tuple[str, ...]


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    try:
        with path.open("rb") as source_file:
            for chunk in iter(lambda: source_file.read(1024 * 1024), b""):
                digest.update(chunk)
    except OSError as error:
        raise OutputValidationError(f"Could not hash output: {path}") from error
    return digest.hexdigest()


def _read_docx_member(archive: zipfile.ZipFile, member_name: str) -> bytes:
    try:
        member_info = archive.getinfo(member_name)
    except KeyError as error:
        raise OutputValidationError(f"DOCX is missing {member_name}") from error
    if member_info.file_size > MAX_DOCX_XML_BYTES:
        raise OutputValidationError(f"DOCX member is too large: {member_name}")
    if member_info.compress_size and member_info.file_size / member_info.compress_size > MAX_DOCX_COMPRESSION_RATIO:
        raise OutputValidationError(f"DOCX member has an unsafe compression ratio: {member_name}")
    try:
        with archive.open(member_info) as member:
            content = member.read(MAX_DOCX_XML_BYTES + 1)
    except OSError as error:
        raise OutputValidationError(f"Could not read DOCX member: {member_name}") from error
    if len(content) > MAX_DOCX_XML_BYTES:
        raise OutputValidationError(f"DOCX member expanded beyond the limit: {member_name}")
    return content


def _docx_text(path: Path) -> str:
    try:
        with zipfile.ZipFile(path) as archive:
            document_xml = _read_docx_member(archive, "word/document.xml")
        root = ElementTree.fromstring(document_xml)
    except (OSError, KeyError, zipfile.BadZipFile, ElementTree.ParseError) as error:
        raise OutputValidationError(f"Could not read DOCX document: {path}") from error
    return " ".join(element.text or "" for element in root.iter() if element.tag.endswith("}t"))


def _docx_structure(path: Path) -> tuple[int, bool]:
    try:
        with zipfile.ZipFile(path) as archive:
            document_xml = _read_docx_member(archive, "word/document.xml")
    except (OSError, KeyError, zipfile.BadZipFile) as error:
        raise OutputValidationError(f"Could not inspect DOCX structure: {path}") from error
    return document_xml.count(b"<w:p"), b"<w:tbl" in document_xml


def _ordered_titles(source_dir: Path) -> tuple[str, ...]:
    manifest = json.loads((Path(source_dir) / "reference-guide-manifest.json").read_text(encoding="utf-8"))
    titles: list[str] = []
    for chunk in manifest["chunks"]:
        source_text = (Path(source_dir) / chunk["path"]).read_text(encoding="utf-8")
        heading = next(
            (line.lstrip("#").strip() for line in source_text.splitlines() if line.startswith("#")),
            chunk["title"],
        )
        section_match = re.fullmatch(r"Section (\d+): (.+)", heading)
        if section_match:
            heading = f"{section_match.group(1)} {section_match.group(2)}"
        titles.append(heading)
    return tuple(titles)


def _normalised_tokens(text: str) -> list[str]:
    text = html.unescape(text)
    text = re.sub(r"!\[([^]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.replace("|", " ")
    text = text.replace("’", "'").replace("“", '"').replace("”", '"')
    return re.findall(r"[^\W_]+", text.casefold())


def _source_text_fragments(assembled_file: Path) -> tuple[tuple[str, ...], ...]:
    try:
        source_lines = assembled_file.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeDecodeError) as error:
        raise OutputValidationError(f"Could not read assembled source text: {assembled_file}") from error
    fragments: list[tuple[str, ...]] = []
    in_front_matter = False
    for line in source_lines:
        stripped_line = line.strip()
        if stripped_line == "---":
            in_front_matter = not in_front_matter
            continue
        if in_front_matter:
            continue
        if not stripped_line or stripped_line.startswith("```"):
            continue
        if re.fullmatch(r"[-|: ]+", stripped_line):
            continue
        stripped_line = re.sub(r"\$[^$]*\$", " ", stripped_line)
        stripped_line = re.sub(r"^\d+[.)]\s+", "", stripped_line)
        fragment = tuple(_normalised_tokens(stripped_line.lstrip("#> -*+")))
        if len(fragment) >= 3:
            fragments.append(fragment)
    return tuple(fragments)


def _contains_token_sequence(document_tokens: list[str], expected_tokens: tuple[str, ...]) -> bool:
    width = len(expected_tokens)
    if any(document_tokens[index : index + width] == list(expected_tokens) for index in range(len(document_tokens) - width + 1)):
        return True
    for start_index, token in enumerate(document_tokens):
        if token != expected_tokens[0]:
            continue
        document_index = start_index
        for expected_token in expected_tokens[1:]:
            next_indexes = [
                index
                for index in range(document_index + 1, min(document_index + 17, len(document_tokens)))
                if document_tokens[index] == expected_token
            ]
            if not next_indexes:
                break
            document_index = next_indexes[0]
        else:
            return True
    return False


def _check_source_content(document_text: str, assembled_file: Path) -> None:
    document_tokens = _normalised_tokens(document_text)
    for fragment in _source_text_fragments(assembled_file):
        if not _contains_token_sequence(document_tokens, fragment):
            preview = " ".join(fragment[:8])
            raise OutputValidationError(f"DOCX is missing source content: {preview}")


def _check_ordered_text(document_text: str, titles: tuple[str, ...]) -> None:
    position = 0
    for title in titles:
        title_position = document_text.find(title, position)
        if title_position == -1:
            raise OutputValidationError(f"DOCX is missing or reorders section title: {title}")
        position = title_position + len(title)
    annex_title = next((title for title in titles if title.casefold().startswith("annex 6")), None)
    if annex_title is None:
        raise OutputValidationError("Manifest is missing the Annex 6 section")
    annex_start = document_text.rfind(annex_title)
    next_title_positions = [document_text.find(title, annex_start + len(annex_title)) for title in titles]
    next_title_positions = [position for position in next_title_positions if position != -1]
    annex_end = min(next_title_positions, default=len(document_text))
    if REVIEW_MARKER not in document_text[annex_start:annex_end]:
        raise OutputValidationError("DOCX is missing the Annex 6 review-status marker")


def _check_docx_structure(source_dir: Path, docx_file: Path, title_count: int) -> None:
    paragraph_count, has_table = _docx_structure(docx_file)
    if paragraph_count < title_count:
        raise OutputValidationError("DOCX has fewer paragraphs than manifest sections")
    source_has_table = any(
        line.lstrip().startswith("|")
        for source_file in Path(source_dir).rglob("*.md")
        for line in source_file.read_text(encoding="utf-8").splitlines()
    )
    if source_has_table and not has_table:
        raise OutputValidationError("DOCX is missing tables present in Markdown source")


def _decompress_pdf_stream(stream: bytes) -> bytes:
    if len(stream) > MAX_PDF_STREAM_BYTES:
        raise OutputValidationError("PDF content stream is too large")
    decompressor = zlib.decompressobj()
    try:
        content = decompressor.decompress(stream, MAX_PDF_EXPANDED_STREAM_BYTES + 1)
        if len(content) > MAX_PDF_EXPANDED_STREAM_BYTES:
            raise OutputValidationError("PDF content stream expands beyond the limit")
        content += decompressor.flush(MAX_PDF_EXPANDED_STREAM_BYTES - len(content))
    except zlib.error as error:
        raise OutputValidationError("PDF FlateDecode stream is invalid") from error
    if len(content) > MAX_PDF_EXPANDED_STREAM_BYTES or not decompressor.eof:
        raise OutputValidationError("PDF content stream expands beyond the limit")
    return content


def _pdf_page_count(pdf_bytes: bytes) -> int:
    if len(pdf_bytes) > MAX_PDF_BYTES:
        raise OutputValidationError("PDF is larger than the verification limit")
    if not pdf_bytes.startswith(b"%PDF-") or b"%%EOF" not in pdf_bytes[-128:]:
        raise OutputValidationError("PDF signature or EOF marker is invalid")
    if b"xref" not in pdf_bytes and not re.search(rb"/Type\s*/XRef\b", pdf_bytes):
        raise OutputValidationError("PDF cross-reference or trailer is missing")
    objects = {
        int(match.group(1)): match.group(2)
        for match in re.finditer(rb"(\d+)\s+0\s+obj\s*(.*?)\s*endobj", pdf_bytes, re.S)
    }
    for object_stream in tuple(objects.values()):
        object_stream_match = re.search(
            rb"<<(.*?)>>\s*stream\r?\n(.*?)\r?\nendstream",
            object_stream,
            re.S,
        )
        if not object_stream_match or not re.search(rb"/Type\s*/ObjStm\b", object_stream_match.group(1)):
            continue
        stream_dictionary, stream = object_stream_match.groups()
        decoded_stream = _decompress_pdf_stream(stream) if b"/FlateDecode" in stream_dictionary else stream
        object_count_match = re.search(rb"/N\s+(\d+)", stream_dictionary)
        first_offset_match = re.search(rb"/First\s+(\d+)", stream_dictionary)
        if object_count_match is None or first_offset_match is None:
            raise OutputValidationError("PDF object stream metadata is invalid")
        object_count = int(object_count_match.group(1))
        first_offset = int(first_offset_match.group(1))
        header_values = decoded_stream[:first_offset].split()
        if len(header_values) < object_count * 2:
            raise OutputValidationError("PDF object stream header is truncated")
        object_entries = [
            (int(header_values[index]), int(header_values[index + 1]))
            for index in range(0, object_count * 2, 2)
        ]
        for index, (object_number, object_offset) in enumerate(object_entries):
            end_offset = object_entries[index + 1][1] if index + 1 < len(object_entries) else len(decoded_stream) - first_offset
            objects[object_number] = decoded_stream[first_offset + object_offset : first_offset + end_offset]
    trailer_match = re.search(rb"trailer\s*<<(.*?)>>", pdf_bytes, re.S)
    root_match = trailer_match and re.search(rb"/Root\s+(\d+)\s+0\s+R", trailer_match.group(1))
    if root_match is None:
        xref_object = next(
            (content for content in objects.values() if re.search(rb"/Type\s*/XRef\b", content)),
            b"",
        )
        root_match = re.search(rb"/Root\s+(\d+)\s+0\s+R", xref_object)
    if root_match is None:
        raise OutputValidationError("PDF trailer has no catalog root")
    catalog = objects.get(int(root_match.group(1)), b"")
    pages_match = re.search(rb"/Pages\s+(\d+)\s+0\s+R", catalog)
    if not re.search(rb"/Type\s*/Catalog\b", catalog) or pages_match is None:
        raise OutputValidationError("PDF catalog or page tree is invalid")
    pages_root = objects.get(int(pages_match.group(1)), b"")
    if not re.search(rb"/Type\s*/Pages\b", pages_root) or b"/Kids" not in pages_root:
        raise OutputValidationError("PDF page tree is invalid")
    page_count = sum(1 for content in objects.values() if re.search(rb"/Type\s*/Page\b", content))
    stream_count = 0
    text_stream_count = 0
    for content in objects.values():
        for stream_match in re.finditer(rb"<<(.*?)>>\s*stream\r?\n(.*?)\r?\nendstream", content, re.S):
            stream_count += 1
            stream_dictionary, stream = stream_match.groups()
            decoded_stream = _decompress_pdf_stream(stream) if b"/FlateDecode" in stream_dictionary else stream
            if re.search(rb"\bBT\b.*?\bET\b", decoded_stream, re.S):
                text_stream_count += 1
    if page_count < 1 or stream_count < 1 or text_stream_count < 1:
        raise OutputValidationError("PDF has no page or content stream")
    return page_count


def _atomic_write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    for candidate in (path, *path.absolute().parents):
        if candidate.is_symlink():
            raise OutputValidationError(f"Output metadata path contains a symlink: {candidate}")
    temporary_path: str | None = None
    try:
        file_descriptor, temporary_path = tempfile.mkstemp(dir=path.parent, prefix=f".{path.name}.", suffix=".tmp")
        with os.fdopen(file_descriptor, "w", encoding="utf-8") as temporary_file:
            temporary_file.write(text)
        os.replace(temporary_path, path)
        temporary_path = None
    except OSError as error:
        raise OutputValidationError(f"Could not write output metadata: {path}") from error
    finally:
        if temporary_path is not None:
            try:
                os.unlink(temporary_path)
            except FileNotFoundError:
                pass


def _check_existing_metadata(
    metadata_file: Path,
    expected: dict[str, object],
    require_metadata: bool,
) -> None:
    if not metadata_file.is_file():
        if require_metadata:
            raise OutputValidationError(f"Missing output verification metadata: {metadata_file}")
        return
    try:
        observed = json.loads(metadata_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise OutputValidationError(f"Could not parse output metadata: {metadata_file}") from error
    for key in (
        "version",
        "assembled_sha256",
        "docx_sha256",
        "pdf_sha256",
        "pdf_pages",
        "titles",
    ):
        if observed.get(key) != expected[key]:
            raise OutputValidationError(f"Output checksum or version mismatch for {key}")


def verify_outputs(
    source_dir: Path,
    version_file: Path,
    assembled_file: Path,
    docx_file: Path,
    pdf_file: Path,
    metadata_file: Path,
    require_metadata: bool = True,
) -> OutputVerificationResult:
    """Verify source integrity, DOCX content, PDF structure, freshness, and hashes."""
    source_dir = Path(source_dir)
    assembled_file = Path(assembled_file)
    docx_file = Path(docx_file)
    pdf_file = Path(pdf_file)
    metadata_file = Path(metadata_file)
    validation = validate_source_package(source_dir, version_file)
    verify_assembled_source(source_dir, version_file, assembled_file)

    for output_file, label in ((docx_file, "DOCX"), (pdf_file, "PDF")):
        if not output_file.is_file() or output_file.stat().st_size == 0:
            raise OutputValidationError(f"{label} output is missing or empty: {output_file}")
        if output_file.stat().st_mtime_ns < assembled_file.stat().st_mtime_ns:
            raise OutputValidationError(f"{label} output is stale relative to assembled source")

    titles = _ordered_titles(source_dir)
    expected = {
        "assembled_sha256": _sha256(assembled_file),
        "docx_sha256": _sha256(docx_file),
        "pdf_pages": _pdf_page_count(pdf_file.read_bytes()),
        "pdf_sha256": _sha256(pdf_file),
        "titles": list(titles),
        "version": validation.version,
    }
    _check_existing_metadata(metadata_file, expected, require_metadata=require_metadata)
    document_text = _docx_text(docx_file)
    _check_ordered_text(document_text, titles)
    _check_source_content(document_text, assembled_file)
    _check_docx_structure(source_dir, docx_file, len(titles))
    pdf_pages = int(expected["pdf_pages"])
    _atomic_write_text(metadata_file, json.dumps(expected, indent=2, sort_keys=True) + "\n")
    return OutputVerificationResult(
        version=validation.version,
        docx_sha256=str(expected["docx_sha256"]),
        pdf_sha256=str(expected["pdf_sha256"]),
        pdf_pages=pdf_pages,
        titles=titles,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("version_file", type=Path)
    parser.add_argument("assembled_file", type=Path)
    parser.add_argument("docx_file", type=Path)
    parser.add_argument("pdf_file", type=Path)
    parser.add_argument("metadata_file", type=Path)
    parser.add_argument(
        "--allow-missing-metadata",
        action="store_true",
        help="Allow a fresh render to create verification metadata",
    )
    arguments = parser.parse_args()
    try:
        result = verify_outputs(
            arguments.source_dir,
            arguments.version_file,
            arguments.assembled_file,
            arguments.docx_file,
            arguments.pdf_file,
            arguments.metadata_file,
            require_metadata=not arguments.allow_missing_metadata,
        )
    except (OutputValidationError, ValueError) as error:
        sys.stderr.write(f"output verification failed: {error}\n")
        return 1
    sys.stdout.write(
        f"verified {result.version}: DOCX sha256={result.docx_sha256} "
        f"PDF sha256={result.pdf_sha256} pages={result.pdf_pages}\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
