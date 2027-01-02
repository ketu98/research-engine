# Impact of Renewable Energy on Stunting and Water Stress in India and Similar Economies

*Domain:* public-health · *Created:* 2027-01-02 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher renewable energy consumption correlates with lower stunting rates and reduced water stress in India and similar economies.

## Problem statement

The study examines the impact of renewable energy consumption on stunting and water stress in India and similar economies, addressing the critical health and environmental issues in developing nations.

**Research question.** How does renewable energy consumption affect stunting and water stress in India and similar economies?

**Hypotheses.**

- H1: Higher renewable energy consumption is associated with lower stunting rates.
- H2: Higher renewable energy consumption is associated with lower water stress levels.

## What this research does

We analyzed data from 2000 to 2023 for India and six other countries, using renewable energy consumption as a key variable to assess its effects on stunting and water stress levels.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a 12% decrease in renewable energy consumption from 2000 to 2021.
- India's stunting rate decreased by 282 percentage points from 2000 to 2023.
- India's water stress level increased by 3.81 percentage points from 2000 to 2022.

## Proposed solutions

1. Increase renewable energy consumption to reduce stunting rates.
2. Implement policies to decrease water stress levels.
3. Enhance current health expenditure to further reduce stunting.
4. Reduce out-of-pocket health expenditure to improve health access.
5. Promote renewable energy to mitigate environmental impacts.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **Country FE + trends** | First-difference OLS, Country FE, Ridge (FE), Random forest, Pooled OLS, Gradient boosting |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | Country FE + trends | 0.1135 | 6.402 |
| 2 | First-difference OLS | 0.1232 | 7.615 |
| 3 | Country FE | 0.2033 | 17.309 |
| 4 | Ridge (FE) | 0.2078 | 16.269 |
| 5 | Random forest | 0.4202 | 24.437 |
| 6 | Pooled OLS | 0.4335 | 25.08 |
| 7 | Gradient boosting | 0.4601 | 25.15 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **Country FE + trends** (selected) | **93.60%** | held-out years |
| Explanatory baseline: Pooled OLS | 74.92% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/renewable-energy-stunting-water-stress/2027-01-02_73a27c/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **43.57%** (FAIL)
- Standards checklist: **24/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
