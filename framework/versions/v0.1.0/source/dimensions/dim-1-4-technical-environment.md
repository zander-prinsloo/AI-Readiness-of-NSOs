---
zone: dimensions
title: "Dimension 1.4: Technical Environment"
source_start_line: 329
---

**Dimension 1.4: Technical Environment**

Reviews the state of the organization's technology infrastructure as it pertains to AI adoption, spanning connectivity and power supply, cloud and hybrid architecture, data platforms, compute resources, and the software development practices needed to build and operate AI systems reliably. Particular attention is given to the integration of these components: an organization may have adequate individual elements — reasonable connectivity, some cloud access, capable staff — but lack the architectural coherence, standardization, and DevOps maturity needed to develop and sustain AI applications at scale. This dimension also assesses security frameworks specifically in relation to AI threats, and the provision of AI productivity tools that benefit staff across all functions, not only those directly engaged in AI development. Lastly, it looks at the extent to which these tools are actually used and integrated into workflows.

**Question 1.4.1 – Reliability of Electricity and Internet Connectivity**

**To what extent does the organization have reliable electricity and internet connectivity across its facilities to support AI development and production workloads?**

AI workloads — including model training, inference at scale, and the continuous operation of APIs and data pipelines — depend on reliable, high-bandwidth connectivity and uninterrupted power supply. For NSOs in many low- and middle-income countries, infrastructure constraints in these areas represent a fundamental bottleneck that conditions the feasibility and choice of AI architecture. This question establishes a baseline infrastructure readiness indicator that directly shapes what is achievable in other technical dimensions, and informs the realistic scope of any AI action plan.

- **A:** Connectivity and power are frequently disrupted (uptime below 90%; if no information is available on uptime: on average, more than once every ten days); no backup systems are in place; AI development and production workflows are routinely interrupted.
- **B:** Reliability issues are common (90–98% uptime; if no information is available on uptime: less than once every ten days); backup solutions (UPS, generators, redundant connections) exist in some facilities but are ad hoc and inconsistently maintained; monitoring is minimal.
- **C:** Connectivity and power are generally reliable (≥98% uptime; if no information is available on uptime: limited to a few cuts per year, on average) across main facilities; backup solutions are in place and tested periodically; monitoring exists but service level agreements (SLAs) are not formally defined.
- **D:** Consistently high availability (≥99.5% uptime; if no information is available on uptime: less than once per year, on average) is achieved across all facilities through redundant power and network failover systems; performance is continuously monitored against formal SLAs; backup systems are regularly tested.

**If answer is C or D:**

*Describe the backup and redundancy solutions in place and indicate whether uptime is formally monitored and reported.*

*Notes*

**Question 1.4.2 – Cloud Strategy and Architectural Design**

**To what extent has the organization defined and implemented a cloud or hybrid architecture strategy that supports AI workloads while ensuring security, compliance, and long-term flexibility?**

The shift to cloud or hybrid cloud architectures is a prerequisite for cost-effective, scalable AI workloads, enabling access to elastic compute, managed AI services, and modern data platforms without the capital expenditure of on-premises infrastructure. A documented cloud strategy signals that the organization has moved from ad hoc adoption to deliberate architectural planning, including decisions around data sovereignty, security, vendor diversification, and cost governance. This question assesses the maturity of that architectural thinking.

- **A:** The organization operates exclusively on legacy on-premises infrastructure with no cloud strategy or plan. Security and compliance implications of AI workloads have not been considered at the architectural level.

- **B:** Some cloud services are used on an ad hoc basis by individual teams, but there is no organization-wide cloud strategy. Architectural decisions are made project by project without a unifying framework, and there is no formal approach to identity and access management (IAM), encryption, or vendor dependency.
- **C:** A cloud or hybrid architecture strategy has been defined and is being implemented. It addresses key security requirements (IAM, encryption at rest and in transit) and acknowledges the risk of vendor lock-in, but implementation is incomplete and governance of cloud environments is not yet centralized or fully standardized.
- **D:** A comprehensive, formally documented cloud or hybrid architecture strategy is in place and applied consistently. It covers security controls (IAM, encryption, vulnerability scanning), compliance requirements, cost management, and vendor-neutral design principles to avoid lock-in. The strategy is owned by a designated function and reviewed regularly.

**If answer is C or D:**

| *Describe the cloud model adopted (public, private, hybrid, multi-cloud) and the main cloud service providers used.*   |
|------------------------------------------------------------------------------------------------------------------------|
| *Indicate how IAM and encryption standards are implemented and governed across cloud environments.*                    |

*Notes*

**Question 1.4.3 – Data Infrastructure for AI/ML Workloads**

**To what extent is the organization's data infrastructure capable of supporting the storage, integration, versioning, and access requirements of AI and machine learning workloads?**

AI and machine learning systems require access to well-organized, consistently formatted, and readily queryable data at scale. Organizations whose data assets remain fragmented across departmental silos, legacy systems, or incompatible formats face significant friction in developing and deploying AI applications — even when the models themselves are technically sound. This question assesses whether the organization has moved toward integrated, scalable data platforms capable of supporting the data ingestion, transformation, and serving requirements of AI/ML workloads.

- **A:** Data is fragmented across disconnected spreadsheets and departmental databases with no integration layer. The infrastructure is not suitable for systematic AI or machine learning development.
- **B:** Data is held in siloed legacy systems with no central platform. Data discovery and integration are highly manual processes, and there is no support for large-scale or unstructured data. Model training on existing infrastructure would require significant workarounds.
- **C:** A centralized data warehouse or data mart exists and is optimized primarily for business intelligence purposes. It can be partially adapted for AI workloads, but access may be slow, data versioning is limited, and support for unstructured data or streaming pipelines is incomplete.
- **D:** A modern, scalable data platform is in place, purpose-built or fully adapted for AI/ML workloads. Data is cataloged, versioned, and governed; the platform supports structured and unstructured data, reproducible training pipelines, and fine-grained access controls. Data observability tools enable monitoring of data quality and lineage across the full pipeline.

**If answer is C or D:**

| *Describe the main data platform(s) in use and indicate whether data versioning and lineage tracking are in place.*         |
|-----------------------------------------------------------------------------------------------------------------------------|
| *Indicate whether the platform supports unstructured data (text, images, audio) and streaming or real-time data ingestion.* |

*Notes*

**Question 1.4.4 – Computing Resources for AI Workloads**

**To what extent does the organization have access to sufficient computing resources — including high-performance or GPU-enabled infrastructure — to develop, train, and run AI models at the required scale?**

The computational demands of AI — particularly for training and fine-tuning machine learning models, running large-scale inference, and processing high-resolution geospatial or survey data — often exceed the capacity of standard office hardware. Access to appropriate compute resources, whether through cloud-based GPU instances, high-performance computing facilities, or managed AI platforms, is a direct enabler of what AI applications the organization can realistically develop and operate. This question assesses both the current state of compute access and the strategic intent to scale it.

- **A:** No provision for high-performance computing exists. Infrastructure is designed for standard office tasks and cannot support model training or large-scale inference workloads.

- **B:** Computing is limited to local workstations or standard on-premises servers. Small-scale experimentation is possible, but model complexity and scale are significantly constrained; staff rely on personal or free-tier cloud accounts for more demanding tasks.
- **C:** The organization has access to some high-performance computing resources (e.g., a shared on-premises GPU server or a basic cloud compute allocation), but capacity is limited, access must be requested in advance, and provisioning delays slow development cycles.

- **D:** On-demand access to scalable, GPU-enabled computing is available through a managed cloud or hybrid arrangement, integrated with the organization's security and identity management framework. Compute resources can be provisioned rapidly, scaled to workload requirements, and costs are monitored and optimized.

**If answer is C or D:**

*Describe the computing resources available for AI workloads (type, scale, on-premise or cloud) and indicate whether GPU or other accelerated computing is accessible.*

*Notes*

**Question 1.4.5 – Development, Testing, and Staging Environments**

**To what extent does the organization maintain separate, well-governed development, testing, and staging environments that allow AI systems to be built, validated, and updated safely before production deployment?**

Rigorous AI development practice requires that new models, pipelines, and system changes be developed and validated in environments that are isolated from production systems, enabling controlled testing without risk to operational data or published outputs. The absence of such environments — or the practice of developing directly in production — introduces quality and security risks that are particularly consequential for an NSO, where errors in AI-assisted outputs can affect the integrity of official statistics. This question assesses the maturity of the organization's software development lifecycle practices in the context of AI.

- **X:** Not applicable; the organization does not develop software, automated pipelines, or AI systems of any kind.

- **A:** No separation of environments exists. Development and experimentation occur directly in production systems, creating significant risks of disruption, data corruption, and unvalidated model deployment. There is no concept of a staging or testing environment in current practice.
- **B:** Some informal separation between development and production exists, but it is inconsistent across teams and projects. Testing before deployment is largely manual and undocumented; there are no standardized procedures for validating changes or rolling back deployments.
- **C:** Formal development and production environments are maintained and separated. A staging or pre-production environment exists for some systems, and basic automated testing is applied before deployment. However, environment parity is not guaranteed, and the process is not consistently applied across all AI projects.
- **D:** Fully separated, standardized development, testing, staging, and production environments are maintained for all AI systems. Reproducible pipelines and automated validation procedures ensure that any change — including model updates — is tested against realistic conditions before deployment. Environment configurations are version-controlled, and rollback procedures are documented and tested.

**If answer is C or D:**

*Describe the environment architecture in place and indicate whether automated testing and rollback procedures are applied to AI model deployments.*

*Notes*

**Question 1.4.6 – IT Security Framework for AI**

**To what extent has the organization's information security framework been updated to address the specific vulnerabilities and risks introduced by AI systems?**

AI systems introduce specific cybersecurity vulnerabilities that go beyond those addressed by conventional IT security frameworks, including adversarial attacks, data poisoning during model training, model extraction and inversion, and the exploitation of AI APIs. For NSOs, which handle sensitive microdata and administrative records, and which are increasingly exposing APIs to external users, these risks are material and must be explicitly addressed. This question assesses the extent to which the organization's security framework has been updated to account for AI-specific threat vectors.

- **A:** The security implications of AI have not been considered. The organization lacks awareness of AI-specific threats and the tools or policies to address them.

- **B:** AI projects are subject to general IT security policies that were not designed with AI-specific risks in mind. Threats such as model theft, data poisoning, adversarial attacks, and prompt injection are not addressed in security procedures.
- **C:** The security team is aware of AI-specific risks and reviews high-profile or sensitive AI projects on a case-by-case basis. Some AI-specific controls have been identified, but they have not yet been formally incorporated into the organization's security policy or systematically applied across all AI projects.
- **D:** The information security policy has been formally updated to include AI-specific controls covering a comprehensive range of threats (model theft, data poisoning, adversarial inputs, prompt injection, supply chain risks). Security requirements are integrated into the AI project lifecycle and enforced through the MLOps pipeline; compliance is monitored and audited regularly.

**If answer is C or D:**

*Describe the AI-specific security controls in place and indicate whether they are formally documented in the organization's security policy.*

*Notes*

**Question 1.4.7 – Standardization of Software, MLOps Tools, and Interoperability Standards**

**To what extent has the organization standardized its AI development tools and ML operations platforms, and aligned its technical infrastructure with interoperability standards that enable data and metadata exchange with peer organizations and international systems?**

The proliferation of AI tools and frameworks without organizational standardization leads to fragmentation, duplication of effort, and systems that cannot easily be maintained, audited, or transferred between teams. MLOps practices — including versioning of data, code, and models; automated testing; and continuous monitoring of model performance in production — are essential for operating AI systems reliably over time. This question assesses whether the organization has defined and enforced standards for its AI toolchain and MLOps practices, and whether it has adopted interoperability standards that facilitate integration with external systems and peer organizations.

- **A:** No approved or centrally supported tools exist for AI development. Any use of AI tools is experimental, without IT support or standardization. The organization has not considered interoperability standards for data or metadata.
- **B:** Teams use whatever tools they prefer, resulting in a fragmented ecosystem with no standardized collaboration or deployment processes. Some basic practices (e.g. ad hoc version control) exist in pockets but are not mandated or systematized. Interoperability standards (e.g., SDMX, DDI, DCAT-AP, or equivalent national/international standards) are known in principle but not systematically implemented in the technical infrastructure.
- **C:** An approved set of standard open-source libraries and development tools (e.g., Python, PyTorch, scikit-learn) is defined and supported by IT. Version control is in place, but model deployment remains largely manual. Key interoperability standards are partially implemented, primarily for data dissemination, but machine-actionable metadata and automated exchange are not yet fully operational.
- **D:** A standardized, centrally managed MLOps platform supports the full AI lifecycle, including automated training, deployment, monitoring, and retraining pipelines. The technical infrastructure is fully aligned with relevant interoperability standards (e.g. SDMX for data exchange; DDI and DCAT-AP for metadata), making data and metadata machine-actionable and enabling seamless exchange with peer NSOs and international systems.

**If answer is C or D:**

| *List the main tools and platforms in use across the AI development lifecycle (data engineering, model development, deployment, monitoring).*   |
|-------------------------------------------------------------------------------------------------------------------------------------------------|
| *Indicate which interoperability standards (e.g., SDMX, DDI, DCAT-AP) are currently implemented and at what level of completeness.*             |

*Notes*

**Question 1.4.8 – Provision of AI Productivity Tools**

**To what extent does the organization provide its staff with secure, managed access to AI-assisted productivity tools — such as generative AI assistants, code generation tools, and LLM APIs — under clear governance and usage policies?**

Beyond purpose-built AI applications for statistical production, general-purpose AI productivity tools — including large language model assistants, code generation tools, and AI-enhanced office applications — offer significant efficiency gains for staff across many functions. Making these tools available in a secure, enterprise-managed manner, with appropriate usage policies, is increasingly a basic condition of a competitive and productive working environment. This question assesses the degree to which the organization has addressed this dimension of AI adoption, which complements the more specialized infrastructure assessed in the preceding questions.

- **A:** No centrally provided or approved AI productivity tools are available. Staff who use such tools rely on personal free-tier accounts with no organizational oversight, security controls, or usage policies.
- **B:** Access to AI productivity tools is uneven across the organization. Some staff use personal or team-level accounts; a small number of professional licenses may exist. There is no centralized governance, usage monitoring, or formal guidance on acceptable use.
- **C:** Most staff have access to one or more managed AI productivity tools with professional-tier features. API access to large language models (LLMs) is available to key technical teams on request. Usage policies exist but are not consistently enforced, and not all tools are covered by a formal security review.
- **D:** Enterprise-licensed AI productivity tools are available to all staff through centrally managed accounts governed by clear acceptable use policies. LLM API access is provided to technical teams through managed, organization-controlled API keys. All tools have undergone formal security and data privacy review, usage is monitored, and policies are regularly updated to reflect the evolving AI tool landscape.

**If answer is C or D:**

| *List the main AI productivity tools provided to staff (e.g., generative AI assistants, code generation tools, LLM APIs).*   |
|------------------------------------------------------------------------------------------------------------------------------|
| *Describe how access is governed and how usage policies are communicated to staff.*                                          |

*Notes*

**Question 1.4.9 – Adoption and Use of AI Tools in Practice**

**To what extent are AI tools — such as generative AI assistants, code generation tools, and LLM APIs — actually used and integrated into workflows across the organization?**

It is not just important to know whether or not AI tools are available, but whether they are used in practice. Staff may rely on AI tools to support drafting, coding, analysis, or reporting even when those tools are not formally provided by the organization, which can create hidden dependencies, uneven practices, and governance risks. Alternatively, tools that are provided by the NSO can have very low usage. This question therefore assesses not only whether AI tools are institutionally provided, but whether they are actually being used and integrated into workflows across the organization.

- A: AI tools are not used in practice.
- **B:** AI tools are available and used by a small number of individuals or teams, typically on an experimental or ad-hoc basis.
- **C:** AI tools are used in several areas of the organization and are partially integrated into workflows, but usage is not widespread or standardized.
- **D:** AI tools are widely adopted across the organization and systematically integrated into workflows. Usage is expected, monitored, supported, and continuously improved.

**If answer is C or D:**

| *List AI tools/activities that are most commonly used.*   |
|-----------------------------------------------------------|
| *Describe how usage is measured.*                         |

*Notes*

**Question 1.4.10 – Privacy-Preserving AI Techniques**

**To what extent does the organization have the awareness, skills, and operational capability to apply privacy-preserving machine learning techniques when developing or deploying AI systems that involve sensitive or confidential data?**

NSOs routinely hold the most sensitive microdata in any national statistical system — census records, household surveys, health and income registers — and are legally bound by confidentiality obligations that preclude direct use of this data in many AI workflows. Privacy-preserving machine learning techniques — including differential privacy, federated learning, secure multi-party computation, and synthetic data generation — allow researchers and AI systems to learn from sensitive data without exposing individual records. These techniques are enablers and not merely defensive. An NSO that can produce privacy-preserving synthetic data can share model outputs with external researchers, contribute to cross-country AI collaborations, and publish AI-derived statistics with formal privacy guarantees. This question assesses whether the organization has awareness, skills, and operational capacity to apply these techniques where relevant.

- **A:** The organization has no awareness of privacy-preserving machine learning techniques. AI systems that use sensitive microdata, if any, operate on direct data access without any technical privacy controls beyond standard access management.
- **B:** Key staff are aware of privacy-preserving techniques and synthetic data generation models such as differential privacy or federated learning in principle, but the organization has not evaluated their applicability to its own AI workflows, has no documented position on when they should be used, and no staff have hands-on implementation experience.
- **C:** The organization has assessed which AI use cases involving sensitive data could benefit from privacy-preserving techniques, and at least one pilot has been implemented. However, use remains limited and non-standardized: formal privacy guarantees or privacy budget documentation may be incomplete, and expertise is concentrated in a small number of staff.
- **D:** Privacy-preserving AI techniques are integrated into standard AI development practices for sensitive or confidential data. Policies define when such approaches are required, technical implementations are documented (including differential privacy budget accounting where applicable), and in-house staff have practical expertise in multiple techniques. For federated learning, cross-institutional governance agreements specify the technical protocols and guarantees provided to participating institutions.

**If answer is C or D:**

| *Which privacy-preserving techniques has the organization implemented or piloted? (Select all that apply)*  - *Differential privacy (DP) - including ε accounting and composition* - *Federated learning - model training without centralizing raw data* - *Secure multi-party computation (SMPC)* - *Synthetic data generation as a privacy mechanism (see also Q2.5.5)* - *Homomorphic encryption* - *k-anonymity, l-diversity, or t-closeness for microdata release* - *Other (specify) \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_*   |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| *For differential privacy implementations: indicate the privacy budget (ε) applied and whether formal composition accounting is maintained across queries.*                                                                                                                                                                                                                                                                                                                                                                                                                |
| *For synthetic data generation: indicate models piloted and adapted/adopted, and whether how synthetic data are used.*                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| *Describe the governance policy defining when privacy-preserving techniques are required and indicate whether it is applied to AI procurement as well as internal development.*                                                                                                                                                                                                                                                                                                                                                                                            |

*Notes*

**Question 1.4.11 – AI Model Evaluation and Benchmarking Infrastructure**

**To what extent does the organization assess the quality of its AI systems — whether classical machine learning or generative AI — before deployment and on an ongoing basis after deployment?**

AI systems require systematic quality assurance for the same reason statistical methods do: without documented performance evidence, there is no defensible basis for trusting the outputs. The appropriate form depends on the system type. Classical ML systems such as classifiers, record linkage models, anomaly detectors, need labelled holdout benchmarks and metrics such as precision, recall, and expert agreement. Generative AI systems including chatbots and AI-assisted metadata tools, need structured red-teaming, factual consistency evaluation, defined human review rates, and user feedback channels. Both require ongoing post-deployment monitoring, since performance can degrade as data environments or user behavior changes.

- **A:** No structured quality assurance exists for any AI system in use or development. AI system outputs are not formally assessed before deployment, and there is no monitoring of quality after deployment.
- **B:** Informal testing occurs before deployment, for example, checking a sample of outputs manually, but this is not systematic. For ML systems, test datasets are not formally defined or withheld from training. For GenAI systems, there is no structured process for identifying failure modes or measuring error rates. Post-deployment monitoring is absent or entirely reactive.
- **C:** The organization has a defined pre-deployment evaluation process for at least its primary AI systems. For ML systems this includes a labelled holdout test set and documented performance metrics. For GenAI systems this includes a structured human review process with defined sampling and a documented failure taxonomy (categories of error to check for). Post-deployment monitoring exists but is manual or periodic rather than automated, and evaluation results are not formally reported to any governance body.
- **D:** Pre-deployment evaluation is a mandatory gate in the AI project lifecycle for all significant AI systems, with evaluation method and results documented in the system record. For ML systems: version-controlled holdout benchmarks, performance on disaggregated subpopulations, and automated post-deployment monitoring with defined thresholds for retraining. For GenAI systems: periodic structured red-teaming, automated factual consistency scoring, defined human review sampling rates, and a user feedback channel that feeds into quality improvement. Evaluation results for all system types are reviewed by the AI governance body and inform decisions on continued deployment.

**If answer is C or D:**

| *Describe the evaluation benchmark(s) in use for the organization's primary AI system(s): how the test set was constructed, what metrics are used, and how results are documented.*   |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| *Indicate whether post-deployment monitoring is automated and what thresholds or criteria trigger a model review or retraining.*                                                      |
| *Indicate whether evaluation results are reported in model cards or equivalent documentation.*                                                                                        |
