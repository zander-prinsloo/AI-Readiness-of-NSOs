---
created: "2026-08-18"
title: "SPI-Grounded AI-Readiness Partner Deck"
---

# Partner Deck

This directory contains the reproducible Quarto RevealJS source for the
SPI-grounded AI-readiness partner deck.

## Render

From the repository root:

```sh
make presentation-render
```

Or render the source directly:

```sh
quarto render presentation/spi-ai-readiness-partner-deck.qmd
```

The rendered HTML is written under `presentation/_site/` and is self-contained
for offline review.

## Versioning

`VERSION.yaml` is the canonical version record for this presentation. The
current presentation is `v0.1.0`, aligned with framework `v0.1.0`. The version
is also recorded in the QMD metadata and shown discreetly on the title slide.

Substantive presentation revisions should update `VERSION.yaml`, the QMD
metadata, and the rendered HTML together. Keep the framework version field
separate when a presentation revision uses an earlier or later framework
snapshot.

## Source Of Truth

- `slide-storyboard.md` is the content and visual storyboard.
- `spi-ai-readiness-partner-deck.qmd` is the RevealJS composition.
- `styles.scss` is the visual theme.
- `references.md` and the repository evidence artifacts govern substantive claims.
