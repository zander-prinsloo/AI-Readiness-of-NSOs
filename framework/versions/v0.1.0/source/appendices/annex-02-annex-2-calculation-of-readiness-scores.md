---
zone: appendices
title: "Annex 2. Calculation of Readiness Scores"
source_start_line: 17
---

## Annex 2. Calculation of Readiness Scores

We employ a nested weighting structure to construct the AI Readiness Index (overall score). This weighting structure offers useful properties such as symmetry, monotonicity, and subgroup decomposability. Originally based on Atkinson’s (2003) counting method, this weighting structure has been employed to construct various widely used indexes such as the social exclusion index (Chakravarty and D’Ambrosio, 2006), the multi-dimensional poverty (Alkire and Foster, 2011), and the Statistical Performance Index (Cameron *et al.* , 2021; Dang *et al.* , 2023). Our AI Readiness indicators have a three-level structure (i.e., the overall score, the two pillar scores, and the 12-dimension scores). The AI overall score is formed by sequentially aggregating the indicators at each level.

The dimension score within a given pillar is an unweighted average of the indicators within that dimension

$AI.DIM_{ctpd}=\sum_{i=1}^{N_{I}}\frac{SPI.IND_{ctpdi}}{N_{I}}$ (1)

where  $AI.IND_{ctpdi}$  is an indicator i in dimension d, pillar p, time period t, and country c, and  $N_{I}$ is the number of indicators in dimension d.

The pillar score is subsequently computed as the average score of the dimensions in that pillar. There are six dimensions in each pillar, so each dimension has a weight of 1/6 in constructing the pillar score. The score for each pillar ( $AI.PIL_{ctp}$ ) is calculated as follows

$AI.PIL_{ctp}=\sum_{d=1}^{N_{d}}\frac{AI.DIM_{ctpd}}{N_{d}}$ (2)

where  $N_{d}$ is the number of dimensions in pillar p.

Finally, the AI overall score for country c in time t is derived by taking the average across the two pillars. There are two pillars, so each pillar has equal weight (a weight of ½) in constructing the total score. The AI overall score ( $AI.INDEX_{ct}$ ) is calculated as follows

$AI.INDEX_{ct}=\sum_{p=1}^{N_{p}}\frac{AI.PIL_{ctp}}{N_{p}}$ (3)

where  $AI.PIL_{ctp}$  is the AI pillar scores for country c in time t for the two pillars discussed above, and  $N_{p}$ is the number of pillars.

There are currently 60 indicators in the AI readiness questionnaire. The AI overall score has a maximum score of 100 and a minimum of 0. A score of 100 would indicate that a country has every single element that we measure in place. A score of 0 indicates that none is in place.

A quick simulation exercise on an upper middle-income country in Africa provides a total score of around 60 for this country.

**References**

Alkire, Sabina and James Foster. (2011). "Counting and multidimensional poverty measurement." *Journal of Public Economics,* 95(7): 476-487.

Atkinson, Anthony B. (2003). "Multidimensional deprivation: contrasting social welfare and counting approaches." *Journal of Economic Inequality,* 1(1): 51-65.

Cameron, Grant, Hai-Anh Dang, Mustafa Dinc, James Foster, and Michael Lokshin. (2021). “Measuring the Statistical Capacity of Nations”. *Oxford Bulletin of Economics and Statistics* , 83(4), 870-896.

Chakravarty, Satya R. and Conchita D'Ambrosio. (2006). “The Measurement of Social Exclusion”. *Review of Income and wealth* , 52(3): 377-398.

Dang, Hai-Anh H., John Pullinger, Umar Serajuddin, and Brian Stacy. (2023). "Statistical performance indicators and index—a new tool to measure country statistical capacity." *Scientific Data* 10, 1: 146.
