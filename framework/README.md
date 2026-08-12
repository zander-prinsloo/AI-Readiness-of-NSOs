# AI-Readiness Assessment Framework

Created: 2026-08-11

This directory contains the versioned AI-Readiness Assessment Framework reference guide.

## Source Of Truth

For each framework version, the Markdown chunks and `reference-guide-manifest.json` under `versions/<version>/source/` are authoritative. The manifest is the only document-order authority. Archive files and generated outputs are never build inputs and must not be edited as source.

## Versioning

Each published framework version has its own immutable source directory, for example `versions/v0.1.0/`. Changes to framework content require a new version directory and a matching Git tag such as `framework-v0.1.0`. See `CHANGELOG.md` and `RELEASE.md` for release rules.

## Build Boundary

The build tooling under `build/` reads only a selected version's `source/` directory. Historical Word files under `versions/<version>/archive/` are retained for provenance only. Derived assemblies and rendered documents are written to build or output locations and are not authoritative.

## Current Version

The initial maintained source package is `versions/v0.1.0/`. Its source is the pilot's 27 Markdown chunks and ordering manifest, copied without content changes.
