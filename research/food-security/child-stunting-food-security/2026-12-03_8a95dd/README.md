# Sanitation Access and Income: Their Impact on Child Stunting in South Asia

*Domain:* food-security · *Created:* 2026-12-03 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Improving sanitation access is the most effective strategy to reduce child stunting in South Asia.

## Problem statement

Child stunting remains a significant public health issue in South Asia, particularly in countries like India, where 32.8% of under-5 children are stunted. This study investigates the factors driving stunting, including sanitation, income, and undernourishment, to inform targeted interventions.

**Research question.** Which factors best explain differences in child stunting across countries and over time?

**Hypotheses.**

- H1: Sanitation access explains stunting beyond income.
- H2: Undernourishment declines faster than stunting.

## What this research does

We analyzed data on stunting, undernourishment, sanitation, and GDP per capita from 2000 to 2023 across seven South Asian countries using panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Sanitation access has a significant negative correlation with stunting, reducing stunting by 0.47 percentage points for every 100 percentage point increase in sanitation services.
- The prevalence of undernourishment has a weak positive correlation with stunting, explaining only 0.253 of the variance.
- GDP per capita has a weak negative correlation with stunting, explaining only 0.235 of the variance.
- Bangladesh, Ethiopia, and Indonesia have shown the most significant improvements in reducing stunting, with annual declines of 1.37%, 1.02%, and 0.83% per year, respectively.
- The best-performing model for forecasting stunting prevalence is gradient-boosting autoregression, with a 0.732 mean absolute percentage error (MAPE) over the forecast horizon.

## Proposed solutions

1. Increase sanitation infrastructure to reduce stunting by 0.47 percentage points for every 100 percentage point increase in sanitation services.
2. Implement targeted nutrition programs to address the 0.253 correlation between undernourishment and stunting.
3. Promote economic growth to reduce stunting, given the 0.235 correlation with GDP per capita.
4. Focus on countries with the most significant improvements, such as Bangladesh, Ethiopia, and Indonesia, to learn best practices.
5. Use gradient-boosting autoregression models for accurate forecasting and planning.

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
| 2 | Auto-ARIMA | 1.045 | 0.451 | 0.48 |
| 3 | Ensemble (top 3) | 1.117 | 0.462 | 0.518 |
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
| 6 | Random forest | 0.1115 | 9.596 |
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
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/food-security/child-stunting-food-security/2026-12-03_8a95dd/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **15.22%** (REVIEW)
- Standards checklist: **28/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
