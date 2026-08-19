---
date: 2026-08-18
title: "Make Survey Response Contracts Executable and Routing-Aware"
category: "data-quality"
language: "Python"
tags: [survey, response-contract, applicability, missingness, scoring, provenance, comparability]
root-cause: "The instrument, response metadata, scorer, and tests described related rules independently, so structured gateway data and applicability states were not enforced at scoring time."
severity: "P0"
---

# Make Survey Response Contracts Executable and Routing-Aware

## Problem

A global NSO readiness survey package had a respondent-facing instrument,
`response-codes.yaml`, a Python scorer, tests, and measurement documentation.
The artifacts appeared coherent individually, but the scorer accepted a broader
set of states than the instrument intended:

- G2 was defined as separate use-pattern and governance fields but was passed
  through as one opaque scalar.
- Q6 and Q12 were activity-dependent, but the scorer did not inspect G1 before
  accepting `Not applicable` or substantive responses.
- Missing responses, `Unknown`, and `Not applicable` all became the same `None`
  value.
- Q8-Q11 required one shared named product, but the scoring interface did not
  require or return that product reference.
- The scorer hard-coded labels, item IDs, and pillar membership independently of
  the response registry.
- The package claimed complete framework coverage while omitting Dimension 2.6,
  Data Licensing.

The focused tests passed despite these defects because they tested arithmetic,
not the full response contract.

## Root Cause

The measurement contract was distributed across prose, YAML, and code without a
single executable source of truth. Applicability, missingness, product identity,
and gateway structure were treated as documentation concerns instead of input
validation rules.

A second root cause was a provenance status mismatch: external SPI pages had
`external-opt-in` labels but no retrieval snapshots or hashes, while claims were
marked verified. Local evidence claims also lacked the converted artifacts and
locators required by the standard provenance contract.

## Solution

### 1. Define a canonical executable contract

Keep a human-readable YAML contract for maintainers, but add a canonical JSON
contract that the scorer loads. The JSON owns:

- ordered response labels and scores;
- special-response labels;
- G1 options;
- structured G2 use and governance codes;
- scored item IDs and applicability metadata;
- pillar membership.

The scorer derives `SCORED_ITEMS`, activity-dependent items, product-dependent
items, and pillar membership from that contract instead of duplicating ranges in
Python.

### 2. Validate gateway and item routing

Before scoring:

- validate G1 codes or normalize known display labels;
- require structured G2 `use_pattern` and `governance` fields;
- require a product reference when Q8-Q11 are present;
- reject `Not applicable` for foundational items;
- require Q6 and Q12 to be `Not applicable` when G1 indicates no current or
  planned AI activity;
- reject substantive Q6/Q12 responses when the gateway says no activity.

This converts an applicability note into a blocking data-quality rule.

### 3. Preserve response states

Represent each item with both a score and a status. At minimum distinguish:

- `scored`;
- `missing`;
- `unknown`; and
- `not_applicable`.

Return separate counts and a coverage ratio. Do not silently turn missingness
into a low readiness score or present a sparse score without coverage metadata.

### 4. Test the contract, not only arithmetic

The scorer tests should include:

- full all-low and all-high fixtures;
- every ordered response level;
- structured G2 values and unknown states;
- impossible Q6/Q12 routing;
- foundational `Not applicable` rejection;
- product-reference requirements;
- missing versus unknown versus not-applicable output states;
- G1/G2 score invariance; and
- a contract-consistency test confirming the item and pillar registry matches
  the scorer's universe.

A flat script layout also needs a `conftest.py` or equivalent path setup so the
suite runs from the repository root, not only with a manually set `PYTHONPATH`.

### 5. Treat provenance status conservatively

External sources should not be marked verified until fixed retrieval artifacts,
hashes, and resolvable locators exist. For a draft crosswalk, label relationships
as conceptual or verification-pending rather than implying that the evidence
package supports a published claim.

### 6. Keep framework coverage explicit

Before claiming one item per framework dimension, compare the response registry,
crosswalk, scorer, source inventory, and denominator. If a dimension is omitted,
record that decision explicitly and revise the coverage claim; do not let an
unrepresented dimension disappear through an item-count assumption.

## Prevention

- Maintain one executable response contract and generate or validate dependent
  metadata from it.
- Make every applicability rule machine-readable and test impossible states.
- Preserve missingness categories through scoring and output serialization.
- Require stable product/reference identifiers for product-dependent items.
- Add contract drift tests whenever an item, label, pillar, or routing rule
  changes.
- Keep draft, provisional, verified, and field-valid statuses distinct.
- Do not mark external evidence verified without snapshots, hashes, and
  resolvable locators.
- Run the full root-level test command, not only a package-local command with
  an implicit import path.
- Treat framework coverage as a cross-artifact invariant, not a claim made by
  the plan alone.

## Related

- [Survey response contract](../../../global-survey/instrument/response-codes.json)
- [Survey scorer](../../../global-survey/scoring/score_survey.py)
- [Scorer tests](../../../global-survey/scoring/tests/test_score_survey.py)
- [Survey package review](../../reviews/2026-08-18-global-nso-ai-readiness-survey.md)
- [Evidence provenance skill](../../../.agents/skills/cr-skill-evidence-provenance/SKILL.md)
- [Measurement skill](../../../.agents/skills/cr-skill-measurement/SKILL.md)
