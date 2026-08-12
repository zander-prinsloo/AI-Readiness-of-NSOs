---
zone: dimensions
title: "Dimension 2.2: Quality Control Procedures"
source_start_line: 830
---

**Dimension 2.2: Quality Control Procedures**

Assesses the robustness of the procedures through which the organization ensures the accuracy, consistency, completeness, and integrity of its data and metadata — and the degree to which these procedures are documented, automated, and made transparent to data users. Data quality is a prerequisite for AI readiness in a more demanding sense than it is for human analysis: human analysts can detect and compensate for many forms of data imperfection through judgment and contextual knowledge, whereas AI systems are far more sensitive to gaps, inconsistencies, undocumented revisions, and breaks in time series. This dimension therefore pays particular attention to the systematic documentation of methodological changes and data revisions, the use of automated quality checks, and the communication of quality indicators to users in machine-readable form — all of which are essential for AI systems to assess the reliability of data and use it appropriately.

**Question 2.2.1 – Quality Assurance Framework Updated for AI**

**To what extent has the organization's Quality Assurance Framework been updated to address AI-specific methods and outputs?**

A quality assurance framework (QAF) establishes the organizational commitment to systematic quality management and provides the reference against which individual practices are assessed. For AI-readiness, it is not sufficient that a QAF exists in some form — it must explicitly address the specific quality dimensions that matter for AI consumption: metadata completeness, semantic accuracy, consistency across releases, and fitness for machine processing. This question assesses whether the NSO has a documented QAF that has been updated to reflect these AI-specific requirements.

- **A:** The organization has no formal or documented Quality Assurance Framework. Quality control practices, if any, are entirely informal and undocumented.
- **B:** The organization has a documented Quality Assurance Framework based on traditional statistical methods. It does not address AI-specific methods, AI-derived products, or AI-driven processes in any way.
- **C:** The organization's existing Quality Assurance Framework is under review to incorporate AI-specific considerations. While not yet formally updated, there is active discussion and draft guidance on applying quality principles to AI projects — including model documentation, validation protocols, and bias assessment.
- **D:** The organization has a comprehensive, formally approved Quality Assurance Framework that has been explicitly updated to include guidance on AI-enabled data processing, AI-derived data products, and AI-driven dissemination. The framework defines AI-aware quality metrics — including metadata completeness, lineage integrity, and semantic accuracy — and requires routine audits of AI-assisted processes with transparent reporting.

**If answer is B, C or D:**

*Describe or provide a link to the Quality Assurance Framework.*

*Notes*

**Question 2.2.2 – Data Quality Control Procedures**

**How does the organization ensure the quality and integrity of the data it disseminates?**

Manual, undocumented quality checks create fragility: they depend on individual expertise, are difficult to audit, and cannot scale to support continuous or automated data pipelines. Automated, rule-based quality control — combined with machine learning-assisted anomaly detection — enables the consistent, documented, and reproducible validation that AI downstream users require. This question assesses the degree to which quality control has been systematized and automated, and whether human expert review is retained for edge cases requiring judgment.

- **A:** There are no formal data quality control procedures. Data is released as-is after basic processing, without systematic checking for errors, inconsistencies, or outliers.
- **B:** Quality control is performed on an ad hoc basis by individual statisticians. Checks are largely manual and inconsistent across datasets and data types, with no formal documentation of validation rules or identified issues.
- **C:** Standardized, documented quality control procedures are in place for all major data releases — including validation rules and checks for internal consistency, temporal coherence, and cross-dataset comparability. Procedures are adapted to data type (indicators, microdata, geospatial). However, most checks are manual or semi-automated, and the detection of subtle anomalies such as level shifts in time series is not systematic.
- **D:** The organization employs systematic, largely automated quality control pipelines that combine rule-based validation with statistical methods for anomaly and outlier detection across data types — including indicators, microdata, and geospatial datasets. All detected anomalies are subject to mandatory human review before any correction or annotation is applied. Quality indicators and known limitations are documented and published alongside the data.

**If answer is C or D:**

*Which of the following quality control procedures does the organization apply? (Select all that apply)*

- *Validation rules and range checks*
- *Cross-record and within-record consistency checks (for microdata)*
- *Time series anomaly detection (level shifts, spikes, drops)*
- *Sampling weight and nonresponse assessment*
- *Geospatial geometry, topology, and attribute validation*
- *Automated checks with mandatory human review step*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.2.3 – Metadata Quality Process**

**What process does the organization have in place to ensure the quality of its metadata?**

Metadata that is structurally compliant but factually incomplete, outdated, or inconsistent is only marginally better than no metadata at all from an AI system's perspective. Automated validation of metadata records — checking for missing fields, broken links, inconsistent classifications, and stale content — is necessary to maintain the quality of the metadata layer over time. This question assesses whether the organization has processes in place to monitor and enforce metadata quality as an ongoing operational responsibility, not only at the point of publication.

- **A:** Metadata is not systematically produced or checked. There is no defined responsibility or process for metadata quality.
- **B:** Metadata quality is the sole responsibility of the individual data producer. There is no formal review or validation step, leading to highly variable quality — in terms of completeness, accuracy, and consistency — across datasets.
- **C:** A manual review process exists in which a designated data manager or information officer checks metadata for completeness and clarity before publication, using checklists or templates. The review is not automated, and quality standards may not be consistently applied across all teams.
- **D:** Automated validation checks the conformance and completeness of all metadata records against the organization's adopted metadata standard before publication. Records must meet a minimum quality threshold to be published. Automated checks are complemented by periodic human review to assess the semantic accuracy and fitness-for-purpose of metadata content.

*Notes*

**Question 2.2.4 – Communicating Data Quality to Users**

**How does the organization communicate information about data quality to its users?**

Statistical quality has multiple dimensions — accuracy, timeliness, coherence, comparability — and AI systems consuming NSO data need machine-readable signals about each of these, at both the dataset and observation levels. Human-readable quality reports, while valuable, are insufficient for automated pipelines. This question assesses whether the NSO publishes quality indicators in a structured, machine-readable format — including known limitations, caveats, and fitness-for-use statements — and whether this information is accessible via the API alongside the data itself.

- **A:** No information on data quality is produced or made available to users. There is no documentation of limitations, methodology, or known issues for any dataset.
- **B:** Quality information is minimal and provided only upon specific request. There is no proactive dissemination of quality documentation; users must contact the organization to learn about data limitations.
- **C:** Quality information exists but is embedded within lengthy methodological publications, technical annexes, or narrative reports. It is not structured, not easily findable, and not linked directly from the catalog or from the data itself.
- **D:** The organization publishes structured quality information for each key dataset, covering relevance, accuracy, timeliness, coherence, comparability, and known limitations. This information is linked directly from the data catalog. A machine-readable version of key quality metadata — including fitness-for-use statements and known caveats — is published alongside the data to support automated consumers.

*Notes*

**Question 2.2.5 – Disclaimers for GenAI-Assisted Dissemination**

**What procedures are in place to ensure that users are clearly informed when generative AI has been used in the production or dissemination of statistical content?**

The use of generative AI in the production or dissemination of statistical content — for example to generate narrative summaries, query responses, or data descriptions — introduces a distinct category of quality risk: plausible-sounding but inaccurate content. Unlike conventional data errors, AI-generated errors can be systematically misleading rather than random. NSOs that deploy GenAI tools have an obligation to inform users clearly and consistently when content has been generated or significantly shaped by such tools. This question assesses whether the organization has defined and implemented disclosure procedures for GenAI-generated content.

- **X:** Not applicable; the organization does not use Generative AI for dissemination.
- **A:** No disclaimer or notification policy exists. Users are not informed when generative AI has been used in producing or presenting statistical content.
- **B:** A policy for disclaimers is under development but not yet implemented. The use of generative AI in dissemination occurs without consistent user notification.
- **C:** Disclaimers are used but their application is inconsistent — not all AI-assisted outputs carry a notice, or the content of disclaimers does not adequately explain the nature and limitations of the AI involvement.
- **D:** Clear, comprehensive, and systematically applied disclaimers are displayed whenever generative AI is used in producing or presenting statistical content. Notices explain the nature of AI involvement, the potential for errors or inaccuracies, and direct users to authoritative source data for verification.

*Notes*

**Question 2.2.6 – Observation-Level Quality Annotation**

**To what extent does the organization annotate individual data values or observations with machine-readable quality flags that indicate their status or reliability?**

Dataset-level quality statements are necessary but not sufficient for AI applications that operate at the level of individual data points. When an AI system ingests a time series and encounters a value that has been estimated, revised, imputed, or is subject to a known break in series, it must be able to identify that value as such through a machine-readable flag — not by parsing a footnote in a PDF. This question assesses whether the NSO uses standardized, machine-readable status flags at the observation level, and whether these flags are defined consistently across datasets and accessible via the API.

- **A:** Data is disseminated as a clean set of values with no indication of which individual observations are estimated, imputed, provisional, suppressed, or subject to known quality concerns. Users have no way to distinguish reliable from uncertain values.
- **B:** Some datasets include basic footnotes or textual annotations for specific observations — for example, marking provisional figures or noting suppressed values — but these are embedded in human-readable formats and are not machine-readable or consistently applied.

- **C:** Standardized quality flags are applied to individual observations for key datasets, using a defined code list (e.g., observation status codes in SDMX). Flags are included in data files and API responses, but coverage is incomplete across datasets, and the flag scheme is not fully documented in a published, machine-accessible code list referenced from metadata/API responses.

- **D:** All key datasets include machine-readable, standardized observation-level quality flags that are consistently applied, fully documented, and linked to a formal code list or controlled vocabulary. Flags cover at minimum: provisional status, imputed or estimated values, suppressed values, and observations subject to revision. Where anomalies or outliers have been investigated, annotations explaining the underlying cause are linked to the relevant observation and made available via APIs.

**If answer is C or D:**

*Which observation-level flag categories does the organization currently use? (Select all that apply)*

- *Provisional or preliminary values*
- *Estimated or imputed values*
- *Suppressed or confidentialized values*
- *Break in series*
- *Outlier or anomaly (investigated and annotated)*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.2.7 – Documentation of Methodological Breaks and Comparability**

**How does the organization document and communicate methodological breaks and changes that affect the comparability of data over time?**

Time series are among the most valuable inputs to AI and machine learning applications, which depend on the assumption that successive observations are comparable — that is, that they measure the same concept, using the same definition, collected through the same instrument. When a methodological break occurs — a change in classification system, survey instrument, geographic boundary, or imputation method — the affected portion of the series is no longer directly comparable to what precedes it. An AI system that is unaware of such a break may treat the discontinuity as a real signal, producing spurious trend estimates, erroneous forecasts, or misleading model outputs. Unlike a data error, which is unintended, a methodological break is a known and documented event on the producer side: the NSO knows when the change occurred, which series are affected, and what its magnitude is. Failure to expose this information in a structured and machine-readable form therefore represents a significant gap between what the organization knows and what it makes available to downstream users. This question assesses the extent to which methodological breaks and comparability limitations are documented in a consistent, retrievable, and machine-actionable manner — moving from the absence of any structured documentation, through narrative disclosure at the time of change, to fully structured break registers linked to the affected series and accessible via the catalog and API.

- **A:** Methodological breaks and definitional changes are not systematically documented. Users have no structured way to identify periods in a time series where comparability has been affected by a change in method, definition, classification, or collection instrument.
- **B:** Major methodological breaks are mentioned in narrative methodology documents or press releases at the time of revision. However, this information is not structured, not linked to the affected data series, and not easily accessible after the fact.
- **C:** Methodological breaks are documented in a consistent and retrievable way — for example, through footnotes in data tables, catalog entries, or linked methodology reports — and are associated with the affected datasets. However, this information is in human-readable form only and cannot be consumed programmatically.
- **D:** Methodological breaks and comparability issues are documented in a structured, machine-readable form — for example, through observation-level annotations, version-level metadata, or a dedicated break register — and are directly linked to the affected data series in the catalog and in API responses. Human- and machine-readable changelogs are published whenever definitions, classifications, or methods change, with sufficient granularity for AI systems to identify and handle affected time periods appropriately.

*Notes*
