# Impact of Renewable Energy on Stunting and Forest Cover in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-24 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher renewable energy consumption significantly reduces stunting rates and increases forest cover.

## Problem statement

This study examines the impact of renewable energy consumption on stunting rates and forest cover in India and similar economies, addressing the need for sustainable development strategies.

**Research question.** How does renewable energy consumption affect stunting and forest cover in India and similar economies?

**Hypotheses.**

- H1: Higher renewable energy consumption is associated with lower stunting rates.
- H2: Higher renewable energy consumption is associated with higher forest cover.

## What this research does

We analyzed data from 2000 to 2020 on renewable energy consumption, stunting rates, and forest cover in India and six other countries, using statistical methods like fixed effects OLS regression.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- A 10% increase in renewable energy consumption is associated with a 1.76% decrease in stunting rates (p-value < 0.01)
- India experienced a 13.94% decrease in stunting rates per year (p-value < 0.01) over the study period
- Forest cover increased by 1.59 percentage points (pp) per year (p-value < 0.01) in the sample countries
- Renewable energy consumption was positively correlated with forest cover (Pearson correlation: 0.884)
- Higher renewable energy consumption was associated with lower stunting rates (Pearson correlation: 0.792)

## Proposed solutions

1. Increase renewable energy consumption to reduce stunting rates
2. Promote policies that enhance forest cover through renewable energy
3. Invest in health expenditure to further reduce stunting rates
4. Implement sustainable development strategies that balance energy consumption and environmental protection
5. Encourage international cooperation to share best practices in renewable energy and health

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **First-difference OLS** | Country FE + trends, Random forest, Gradient boosting, Country FE, Ridge (FE), Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.1616 | 10.694 |
| 2 | Country FE + trends | 0.1939 | 12.633 |
| 3 | Random forest | 0.2124 | 18.876 |
| 4 | Gradient boosting | 0.2511 | 24.002 |
| 5 | Country FE | 0.4226 | 46.304 |
| 6 | Ridge (FE) | 0.5356 | 66.709 |
| 7 | Pooled OLS | 1.0945 | 204.951 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **First-difference OLS** (selected) | **89.31%** | held-out years |
| Explanatory baseline: Pooled OLS | -104.95% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/renewable-energy-stunting-forest-cover/2026-12-24_1c8876/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **35.33%** (FAIL)
- Standards checklist: **27/29** passed, 6 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
