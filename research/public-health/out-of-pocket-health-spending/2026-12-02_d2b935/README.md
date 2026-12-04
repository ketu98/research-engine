# Out-of-Pocket Health Spending in India and Peer Economies

*Domain:* public-health · *Created:* 2026-12-02 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** India's out-of-pocket health spending has significantly declined, but policy measures are needed to further reduce financial burden on households.

## Problem statement

In India, a large share of health care is financed out of pocket, despite global trends showing a decline. This study examines the drivers of out-of-pocket health spending and its trajectory in India and peer economies, to inform policy interventions.

**Research question.** Why do households in India still finance a large share of health care out of pocket, how is this share evolving, and which public-financing levers are associated with lowering it?

**Hypotheses.**

- H1: Higher government health expenditure as a share of GDP is associated with a lower out-of-pocket share.
- H2: Income growth alone reduces the out-of-pocket share only slowly.

## What this research does

We analyzed data on out-of-pocket health spending, current health expenditure as a share of GDP, GDP per capita, urban population, and life expectancy from 2000 to 2023 across India and six peer economies using statistical methods and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India's out-of-pocket health expenditure share decreased by 27.82 percentage points from 2000 to 2023.
- Current health expenditure as a share of GDP is positively associated with a lower out-of-pocket share, but the effect is modest.
- GDP per capita is strongly associated with a lower out-of-pocket share, with a 1% increase in GDP per capita associated with a 0.76% decrease in the out-of-pocket share.
- Urban population is negatively associated with the out-of-pocket share, with a 1% increase in urban population associated with a 0.0576% decrease in the out-of-pocket share.
- The out-of-pocket share in India is projected to decrease to 33.91% by 2033, based on the best-performing machine learning model.

## Proposed solutions

1. Increase current health expenditure as a share of GDP to reduce out-of-pocket spending.
2. Enhance economic growth to boost GDP per capita, which is strongly linked to a lower out-of-pocket share.
3. Promote urbanization, as higher urban populations are associated with lower out-of-pocket health spending.
4. Implement targeted policy interventions to further reduce out-of-pocket spending, especially in rural areas.
5. Monitor and adjust policies based on machine learning forecasts to ensure sustainable health financing.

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
| 8 | Auto-ARIMA | 18.742 | 10.435 | 4.619 |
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
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/out-of-pocket-health-spending/2026-12-02_d2b935/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **11.34%** (REVIEW)
- Standards checklist: **30/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
