---
date: "2026-08-18"
title: "Global NSO AI-Readiness Survey Scoping"
status: open
study: global-nso-ai-readiness-survey
task-type: "Research Scoping"
scope: Standard
branch: research/global-nso-ai-readiness-survey
---

# Global NSO AI-Readiness Survey Scoping

## Problem Framing

### Policy or measurement question

What short set of questions can identify meaningful variation in the most important
questions on AI-readiness of national statistical offices across UN member states, while
remaining answerable in approximately 10 to 20 minutes by one moderately informed NSO
respondent?

### Intended decision context

The survey will serve four linked purposes: public global benchmarking,
identifying NSOs that may benefit from capacity support, screening and
funnelling selected NSOs toward the in-depth assessment, and contributing to a
report for the United Nations Statistical Commission. The diagnostic profile
will be the primary output. An overall AI-readiness score will be calculated as
a secondary summary measure and interpreted cautiously because the instrument
is short.

### Stakeholders affected

NSOs and their staff; national statistical systems represented by the NSO;
international organizations and development partners; users of cross-country
comparisons; and countries whose apparent readiness may reflect differences in
resources, institutional mandates, language, or respondent access rather than
underlying capability.

### Target population and unit of analysis

The target population is the NSO of each UN member state, not every institution
within a national statistical system. The intended unit of analysis is one NSO
response, with the respondent role and any consultation process recorded. The
survey should not make claims about other producers in the national statistical
system unless the question explicitly asks about the NSO's coordination or
contribution to them.

### Respondent model

The intended respondent is one moderately informed NSO respondent with limited
to moderate knowledge of the organization's AI activities. The instrument
should be accessible without requiring an expert interviewer or a multi-
departmental assessment meeting. Outreach and engagement are expected to be
supported by the United Nations, so instructions and terminology should be
clear enough for broad official dissemination.

### Gateway design

The survey will include an AI-adoption gateway asking whether the NSO has
ongoing or planned AI activities or initiatives. The gateway should distinguish
at least between no activity, planning or early exploration, active development
or piloting, and production use. Its purpose is routing and interpretation, not
to treat adoption itself as evidence of better readiness. The gateway is not
counted among the scored questions. The current design target is therefore one
gateway plus 12 scored candidate questions: one for each AI-readiness dimension,
two for Skills and Capacity. The gateway has two parts: organizational AI
activity and staff use of AI tools. Staff use is not duplicated as a separate
scored question.

### Time horizon and comparability constraints

The first instrument should be feasible as a cross-sectional global survey and
should preserve the possibility of repeated waves. Questions must avoid relying
on rapidly changing vendor-specific technologies unless their presence is
important enough to justify a time-stamped item. Translation, uneven internet
access, different legal systems, and different NSO mandates are central
comparability constraints.

## Evidence Inventory

### AI-readiness framework

The authoritative local source is the v0.1.0 versioned package under
`framework/versions/v0.1.0/source/`. It defines two pillars:

1. Institutional readiness for AI adoption: strategy and governance, legal
   environment, skills and capacity, technical environment, funding and
   resources, and partnerships.
2. Readiness of data products and services for AI: metadata standards and
   classifications, quality control procedures, searchable data catalogue, API
   access, agentic AI access and generative-AI dissemination, and data
   licensing.

The detailed instrument uses maturity-ordered response options, evidence
prompts, and contextual notes. Its respondent burden and expert-led format are
not appropriate defaults for the global survey. Its user reference manual and
scoring guidance provide an important applicability rule: questions that depend
on current or planned AI activity can be marked not applicable, while general
foundational questions should still be answered by early-stage or non-adopting
organizations. The global survey will adapt this rule rather than applying a
blanket skip for NSOs with no AI activity.

### Working one-per-dimension architecture

The initial candidate design keeps at least one scored question for each of the
12 dimensions. Skills and Capacity is represented by two questions. Staff use
of AI tools is captured in the unscored G2 gateway component rather than in a
duplicate scored question. This 12-question design is deliberately a testable
starting point, not a commitment that all candidates will survive piloting or
the 10 to 20 minute burden test.
The final number of questions remains open.

| AI dimension | Initial global-survey signal | Activity dependence to test |
| --- | --- | --- |
| 1.1 Strategy and Governance | Whether AI direction and governance responsibilities are formally assigned | Do not force strategy, oversight, risk, and accountability into one weak omnibus item |
| 1.2 Legal Environment | Whether AI-specific legal, privacy, IP, and accountability issues are addressed | Keep the item focused on AI-specific arrangements rather than general statistical law |
| 1.3 Skills and Capacity: general literacy | Whether the organization has provided AI-literacy training or guidance to staff | Measure an observable organizational provision rather than latent staff capability |
| 1.3 Skills and Capacity: specialized expertise | Whether the NSO has in-house expertise to develop, assess, and maintain AI systems | Distinguish in-house capability from external access |
| 1.4 Technical Environment | Whether infrastructure can securely support AI-related data and workloads | Avoid GPU/vendor-specific requirements; allow no-current-activity responses |
| 1.5 Funding and Resources | Whether AI initiatives have sustainable, lifecycle-aware resources | Likely activity-dependent; distinguish no activity from no funding |
| 1.6 Partnerships | Whether the NSO has AI-specific partnerships for expertise, methods, or implementation | Ordinary statistical partnerships are outside this question |
| 2.1 Metadata Standards and Classifications | Whether a key public data product uses standardized, machine-readable metadata | Applicable regardless of AI adoption |
| 2.2 Quality Control Procedures | Whether quality, provenance, revisions, and limitations are systematically documented | Keep focused on the NSO's statistical outputs, not only AI-generated outputs |
| 2.3 Searchable Data Catalog | Whether a key public data product is discoverable through a maintained catalog | A no-catalog option is required |
| 2.4 API Access | Whether a key public data product is programmatically accessible and documented | Keep catalogue and API as separate candidates initially |
| 2.5 Agentic AI Access and GenAI Dissemination | Whether the NSO is planning, piloting, or operating AI-mediated dissemination or agent access responsibly | Likely activity-dependent; emerging technologies must not dominate the score |
| 2.6 Data Licensing | Whether public data products have clear, dataset-level, machine-readable reuse terms | Applicable regardless of AI adoption |

The G2 gateway component captures staff use of AI tools, including unapproved or
personal-tool use. It asks about both AI used for statistical work and general AI
productivity tools, distinguishing no use, personal or unapproved use,
enterprise-provided use, and combinations of these states. Staff use is an
adoption and governance-risk signal, not a direct readiness reward, and is not
duplicated as a scored question.

For data-product questions, the default reference unit will be one selected key
public data product chosen by the respondent. Suitable products may include an
indicator database, census or survey product, microdata product, geospatial
product, or another major public data product. This is easier for a moderately
informed respondent to identify and answer about. The product questions remain
applicable even where the NSO has a limited portfolio; the respondent should
select a suitable available product rather than use `Not applicable`.

Questions that are genuinely dependent on current or planned AI activity may
use `Not applicable`, including the agentic AI and GenAI dissemination item.
Foundational questions should remain answerable by non-adopters. `Unknown`
should be available separately when the respondent cannot determine the answer;
neither response should be treated as a substantive low-readiness category.

The default response structure is four simpler ordered labels equivalent to
not in place, early or partial, established, and advanced. A different
structure is acceptable where the construct is factual, adoption-based, or
portfolio-based rather than naturally maturity-ordered.

### Statistical Performance Indicators

The SPI is an external, opt-in source for this scoping exercise. The World Bank
describes it as a framework for national statistical systems organized around
five pillars and 22 dimensions, with current indicators covering a subset of
those dimensions. The official pages reviewed were:

- [SPI overview](https://www.worldbank.org/en/programs/statistical-performance-indicators)
- [SPI framework](https://www.worldbank.org/en/programs/statistical-performance-indicators/Framework)
- [SPI background and methodology](https://www.worldbank.org/en/programs/statistical-performance-indicators/about-spi)

The source material reinforces the distinction between the SPI's system-level
measurement object and this survey's NSO-level object. A formal source ledger,
vintage check, and question-level crosswalk are still required before claiming
formal SPI alignment in a fielded instrument or public report.

## Competing Conceptual Frames

### Frame A: Minimum global diagnostic

Prioritize a small number of high-signal conditions that can be answered by a
single respondent with little preparation. This makes global coverage and
response quality more likely, but leaves many framework dimensions unobserved
and limits the precision of country-level recommendations.

### Frame B: Compact framework coverage

Select one or two questions from most or all AI-readiness dimensions, creating a
recognizable miniature of the full framework. This improves conceptual
coverage, but risks shallow questions, high cognitive burden, and a score that
looks more comprehensive than the evidence supports.

The selected direction is a hybrid: preserve balanced coverage of the two
AI-readiness pillars and the strongest SPI overlaps, while prioritizing a small
number of high-signal questions that a moderately informed respondent can
answer reliably. Coverage does not need to be mechanically equal across
dimensions.

## Theory and Measurement Priors

- A question requiring a specific internal document, technical test, or
  department-wide consultation will have lower global response reliability.
- Observable institutional practices and public-facing data-product features
  are more likely to be answerable and verifiable than abstract self-assessed
  confidence.
- A single NSO may not represent the whole national statistical system, so the
  instrument should not infer system-wide capability without asking about the
  respondent's scope.
- A global comparison should distinguish "not applicable", "unknown", and
  "not in place"; collapsing them would create misleading country contrasts.
- The survey should identify areas for follow-up rather than overstate a precise
  readiness ranking from a short instrument.
- AI adoption should be treated as a routing and interpretation variable, not as
  a simple proxy for readiness or statistical performance.
- The short survey should use simpler response labels than the deep assessment,
  while preserving an ordered four-level scale that can map to 0, 1, 2, and 3.
- Equal weights are the current scoring default, but the overall score remains a
  secondary summary and should not replace the dimension profile.
- The survey should remain analytically separate from SPI and should not combine
  the two frameworks into a single index.

## Success Criteria

- **Substantive:** The final questions identify actionable strengths, gaps, or
  follow-up needs across NSOs.
- **Statistical:** Response categories are interpretable across countries and
  support transparent missingness, non-applicability, and uncertainty handling.
- **Integrity:** The AI-framework crosswalk, SPI crosswalk, aggregation rule,
  gateway logic, and publication framing are explicit and approved before
  fielding.
- **Operational:** A knowledgeable NSO respondent can complete the instrument
  within 10 to 20 minutes, including instructions and any brief consultation.
- **Reproducibility:** The instrument, metadata, translations, scoring, and
  version changes are stored as versioned artifacts with dated sources.

## Initial Normative Decision Register Links

The open choices are enumerated in
[the normative-decision register](../normative-decisions/global-nso-ai-readiness-survey.md).
No consequential decision has been made by default.

## Immediate Evidence Tasks

1. Confirm the authoritative SPI framework vintage, guide, and reuse/citation
  requirements.
2. Build a question-level crosswalk from candidate global-survey items to the
   AI framework and SPI indicators.
3. Test whether the intended respondent can answer each candidate item without
   an expert interviewer or multi-department meeting.
4. Define how the gateway changes routing, interpretation, and any applicable
  follow-up items, using the deep assessment's applicability logic.
5. Draft one candidate item per AI-readiness dimension, then test whether the
  12-candidate version fits the burden target.
6. Specify the diagnostic profile before finalizing the secondary overall
  score, using equal weights only as the current provisional rule.

## Candidate Question Matrix

The first draft of the 12-question candidate matrix is maintained in
[the question matrix](global-nso-ai-readiness-survey-question-matrix.md). It
includes draft wording, response structures, AI-framework and SPI mappings,
applicability, and burden estimates. The matrix is exploratory and has not yet
been approved as a field instrument.

The broader brainstorming record is [the brainstorm summary](../../brainstorms/2026-08-18-global-nso-ai-readiness-survey.md).