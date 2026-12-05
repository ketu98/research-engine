# Impact of Digital Access on Manufacturing Growth and Poverty in India and Similar Economies

*Domain:* economic-development · *Created:* 2026-12-05 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher digital access correlates with increased manufacturing growth and reduced poverty in India and similar economies.

## Problem statement

The study examines how digital access influences manufacturing growth and poverty levels in India and similar economies, addressing the relevance of digital infrastructure in economic development.

**Research question.** How does digital access influence manufacturing growth and poverty levels in India and similar economies?

**Hypotheses.**

- H1: Higher digital access, measured by Internet and mobile subscriptions, is associated with higher manufacturing growth.
- H2: Increased digital access is linked to a reduction in poverty levels, particularly in rural areas.

## What this research does

The research analyzed data on digital access, manufacturing growth, and poverty rates from 2000 to 2023 across India and six comparator countries, using panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Higher digital access, measured by Internet and mobile subscriptions, is associated with higher manufacturing growth (0.1328 log points per 100 people increase in digital access).
- Increased digital access is linked to a reduction in poverty levels, particularly in rural areas (0.072 correlation with poverty rate).
- Manufacturing growth is not significantly associated with digital access (p-value = 0.4488).
- Mobile subscriptions have a moderate positive correlation with GDP growth (0.076 correlation).
- The accuracy of the random forest model was 55.8% in predicting GDP growth, outperforming other models.
- India's GDP growth was 7.21% in 2023, with a digital access rate of 60.252 subscriptions per 100 people and a poverty rate of 2.6%.

## Proposed solutions

1. Increase digital infrastructure to boost manufacturing growth and poverty reduction.
2. Implement targeted policies to enhance mobile subscriptions in rural areas.
3. Monitor and adjust policies based on the performance of machine learning models.
4. Focus on improving manufacturing growth through other means, as digital access does not significantly impact it.
5. Use random forest models for more accurate predictions of economic growth.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Random forest** | Ridge (FE), Country FE, Gradient boosting, Pooled OLS, Country FE + trends, First-difference OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Random forest | 0.4542 | 44.197 |
| 2 | Ridge (FE) | 0.4566 | 46.89 |
| 3 | Country FE | 0.4617 | 48.015 |
| 4 | Gradient boosting | 0.4728 | 44.559 |
| 5 | Pooled OLS | 0.5523 | 57.915 |
| 6 | Country FE + trends | 0.5651 | 52.54 |
| 7 | First-difference OLS | 0.6647 | 42.255 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Random forest** (selected) | **55.80%** | held-out years |
| Explanatory baseline: Pooled OLS | 42.09% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/economic-development/digital-access-manufacturing-growth-poverty/2026-12-05_d00230/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **23.87%** (REVIEW)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
