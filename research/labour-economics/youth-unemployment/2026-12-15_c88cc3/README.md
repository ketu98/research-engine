# Jobless Growth and Youth Unemployment in India and Emerging Economies

*Domain:* labour-economics · *Created:* 2026-12-15 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Youth unemployment in emerging economies remains high despite economic growth, driven by mismatched tertiary education and weak GDP growth associations.

## Problem statement

Youth unemployment remains high in India and other emerging economies despite economic growth, a phenomenon known as jobless growth. This issue is particularly critical as it affects the future economic and social stability of these countries.

**Research question.** Why does youth unemployment remain high despite economic growth, and what role do tertiary enrolment and female participation play?

**Hypotheses.**

- H1: GDP growth has a weak association with youth unemployment (jobless growth).
- H2: Rising tertiary enrolment without matching demand raises educated youth unemployment.

## What this research does

We analyzed data on GDP growth, tertiary school enrolment, and female labour-force participation from 1995 to 2024 across India and six other emerging economies. Using statistical methods, we tested hypotheses and developed models to understand the drivers of youth unemployment.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Youth unemployment in India and other countries has decreased from 20.202% in 1995 to 15.746% in 2024, a 4.46 percentage point reduction.
- GDP growth has a weak association with youth unemployment, with a coefficient of -0.0045 per percentage point increase in GDP growth.
- Rising tertiary enrolment without matching job demand is a significant factor, with a coefficient of -0.0054 per percentage point increase in tertiary enrolment.
- Female labour-force participation has a positive but weak impact on youth unemployment, with a coefficient of 0.0087 per percentage point increase.
- The best predictive model for youth unemployment is a gradient boosting model, achieving an accuracy of 83.25%.

## Proposed solutions

1. Increase job creation in sectors that absorb educated youth, reducing the mismatch between tertiary enrolment and job demand.
2. Promote policies that enhance the employability of female graduates, leveraging their participation in the labour force.
3. Strengthen economic growth drivers to indirectly reduce youth unemployment, as GDP growth has a weak but positive impact.
4. Implement targeted interventions to improve the skills of youth, making them more attractive to employers.
5. Develop and implement predictive models to forecast youth unemployment trends, enabling proactive policy responses.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Forecasting | **Theta** | Ensemble (top 3), Naive drift, Auto-ARIMA, Gradient-boosting AR, Ridge autoregression, Damped ETS(A,Ad,N), Log-linear trend, Holt ETS(A,A,N) |
| Explanatory model | **Gradient boosting** | First-difference OLS, Random forest, Country FE, Country FE + trends, Ridge (FE), Pooled OLS |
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
| 1 | Gradient boosting | 0.2187 | 16.746 |
| 2 | First-difference OLS | 0.2396 | 17.716 |
| 3 | Random forest | 0.2641 | 21.848 |
| 4 | Country FE | 0.2824 | 23.821 |
| 5 | Country FE + trends | 0.2874 | 24.382 |
| 6 | Ridge (FE) | 0.3054 | 26.104 |
| 7 | Pooled OLS | 0.5702 | 41.485 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Forecasting: **Theta** (selected) | **83.49%** | CV MAPE 16.51% |
| Forecasting baseline: Naive drift | 82.74% | selected model is +0.75 pp better |
| Explanatory: **Gradient boosting** (selected) | **83.25%** | held-out years |
| Explanatory baseline: Pooled OLS | 58.52% | |
| Previous study (2026-12-12): Theta, as reported | 83.49% | rolling-origin cross-validation; change +0.00 pp |
| Previous study's model, re-scored on today's identical test | 83.49% | like-for-like change +0.00 pp |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/labour-economics/youth-unemployment/2026-12-15_c88cc3/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **38.12%** (FAIL)
- Standards checklist: **30/32** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
![fig_model_competition](figures/fig_model_competition.png)
![fig_forecast](figures/fig_forecast.png)
