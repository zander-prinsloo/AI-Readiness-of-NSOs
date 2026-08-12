# Created: 2026-08-11
# Framework CI

The framework workflow has two responsibilities:

- Pull requests run the focused Python tests and validate the selected source package against its `framework-<version>` release-tag convention.
- A pushed exact `framework-v<major>.<minor>.<patch>` tag renders and verifies DOCX/PDF outputs on `ubuntu-24.04` with Quarto 1.9.37, installs and checks the pinned TinyTeX revision, creates checksums, and publishes the derived artifacts as a GitHub Release.

The local equivalents are:

```sh
make framework-test
make framework-validate FRAMEWORK_VERSION=v0.1.0
make framework-assemble FRAMEWORK_VERSION=v0.1.0
make framework-render FRAMEWORK_VERSION=v0.1.0
```

The workflow reads only `framework/versions/<version>/source/`. Historical DOCX files under `archive/` and generated files under `output/` are never build inputs. A tag must match both the version directory and `VERSION.yaml`; the render script passes the matching release tag to the source validator.

The local render script verifies the macOS toolchain; the release job records its Linux runtime separately in the attached tool-version record. Both paths verify Quarto 1.9.37, bundled Pandoc 3.8.3, TeX Live 2026, and the recorded TinyTeX `tlmgr` revision before rendering. DOCX verification checks ordered headings, Annex 6 disclosure placement, and normalized source-text coverage. PDF verification checks the catalog, cross-reference table or stream, page tree, page objects, bounded content streams, and text streams. Releases include the output metadata, assembly manifest, tool-version record, and a checksum list covering those provenance files and both binaries.