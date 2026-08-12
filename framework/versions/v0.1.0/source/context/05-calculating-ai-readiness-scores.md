---
zone: context
title: "Section 5: Calculating AI-Readiness Scores"
source_start_line: 375
---

## 5 Calculating AI-Readiness Scores

The framework generates readiness scores at three levels of aggregation: the dimension level, the pillar level, and the overall level. Each response to a closed question in the assessment form is converted to a numeric value on a consistent scale. Questions marked "Not applicable" are excluded from calculations, ensuring that the scope of an organization's activities does not artificially penalize or inflate its scores. In addition, questions that relate to current AI adoption and sophistication are separately mapped to an AI maturity measure, allowing the framework to generate a distinct maturity score alongside the readiness scores.

Answers A, B, C, and D receive raw scores of 0, 1, 2, and 3, respectively. We obtain the dimension score, using the average of the numeric values of all applicable questions within each dimension. The scores are subsequently aggregated to higher levels using a nested weighting structure. In particular, we employ a nested weighting structure to construct the overall AI Readiness Index. This weighting structure offers useful properties such as symmetry, monotonicity, and subgroup decomposability.

Organizations are encouraged to look at dimension-level scores directly, rather than relying solely on pillar or overall scores, to identify specific areas for action. Scores can also be visualized on a radar chart, providing an intuitive picture of relative strengths and gaps of the framework at the different levels.

The proposed formulas used to calculate scores are provided in Annex 2. Scoring scripts in Excel, R, Stata, and Python are publicly available at [link to be inserted].
