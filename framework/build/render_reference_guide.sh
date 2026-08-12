#!/usr/bin/env bash
# Created: 2026-08-11
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
FRAMEWORK_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
VERSION="${1:-v0.1.0}"

if [[ ! "$VERSION" =~ ^v[0-9]+\.[0-9]+\.[0-9]+$ ]]; then
  printf 'invalid framework version: %s\n' "$VERSION" >&2
  exit 2
fi

if ! command -v quarto >/dev/null 2>&1; then
  printf 'Quarto is required; install it for macOS and rerun quarto check.\n' >&2
  exit 1
fi

EXPECTED_QUARTO_VERSION="$(awk '$1 == "quarto:" {print $2}' "$SCRIPT_DIR/tool-versions.yaml")"
ACTUAL_QUARTO_VERSION="$(quarto --version | head -n 1)"
if [[ "$ACTUAL_QUARTO_VERSION" != "$EXPECTED_QUARTO_VERSION" ]]; then
  printf 'Quarto version mismatch: expected %s, found %s\n' "$EXPECTED_QUARTO_VERSION" "$ACTUAL_QUARTO_VERSION" >&2
  exit 1
fi

EXPECTED_PANDOC_VERSION="$(awk '$1 == "pandoc:" {print $2}' "$SCRIPT_DIR/tool-versions.yaml")"
ACTUAL_PANDOC_VERSION="$(quarto pandoc --version | awk 'NR == 1 {print $2}')"
if [[ "$ACTUAL_PANDOC_VERSION" != "$EXPECTED_PANDOC_VERSION" ]]; then
  printf 'Pandoc version mismatch: expected %s, found %s\n' "$EXPECTED_PANDOC_VERSION" "$ACTUAL_PANDOC_VERSION" >&2
  exit 1
fi

TL_MGR="$(command -v tlmgr 2>/dev/null || true)"
if [[ -z "$TL_MGR" ]]; then
  for candidate in "$HOME/Library/TinyTeX/bin/"*/tlmgr "$HOME/.TinyTeX/bin/"*/tlmgr; do
    if [[ -x "$candidate" ]]; then
      TL_MGR="$candidate"
      break
    fi
  done
fi
if [[ -z "$TL_MGR" || ! -x "$TL_MGR" ]]; then
  printf 'TinyTeX is required; install it with quarto install tinytex and rerun quarto check.\n' >&2
  exit 1
fi
EXPECTED_TINYTEX_YEAR="$(awk '$1 == "tinytex_year:" {print $2}' "$SCRIPT_DIR/tool-versions.yaml")"
ACTUAL_TINYTEX_YEAR="$($TL_MGR --version | awk '/TeX Live/ {print $NF; exit}')"
if [[ "$ACTUAL_TINYTEX_YEAR" != "$EXPECTED_TINYTEX_YEAR" ]]; then
  printf 'TinyTeX version mismatch: expected TeX Live %s, found %s\n' "$EXPECTED_TINYTEX_YEAR" "$ACTUAL_TINYTEX_YEAR" >&2
  exit 1
fi
EXPECTED_TL_MGR_REVISION="$(awk '$1 == "tinytex_tlmgr_revision:" {print $2}' "$SCRIPT_DIR/tool-versions.yaml")"
ACTUAL_TL_MGR_REVISION="$($TL_MGR --version | awk '/tlmgr revision/ {print $3; exit}')"
if [[ -n "$EXPECTED_TL_MGR_REVISION" && "$ACTUAL_TL_MGR_REVISION" != "$EXPECTED_TL_MGR_REVISION" ]]; then
  printf 'TinyTeX tlmgr revision mismatch: expected %s, found %s\n' "$EXPECTED_TL_MGR_REVISION" "$ACTUAL_TL_MGR_REVISION" >&2
  exit 1
fi

SOURCE_DIR="$FRAMEWORK_DIR/versions/$VERSION/source"
VERSION_FILE="$FRAMEWORK_DIR/versions/$VERSION/VERSION.yaml"
OUTPUT_DIR="$FRAMEWORK_DIR/versions/$VERSION/output"
DERIVED_DIR="$FRAMEWORK_DIR/build-output/$VERSION"
ASSEMBLED_FILE="$DERIVED_DIR/reference-guide-$VERSION.assembled.md"
ASSEMBLY_METADATA="$DERIVED_DIR/reference-guide-$VERSION.assembly.json"
DOCX_OUTPUT="$OUTPUT_DIR/reference-guide-$VERSION.docx"
PDF_OUTPUT="$OUTPUT_DIR/reference-guide-$VERSION.pdf"
OUTPUT_METADATA="$OUTPUT_DIR/reference-guide-$VERSION.outputs.json"

mkdir -p "$DERIVED_DIR" "$OUTPUT_DIR"
if [[ -L "$DERIVED_DIR" || -L "$OUTPUT_DIR" ]]; then
  printf 'derived or output directory must not be a symlink\n' >&2
  exit 1
fi
python3 "$SCRIPT_DIR/validate_reference_guide.py" "$SOURCE_DIR" "$VERSION_FILE" --release-tag "framework-$VERSION"
python3 "$SCRIPT_DIR/assemble_reference_guide.py" "$SOURCE_DIR" "$VERSION_FILE" "$ASSEMBLED_FILE" "$ASSEMBLY_METADATA"

RENDER_DIR="$(mktemp -d "$DERIVED_DIR/.render.XXXXXX")"
cleanup() {
  rm -rf "$RENDER_DIR"
}
trap cleanup EXIT
RENDER_INPUT="$RENDER_DIR/reference-guide-$VERSION.assembled.md"
RENDER_DOCX="$RENDER_DIR/reference-guide-$VERSION.docx"
RENDER_PDF="$RENDER_DIR/reference-guide-$VERSION.pdf"
RENDER_METADATA="$RENDER_DIR/reference-guide-$VERSION.outputs.json"
cp "$ASSEMBLED_FILE" "$RENDER_INPUT"

pushd "$RENDER_DIR" >/dev/null
quarto render "$(basename "$RENDER_INPUT")" --to docx --output "$(basename "$RENDER_DOCX")"
quarto render "$(basename "$RENDER_INPUT")" --to pdf --output "$(basename "$RENDER_PDF")"
popd >/dev/null

python3 "$SCRIPT_DIR/verify_outputs.py" "$SOURCE_DIR" "$VERSION_FILE" "$RENDER_INPUT" "$RENDER_DOCX" "$RENDER_PDF" "$RENDER_METADATA" --allow-missing-metadata
rm -f "$DOCX_OUTPUT" "$PDF_OUTPUT" "$OUTPUT_METADATA"
mv "$RENDER_DOCX" "$DOCX_OUTPUT"
mv "$RENDER_PDF" "$PDF_OUTPUT"
mv "$RENDER_METADATA" "$OUTPUT_METADATA"

printf 'rendered %s and %s\n' "$DOCX_OUTPUT" "$PDF_OUTPUT"
