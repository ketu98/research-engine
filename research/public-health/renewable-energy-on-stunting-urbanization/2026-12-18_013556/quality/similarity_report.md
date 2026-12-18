# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **36.2%**, largest single source 19.02%, 13 close-paraphrase flag(s).

Words checked: 2561 · Sources compared: 75

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2 | 487 | 19.02 |
| own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0 | 457 | 17.84 |
| own-paper:public-health/renewable-energy-economic-growth-stunting/2026-12-08_8c95be | 400 | 15.62 |
| own-paper:economic-development/renewable-energy-economic-growth-urbanization-india/2026-12-10_41923c | 388 | 15.15 |
| own-paper:economic-development/renewable-energy-youth-unemployment/2026-12-14_f35b37 | 385 | 15.03 |
| own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1 | 346 | 13.51 |
| own-paper:public-health/digital-access-impact-stunting-education/2026-12-13_b869fc | 330 | 12.89 |
| own-paper:environment/digital-access-forest-cover-deforestation/2026-12-15_865666 | 327 | 12.77 |
| own-paper:public-health/digital-access-child-health/2026-12-09_a344a4 | 323 | 12.61 |
| own-paper:public-health/renewable-energy-on-stunting-child-health/2026-12-07_7ccda5 | 316 | 12.34 |
| own-paper:agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e | 305 | 11.91 |
| own-paper:labour-economics/youth-unemployment/2026-12-12_9840ec | 300 | 11.71 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-12_556969 | 295 | 11.52 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 292 | 11.4 |
| own-paper:public-health/out-of-pocket-health-spending/2026-12-16_86bb96 | 288 | 11.25 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** The outcome variable is prevalence of stunting, height for age (% of children under 5).
  - **own-paper:public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2** (1.0): The outcome variable is prevalence of stunting, height for age (% of children under 5).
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
- **Paper:** Table provides a descriptive analysis of the key indicators for each country.
  - **own-paper:public-health/digital-access-on-stunting-and-cereal-yield/2026-12-14_2e75a1** (1.0): Table provides a descriptive analysis of the key indicators for each country.
- **Paper:** In the panel regression analysis, the model employed a two-way fixed effects ordinary least squares (OLS) approach to estimate the impact of drivers on stunting, controlling for country and year effects, with standard errors clustered by country Table.
  - **own-paper:food-security/child-stunting-food-security/2026-12-11_1eed74** (0.817): In the panel regression analysis, the model utilized a two-way fixed effects ordinary least squares (OLS) approach to estimate the impact of the drivers on log stunting, controlling for country and year effects, with standard errors clustered by country (Table Table).
- **Paper:** Hypothesis H1, which posits that higher renewable energy consumption is associated with lower stunting rates, is supported by the data.
  - **own-paper:public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0** (1.0): Hypothesis H1, which posits that higher renewable energy consumption is associated with lower stunting rates, is supported by the data.
