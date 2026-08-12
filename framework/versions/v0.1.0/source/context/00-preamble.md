---
zone: context
title: "Preamble"
source_start_line: 1
---

# AI-Readiness of National Statistical Organizations

# An Assessment Framework

Reference Guide

Draft

Version Beta 0.0.8

2026-05-12

World Bank Group

Office of the Chief Statistician and Development Data Group

Acknowledgments

[to do]

License

<!-- image -->

This document was created by the World Bank Group. It is published under a CC BY 4. 0 Attribution license.

Use of AI

This document was produced with the assistance of AI tools—specifically GPT 5.1 by OpenAI, Claude Sonnet 4.6 by Anthropic, Gemini 2.5 Pro by Google, and Copilot by Microsoft—based on a set of questions and criteria provided by the authors. AI was primarily used to help draft and refine the proposed answers. All content was subsequently reviewed and validated by the authors before inclusion.

Maintenance

<!-- image -->

This document and the related tools are maintained on GitHub. GitHub repository: [https://github.com/worldbank/...](https://github.com/worldbank/...)

## Acronyms

AI	Artificial Intelligence

API	Application Programming Interface

ARK	Archival Resource Key

AWS	Amazon Web Services

CC BY	Creative Commons Attribution

CCSA	Committee for the Coordination of Statistical Activities

CI/CD	Continuous Integration and Continuous Deployment

CKAN	Comprehensive Knowledge Archive Network

CSV	Comma-Separated Values

DCAT	Data Catalog Vocabulary

DCAT-AP	Data Catalog Vocabulary Application Profile

DDI	Data Documentation Initiative

DDI-CDI	Data Documentation Initiative – Cross Domain Integration

DDI-RDF	Data Documentation Initiative encoded in Resource Description Framework

DDI-XML	Data Documentation Initiative encoded in Extensible Markup Language

DOI	Digital Object Identifier

DQAF	Data Quality Assessment Framework (IMF)

FAIR	Findable, Accessible, Interoperable, Reusable

FAO	Food and Agriculture Organization of the United Nations

FAQ	Frequently Asked Questions

GDPR	General Data Protection Regulation

GenAI	Generative Artificial Intelligence

GIS	Geographic Information System

GPL	General Public License

GPU	Graphics Processing Unit

GSBPM	Generic Statistical Business Process Model

GSIM	Generic Statistical Information Model

HLG-MOS	High-Level Group for the Modernisation of Official Statistics (UNECE)

HLG-PCCB	HLG for Partnership, Coordination and Capacity-Building for Statistics

HPC	High-Performance Computing

HTML	Hyper-Text Markup Language

IAM	Identity and Access Management

ICD	International Classification of Diseases

IMF	International Monetary Fund

IP	Intellectual Property

ISCO	International Standard Classification of Occupations

ISIC	International Standard Industrial Classification

ISO	International Organization for Standardization

IT	Information Technology

JSON	JavaScript Object Notation

JSON-LD	JavaScript Object Notation for Linked Data

KPI	Key Performance Indicator

LLM	Large Language Model

MCP	Model Context Protocol

MIT	Massachusetts Institute of Technology

ML	Machine Learning

MLOps	Machine Learning Operations

MOU / MoU	Memorandum of Understanding

NADA	National Data Archive

NIST	National Institute of Standards and Technology

NQAF	National Quality Assurance Framework

NSO	National Statistical Organization

OECD	Organisation for Economic Co-operation and Development

OpenAPI	Open Application Programming Interface

OWASP	Open Web Application Security Project

PDF	Portable Document Format

PROV	Provenance Ontology (W3C standard)

QAF	Quality Assurance Framework

RAG	Retrieval-Augmented Generation

RDF	Resource Description Framework

SDK	Software Development Kit

SDMX	Statistical Data and Metadata Exchange

SDMX-JSON	Statistical Data and Metadata Exchange encoded in JSON

SDMX-ML	Statistical Data and Metadata Exchange encoded in XML

SIMS	Single Integrated Metadata Structure

SIS-CC	Statistical Information System Collaboration Community

SKOS	Simple Knowledge Organization System

SLA	Service Level Agreement

SQL	Structured Query Language

TA	Technical Assistance

TCO	Total Cost of Ownership

UN	United Nations

UN-CEBD	UN Committee of Experts on Big Data and Data Science for Official Statistics

UNECE	United Nations Economic Commission for Europe

UNESCO	United Nations Educational, Scientific and Cultural Organization

UNSC	United Nations Statistical Commission

UPS	Uninterruptible Power Supply

URI	Uniform Resource Identifier

URL	Uniform Resource Locator

W3C	World Wide Web Consortium

WIPO	World Intellectual Property Organization

XML	Extensible Markup Language

YAML	YAML Ain't Markup Language

########### Contents

Acronyms	ii

1	Introduction and Purpose	1

2	What Does It Mean for an NSO to Be AI-Ready?	4

3	Framework for AI-Readiness Assessment	5

3.1	Pillar I: Institutional Readiness for AI Adoption	6

3.2	Pillar II: Readiness of Data Products for AI	7

4	Implementing the Framework in Practice	9

5	Calculating AI-Readiness Scores	10

6	From Assessment to Action	10

7	Pathway for Early- and Mid-Stage Organizations	11

7.1	Early-Stage Organizations: Starting with the Foundations	11

7.2	Pathway for Mid-Stage Organizations: Building on the Foundations	13

8	AI-Readiness Assessment Form	14

Pillar 1: Institutional Readiness to Adopt AI	14

Dimension 1.1: Strategy and Governance	15

Dimension 1.2: Legal Environment	18

Dimension 1.3: Skills and Capacity	23

Dimension 1.4: Technical Environment	27

Dimension 1.5: Funding and Resources	36

Dimension 1.6: Partnerships	39

Pillar II: Readiness of Data Products for AI	43

Dimension 2.1: Metadata Standards and Classifications	43

Dimension 2.2: Quality Control Procedures	47

Dimension 2.3: Searchable Data Catalog	53

Dimension 2.4: API Access	58

Dimension 2.5: Agentic AI Access and Generative AI for Dissemination	62

Dimension 2.6: Data Licensing	68

Annex 1. References and Links	72

Annex 2. Calculation of Readiness Scores	73

Annex 3. Mapping Questions to Recommendations	75

Annex 4. Glossary of Technical Terms and Concepts	77

Annex 5. Suggested Actions	83

##
