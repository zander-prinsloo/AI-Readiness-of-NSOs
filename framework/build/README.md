# Reference Guide Build

The reference guide is built from the Markdown chunks and `reference-guide-manifest.json` under a selected version's `source/` directory. Archive files and existing outputs are never read as inputs. Assembly preserves each chunk's bytes and follows the manifest order.

## Tested macOS Toolchain

The tested versions are recorded in `tool-versions.yaml`:

- Quarto 1.9.37
- Bundled Pandoc 3.8.3
- TinyTeX 2026 for PDF output
- Python 3
- `pytest` for the test targets

Check the local installation with:

```sh
quarto --version
quarto check
quarto pandoc --version
```

Install Quarto using the official macOS installer or Homebrew. Install the PDF dependency with `quarto install tinytex` when TinyTeX is not available.

## Build

From the repository root:

```sh
./framework/build/render_reference_guide.sh v0.1.0
```

The command validates the manifest and version, assembles the source into a derived intermediate, and renders both formats. Rendered outputs and output metadata are written under `framework/versions/v0.1.0/output/`; assembly metadata is written under `framework/build-output/v0.1.0/`. The generated DOCX and PDF are derived artifacts and must not be edited as source.

Created: 2026-08-11

The build is intentionally unbranded. No Word template, logo, custom stylesheet, or substantive content transformation is applied.

## Source Integrity

Edit only the Markdown chunks and manifest under the versioned `source/` directory. The validator fails on missing, duplicate, reordered, or unlisted chunks. The assembler records per-chunk SHA-256 values and the assembled-document hash. A source change requires a new build and review before release.
