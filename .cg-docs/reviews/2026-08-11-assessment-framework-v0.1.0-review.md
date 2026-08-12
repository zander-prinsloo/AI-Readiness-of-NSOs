---
date: 2026-08-11
depth: full
type: standard
plan: .cg-docs/plans/2026-08-11-assessment-framework-v0.1.0.md
findings:
  P1.1: fixed
  P1.2: fixed
  P1.3: fixed
  P1.4: fixed
  P1.5: fixed
  P1.6: fixed
  P1.7: fixed
  P1.8: fixed
  P1.9: fixed
  P1.10: fixed
  P2.1: fixed
  P2.2: fixed
  P2.3: fixed
  P2.4: open
  P2.5: open
  P2.6: open
  P2.7: open
  P2.8: open
  P2.9: fixed
  P2.10: fixed
  P2.11: open
  P2.12: open
  P3.1: open
---

# Review Report

**Review mode**: full
**Files reviewed**: canonical framework source/build/release files, tests, workflow, Makefile, and maintenance documentation. Generated DOCX/PDF bodies were excluded.
**Findings**: 23 (P0: 0, P1: 10, P2: 12, P3: 1)

**P1 closure**: all 10 P1 implementation findings are fixed. The repository still requires the documented external GitHub ruleset to prevent remote tag deletion or force-update; the workflow now rejects non-ready versions, mismatched tag commits, and existing releases.

## P1 — Critical

- **[P1.1]** [cg-adversarial] [framework.yml](.github/workflows/framework.yml#L86) — Release upload omits provenance assets. **[safe_auto]**
  **Why**: The workflow checksums and stages output metadata, assembly metadata, and tool versions, but uploads only DOCX, PDF, and checksums. The checksum file references files users cannot download.
  **Fix**: Upload all staged provenance assets.

- **[P1.2]** [cg-version-control] [framework.yml](.github/workflows/framework.yml#L57) — Mutable third-party actions execute in the write-token release job. **[manual]**
  **Why**: Mutable action tags can change behind the reviewed reference and execute with `contents: write`.
  **Fix**: Pin release-capable actions to reviewed full commit SHAs and establish a reviewed update process.

- **[P1.3]** [cg-adversarial] [verify_outputs.py](framework/build/verify_outputs.py#L67) — DOCX verification does not establish source-content equivalence. **[manual]**
  **Why**: Ordered title substrings, paragraph count, table presence, and one marker can accept a materially incomplete or hand-edited document.
  **Fix**: Define a stronger source-derived semantic contract, or explicitly limit the release contract to structural verification and add real-render regression fixtures.

- **[P1.4]** [cg-adversarial] [verify_outputs.py](framework/build/verify_outputs.py#L88) — PDF verification accepts weakly structured or unrelated PDFs. **[manual]**
  **Why**: Header, EOF, page-token, and stream checks do not validate the PDF catalog, cross-reference data, or framework text.
  **Fix**: Use a pinned PDF validator/parser or narrow and document the structural-only contract more prominently.

- **[P1.5]** [cg-adversarial] [verify_outputs.py](framework/build/verify_outputs.py#L40) — DOCX/PDF verification has unbounded expansion and memory use. **[manual]**
  **Why**: ZIP/XML reads, `read_bytes()`, and `zlib.decompress()` have no input or expansion limits.
  **Fix**: Add bounded ZIP/PDF/XML processing or validate through a constrained external tool.

- **[P1.6]** [cg-adversarial] [assemble_reference_guide.py](framework/build/assemble_reference_guide.py#L53) — Output writes can follow attacker-created symlinks. **[manual]**
  **Why**: Assembly metadata and assembled output writes follow symlinked paths and could clobber files outside the intended derived directory.
  **Fix**: Reject symlinked output paths/parents and enforce output-root containment with no-follow writes.

- **[P1.7]** [cg-adversarial] [validate_reference_guide.py](framework/build/validate_reference_guide.py#L28) — Duplicate or malformed version metadata can bypass the version contract. **[safe_auto]**
  **Why**: `_read_version()` returns the first matching line and does not enforce strict YAML uniqueness, SemVer, or binding to the version directory.
  **Fix**: Add strict version metadata validation and reject duplicates/mismatches.

- **[P1.8]** [cg-reproducibility] [framework.yml](.github/workflows/framework.yml#L46) — Release artifacts use Ubuntu while the recorded toolchain is macOS. **[manual]**
  **Why**: OS, fonts, and TeX revisions can change DOCX/PDF output while the checked-in provenance says `platform: macOS`.
  **Fix**: Use a pinned supported runner or define and record separate CI toolchain provenance.

- **[P1.9]** [cg-version-control] [VERSION.yaml](framework/versions/v0.1.0/VERSION.yaml#L2) — `status: draft` is not release-gated. **[manual]**
  **Why**: A matching tag can publish a GitHub Release even while version metadata says draft.
  **Fix**: Define lifecycle semantics and reject draft tags, or change the status before publication.

- **[P1.10]** [cg-adversarial] [RELEASE.md](framework/RELEASE.md#L8) — Version/tag immutability is documented but not enforced in-repository. **[manual]**
  **Why**: The workflow accepts any matching tag and can republish a replacement snapshot if external tag protection is absent or misconfigured.
  **Fix**: Protect `framework-v*` tags and add a release identity/commit guard.

## P2 — Important

- **[P2.1]** [cg-code-quality] [verify_outputs.py](framework/build/verify_outputs.py#L120) — Existing output metadata validation ignores `pdf_pages` and `titles`. **[safe_auto]**
  **Why**: Generated fields can be corrupted while the four checked fields remain correct.
  **Fix**: Compare the complete metadata schema and test tampering.

- **[P2.2]** [cg-data-quality] [validate_reference_guide.py](framework/build/validate_reference_guide.py#L108) — Manifest scalar fields are under-validated. **[safe_auto]**
  **Why**: Required `title` values are not checked as non-empty strings, allowing downstream type errors or misleading metadata.
  **Fix**: Validate required scalar types and values before downstream use.

- **[P2.3]** [cg-data-quality] [validate_reference_guide.py](framework/build/validate_reference_guide.py#L165) — Source inventory ignores non-Markdown and uppercase Markdown artifacts. **[safe_auto]**
  **Why**: The validator inventories only lowercase `*.md`; unexpected source files can escape the Markdown-plus-manifest boundary.
  **Fix**: Require the source tree to contain only the manifest and listed Markdown files, with an explicit case policy.

- **[P2.4]** [cg-testing] [framework.yml](.github/workflows/framework.yml#L35) — Pull-request CI does not exercise the render path. **[manual]**
  **Why**: Quarto, Pandoc, TinyTeX, shell rendering, and output verification can regress and fail only at release time.
  **Fix**: Add a pinned render smoke job, or a scheduled integration workflow with an explicit merge policy.

- **[P2.5]** [cg-reproducibility] [Makefile](Makefile#L14) — Python and pytest dependencies are not locked. **[manual]**
  **Why**: Local `python3` and CI's latest `pytest` can differ; no dependency contract identifies the test environment.
  **Fix**: Add minimal pinned dependency metadata and invoke tests through one selected interpreter.

- **[P2.6]** [cg-reproducibility] [render_reference_guide.sh](framework/build/render_reference_guide.sh#L46) — TinyTeX/runner/toolchain pinning is incomplete. **[manual]**
  **Why**: Only the TeX Live year is checked; CI installs a floating distribution on a mutable runner.
  **Fix**: Pin exact toolchain artifacts or document separate, verified local/CI environments.

- **[P2.7]** [cg-reproducibility] [assemble_reference_guide.py](framework/build/assemble_reference_guide.py#L66) — Assembly provenance omits manifest and version-file hashes. **[manual]**
  **Why**: The assembled hash can remain unchanged while ordering metadata or version claims drift.
  **Fix**: Hash and publish the complete source contract, including manifest and `VERSION.yaml`.

- **[P2.8]** [cg-adversarial] [verify_outputs.py](framework/build/verify_outputs.py#L159) — Stale rendered binaries can pass after metadata deletion. **[manual]**
  **Why**: The renderer deletes metadata, permits missing metadata, and relies mainly on mtimes plus shallow content checks.
  **Fix**: Render into a clean staging directory and bind verified outputs to the current assembled-source hash with stronger content checks.

- **[P2.9]** [cg-documentation] [framework/README.md](framework/README.md#L1) — Several maintained documentation files lack the repository creation-date convention. **[safe_auto]**
  **Why**: CI/RELEASE docs have creation dates, but framework README/build README/changelog/provenance/output README do not.
  **Fix**: Add `Created: 2026-08-11` metadata consistently.

- **[P2.10]** [cg-version-control] [framework/.gitignore](framework/.gitignore#L5) — Generated checksum and Python cache artifacts are not fully ignored. **[safe_auto]**
  **Why**: CI creates `*.checksums.txt`, while the ignore rule covers only `*.checksums`; local `__pycache__` files are also uncovered.
  **Fix**: Ignore checksum text files and Python bytecode/cache directories.

- **[P2.11]** [cg-adversarial] [validate_reference_guide.py](framework/build/validate_reference_guide.py#L157) — Empty/non-UTF-8 source chunks are accepted. **[manual]**
  **Why**: Invalid source bytes can pass validation and fail later at rendering or produce incomplete outputs.
  **Fix**: Require non-empty UTF-8 Markdown while preserving original bytes for assembly.

- **[P2.12]** [cg-architecture] [assemble_reference_guide.py](framework/build/assemble_reference_guide.py#L15) — Build modules have a fragile import boundary. **[advisory]**
  **Why**: Production scripts use top-level imports and tests mutate `sys.path`, making module execution/editor tooling context-dependent.
  **Fix**: Establish one supported package/module invocation path.

## P3 — Minor

- **[P3.1]** [cg-testing] [test_verify_outputs.py](framework/build/tests/test_verify_outputs.py#L1) — Tests do not cover release packaging, workflow upload inventory, repeated renders, or adversarial stale-output cases. **[advisory]**
  **Why**: The documented release contract can regress while the current 15-test Python suite remains green.
  **Fix**: Add focused shell/workflow contract tests and real-render or fixture coverage.

## Passed

- `15` focused Python tests pass.
- Real v0.1.0 validation, assembly, Quarto render, output verification, and `quarto check` pass locally.
- No P0 findings, secrets, credentials, tokens, or private keys were found.
- Source/archive boundary is sound for ordinary manifest paths; escaping listed Markdown symlinks are rejected.
- No relevant `.cg-docs/solutions/` learnings were found.

## Open Questions / Assumptions

- Actual GitHub Actions execution and GitHub Release publication have not been run.
- The project must decide whether releases are officially macOS-built, Linux-built, or separately documented by environment.
- A stronger parser-backed PDF/DOCX semantic contract may require an approved dependency or an explicit structural-only release contract.
