---
zone: dimensions
title: "Dimension 2.5: Agentic AI Access and Generative AI for Dissemination"
source_start_line: 1190
---

**Dimension 2.5: Agentic AI Access and Generative AI for Dissemination**

Evaluates whether the organization's data products are accessible to autonomous AI agents — systems that retrieve, interpret, and use data without direct human intermediation, and that may combine data from multiple sources in the course of completing a task. While conventional API access enables programmatic retrieval by human-directed applications, agentic access goes further: it requires that data sources be discoverable by agents, that the terms and scope of permitted access be communicated in machine-readable form, and that emerging protocols — such as the Model Context Protocol (MCP) — be implemented to allow AI systems to interact with trusted statistical data directly. This is an emerging dimension where standards are still being established and organizational readiness varies widely. The assessment uses a forward-looking maturity scale that acknowledges early-stage engagement as a valid and meaningful position, while identifying the trajectory toward full agentic readiness.

**Question 2.5.1 – Use of Generative AI for Data Dissemination**

**Does the organization use generative AI tools — such as AI-powered chatbots, natural language summaries, or AI-generated narratives — for official data dissemination to the public?**

Large language models and retrieval-augmented generation systems are increasingly used to generate narrative summaries, answer user queries, and produce automated commentary on statistical releases. These applications offer significant potential to expand access to official statistics for non-specialist audiences. However, they also carry the risk of producing plausible but inaccurate content — particularly when the underlying model is not strictly grounded in canonical data sources. This question assesses whether the NSO has begun to explore or deploy GenAI for dissemination purposes, and whether it has put in place the safeguards necessary to ensure accuracy, attribution, and transparency.

- **X:** Not applicable; option A was selected for the gateway question (the organization does not have planned or ongoing AI activities).
- **A:** The organization does not use generative AI for data dissemination and has no active plans to do so. Dissemination relies entirely on conventional formats (publications, dashboards, data downloads).
- **B:** The organization is aware of the potential of generative AI for dissemination and has begun internal discussions or informal experimentation, but no official pilot or policy is in place. Generative AI is not used in any public-facing dissemination.
- **C:** The organization is running a controlled pilot of generative AI for dissemination — either in a non-public environment or publicly with explicit labeling as experimental. A governance and quality review process is under development but not yet fully implemented.
- **D:** The organization uses generative AI for public data dissemination under a formal governance framework. This includes mandatory human oversight of AI-generated outputs before publication, continuous monitoring for factual accuracy and hallucinations, and mechanisms to ensure traceability of AI-generated content to authoritative source data.

**If answer is C or D:**

*Which generative AI dissemination modalities does the organization currently use or pilot? (Select all that apply)*

- *AI-powered chatbot for querying statistical data in natural language*
- *Automated natural language summaries of statistical releases*
- *AI-generated data narratives or press release drafts*
- *AI-assisted translation of statistical content*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.5.2 – Adoption of the Model Context Protocol (MCP)**

**To what extent has the organization adopted the Model Context Protocol (MCP) — or an equivalent standardized agent-integration interface — to make its data, metadata, and analytical tools accessible to AI applications?**

The Model Context Protocol is an emerging standard that enables AI agents to interact directly and reliably with external data services, including statistical APIs, in a structured and self-describing manner. An NSO that implements an MCP server allows AI systems to discover its capabilities, formulate valid queries, and retrieve authoritative data autonomously — without requiring custom integration code. While adoption of MCP is at an early stage globally, it represents the direction of travel for agentic AI access to structured data and is increasingly relevant as a forward-looking readiness indicator. This question assesses where the NSO stands on the spectrum from awareness to active implementation.

- **X:** Not applicable; option A was selected for the gateway question (the organization does not have planned or ongoing AI activities).

- **A:** The organization has no awareness of the Model Context Protocol or comparable approaches for exposing data services to AI systems in a standardized way. No steps have been taken in this direction.
- **B:** The organization is aware of the Model Context Protocol and understands its relevance for AI integration, but has not yet started any implementation and has no concrete plans to do so in the near term.
- **C:** The organization is actively developing or piloting an MCP implementation. Selected data services or tools are being exposed to AI applications through MCP on an experimental basis. The implementation is not yet production-grade or publicly supported.
- **D:** The organization has deployed a production-grade MCP implementation that exposes its data services, APIs, and relevant analytical tools to AI applications in a standardized and governed way. The MCP server is publicly documented and discoverable, enabling external AI tools and agents to integrate with the organization's resources without bespoke integration work.

**If answer is C or D:**

*Which of the following organizational resources are currently exposed via MCP or equivalent? (Select all that apply)*

- *Statistical data and time series (via data API)*
- *Metadata and data catalog*
- *Geospatial datasets*
- *Analytical tools or models*
- *Document or publication search*
- *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*

*Notes*

**Question 2.5.3 – AI-Optimized Data Formats and ML-Ready Datasets**

**To what extent does the organization publish datasets in formats or with documentation specifically designed to support machine learning and AI applications?**

Not all AI applications consume data through APIs in real time. Many rely on bulk datasets that are preprocessed, cleaned, and formatted for machine learning workflows. Providing datasets in ML-ready formats — such as Parquet or Apache Arrow, accompanied by standardized dataset cards documenting variables, known issues, intended uses, and licensing — dramatically reduces the preparation burden for AI developers and reduces the risk of misuse stemming from misunderstanding of the data. This question assesses whether the NSO offers such formats and whether its dataset documentation meets the standards expected by the machine learning community.

- **X:** Not applicable; option A or B was selected for question 2.5.1 (the organization does not use generative AI for data dissemination).
- **A:** Datasets are published exclusively in formats designed for human consumption — such as PDF tables, formatted Excel workbooks, or narrative publications. No structured, machine-readable data files are available for download.
- **B:** Datasets are available for download in generic structured formats (e.g., unformatted CSV or JSON), but without accompanying schema documentation, data dictionaries, or any information about data types, value ranges, or coding conventions. These files require significant manual preparation before they can be used in an analytical or machine learning pipeline.
- **C:** Key datasets are published in structured, well-documented formats with accompanying data dictionaries or schema files that define field names, data types, units, and value codes. This documentation is sufficient for an experienced data scientist to prepare the data for ML use, but no ML-specific packaging or discoverability metadata is provided.
- **D:** The organization publishes datasets in formats or packages specifically designed for ML and AI consumption — for example, using the Croissant schema for dataset description, or publishing structured data files (e.g., CSV or Parquet) with machine-readable schema documentation in JSON or JSON-LD. Dataset cards or structured ML metadata describe intended uses, known biases, and limitations. These packages are registered in ML-oriented discovery platforms or include markup that makes them discoverable by AI tools.

**If answer is C or D:**

*Which of the following does the organization currently provide alongside its datasets? (Select all that apply)*

- *Data dictionary or variable codebook in machine-readable format*
- *Formal schema file (e.g., JSON Schema, Frictionless Data descriptor)*
- *Croissant metadata for ML dataset description*
- *Structured data files optimized for large-scale processing (e.g., Parquet, Arrow)*
- *Dataset card describing intended uses, known limitations, and biases*
- *Other (specify)*

*Notes*

**Question 2.5.4 – Retrieval-Augmented Generation (RAG) Architecture Quality and Grounding Assurance**

**Where the organization uses retrieval-augmented generation (RAG) or equivalent grounding architecture for AI-mediated data dissemination, to what extent is the retrieval component designed, tested, and monitored to ensure that generated outputs are factually grounded in authoritative source data?**

Retrieval-Augmented Generation is only as trustworthy as its retrieval component. A GenAI dissemination system can use RAG in name while producing factually incorrect outputs because the retrieval step fails to return the relevant context — due to poor chunk strategy, a weak embedding model, or a retrieval index that does not cover the full data catalog. For NSOs, where a generated response carries institutional authority, retrieval quality is the primary technical determinant of trustworthiness. This question assesses whether the organization treats retrieval quality as a governance concern central to AI-readiness.

- **X:** Not applicable; the organization does not use RAG or any grounded GenAI system for dissemination.
- **A:** The organization uses a GenAI dissemination system but has not assessed the quality of its retrieval component. Retrieval failures—cases where the system generates a response without relevant context—are not detected or measured.
- **B:** The retrieval component is implemented and functional, but its quality has been assessed only informally. There is no defined retrieval benchmark, no measurement of retrieval precision or recall, and no monitoring of cases where the system generates a response that is unsupported by the retrieved context (context faithfulness failures).
- **C:** Retrieval quality is evaluated as part of system development using a defined set of test queries with known expected responses. Retrieval precision and context faithfulness are measured for this test set. However, evaluation is not automated, is not repeated continuously after deployment, and retrieval quality metrics are not reported to the governance body.
- **D:** Retrieval quality is treated as a production metric equivalent in importance to model accuracy. Automated evaluation pipelines measure retrieval precision, context recall, and context faithfulness on a continuous or scheduled basis using frameworks such as RAGAS, TruLens, or equivalent. Retrieval failures—responses generated without supporting context—are logged, reviewed, and fed back into index and chunk strategy improvements. The retrieval index is constrained to the organization’s canonical data sources; retrieval from open-web sources is either prohibited or explicitly governed with separate disclosure requirements. Retrieval quality metrics are reported to the AI governance body as part of regular system health reviews.

**If answer is C or D:**

| *Describe the retrieval architecture: chunking strategy, embedding model, vector store or search index technology, and the scope of the data sources indexed.*                       |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| *Describe the evaluation framework used to measure retrieval quality (e.g., DeepEval, RAGAS, TruLens, custom), and indicate whether evaluation is run continuously or periodically.* |
| *Indicate whether the retrieval index is constrained to the organization's own canonical data, and describe any governance rules around retrieval from external sources.*            |

*Notes*

**Question 2.5.5 – Synthetic Data Generation and Publication**

**To what extent does the organization generate and publish synthetic datasets — statistically representative datasets produced by a model trained on real data rather than derived directly from individual records — to support AI training, research access, and external AI development without compromising confidentiality?**

Synthetic data occupies a unique position in the AI-readiness landscape for NSOs. From a "Data for AI" perspective, synthetic datasets can be published under open licenses and made available for AI training and research without the confidentiality constraints that restrict access to original microdata — dramatically expanding the pool of AI developers who can work with official statistical data. From an "AI for Data" perspective, synthetic data generation is itself an AI technique that requires governance: the fidelity, bias properties, and privacy guarantees of a synthetic dataset are not automatic, and a poorly generated synthetic dataset can expose sensitive information through membership inference attacks or encode the biases of the original data with greater opacity. This question assesses maturity across both dimensions.

- **A:** The organization does not generate or publish synthetic data and has not assessed whether doing so would be feasible or valuable for its data portfolio. Synthetic data generation is not part of any current or planned AI initiative.
- **B:** The organization is aware of synthetic data as a concept and has identified datasets where it might be applicable, but no technical evaluation, pilot, or governance discussion has taken place. No synthetic datasets have been generated or published.
- **C:** At least one synthetic dataset has been piloted with fidelity evaluation, but no privacy risk assessment has been completed, no dataset has been published, and no governing policy exists.
- **D:** A documented synthetic data program is in place covering: approved methods; mandatory fidelity evaluation (distributional similarity, utility preservation, correlation structure); mandatory privacy risk assessment — including membership inference testing — before any publication; and licensing terms for published datasets. At least one synthetic dataset has been published under an open license with a data card documenting the method, fidelity metrics, limitations, and privacy evaluation. Published synthetic datasets are treated as first-class data products subject to the same catalog, metadata, and versioning standards as primary statistical outputs.

**If answer is C or D:**

| *Which synthetic data generation methods has the organization used or evaluated? (Select all that apply)*  - *Statistical synthesizers (sequential regression, CART-based, e.g., Synthpop)* - *Generative Adversarial Networks (GANs) — including CTGAN, TVAE* - *Variational Autoencoders (VAEs)* - *Diffusion models for tabular data (e.g., TabDDPM)* - *Large language model-based tabular synthesis (e.g., REaLTabFormer)* - *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*   |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| *Has formal privacy risk evaluation been conducted? If yes, describe the evaluation method (e.g., membership inference attack testing, singling-out risk assessment) and summarize the findings.*                                                                                                                                                                                                                                                                                                                                |
| *Has the synthetic dataset been published? If yes, provide a link and describe the accompanying data card or documentation.*                                                                                                                                                                                                                                                                                                                                                                                                     |
| *Describe the fidelity metrics used to evaluate synthetic data (e.g., marginal distributions, pairwise correlations, downstream ML utility) and indicate whether these are published alongside the dataset.*                                                                                                                                                                                                                                                                                                                     |

*Notes*
