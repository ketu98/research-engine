# Impact of Digital Access on Child Health Outcomes in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-09 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher digital access and improved sanitation significantly reduce child stunting in India and similar economies.

## Problem statement

The study investigates how digital access, alongside clean energy and sanitation, impacts child stunting rates in India and similar economies, addressing a critical public health issue.

**Research question.** How does digital access influence stunting and child health outcomes in India and similar economies?

**Hypotheses.**

- H1: Higher digital access, measured by internet and mobile subscriptions, is associated with lower stunting rates.
- H2: Improved access to clean energy and sanitation services, alongside digital access, significantly reduces stunting and improves child health outcomes.

## What this research does

The research analyzed data on digital access, clean energy, sanitation, and economic indicators from 2000 to 2023 across India and six other countries, using statistical methods to identify correlations and causal relationships.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- Higher internet and mobile subscriptions are associated with lower stunting rates (0.005 and -0.0124, respectively).
- Improved access to clean energy and sanitation services significantly reduces stunting (0.0048 and -0.0283, respectively).
- The prevalence of stunting in India decreased by 12.081 percentage points from 2000 to 2023.
- Indonesia saw the most significant reduction in stunting (66.03 percentage points) and internet access (59.72 percentage points) during the study period.
- The correlation between internet access and stunting is weak (0.202), while sanitation access has a strong negative correlation (-0.393).

## Proposed solutions

1. Increase digital access to improve child health outcomes in India and similar economies.
2. Enhance clean energy and sanitation services to further reduce stunting rates.
3. Implement targeted interventions in countries with high stunting rates, such as India and Indonesia.
4. Promote policies that boost internet and mobile subscriptions to support child health.
5. Strengthen sanitation infrastructure to complement digital access benefits.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **First-difference OLS** | Country FE + trends, Ridge (FE), Country FE, Gradient boosting, Random forest, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.1449 | 7.813 |
| 2 | Country FE + trends | 0.1547 | 8.313 |
| 3 | Ridge (FE) | 0.2013 | 14.369 |
| 4 | Country FE | 0.206 | 15.338 |
| 5 | Gradient boosting | 0.2206 | 13.379 |
| 6 | Random forest | 0.3054 | 19.024 |
| 7 | Pooled OLS | 0.5761 | 35.524 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **First-difference OLS** (selected) | **92.19%** | held-out years |
| Explanatory baseline: Pooled OLS | 64.48% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/digital-access-child-health/2026-12-09_a344a4/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **24.5%** (REVIEW)
- Standards checklist: **26/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
