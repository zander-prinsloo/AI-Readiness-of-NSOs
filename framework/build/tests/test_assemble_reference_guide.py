"""Tests for deterministic reference-guide assembly.

Created: 2026-08-11
"""

import hashlib
import json
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parents[1]))

from assemble_reference_guide import AssemblyValidationError, assemble_source_package, verify_assembled_source


def write_package(tmp_path: Path) -> tuple[Path, Path]:
    source_dir = tmp_path / "source"
    source_dir.mkdir()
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
            "filename": "01-second.md",
            "path": "context/01-second.md",
            "title": "Second",
            "source_start_line": 2,
        },
    ]
    manifest = {
        "total_chunks": 2,
        "zones": {"context": 2, "dimensions": 0, "appendices": 0},
        "chunks": chunks,
    }
    (source_dir / "reference-guide-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
    (source_dir / "context").mkdir()
    (source_dir / "context/00-first.md").write_bytes(b"first\r\n")
    (source_dir / "context/01-second.md").write_bytes(b"second\n")
    version_file = tmp_path / "VERSION.yaml"
    version_file.write_text("version: v0.1.0\n", encoding="utf-8")
    return source_dir, version_file


def test_assembly_follows_manifest_and_preserves_chunk_bytes(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    output_file = tmp_path / "assembled.md"
    metadata_file = tmp_path / "assembly.json"

    result = assemble_source_package(source_dir, version_file, output_file, metadata_file)

    assert output_file.read_bytes() == b"first\r\n\n\nsecond\n"
    assert result.ordered_paths == ("context/00-first.md", "context/01-second.md")
    metadata = json.loads(metadata_file.read_text(encoding="utf-8"))
    assert metadata["chunks"][0]["sha256"] == hashlib.sha256(b"first\r\n").hexdigest()


def test_repeated_assembly_is_deterministic(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    first_output = tmp_path / "first.md"
    first_metadata = tmp_path / "first.json"
    second_output = tmp_path / "second.md"
    second_metadata = tmp_path / "second.json"

    assemble_source_package(source_dir, version_file, first_output, first_metadata)
    assemble_source_package(source_dir, version_file, second_output, second_metadata)

    assert first_output.read_bytes() == second_output.read_bytes()
    assert first_metadata.read_bytes() == second_metadata.read_bytes()


def test_modified_source_fails_integrity_check(tmp_path: Path) -> None:
    source_dir, version_file = write_package(tmp_path)
    output_file = tmp_path / "assembled.md"
    metadata_file = tmp_path / "assembly.json"
    assemble_source_package(source_dir, version_file, output_file, metadata_file)
    (source_dir / "context/01-second.md").write_bytes(b"changed\n")

    with pytest.raises(AssemblyValidationError, match="does not match"):
        verify_assembled_source(source_dir, version_file, output_file)
