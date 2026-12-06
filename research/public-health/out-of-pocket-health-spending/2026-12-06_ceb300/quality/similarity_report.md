# Similarity (plagiarism) report

**Verdict: FAIL** — similarity index **31.09%**, largest single source 24.19%, 16 close-paraphrase flag(s).

Words checked: 3464 · Sources compared: 37

Thresholds: PASS if overall < 15%, no single source >= 5%, and at most 2 near-identical sentences (common editorial screening levels; each journal sets its own).

> Scope: retrieved reference titles/abstracts, earlier papers from this engine, and files in `research/_corpus/`. Journals run their own check (e.g. iThenticate) against full-text databases; run that before submission.

## Verbatim overlap by source (8-word shingles)

| Source | Matched words | % of paper |
|---|---|---|
| own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935 | 838 | 24.19 |
| own-paper:labour-economics/youth-unemployment/2026-12-04_fd2b6b | 388 | 11.2 |
| own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd | 362 | 10.45 |
| own-paper:macroeconomics/public-debt-sustainability/2026-12-04_477d15 | 297 | 8.57 |
| own-paper:economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230 | 293 | 8.46 |
| own-paper:climate-energy/india-growth-emissions-decoupling/2026-12-02_e793bd | 287 | 8.29 |
| own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0 | 256 | 7.39 |
| own-paper:economic-development/digital-access-manufacturing-poverty/2026-12-05_a25b5d | 252 | 7.27 |
| own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923 | 238 | 6.87 |
| own-paper:economic-development/renewable-energy-economic-growth-poverty-india/2026-12-05_2cf02a | 46 | 1.33 |
| own-paper:water/water-stress-agriculture/2026-12-03_f431b1 | 38 | 1.1 |
| ref:mohanty2017pocket — Out-of-pocket expenditure and catastrophic health spending on maternal care in p | 16 | 0.46 |
| ref:verma2026estimation — Estimation of out-of-pocket expenditure and catastrophic health expenditure amon | 16 | 0.46 |
| ref:prinja2019pocket — Out-of-pocket expenditure and catastrophic health expenditure for hospitalizatio | 14 | 0.4 |
| ref:dieleman2017evolution — Evolution and patterns of global health financing 1995–2014: development assista | 12 | 0.35 |

## Close-paraphrase sentences (TF-IDF cosine ≥ 0.80)

- **Paper:** Hypothesis 1 posits that higher government health expenditure as a share of GDP is associated with a lower OOP share.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (0.831): Hypothesis 1 posits that higher government health expenditure as a share of GDP is associated with a lower OOPE share.
- **Paper:** provided a comprehensive analysis of the evolution and patterns of global health financing from 1995 to 2014, focusing on development assistance for health, government, prepaid private, and out-of-pocket health spending in 184 countries.
  - **ref:dieleman2017evolution — Evolution and patterns of global health financing 1995–2014: development assista** (0.833): Evolution and patterns of global health financing 1995–2014: development assistance for health, and government, prepaid private, and out-of-pocket health spending in 184 countries.
- **Paper:** The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
  - **own-paper:agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923** (1.0): The study assembles an annual country panel for India and 6 comparator economies (Bangladesh, Indonesia, Viet Nam, Thailand, Brazil, China) covering 2000--2023.
- **Paper:** The outcome variable is out-of-pocket expenditure (% of current health expenditure).
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (1.0): The outcome variable is out-of-pocket expenditure (% of current health expenditure).
- **Paper:** All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): All series were retrieved programmatically from World Bank WDI; Table lists each series, its unit, coverage and source.
- **Paper:** Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.
- **Paper:** Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors.
- **Paper:** Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, , or on first differences for percentage shares.
- **Paper:** Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting.
- **Paper:** Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance.
- **Paper:** The two-way fixed-effects model is retained for inference on elasticities.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (1.0): The two-way fixed-effects model is retained for inference on elasticities.
- **Paper:** Eight models are fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (0.976): Eight methods were fitted to log values: a naive drift benchmark, a log-linear trend, Holt's linear exponential smoothing ETS(A,A,N), damped ETS(A,Ad,N), an automatically ordered ARIMA with drift (selected by AIC), the Theta method, and two machine-learning autoregressions on annual growth rates (ridge and gradient boosting), plus an equal-weight ensemble of the three best.
- **Paper:** Each model is scored using rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) with mean absolute percentage error (MAPE), RMSE, and the mean absolute scaled error (MASE).
  - **own-paper:food-security/child-stunting-food-security/2026-12-03_8a95dd** (0.882): Each was scored by rolling-origin cross-validation (expanding window, 6 origins, horizons 1--5 years) using mean absolute percentage error (MAPE), RMSE and the mean absolute scaled error (MASE).
- **Paper:** The findings of this study support Hypothesis H1, which posits that higher government health expenditure as a share of GDP is associated with a lower out-of-pocket share.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (0.892): The findings of this study support Hypothesis H1: Higher government health expenditure as a share of GDP is associated with a lower out-of-pocket share.
- **Paper:** Hypothesis H2, which suggests that income growth alone reduces the out-of-pocket share only slowly, is also supported by the data.
  - **own-paper:public-health/out-of-pocket-health-spending/2026-12-02_d2b935** (0.811): Hypothesis H2, which posits that income growth alone reduces the out-of-pocket share only slowly, is also supported by the data.
- **Paper:** Based on these findings, several concrete policy solutions can be proposed:

1.
  - **own-paper:economic-development/digital-access-economic-growth-poverty/2026-12-05_1e56c0** (1.0): Based on these findings, several concrete policy solutions can be proposed:

1.
