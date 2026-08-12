"""Validate a versioned reference-guide source package.

Created: 2026-08-11
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any


ZONE_ORDER = ("context", "dimensions", "appendices")
REQUIRED_CHUNK_FIELDS = ("zone", "filename", "path", "title", "source_start_line")
VERSION_PATTERN = re.compile(r"^v\d+\.\d+\.\d+$")


class ManifestValidationError(ValueError):
    """Raised when a reference-guide manifest or source package is invalid."""


@dataclass(frozen=True)
class ValidationResult:
    """Summary of a validated source package."""

    version: str
    total_chunks: int
    zone_counts: dict[str, int]
    manifest_paths: tuple[str, ...]
    status: str | None


def _read_version_metadata(version_file: Path) -> tuple[str, str | None]:
    if not version_file.is_file():
        raise ManifestValidationError(f"Missing version file: {version_file}")
    if version_file.is_symlink():
        raise ManifestValidationError(f"Version file must not be a symlink: {version_file}")

    versions: list[str] = []
    statuses: list[str] = []
    for line in version_file.read_text(encoding="utf-8").splitlines():
        key, separator, value = line.partition(":")
        if not separator:
            continue
        key = key.strip()
        value = value.strip().strip('"\'')
        if key == "version":
            if not VERSION_PATTERN.fullmatch(value):
                raise ManifestValidationError(f"Invalid version in {version_file}: {value!r}")
            versions.append(value)
        elif key == "status":
            if value not in {"draft", "release-ready", "published"}:
                raise ManifestValidationError(f"Invalid status in {version_file}: {value!r}")
            statuses.append(value)
    if len(versions) != 1:
        raise ManifestValidationError(f"VERSION.yaml must contain exactly one version: {version_file}")
    if len(statuses) > 1:
        raise ManifestValidationError(f"VERSION.yaml must contain at most one status: {version_file}")
    version = versions[0]
    if VERSION_PATTERN.fullmatch(version_file.parent.name) and version_file.parent.name != version:
        raise ManifestValidationError(
            f"VERSION.yaml version {version!r} does not match directory {version_file.parent.name!r}"
        )
    return version, statuses[0] if statuses else None


def _load_manifest(manifest_file: Path) -> dict[str, Any]:
    if not manifest_file.is_file():
        raise ManifestValidationError(f"Missing manifest file: {manifest_file}")
    if manifest_file.is_symlink():
        raise ManifestValidationError(f"Manifest file must not be a symlink: {manifest_file}")
    try:
        manifest = json.loads(manifest_file.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise ManifestValidationError(f"Could not parse manifest: {manifest_file}") from error
    if not isinstance(manifest, dict):
        raise ManifestValidationError("Manifest root must be a JSON object")
    return manifest


def _require_integer(value: Any, label: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ManifestValidationError(f"{label} must be a non-negative integer")
    return value


def validate_source_package(
    source_dir: Path,
    version_file: Path,
    release_tag: str | None = None,
    require_release_ready: bool = False,
) -> ValidationResult:
    """Validate manifest structure, source files, order, counts, and version tag."""
    source_dir = Path(source_dir)
    if source_dir.is_symlink() or not source_dir.is_dir():
        raise ManifestValidationError(f"Source directory must be a real directory: {source_dir}")
    source_root = source_dir.resolve()
    manifest = _load_manifest(source_dir / "reference-guide-manifest.json")
    version, status = _read_version_metadata(Path(version_file))

    if require_release_ready and status != "release-ready":
        raise ManifestValidationError(
            f"version {version} is not release-ready; status={status!r}"
        )

    if release_tag is not None and release_tag != f"framework-{version}":
        raise ManifestValidationError(
            f"release tag {release_tag!r} does not match framework-{version}"
        )

    chunks = manifest.get("chunks")
    if not isinstance(chunks, list):
        raise ManifestValidationError("Manifest chunks must be a list")
    total_chunks = _require_integer(manifest.get("total_chunks"), "total_chunks")
    declared_zones = manifest.get("zones")
    if not isinstance(declared_zones, dict):
        raise ManifestValidationError("Manifest zones must be an object")

    zone_counts: dict[str, int] = {}
    for zone in ZONE_ORDER:
        zone_counts[zone] = _require_integer(declared_zones.get(zone), f"zones.{zone}")

    if total_chunks != len(chunks):
        raise ManifestValidationError(
            f"total_chunks={total_chunks} does not match {len(chunks)} manifest entries"
        )
    if total_chunks != sum(zone_counts.values()):
        raise ManifestValidationError("Zone counts do not sum to total_chunks")

    manifest_paths: list[str] = []
    seen_paths: set[str] = set()
    previous_zone_index = -1
    previous_source_line: dict[str, int] = {}
    observed_zone_counts = {zone: 0 for zone in ZONE_ORDER}

    for position, chunk in enumerate(chunks, start=1):
        if not isinstance(chunk, dict):
            raise ManifestValidationError(f"Chunk {position} must be an object")
        missing_fields = [field for field in REQUIRED_CHUNK_FIELDS if field not in chunk]
        if missing_fields:
            raise ManifestValidationError(
                f"Chunk {position} is missing fields: {', '.join(missing_fields)}"
            )

        zone = chunk["zone"]
        path_text = chunk["path"]
        filename = chunk["filename"]
        source_start_line = chunk["source_start_line"]
        if zone not in ZONE_ORDER:
            raise ManifestValidationError(f"Chunk {position} has unknown zone: {zone!r}")
        if (
            not isinstance(path_text, str)
            or not path_text
            or not isinstance(filename, str)
            or not filename
            or not isinstance(chunk["title"], str)
            or not chunk["title"].strip()
        ):
            raise ManifestValidationError(f"Chunk {position} path and filename must be strings")
        source_start_line = _require_integer(source_start_line, f"chunks[{position}].source_start_line")

        relative_path = Path(path_text)
        if relative_path.is_absolute() or ".." in relative_path.parts:
            raise ManifestValidationError(f"Chunk {position} has unsafe path: {path_text!r}")
        normalized_path = relative_path.as_posix()
        if normalized_path in seen_paths:
            raise ManifestValidationError(f"Duplicate manifest path: {normalized_path}")
        seen_paths.add(normalized_path)
        manifest_paths.append(normalized_path)

        if relative_path.name != filename:
            raise ManifestValidationError(
                f"Chunk {position} filename does not match path: {filename!r} vs {normalized_path!r}"
            )
        if relative_path.suffix.lower() != ".md":
            raise ManifestValidationError(f"Chunk {position} is not a Markdown file: {normalized_path}")
        if relative_path.parts[0] != zone:
            raise ManifestValidationError(
                f"Chunk {position} path zone does not match metadata: {normalized_path!r} vs {zone!r}"
            )

        zone_index = ZONE_ORDER.index(zone)
        if zone_index < previous_zone_index:
            raise ManifestValidationError("Manifest entries are out of zone order")
        previous_zone_index = zone_index
        if zone in previous_source_line and source_start_line <= previous_source_line[zone]:
            raise ManifestValidationError(f"Manifest entries are out of source order in zone {zone!r}")
        previous_source_line[zone] = source_start_line
        observed_zone_counts[zone] += 1

        chunk_file = source_dir / relative_path
        if chunk_file.is_symlink() or not chunk_file.resolve().is_relative_to(source_root):
            raise ManifestValidationError(f"Manifest file escapes source directory: {normalized_path}")
        if not chunk_file.is_file():
            raise ManifestValidationError(f"Missing manifest file: {normalized_path}")

    if observed_zone_counts != zone_counts:
        raise ManifestValidationError(
            f"Zone counts do not match manifest entries: declared={zone_counts}, observed={observed_zone_counts}"
        )

    actual_files = {
        path.relative_to(source_dir).as_posix()
        for path in source_dir.rglob("*")
        if path.is_file() or path.is_symlink()
    }
    expected_files = set(manifest_paths) | {"reference-guide-manifest.json"}
    unexpected_files = sorted(actual_files - expected_files)
    if unexpected_files:
        unexpected_file = unexpected_files[0]
        if Path(unexpected_file).suffix.lower() == ".md":
            raise ManifestValidationError(f"Unlisted Markdown file: {unexpected_file}")
        raise ManifestValidationError(f"Unexpected source file: {unexpected_file}")

    actual_paths = actual_files - {"reference-guide-manifest.json"}
    manifest_path_set = set(manifest_paths)
    unlisted_paths = sorted(actual_paths - manifest_path_set)
    missing_paths = sorted(manifest_path_set - actual_paths)
    if unlisted_paths:
        raise ManifestValidationError(f"Unlisted Markdown file: {unlisted_paths[0]}")
    if missing_paths:
        raise ManifestValidationError(f"Missing manifest file: {missing_paths[0]}")

    return ValidationResult(
        version=version,
        total_chunks=total_chunks,
        zone_counts=zone_counts,
        manifest_paths=tuple(manifest_paths),
        status=status,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_dir", type=Path)
    parser.add_argument("version_file", type=Path)
    parser.add_argument("--release-tag")
    parser.add_argument("--require-release-ready", action="store_true")
    arguments = parser.parse_args()
    try:
        result = validate_source_package(
            arguments.source_dir,
            arguments.version_file,
            release_tag=arguments.release_tag,
            require_release_ready=arguments.require_release_ready,
        )
    except ManifestValidationError as error:
        sys.stderr.write(f"validation failed: {error}\n")
        return 1
    sys.stdout.write(
        f"validated {result.version}: {result.total_chunks} chunks "
        f"({', '.join(f'{zone}={count}' for zone, count in result.zone_counts.items())})\n"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
