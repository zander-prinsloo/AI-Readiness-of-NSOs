---
created: "2026-09-02"
study: "ai-readiness-summary-presentation"
status: "scoping"
---

# Scoping Memo: AI-Readiness Summary Presentation

## Problem framing

### Policy or measurement question

How can the AI-Readiness Assessment Framework v0.1.0 and its in-depth assessment be communicated to leadership and technical colleagues in a shorter, more accessible PowerPoint without changing the framework's structure, concepts, questions, scoring logic, or action pathways?

### Intended decision context

The presentation is intended to support shared understanding, discussion, and preparation for applying the assessment. It should help decision-makers see the framework's logic, understand what each dimension examines, and connect assessment results to practical action. It is a communication artifact, not a replacement for the authoritative assessment instrument.

### Stakeholders affected by presentation choices

- NSO leadership and senior decision-makers who need a clear institutional picture.
- Technical and methodological staff who need fidelity to the dimensions, questions, and scoring rules.
- Interviewers or facilitators who may use the presentation to explain the assessment process.
- Organizations assessed by the framework, whose readiness and maturity should not be overstated by simplified language.

### Target population and unit of analysis

The substantive unit of analysis is a national statistical organization. The communication audience is the user's boss and colleagues; their exact mix of leadership, policy, methodological, and technical roles is not yet specified.

### Time horizon and comparability constraints

The source is the maintained framework version v0.1.0. The presentation must be traceable to that vintage and should not imply that emerging concepts, especially agentic AI access, are settled or directly comparable across organizations unless the source supports that claim.

### Source and output boundary

The authoritative source is the versioned Markdown package under `framework/versions/v0.1.0/source/`, ordered by `reference-guide-manifest.json`. The in-depth assessment entry point confirms that the assessment form, dimensions, scoring rules, and guidance are maintained in that package. The planned output is a PowerPoint summary with the same eight-section sequence as the framework and two slides for each of the 12 dimensions: an accessible synthesis slide followed by a question slide.

## Competing conceptual frames

### Frame A: Reader-first guided summary

- Prioritizes comprehension, narrative flow, and leadership usability.
- Makes the purpose, two-pillar logic, and practical implications visible early.
- Makes detailed caveats and source-level wording less visible unless deliberately retained in notes or callouts.
- Most likely to shift emphasis toward a small number of memorable messages and away from exhaustive textual fidelity.

### Frame B: Audit-faithful condensed reference

- Prioritizes one-to-one traceability to the framework's sections, dimensions, questions, and scoring rules.
- Makes coverage, terminology, and source alignment visible.
- Makes the deck denser and less immediately approachable, especially for the question slides.
- Most likely to preserve nuance and comparability but reduce room for visual storytelling.

The user's stated requirement to preserve the framework's structure and ideas while making the material manageable implies a hybrid: Frame A for explanatory slides, constrained by the fidelity requirements of Frame B. The approved design uses reader-first synthesis slides and question slides that compress long prompts only when necessary, preserving each question's topic and intent through grouped wording and a source crosswalk.

## Theory priors

- The framework's two-pillar distinction is the main organizing logic: institutional capacity to adopt AI and the readiness of data products to serve AI.
- Readiness, adoption, and maturity are related but distinct; simplifying language must not collapse them into a single claim.
- A dimension summary should synthesize the dimension description and its questions rather than paraphrase one paragraph in isolation.
- Questions are assessment prompts, not findings about any particular NSO.
- A score is an aggregation of structured responses and should not be presented as a complete diagnosis without the associated dimension-level evidence and action interpretation.

## Success criteria

### Substantive

The deck enables a non-specialist but policy-literate audience to explain the framework's purpose, two pillars, 12 dimensions, assessment process, scoring, and pathways to action.

### Communication

Each slide has one clear message, uses plain language, and maintains the exact eight-section sequence. Each dimension receives one synthesis slide and one slide containing the actual assessment questions.

### Integrity

All substantive claims, labels, question wording, score interpretation, and pathway logic are traceable to the v0.1.0 source package. Simplifications do not introduce unsupported rankings, targets, or claims about an assessed organization.

### Reproducibility

The source version, manifest order, presentation-generation method, and any manually approved wording decisions are recorded. The final PowerPoint is generated from repository-relative inputs and is accompanied by a concise content map or source crosswalk.

## Confirmed presentation decisions

See `.cg-docs/research/normative-decisions/ai-readiness-summary-presentation.md`.

- Framing: neutral and explanatory, focused on faithful understanding rather than shortcomings or action priorities.
- Caveats: no separate caveat layer; preserve necessary framework distinctions in context.
- Comparison: framework-internal only, with no external comparisons or organizational rankings.
- Decision owner: Zander Prinsloo, DECDA. The owner is recorded for provenance and will not appear on the slides.
