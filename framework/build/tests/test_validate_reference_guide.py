"""Tests for the reference-guide manifest contract.

Created: 2026-08-11
"""

import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1]))

from validate_reference_guide import ManifestValidationError, validate_source_package


def write_package(tmp_path: Path, *, chunks: list[dict] | None = None) -> tuple[Path, Path]:
    source_dir = tmp_path / "source"
    source_dir.mkdir()
    chunks = chunks or [
        {
            "zone": "context",
            "filename": "00-first.md",
            "path": "context/00-first.md",
            "title": "First",
            "source_start_line": 1,
        },
        {
            "zone": "context",
            "filename": "01-second.md",
            "path": "context/01-second.md",
            "title": "Second",
            "source_start_line": 2,
        },
    ]
    zones = {zone: sum(chunk["zone"] == zone for chunk in chunks) for zone in ("context", "dimensions", "appendices")}
    manifest = {"total_chunks": len(chunks), "zones": zones, "chunks": chunks}
    (source_dir / "reference-guide-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    for chunk in chunks:
        chunk_path = source_dir / chunk["path"]
        chunk_path.parent.mkdir(parents=True, exist_ok=True)
        chunk_path.write_text(f"# {chunk['title']}\n", encoding="utf-8")
    version_file = tmp_path / "VERSION.yaml"
    version_file.write_text("version: v0.1.0\n", encoding="utf-8")
    return source_dir, version_file


def test_valid_source_package_passes(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)

    result = validate_source_package(source_dir, version_file, release_tag="framework-v0.1.0")

    assert result.total_chunks == 2
    assert result.zone_counts == {"context": 2, "dimensions": 0, "appendices": 0}


def test_missing_manifest_file_fails(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    (source_dir / "reference-guide-manifest.json").unlink()

    with pytest.raises(ManifestValidationError, match="manifest"):
        validate_source_package(source_dir, version_file)


def test_missing_chunk_fails(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    (source_dir / "context/00-first.md").unlink()

    with pytest.raises(ManifestValidationError, match="Missing manifest file"):
        validate_source_package(source_dir, version_file)


def test_symlinked_source_file_fails(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    source_file = source_dir / "context/00-first.md"
    outside_file = tmp_path / "outside.md"
    outside_file.write_text("# Outside\n", encoding="utf-8")
    source_file.unlink()
    source_file.symlink_to(outside_file)

    with pytest.raises(ManifestValidationError, match="escapes source directory"):
        validate_source_package(source_dir, version_file)


def test_duplicate_manifest_path_fails(tmp_path: Path) -> None:
    chunks = [
        {
            "zone": "context",
            "filename": "00-first.md",
            "path": "context/00-first.md",
            "title": "First",
            "source_start_line": 1,
        },
        {
            "zone": "context",
            "filename": "00-first.md",
            "path": "context/00-first.md",
            "title": "Duplicate",
            "source_start_line": 2,
        },
    ]
    source_dir, version_file = write_package(tmp_path, chunks=chunks)

    with pytest.raises(ManifestValidationError, match="Duplicate manifest path"):
        validate_source_package(source_dir, version_file)


def test_unlisted_markdown_file_fails(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    (source_dir / "context/unlisted.md").write_text("# Extra\n", encoding="utf-8")

    with pytest.raises(ManifestValidationError, match="Unlisted Markdown file"):
        validate_source_package(source_dir, version_file)


def test_reordered_manifest_entries_fail(tmp_path: Path) -> None:
    chunks = [
        {
            "zone": "context",
            "filename": "01-second.md",
            "path": "context/01-second.md",
            "title": "Second",
            "source_start_line": 2,
        },
        {
            "zone": "context",
            "filename": "00-first.md",
            "path": "context/00-first.md",
            "title": "First",
            "source_start_line": 1,
        },
    ]
    source_dir, version_file = write_package(tmp_path, chunks=chunks)

    with pytest.raises(ManifestValidationError, match="order"):
        validate_source_package(source_dir, version_file)


def test_release_tag_must_match_version(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)

    with pytest.raises(ManifestValidationError, match="release tag"):
        validate_source_package(source_dir, version_file, release_tag="framework-v0.2.0")


def test_manifest_title_must_be_nonempty_string(tmp_path: Path) -> None:
    chunks = [
        {
            "zone": "context",
            "filename": "00-first.md",
            "path": "context/00-first.md",
            "title": 1,
            "source_start_line": 1,
        }
    ]
    source_dir, version_file = write_package(tmp_path, chunks=chunks)

    with pytest.raises(ManifestValidationError, match="path and filename"):
        validate_source_package(source_dir, version_file)


def test_duplicate_version_metadata_fails(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    version_file.write_text("version: v0.1.0\nversion: v0.2.0\n", encoding="utf-8")

    with pytest.raises(ManifestValidationError, match="exactly one version"):
        validate_source_package(source_dir, version_file)


def test_release_validation_requires_release_ready_status(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    version_file.write_text("version: v0.1.0\nstatus: draft\n", encoding="utf-8")

    with pytest.raises(ManifestValidationError, match="not release-ready"):
        validate_source_package(source_dir, version_file, require_release_ready=True)
