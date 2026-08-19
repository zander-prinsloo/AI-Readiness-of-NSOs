---
date: "2026-08-18"
title: "SPI-Grounded AI-Readiness Partner Deck"
status: completed
completed-date: "2026-08-18"
current-phase: 6
completed-phases: [1, 2, 3, 4, 5, 6]
scope: "Standard"
task-type: "Research Scoping"
brainstorm: ".cg-docs/brainstorms/2026-08-18-spi-ai-readiness-partner-deck.md"
language: "Quarto/SCSS"
estimated-effort: "large"
phases: 6
tags: [research, presentation, revealjs, ai-readiness, spi]
branch: "research/global-nso-ai-readiness-survey"
---

# Plan: SPI-Grounded AI-Readiness Partner Deck

## Objective

Create a polished, generic, ten-slide Quarto RevealJS presentation for senior
NSO leaders, international and development partners, and World Bank operational
and technical units. The deck will explain AI as a driving force for statistical
performance, use the SPI statistical-performance value chain as its conceptual
anchor, and introduce the v0.1.0 AI-Readiness Assessment as a two-pillar,
twelve-dimension diagnostic layer for responsible implementation.

The deck is informative and showcase-oriented. It should create interest in
collaboration or implementation without asking viewers for a formal decision or
specific commitment.

## Current Baseline

- The approved narrative and visual decisions are recorded in the [brainstorm](../brainstorms/2026-08-18-spi-ai-readiness-partner-deck.md).
- The approved communication choices are recorded in the [normative-decision register](../research/normative-decisions/spi-ai-readiness-partner-deck.md).
- The authoritative AI framework source is the versioned Markdown package under `framework/versions/v0.1.0/source/`.
- The SPI evidence is external-opt-in and currently lacks captured web hashes or local source snapshots in the provenance ledger; this must be resolved before final sharing.
- No existing Quarto presentation, RevealJS theme, presentation-specific code, or research specification memo exists.
- Quarto 1.9.37 is available at `/usr/local/bin/quarto`.
- The current worktree contains unrelated uncommitted research artifacts; implementation must preserve them.

## Scope Boundaries

- Produce exactly ten visible slides, including the title/opening slide.
- Keep the narrative generic; do not include a country case, country score, or confidential assessment evidence.
- Use the SPI for conceptual grounding and complementarity; do not present AI readiness as a sixth SPI pillar, an official SPI component, or a combined index.
- Lead with opportunity and include shadow-AI adoption as a concise reason that readiness matters; do not turn the deck into a limitations presentation.
- Use a PIP-inspired World Bank palette and data-product visual language, without claiming formal co-branding.
- Avoid vendor-specific technology claims unless they are necessary to explain a durable capability.
- Do not add randomized analysis, estimation, model fitting, or causal claims. No seed or estimation manifest is required for this presentation-only task.

## Implementation Phases

### Phase 1: Freeze evidence and claim authority

- **Files:** `.cg-docs/research/evidence/provenance-ledger.yaml`, `.cg-docs/research/evidence/claim-evidence-matrix.yaml`, `.cg-docs/research/evidence/converted/`, `presentation/references.md`.
- **Details:** Verify the authoritative SPI page vintage and five-pillar terminology; capture a dated local snapshot or reproducible retrieval record for each external SPI source used; record hashes and locators in the provenance ledger; add deck-specific verified claims for the SPI value chain, the AI framework's two pillars, twelve dimensions, and in-depth assessment process. Create `presentation/references.md` as the human-readable source index used by the deck's notes and final review.
- **Test Scenarios:** Every substantive claim planned for a visible slide has a verified claim ID; every claim ID points to a source and locator; external sources are explicitly marked `external-opt-in`; no unverified SPI claim appears in the manuscript.
- **Acceptance criteria:** A reviewer can trace every substantive SPI or framework statement from the rendered deck to a verified claim and then to an authoritative source. The source record includes retrieval date, origin, original path or URL, and hash where technically possible.

### Phase 2: Write the slide manuscript and storyboard

- **Files:** `presentation/slide-storyboard.md`.
- **Details:** Translate the approved ten-slide story into slide-level copy, speaker notes, visual objective, layout direction, and claim IDs. Keep each slide to one core message. The working sequence is:

  1. **Statistical performance is entering an AI-mediated era:** AI changes how statistics are produced, found, understood, and used.
  2. **AI can move the performance frontier:** efficiency, timeliness, accessibility, analytical reach, and new sources.
  3. **The SPI gives us the right frame:** Data Infrastructure, Data Sources, Data Products, Data Services, and Data Use.
  4. **AI touches the whole chain:** AI for Data and Data for AI mapped across the SPI value chain.
  5. **Readiness determines the outcome:** opportunity-led framing with shadow AI as the concise risk signal.
  6. **AI readiness is a diagnostic layer:** explain the relationship between realized performance and enabling conditions.
  7. **Two pillars organize the assessment:** Institutional Readiness for AI Adoption and Readiness of Data Products and Services for AI.
  8. **Twelve dimensions make readiness actionable:** display all six dimensions under each pillar.
  9. **Assessment turns diagnosis into action:** show expert-led evidence, maturity, gaps, priorities, and improvement pathways.
  10. **From readiness to results:** connect assessment insights to operations that build AI readiness and statistical capacity, translating diagnosis into tangible improvements in NSOs. The framework has already been piloted with NISR in Rwanda.

- **Test Scenarios:** The storyboard has exactly ten slide records; each slide has one message, a visual treatment, source IDs, and notes; the 12 dimensions match the v0.1.0 source titles; no slide implies a combined SPI-AI score or formal SPI integration.
- **Acceptance criteria:** The manuscript can be reviewed independently of HTML/CSS and is approved as the content source before visual polish begins.

### Phase 3: Scaffold the reproducible RevealJS project

- **Files:** `presentation/_quarto.yml`, `presentation/spi-ai-readiness-partner-deck.qmd`, `presentation/styles.scss`, `presentation/custom.html` if needed, `presentation/assets/`, `presentation/README.md`, `Makefile`.
- **Details:** Create a self-contained Quarto presentation project. Configure RevealJS with a 16:9 canvas, slide numbering, accessible contrast, non-incremental default content, speaker notes, and deterministic output. Add a `presentation-render` Make target that renders the deck using relative paths. Keep the QMD as the composition layer and SCSS as the theme layer.
- **Visual system:** Use a PIP-inspired palette with deep navy ink, pale blue institutional surfaces, warm sand data-product surfaces, teal connective accents, amber opportunity highlights, and a restrained coral risk signal. Use a purposeful sans-serif display/body pairing with a monospace accent only for machine-access or technical labels. Use generous whitespace, thin rules, short labels, and no nested card grids.
- **Design rules:** Use CSS classes for title, inverse, value-chain, taxonomy, pathway, and closing slides. Use HTML/CSS diagrams for the SPI chain and two-pillar taxonomy so text remains crisp and responsive. Keep motion limited to page-load reveals and one meaningful value-chain sequence. Provide visible source footers or unobtrusive citation markers without turning slides into reference pages.
- **Test Scenarios:** `quarto render presentation/spi-ai-readiness-partner-deck.qmd` succeeds from the repository root; generated HTML contains exactly ten slide sections; no external font, image, or script dependency is required for the core deck to render offline; all local asset paths resolve.
- **Acceptance criteria:** Opening the generated HTML presents a coherent, branded RevealJS deck with no missing assets, overflow, or unstyled fallback content.

### Phase 4: Implement the ten-slide composition

- **Files:** `presentation/spi-ai-readiness-partner-deck.qmd`, `presentation/styles.scss`, `presentation/custom.html` if required, `presentation/assets/`.
- **Details:** Implement each storyboard record with concise visible copy, speaker notes, and claim markers. Build the central visuals as follows:

  - Slide 1: bold title treatment with a compact statistical-system signal, not a generic AI hero.
  - Slide 2: opportunity constellation or five-part performance frontier with one highlighted outcome line.
  - Slide 3: horizontal SPI value-chain diagram with Data Use visually treated as the purpose and the other pillars as enabling stages.
  - Slide 4: split-channel diagram showing AI for Data moving through production and Data for AI improving machine discovery and use.
  - Slide 5: opportunity path with a narrow coral shadow-AI warning rail; keep the risk subordinate to the opportunity message.
  - Slide 6: layered diagnostic graphic distinguishing statistical performance, AI readiness, and responsible adoption.
  - Slide 7: two-pillar reveal using pale blue and warm sand fields.
  - Slide 8: complete 12-dimension taxonomy with readable grouping, not a dense table.
  - Slide 9: assessment journey from evidence and expert dialogue to maturity, priorities, and improvement pathways.
  - Slide 10: calm closing slide titled **From Readiness to Results**, showing the connection from assessment insight to operations, capacity building, and tangible impact in NSOs. Mention the NISR Rwanda pilot as an early demonstration of the work moving into practice.

- **Test Scenarios:** All slide headings and dimension names remain readable at the default viewport; notes contain no unsupported claims; slide 8 includes exactly six dimensions per pillar; visible wording preserves the distinction between readiness, adoption, and statistical performance.
- **Acceptance criteria:** The deck reads as one argument from slide 1 to slide 10, with visual variety that supports the story rather than decorative variation.

### Phase 5: Render and run executable checks

- **Files:** `presentation/_quarto.yml`, `presentation/spi-ai-readiness-partner-deck.qmd`, `presentation/styles.scss`, `presentation/README.md`, `Makefile`.
- **Details:** Render to a controlled output directory and run structural checks before visual review. Add a lightweight documented check for slide count, missing local assets, unresolved placeholder text, and the presence of source markers. Use `quarto check` if needed to document the local Quarto environment.
- **Commands:**

  ```sh
  make presentation-render
  quarto render presentation/spi-ai-readiness-partner-deck.qmd
  grep -E -n "TODO|TBD|PLACEHOLDER|lorem|ipsum" presentation/spi-ai-readiness-partner-deck.qmd presentation/styles.scss
  ```

- **Research integrity checks:**
  - **P0 evidence:** Every substantive SPI and framework claim is linked to a verified claim-evidence entry; no fabricated citation or locator is introduced.
  - **P0 reproducibility:** All paths are relative and the rendered deck can be rebuilt from the repository root.
  - **P0 randomness:** No randomized code is used; seed enforcement is therefore not applicable and must be documented as not applicable rather than silently omitted.
  - **P0 specification logging:** No estimation or specification search is performed; the results manifest is not used.
  - **P1 identification:** No causal identification claim is made; identification diagnostics are not applicable.
- **Acceptance criteria:** Render and structural checks pass with no unresolved placeholders, missing assets, or claim-source gaps.

### Phase 6: Visual inspection, accessibility, and release review

- **Files:** `presentation/spi-ai-readiness-partner-deck.html` or controlled rendered output, `presentation/README.md`, `.cg-docs/research/evidence/`, `.cg-docs/work-reports/` if the execution workflow requests it.
- **Details:** Inspect the rendered deck with browser screenshots at desktop and laptop-sized viewports. Check title hierarchy, contrast, font rendering, diagram legibility, line wrapping, citation visibility, slide count, transitions, and navigation. Verify that no text overlaps or is clipped, especially on the 12-dimension taxonomy and value-chain diagrams. Confirm that the deck remains usable without speaker notes and that notes provide context without carrying unsupported claims.
- **Test Scenarios:** Desktop 16:9 at 1920x1080; laptop-sized viewport; forward and backward navigation through all slides; print or PDF export check if supported by local Quarto; offline reload of the rendered HTML.
- **Acceptance criteria:** No clipped or overlapping content; readable typography and contrast across tested viewports; coherent visual rhythm; exactly ten slides; all citations and notes resolve; the final deck is suitable for partner circulation.

## Normative Decisions

The plan relies on the following explicitly recorded decisions:

- **ND-spi-ai-readiness-partner-deck-001:** AI is framed as a driving force for statistical performance, with readiness as the condition for responsible gains.
- **ND-spi-ai-readiness-partner-deck-002:** The audience is a balanced coalition of NSO leadership, international/development partners, and World Bank operational/technical units.
- **ND-spi-ai-readiness-partner-deck-003:** The narrative is opportunity-led, with shadow AI as the principal risk signal.
- **ND-spi-ai-readiness-partner-deck-004:** Limitations are not foregrounded; v0.1.0 status is treated as concise context only.
- **ND-spi-ai-readiness-partner-deck-005:** The SPI statistical-performance value chain is the comparison baseline.
- **ND-spi-ai-readiness-partner-deck-006:** The two pillars and twelve dimensions are the core country-assessment exposition.
- **ND-spi-ai-readiness-partner-deck-007:** The deck is an informative showcase with an open invitation, not a formal request.
- **ND-spi-ai-readiness-partner-deck-008:** The presentation remains generic and includes no country case.
- **ND-spi-ai-readiness-partner-deck-009:** The output is a professionally designed Quarto RevealJS deck using a PIP-inspired World Bank visual system.

All decisions are recorded in [the deck's normative register](../research/normative-decisions/spi-ai-readiness-partner-deck.md). Any later choice that changes audience interpretation, risk emphasis, comparison baseline, or framework representation requires a new register entry before implementation proceeds.

## Research Context and Gaps

- No `.cg-docs/research/specifications/` artifacts exist, and no estimator, derivation, seed, or causal-identification history applies.
- The external SPI evidence entries are currently marked verified but have null hashes and no local snapshots. Phase 1 must close that provenance gap before the deck is circulated.
- The framework version metadata says `status: draft`; the deck should use “v0.1.0 framework” as a versioned source label and avoid language implying a finalized global ranking.

## Plan Self-Review

- **Task type:** Research Scoping, entering the Communicate and Maintain stages; the plan is organized around evidence, narrative, implementation, and verification rather than estimation.
- **P0 enforcement:** Evidence provenance and reproducible rendering are explicit; seed, specification, derivation, and identification checks are marked not applicable with reasons.
- **Acceptance criteria:** Each phase has executable or inspectable tests, and the final phase includes desktop/laptop visual inspection.
- **Normative coverage:** All framing and output decisions committed by the plan are linked to resolved decision IDs.
- **Scope control:** No country data, no combined SPI-AI index, no unsupported AI impact statistics, and no unrelated framework refactoring are included.

## Handoff

Plan saved. Next options:

1. `/cr-work` — Implement the RevealJS deck plan.
2. `/cg-plan-review` — Have a critic review the plan before implementation.
3. `@cg-roadmap` — Link the plan to a roadmap feature.
