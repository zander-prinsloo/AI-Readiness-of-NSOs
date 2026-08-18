---
date: "2026-08-18"
title: "Global NSO AI-Readiness Survey Candidate Question Matrix"
status: draft
study: global-nso-ai-readiness-survey
---

# Candidate Question Matrix

This is an exploratory candidate set for the global NSO survey. It contains one
gateway with two parts and 12 scored candidate questions. The final number of
questions is not fixed; coverage, distinctiveness, answerability, and the
10-to-20-minute burden will be tested before any narrowing.

## Administration Rules

- The gateway is not scored.
- The respondent names one suitable key public data product before answering
  product-dependent questions. A link is optional, and the product need not be
  one universal product type.
- Suitable products may include an indicator database, census or survey
  product, microdata product, geospatial product, or another major public data
  product.
- The default response scale is: **Not in place**, **Early or partial**,
  **Established**, and **Advanced or systematic**. These map provisionally to
  0, 1, 2, and 3.
- `Unknown` and `Not applicable` are separate non-scored responses where
  relevant. They are excluded from the score denominator.
- Activity-dependent questions may be marked `Not applicable` only when the
  gateway confirms that the NSO has no current or planned activity relevant to
  the item.
- Optional evidence links should be requested only where a public URL is easy
  to provide.

## Gateway

### G1. Organizational AI activity

**Which best describes the NSO's current or planned use of AI for statistical
production or dissemination?**

- No current or planned activity
- Planning or early exploration
- Active development or piloting
- Production use

This follows the in-depth assessment gateway and is used for routing and
interpretation, not as a readiness score.

### G2. Staff use of AI tools

**Which best describes staff use of AI tools in the NSO, whether tools are
officially provided or not?** Consider both use for statistical work and general
productivity.

- No known staff use and no enterprise-provided AI tools
- Staff use personal or otherwise unapproved tools, but no enterprise tools are
  provided
- Enterprise-provided tools are available or used, but coverage or governance
  is limited
- Both enterprise-provided tools and personal or otherwise unapproved tools are
  used

G2 is the sole staff-use signal. It has two unscored parts: a use-pattern part
and a governance-of-use part. Together they form an adoption and governance
profile rather than a separate readiness question.

## Scored Candidates

| ID | AI dimension | Draft question and response structure | Applicability | SPI grounding | Estimated burden |
| --- | --- | --- | --- | --- | --- |
| Q1 | 1.1 Strategy and Governance | **To what extent has the NSO adopted a formal AI strategy for statistical work?** Use four levels: no strategy; discussions or a draft strategy; a formally adopted strategy; and a formally adopted strategy that is implemented and monitored. | Foundational; always answer | Data Infrastructure: Legislation and Governance; secondary Standards and Methods | 45-60 seconds |
| Q2 | 1.2 Legal Environment | **To what extent does the NSO have formal AI-specific legal and privacy guidance that relevant staff know about and can follow?** Use four levels: no guidance; informal or partial guidance; formal guidance exists but staff awareness or application is uneven; and formal guidance is known, followed, and reviewed. | Foundational; always answer | Data Infrastructure: Legislation and Governance; secondary Data Sources and Data Services | 45-60 seconds |
| Q3 | 1.3 Skills and Capacity: general literacy | **What AI-literacy training or guidance has the NSO provided to staff?** Use four levels: no organizational guidance or training; informal or occasional awareness activities; some structured training for selected staff; and structured training provided systematically across relevant staff. | Foundational; always answer | Data Infrastructure: Skills | 45-60 seconds |
| Q4 | 1.3 Skills and Capacity: specialized expertise | **To what extent does the NSO have specialized AI expertise in-house to develop, assess, and maintain AI systems?** Levels range from no in-house expertise, through a few individuals or partial coverage, to a team covering the main lifecycle needs. | Foundational; always answer | Data Infrastructure: Skills; secondary Partnerships | 45-60 seconds |
| Q5 | 1.4 Technical Environment | **What is the NSO's current technical capacity to support AI-related work?** Use four levels: unreliable basic infrastructure, including unreliable electricity or internet; reliable infrastructure sufficient for experimentation; secure infrastructure for operational development; and secure end-to-end capacity for deployment, monitoring, and maintenance. | Foundational; always answer | Data Infrastructure: Standards and Methods and broader infrastructure capability | 60-75 seconds |
| Q6 | 1.5 Funding and Resources | **What best describes funding for the NSO's current or planned AI activities?** Use four levels: no funding; some ad-hoc funding; funding for an approved pilot; and sustained funding covering the full lifecycle, including operation, maintenance, and monitoring. | Activity-dependent; `Not applicable` if no current or planned AI activity | Data Infrastructure: Finance | 45-60 seconds |
| Q7 | 1.6 Partnerships | **To what extent does the NSO have AI-specific partnerships that provide access to expertise, methods, technology, implementation support, or responsible-AI advice?** Levels range from no relevant partnerships, through informal or occasional support, to active or governed partnerships that build institutional capability. Ordinary statistical partnerships do not count. | Foundational; always answer | Data Infrastructure: Partnerships; secondary Skills and Data Sources | 45-60 seconds |
| Q8 | 2.1 Metadata Standards and Classifications | **For the selected key public data product, how is metadata documented and structured?** Levels range from little or no metadata, through human-readable or ad hoc documentation, to recognized standards applied partially, to maintained machine-readable standardized metadata. | Product-dependent; respondent names a suitable product | Data Infrastructure: Standards and Methods; secondary Data Services | 60-75 seconds |
| Q9 | 2.2 Quality Control Procedures | **For the selected key public data product, how are quality, provenance, revisions, and known limitations documented and communicated?** Levels range from no systematic documentation, through narrative or partial documentation, to systematic documentation, to structured and machine-readable information linked to the product. | Product-dependent; respondent names a suitable product | Data Products; Data Infrastructure: Standards and Methods | 60-75 seconds |
| Q10 | 2.3 Searchable Data Catalog | **How can users discover the selected key public data product?** Levels range from no central inventory, through static webpages or basic search, to a maintained catalogue with structured search, to a comprehensive machine-accessible catalogue. | Product-dependent; respondent names a suitable product | Data Services: Richness and Openness of Online Access | 45-60 seconds |
| Q11 | 2.4 API Access | **How can users access the selected key public data product programmatically?** Levels range from no API, through a pilot or limited API, to an API covering the product, to a documented and reliable API providing data and relevant metadata. | Product-dependent; respondent names a suitable product | Data Services: Availability and Use of Data Services; Online Access | 45-60 seconds |
| Q12 | 2.5 Agentic AI Access and GenAI Dissemination | **To what extent is the NSO using or preparing for AI-mediated dissemination or access by AI agents, with appropriate safeguards?** For an active or planned activity, levels range from no capability or safeguards, through early exploration and pilot activity, to governed production use with monitoring and human oversight. | Activity-dependent; `Not applicable` only if no current or planned relevant activity | Data Services: Advisory and Analytical Services; Availability and Use of Data Services; secondary Data Use | 45-60 seconds |

## Provisional Scoring Notes

Q1-Q12 use the ordered four-level scale where the construct is genuinely
maturity-based. G2 records the combination of personal or unapproved and
enterprise-provided use, together with the governance context described in its
response options. It is reported as an adoption and governance profile rather
than treated as a separate scored readiness item. This avoids rewarding
adoption without controls and removes duplicate measurement.

The current equal-weight rule would apply to the final scored items. G2 would
remain visible alongside the overall score as a non-scored adoption and
governance profile.

## Burden and Narrowing Risks

The rough candidate burden is approximately 11 to 16 minutes for the scored
items, plus the gateway and product-name prompt, assuming straightforward
answers. It could exceed 20 minutes when respondents need to check internal
information or when the product questions require navigation. The question
count is not currently capped; the narrowing test should therefore assess:

1. completion time in a realistic respondent setting;
2. comprehension by moderately informed respondents;
3. distinctiveness of the diagnostic signal;
4. coverage of the AI framework and SPI overlaps; and
5. whether a catalogue/API combination preserves enough information.

## Candidate Design Risks

- Q1 may need to be narrower than strategy plus governance if formal strategies
  are rare but governance arrangements exist.
- Q5 spans infrastructure, security, and lifecycle operations; its response
  anchors must remain concrete and globally interpretable.
- Q8-Q11 may be redundant for some NSOs but distinct for others.
- Q12 risks measuring awareness of frontier technologies rather than useful
  readiness and should remain secondary in interpretation.
- G2 may still reward or penalize respondents based on how well they know staff
  behavior; its wording should make `Unknown` available where relevant.