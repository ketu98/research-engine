# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **35.95%**, largest single source 14.67%, 14 close-paraphrase flag(s).

Words checked: 2918 · Sources compared: 43

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 428 | 14.67 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 395 | 13.54 |
| own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0 | 357 | 12.23 |
| own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5 | 354 | 12.13 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 327 | 11.21 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300 | 295 | 10.11 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 287 | 9.84 |
| own-paper:food-security/child-stunting-food-security/2026-12-07_2bbdb7 | 275 | 9.42 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 264 | 9.05 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 259 | 8.88 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 256 | 8.77 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 253 | 8.67 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-06_3ffe00 | 242 | 8.29 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 224 | 7.68 |
| own-paper:economic-development/renewable-energy-economic-growth-poverty-india/2026-12-05_2cf02a | 220 | 7.54 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** specifically examines the influence of agriculture, renewable energy, international trade, and economic growth on India's environmental sustainability.
  - **ref:raihan2024influence — The Influence of Agriculture, Renewable Energy, International Trade, and Economi** (0.885): The Influence of Agriculture, Renewable Energy, International Trade, and Economic Growth on India's Environmental Sustainability.
- **Paper:** The outcome variable is gdp growth (annual %) (%).
  - **own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0** (1.0): The outcome variable is gdp growth (annual %) (%).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 146 country-year observations (2000--2021):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (0.851): Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 168 country-year observations (2000--2023):

where  and  are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels.
- **Paper:** Standard errors are clustered by country; with few clusters, inference is treated as indicative.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Standard errors are clustered by country; with few clusters, inference is treated as indicative.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** The urban population has grown from 27.647% in 2000 to 35.068% in 2023, an increase of 7.42 percentage points.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-06_ceb300** (1.0): The urban population has grown from 27.647% in 2000 to 35.068% in 2023, an increase of 7.42 percentage points.
- **Paper:** Table provides a detailed descriptive analysis of the indicators for the countries under study.
  - **own-paper:agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0** (0.845): Table provides a detailed descriptive analysis of the indicators.
- **Paper:** The regression analysis for Bangladesh, Brazil, China, Indonesia, India, Thailand, and Vietnam reveals varying slopes and significance levels.
  - **own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d** (1.0): The regression analysis for Bangladesh, Brazil, China, Indonesia, India, Thailand, and Vietnam reveals varying slopes and significance levels.
