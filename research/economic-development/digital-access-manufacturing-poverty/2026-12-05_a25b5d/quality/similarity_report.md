# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **30.38%**, largest single source 23.33%, 16 close-paraphrase flag(s).

Words checked: 2752 · Sources compared: 35

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 642 | 23.33 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 498 | 18.1 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 287 | 10.43 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 282 | 10.25 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 277 | 10.07 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 233 | 8.47 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 223 | 8.1 |
| own-paper:economic-development/renewable-energy-economic-growth-poverty-india/2026-12-05_2cf02a | 132 | 4.8 |
| own-paper:water/water-stress-agriculture/2026-12-03_f431b1 | 37 | 1.34 |
| ref:buer2020digitalization — The digitalization of manufacturing: investigating the impact of production envi | 9 | 0.33 |
| ref:wang2022impact — The Impact of Digital Capability on Manufacturing Company Performance | 9 | 0.33 |
| ref:spulbar2022digitalization — Digitalization as a Factor in Reducing Poverty and Its Implications in the Conte | 8 | 0.29 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Impact of Digital Access on Manufacturing Growth and Poverty in India and Similar Economies

This study investigates the impact of digital access on manufacturing growth and poverty levels in India and similar economies, including Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
  - **own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230** (1.0): Impact of Digital Access on Manufacturing Growth and Poverty in India and Similar Economies

This study investigates the impact of digital access on manufacturing growth and poverty levels in India and similar economies, including Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
- **Paper:** This study contributes to the existing literature by providing empirical evidence on the impact of digital access on manufacturing growth and poverty reduction in India and similar economies.
  - **own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230** (0.824): The paper contributes to the existing literature by providing empirical evidence on the impact of digital access on manufacturing growth and poverty levels in India and similar economies.
- **Paper:** In contrast, this study aims to bridge the gap by examining the specific impact of digital access on manufacturing growth and poverty levels in India and similar economies.
  - **own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0** (0.814): In contrast, this study aims to bridge this gap by examining the specific impact of digital access on poverty and economic growth in India and similar economies.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 151 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 151 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Based on these findings, several concrete policy solutions can be proposed:

1.
  - **own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0** (1.0): Based on these findings, several concrete policy solutions can be proposed:

1.
- **Paper:** This can be achieved through public-private partnerships and targeted government subsidies.
  - **own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230** (1.0): This can be achieved through public-private partnerships and targeted government subsidies.
- **Paper:** The study's data coverage spans from 2000 to 2023, encompassing seven countries including India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
  - **own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0** (1.0): The study's data coverage spans from 2000 to 2023, encompassing seven countries including India, Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
