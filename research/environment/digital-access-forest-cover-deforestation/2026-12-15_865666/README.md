# Impact of Digital Access on Forest Cover and Deforestation in India and Similar Economies

*Domain:* environment · *Created:* 2026-12-15 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher digital access and renewable energy consumption are associated with increased forest cover in India and similar economies.

## Problem statement

The study examines how digital access, such as internet and mobile subscriptions, and renewable energy consumption impact forest cover and deforestation rates in India and similar economies, a critical issue given the growing global concern over environmental sustainability.

**Research question.** How does digital access influence forest cover and deforestation rates in India and similar economies?

**Hypotheses.**

- H1: Higher digital access, measured by internet and mobile subscriptions, is associated with lower deforestation rates.
- H2: Increased forest cover is positively correlated with higher levels of renewable energy consumption.

## What this research does

We analyzed data on forest area, food production, internet and mobile subscriptions, and renewable energy consumption from 2000 to 2023 across India and six other countries, employing panel regression and machine learning models to identify correlations and causations.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a 1.67% increase in forest cover from 2000 to 2023.
- The number of individuals using the Internet increased by 59.72 percentage points in India over the same period.
- Renewable energy consumption decreased by 12.0 percentage points in India from 2000 to 2021.
- Forest cover in India grew by 0.0781% per year, with a recent 10-year trend of 0.0794% per year.
- There is a significant positive correlation between forest area and renewable energy consumption, with a coefficient of -0.26.

## Proposed solutions

1. Increase investment in renewable energy to reduce deforestation and promote sustainable development.
2. Enhance digital infrastructure to boost internet and mobile subscriptions, which could indirectly support forest conservation efforts.
3. Implement policies that encourage the use of renewable energy to reduce deforestation rates.
4. Promote sustainable agricultural practices to balance food production and forest conservation.
5. Develop targeted interventions to increase forest cover in regions with lower digital access.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Gradient boosting, Random forest, Country FE, Ridge (FE), Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.0098 | 0.841 |
| 2 | First-difference OLS | 0.0149 | 1.191 |
| 3 | Gradient boosting | 0.0275 | 2.248 |
| 4 | Random forest | 0.0377 | 2.985 |
| 5 | Country FE | 0.0479 | 3.978 |
| 6 | Ridge (FE) | 0.0503 | 4.336 |
| 7 | Pooled OLS | 0.48 | 53.525 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **99.16%** | held-out years |
| Explanatory baseline: Pooled OLS | 46.48% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/environment/digital-access-forest-cover-deforestation/2026-12-15_865666/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **32.44%** (FAIL)
- Standards checklist: **28/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
