# Out-of-Pocket Health Spending in India: Drivers, Trends, and Policy Implications

*Domain:* public-health · *Created:* 2026-12-12 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** India's out-of-pocket health expenditure has decreased by 27.82 percentage points from 2000 to 2023.

## Problem statement

In India, a large share of health care is financed out of pocket, despite increasing government health expenditure and economic growth. This study examines the drivers and policy levers to reduce out-of-pocket spending.

**Research question.** Why do households in India still finance a large share of health care out of pocket, how is this share evolving, and which public-financing levers are associated with lowering it?

**Hypotheses.**

- H1: Higher government health expenditure as a share of GDP is associated with a lower out-of-pocket share.
- H2: Income growth alone reduces the out-of-pocket share only slowly.

## What this research does

We analyzed data from 2000 to 2023 on current health expenditure as a share of GDP, GDP per capita, urban population, and life expectancy across India and six comparator countries using panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India's out-of-pocket health expenditure as a share of current health expenditure decreased by 27.82 percentage points from 2000 to 2023.
- Current health expenditure as a share of GDP is positively associated with out-of-pocket health expenditure, while GDP per capita and urban population are negatively associated.
- Out-of-pocket health expenditure in India was 43.89% of current health expenditure in 2023, compared to 71.70% in 2000.
- Urban population and GDP per capita are significant predictors of out-of-pocket health expenditure, with each 1% increase in GDP per capita reducing out-of-pocket expenditure by 0.76 percentage points.
- Increasing current health expenditure as a share of GDP by 1 percentage point reduces out-of-pocket health expenditure by 0.16 percentage points.

## Proposed solutions

1. Increase current health expenditure as a share of GDP to lower out-of-pocket health expenditure.
2. Promote economic growth to reduce out-of-pocket health expenditure, as each 1% increase in GDP per capita reduces out-of-pocket expenditure by 0.76 percentage points.
3. Target urban populations with policies to reduce out-of-pocket health expenditure, as urban areas have lower out-of-pocket expenditure.
4. Implement policies to increase the urban population, as each 1% increase in urban population reduces out-of-pocket expenditure by 0.06 percentage points.
5. Enhance public health financing to reduce the reliance on out-of-pocket payments, as current health expenditure as a share of GDP is positively associated with out-of-pocket health expenditure.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Ridge autoregression** | Ensemble (top 3), Naive drift, Theta, Log-linear trend, Holt ETS(A,A,N), Damped ETS(A,Ad,N), Auto-ARIMA, Gradient-boosting AR |
| Explanatory model | **First-difference OLS** | Gradient boosting, Random forest, Country FE + trends, Country FE, Ridge (FE), Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Ridge autoregression | 12.563 | 7.332 | 3.123 |
| 2 | Ensemble (top 3) | 13.862 | 8.016 | 3.43 |
| 3 | Naive drift | 13.948 | 8.085 | 3.461 |
| 4 | Theta | 15.102 | 8.652 | 3.714 |
| 5 | Log-linear trend | 15.723 | 8.518 | 3.774 |
| 6 | Holt ETS(A,A,N) | 15.723 | 8.518 | 3.774 |
| 7 | Damped ETS(A,Ad,N) | 16.92 | 9.185 | 4.054 |
| 8 | Auto-ARIMA | 18.762 | 10.444 | 4.624 |
| 9 | Gradient-boosting AR | 19.23 | 11.31 | 4.829 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.1107 | 8.41 |
| 2 | Gradient boosting | 0.1333 | 11.221 |
| 3 | Random forest | 0.1597 | 13.769 |
| 4 | Country FE + trends | 0.18 | 14.078 |
| 5 | Country FE | 0.1951 | 16.589 |
| 6 | Ridge (FE) | 0.2114 | 18.734 |
| 7 | Pooled OLS | 0.447 | 42.649 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Ridge autoregression** (selected) | **87.44%** | CV MAPE 12.56% |
| Forecasting baseline: Naive drift | 86.05% | selected model is +1.38 pp better |
| Explanatory: **First-difference OLS** (selected) | **91.59%** | held-out years |
| Explanatory baseline: Pooled OLS | 57.35% | |
| Previous study (2026-12-09): Ridge autoregression, as reported | 87.44% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 87.44% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/out-of-pocket-health-spending/2026-12-12_556969/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **41.31%** (FAIL)
- Standards checklist: **27/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
