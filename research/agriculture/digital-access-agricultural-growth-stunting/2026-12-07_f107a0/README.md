# Impact of Digital Access on Agricultural Growth and Stunting in India and Similar Economies

*Domain:* agriculture · *Created:* 2026-12-07 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher internet access and electricity access correlate with increased agricultural growth and reduced stunting in India and similar economies.

## Problem statement

The study examines how digital access influences agricultural growth and stunting rates in India and similar economies, addressing the relevance of digital infrastructure in socio-economic development.

**Research question.** How does digital access influence agricultural growth and stunting in India and similar economies?

**Hypotheses.**

- H1: Higher digital access is associated with increased agricultural growth.
- H2: Improved digital access is linked to a reduction in stunting rates.

## What this research does

We analyzed data on agricultural growth, stunting rates, and various digital and socio-economic indicators from 2000 to 2023, using panel regression and machine learning models to identify key drivers.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a 3.37 percentage point increase in agricultural growth from 2000 to 2023.
- The prevalence of stunting decreased by 17.2 percentage points over the same period.
- Internet access increased by 59.72 percentage points, while mobile subscriptions grew at a compound annual growth rate of 26.87%.
- Access to electricity rose by 39.2 percentage points, and clean fuels and technologies for cooking saw a 56.0 percentage point increase.
- GDP per capita in India increased by 194.7% over the study period.

## Proposed solutions

1. Increase internet access to boost agricultural growth by 0.32 percentage points per 1% increase in internet users.
2. Enhance access to electricity to achieve a 1.15 percentage point increase in agricultural growth per 1% increase in access.
3. Promote clean fuels and technologies for cooking to increase agricultural growth by 0.0046 percentage points per 1% increase in access.
4. Expand mobile subscriptions to potentially improve agricultural growth, though the effect is not statistically significant.
5. Reduce stunting rates by focusing on improving access to electricity and clean fuels, which are more strongly correlated with stunting reduction.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Ridge (FE)** | Country FE, Pooled OLS, Country FE + trends, Random forest, First-difference OLS, Gradient boosting |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Ridge (FE) | 0.4787 | 44.899 |
| 2 | Country FE | 0.502 | 46.068 |
| 3 | Pooled OLS | 0.5299 | 55.195 |
| 4 | Country FE + trends | 0.5815 | 53.589 |
| 5 | Random forest | 0.5927 | 46.44 |
| 6 | First-difference OLS | 0.6287 | 43.607 |
| 7 | Gradient boosting | 0.6715 | 45.303 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Ridge (FE)** (selected) | **55.10%** | held-out years |
| Explanatory baseline: Pooled OLS | 44.80% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/agriculture/digital-access-agricultural-growth-stunting/2026-12-07_f107a0/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **23.75%** (REVIEW)
- Standards checklist: **27/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
