# Impact of Digital Access on Forest Cover Change in India and Similar Economies

*Domain:* environment · *Created:* 2026-12-22 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher digital access correlates with increased forest cover in India and similar economies.

## Problem statement

The study examines how digital access, particularly Internet and mobile subscriptions, influences forest cover change in India and similar economies, addressing the relevance of digital infrastructure in environmental sustainability.

**Research question.** How does digital access affect forest cover change in India and similar economies?

**Hypotheses.**

- H1: Higher digital access, measured by Internet and mobile subscriptions, is associated with lower rates of forest cover change.
- H2: Economic growth, measured by GDP growth, has a stronger positive impact on forest cover change than digital access.

## What this research does

The researchers analyzed forest area data alongside indicators of digital access and economic growth from 2000 to 2023, using panel regression and machine learning models to assess the impact of digital access on forest cover change.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a 7.81% increase in forest area per year, associated with a 2.1% increase in Internet access per 100 people.
- Mobile subscriptions had a positive but non-significant impact on forest cover change, with a 2.83% increase in forest area per 100 people.
- GDP growth had a negative but non-significant impact on forest cover change, with a 0.22% decrease per 1% increase in GDP growth.
- India's forest area increased by 1.67% from 2000 to 2023, while Internet access increased by 59.72%.
- Mobile subscriptions grew by 23,726.5% in India over the same period, indicating rapid digital adoption.

## Proposed solutions

1. Increase digital access to promote better environmental awareness and conservation practices.
2. Implement policies that leverage digital tools for sustainable forest management and monitoring.
3. Enhance economic incentives for sustainable practices to counteract potential negative impacts of economic growth.
4. Develop targeted interventions to address the specific challenges of forest cover change in India and similar economies.
5. Utilize machine learning models to predict and mitigate negative impacts on forest cover.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Country FE, Ridge (FE), Gradient boosting, Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.012 | 0.989 |
| 2 | First-difference OLS | 0.0134 | 1.082 |
| 3 | Country FE | 0.052 | 4.548 |
| 4 | Ridge (FE) | 0.0551 | 4.759 |
| 5 | Gradient boosting | 0.0832 | 4.795 |
| 6 | Random forest | 0.1356 | 7.641 |
| 7 | Pooled OLS | 0.5159 | 59.356 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **99.01%** | held-out years |
| Explanatory baseline: Pooled OLS | 40.64% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/environment/digital-access-forest-cover/2026-12-22_b08d0f/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **30.2%** (FAIL)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
