# Impact of Digital Access on Agricultural Growth and Poverty in India and Similar Economies

*Domain:* agriculture-economy · *Created:* 2026-12-06 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Digital access significantly impacts agricultural growth and poverty in India and similar economies.

## Problem statement

This study examines how digital access impacts agricultural growth and poverty in India and similar economies, addressing the critical need for understanding digitalization’s role in economic development and social welfare.

**Research question.** How does digital access affect agricultural growth and poverty in India and similar economies?

**Hypotheses.**

- H1: Higher digital access is associated with increased agricultural growth.
- H2: Increased digital access is linked to a reduction in poverty levels.

## What this research does

The research analyzed data on digital access, agricultural GDP growth, and poverty levels from 2000 to 2023 across India and six other countries, using statistical models to identify correlations and trends.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India's agricultural GDP growth decreased by 3.95 percentage points from 2000 to 2023, while digital access increased by 11321.5%.
- India's poverty headcount ratio fell from 46.4% in 2004 to 2.6% in 2023.
- A 10% increase in digital access is associated with a 0.882% decrease in agricultural GDP growth.
- A 10% increase in mobile subscriptions is associated with a 0.26% decrease in agricultural GDP growth.
- The best predictive model for agricultural GDP growth is the first-difference OLS model, with an accuracy of 92.69%.

## Proposed solutions

1. Increase digital infrastructure to support agricultural innovation and market access.
2. Implement policies to enhance digital literacy and usage among rural populations.
3. Develop targeted interventions to mitigate the negative impact of digital access on agricultural growth.
4. Monitor and adjust poverty alleviation strategies based on digital access trends.
5. Invest in robust data collection and analysis to refine predictive models and inform policy.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **First-difference OLS** | Gradient boosting, Country FE + trends, Random forest, Ridge (FE), Country FE, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.1047 | 7.311 |
| 2 | Gradient boosting | 0.1194 | 8.824 |
| 3 | Country FE + trends | 0.1362 | 9.887 |
| 4 | Random forest | 0.1372 | 10.687 |
| 5 | Ridge (FE) | 0.1519 | 12.516 |
| 6 | Country FE | 0.1579 | 12.9 |
| 7 | Pooled OLS | 0.3843 | 29.428 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **First-difference OLS** (selected) | **92.69%** | held-out years |
| Explanatory baseline: Pooled OLS | 70.57% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/agriculture-economy/digital-access-agriculture-poverty/2026-12-06_0e1923/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **28.47%** (FAIL)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
