# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **34.95%**, largest single source 21.14%, 13 close-paraphrase flag(s).

Words checked: 2824 · Sources compared: 50

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 597 | 21.14 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 391 | 13.85 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 380 | 13.46 |
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 371 | 13.14 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 321 | 11.37 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 314 | 11.12 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 313 | 11.08 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 275 | 9.74 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 269 | 9.53 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 262 | 9.28 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 257 | 9.1 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 257 | 9.1 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-09_737427 | 257 | 9.1 |
| own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc | 255 | 9.03 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 248 | 8.78 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (China, Brazil, Indonesia, Bangladesh, Viet Nam, Thailand) covering 2000--2023.
  - **own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be** (1.0): The study assembles an annual country panel for India and 6 comparator economies (China, Brazil, Indonesia, Bangladesh, Viet Nam, Thailand) covering 2000--2023.
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 146 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be** (1.0): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 146 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-10_34f5ca** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** The renewable energy consumption in India has decreased from 46.9% in 2000 to 34.9% in 2021, a decline of 12.0 percentage points.
  - **own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be** (1.0): The renewable energy consumption in India has decreased from 46.9% in 2000 to 34.9% in 2021, a decline of 12.0 percentage points.
- **Paper:** Table provides a descriptive analysis of the key indicators for the selected countries.
  - **own-paper:labour-economics/youth-unemployment/2026-12-09_3369fc** (0.858): Table provides a descriptive analysis of the key indicators.
- **Paper:** Specifically, H1 posits that higher renewable energy consumption is associated with higher economic growth rates.
  - **own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be** (0.833): Hypothesis H1 posits that higher renewable energy consumption is associated with higher economic growth.
