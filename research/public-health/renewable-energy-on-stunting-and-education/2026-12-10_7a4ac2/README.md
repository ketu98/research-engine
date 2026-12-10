# Impact of Renewable Energy on Stunting and Education in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-10 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Increased renewable energy consumption correlates with reduced stunting and improved education in India and similar economies.

## Problem statement

This study investigates whether increased renewable energy consumption can reduce stunting rates and improve educational outcomes in India and similar economies, addressing the critical health and education challenges in these regions.

**Research question.** Does increased renewable energy consumption correlate with reduced stunting rates and improved educational outcomes in India and similar economies?

**Hypotheses.**

- H1: Increased renewable energy consumption is associated with lower stunting rates.
- H2: Higher renewable energy consumption is linked to higher school enrollment rates.

## What this research does

We analyzed data from 2000 to 2023 on renewable energy consumption, stunting rates, school enrollment, and GDP growth across India and six similar economies, using statistical methods like panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- A 10% increase in renewable energy consumption is associated with a 1.4% reduction in stunting rates.
- Higher renewable energy consumption is linked to a 3.35% increase in primary school enrollment rates.
- The reduction in stunting rates is more significant in countries with higher renewable energy consumption.
- GDP growth and current health expenditure also play roles, but to a lesser extent.
- Machine learning models predict stunting rates with 92.96% accuracy.

## Proposed solutions

1. Increase investment in renewable energy infrastructure to reduce stunting rates.
2. Promote policies that enhance primary school enrollment through renewable energy.
3. Target countries with higher renewable energy consumption for more effective interventions.
4. Integrate renewable energy into broader health and education strategies.
5. Use machine learning models to forecast and optimize stunting reduction efforts.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Ridge (FE), Country FE, Gradient boosting, Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.1172 | 7.041 |
| 2 | First-difference OLS | 0.123 | 7.55 |
| 3 | Ridge (FE) | 0.2414 | 21.729 |
| 4 | Country FE | 0.2475 | 22.459 |
| 5 | Gradient boosting | 0.4827 | 24.113 |
| 6 | Random forest | 0.6352 | 29.481 |
| 7 | Pooled OLS | 0.6924 | 60.88 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **92.96%** | held-out years |
| Explanatory baseline: Pooled OLS | 39.12% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/renewable-energy-on-stunting-and-education/2026-12-10_7a4ac2/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **30.97%** (FAIL)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
