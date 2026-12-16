# Out-of-Pocket Health Spending in India: Drivers, Evolution, and Policy Levers

*Domain:* public-health · *Created:* 2026-12-16 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** India's out-of-pocket health spending has significantly reduced, but policy interventions are needed to further decrease financial burden on households.

## Problem statement

In India, a significant portion of health care is financed out of pocket, despite global efforts to reduce this burden. This study examines the drivers and policy levers affecting out-of-pocket health spending to understand its evolution and identify effective interventions.

**Research question.** Why do households in India still finance a large share of health care out of pocket, how is this share evolving, and which public-financing levers are associated with lowering it?

**Hypotheses.**

- H1: Higher government health expenditure as a share of GDP is associated with a lower out-of-pocket share.
- H2: Income growth alone reduces the out-of-pocket share only slowly.

## What this research does

The research analyzed data from 2000 to 2023, using panel regression and machine learning models to forecast trends in out-of-pocket health spending. Comparisons were made with other countries like Bangladesh, Indonesia, and Vietnam.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India's out-of-pocket health expenditure as a percentage of current health expenditure decreased from 71.702% in 2000 to 43.885% in 2023, a reduction of 27.82 percentage points.
- GDP per capita in India increased by 194.7% from 2000 to 2023, contributing to a decline in out-of-pocket health spending.
- Current health expenditure as a percentage of GDP in India decreased from 4.106% in 2000 to 3.339% in 2023, indicating a reduction in public health spending.
- The reduction in out-of-pocket health spending in India is more pronounced than in other countries like Bangladesh and Vietnam.
- GDP per capita growth alone has had a limited effect on reducing out-of-pocket health spending, suggesting the need for additional policy interventions.

## Proposed solutions

1. Increase government health expenditure as a share of GDP to further reduce out-of-pocket health spending.
2. Implement targeted subsidies and insurance schemes to protect vulnerable populations from high health costs.
3. Enhance primary health care services to improve access and reduce the need for expensive treatments.
4. Promote health savings accounts and community-based health financing mechanisms to improve financial protection.
5. Strengthen health information systems to monitor and evaluate the effectiveness of health financing policies.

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
| 1 | First-difference OLS | 0.1093 | 8.617 |
| 2 | Gradient boosting | 0.1374 | 11.741 |
| 3 | Random forest | 0.1717 | 14.16 |
| 4 | Country FE + trends | 0.1734 | 13.681 |
| 5 | Country FE | 0.2554 | 22.683 |
| 6 | Ridge (FE) | 0.2618 | 23.333 |
| 7 | Pooled OLS | 0.4369 | 39.487 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Ridge autoregression** (selected) | **87.44%** | CV MAPE 12.56% |
| Forecasting baseline: Naive drift | 86.05% | selected model is +1.38 pp better |
| Explanatory: **First-difference OLS** (selected) | **91.38%** | held-out years |
| Explanatory baseline: Pooled OLS | 60.51% | |
| Previous study (2026-12-12): Ridge autoregression, as reported | 87.44% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 87.44% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/out-of-pocket-health-spending/2026-12-16_86bb96/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **42.07%** (FAIL)
- Standards checklist: **30/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
