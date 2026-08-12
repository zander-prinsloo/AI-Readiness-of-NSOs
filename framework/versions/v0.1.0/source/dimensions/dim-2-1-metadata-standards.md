---
zone: dimensions
title: "Dimension 2.1: Metadata Standards and Classifications"
source_start_line: 723
---

**Dimension 2.1: Metadata Standards and Classifications**

Assesses the adoption of standardized, machine-actionable metadata schemas that enable AI systems to discover, interpret, and correctly use the organization's statistical data. For AI applications — particularly retrieval-augmented generation, automated data integration, and agentic data consumption — metadata is not a supplementary convenience but a functional prerequisite: it is through metadata that a system determines what a dataset contains, how it was produced, what its limitations are, and whether it is appropriate for a given task. This dimension examines whether the organization has adopted recognized international metadata standards, exposes metadata in structured and web-optimized formats, uses controlled vocabularies and classifications consistently, and documents data provenance and lineage in ways that AI systems can interpret and act on.

**Question 2.1.1 – Adoption of Metadata Standards**

**To what extent does the organization use recognized metadata standards to document its data products?**

The value of statistical data for AI applications depends critically on whether it is described using machine-actionable metadata. When metadata conforms to internationally recognized standards such as SDMX (for indicators), DDI (for microdata), or ISO 19115 (for geospatial data), AI systems can interpret, combine, and reuse data without requiring manual intervention. Conversely, metadata that exists only in human-readable formats (narrative PDFs, proprietary schemas) is effectively invisible to automated pipelines. This question assesses the extent to which the NSO has transitioned its metadata infrastructure from documentation to machine-actionable description.

- **A:** Data products are disseminated with little or no metadata beyond a title and a brief description. There is no organizational standard or practice for documenting data.
- **B:** Metadata is documented in an ad hoc manner, using non-standardized formats such as Word documents or PDF reports. Documentation primarily serves human interpretation and is not structured for automated processing.
- **C:** The organization has adopted one or more recognized national or international metadata standards, but their application is uneven: key datasets may be well documented, while others have only partial or incomplete metadata records.
- **D:** All key data products are documented using internationally recognized metadata standards appropriate to the data type (e.g., DDI for microdata, SDMX for indicators, ISO 19115 for geospatial data). Metadata is created, validated, and maintained as an integral part of the data production lifecycle.

***If answer is C or D:***

*Which metadata standard(s) does the organization apply? (Select all that apply)*

- *Country-specific metadata standards*
- *DDI (Data Documentation Initiative) — for microdata*
- *SDMX (Statistical Data and Metadata Exchange) — for indicators and time series*
- *ISO 19115 / 19119 / 19110 — for geospatial datasets and services*
- *Dublin Core*
- *Croissant or schema.org*
- *DCAT*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.1.2 – Management of Classifications, Concepts, and Vocabularies**

**How does the organization manage the classifications, concepts, and controlled vocabularies used across its data products?**

Even well-structured metadata loses much of its interoperability value if the concepts it references — variables, classifications, geographic units, time periods — are expressed using locally defined or inconsistent terminology. Controlled vocabularies and standard ontologies (such as those maintained by the SDMX Global Registry or domain-specific bodies) allow AI systems to perform reliable query expansion, entity resolution, and cross-dataset alignment. This question assesses whether the NSO manages its classifications and vocabularies in a centralized, version-controlled, and machine-readable manner.

- **A:** There is no formal management of classifications or concepts. The meaning of variables is implicit or defined only within individual data files, with no shared reference.
- **B:** Different departments or surveys define and apply their own classifications and concepts independently. There is no central authority or registry, leading to semantic inconsistencies between datasets.
- **C:** Standardized classifications and controlled vocabularies are officially adopted and recommended across the organization. However, they are maintained in static files (e.g., spreadsheets or documents) and their consistent application across data production systems is not systematically enforced or verified.
- **D:** The organization maintains its key statistical concepts, classifications, and controlled vocabularies in a centralized, machine-readable registry or ontology manager. These are linked to international standards, versioned, and consistently used across datasets to support semantic interoperability.

**If answer is D:**

*Provide a link to the publicly accessible classification registry or code list repository.*

*Notes*

**Question 2.1.3 – Linkage Between Data and Metadata**

**How is metadata linked to the data it describes, and can that link be resolved automatically?**

For AI systems to reliably trace a data point back to its authoritative description, every dataset or data product must be associated with a stable, globally resolvable identifier that links it to its corresponding metadata record. Without such linkage, metadata and data become decoupled over time as systems evolve — a condition that undermines auditability and provenance tracking. This question assesses whether datasets are systematically assigned persistent identifiers (such as DOIs or catalog URIs) and whether those identifiers resolve unambiguously to the correct metadata.

- **A:** No reliable link exists between data files and their metadata. Data is disseminated as-is, with no systematic association to documentation.
- **B:** The link between data and metadata is informal and manual: metadata may exist in a separate document or in a different part of the website, and users must search for it and match it to the correct dataset themselves.
- **C:** Metadata is stored separately from the data but is consistently associated through naming conventions, co-location on the same download page, or explicit cross-references. The association is reliable but requires manual steps to resolve.
- **D:** A persistent, machine-resolvable identifier links each data product to its full metadata record. Data files or API responses include a direct reference to the metadata (e.g., a DOI or catalog URI in the file header or response), enabling automated discovery and interpretation without human intervention.

**If answer is D:**

*Provide an example of a persistent identifier (e.g., DOI, catalog URI) used to link a data product to its metadata.*

*Notes*

**Question 2.1.4 – Machine-Readable Publication and Web-Discoverability of Metadata**

**In what format does the organization publish its metadata, and how discoverable is it by automated systems and AI applications?**

A growing share of data discovery now occurs through AI-powered search engines and large language models that crawl the web and index structured content. NSOs whose metadata is not expressed in web-compatible formats such as schema.org, DCAT, or Croissant are effectively absent from these discovery pathways, regardless of the quality of their internal metadata. This question assesses whether the NSO publishes a web-ready subset of its metadata in formats that are legible to web crawlers and AI indexing systems.

- **A:** Metadata is published only or mostly in human-readable formats (e.g., PDF documents, HTML narrative pages, or printed questionnaires). It is not structured for automated processing.
- **B:** Metadata is available in structured formats (e.g., XML or spreadsheet exports), but these do not conform to web-ready standards and are not indexed or discoverable by search engines or AI crawlers.
- **C:** Metadata is published in standard machine-readable formats (e.g., DDI-XML, SDMX-ML) and is accessible programmatically. However, it has not been mapped to web-discovery standards such as DCAT, schema.org, or Croissant, limiting its discoverability by general-purpose AI and search systems.
- **D:** Metadata is published in open, machine-readable formats (e.g., JSON-LD, DCAT, schema.org) with persistent identifiers and provenance fields. A web-ready subset is mapped to widely used discovery standards, enabling indexing by search engines and consumption by AI applications without additional transformation.

**If answer is C or D:**

*Which machine-readable formats or discovery standards does the organization use? (Select all that apply)*

- *DDI-XML or DDI-RDF*
- *SDMX-JSON or SDMX-ML*
- *DCAT (Data Catalog Vocabulary)*
- *schema.org / Dataset markup*
- *Croissant (ML dataset schema)*
- *JSON-LD with custom vocabulary*
- ***Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_***

*Notes*

**Question 2.1.5 – Provenance and Lineage Documentation**

**To what extent does the organization document the provenance and lineage of its data products — including their sources, processing steps, and version history?**

AI systems used in downstream applications are only as trustworthy as the data they consume. The ability to trace a statistical estimate back through its collection, processing, and transformation history — what is commonly referred to as data lineage — is a prerequisite for responsible AI use. Without lineage documentation, it is impossible for data users to assess fitness for purpose, detect errors propagated across datasets, or reproduce results. This question assesses whether the NSO maintains machine-readable lineage records and whether those records are exposed to external users.

- **A:** No provenance or lineage information is systematically documented. The origin and processing history of data products are not recorded in any retrievable form.
- **B:** Basic provenance information — such as the data collection period, the responsible agency, and the primary data source — is recorded informally, typically in a narrative report or publication. It is not structured or machine-readable.
- **C:** Provenance and lineage information is documented in structured metadata fields (e.g., source, methodology, collection instrument, responsible agency), but coverage is incomplete across datasets, and the information is not linked to version histories or to upstream and downstream datasets.

- **D:** Comprehensive provenance and lineage are documented in machine-readable metadata for all key data products. This includes data sources, processing and transformation steps, responsible agencies, and a structured version history with a documented versioning scheme (e.g. release identifiers, major/minor revision labels). Human- and machine-readable changelogs are published when data or methodology changes.

**If answer is D:**

*Describe or link to an example of a machine-readable provenance or lineage record for one of your key datasets.*

*Notes*
