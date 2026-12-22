# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **35.41%**, largest single source 20.17%, 15 close-paraphrase flag(s).

Words checked: 2965 · Sources compared: 82

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:environment/digital-access-forest-cover/2026-12-22_b08d0f | 598 | 20.17 |
| own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666 | 533 | 17.98 |
| own-paper:environment/digital-access-forest-cover-biodiversity/2026-12-15_4b538a | 422 | 14.23 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 395 | 13.32 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 392 | 13.22 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 361 | 12.18 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 341 | 11.5 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 341 | 11.5 |
| own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc | 336 | 11.33 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 336 | 11.33 |
| own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1 | 330 | 11.13 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 319 | 10.76 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 311 | 10.49 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 309 | 10.42 |
| own-paper:public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556 | 309 | 10.42 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Impact of Digital Access on Forest Cover Change in India and Similar Economies

This study investigates the impact of digital access on forest cover change in India and similar economies, including Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China.
  - **own-paper:environment/digital-access-forest-cover/2026-12-22_b08d0f** (0.943): Impact of Digital Access on Forest Cover Change in India and Similar Economies

This study investigates the impact of digital access on forest cover change in India and similar economies, including Bangladesh, Indonesia, Vietnam, Thailand, Brazil, and China, using data from 2000 to 2023.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is forest area (% of land area).
  - **own-paper:environment/digital-access-forest-cover/2026-12-22_b08d0f** (1.0): The outcome variable is forest area (% of land area).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-12_28bb26** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Hypothesis H1 posits that higher digital access, measured by internet and mobile subscriptions, is associated with lower rates of forest cover change.
  - **own-paper:environment/digital-access-forest-cover/2026-12-22_b08d0f** (1.0): Hypothesis H1 posits that higher digital access, measured by Internet and mobile subscriptions, is associated with lower rates of forest cover change.
- **Paper:** Based on the findings, several concrete policy solutions can be proposed:

1.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969** (1.0): Based on these findings, several concrete policy solutions can be proposed:
1.
- **Paper:** The research indicates that higher digital access, as measured by internet and mobile subscriptions, is associated with lower rates of forest cover change in India and similar economies, supporting Hypothesis H1.
  - **own-paper:environment/digital-access-forest-cover/2026-12-22_b08d0f** (0.879): The research reveals that higher digital access, as measured by Internet and mobile subscriptions, is associated with lower rates of forest cover change in India and similar economies, supporting hypothesis H1.
