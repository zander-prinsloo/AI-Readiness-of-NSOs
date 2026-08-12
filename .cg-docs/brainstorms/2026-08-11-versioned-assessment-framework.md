---
date: 2026-08-11
title: "Versioned AI-Readiness Assessment Framework"
status: decided
scope: "Deep"
artifact-schema-version: 1
chosen-approach: "Versioned source packages with release-built documents"
tags: [assessment-framework, reference-guide, versioning, markdown, pandoc, quarto, github-releases, reproducibility]
---
<!-- Created: 2026-08-11 -->

# Versioned AI-Readiness Assessment Framework

## Context

The AI-Readiness-of-NSOs repository's primary deliverable is the AI-Readiness Assessment Framework for National Statistical Organizations. The current pilot contains version 0.0.8 as 27 Markdown chunks organized into `context/`, `dimensions/`, and `appendices/`, plus `reference-guide-manifest.json`, which defines the document order. The repository needs to preserve this material, establish v0.1.0 as the maintained framework source, and support reproducible Word and PDF outputs.

The original v0.0.8 Word document will be retained as a historical provenance artifact. It is out of date and must not be used as a build input. Markdown and the manifest are the authoritative source for future versions.

## Requirements

- Focus only on the reference guide: its Markdown files, ordering manifest, versioning, and Word/PDF rendering.
- Copy the 27 Markdown chunks and manifest from the pilot source into this repository as the v0.1.0 source baseline.
- Retain the original v0.0.8 DOCX in an explicitly labeled archive location for provenance, but prevent it from being used by builds.
- Use strict, maintainable versioning through Git and GitHub Releases.
- Keep each framework version discoverable and comparable as a complete source package.
- Treat the manifest as the single ordering authority.
- Assemble and render without changing the content of the Markdown source.
- Support macOS builds initially.
- Produce reproducible DOCX and PDF outputs locally and through GitHub automation.
- Validate missing, duplicate, or unlisted chunks; ordering changes; version mismatches; stale generated files; and conversion failures.
- Preserve content-review and draft-status provenance, including warnings in the source material about content that has not yet been expert reviewed.
- Exclude branding, the Excel assessment tool, the agentic report pipeline, and multi-platform build support from this iteration.

## Approaches Considered

### Approach 1: Versioned source packages with release-built documents

Store each framework version under `framework/versions/<version>/source/`, including its Markdown zones and manifest. Keep historical source artifacts under an explicit archive location. Track the assembly and rendering tooling in `framework/build/`, document pinned tool versions, and publish immutable DOCX/PDF outputs as GitHub Release assets attached to version tags.

Pros:

- Strong provenance and complete version-level snapshots.
- Clear source diffs and maintainable future updates.
- The manifest remains an explicit, testable contract for document assembly.
- GitHub Releases provide stable distribution artifacts without treating generated files as editable source.
- Supports local macOS builds and CI builds using the same commands.

Cons:

- Requires a small build toolchain, validation scripts, and release workflow.
- Generated outputs need clear separation from authoritative source files.

Effort: medium.

### Approach 2: One rolling source tree with Git tags

Keep only the current Markdown and manifest in one directory and rely on Git tags and GitHub Releases for historical versions. Retain the old DOCX in an archive folder.

Pros:

- Smaller and simpler working tree.
- Lower initial implementation effort.

Cons:

- Complete framework versions are less discoverable.
- The current source structure is more exposed to accidental changes.
- Version-specific provenance and comparisons require more Git knowledge.

Effort: small to medium.

### Approach 3: Separate repositories for source and published outputs

Maintain the framework source in this repository and publish DOCX/PDF outputs to a separate distribution or publication repository.

Pros:

- Strong separation between authoring and distribution.

Cons:

- Adds synchronization and provenance overhead.
- Creates unnecessary repository boundaries for the current scope.

Effort: large.

## Decision

Choose Approach 1: versioned source packages with release-built documents.

The proposed repository shape is:

```text
framework/
  README.md
  CHANGELOG.md
  versions/
    v0.1.0/
      VERSION.yaml
      source/
        context/
        dimensions/
        appendices/
        reference-guide-manifest.json
      archive/
        v0.0.8-reference-guide.docx
        PROVENANCE.md
      output/
        .gitkeep
  build/
    assemble-reference-guide.*
    render-reference-guide.*
    tool-version documentation
  templates/
    reference-guide.docx
```

The v0.1.0 source will be copied from the supplied 27 Markdown files and manifest. The v0.0.8 DOCX will be stored only as an archival artifact and excluded from all build inputs. Future versions will receive their own immutable source package and version metadata.

The rendering workflow will be manifest-driven. It will validate that every manifest entry exists exactly once, that no source chunk is omitted, and that the declared version matches the source package and release tag. It will assemble the Markdown in manifest order, then convert that assembled source to DOCX and PDF without content rewriting. Tool versions and macOS setup instructions will be pinned and documented. GitHub Actions will run validation and build checks, while GitHub Releases will publish immutable DOCX/PDF assets for tags such as `framework-v0.1.0`.

Generated outputs will not be treated as hand-edited source. The repository may retain build output for inspection, but the release assets and their checksums will be the canonical distribution artifacts for each tagged framework version.

## Next Steps

1. Create the `framework/` directory structure and copy the v0.0.8 Markdown chunks and manifest into the v0.1.0 source package.
2. Add version metadata, provenance documentation, and the archive-only v0.0.8 DOCX when it is available in the pilot source location.
3. Implement manifest validation and deterministic Markdown assembly.
4. Select and pin the macOS rendering toolchain for DOCX and PDF output, documenting installation and build commands.
5. Add local build checks and a GitHub Actions workflow for validation and release artifact generation.
6. Document the framework source-of-truth rules, versioning policy, release process, and content-review status.
7. Create the v0.1.0 Word and PDF outputs from the Markdown source and publish them with the corresponding GitHub Release.
