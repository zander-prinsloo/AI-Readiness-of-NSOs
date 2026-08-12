---
zone: dimensions
title: "Dimension 2.3: Searchable Data Catalog"
source_start_line: 955
---

**Dimension 2.3: Searchable Data Catalog**

Evaluates the availability and quality of a comprehensive, machine-accessible catalog of the organization's data assets. A data catalog is the primary interface through which both human users and AI systems discover what statistical data exists, understand its content and scope, and locate access points. For AI purposes, the value of a catalog depends not merely on its existence but on the richness, consistency, and machine-readability of its entries: a catalog with sparse or unstructured descriptions is largely opaque to automated systems, even if it is serviceable for human browsing. This dimension therefore assesses the completeness and standardization of catalog entries, the availability of structured query interfaces, the real-time synchronization of catalog content with underlying data assets, and the degree to which catalog metadata is aligned with the standards assessed in Dimension 2.1.

**Question 2.3.1 – Status of the Organization's Data Catalog**

**What is the status of the organization's data catalog — its coverage, integration, and role as a reference system for data discovery?**

A central, publicly accessible data catalog is the primary instrument through which both human users and AI agents discover what data an NSO holds. Without such a catalog, discovery depends on institutional knowledge, informal contacts, or browsing fragmented web pages — all of which are opaque to automated systems. A comprehensive catalog also forces the organization to maintain an authoritative inventory of its own data assets, which is a prerequisite for any systematic data governance effort. This question assesses whether such a catalog exists, whether it covers the full scope of the NSO's data holdings, and whether it is publicly accessible.

- **A:** There is no data catalog or central inventory of data assets. Data is shared informally, via email or direct links upon request, and there is no structured system — public or internal — through which users can discover what the organization holds.
- **B:** Data discovery relies on static web pages, publication lists, or a basic website search. There is no centralized, structured catalog; users must browse through different sections of the website to locate datasets, and coverage is incomplete and inconsistent.
- **C:** The organization operates a functional data catalog, but it does not yet cover all data assets. Some datasets must be manually registered, and the catalog is not the single authoritative reference for all data holdings — some types of data (e.g., microdata, geospatial, administrative) may be excluded or listed elsewhere.

- **D:** The organization maintains a comprehensive, centralized data catalog that serves as the single authoritative reference for all key data assets — including indicators, microdata, geographic datasets, and/or publications. The catalog is compliant with international metadata standards, regularly updated, and recognized internally as the definitive system for data discovery and governance.

***If answer is C or D:***

*Which data types are currently covered by the catalog? (Select all that apply)*

- *Statistical indicators / time series*
- *Microdata (survey, census, administrative)*
- *Geospatial datasets*
- *Publications and reports*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.3.2 – Search Capabilities of the Data Catalog**

**How advanced are the search and discovery capabilities of the organization's data catalog?**

The utility of a data catalog depends on the quality of its search interface. Basic keyword search is increasingly inadequate for the diversity of concepts, terminology, and languages involved in statistical data discovery. Semantic search — which leverages embeddings and rich metadata to understand conceptual proximity rather than literal text matching — dramatically improves recall and relevance, both for human users and for AI agents navigating the catalog programmatically. This question assesses whether the catalog's search functionality has moved beyond keyword matching toward semantic retrieval.

- **X:** Not applicable; option A was selected for question 2.3.1 (NSO does not have a catalog).
- **A:** There is no search functionality for finding data. Discovery is entirely manual — users browse through menus or lists.
- **B:** Search is limited to basic keyword matching against titles and descriptions only. There are no filters, facets, or advanced options; users must manually scan results to find relevant datasets.
- **C:** The catalog supports keyword search across a structured set of metadata fields (e.g., title, keywords, geography, time period) and allows filtering on at least some of those fields. Search is consistent and reliable but is purely lexical — it cannot interpret synonyms, related concepts, or natural language queries.

- **D:** The catalog provides semantic or conceptual search capabilities (e.g. query expansion using synonyms, embedding-based retrieval, etc.) — users can find datasets using natural language queries or related terms beyond exact keyword matches. Search results can be refined through rich, faceted filtering based on standardized metadata fields. Programmatic access to the search function is available via an API.

**If answer is D:**

*Which of the following advanced search features are available? (Select all that apply)*

- *Natural language / semantic search*
- *Faceted filtering (geography, time period, theme, data type, etc.)*
- *Search API for programmatic access*

- *Embedding-based or vector search*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.3.3 – Data Lineage and Quality Information in the Catalog**

**How does the data catalog surface information about data lineage, processing history, and data quality to help users assess fitness for use?**

A data catalog that records what data exists but not where it came from or how it was produced provides only a partial picture of an asset's value and limitations. Surfacing lineage information directly within catalog records — including source references, processing history, and version relationships — enables AI systems and users to make informed assessments of fitness for a specific purpose without leaving the catalog. This question assesses whether lineage documentation is integrated into catalog records and presented in a machine-readable format.

- **X:** Not applicable; option A was selected for question 2.3.1 (NSO does not have a catalog).
- **A:** Catalog entries contain no lineage or quality information beyond the dataset title and a basic description. Users have no way to assess data origin or quality from within the catalog.
- **B:** Catalog entries include a basic reference to the source of the data — such as the name of the survey or administrative system — but provide no further detail about processing steps, known limitations, or quality indicators.
- **C:** Catalog entries include a narrative description of the data's origin and methodology, and link to a methodology document or quality report. However, this information is presented in human-readable form only; lineage is not structured or machine-readable, and there is no standardized representation of quality indicators.
- **D:** Catalog entries provide structured, machine-readable lineage records tracing data from source through all processing and transformation steps. Quality information is represented through standardized indicators and links to validation reports, known data issues, and fitness-for-use assessments — giving AI systems and users a transparent and computable view of data provenance.

*Notes*

**Question 2.3.4 – Catalog Currency and Synchronization**

**How is the data catalog kept current relative to the organization's actual data holdings, and how quickly are new or revised datasets reflected in the catalog?**

A catalog that lags behind production — where new datasets appear weeks after publication, or where updates are not reflected — quickly loses credibility as an authoritative reference. For AI systems that rely on the catalog as a discovery layer, stale entries or missing records lead to silent failures: data that exists is not found, data that has been superseded is retrieved instead. This question assesses whether the catalog is maintained in near-real-time synchronization with production systems, ideally through automated integration rather than manual update processes.

- **X:** Not applicable; option A was selected for question 2.3.1 (NSO does not have a catalog).
- **A:** The catalog — if one exists — is updated infrequently and on an ad hoc basis. There is no defined process or responsibility for keeping it synchronized with actual data holdings. Catalog entries may be significantly out of date.
- **B:** The catalog is updated manually when staff remember to do so or when a major publication cycle prompts an update. New datasets may be added with a significant lag, and revisions to existing datasets are not always reflected in catalog entries.
- **C:** A defined process and clear responsibilities exist for keeping the catalog updated. Updates are made consistently at the time of each data release, but the process is manual — catalog entries are created or revised by staff rather than generated automatically from production systems.
- **D:** Catalog entries are generated or updated automatically when datasets are created, revised, or retired in production systems. Near-real-time synchronization between production and the catalog ensures that the catalog accurately reflects current holdings at all times, with no manual intervention required for routine updates.

**If answer is C or D:**

*Which persistent identifier system(s) does the organization use? (Select all that apply)*

- *DOI (Digital Object Identifier)*
- *Handle System*
- *ARK (Archival Resource Key)*
- *Internal stable URI scheme*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.3.5 – Advance Release Calendar and Change Log**

**Does the organization publish an advance release calendar for upcoming data releases and a structured log of changes to existing datasets?**

Advance release calendars and dataset change logs reduce uncertainty for automated users. For AI systems and pipelines that periodically ingest official statistics, machine-readable release signals and structured change descriptions support monitoring, reproducibility, and correct interpretation of time series when updates occur.

- **A:** Neither an advance release calendar nor a change log is published. Releases occur without prior announcement, and changes to existing datasets are not systematically recorded or communicated.

- **B:** A release calendar or a change log exists, but not both. Whichever is available is maintained irregularly, not always up to date, and accessible only in human-readable form (e.g., a web page or document).
- **C:** Both an advance release calendar and a change log are published and consistently maintained. Both are accessible in human-readable form, but neither is available in machine-readable or structured formats that could be consumed programmatically.
- **D:** A machine-readable advance release calendar (e.g., structured files or API-accessible feeds) and a detailed, versioned change log for all key datasets are published and consistently maintained. Changes are documented with sufficient granularity for automated monitoring and for AI systems to detect and respond to updates.

**If answer is D:**

*Provide a link to the machine-readable release calendar or change log.*

*Notes*

**Question 2.3.6 – Persistent Identifiers for Datasets**

**To what extent does the organization assign and manage persistent, globally unique identifiers for its datasets and dataset versions?**

For AI systems and automated pipelines to reliably cite, retrieve, and track statistical datasets over time, every dataset must be reachable through a stable, globally unique identifier that does not change as websites are restructured, catalog systems are migrated, or new versions are released. Without persistent identifiers, references to datasets embedded in code, publications, model documentation, or downstream data products become broken links — silently pointing to nothing, or worse, to different content than originally intended. This is not merely a convenience issue: in AI development workflows, the ability to reproduce a result depends on the ability to retrieve the exact version of the data that was used to produce it. Version-level identifiers are therefore as important as dataset-level ones, since a new release of a dataset may differ substantially from its predecessor in coverage, methodology, or values. Beyond reproducibility, persistent identifiers are the mechanism through which a dataset acquires a stable identity in the broader data ecosystem — enabling citation in academic and policy literature, indexing by data discovery platforms, and unambiguous referencing in AI training documentation and model cards. This question assesses the extent to which the NSO has put in place the governance, tooling, and operational processes necessary to assign, maintain, and resolve persistent identifiers consistently across its full catalog and across dataset versions.

- **A:** Datasets are not assigned persistent identifiers. There are no stable, resolvable IDs — catalog links and dataset URLs may change over time without redirection, and there is no policy or process for identifier assignment.
- **B:** Some datasets have stable internal identifiers, and a small number may have been assigned DOIs or similar persistent identifiers. However, practices vary across teams and dataset types, version-level identifiers are rarely used, and there is no systematic governance over identifier assignment or maintenance.
- **C:** Most priority datasets are assigned persistent identifiers with resolvable landing pages. Versioning is supported for key releases, and a policy for identifier assignment and maintenance exists. However, coverage is not yet universal, and the process is not fully automated.
- **D:** All cataloged datasets — and their individual versions — are assigned globally unique persistent identifiers (e.g., DOIs) with resolvable landing pages, machine-readable metadata, and version-level granularity. Governance covers identifier minting, persistence guarantees, and broken-link maintenance.

**If answer is C or D:**

*Which persistent identifier system(s) does the organization use? (Select all that apply)*

- *DOI (Digital Object Identifier)*
- *Handle System*
- *ARK (Archival Resource Key)*
- *Internal stable URI scheme*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*
