"""Build the v0.1.0 AI-Readiness Framework briefing deck.

Created: 2026-09-02.
The deck is a leadership-facing summary of the authoritative framework source.
Question slides use condensed prompts when the full source wording would not
fit; the source question IDs and assessed topics are retained for traceability.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path(__file__).with_suffix(".pptx")
SLIDE_WIDTH = 13.333
SLIDE_HEIGHT = 7.5
TOTAL_SLIDES = 35

FONT_BODY = "Aptos"
FONT_DISPLAY = "Aptos Display"
NAVY = "17324D"
TEAL = "2D8293"
TEAL_DARK = "1E6576"
ICE = "D9EEF2"
SAND = "EEE8D8"
AMBER = "E3A24A"
AMBER_SOFT = "F5DFB9"
CORAL = "C95D52"
CORAL_SOFT = "F3D8D4"
PAPER = "F7F7F3"
WHITE = "FFFFFF"
INK_SOFT = "526578"
LINE = "C9D1D3"
MINT = "E2F0EB"


def rgb(hex_code: str) -> RGBColor:
    return RGBColor.from_string(hex_code)


def set_fill(shape: Any, color: str) -> None:
    shape.fill.solid()
    shape.fill.fore_color.rgb = rgb(color)
    shape.line.fill.background()


def add_box(
    slide: Any,
    x: float,
    y: float,
    width: float,
    height: float,
    color: str,
    shape_type: MSO_SHAPE = MSO_SHAPE.RECTANGLE,
    line_color: str | None = None,
    line_width: float = 1.0,
) -> Any:
    shape = slide.shapes.add_shape(
        shape_type,
        Inches(x),
        Inches(y),
        Inches(width),
        Inches(height),
    )
    set_fill(shape, color)
    if line_color:
        shape.line.fill.solid()
        shape.line.color.rgb = rgb(line_color)
        shape.line.width = Pt(line_width)
    return shape


def add_text(
    slide: Any,
    text: str,
    x: float,
    y: float,
    width: float,
    height: float,
    size: float,
    color: str = NAVY,
    bold: bool = False,
    font: str = FONT_BODY,
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    italic: bool = False,
    margin: float = 0.04,
) -> Any:
    box = slide.shapes.add_textbox(
        Inches(x), Inches(y), Inches(width), Inches(height)
    )
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.vertical_anchor = valign
    frame.margin_left = Inches(margin)
    frame.margin_right = Inches(margin)
    frame.margin_top = Inches(margin)
    frame.margin_bottom = Inches(margin)
    frame.text = text
    for paragraph in frame.paragraphs:
        paragraph.alignment = align
        paragraph.space_before = Pt(0)
        paragraph.space_after = Pt(0)
        paragraph.line_spacing = 1.0
        for run in paragraph.runs:
            run.font.name = font
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.italic = italic
            run.font.color.rgb = rgb(color)
    return box


def add_footer(slide: Any, number: int, source: str) -> None:
    add_text(
        slide,
        "AI-READINESS OF NATIONAL STATISTICAL ORGANIZATIONS",
        0.72,
        7.12,
        6.8,
        0.18,
        7.0,
        INK_SOFT,
        True,
    )
    add_text(
        slide,
        source,
        7.2,
        7.12,
        4.5,
        0.18,
        7.0,
        INK_SOFT,
        False,
        align=PP_ALIGN.RIGHT,
    )
    add_text(
        slide,
        f"{number:02d} / {TOTAL_SLIDES}",
        12.05,
        7.12,
        0.58,
        0.18,
        7.0,
        INK_SOFT,
        True,
        align=PP_ALIGN.RIGHT,
    )


def add_header(slide: Any, section: str, title: str, subtitle: str, number: int, source: str) -> None:
    add_text(slide, section.upper(), 0.72, 0.28, 3.5, 0.22, 8.5, TEAL_DARK, True)
    add_text(slide, title, 0.72, 0.62, 11.4, 0.58, 25 if len(title) < 54 else 21.5, NAVY, True, FONT_DISPLAY)
    if subtitle:
        add_text(slide, subtitle, 0.74, 1.28, 11.4, 0.42, 12.2, INK_SOFT)
    add_footer(slide, number, source)


def new_slide(prs: Presentation, color: str = PAPER) -> Any:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = rgb(color)
    return slide


def add_rule(slide: Any, x: float, y: float, width: float, color: str = LINE, thickness: float = 1.2) -> None:
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(width), Inches(thickness / 72))
    set_fill(shape, color)


def add_card(slide: Any, x: float, y: float, width: float, height: float, color: str, title: str, body: str, accent: str = TEAL) -> None:
    add_box(slide, x, y, width, height, color, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_box(slide, x, y, 0.07, height, accent)
    add_text(slide, title, x + 0.22, y + 0.18, width - 0.4, 0.34, 14.5, NAVY, True, FONT_DISPLAY)
    add_text(slide, body, x + 0.22, y + 0.63, width - 0.42, height - 0.78, 10.7, INK_SOFT)


def add_tag(slide: Any, text: str, x: float, y: float, width: float, color: str, text_color: str = NAVY) -> None:
    add_box(slide, x, y, width, 0.35, color, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, text.upper(), x + 0.08, y + 0.07, width - 0.16, 0.18, 7.4, text_color, True, align=PP_ALIGN.CENTER)


def add_bullets(slide: Any, items: list[str], x: float, y: float, width: float, size: float = 13.0, gap: float = 0.42, color: str = INK_SOFT) -> None:
    for index, item in enumerate(items):
        top = y + index * gap
        add_box(slide, x, top + 0.11, 0.09, 0.09, TEAL, MSO_SHAPE.OVAL)
        add_text(slide, item, x + 0.22, top, width - 0.22, gap, size, color)


def add_section_band(slide: Any, label: str, x: float, y: float, width: float, color: str) -> None:
    add_box(slide, x, y, width, 0.3, color, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, label.upper(), x + 0.08, y + 0.065, width - 0.16, 0.15, 7.4, WHITE, True, align=PP_ALIGN.CENTER)


DIMENSIONS = [
    {
        "id": "1.1",
        "pillar": "Pillar I | Institutional readiness",
        "title": "Strategy and Governance",
        "source": "Section 3 | Dimension 1.1",
        "summary": "A clear AI direction needs an institutional home. This dimension looks for an endorsed strategy linked to the statistical mandate, active oversight, ethical practice, lifecycle risk management, and the change support that turns plans into everyday work.",
        "lens": ["Direction", "Accountability", "Responsible use", "Change"],
        "questions": [
            ("1.1.1", "AI Strategy", "Is a formal AI strategy being implemented, with priorities, a roadmap, funding, and progress reporting?"),
            ("1.1.2", "Governance and Oversight", "Are responsibilities and oversight structures in place to coordinate and hold AI activity accountable?"),
            ("1.1.3", "AI Risk Management", "How are AI-specific risks identified, assessed, and mitigated across the system lifecycle?"),
            ("1.1.4", "Ethical Guidelines and Principles", "Are responsible-AI principles formalized and translated into practical review tools?"),
            ("1.1.5", "Change Management Strategy", "How actively does the organization manage the people, process, and behavioral change associated with AI?"),
        ],
    },
    {
        "id": "1.2",
        "pillar": "Pillar I | Institutional readiness",
        "title": "Legal Environment",
        "source": "Section 3 | Dimension 1.2",
        "summary": "AI adoption depends on more than technical permission. The legal environment must clarify privacy, confidentiality, intellectual property, data access, open-source publication, and accountability for AI-generated outputs, while helping the organization identify where law or policy needs to evolve.",
        "lens": ["Privacy", "Data access", "Intellectual property", "Accountability"],
        "questions": [
            ("1.2.1", "Legal and Policy Frameworks for AI", "Have legal and policy frameworks been reviewed and updated for the specific challenges and requirements of AI?"),
            ("1.2.2", "External Regulatory Compliance", "Is the organization aware of and compliant with the external rules governing data, confidentiality, and AI?"),
            ("1.2.3", "Public-Sector Data Access", "Does the legal framework enable timely, lawful access to data from other public bodies for statistics and AI/ML?"),
            ("1.2.4", "Private-Sector Data Access", "Does the legal framework enable timely, lawful access to relevant private-sector data for statistics and AI/ML?"),
            ("1.2.5", "Third-Party Data and IP Compliance", "How are external data sources, licensing terms, intellectual property, and confidentiality obligations checked?"),
            ("1.2.6", "Open-Source Publication", "Can internally developed software and AI models be published openly under a clear organizational policy?"),
            ("1.2.7", "Accountability for AI Outputs", "Are responsibility, correction, user feedback, and redress defined for erroneous or harmful AI outputs?"),
        ],
    },
    {
        "id": "1.3",
        "pillar": "Pillar I | Institutional readiness",
        "title": "Skills and Capacity",
        "source": "Section 3 | Dimension 1.3",
        "summary": "AI capability is both specialist and organizational. This dimension considers baseline literacy across the workforce, deep technical expertise, multidisciplinary ways of working, long-term skills development and retention, external knowledge, and incentives that support responsible use.",
        "lens": ["AI literacy", "Technical depth", "Team design", "Workforce strategy"],
        "questions": [
            ("1.3.1", "AI Literacy Across the Workforce", "Can staff use approved AI tools safely, recognize errors and limits, and follow disclosure and data-protection rules?"),
            ("1.3.2", "Specialized AI Expertise", "Does the organization have in-house access to the technical expertise needed across the AI lifecycle?"),
            ("1.3.3", "Multidisciplinary Team Formation", "Is AI work structured around teams that combine technical, statistical, domain, legal, and operational knowledge?"),
            ("1.3.4", "Skills, Retention, and External Knowledge", "How mature is the strategy for developing, retaining, and supplementing AI-related skills?"),
            ("1.3.5", "Incentives for AI Adoption", "Do performance and recognition systems encourage responsible adoption of AI methods and tools?"),
        ],
    },
    {
        "id": "1.4",
        "pillar": "Pillar I | Institutional readiness",
        "title": "Technical Environment",
        "source": "Section 3 | Dimension 1.4",
        "summary": "The technical environment is the operating base for reliable AI. It spans connectivity, cloud and data architecture, computing, secure development practices, interoperability, staff productivity tools, privacy-preserving methods, and the evaluation and monitoring needed to run systems safely.",
        "lens": ["Infrastructure", "Security", "Operations", "Evaluation"],
        "questions": [
            ("1.4.1", "Electricity and Internet Reliability", "Can facilities support AI workloads with reliable power, connectivity, backup, and monitoring?"),
            ("1.4.2", "Cloud Strategy and Architecture", "Is there a secure, compliant, flexible cloud or hybrid architecture strategy?"),
            ("1.4.3", "Data Infrastructure for AI/ML", "Can the data platform store, integrate, version, govern, and serve AI/ML data at scale?"),
            ("1.4.4", "Computing Resources", "Are sufficient high-performance or accelerated computing resources available for AI workloads?"),
            ("1.4.5", "Development, Testing, and Staging", "Are development, testing, staging, and production environments separated and governed?"),
            ("1.4.6", "IT Security for AI", "Has information security been updated for AI-specific threats such as poisoning, extraction, and prompt injection?"),
            ("1.4.7", "Software, MLOps, and Interoperability", "Are tools, model operations, and interoperability standards standardized across the AI lifecycle?"),
            ("1.4.8", "AI Productivity Tools", "Do staff have secure, managed access to approved AI assistants, code tools, and LLM APIs?"),
            ("1.4.9", "Use of AI Tools in Practice", "How widely are AI tools actually used and integrated into organizational workflows?"),
            ("1.4.10", "Privacy-Preserving AI", "Can the organization apply privacy-preserving techniques when AI involves sensitive or confidential data?"),
            ("1.4.11", "AI Evaluation and Benchmarking", "Are AI systems evaluated before deployment and monitored for quality after deployment?"),
        ],
    },
    {
        "id": "1.5",
        "pillar": "Pillar I | Institutional readiness",
        "title": "Funding and Resources",
        "source": "Section 3 | Dimension 1.5",
        "summary": "Sustainable AI capability requires more than pilot funding. This dimension looks at strategic budget structures, total cost of ownership, the management and transition of donor support, evidence on investment value, and consistent leadership sponsorship.",
        "lens": ["Budget", "Lifecycle cost", "Sustainability", "Leadership"],
        "questions": [
            ("1.5.1", "Structure of AI Funding", "Is AI funded strategically and sustainably rather than through fragmented or opportunistic allocations?"),
            ("1.5.2", "Lifecycle Funding Coverage", "Does financial planning cover development, operations, maintenance, monitoring, retraining, and retirement?"),
            ("1.5.3", "External and Donor Funding", "Is external funding coordinated with the AI strategy and linked to a transition toward internal sustainability?"),
            ("1.5.4", "Value and Return on Investment", "Does the organization measure and report the value and impact of AI investments?"),
            ("1.5.5", "Leadership Commitment", "Does leadership consistently sponsor AI adoption, align priorities, and allocate resources?"),
        ],
    },
    {
        "id": "1.6",
        "pillar": "Pillar I | Institutional readiness",
        "title": "Partnerships",
        "source": "Section 3 | Dimension 1.6",
        "summary": "No NSO needs to build every capability alone. This dimension examines whether partnerships with peers, academia, government, private firms, international bodies, and the broader AI community are strategic, governed, reciprocal, and useful for durable institutional capacity.",
        "lens": ["Peer learning", "Research", "Coordination", "Contribution"],
        "questions": [
            ("1.6.1", "External AI Partnerships", "Are external partnerships strategically selected, governed, monitored, and evaluated for their contribution?"),
            ("1.6.2", "International Statistical Community", "Does the organization collaborate with peer NSOs and international bodies on AI methods and standards?"),
            ("1.6.3", "National AI Ecosystem", "Does the organization coordinate with national AI, digital-government, and public-data actors?"),
            ("1.6.4", "Broader AI Community", "Does the organization participate in and contribute to AI, data-science, research, and open-source communities?"),
        ],
    },
    {
        "id": "2.1",
        "pillar": "Pillar II | Data products for AI",
        "title": "Metadata Standards and Classifications",
        "source": "Section 3 | Dimension 2.1",
        "summary": "Metadata is how AI systems discover what a dataset contains, interpret its meaning, and judge whether it is fit for a task. This dimension covers standards, classifications, persistent links between data and metadata, web discoverability, and provenance and lineage.",
        "lens": ["Meaning", "Standards", "Discoverability", "Provenance"],
        "questions": [
            ("2.1.1", "Adoption of Metadata Standards", "Are data products documented using recognized national or international metadata standards?"),
            ("2.1.2", "Classifications and Vocabularies", "Are classifications, concepts, and controlled vocabularies centrally managed, versioned, and machine-readable?"),
            ("2.1.3", "Data-to-Metadata Linkage", "Can an automated system reliably resolve the link between each data product and its metadata?"),
            ("2.1.4", "Machine-Readable Discoverability", "Is metadata published in open, structured formats that web and AI systems can discover?"),
            ("2.1.5", "Provenance and Lineage", "Are sources, processing steps, responsible agencies, and version history documented in machine-readable form?"),
        ],
    },
    {
        "id": "2.2",
        "pillar": "Pillar II | Data products for AI",
        "title": "Quality Control Procedures",
        "source": "Section 3 | Dimension 2.2",
        "summary": "AI systems amplify what they receive, so data quality is a prerequisite for trustworthy reuse. This dimension asks whether quality assurance is AI-aware, checks are systematic and increasingly automated, quality information is visible to users, and revisions and comparability limits are clearly annotated.",
        "lens": ["Accuracy", "Automation", "Quality signals", "Comparability"],
        "questions": [
            ("2.2.1", "Quality Assurance Framework", "Has the quality assurance framework been updated for AI-enabled methods, products, and dissemination?"),
            ("2.2.2", "Data Quality Controls", "Are disseminated data checked through documented, systematic, and preferably automated procedures?"),
            ("2.2.3", "Metadata Quality", "Is metadata checked for completeness, conformance, accuracy, and fitness for purpose?"),
            ("2.2.4", "Quality Information for Users", "Are quality indicators, limitations, and fitness-for-use statements findable and machine-readable?"),
            ("2.2.5", "GenAI Dissemination Disclaimers", "Are users told clearly and consistently when generative AI shapes statistical content?"),
            ("2.2.6", "Observation-Level Quality Flags", "Are individual values marked with standardized machine-readable status and reliability flags?"),
            ("2.2.7", "Methodological Breaks", "Are changes that affect time-series comparability documented, linked, and machine-actionable?"),
        ],
    },
    {
        "id": "2.3",
        "pillar": "Pillar II | Data products for AI",
        "title": "Searchable Data Catalog",
        "source": "Section 3 | Dimension 2.3",
        "summary": "A catalog is the discovery layer for both people and machines. This dimension examines whether it is comprehensive, searchable, rich in lineage and quality information, synchronized with production, and able to give every dataset and version a stable identity.",
        "lens": ["Inventory", "Search", "Currency", "Stable identity"],
        "questions": [
            ("2.3.1", "Data Catalog Status", "Does a comprehensive catalog cover the organization's data assets and serve as the authoritative reference?"),
            ("2.3.2", "Catalog Search", "Can users search and filter the catalog beyond basic keyword matching, including through programmatic access?"),
            ("2.3.3", "Lineage and Quality in Catalog", "Do catalog records expose structured lineage, quality, and fitness-for-use information?"),
            ("2.3.4", "Catalog Currency and Synchronization", "Is the catalog kept current with new, revised, and retired data holdings?"),
            ("2.3.5", "Release Calendar and Change Log", "Are release schedules and dataset changes published in a structured, maintained form?"),
            ("2.3.6", "Persistent Dataset Identifiers", "Do datasets and their versions have stable, globally unique, resolvable identifiers?"),
        ],
    },
    {
        "id": "2.4",
        "pillar": "Pillar II | Data products for AI",
        "title": "API Access",
        "source": "Section 3 | Dimension 2.4",
        "summary": "APIs are the runtime access point for AI systems and automated pipelines. This dimension looks beyond whether an API exists: it covers breadth of access, documentation, reliability, machine-scale features, version stability, and the ability to reproduce prior data snapshots.",
        "lens": ["Programmatic access", "Usability", "Reliability", "Reproducibility"],
        "questions": [
            ("2.4.1", "Extent of API Access", "Does an API provide programmatic access to key data products and their descriptive and structural metadata?"),
            ("2.4.2", "API Documentation", "Can an external developer use the API independently from comprehensive, public documentation?"),
            ("2.4.3", "API Reliability", "Are API availability, performance, errors, service levels, and capacity actively managed?"),
            ("2.4.4", "Machine-Scale and Bulk Access", "Does the API support rich filtering, pagination, bulk access, efficient formats, and formal versioning?"),
            ("2.4.5", "Dataset Versioning", "Can users retrieve historical dataset snapshots through a documented, reproducible API?"),
        ],
    },
    {
        "id": "2.5",
        "pillar": "Pillar II | Data products for AI",
        "title": "Agentic AI Access and Generative AI Dissemination",
        "source": "Section 3 | Dimension 2.5",
        "summary": "The frontier of data access is moving toward AI systems that can discover, retrieve, interpret, and use official statistics with less human intermediation. This dimension covers public-facing GenAI, agent protocols, ML-ready packages, retrieval grounding, and synthetic data with privacy and fidelity controls.",
        "lens": ["Agent access", "GenAI", "Grounding", "Synthetic data"],
        "questions": [
            ("2.5.1", "GenAI for Dissemination", "Does the organization use or pilot generative AI tools for public statistical dissemination?"),
            ("2.5.2", "Model Context Protocol", "Has the organization adopted MCP or an equivalent governed interface for AI access to its resources?"),
            ("2.5.3", "AI-Optimized Data Formats", "Are datasets packaged with machine-learning-ready formats, schemas, cards, and intended-use information?"),
            ("2.5.4", "RAG Grounding Assurance", "When RAG is used, is retrieval quality tested and monitored so outputs stay grounded in canonical data?"),
            ("2.5.5", "Synthetic Data", "Does the organization generate or publish synthetic data with fidelity, privacy, licensing, and documentation controls?"),
        ],
    },
    {
        "id": "2.6",
        "pillar": "Pillar II | Data products for AI",
        "title": "Data Licensing",
        "source": "Section 3 | Dimension 2.6",
        "summary": "Technical access is not enough if reuse rights are unclear. This dimension asks whether licenses are open and standardized, attached to each dataset, machine-readable, and explicit about AI training, AI-derived outputs, attribution, and commercial reuse.",
        "lens": ["Openness", "Clarity", "Machine-readable rights", "AI reuse"],
        "questions": [
            ("2.6.1", "License Type", "Are public data products released under a consistent, internationally recognized open license?"),
            ("2.6.2", "Dataset-Level License", "Is the applicable license clearly attached to every individual dataset at the point of access?"),
            ("2.6.3", "Machine-Readable Licensing", "Can automated systems identify the license through a standard, resolvable rights identifier?"),
            ("2.6.4", "AI and ML Use", "Does the licensing framework explicitly address model training, AI-derived products, attribution, and commercial reuse?"),
        ],
    },
]


def title_slide(prs: Presentation) -> None:
    slide = new_slide(prs, NAVY)
    add_box(slide, 8.8, -0.4, 5.2, 8.4, TEAL, MSO_SHAPE.PARALLELOGRAM)
    add_box(slide, 10.2, -0.4, 3.4, 8.4, AMBER, MSO_SHAPE.PARALLELOGRAM)
    add_text(slide, "AI READINESS FOR\nNATIONAL STATISTICAL\nORGANIZATIONS", 0.82, 0.84, 8.0, 0.68, 11, AMBER_SOFT, True)
    add_text(slide, "AI-Readiness of National\nStatistical Organizations", 0.82, 2.0, 8.3, 0.92, 29, WHITE, True, FONT_DISPLAY)
    add_text(slide, "An Assessment Framework", 0.86, 3.28, 6.9, 0.42, 18, ICE, True, FONT_DISPLAY)
    add_rule(slide, 0.86, 5.12, 5.2, AMBER, 2.5)
    add_text(slide, "World Bank Group | Development Data Group\nFramework version v0.1.0 | 02 September 2026", 0.86, 5.42, 5.8, 0.5, 10, AMBER_SOFT)


def intro_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "1 | Introduction and purpose", "Introduction and Purpose", "A shared language for understanding how an organization can prepare to use AI responsibly.", number, "Framework v0.1.0 | Section 1")
    add_box(slide, 0.82, 1.94, 11.66, 1.34, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, "What does AI mean here?", 1.1, 2.2, 2.55, 0.28, 15, TEAL_DARK, True, FONT_DISPLAY)
    add_text(slide, "AI is the broad, evolving family of computational methods that perform tasks such as pattern recognition, classification, prediction, generation, translation, summarization, and decision support. It includes both machine learning and generative AI.", 3.62, 2.14, 8.45, 0.62, 12.2, NAVY, True, FONT_DISPLAY)
    add_card(slide, 0.82, 3.66, 3.67, 2.22, WHITE, "Who it covers", "National statistical organizations include national statistics offices, central banks, sector ministries, and other institutions responsible for official statistics.", TEAL)
    add_card(slide, 4.83, 3.66, 3.67, 2.22, WHITE, "Useful at every stage", "The framework is designed for organizations from early exploration to advanced production use. Its output is a prioritized map of development suited to the organization's mandate, scale, and data portfolio.", AMBER)
    add_card(slide, 8.84, 3.66, 3.67, 2.22, WHITE, "Expert administration", "Self-assessment is possible, but expert independent support is advised. The assessment should involve people with direct knowledge of governance, law, data, technology, and statistics.", CORAL)
    add_text(slide, "The goal is an honest, evidence-based picture that can support modernization, capacity building, and informed engagement with leadership and partners.", 0.86, 6.28, 11.4, 0.32, 12.7, NAVY, True, FONT_DISPLAY)


def meaning_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "2 | What does it mean to be AI-ready?", "What Does It Mean for an NSO to Be AI-Ready?", "Use AI in data production and prepare data products to be reliable inputs to AI systems.", number, "Framework v0.1.0 | Section 2")
    add_box(slide, 0.82, 1.96, 5.67, 4.32, ICE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "AI for Data", 1.12, 2.24, 1.34, TEAL)
    add_text(slide, "Use AI inside the\nstatistical system", 1.12, 2.76, 4.75, 0.72, 23, NAVY, True, FONT_DISPLAY)
    add_text(slide, "AI supports production, dissemination, and staff work when the institution can govern and operate it responsibly.", 1.14, 3.7, 4.72, 0.55, 11.5, TEAL_DARK, True)
    add_bullets(slide, ["Validate data and detect anomalies", "Classify, impute, and nowcast", "Generate documentation, translate, and improve access", "Augment analytical and administrative work"], 1.14, 4.48, 4.85, 11.2, 0.42)
    add_box(slide, 6.8, 1.96, 5.67, 4.32, SAND, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Data for AI", 7.1, 2.24, 1.34, AMBER)
    add_text(slide, "Prepare official data\nfor AI use", 7.1, 2.76, 4.75, 0.72, 23, NAVY, True, FONT_DISPLAY)
    add_text(slide, "AI systems should be able to find, interpret, access, and trust the data products they use.", 7.12, 3.7, 4.72, 0.55, 11.5, TEAL_DARK, True)
    add_bullets(slide, ["Discover meaning through rich metadata", "Access data and context programmatically", "Judge quality, provenance, and limitations", "Ground models, agents, and decision tools"], 7.12, 4.48, 4.85, 11.2, 0.42)
    add_text(slide, "AI-readiness is continuous: an AI-ready NSO learns, adapts, and modernizes as tools and standards evolve.", 0.86, 6.48, 11.6, 0.25, 11.8, NAVY, True, FONT_DISPLAY)


def framework_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "3 | Framework for AI-readiness assessment", "Two pillars organize the assessment", "The pillars are complementary, but they answer different questions about the organization.", number, "Framework v0.1.0 | Section 3")
    add_box(slide, 0.82, 2.02, 5.65, 3.6, ICE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Pillar I | AI for Data", 1.12, 2.32, 2.1, TEAL)
    add_text(slide, "Institutional readiness to adopt AI responsibly in data production", 1.12, 2.92, 4.8, 0.72, 18, NAVY, True, FONT_DISPLAY)
    add_bullets(slide, ["Strategy and governance", "Legal environment and responsible use", "Skills, technical environment, funding, and partnerships"], 1.14, 4.06, 4.75, 11.8, 0.46)
    add_box(slide, 6.87, 2.02, 5.65, 3.6, SAND, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Pillar II | Data for AI", 7.17, 2.32, 2.25, AMBER)
    add_text(slide, "Data products should be made findable, understandable, and reliably usable by AI systems", 7.17, 2.92, 4.85, 0.72, 18, NAVY, True, FONT_DISPLAY)
    add_bullets(slide, ["Metadata standards and classifications", "Quality control and searchable discovery", "APIs, agent access, generative dissemination, and licensing"], 7.19, 4.06, 4.75, 11.8, 0.46)
    add_text(slide, "Rather than being a technology checklist, the assessment framework details important institutional and data product capabilities.", 0.86, 6.18, 11.4, 0.38, 13.2, NAVY, True, FONT_DISPLAY)


def taxonomy_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "3 | Framework for AI-readiness assessment", "Twelve dimensions make the two pillars actionable", "The same structure carries through the assessment, scoring, and action-planning process.", number, "Framework v0.1.0 | Section 3")
    add_box(slide, 0.82, 1.98, 5.72, 4.42, ICE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_box(slide, 6.78, 1.98, 5.72, 4.42, SAND, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Pillar I | Institutional readiness", 1.08, 2.22, 2.85, TEAL)
    add_tag(slide, "Pillar II | Data products for AI", 7.04, 2.22, 2.95, AMBER)
    pillar_one = [d for d in DIMENSIONS if d["id"].startswith("1.")]
    pillar_two = [d for d in DIMENSIONS if d["id"].startswith("2.")]
    for index, dimension in enumerate(pillar_one):
        add_text(slide, dimension["id"], 1.1, 2.82 + index * 0.53, 0.42, 0.25, 10, TEAL_DARK, True)
        add_text(slide, dimension["title"], 1.62, 2.79 + index * 0.53, 4.25, 0.3, 12.3, NAVY, True)
    for index, dimension in enumerate(pillar_two):
        add_text(slide, dimension["id"], 7.06, 2.82 + index * 0.53, 0.42, 0.25, 10, AMBER, True)
        add_text(slide, dimension["title"], 7.58, 2.79 + index * 0.53, 4.3, 0.3, 12.1, NAVY, True)
    add_text(slide, "Institutional foundations", 1.12, 5.98, 2.4, 0.22, 9, TEAL_DARK, True)
    add_text(slide, "Machine-ready products and services", 7.08, 5.98, 3.2, 0.22, 9, TEAL_DARK, True)


def implementing_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "4 | Implementing the framework in practice", "Implementing the framework in practice", "A coordinated, evidence-based assessment brings the right institutional perspectives into one picture.", number, "Framework v0.1.0 | Section 4")
    add_box(slide, 0.84, 2.0, 3.48, 3.82, ICE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Who contributes", 1.12, 2.3, 1.35, TEAL)
    add_text(slide, "The people closest to each capability", 1.12, 2.84, 2.72, 0.52, 17, NAVY, True, FONT_DISPLAY)
    add_bullets(slide, ["Legal and governance teams", "IT and data-management teams", "Statistical and methodological leads", "AI, data-science, and communications specialists"], 1.14, 3.62, 2.78, 10.5, 0.47)
    add_box(slide, 4.66, 2.0, 4.08, 3.82, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "How it works", 4.94, 2.3, 1.18, AMBER)
    add_text(slide, "A structured conversation", 4.94, 2.84, 3.2, 0.35, 17, NAVY, True, FONT_DISPLAY)
    add_bullets(slide, ["A coordinator assigns dimensions and collates responses", "Evidence supports the selected level", "Disagreements are resolved transparently", "Notes record context and the basis for answers"], 4.96, 3.62, 3.25, 10.7, 0.47)
    add_box(slide, 9.08, 2.0, 3.4, 3.82, SAND, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "What enables it", 9.36, 2.3, 1.35, CORAL)
    add_text(slide, "A shared assessment record", 9.36, 2.84, 2.72, 0.52, 17, NAVY, True, FONT_DISPLAY)
    add_bullets(slide, ["Survey Solutions form", "Multiple contributors and remote review", "Audit trail and complete responses", "API connection for scoring and reporting"], 9.38, 3.62, 2.7, 10.5, 0.47)
    add_box(slide, 0.88, 6.1, 11.55, 0.48, MINT, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, "For broad-mandate institutions, apply the assessment to the statistical function responsible for official production and dissemination.", 1.08, 6.25, 11.1, 0.18, 10.6, NAVY, True)


def scoring_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "5 | Calculating the score", "Calculating AI-readiness scores", "Scores help focus the assessment on the areas where improvement is most needed.", number, "Framework v0.1.0 | Section 5")
    labels = [("A", "0", "Not in place / minimal", CORAL_SOFT, CORAL), ("B", "1", "Basic / emerging", AMBER_SOFT, AMBER), ("C", "2", "Established / systematic", ICE, TEAL), ("D", "3", "Advanced / integrated", MINT, TEAL_DARK)]
    for index, (letter, score, description, fill, accent) in enumerate(labels):
        x = 0.84 + index * 1.78
        add_box(slide, x, 2.08, 1.48, 1.62, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(slide, letter, x, 2.28, 1.48, 0.5, 25, accent, True, FONT_DISPLAY, PP_ALIGN.CENTER)
        add_text(slide, score, x, 2.85, 1.48, 0.26, 12, NAVY, True, align=PP_ALIGN.CENTER)
        add_text(slide, description, x + 0.12, 3.25, 1.24, 0.28, 8.2, INK_SOFT, align=PP_ALIGN.CENTER)
    add_card(slide, 8.22, 2.08, 4.2, 1.62, WHITE, "Not applicable", "N/A responses are excluded so an organization's mandate does not artificially lower or raise its score.", CORAL)
    add_box(slide, 0.84, 4.42, 3.55, 1.26, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, "Dimension", 1.08, 4.68, 1.25, 0.27, 15, TEAL_DARK, True, FONT_DISPLAY)
    add_text(slide, "Average of applicable question values", 1.08, 5.08, 2.95, 0.28, 11, INK_SOFT)
    add_box(slide, 4.78, 4.42, 3.55, 1.26, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, "Pillar", 5.02, 4.68, 1.25, 0.27, 15, AMBER, True, FONT_DISPLAY)
    add_text(slide, "Average of dimension scores", 5.02, 5.08, 2.95, 0.28, 11, INK_SOFT)
    add_box(slide, 8.72, 4.42, 3.55, 1.26, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, "Overall", 8.96, 4.68, 1.25, 0.27, 15, CORAL, True, FONT_DISPLAY)
    add_text(slide, "Average of the two pillar scores", 8.96, 5.08, 2.95, 0.28, 11, INK_SOFT)


def action_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "6 | From assessment to action", "Use the score to ask better questions", "The framework links a high-level picture to a practical sequence of diagnosis and planning.", number, "Framework v0.1.0 | Section 6")
    steps = [("1", "Prioritize", "Which dimensions matter most for the mandate and target state?"), ("2", "Diagnose", "Which question-level practices, tools, or policies are missing?"), ("3", "Plan", "Who owns the action, by when, with what resources and partners?"), ("4", "Monitor", "When will progress be reviewed and the assessment repeated?")]
    for index, (step, title, body) in enumerate(steps):
        x = 0.88 + index * 3.06
        add_box(slide, x, 2.08, 2.62, 2.65, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_box(slide, x, 2.08, 2.62, 0.14, [TEAL, AMBER, CORAL, TEAL_DARK][index])
        add_text(slide, step, x + 0.22, 2.48, 0.46, 0.42, 22, [TEAL, AMBER, CORAL, TEAL_DARK][index], True, FONT_DISPLAY)
        add_text(slide, title, x + 0.22, 3.12, 2.02, 0.35, 17, NAVY, True, FONT_DISPLAY)
        add_text(slide, body, x + 0.22, 3.72, 2.08, 0.68, 11.2, INK_SOFT)
    add_text(slide, "Repeat periodically, normally about every two years, and after major changes to platforms, standards, law, or AI initiatives.", 0.92, 5.46, 11.5, 0.38, 13.5, NAVY, True, FONT_DISPLAY)
    add_text(slide, "The result is a shared language for leadership, technical teams, and development partners.", 0.92, 6.03, 11.5, 0.3, 11.5, INK_SOFT)


def pathway_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "7 | Pathways for early- and mid-stage organizations", "Start with the foundations, then systematize", "The pathway is directional guidance, not a rigid ranking or a substitute for institutional judgment.", number, "Framework v0.1.0 | Section 7")
    add_box(slide, 0.84, 2.0, 5.62, 3.95, ICE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Early stage", 1.12, 2.3, 1.1, TEAL)
    add_text(slide, "Build the base", 1.12, 2.86, 3.8, 0.38, 22, NAVY, True, FONT_DISPLAY)
    add_bullets(slide, ["Data quality control", "Metadata standards", "A central searchable catalog", "API access under a clear license"], 1.14, 3.55, 4.7, 12.2, 0.48)
    add_text(slide, "These foundations improve statistical practice in their own right and enable meaningful AI adoption.", 1.14, 5.34, 4.75, 0.38, 10.8, TEAL_DARK, True)
    add_box(slide, 6.86, 2.0, 5.62, 3.95, SAND, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Mid stage", 7.14, 2.3, 1.1, AMBER)
    add_text(slide, "Make capability consistent", 7.14, 2.86, 4.8, 0.38, 22, NAVY, True, FONT_DISPLAY)
    add_bullets(slide, ["Formalize governance and legal practice", "Build structured skills pathways", "Complete metadata and catalog coverage", "Stabilize APIs and machine-readable outputs"], 7.16, 3.55, 4.7, 12.2, 0.48)
    add_text(slide, "Extend good practice from flagship datasets and pilots across the full portfolio.", 7.16, 5.34, 4.75, 0.38, 10.8, TEAL_DARK, True)


def form_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs)
    add_header(slide, "8 | AI-readiness assessment form", "A structured form with context around every answer", "The form captures who is being assessed, the gateway to relevant AI activity, responses, evidence, and notes.", number, "Framework v0.1.0 | Section 8")
    add_box(slide, 0.84, 2.0, 4.08, 3.9, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Assessment record", 1.12, 2.28, 1.45, TEAL)
    add_bullets(slide, ["Organization and department", "Country and website", "Completion date", "Assessment team and roles"], 1.14, 3.0, 3.25, 12.3, 0.52)
    add_box(slide, 5.14, 2.0, 3.45, 3.9, ICE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Gateway", 5.42, 2.28, 0.95, TEAL)
    add_text(slide, "Does the organization have approved, resourced, planned, developing, or production AI activity?", 5.42, 3.0, 2.8, 1.16, 14, NAVY, True, FONT_DISPLAY)
    add_text(slide, "The answer determines which AI-specific sections are relevant and also informs maturity interpretation.", 5.42, 4.62, 2.7, 0.56, 10.4, INK_SOFT)
    add_box(slide, 8.82, 2.0, 3.65, 3.9, SAND, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "Response design", 9.1, 2.28, 1.45, AMBER)
    add_bullets(slide, ["A-D response levels", "N/A only where genuinely outside the mandate", "Subquestions for detail and evidence", "Notes for context, limits, and rationale"], 9.12, 3.0, 3.0, 11.5, 0.54)
    add_text(slide, "The full form remains the authoritative assessment instrument; this deck is its guided explanation.", 0.88, 6.25, 11.3, 0.32, 12.5, NAVY, True, FONT_DISPLAY)


def dimension_intro_slide(prs: Presentation, dimension: dict[str, Any], number: int) -> None:
    slide = new_slide(prs)
    display_title = dimension["title"].replace(" and ", " & ")
    add_header(slide, f"8 | Assessment form | Dimension {dimension['id']}", f"Dimension {dimension['id']} - {display_title}", "Dimension overview", number, dimension["source"])
    accent = TEAL if dimension["id"].startswith("1.") else AMBER
    fill = ICE if dimension["id"].startswith("1.") else SAND
    pillar_label = "Pillar I | AI for Data" if dimension["id"].startswith("1.") else "Pillar II | Data for AI"
    add_tag(slide, pillar_label, 0.84, 1.62, 2.12 if dimension["id"].startswith("1.") else 2.28, accent)
    add_box(slide, 0.84, 2.0, 11.64, 1.64, WHITE, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_text(slide, "Summary", 1.14, 2.26, 1.35, 0.22, 9.5, accent, True)
    add_text(slide, dimension["summary"], 1.14, 2.62, 10.75, 0.72, 14, NAVY, True, FONT_DISPLAY)
    add_text(slide, "This dimension covers topics like:", 0.88, 4.12, 3.4, 0.25, 10, INK_SOFT, True)
    for index, lens in enumerate(dimension["lens"]):
        x = 0.88 + (index % 2) * 5.82
        y = 4.58 + (index // 2) * 0.67
        add_box(slide, x, y, 5.2, 0.45, fill, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(slide, lens, x + 0.17, y + 0.11, 4.8, 0.2, 11.2, NAVY, True)


def question_slide(prs: Presentation, dimension: dict[str, Any], number: int) -> None:
    slide = new_slide(prs)
    display_title = dimension["title"].replace(" and ", " & ")
    add_header(slide, f"8 | Assessment form | Dimension {dimension['id']}", f"Dimension {dimension['id']} - {display_title}", "Questions within the dimension", number, f"Framework v0.1.0 | {dimension['source'].split('|')[-1].strip()}")
    accent = TEAL if dimension["id"].startswith("1.") else AMBER
    pillar_label = "Pillar I | AI for Data" if dimension["id"].startswith("1.") else "Pillar II | Data for AI"
    add_tag(slide, pillar_label, 0.84, 1.55, 2.12 if dimension["id"].startswith("1.") else 2.28, accent)
    count = len(dimension["questions"])
    row_height = min(0.63, 4.52 / count)
    title_size = 11.3 if count <= 5 else 10.0 if count <= 7 else 8.9
    prompt_size = 9.2 if count <= 5 else 8.3 if count <= 7 else 7.35
    for index, (question_id, title, prompt) in enumerate(dimension["questions"]):
        y = 1.98 + index * row_height
        row_fill = WHITE if index % 2 == 0 else ("F0F5F5" if dimension["id"].startswith("1.") else "F8F3E8")
        add_box(slide, 0.84, y, 11.64, row_height - 0.03, row_fill, MSO_SHAPE.ROUNDED_RECTANGLE)
        add_text(slide, question_id, 1.08, y + 0.08, 0.55, row_height - 0.12, title_size, accent, True, FONT_DISPLAY)
        add_text(slide, title, 1.73, y + 0.08, 2.48, row_height - 0.12, title_size, NAVY, True)
        add_text(slide, prompt, 4.38, y + 0.08, 7.62, row_height - 0.12, prompt_size, INK_SOFT)


def final_action_slide(prs: Presentation, number: int) -> None:
    slide = new_slide(prs, NAVY)
    add_text(slide, "FROM ASSESSMENT TO ACTION", 0.82, 0.48, 4.6, 0.24, 9, AMBER_SOFT, True)
    add_text(slide, "The assessment becomes an operational pathway", 0.82, 0.92, 10.8, 0.58, 27, WHITE, True, FONT_DISPLAY)
    add_text(slide, "Its actionable outputs help leadership and teams decide what to do, how to sequence it, and how to connect it to ongoing operations.", 0.84, 1.62, 10.9, 0.38, 13, ICE)
    add_box(slide, 0.84, 2.42, 3.62, 3.15, TEAL, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "01 | Assessment evidence", 1.12, 2.72, 1.92, NAVY, WHITE)
    add_text(slide, "A precise starting point", 1.12, 3.34, 2.75, 0.34, 17, WHITE, True, FONT_DISPLAY)
    add_bullets(slide, ["Scores at question, dimension, pillar, and overall levels", "Notes and evidence explain the current state", "The profile shows where attention is most needed"], 1.14, 4.0, 2.95, 10.5, 0.47, ICE)
    add_box(slide, 4.86, 2.42, 3.62, 3.15, AMBER, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "02 | Recommendations", 5.14, 2.72, 1.75, NAVY, WHITE)
    add_text(slide, "Options for moving forward", 5.14, 3.34, 2.9, 0.34, 17, NAVY, True, FONT_DISPLAY)
    add_bullets(slide, ["Suggested actions are provided for each question and level transition", "Question-to-recommendation mappings connect findings to the CCSA guidance", "Actions are indicative inputs, not automatic prescriptions"], 5.16, 4.0, 2.95, 10.5, 0.47, NAVY)
    add_box(slide, 8.88, 2.42, 3.62, 3.15, CORAL, MSO_SHAPE.ROUNDED_RECTANGLE)
    add_tag(slide, "03 | Operations", 9.16, 2.72, 1.35, NAVY, WHITE)
    add_text(slide, "A pathway that fits the NSO", 9.16, 3.34, 2.85, 0.52, 17, WHITE, True, FONT_DISPLAY)
    add_bullets(slide, ["Experts adapt and sequence recommendations to the mandate and resources", "Actions connect to owners, timelines, tools, partnerships, and existing frameworks", "The resulting pathway informs modernization and day-to-day operations"], 9.18, 4.0, 2.95, 10.5, 0.47, ICE)
    add_text(slide, "Assessment → recommendations → operational pathway", 0.88, 6.22, 8.5, 0.34, 16, AMBER_SOFT, True, FONT_DISPLAY)
    add_text(slide, "The practical value is not the score alone. It is the informed sequence of decisions that follows.", 0.88, 6.62, 10.6, 0.25, 11.2, WHITE, True)
    add_text(slide, "AI-READINESS OF NATIONAL STATISTICAL ORGANIZATIONS", 0.72, 7.12, 6.8, 0.18, 7.0, ICE, True)
    add_text(slide, "Framework v0.1.0 | Section 6", 7.2, 7.12, 4.5, 0.18, 7.0, ICE, False, align=PP_ALIGN.RIGHT)
    add_text(slide, f"{number:02d} / {TOTAL_SLIDES}", 12.05, 7.12, 0.58, 0.18, 7.0, ICE, True, align=PP_ALIGN.RIGHT)


def build_deck() -> None:
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_WIDTH)
    prs.slide_height = Inches(SLIDE_HEIGHT)
    title_slide(prs)
    intro_slide(prs, 2)
    meaning_slide(prs, 3)
    framework_slide(prs, 4)
    taxonomy_slide(prs, 5)
    implementing_slide(prs, 6)
    scoring_slide(prs, 7)
    action_slide(prs, 8)
    pathway_slide(prs, 9)
    form_slide(prs, 10)
    slide_number = 11
    for dimension in DIMENSIONS:
        dimension_intro_slide(prs, dimension, slide_number)
        slide_number += 1
        question_slide(prs, dimension, slide_number)
        slide_number += 1
    final_action_slide(prs, slide_number)
    if len(prs.slides) != TOTAL_SLIDES:
        raise RuntimeError(f"Expected {TOTAL_SLIDES} slides, created {len(prs.slides)}")
    prs.save(OUTPUT)
    print(f"Created {OUTPUT} with {len(prs.slides)} slides")


if __name__ == "__main__":
    build_deck()