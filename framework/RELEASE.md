# Created: 2026-08-11
# Framework Release Guide

## Version Rules

Every published framework snapshot receives a new immutable directory under `framework/versions/`, a matching `VERSION.yaml`, and a Git tag in the form `framework-v<major>.<minor>.<patch>`. Never overwrite the source of a published version.

Repository administrators must protect the `framework-v*` tag pattern with a GitHub ruleset that prevents deletion and updates. The release workflow assumes that tag immutability is enforced by repository policy; local documentation cannot enforce permissions on the remote repository.

`VERSION.yaml` uses `draft` for work in progress, `release-ready` for a snapshot approved for publication, and `published` for an already released snapshot. The tagged workflow rejects drafts, non-semver tags, tags that do not point at the triggering commit, and an already existing GitHub Release. The repository ruleset remains required to prevent remote tag deletion or force-update.

- Patch: editorial or correction-only change that does not change the framework's intended scope or scoring interpretation.
- Minor: additive question, dimension, guidance, or other backward-compatible framework change.
- Major: breaking change to the framework structure, scoring interpretation, or compatibility contract.

Update `framework/CHANGELOG.md` with every version. Keep the source Markdown and manifest as the only authoritative inputs. Archive historical DOCX files only for provenance.

## Release Checklist

1. Create the new version directory by copying the prior source snapshot, then make explicit source and manifest edits.
2. Update `VERSION.yaml` to `status: release-ready` and update `framework/CHANGELOG.md`; retain the Annex 6 review-status disclosure unless expert review has actually occurred.
3. Run `make framework-test FRAMEWORK_VERSION=<version>` and `make framework-render FRAMEWORK_VERSION=<version>` on the supported macOS toolchain. The hosted release render runs separately on pinned `ubuntu-24.04` and records its runtime provenance.
4. Inspect the DOCX/PDF outputs and the generated output metadata/checksums. Confirm that no archive file was used as input.
5. Commit the source snapshot and documentation, then push the matching tag `framework-<version>`.
6. Confirm the GitHub Actions release job succeeds and publishes the DOCX, PDF, output metadata, assembly manifest, tool-version record, and checksum file.
7. Record the GitHub Release URL, artifact hashes, tool versions, and any review-status limitations in the release notes or execution report.

Do not manually edit generated DOCX/PDF files and commit them as source. Rebuild from Markdown instead. Do not publish a tag when source validation, output verification, or review-status checks fail.