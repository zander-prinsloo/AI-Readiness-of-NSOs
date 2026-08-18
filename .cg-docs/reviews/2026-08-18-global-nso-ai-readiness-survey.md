---
date: 2026-08-18
title: "Global NSO AI-Readiness Survey Package Review"
scope: "Survey plan, instrument, response contract, scoring code/tests, evidence, crosswalk, testing, measurement, and vintage artifacts"
findings:
  P0.1: fixed
  P0.2: fixed
  P0.3: skipped
  P0.4: skipped
  P0.5: skipped
  P1.1: fixed
  P1.2: fixed
  P1.3: fixed
  P1.4: fixed
  P1.5: skipped
  P1.6: skipped
  P1.7: fixed
  P1.8: fixed
  P2.1: open
  P2.2: open
  P2.3: open
  P2.4: open
  P2.5: open
  P3.1: open
---

# Review Findings

## P0 — Blocking

**[P0.1]** [score_survey.py](global-survey/scoring/score_survey.py#L50) — Applicability routing is not enforced. The scorer accepts `Not applicable` for any Q1-Q12 item and never checks G1, despite Q6/Q12 activity-dependent rules in [response-codes.yaml](global-survey/instrument/response-codes.yaml#L47). A non-adopter can therefore receive a substantive Q12 score or omit foundational items, changing denominators silently.

**[P0.2]** [score_survey.py](global-survey/scoring/score_survey.py#L51) — Missing, `Unknown`, and `Not applicable` collapse to the same `None` state. The scoring specification requires these states to remain separately reportable, but the output only exposes substantive counts. This prevents valid response uncertainty from being distinguished from nonresponse or inapplicability.

**[P0.3]** [provenance-ledger.yaml](.cg-docs/research/evidence/provenance-ledger.yaml#L107) — External SPI claims are marked verified while all three external sources have `sha256: null`, no retrieved snapshots, and no converted evidence artifacts. The package cannot independently reproduce the SPI claims from a fixed evidence vintage.

**[P0.4]** [claim-evidence-matrix.yaml](.cg-docs/research/evidence/claim-evidence-matrix.yaml#L5) — Local evidence claims use section labels and quotes, but no `converted_path` or conversion metadata exists and `.cg-docs/research/evidence/converted/` is absent. Under the standard provenance contract, the quoted locators are not resolvable evidence artifacts.

**[P0.5]** [ai-readiness-spi-crosswalk.md](global-survey/crosswalk/ai-readiness-spi-crosswalk.md#L29) — The package claims Q1-Q12 cover the framework dimensions, but Dimension 2.6 Data Licensing is omitted. It is present in the local source ledger and scoping matrix but absent from the crosswalk, response contract, scorer, and denominator. This is a silent mismatch between the claimed construct and measured score.

## P1 — Critical

**[P1.1]** [score_survey.py](global-survey/scoring/score_survey.py#L80) — The scorer treats G2 as one opaque scalar, while [response-codes.yaml](global-survey/instrument/response-codes.yaml#L25) and the instrument define separate use-pattern and governance parts. Governance information can be lost even while the existing tests pass.

**[P1.2]** [response-codes.yaml](global-survey/instrument/response-codes.yaml#L8) — The response registry is not executable as the scorer’s source of truth. The registry defines codes such as `U`, `NA`, and structured G2 codes, while the scorer hard-codes display labels and does not validate G1/G2 values. Instrument, export, and scoring representations can drift.

**[P1.3]** [global-nso-ai-readiness-survey-draft.md](global-survey/instrument/global-nso-ai-readiness-survey-draft.md#L128) — Q8-Q11 require one shared named product, but the scorer accepts no product-reference field and does not enforce that the same product was used. Product choice can therefore vary across responses or items without an audit trail.

**[P1.4]** [score_survey.py](global-survey/scoring/score_survey.py#L61) — A headline score is returned when only one substantive item is present. No `score_eligible`, coverage ratio, or suppression/caveat status is emitted, despite the scoring specification leaving minimum coverage unresolved. Sparse scores can be mistaken for comparable readiness measures.

**[P1.5]** [global-nso-ai-readiness-survey-vintage-manifest.yaml](.cg-docs/research/vintages/global-nso-ai-readiness-survey-vintage-manifest.yaml#L2) — The vintage manifest does not identify hashes or immutable references for the instrument, response contract, scorer, tests, scoring specification, or runtime. Future waves cannot reconstruct the exact package used for a result.

**[P1.6]** [2026-08-18-global-nso-ai-readiness-survey.md](.cg-docs/plans/2026-08-18-global-nso-ai-readiness-survey.md#L43) — The plan is marked completed while the evidence and measurement package still contains unresolved provenance, coverage, routing, and publication-threshold failures. Completion metadata overstates readiness for fielding.

**[P1.7]** [README.md](global-survey/README.md#L21) — The public survey README still says question selection is in scoping and that no scoring rule is approved, although the pre-test package and scoring implementation are complete. It does not link maintainers to the instrument, scorer, tests, protocol, evidence, or measurement artifacts.

**[P1.8]** [ai-readiness-spi-crosswalk.md](global-survey/crosswalk/ai-readiness-spi-crosswalk.md#L18) — Q1-Q12 rows cite local AI-dimension IDs but do not provide per-row SPI source IDs, locators, vintage, or verification status. The crosswalk’s SPI relationships are therefore not question-level traceable.

## P2 — Important

**[P2.1]** [test_score_survey.py](global-survey/scoring/tests/test_score_survey.py#L8) — Test coverage does not exercise the declared contract: no all-low/all-high full fixtures, complete response-scale mapping, impossible routing, G2 structured values, product-reference consistency, missingness distinction, or YAML/code consistency test.

**[P2.2]** [burden-log.csv](global-survey/testing/burden-log.csv#L1) — The protocol requires item-level timing and comprehension evidence, but the burden log stores only session-level total time. The feedback template also lacks explicit uncertainty/skipped fields and separate G2-part fields.

**[P2.3]** [scoring-specification.md](global-survey/scoring/scoring-specification.md#L18) — The ordinal response levels are averaged as equally spaced 0-3 values without validation that the categories support cardinal interpretation. The equal-item baseline also gives the seven institutional items more weight than the five data-product items, while Q3/Q4 double-represent Skills and Capacity. These choices need explicit sensitivity and interpretation safeguards.

**[P2.4]** [work-reports/2026-08-18-global-nso-ai-readiness-survey.md](.cg-docs/work-reports/2026-08-18-global-nso-ai-readiness-survey.md#L31) — The report records focused tests but not the plan’s required link/schema/final measurement-integrity checks, and the active-state `nextCommand` is prose rather than an executable workflow command. Handoff is not fully restartable.

**[P2.5]** [.gitignore](.gitignore#L1) — Python cache files generated by the scorer tests are not ignored. They have appeared as untracked `__pycache__` directories and can pollute future commits.

## P3 — Advisory

**[P3.1]** [ai-readiness-spi-crosswalk.md](global-survey/crosswalk/ai-readiness-spi-crosswalk.md#L27) — Terminology varies between “Catalog”/“catalogue” and “GenAI”/“generative AI.” Choose canonical terms before translation or fielding.

## Agent Availability

`@cg-research-integrity` was not available in the registered agent set and was skipped. The shared standard agents, `@cr-provenance-audit`, and `@cr-measurement-integrity` were dispatched. No derivation files were present, so `@cr-mathematical-verification` was not dispatched.

## Review Notes

The focused scorer tests passed (`4 passed`), and editor diagnostics were clean for the reviewed Python files. The null weighting and cluster-validity artifacts are appropriate for a no-respondent-data draft; they should not be interpreted as evidence of ranking robustness or cluster validity.

No causal-identification, estimation, or random-operation issues were found in scope.
