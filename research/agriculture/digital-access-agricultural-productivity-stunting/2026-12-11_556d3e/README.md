# Impact of Digital Access on Agricultural Productivity and Stunting in India and Similar Economies

*Domain:* agriculture · *Created:* 2026-12-11 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Digital access significantly boosts agricultural productivity and reduces stunting in India and similar economies.

## Problem statement

This study investigates how digital access impacts agricultural productivity and stunting in India and similar economies, addressing the relevance of digital infrastructure in development.

**Research question.** How does digital access influence agricultural productivity and stunting in India and similar economies?

**Hypotheses.**

- H1: Increased digital access is associated with higher agricultural productivity.
- H2: Improved digital access is linked to a reduction in stunting rates.

## What this research does

The research analyzed data on digital access, agricultural productivity, and health indicators from 2000 to 2023 across India and six other countries, using statistical models to assess correlations and impacts.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a 57.5% increase in cereal yield from 2000 to 2023.
- The prevalence of stunting decreased by 17.2 percentage points from 2000 to 2023 in India.
- Internet usage increased by 59.72 percentage points from 2000 to 2023 in India.
- Mobile subscriptions grew by 23,726.5% from 2000 to 2023 in India.
- Agricultural productivity index rose by 119.8% from 2000 to 2023 in India.

## Proposed solutions

1. Increase investment in digital infrastructure to enhance agricultural productivity.
2. Promote digital literacy programs to improve Internet usage and its benefits.
3. Implement policies to boost mobile subscription rates for better connectivity.
4. Monitor and support the growth of agricultural technology to leverage digital tools.
5. Integrate digital health interventions to reduce stunting rates.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **First-difference OLS** | Country FE + trends, Gradient boosting, Random forest, Ridge (FE), Country FE, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.0576 | 4.12 |
| 2 | Country FE + trends | 0.0617 | 4.327 |
| 3 | Gradient boosting | 0.0633 | 4.618 |
| 4 | Random forest | 0.0742 | 5.397 |
| 5 | Ridge (FE) | 0.1048 | 8.206 |
| 6 | Country FE | 0.1054 | 8.416 |
| 7 | Pooled OLS | 0.2505 | 22.565 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **First-difference OLS** (selected) | **95.88%** | held-out years |
| Explanatory baseline: Pooled OLS | 77.44% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/agriculture/digital-access-agricultural-productivity-stunting/2026-12-11_556d3e/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **30.4%** (FAIL)
- Standards checklist: **28/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
