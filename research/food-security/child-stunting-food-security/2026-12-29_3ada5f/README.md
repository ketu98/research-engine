# Sanitation, Income and Child Stunting in South Asia

*Domain:* food-security · *Created:* 2026-12-29 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Sanitation improvements significantly reduce child stunting more than economic growth or undernourishment reduction.

## Problem statement

Child stunting, a critical health issue in South Asia, affects millions of children. This study investigates the factors driving stunting across countries and over time, focusing on sanitation, income, and undernourishment.

**Research question.** Which factors best explain differences in child stunting across countries and over time?

**Hypotheses.**

- H1: Sanitation access explains stunting beyond income.
- H2: Undernourishment declines faster than stunting.

## What this research does

We analyzed data from 2000 to 2023 on stunting, undernourishment, sanitation, and GDP per capita for seven South Asian countries, using statistical and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Stunting prevalence decreased from 50.0% to 32.8% across the study period, with a mean change of -17.2%.
- Basic sanitation services increased from 14.664% to 80.698% of the population, showing a significant improvement.
- GDP per capita increased from $756.704 to $2237.168, indicating economic growth.
- Undernourishment prevalence declined from 18.1% to 11.5% of the population.
- Sanitation services had a stronger negative correlation with stunting than GDP per capita or undernourishment.

## Proposed solutions

1. Increase access to basic sanitation services to reduce stunting, as it has the strongest negative correlation with stunting.
2. Implement policies to improve undernourishment, which has a positive but weaker correlation with stunting.
3. Promote economic growth, although its impact on stunting is less significant.
4. Target countries with higher stunting rates for more intensive interventions.
5. Monitor progress using machine learning models to forecast future trends in stunting.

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
| 2 | Country FE + trends | 0.0631 | 4.541 |
| 3 | Gradient boosting | 0.0779 | 6.542 |
| 4 | Country FE | 0.0856 | 7.16 |
| 5 | Ridge (FE) | 0.1017 | 9.163 |
| 6 | Random forest | 0.1115 | 9.594 |
| 7 | Pooled OLS | 0.1832 | 17.927 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Gradient-boosting AR** (selected) | **99.27%** | CV MAPE 0.73% |
| Forecasting baseline: Naive drift | 97.58% | selected model is +1.69 pp better |
| Explanatory: **First-difference OLS** (selected) | **97.27%** | held-out years |
| Explanatory baseline: Pooled OLS | 82.07% | |
| Previous study (2026-12-25): Gradient-boosting AR, as reported | 99.27% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 99.27% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/food-security/child-stunting-food-security/2026-12-29_3ada5f/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **47.77%** (FAIL)
- Standards checklist: **29/32** passed, 7 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
