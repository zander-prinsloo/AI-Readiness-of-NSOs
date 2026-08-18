---
date: "2026-08-18"
title: "Global NSO AI-Readiness Survey Scoring Specification"
status: provisional
version: "0.1.0-draft"
---

# Scoring Specification

## Measurement Object

The score measures reported AI-readiness conditions of the NSO. It does not
measure the wider national statistical system and does not combine with SPI.
G1 and G2 are contextual gateway/profile fields, not readiness items.

## Item Scores

For each substantive Q1-Q12 response:

| Response | Provisional score |
| --- | ---: |
| Not in place | 0 |
| Early or partial | 1 |
| Established | 2 |
| Advanced or systematic | 3 |

`Unknown` and `Not applicable` are non-substantive states. They remain visible
in the response data but are excluded from item, pillar, and overall-score
denominators. Missing item responses are treated as non-substantive and must be
reported separately from an explicit `Unknown` or `Not applicable` response.

## Aggregation

For a set of substantive items $S$ with item scores $x_i$, the provisional
overall score is:

$$
\bar{x} = \frac{1}{|S|}\sum_{i \in S} x_i.
$$

The institutional profile is the arithmetic mean of substantive Q1-Q7 scores;
the data-products profile is the arithmetic mean of substantive Q8-Q12 scores.
The reported overall score is the arithmetic mean across all substantive items,
not the mean of the two pillar scores when item coverage differs.

## Coverage and Caveats

The scorer reports the number of substantive responses and the full candidate
count. A future publication rule must define the minimum coverage needed before
showing a headline score. Until that decision is recorded, item and pillar
profiles should receive priority and sparse overall scores should carry a
coverage caveat.

## Adoption Profile

G1 reports organizational AI activity. G2 reports two fields: the combination of
personal or unapproved and enterprise-provided staff-tool use, and the level of
governance applied to that use. These fields are displayed alongside readiness
results to distinguish adoption from readiness and to flag potential governance
risk. Neither field changes the Q1-Q12 score.

## Sensitivity Requirements

Before cross-country or cross-vintage comparisons, evaluate at minimum:

- retaining versus excluding Q12;
- item-balanced versus pillar-balanced aggregation;
- profile-only reporting without a headline score; and
- changes in applicability, item coverage, or response coding.

The weighting-sensitivity artifact must contain numerical sensitivity results
once respondent data exist. Current null sensitivity statistics are deliberate,
because no respondent data or rankings are available in this draft.