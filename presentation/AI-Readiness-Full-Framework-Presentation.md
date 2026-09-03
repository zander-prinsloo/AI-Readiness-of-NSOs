---
created: "2026-09-02"
title: "AI-Readiness Full Framework Presentation"
framework_version: "v0.1.0"
---

# AI-Readiness Full Framework Presentation

This is the source map for the leadership-facing PowerPoint briefing generated
by `AI-Readiness-Full-Framework-Presentation.py`.

## Purpose

The deck summarizes the authoritative framework package while preserving its
eight-section order:

1. Introduction and Purpose
2. What Does It Mean for an NSO to Be AI-Ready?
3. Framework for AI-Readiness Assessment
4. Implementing the Framework in Practice
5. Calculating AI-Readiness Scores
6. From Assessment to Action
7. Pathway for Early- and Mid-Stage Organizations
8. AI-Readiness Assessment Form

The deck contains 35 slides: 10 orientation slides, followed by two slides for
each of the 12 dimensions and a final practical slide on moving from assessment
to action. The first dimension slide is a reader-friendly synthesis of the
source description and questions. The second is a compact question map covering
all 69 top-level questions.

## Question-slide rule

Question prompts are condensed where the source wording is too long or dense
for a readable slide. Each prompt retains its source question ID, title, topic,
and decision intent. The full v0.1.0 assessment form remains authoritative for
the A-D rubrics, N/A rules, subquestions, evidence fields, and notes.

## Source map

| Deck content | Authoritative source |
|---|---|
| Sections 1-8 | `framework/versions/v0.1.0/source/context/01-introduction-and-purpose.md` through `08-ai-readiness-assessment-form.md` |
| Pillar and dimension taxonomy | `framework/versions/v0.1.0/source/context/03-framework-for-ai-readiness-assessment.md` |
| Scoring interpretation | `framework/versions/v0.1.0/source/context/05-calculating-ai-readiness-scores.md` and `appendices/annex-02-annex-2-calculation-of-readiness-scores.md` |
| Action sequence | `framework/versions/v0.1.0/source/context/06-from-assessment-to-action.md` |
| Suggested actions and question-to-recommendation links | `framework/versions/v0.1.0/source/appendices/annex-06-annex-6-suggested-actions.md` and `annex-03-annex-3-mapping-questions-to-recommendations.md` |
| Early- and mid-stage pathways | `framework/versions/v0.1.0/source/context/07-pathway-for-early--and-mid-stage-organizations.md` |
| Dimension summaries and questions | `framework/versions/v0.1.0/source/dimensions/` |
| Source order | `framework/versions/v0.1.0/source/reference-guide-manifest.json` |

## Rebuild

From the repository root:

```sh
python3 presentation/AI-Readiness-Full-Framework-Presentation.py
```

The generated file is `presentation/AI-Readiness-Full-Framework-Presentation.pptx`.
