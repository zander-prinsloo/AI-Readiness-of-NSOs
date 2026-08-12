"""Assemble reference-guide Markdown chunks in manifest order.

Created: 2026-08-11
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

from validate_reference_guide import ValidationResult, validate_source_package


SEPARATOR = b"\n\n"


class AssemblyValidationError(ValueError):
    """Raised when an assembled document does not match its source package."""


def _reject_symlinked_path(path: Path) -> None:
    """Reject a path or existing parent that could redirect a derived write."""
    absolute_path = path.absolute()
    for candidate in (absolute_path, *absolute_path.parents):
        try:
            if candidate.is_symlink():
                raise AssemblyValidationError(f"Derived output path contains a symlink: {candidate}")
        except OSError as error:
            raise AssemblyValidationError(f"Could not inspect derived output path: {candidate}") from error


def _atomic_write(path: Path, content: bytes) -> None:
    """Write derived bytes without following a pre-existing output symlink."""
    path.parent.mkdir(parents=True, exist_ok=True)
    _reject_symlinked_path(path)
    temporary_path: str | None = None
    try:
        file_descriptor, temporary_path = tempfile.mkstemp(
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
        )
        with os.fdopen(file_descriptor, "wb") as temporary_file:
            temporary_file.write(content)
        os.replace(temporary_path, path)
        temporary_path = None
    except OSError as error:
        raise AssemblyValidationError(f"Could not write derived output: {path}") from error
    finally:
        if temporary_path is not None:
            try:
                os.unlink(temporary_path)
            except FileNotFoundError:
                pass


@dataclass(frozen=True)
class AssemblyResult:
    """Summary of a deterministic assembly operation."""

    version: str
    ordered_paths: tuple[str, ...]
    assembled_sha256: str


def _read_chunk_bytes(source_dir: Path, validation: ValidationResult) -> list[tuple[str, bytes]]:
    chunks: list[tuple[str, bytes]] = []
    for relative_path in validation.manifest_paths:
        chunk_path = source_dir / relative_path
        try:
            chunks.append((relative_path, chunk_path.read_bytes()))
        except OSError as error:
            raise AssemblyValidationError(f"Could not read source chunk: {relative_path}") from error
    return chunks


def _assembled_bytes(source_dir: Path, validation: ValidationResult) -> tuple[bytes, list[tuple[str, bytes]]]:
    chunks = _read_chunk_bytes(source_dir, validation)
    return SEPARATOR.join(content for _, content in chunks), chunks


def assemble_source_package(
    source_dir: Path,
    version_file: Path,
    output_file: Path,
    metadata_file: Path,
) -> AssemblyResult:
    """Validate and assemble a source package without rewriting chunk bytes."""
    source_dir = Path(source_dir)
    output_file = Path(output_file)
    metadata_file = Path(metadata_file)
    validation = validate_source_package(source_dir, version_file)
    assembled, chunks = _assembled_bytes(source_dir, validation)
    assembled_sha256 = hashlib.sha256(assembled).hexdigest()

    _atomic_write(output_file, assembled)
    metadata = {
        "assembled_sha256": assembled_sha256,
        "chunks": [
            {
                "bytes": len(content),
                "path": relative_path,
                "sha256": hashlib.sha256(content).hexdigest(),
            }
            for relative_path, content in chunks
        ],
        "separator": "\\n\\n",
        "total_chunks": validation.total_chunks,
        "version": validation.version,
    }
    _atomic_write(metadata_file, (json.dumps(metadata, indent=2, sort_keys=True) + "\n").encode())
    return AssemblyResult(
        version=validation.version,
        ordered_paths=validation.manifest_paths,
        assembled_sha256=assembled_sha256,
    )


def verify_assembled_source(source_dir: Path, version_file: Path, assembled_file: Path) -> None:
    """Raise when an assembled file differs from the current source package."""
    source_dir = Path(source_dir)
    assembled_file = Path(assembled_file)
    validation = validate_source_package(source_dir, version_file)
    expected, _ = _assembled_bytes(source_dir, validation)
    try:
        observed = assembled_file.read_bytes()
    except OSError as error:
        raise AssemblyValidationError(f"Could not read assembled file: {assembled_file}") from error
    if observed != expected:
        raise AssemblyValidationError(
            f"assembled file does not match the current source package: {assembled_file}"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("version_file", type=Path)
    parser.add_argument("output_file", type=Path)
    parser.add_argument("metadata_file", type=Path)
    arguments = parser.parse_args()
    try:
        result = assemble_source_package(
            arguments.source_dir,
            arguments.version_file,
            arguments.output_file,
            arguments.metadata_file,
        )
    except (AssemblyValidationError, ValueError) as error:
        sys.stderr.write(f"assembly failed: {error}\n")
        return 1
    sys.stdout.write(
        f"assembled {result.version}: {len(result.ordered_paths)} chunks "
        f"sha256={result.assembled_sha256}\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
