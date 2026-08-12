---
zone: dimensions
title: "Dimension 2.4: API Access"
source_start_line: 1088
---

**Dimension 2.4: API Access**

Examines the provision of application programming interfaces (APIs) that give both human-directed applications and machine clients programmatic access to data and metadata. APIs are the primary technical mechanism through which AI systems retrieve statistical data at runtime, making their availability, reliability, and design quality direct determinants of whether the organization's data can be effectively integrated into AI workflows. This dimension assesses not only whether APIs exist but whether they meet the standards of quality and documentation that AI integration requires: stable versioning, comprehensive and machine-readable documentation, consistent handling of errors and edge cases, adequate rate limits and query flexibility, and exposure of rich metadata alongside the data itself. APIs that are undocumented, frequently changed without notice, or limited in their metadata coverage are of restricted value for AI applications regardless of their formal availability.

**Question 2.4.1 – Extent of API Access to Data and Metadata**

**To what extent does the organization provide API access to its data and metadata?**

APIs are the primary channel through which AI systems and automated pipelines consume statistical data at scale. An NSO that publishes data exclusively through file downloads or web portals is structurally inaccessible to most AI applications, which require on-demand, filtered, and queryable access to data. This question assesses the breadth of what is available through the API — whether it covers only a subset of flagship datasets or the full range of the NSO's data holdings, including both aggregated indicators and microdata where legally permissible.

- **A:** The organization provides no API for accessing data or metadata. Dissemination is limited to file downloads (e.g., CSV, Excel, PDF) or website browsing.
- **B:** The organization has developed an API in a pilot or experimental context, or for a single specific use case. There is no public, supported API available for general data dissemination.
- **C:** An API is available for a selected subset of high-demand datasets. While functional, it does not cover the majority of data holdings, and access to metadata — particularly structural metadata such as code lists, classifications, and variable definitions — may be limited or unavailable.
- **D:** A comprehensive, publicly available API provides programmatic access to the full range of key data products and their associated metadata — including descriptive metadata, structural metadata, code lists, and classifications. The API is treated as a primary and strategic dissemination channel, maintained to the same standard as the human-facing website.

***If answer is C or D:***

*What types of content are accessible via the API? (Select all that apply)*

- *Statistical indicators and time series data*
- *Microdata (survey or administrative)*
- *Geospatial datasets*
- *Descriptive metadata (title, description, keywords, coverage)*
- *Structural metadata (code lists, classifications, variable definitions)*
- *Data catalog / dataset inventory*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.4.2 – Documentation and Usability of the API**

**How comprehensive and user-friendly is the documentation for the organization's data API?**

An API that is technically functional but poorly documented is effectively unavailable to most users, including AI developers who need to integrate it quickly and reliably. High-quality documentation — including a machine-readable specification (e.g., OpenAPI/Swagger), worked examples, and code snippets in common languages such as R and Python — dramatically lowers the barrier to adoption. This question assesses whether the API's documentation meets the standards expected by a modern developer audience and whether it supports self-service integration without requiring direct contact with the NSO.

- **X:** Not applicable; option A was selected for question 2.4.1 (the organization provides no API for accessing data or metadata.)
- **A:** No documentation exists, or it is entirely internal-facing and not accessible to external users.
- **B:** Minimal documentation exists. It lists available endpoints but provides little guidance on usage. An external developer would require direct support from technical staff to successfully query the API.
- **C:** Technical documentation covers available endpoints, required parameters, authentication methods, and response formats. It is sufficient for an experienced developer to use the API independently, but it lacks worked examples, code snippets in common languages (e.g., R, Python), or a clear log of API changes.
- **D:** Comprehensive, publicly accessible documentation covers all endpoints with detailed descriptions, worked examples, and code snippets in common analytical languages (e.g., R, Python). An interactive interface (e.g., Swagger/OpenAPI) allows users to explore and test the API directly. A versioned changelog documents all API changes, and developer support resources (e.g., FAQs, SDKs, or a developer forum) are available.

**If answer is D:**

*Provide a link to the public API documentation.*

*Notes*

**Question 2.4.3 – Performance, Reliability, and Machine-Friendly Features**

**How is the performance and operational reliability of the organization's API managed?**

An API that is intermittently unavailable, slow, or error-prone is a liability for any downstream system that depends on it. AI applications and automated pipelines often run continuously or at scheduled intervals, and they require predictable, monitored, and defined service targets, such as availability objectives.. This question assesses whether the NSO monitors API performance systematically, communicates service levels transparently, and has processes in place to detect and respond to degradations.

- **X:** Not applicable; option A was selected for question 2.4.1 (the organization provides no API for accessing data or metadata.)
- **A:** No performance management or monitoring is in place. The API, where it exists, is hosted on general-purpose infrastructure and is not considered a production-grade service.
- **B:** The API is functional but performance is not actively monitored. Availability is not formally tracked, there are no established uptime targets, and the API may become slow or unavailable under heavy load without detection.
- **C:** Basic monitoring of API uptime and response times is in place. Known performance limitations exist — such as the absence of rate limiting, or slow response times for large queries — but these are acknowledged and there is a plan to address them.
- **D:** The API is deployed on scalable, high-availability infrastructure with active monitoring of uptime, response times, and error rates. Clear rate limits are published and enforced to ensure fair use and stability. Higher-volume or trusted users can access elevated limits through a structured registration or token-based access mechanism. Incidents are tracked and reported transparently.

*Notes*

**Question 2.4.4 – API Machine-Scale Features and Bulk Access**

**To what extent does the organization's API support the filtering, pagination, and bulk download capabilities required for large-scale automated and machine-learning applications?**

AI systems, research pipelines, and automated data redistribution workflows interact with statistical APIs very differently from human users browsing a data portal. They issue high-volume, repeated, programmatic queries; they need to retrieve large or complete datasets reliably; and they require predictable, machine-readable outputs that can be ingested directly into analytical workflows without manual intervention. An API that works well for occasional human use — returning a manageable number of records, requiring file downloads for large datasets, offering only a single response format — will fail these use cases silently or at scale. This question assesses whether the organization's API is designed and tested for machine-scale consumption. The core capabilities at issue are filtering (the ability to query specific subsets of data across multiple dimensions without retrieving the full dataset), pagination (the ability to retrieve large result sets in stable, sequential chunks without data loss or duplication), and bulk access (the ability to download complete datasets programmatically, without reverting to file-based dissemination). Beyond these structural features, the question also considers whether the organization actively supports AI developers and data engineers through documentation, code examples, and format choices that reduce the cost of building and maintaining data pipelines. API versioning and stability.

- **X:** Not applicable; option A was selected for question 2.4.1 (the organization provides no API for accessing data or metadata).
- **A:** The API does not support large-scale consumption. There is no filtering, pagination, or bulk download capability; large queries either fail or return incomplete results.
- **B:** Basic filtering is available on some endpoints (e.g., by date range or country), but pagination is absent or inconsistent, and bulk downloads of entire datasets are not supported via the API — users must download files separately.
- **C:** The API supports filtering on key dimensions, consistent pagination for large result sets, and bulk access to full datasets on request. However, response formats are limited (e.g., JSON only, with no option for efficient binary formats), and there are no code examples or SDKs to support AI developers building data pipelines.
- **D:** The API is optimized for machine and AI-scale consumption. It supports rich filtering across all key dimensions, reliable pagination, and bulk download of complete datasets. Multiple response formats are available including at least one efficient format suitable for large-scale data processing. Code snippets and sample queries in common analytical languages (R, Python) are provided, and the API has been tested for performance under high-volume automated query loads. The organization manages API versions formally: versioned endpoints are maintained, breaking changes are communicated through a changelog with sufficient notice for downstream users to adapt, and deprecated versions are supported for a defined transition period before retirement.

**If answer is C or D:**

*Which of the following machine-friendly features does the API currently support? (Select all that apply)*

- *Filtering by multiple dimensions (time, geography, theme, etc.)*
- *Pagination for large result sets*
- *Bulk download of complete datasets via the API*
- *Multiple response formats (e.g., JSON, CSV, Parquet)*
- *Code snippets or SDKs in R or Python*
- *Asynchronous queries for large requests*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.4.5 – Dataset Versioning and Reproducibility**

**Does the organization's API support access to historical versions of datasets, enabling users to retrieve the exact data snapshot used in a prior analysis or model training run?**

Reproducibility is a cornerstone of trustworthy AI. When a statistical model or a machine learning pipeline is trained on a specific vintage of data, practitioners need to be able to retrieve that exact snapshot at a later point — for auditing, benchmarking, or regulatory compliance. Without API-level versioning, an NSO's data may be technically accessible but operationally unreliable as an AI training input.

- **X:** Not applicable; option A was selected for question 2.4.1 (the organization provides no API for accessing data or metadata).
- **A:** The API provides only the most current version of each dataset; no versioning mechanism exists, and there is no way to retrieve a prior state of the data.
- **B:** Historical versions are occasionally preserved and accessible via ad-hoc arrangements (e.g., archived flat files on a website), but not systematically or through the API.
- **C:** The API supports systematic version access for most datasets using a documented versioning scheme (e.g., vintage dates, release identifiers); users can programmatically retrieve any prior published snapshot.

- **D:** Full dataset versioning is integrated into the API and catalog, with each version assigned a persistent identifier (e.g., DOI or stable, persistent URI). Provenance metadata links each version to the corresponding release notes and methodological documentation, fully supporting reproducible AI/ML workflows.

*Notes*
