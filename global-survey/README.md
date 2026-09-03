---
created: "2026-08-18"
---

# Global NSO Survey

This sub-directory is the home for the short, global AI-readiness survey aimed at
national statistical offices in UN member states. The design target is about
10 to 20 minutes by one informed NSO respondent; the final number of questions
remains open,
while retaining enough diagnostic value to identify where deeper assessment or
capacity support may be useful.

The survey will be rooted in the AI-readiness framework and aligned/founded in
the World Bank Statistical Performance Indicators (SPI)
framework. It is a screening and comparative instrument, not a substitute for
the [in-depth country assessment](../assessment/README.md).

## Design Status

The pre-test package is complete as a draft. Human cognitive testing is deferred
until after package review. The working scoping record and normative decisions
remain in [.cg-docs/research/scoping/](../.cg-docs/research/scoping/).

## Package Map

- [Draft instrument](instrument/global-nso-ai-readiness-survey-draft.md)
- [Response-code contract](instrument/response-codes.yaml)
- [Executable response contract](instrument/response-codes.json)
- [Scoring specification](scoring/scoring-specification.md)
- [Scoring implementation](scoring/score_survey.py)
- [Scoring tests](scoring/tests/test_score_survey.py)
- [AI-readiness/SPI crosswalk](crosswalk/ai-readiness-spi-crosswalk.md)
- [Cognitive-testing protocol](testing/cognitive-test-protocol.md)
- [Measurement sensitivity](../.cg-docs/research/measurement/weighting-sensitivity.yaml)
- [Vintage manifest](../.cg-docs/research/vintages/global-nso-ai-readiness-survey-vintage-manifest.yaml)

The current scoring implementation is provisional and excludes G1/G2 from the
readiness score. Q12 fielding and sparse-score publication thresholds remain
open for post-package cognitive testing.

## Planned Contents

- survey instrument and response metadata
- question-to-framework crosswalk
- pilot and cognitive-testing materials
- administration, translation, and accessibility guidance
- versioned outputs and documentation of comparability changes

The question matrix remains the working design record; the instrument and
scoring files are draft artifacts, not field-valid results.