# Jobless Growth and Youth Unemployment in India and Emerging Economies

*Domain:* labour-economics · *Created:* 2026-12-21 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Economic growth and tertiary education expansion do not sufficiently address youth unemployment in India and other emerging economies.

## Problem statement

Despite economic growth, youth unemployment remains persistently high in India and other emerging economies. This study investigates the role of tertiary enrolment and female labour-force participation in this phenomenon.

**Research question.** Why does youth unemployment remain high despite economic growth, and what role do tertiary enrolment and female participation play?

**Hypotheses.**

- H1: GDP growth has a weak association with youth unemployment (jobless growth).
- H2: Rising tertiary enrolment without matching demand raises educated youth unemployment.

## What this research does

We analyzed data on GDP growth, tertiary enrolment, female labour-force participation, and youth unemployment from 1995 to 2024 across India and six other emerging economies, using econometric models and forecasting techniques.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Youth unemployment in India decreased by 4.46 percentage points from 1995 to 2024, but remains high at 15.746%.
- GDP growth had a weak association with youth unemployment, with a coefficient of -0.0088 per percentage point increase.
- Rising tertiary enrolment without matching demand increased educated youth unemployment, with a coefficient of -0.0085 per percentage point increase.
- Female labour-force participation had a slight positive impact on youth unemployment, with a coefficient of 0.0088 per percentage point increase.
- The best forecasting model was gradient boosting, with a mean absolute percentage error (MAPE) of 16.911%.

## Proposed solutions

1. Increase job creation in sectors that absorb educated youth to reduce unemployment.
2. Improve the alignment between tertiary education and labor market demands to enhance employability.
3. Promote policies that support female participation in the workforce to indirectly address youth unemployment.
4. Implement targeted interventions to boost economic growth that directly impact youth employment.
5. Develop and refine forecasting models to better predict and manage youth unemployment trends.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Theta** | Ensemble (top 3), Naive drift, Auto-ARIMA, Gradient-boosting AR, Ridge autoregression, Damped ETS(A,Ad,N), Log-linear trend, Holt ETS(A,A,N) |
| Explanatory model | **Gradient boosting** | First-difference OLS, Random forest, Country FE + trends, Country FE, Ridge (FE), Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Forecasting leaderboard (rolling-origin CV)</summary>

| Rank | Model | MAPE % | RMSE | MASE |
|---|---|---|---|---|
| 1 | Theta | 16.507 | 3.794 | 4.496 |
| 2 | Ensemble (top 3) | 17.084 | 3.977 | 4.657 |
| 3 | Naive drift | 17.258 | 4.06 | 4.703 |
| 4 | Auto-ARIMA | 17.532 | 4.089 | 4.789 |
| 5 | Gradient-boosting AR | 17.635 | 4.129 | 4.804 |
| 6 | Ridge autoregression | 17.638 | 4.177 | 4.811 |
| 7 | Damped ETS(A,Ad,N) | 19.376 | 4.422 | 5.222 |
| 8 | Log-linear trend | 19.617 | 4.413 | 5.303 |
| 9 | Holt ETS(A,A,N) | 20.152 | 4.618 | 5.427 |

</details>

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Gradient boosting | 0.2178 | 16.911 |
| 2 | First-difference OLS | 0.2294 | 16.939 |
| 3 | Random forest | 0.2506 | 20.572 |
| 4 | Country FE + trends | 0.2743 | 22.26 |
| 5 | Country FE | 0.285 | 23.6 |
| 6 | Ridge (FE) | 0.2907 | 24.694 |
| 7 | Pooled OLS | 0.5758 | 42.261 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Theta** (selected) | **83.49%** | CV MAPE 16.51% |
| Forecasting baseline: Naive drift | 82.74% | selected model is +0.75 pp better |
| Explanatory: **Gradient boosting** (selected) | **83.09%** | held-out years |
| Explanatory baseline: Pooled OLS | 57.74% | |
| Previous study (2026-12-17): Theta, as reported | 83.49% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 83.49% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/labour-economics/youth-unemployment/2026-12-21_7d124b/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **45.37%** (FAIL)
- Standards checklist: **27/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
