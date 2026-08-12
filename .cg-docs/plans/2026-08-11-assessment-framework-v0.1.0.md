---
date: 2026-08-11
title: "Implement Versioned AI-Readiness Assessment Framework v0.1.0"
status: active
scope: "Deep"
brainstorm: "../brainstorms/2026-08-11-versioned-assessment-framework.md"
language: "Python"
estimated-effort: "large"
deviation-policy: "ask"
execution-report: ".cg-docs/work-reports/2026-08-11-assessment-framework-v0.1.0.md"
artifact-schema-version: 1
tags: [assessment-framework, reference-guide, versioning, markdown, quarto, pandoc, docx, pdf, github-actions, github-releases]
phases: 4
completed-phases: [1, 2, 3]
current-phase: 4
---
<!-- Created: 2026-08-11 -->

# Plan: Implement Versioned AI-Readiness Assessment Framework v0.1.0

## Objective

Establish the AI-Readiness Assessment Framework as a strictly versioned, manifest-driven source package in this repository, using the 27 pilot Markdown chunks as the authoritative v0.1.0 baseline. Add a deterministic macOS-first Quarto workflow that assembles the chunks without content rewriting and renders the guide to Word and PDF, with validation and GitHub Release automation.

## Context

The pilot source is located at `/Users/zprinsloo/Library/CloudStorage/OneDrive-WBG/spi/EU Snapshot Tool/AI Readiness Pilot/Rwanda pilot/pipeline/preprocessed/reference-guide/`. It contains 27 Markdown chunks in three zones (`context/`, `dimensions/`, and `appendices/`) and `reference-guide-manifest.json`, which lists all chunks in document order. The manifest reports 9 context chunks, 12 dimension chunks, and 6 appendix chunks.

The pilot also contains two v0.0.8 Word artifacts. The manifest identifies `Reference_Guide_AI_readiness_assessment_framework_Draft_v0.0.8_20260615.docx` as its source document; this full historical artifact must be archived for provenance and excluded from all build inputs. The similarly named `QOnly_Reference_Guide_AI_readiness_assessment_framework_Draft_v0.0.8_20260615.docx` must be assessed during migration and either archived as a clearly labeled alternate historical artifact or explicitly documented as excluded, based on its provenance.

The source Markdown includes tables, links, raw HTML comments, metadata frontmatter, draft notices, and content-review disclosures. The renderer must preserve source semantics and must not rewrite, summarize, or improve content as part of assembly or conversion. The current macOS environment has Quarto 1.9.37 with bundled Pandoc 3.8.3, Typst 0.14.2, and TinyTeX available.

## Requirements

| ID | Requirement | Source |
|---|---|---|
| R1 | Copy all 27 Markdown chunks into a v0.1.0 versioned source package. | Approved brainstorm; pilot manifest |
| R2 | Copy and use `reference-guide-manifest.json` as the sole document-order authority. | Approved brainstorm; pilot manifest |
| R3 | Retain the historical v0.0.8 DOCX for provenance, never as a build input. | User clarification; approved brainstorm |
| R4 | Make each framework version a discoverable, comparable source snapshot. | Approved brainstorm |
| R5 | Assemble Markdown deterministically without changing source content. | User clarification; approved contract |
| R6 | Render DOCX and PDF from the assembled Markdown on macOS. | User clarification; approved contract |
| R7 | Pin and document the rendering toolchain and local build commands. | User constraints; approved contract |
| R8 | Validate missing, duplicate, unlisted, or reordered chunks and version mismatches. | User edge cases; approved contract |
| R9 | Detect stale or manually edited generated outputs. | User edge cases; approved contract |
| R10 | Run the same validation/build workflow in GitHub Actions and publish tagged GitHub Release assets. | User constraints; approved brainstorm |
| R11 | Preserve provenance and content-review status, including the unreviewed status of Annex 6. | Source content; approved brainstorm |
| R12 | Exclude branding, the Excel tool, the agentic report pipeline, and multi-platform support. | User scope clarification |

## Implementation Steps

## Phase 1: Source package and provenance

### 1. Establish the framework repository layout

- **Requirements**: R3, R4, R7, R12
- **Files**: `framework/README.md`, `framework/CHANGELOG.md`, `framework/versions/v0.1.0/VERSION.yaml`, `framework/versions/v0.1.0/source/`, `framework/versions/v0.1.0/archive/`, `framework/versions/v0.1.0/output/`, `framework/build/`, `framework/.gitignore`
- **Details**: Create the versioned framework boundary. Keep authoritative Markdown and the manifest under `versions/v0.1.0/source/`; keep historical inputs under `versions/v0.1.0/archive/`; keep generated local outputs outside source and ignored or explicitly derived. Define that future framework versions receive new immutable version directories rather than overwriting prior source.
- **Test Scenarios**: The expected directories exist; archive and output paths cannot be mistaken for source inputs; unrelated Excel and report-pipeline paths are absent from the framework build scope.
- **Tests**: `find framework -maxdepth 5 -type d -print`; targeted build-input inspection.
- **Acceptance criteria**: The layout makes the source-of-truth, archive-only, and derived-output boundaries obvious to a new maintainer.

### 2. Migrate the v0.1.0 source and historical artifacts

- **Requirements**: R1, R2, R3, R11
- **Files**: `framework/versions/v0.1.0/source/context/*.md`, `framework/versions/v0.1.0/source/dimensions/*.md`, `framework/versions/v0.1.0/source/appendices/*.md`, `framework/versions/v0.1.0/source/reference-guide-manifest.json`, `framework/versions/v0.1.0/archive/`, `framework/versions/v0.1.0/archive/PROVENANCE.md`, `framework/versions/v0.1.0/VERSION.yaml`
- **Details**: Copy the 27 Markdown chunks and manifest byte-for-byte from the pilot source. Preserve the source directory names and filenames referenced by the manifest. Archive the manifest-referenced full v0.0.8 DOCX and record its original path, filename, source version, retrieval date, SHA-256 checksum, and explicit build exclusion. Inspect the QOnly v0.0.8 artifact and document whether it is archived as an alternate provenance artifact or excluded with rationale. Record source counts, manifest counts, and the v0.1.0 status in `VERSION.yaml`.
- **Test Scenarios**: All manifest paths resolve; source file count is 27 Markdown plus one manifest; source hashes match the pilot copy; archived DOCX checksum is recorded; no archive file is referenced by the build configuration.
- **Tests**: Migration inventory script or shell checksum comparison; `python3` JSON parse; targeted provenance review.
- **Acceptance criteria**: The v0.1.0 package is a complete, traceable copy of the pilot Markdown/manifest baseline, and the historical Word artifact is visibly archive-only.

## Phase 2: Manifest contract and deterministic assembly

### 3. Implement manifest validation

- **Requirements**: R2, R4, R8, R11
- **Files**: `framework/build/validate_reference_guide.py`, `framework/build/tests/test_validate_reference_guide.py`, `framework/versions/v0.1.0/VERSION.yaml`
- **Details**: Parse the manifest structurally rather than with string matching. Validate the declared total, zone counts, filename/path uniqueness, file existence, file-zone consistency, no unlisted Markdown files, and stable ordering. Validate that the version metadata identifies v0.1.0 and that a release tag supplied to the command matches the version package. Fail loudly with actionable errors for missing, duplicate, reordered, or extra chunks.
- **Test Scenarios**: Valid 27-chunk manifest; missing file; duplicate path; extra Markdown file; wrong zone; changed order; incorrect total count; version/tag mismatch; malformed JSON.
- **Tests**: `python3 -m pytest framework/build/tests/test_validate_reference_guide.py` or the repository's selected test runner.
- **Acceptance criteria**: A valid source package passes; each listed invalid fixture fails with a specific diagnostic and nonzero exit code.

### 4. Implement deterministic assembly and source-integrity checks

- **Requirements**: R2, R5, R8, R9
- **Files**: `framework/build/assemble_reference_guide.py`, `framework/build/tests/test_assemble_reference_guide.py`, `framework/build/README.md`
- **Details**: Read only the versioned source directory and manifest, concatenate chunks in manifest order with a deterministic separator, and write an assembled Markdown intermediate under a derived build directory. Do not alter chunk bytes, normalize content, rewrite links, add branding, or read archive files. Emit a machine-readable assembly manifest containing source hashes, order, version, and generation metadata. Make a clean build reproducible and provide a source-integrity mode that compares the assembled segments against the original files.
- **Test Scenarios**: Correct order across all three zones; repeated build produces identical assembled bytes; source comment/table/link content remains present; archive DOCX is ignored; modified source changes the integrity report; invalid manifest blocks assembly.
- **Tests**: `python3 -m pytest framework/build/tests/test_assemble_reference_guide.py`; repeat-build SHA-256 comparison; extracted section-order assertions.
- **Acceptance criteria**: Assembly is deterministic, manifest-controlled, content-preserving, and impossible to complete successfully with an invalid source package.

## Phase 3: Quarto rendering and output verification

### 5. Pin and document the macOS Quarto toolchain

**Status: complete on 2026-08-11.**

- **Requirements**: R6, R7, R12
- **Files**: `framework/build/README.md`, `framework/build/tool-versions.yaml`, `framework/build/render_reference_guide.sh`, `framework/README.md`
- **Details**: Select Quarto as the single rendering entry point and document the tested version, its bundled Pandoc version, PDF engine, and required macOS dependencies. Use explicit format configurations for DOCX and PDF. Keep the configuration unbranded and avoid a DOCX template unless later approved. Document installation, environment checks, clean-build commands, output locations, and expected tool versions. Ensure the script invokes the validator and assembler before rendering.
- **Test Scenarios**: Supported macOS setup passes `quarto check`; missing Quarto fails with setup guidance; a stale derived directory is cleared before a clean build; archive-only DOCX is never selected as an input.
- **Tests**: `quarto --version`; `quarto check`; clean local build command documented in `framework/build/README.md`.
- **Acceptance criteria**: A maintainer can install the documented macOS prerequisites and run one command to validate, assemble, and render the current framework.

### 6. Render and verify DOCX/PDF outputs

**Status: complete on 2026-08-11.**

- **Requirements**: R5, R6, R9, R11
- **Files**: `framework/build/verify_outputs.py`, `framework/build/tests/test_verify_outputs.py`, `framework/versions/v0.1.0/output/README.md`
- **Details**: Render the assembled Markdown to DOCX and PDF using Quarto. Verify that both outputs exist, are non-empty, identify the expected version, contain the expected section titles and all 27 chunk titles in manifest order, and preserve key tables and review-status text. Record output SHA-256 checksums and the exact build tool versions in derived build metadata. Detect output timestamps or other nondeterministic metadata where practical and document any unavoidable renderer variance. Treat output files as derived artifacts, never editable source.
- **Test Scenarios**: Successful DOCX and PDF render; missing output; zero-byte output; missing section; reordered section; absent Annex 6 review notice; failed conversion; stale output after source change.
- **Tests**: `quarto render`; `python3 framework/build/verify_outputs.py`; PDF text extraction or equivalent structural check; DOCX package/content check.
- **Acceptance criteria**: Both formats render from the assembled Markdown and output verification fails when expected content is missing, reordered, or stale.

## Phase 4: CI, releases, and maintenance documentation

### 7. Add local and GitHub Actions validation

**Status: implementation complete on 2026-08-11; hosted execution pending.**

- **Requirements**: R7, R8, R9, R10
- **Files**: `Makefile`, `.github/workflows/framework.yml`, `framework/build/CI.md`, `framework/.gitignore`
- **Details**: Provide focused local targets such as `framework-validate`, `framework-assemble`, and `framework-render`. Configure GitHub Actions to install the pinned Quarto toolchain, run manifest/source validation on pull requests, build DOCX/PDF on version-tag events, verify outputs, and upload checksums and artifacts. Ensure CI fails if generated outputs are stale relative to source or if a release tag does not match `VERSION.yaml`. Keep CI scope limited to the reference guide.
- **Test Scenarios**: Pull request validation; source-only change; manifest reorder; malformed metadata; matching tag; mismatched tag; render failure; generated-output drift.
- **Tests**: `make framework-validate`; `make framework-render`; GitHub Actions workflow syntax check; a test tag or workflow run before release.
- **Acceptance criteria**: Pull requests receive automated source/manifest checks, and matching version tags produce verified DOCX/PDF artifacts without reading archive inputs.

### 8. Define Git versioning and GitHub Release governance

**Status: complete on 2026-08-11.**

- **Requirements**: R3, R4, R7, R10, R11
- **Files**: `framework/README.md`, `framework/CHANGELOG.md`, `framework/RELEASE.md`, `framework/versions/v0.1.0/VERSION.yaml`, `.github/workflows/framework.yml`
- **Details**: Define the version convention, immutable version-directory rule, required change-log entries, tag format `framework-v0.1.0`, release checklist, source and output checksums, review-status disclosure, and archive policy. Require release tags to point to the committed source snapshot and attach DOCX/PDF plus checksum metadata. Explain patch/minor/major decision rules for future framework changes and prohibit manual edits to release documents as a source change.
- **Test Scenarios**: First v0.1.0 release; patch content correction; minor framework change; attempted reuse of an existing version directory; tag mismatch; release missing checksum or review disclosure.
- **Tests**: Documentation checklist review; tag/version validation command; release dry run in GitHub Actions.
- **Acceptance criteria**: A maintainer can create and audit a release without rediscovering version, provenance, or artifact rules.

### 9. Publish the v0.1.0 outputs and maintenance guide

**Status: local preparation complete; GitHub publication pending a pushed tag and repository credentials.**

- **Requirements**: R1, R3, R4, R6, R10, R11, R12
- **Files**: `framework/README.md`, `framework/CHANGELOG.md`, `framework/versions/v0.1.0/output/`, GitHub Release `framework-v0.1.0`
- **Details**: Run the complete local validation/render workflow, review DOCX/PDF structure, publish the v0.1.0 release assets with checksums and source provenance, and document the resulting release URL and artifact inventory. Include a maintenance guide explaining how authors edit source Markdown, update the manifest, create a new version package, validate, render, review, and release. Preserve the source's draft/review notices rather than silently changing them.
- **Test Scenarios**: Full clean build from the v0.1.0 checkout; release asset download and checksum verification; subsequent source change detected as requiring a new build; no archive artifact included in release outputs.
- **Tests**: Full `make framework-render` or equivalent; output verification; release artifact checksum verification; final source inventory.
- **Acceptance criteria**: v0.1.0 is available as a complete source snapshot and verified DOCX/PDF GitHub Release, with maintenance instructions sufficient for the next revision.

## Testing Strategy

- Use focused Python tests for manifest validation, assembly determinism, source integrity, version/tag matching, and output checks.
- Use fixture-based negative tests for every required manifest and version failure mode.
- Compare migration inventories and SHA-256 hashes against the pilot source before changing any content.
- Run a clean local Quarto build on macOS for both DOCX and PDF.
- Validate generated outputs structurally and textually for all manifest titles, ordering, tables, links, and review-status disclosures.
- Run the same validation and rendering commands in GitHub Actions before creating the release tag.
- Verify release assets and checksums after publication.

## Documentation Checklist

- [x] Framework source-of-truth rules are documented.
- [x] Version-directory and Git tag conventions are documented.
- [x] v0.0.8 archive provenance and build exclusion are documented.
- [x] Pilot-to-v0.1.0 migration inventory and checksums are recorded.
- [x] Quarto, Pandoc, and PDF tool versions are pinned and documented.
- [x] macOS installation and build commands are documented.
- [x] Manifest editing and validation rules are documented.
- [x] DOCX/PDF outputs are identified as derived artifacts.
- [x] Release checklist and checksum verification are documented.
- [x] Draft and expert-review status disclosures are preserved.
- [x] Out-of-scope tooling is explicitly excluded from this workflow.

## Risks & Mitigations

| Risk | Mitigation |
|---|---|
| A source chunk is omitted, duplicated, or silently reordered. | Validate manifest totals, paths, uniqueness, zone counts, and exact assembly order before every build. |
| The historical DOCX is accidentally used as a source. | Place it under `archive/`, exclude archive paths in build code, and test the build-input inventory. |
| Quarto/Pandoc output differs across environments. | Pin Quarto and record bundled tool versions; use the same CI entry point and verify structure/content rather than relying only on binary equality. |
| Generated output becomes a second editable source. | Keep output derived, enforce source-only edits in documentation, and publish release assets from CI. |
| Framework version and Git tag diverge. | Validate `VERSION.yaml`, source directory, manifest metadata, and release tag together. |
| Conversion loses tables, links, comments, or review disclosures. | Use representative fixtures and output-content checks covering these structures and notices. |
| Draft material is mistaken for expert-approved guidance. | Preserve source disclosures and surface review status in provenance and release documentation. |
| Future maintainers overwrite a prior version. | Require a new immutable version directory and release tag for every published revision. |

## Out of Scope

- Excel assessment tools or survey instruments as separate deliverables.
- Assessment scoring, report generation, or agentic report pipelines.
- Branding, logos, custom templates, and publication design.
- Windows, Linux, or cross-platform local build support.
- Content revision, expert review, substantive editing, or methodological changes to the framework.
- Automated semantic rewriting, summarization, translation, or AI-assisted content transformation during build.

## Completion Contract

### Outcome

The repository contains the complete v0.1.0 reference-guide source and manifest, an archive-only historical v0.0.8 DOCX with provenance, deterministic Quarto rendering to DOCX/PDF, automated validation, and GitHub Release documentation and workflow.

### Verification Surface

| ID | Phase | Evidence Required | Command/Artifact | Required |
|---|---:|---|---|---|
| V1 | 1 | 27 Markdown chunks and manifest copied exactly | Migration inventory and SHA-256 comparison | yes |
| V2 | 1 | Historical DOCX archive is provenance-only | `PROVENANCE.md` and build-input test | yes |
| V3 | 2 | Manifest contract passes and invalid fixtures fail | `python3 -m pytest framework/build/tests/test_validate_reference_guide.py` | yes |
| V4 | 2 | Assembly is deterministic and source-preserving | Assembly test and repeated-build hash comparison | yes |
| V5 | 3 | DOCX and PDF render successfully with expected structure | `quarto render` plus `verify_outputs.py` | yes |
| V6 | 4 | CI validates source and matching release tags produce artifacts | `.github/workflows/framework.yml` run | yes |
| V7 | 4 | GitHub Release contains verified v0.1.0 assets and checksums | `framework-v0.1.0` release inventory | yes |
| V8 | 4 | Maintenance and provenance rules are documented | Framework README, release guide, changelog | yes |

### Constraints

| ID | Constraint | Check |
|---|---|---|
| C1 | Markdown and manifest are the only authoritative build inputs | Build-input audit and source-only workflow |
| C2 | Source content is not rewritten by assembly or rendering | Hash/integrity tests and output checks |
| C3 | macOS is the supported local platform for this iteration | Quarto setup check and documented commands |
| C4 | Version directories and release tags are immutable after publication | Version/tag validation and release checklist |
| C5 | No branding or excluded pipelines are introduced | Scope review of files and workflow |
| C6 | Review-status disclosures remain visible and accurate | Output verification and provenance review |

### Boundaries

- Allowed: `framework/**`, focused root build entry points, `.github/workflows/framework.yml`, and focused build tests/documentation.
- Out of scope: Excel, scoring, surveys as separate tools, report generation, branding, substantive framework edits, and cross-platform support.

### Iteration Policy

1. Preserve source bytes and update only through explicit versioned source edits.
2. Repair validation failures at the manifest/source contract before adjusting rendering.
3. Treat renderer changes as toolchain changes requiring version and output verification updates.
4. Require approval before deviating from source authority, archive policy, versioning, or output semantics.
5. Publish only from a clean, validated version tag.

### Blocked-Stop Conditions

- Source inventory or provenance cannot be verified.
- Manifest validation remains ambiguous or incomplete.
- DOCX/PDF rendering loses content or cannot be reproduced with the pinned toolchain.
- CI and local validation disagree without an explained environment difference.
- Release tag/version mismatch cannot be resolved.
- Required output or review-status checks fail.
