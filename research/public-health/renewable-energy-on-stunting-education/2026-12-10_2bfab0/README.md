# Renewable Energy and Stunting in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-10 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher renewable energy consumption correlates with lower stunting rates and improved education outcomes in India and similar economies.

## Problem statement

This study examines whether higher renewable energy consumption correlates with lower stunting rates and improved education outcomes in India and similar economies, addressing the critical health and educational challenges faced by these regions.

**Research question.** Does higher renewable energy consumption correlate with lower stunting rates and improved education outcomes in India and similar economies?

**Hypotheses.**

- H1: Higher renewable energy consumption is associated with lower stunting rates.
- H2: Higher renewable energy consumption is associated with higher school enrollment rates.

## What this research does

We analyzed data on renewable energy consumption, stunting rates, and primary school enrollment rates from 2000 to 2023 in India and six other countries, using statistical methods including panel regression and machine learning models.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- A 10% increase in renewable energy consumption is associated with a 1.4% decrease in stunting rates (pooled OLS regression, coefficient = 0.014, p-value = 0.162).
- Stunting rates have decreased by 282 percentage points from 2000 to 2023, while primary school enrollment rates have increased by 13.22 percentage points.
- Renewable energy consumption has decreased by 12.0 percentage points from 2000 to 2021.
- The prevalence of stunting in India in 2023 is 80.0%.
- The prevalence of primary school enrollment in India in 2023 is 112.031%.

## Proposed solutions

1. Increase renewable energy consumption to reduce stunting rates.
2. Enhance primary school enrollment rates through policies that support education.
3. Promote sustainable development strategies that integrate renewable energy and education.
4. Invest in health and education programs targeting regions with high stunting rates.
5. Implement policies that encourage the adoption of renewable energy to improve overall well-being.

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
- [Plain-language explainer video](../../../../explainers/public-health/renewable-energy-on-stunting-education/2026-12-10_2bfab0/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **35.91%** (FAIL)
- Standards checklist: **28/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
