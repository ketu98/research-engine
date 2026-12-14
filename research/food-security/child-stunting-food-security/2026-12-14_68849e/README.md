# Sanitation, Income, and Nutrition: Key Drivers of Child Stunting in South Asia

*Domain:* food-security · *Created:* 2026-12-14 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Improving sanitation access is key to reducing child stunting in India, with economic growth and nutrition also playing crucial roles.

## Problem statement

Child stunting remains a significant issue in South Asia, particularly in countries like India, where 32.8% of under-5 children are stunted. This study examines the factors influencing stunting, including sanitation access, income, and undernourishment, to understand their impact and propose solutions.

**Research question.** Which factors best explain differences in child stunting across countries and over time?

**Hypotheses.**

- H1: Sanitation access explains stunting beyond income.
- H2: Undernourishment declines faster than stunting.

## What this research does

We analyzed data on stunting prevalence, undernourishment, sanitation access, and GDP per capita from 2000 to 2023 across seven South Asian countries using panel regression and gradient boosting autoregression models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Sanitation access has a significant negative correlation with stunting, with each 1% increase in sanitation access associated with a 0.47% decrease in stunting prevalence.
- GDP per capita has a weak negative correlation with stunting, indicating that economic growth alone may not be sufficient to reduce stunting.
- Undernourishment has a weak positive correlation with stunting, suggesting that improvements in nutrition are needed to further reduce stunting rates.
- The reduction in stunting rates has been faster than the reduction in undernourishment, indicating that other factors are also at play.
- India, with 80.7% basic sanitation services, has seen a 17.2% reduction in stunting from 50.0% in 2000 to 32.8% in 2023.

## Proposed solutions

1. Increase investment in sanitation infrastructure to ensure at least 80% of the population has access to basic sanitation services.
2. Implement targeted nutrition programs to address the 11.5% undernourished population in India.
3. Promote economic growth, but focus on inclusive policies to ensure that the benefits are distributed across all socio-economic groups.
4. Accelerate the reduction in undernourishment, as it is lagging behind the reduction in stunting rates.
5. Monitor and evaluate the effectiveness of current interventions to ensure they are achieving the desired outcomes.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Gradient-boosting AR** | Auto-ARIMA, Ensemble (top 3), Ridge autoregression, Naive drift, Damped ETS(A,Ad,N), Holt ETS(A,A,N), Theta, Log-linear trend |
| Explanatory model | **First-difference OLS** | Country FE + trends, Gradient boosting, Country FE, Ridge (FE), Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Gradient-boosting AR | 0.732 | 0.309 | 0.335 |
| 2 | Auto-ARIMA | 1.104 | 0.478 | 0.506 |
| 3 | Ensemble (top 3) | 1.134 | 0.47 | 0.525 |
| 4 | Ridge autoregression | 1.898 | 0.745 | 0.892 |
| 5 | Naive drift | 2.423 | 0.938 | 1.14 |
| 6 | Damped ETS(A,Ad,N) | 4.242 | 1.636 | 2.03 |
| 7 | Holt ETS(A,A,N) | 4.939 | 1.826 | 2.332 |
| 8 | Theta | 5.055 | 1.921 | 2.366 |
| 9 | Log-linear trend | 5.172 | 1.872 | 2.44 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.0341 | 2.733 |
| 2 | Country FE + trends | 0.0631 | 4.543 |
| 3 | Gradient boosting | 0.0779 | 6.542 |
| 4 | Country FE | 0.0856 | 7.159 |
| 5 | Ridge (FE) | 0.1017 | 9.162 |
| 6 | Random forest | 0.1115 | 9.594 |
| 7 | Pooled OLS | 0.1832 | 17.928 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Gradient-boosting AR** (selected) | **99.27%** | CV MAPE 0.73% |
| Forecasting baseline: Naive drift | 97.58% | selected model is +1.69 pp better |
| Explanatory: **First-difference OLS** (selected) | **97.27%** | held-out years |
| Explanatory baseline: Pooled OLS | 82.07% | |
| Previous study (2026-12-11): Gradient-boosting AR, as reported | 99.27% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 99.27% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/food-security/child-stunting-food-security/2026-12-14_68849e/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **40.1%** (FAIL)
- Standards checklist: **28/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
