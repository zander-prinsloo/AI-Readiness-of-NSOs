---
date: 2026-08-18
title: "Develop Global NSO AI-Readiness Survey"
status: completed
scope: "Standard"
task-type: "Measurement/Classification"
brainstorm: "../brainstorms/2026-08-18-global-nso-ai-readiness-survey.md"
language: "Python"
estimated-effort: "medium"
branch: "research/global-nso-ai-readiness-survey"
phases: 5
completed-date: 2026-08-18
completed-phases: [1, 2, 3, 4, 5]
current-phase: 5
tags: [research, measurement, survey, ai-readiness, spi, cross-country-comparability]
---
<!-- Created: 2026-08-18 -->

# Plan: Develop Global NSO AI-Readiness Survey

## Objective

Convert the approved global-survey scoping decisions into a field-testable,
NSO-level instrument rooted in the 12-dimension AI-readiness framework and
conceptually aligned with, but analytically separate from, the World Bank
Statistical Performance Indicators (SPI). The baseline is one unscored gateway
with two parts and 12 scored candidate questions, designed for one moderately
informed respondent and a target completion time of 10 to 20 minutes.

The diagnostic profile is the primary output. An equal-weight overall score is
a secondary summary and must not obscure item-level gaps, applicability states,
or the distinction between formal readiness and AI adoption. The final number
of questions remains open until cognitive testing and burden review are
complete.

## Current Baseline

- G1 asks about organizational AI activity: no activity, planning or early
  exploration, active development or piloting, or production use.
- G2 asks about staff use of AI tools, including personal/unapproved and
  enterprise-provided tools. G2 is reported as an unscored adoption and
  governance profile.
- Q1-Q12 cover every AI-readiness dimension, with two questions for Skills and
  Capacity: organizational AI-literacy training/guidance and specialized
  in-house expertise.
- Q8-Q11 refer to a respondent-selected suitable public data product, named but
  not linked. Product-dependent questions remain applicable; respondents should
  choose an available product rather than skip them.
- `Unknown` and `Not applicable` are distinct where relevant and excluded from
  the score denominator.
- The source framework's A-D scoring precedent maps the simplified ordered
  response levels provisionally to 0, 1, 2, and 3. This mapping remains subject
  to cognitive and measurement review.

## Scope Boundaries

Included:

- question wording and response anchors for G1, G2, and Q1-Q12;
- AI-framework and SPI question-level crosswalks;
- applicability, missingness, scoring, and profile rules;
- cognitive-testing and burden-measurement protocol;
- measurement-integrity, sensitivity, provenance, and comparability artifacts;
- a versioned draft instrument suitable for UN-supported review.

Excluded from this plan:

- combining AI-readiness results with SPI into one index;
- public country ranking or the UN Statistical Commission report itself;
- the intensive country assessment instrument and expert-led assessment process;
- production survey administration, translation, or global dissemination before
  the draft passes cognitive testing and approval gates.

## Implementation Phases

### Phase 1: Establish evidence and crosswalk authority

#### 1. Verify framework and SPI sources

- **Files:** `framework/versions/v0.1.0/source/`, `.cg-docs/research/evidence/provenance-ledger.yaml`, `.cg-docs/research/evidence/claim-evidence-matrix.yaml`, `global-survey/crosswalk/ai-readiness-spi-crosswalk.md`
- **Details:** Treat the versioned AI-readiness Markdown as the local authority.
  Identify and record the authoritative SPI framework vintage, framework page,
  indicator metadata, methodology, coverage, and reuse/citation conditions.
  Mark SPI materials as external opt-in evidence and record source identifiers,
  URLs, retrieval dates, locators, and verification status. Build a question-level
  crosswalk for each candidate item: AI pillar/dimension, SPI pillar/dimension,
  relationship type, observable versus self-reported status, and whether the
  item is a direct elaboration, enabling condition, service-channel measure, or
  emerging frontier.
- **Test Scenarios:** Every substantive SPI claim has a resolvable source and
  locator; no claim treats SPI as an NSO-only measure; every Q1-Q12 item has an
  AI-framework mapping; unmapped or uncertain relationships are explicitly
  marked rather than inferred.
- **Tests:** YAML/schema validation; source-link and locator review; matrix
  completeness check; crosswalk review against the 12 source dimension files.
- **Acceptance criteria:** A reviewer can trace every candidate question to an
  authoritative AI-framework location and a verified or explicitly unverified
  SPI relationship without relying on undocumented assumptions.

### Phase 2: Refine the candidate instrument

#### 2. Finalize candidate wording and response structures

- **Files:** `.cg-docs/research/scoping/global-nso-ai-readiness-survey-question-matrix.md`, `global-survey/instrument/global-nso-ai-readiness-survey-draft.md`, `global-survey/instrument/response-codes.yaml`, `.cg-docs/research/normative-decisions/global-nso-ai-readiness-survey.md`
- **Details:** Convert the current matrix into a respondent-facing draft while
  preserving the approved design. Keep Q1 focused on formal strategy; Q2 on
  formal AI-specific legal/privacy guidance known and followed by staff; Q3 on
  organizational AI-literacy training or guidance; Q4 on specialized in-house
  expertise; Q5 on current technical capacity from unreliable infrastructure to
  secure end-to-end deployment and monitoring; Q6 on no funding through
  sustained lifecycle funding; and Q7 on AI-specific partnerships. Keep Q8-Q11
  product-specific and Q12 activity-dependent. Define plain-language response
  labels, item-specific factual options where maturity labels are unsuitable,
  `Unknown`, `Not applicable`, optional evidence fields, and respondent
  instructions for selecting a suitable product.
- **Test Scenarios:** A moderately informed respondent can answer without an
  expert interviewer; Q8-Q11 use the same named product; non-adopters still
  answer foundational items; only genuinely activity-dependent items route to
  `Not applicable`; G2 is not scored or duplicated; labels remain ordered and
  translatable.
- **Tests:** Structured response-code validation; applicability-routing table;
  duplicate-construct review; plain-language and translation-readiness review;
  manual completion walkthrough with a simulated moderately informed respondent.
- **Acceptance criteria:** The draft instrument is internally consistent, all
  12 scored candidates have one response rule, G1/G2 routing is explicit, and
  no candidate silently changes the measurement object from the NSO to the
  wider national statistical system.

### Phase 3: Prepare cognitive testing

#### 3. Create the cognitive-testing protocol

- **Files:** `global-survey/testing/cognitive-test-protocol.md`, `global-survey/testing/respondent-feedback-template.md`, `global-survey/testing/burden-log.csv`
- **Details:** Define purposive testing with moderately informed respondents
  from varied NSO contexts and roles. Define how to record completion time,
  item-level time, comprehension, interpretation problems, uncertainty, skipped
  items, product-selection difficulty, and whether respondents distinguish G1
  from G2. Use think-aloud or retrospective probing where feasible. Do not
  treat a small cognitive sample as representative prevalence evidence; use it
  to identify wording, routing, and burden failures after the full five-phase
  package is complete.
- **Test Scenarios:** Respondent interprets “formal strategy,” “AI-specific
  guidance,” “structured training,” “specialized in-house expertise,” and
  “secure end-to-end capacity” consistently; product-dependent questions remain
  answerable; G2 does not duplicate a scored construct; Q12 is understandable
  even for non-adopters.
- **Tests:** Timed completion; structured comprehension probes; item nonresponse
  review; response-distribution and ceiling/floor review when pilot data exist.
- **Acceptance criteria:** A dated protocol, feedback template, and burden-log
  structure are ready for use after the full five-phase package is complete.
  No respondent findings or field-validity claims are implied at this stage.

### Phase 4: Specify scoring and measurement integrity

#### 4. Implement and validate the scoring specification

- **Files:** `global-survey/scoring/scoring-specification.md`, `global-survey/scoring/score_survey.py`, `global-survey/scoring/tests/test_score_survey.py`, `.cg-docs/research/measurement/weighting-sensitivity.yaml`, `.cg-docs/research/vintages/global-nso-ai-readiness-survey-vintage-manifest.yaml`
- **Details:** Implement transparent item-level scoring for the final approved
  candidate set. Use the approved equal-weight baseline only for substantive
  Q1-Q12 responses, exclude `Unknown` and `Not applicable` from denominators,
  report item and pillar profiles before the overall score, and keep G2 outside
  the readiness score as an adoption/governance profile. Preserve the source
  framework's 0-1-2-3 precedent only after confirming that simplified response
  categories remain ordered and comparable. Document minimum response coverage,
  score suppression or caveats for sparse responses, and how future question
  additions/removals change the denominator.
- **Test Scenarios:** All-low, all-high, mixed, missing, unknown, and
  not-applicable responses; non-adopter with strong data-product readiness;
  adopter with weak governance; G2 present but not scored; product questions
  answered for one named product; denominator changes after item exclusion.
- **Tests:** Deterministic unit tests; hand-calculated fixture comparisons;
  invalid-code and impossible-routing tests; equal-weight arithmetic checks;
  sensitivity analysis over plausible item inclusion and aggregation choices;
  vintage-manifest validation for future waves.
- **Acceptance criteria:** Scores are reproducible, missingness cannot silently
  become low readiness, G2 cannot inflate the readiness score, item profiles
  remain available, and the weighting-sensitivity artifact documents the effect
  of plausible measurement alternatives.

### Phase 5: Approve and package the field-testable instrument

#### 5. Package the pre-test draft release

- **Files:** `global-survey/instrument/global-nso-ai-readiness-survey-draft.md`, `global-survey/README.md`, `global-survey/crosswalk/ai-readiness-spi-crosswalk.md`, `.cg-docs/research/scoping/global-nso-ai-readiness-survey.md`, `.cg-docs/research/normative-decisions/global-nso-ai-readiness-survey.md`, `.cg-docs/research/evidence/`, `.cg-docs/research/measurement/`, `.cg-docs/research/vintages/`
  **Details:** Package the instrument, response codes, crosswalk, scoring
  specification, provenance ledger, testing protocol, and comparability
  metadata as a coherent pre-test draft. Preserve the open status of Q12's
  final fielding treatment, sparse-score publication thresholds, and any other
  choices deliberately deferred to post-package cognitive testing. Document
  all decisions already made with dated decision IDs. Keep public reporting
  aggregate-first and analytically separate from SPI. Do not publish
  country-level rankings or claim field validity before the later testing and
  approval gate.
- **Test Scenarios:** A clean reviewer checkout contains all referenced files;
  links resolve; the instrument and code use identical response codes;
  crosswalk dimensions match the final question set; unresolved claims and
  decisions are visibly flagged; future-wave change points are documented.
- **Tests:** Markdown/link checks; YAML/CSV schema checks; clean-room scoring
  run on fixtures; provenance spot-check; final measurement-integrity review.
- **Acceptance criteria:** The pre-test draft is ready for human cognitive
  testing, with a complete question-level crosswalk, explicit scoring and
  applicability rules, testing materials, and no unrecorded normative choices.

## Testing Strategy

- **P0 evidence provenance:** Verify every substantive methodological or SPI
  claim against a source ledger and claim-evidence matrix. Do not fabricate
  SPI vintages, indicator definitions, locators, or coverage claims.
- **P0 comparability:** Harmonize response definitions, product-reference rules,
  applicability, and score denominators before any cross-country comparison.
  Maintain a vintage manifest for later waves and attribute definition,
  coverage, and method changes.
- **P0 measurement integrity:** Keep the measurement object at NSO level;
  exclude G2 from the readiness score; distinguish adoption from readiness;
  preserve `Unknown` and `Not applicable`; and report item profiles before the
  headline score.
- **P0 normative gate:** Check each scoring, threshold, aggregation,
  applicability, disclosure, and publication choice against the per-study
  normative register. Add a new decision ID before committing any uncovered
  consequential choice.
- **P0 randomness:** The initial cognitive sample is purposive and does not
  require random selection. If random assignment, sampling, or bootstrap
  sensitivity is introduced, set and record an explicit seed immediately before
  each random operation and log it in the research results manifest.
- **P1 scoring:** Test sparse-response handling, denominator logic, invalid
  response codes, and score suppression/caveat rules before any aggregate is
  computed.
- **P2 usability:** Prepare the protocol for later testing of translation
  readiness, respondent burden, accessibility, product selection, and
  comprehension across varied NSO contexts. Do not claim these checks passed
  before respondents complete the protocol.

## Normative Decisions

The plan relies on the existing decisions in
`.cg-docs/research/normative-decisions/global-nso-ai-readiness-survey.md`,
including:

- NSO-only measurement object and aggregate-first public output;
- G1/G2 gateway structure and unscored G2 adoption/governance profile;
- one candidate per AI dimension, two Skills and Capacity items;
- simplified ordered response levels, with relevant `Unknown` and
  `Not applicable` states;
- respondent-selected public product for Q8-Q11;
- equal-weight secondary score, analytically separate from SPI;
- current technical-capacity and lifecycle-funding response anchors;
- no fixed final question count before burden and cognitive testing.

The plan does not commit to unresolved choices about the final question set,
Q12's final fielding treatment, sparse-response publication thresholds, or the
exact scoring treatment of any item whose response structure changes during
post-package testing. Those choices require explicit register entries before
fielding or publication.

## Deliverables

1. Verified AI-framework/SPI evidence and question-level crosswalk.
2. Field-testable global NSO survey draft with G1, G2, and Q1-Q12.
3. Response-code and applicability specification.
4. Cognitive-testing protocol, feedback log, and burden evidence.
5. Deterministic scoring specification and tests.
6. Weighting-sensitivity and vintage-comparability artifacts.
7. Pre-test draft package ready for human cognitive testing and later expert and
  UN-supported review.

## Handoff

After this plan is accepted, use `/cr-work` to execute the evidence, instrument,
testing, and scoring phases. Use `/cg-plan-review` first if an independent plan
critique is desired; use `@cg-roadmap` separately to link this plan to roadmap
work.