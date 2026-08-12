---
zone: dimensions
title: "Dimension 2.6: Data Licensing"
source_start_line: 1311
---

**Dimension 2.6: Data Licensing**

Reviews the clarity, openness, and machine-readability of the licenses governing the use of the organization's data products. Licensing is a frequently underestimated barrier to AI readiness: even where data is technically accessible, ambiguous or restrictive licensing conditions can prevent its responsible inclusion in AI training pipelines, limit its use in commercial or research applications, and create legal uncertainty for downstream users. This dimension assesses whether the organization has adopted clear, standardized licenses — ideally aligned with open data principles — that are consistently applied across its portfolio, expressed in machine-readable formats, and that explicitly address the use of statistical data for AI training and inference. It also considers whether licensing policy is reviewed and updated in response to the evolving AI landscape, including the growing demand for officially sanctioned training datasets.

**Question 2.6.1 – Type of License Applied to Public Data Products**

**What type of license does the organization apply to its public data products?**

The legal terms under which data is released are a decisive factor for AI developers and organizations that wish to use statistical data in training, building, or operating AI systems. Restrictive or ambiguous licenses — including custom government licenses, non-commercial restrictions, or the absence of any explicit license — effectively exclude NSO data from a wide range of legitimate AI applications. Standard open licenses such as Creative Commons Attribution (CC BY 4.0) have well-understood terms and are accepted by the widest range of data consumers. This question assesses whether the NSO applies open, standardized licenses to its data products.

- **A:** No explicit license is applied to data products, or different datasets carry conflicting and irreconcilable terms of use. The legal conditions for data reuse are unclear or unknown to users.
- **B:** The organization uses a custom-drafted license or a general "Terms of Use" policy. While the terms may be internally clear, they are non-standard and unlikely to be recognized by international users, automated systems, or AI developers without manual review and interpretation.
- **C:** The organization uses a standardized national or government-specific open license. While it enables reuse, it may be unfamiliar to international users and software tools, and may not explicitly address commercial reuse or machine learning use cases, creating uncertainty for AI developers.
- **D:** All public data products are consistently released under a specific, internationally recognized open license — such as Creative Commons CC BY 4.0 — as part of a formal, organization-wide open data policy. The license is applied uniformly and is well understood by international users and automated systems.

*Notes*

**Question 2.6.2 – Association of License with Each Individual Dataset**

**How clearly is the license associated with each individual dataset?**

A license stated only at the level of the website or the institutional policy is insufficient if individual datasets are not explicitly tagged with the applicable license at the point of access — in the catalog record, the API response, and the data file itself. Without dataset-level tagging, automated systems cannot reliably determine what rights apply to a specific data product, leading to either unintended misuse or conservative non-use. This question assesses whether license information is associated with every individual dataset in a consistent and explicit manner.

- **A:** There is no information linking datasets to any license or terms of use. Users have no basis for determining whether or how data may be reused.
- **B:** Licensing information exists but is difficult to find — buried within a report, a readme file, or a separate legal document. It is not consistently associated with individual datasets and requires active searching to locate.
- **C:** A single, blanket licensing policy is stated on the website — for example, in the footer or on a dedicated "Terms of Use" page. The assumption is that this policy covers all data unless a dataset-specific exception is noted. No per-dataset license tag is provided.

- **D:** Every dataset is explicitly and individually tagged with its applicable license. License information is prominently displayed on the data download page, included as a mandatory field in the dataset's metadata record, and returned in API responses — ensuring that any system consuming the data programmatically can determine usage rights without visiting the website.

*Notes*

**Question 2.6.3 – Machine-Readability of Licensing Information**

**To what extent is licensing information expressed in a machine-readable form that automated systems can interpret without human intervention?**

Even when a license is correctly applied and tagged at the dataset level, it must be expressed in a form that automated systems can parse without human interpretation. Expressing license information as a resolvable URI — for example, the canonical URL of a Creative Commons license — allows software to identify, compare, and enforce license terms programmatically. This question assesses whether the NSO's license information is expressed in machine-readable form within its metadata, API responses, and catalog records.

- **A:** Licensing information, where it exists, is available only through human-readable text — such as a paragraph on a webpage or a disclaimer in a document. No structured or machine-readable representation of the license is provided.
- **B:** The license name is mentioned in a text field within the metadata record — for example, written as "Creative Commons Attribution 4.0" in a description field — but it is not expressed as a standardized identifier. Automated systems cannot reliably parse or compare this information across datasets.
- **C:** The license is identified using a standardized name or code in a dedicated metadata field, making it consistently locatable and human-readable, but it is not yet expressed as a resolvable URI. Some automated processing is possible, but the representation remains ambiguous for systems that require formal identifiers.
- **D:** The license is expressed as a standard, resolvable machine-readable URI — for example, https://creativecommons.org/licenses/by/4.0/ — included in metadata according to a recognized standard such as DCAT or schema.org. This allows any automated system to unambiguously determine the license type and its terms without human interpretation. License information is returned in this form in API responses as well as in downloadable metadata records.

*Notes*

**Question 2.6.4 – Explicit Coverage of AI and Machine Learning Use in the License**

**Does the license applied to the organization's data explicitly address ML/AI model training, AI-derived products (i.e. model outputs that incorporate the data), and commercial reuse by AI developers?**

Standard open licenses were largely designed before the era of large-scale AI training and do not always address clearly whether training a machine learning model on licensed data constitutes a permissible use. Some AI developers — particularly commercial ones — require explicit confirmation that a license permits use for model training and that AI-derived products are permitted. This question assesses whether the NSO's licensing framework explicitly addresses AI and machine learning use cases, reducing legal uncertainty for the widest possible range of downstream users.

- **A:** The organization has not considered whether its current license addresses AI or machine learning use cases. It is unclear whether training an AI model on the data, or using AI-derived outputs commercially, is permitted under the current terms.
- **B:** The organization is aware that its current license may not fully address AI use cases — such as ML training, generation of AI-derived outputs, or commercial redistribution by AI developers — but has not yet taken steps to update or clarify its licensing terms.
- **C:** The organization has issued a supplementary statement or guidance note clarifying how its existing license applies to AI and ML use cases — for example, confirming that ML training is a permitted use and specifying attribution requirements for AI-derived products. This guidance is human-readable but has not been formally incorporated into the license itself or expressed in machine-readable form.
- **D:** The organization's license — or an accompanying machine-readable rights statement — explicitly and unambiguously addresses AI and ML use, including: permission for ML training on the data; attribution requirements for AI-derived products or outputs; and explicit permission for commercial use by AI developers and redistributors. This information is expressed in machine-readable form alongside the dataset and in API responses.

**If answer is C or D:**

*Describe or provide a link to the license clause, supplementary statement, or rights statement that addresses AI and machine learning use.*

*Notes*
