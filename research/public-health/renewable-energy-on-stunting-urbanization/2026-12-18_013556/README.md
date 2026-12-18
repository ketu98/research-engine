# Impact of Renewable Energy on Stunting and Urbanization in India and Similar Economies

*Domain:* public-health · *Created:* 2026-12-18 · *Status:* complete · *Writer model:* ollama (qwen2.5:7b)

> **In one line:** Higher health expenditure significantly reduces stunting rates, while renewable energy's impact is minimal.

## Problem statement

The study examines the impact of renewable energy consumption on stunting and urbanization in India and similar economies, addressing the critical health and development issues in these regions.

**Research question.** How does renewable energy consumption affect stunting and urbanization in India and similar economies?

**Hypotheses.**

- H1: Higher renewable energy consumption is associated with lower stunting rates.
- H2: Higher renewable energy consumption is associated with increased urbanization.

## What this research does

The research utilized World Bank WDI data from 2000 to 2023, employing panel regression and machine learning models to analyze the relationship between renewable energy consumption and stunting rates, as well as urbanization trends.

1. Downloads the data automatically (see `data/sources.json` for URLs and licences).
2. Builds a country-year panel and computes descriptive statistics and trends.
3. Measures decoupling and decomposes drivers (when applicable).
4. Runs model competitions for explanation and forecasting, selects the best by cross-validation.
5. Compares projections with official targets (when applicable).
6. Writes the paper, then checks similarity, standards compliance, numbers and links.

## Key findings

- India experienced a significant decrease in stunting rates by 12.081% per year, correlating with a 12.0% decrease in renewable energy consumption.
- Higher current health expenditure is associated with lower stunting rates, with a 1% increase in health expenditure linked to a 0.1285% reduction in stunting.
- Urbanization rates increased by 5.963% per year in South Africa, while renewable energy consumption decreased by 1.7% per year, indicating a negative correlation.
- The Pearson correlation between renewable energy consumption and stunting rates was 0.022, suggesting a minimal direct relationship.
- The best-performing model was the first-difference OLS, achieving an accuracy of 89.33% in predicting stunting rates.

## Proposed solutions

1. Increase health expenditure to reduce stunting rates, as higher spending is linked to lower stunting.
2. Implement policies to boost renewable energy consumption, despite its minimal direct impact on stunting.
3. Promote urbanization strategies that do not rely heavily on renewable energy consumption, given the negative correlation observed.
4. Focus on other factors, such as forest area and land use, which showed positive correlations with stunting rates.
5. Enhance the accuracy of stunting rate predictions through advanced machine learning models, particularly gradient boosting.

## Models and algorithms

| Task | Selected | Also tried |
|---|---|---|
| Explanatory model | **First-difference OLS** | Gradient boosting, Random forest, Country FE + trends, Ridge (FE), Country FE, Pooled OLS |
| Inference | Two-way fixed effects (country-clustered SE) | — |
| Paper writing (LLM) | ollama (qwen2.5:7b) | — |

<details><summary>Explanatory-model leaderboard (blocked time-series CV)</summary>

| Rank | Model | RMSE (log) | MAPE % |
|---|---|---|---|
| 1 | First-difference OLS | 0.1796 | 10.674 |
| 2 | Gradient boosting | 0.198 | 16.395 |
| 3 | Random forest | 0.2476 | 23.203 |
| 4 | Country FE + trends | 0.2726 | 18.885 |
| 5 | Ridge (FE) | 0.4253 | 44.718 |
| 6 | Country FE | 0.4294 | 45.97 |
| 7 | Pooled OLS | 1.0334 | 128.346 |

</details>

## Accuracy

_Accuracy = 100% minus the mean absolute percentage error (MAPE) on held-out years in cross-validation._

| Model | Accuracy | Notes |
|---|---|---|
| Explanatory: **First-difference OLS** (selected) | **89.33%** | held-out years |
| Explanatory baseline: Pooled OLS | -28.35% | |
| Previous study | — | first study of this topic; compared with baselines instead |

All scores: [`analysis/model_selection.json`](analysis/model_selection.json).

## Outputs

- `paper/paper.pdf`: the paper (PDF)
- `paper/paper.docx`: editable Word version
- [Plain-language explainer video](../../../../explainers/public-health/renewable-energy-on-stunting-urbanization/2026-12-18_013556/README.md): a narrated video for non-specialists, with captions
- `paper/main.tex` + `paper/overleaf_upload.zip`: LaTeX source (upload the zip to Overleaf)
- `figures/`: all figures (PNG 300 dpi + vector PDF)
- `analysis/results.json`, `analysis/tables/`: every number
- `data/raw/`, `data/processed/panel.csv`, `data/sources.json`: data and provenance
- `literature/`: references (BibTeX) and abstracts corpus
- `quality/similarity_report.md`, `quality/compliance_report.md`: checks
- `notebook/reproduce.ipynb`: Jupyter notebook that reproduces every number and figure

## Quality

- Similarity index: **36.2%** (FAIL)
- Standards checklist: **26/29** passed, 5 pages

## Figures

![fig_target_trends](figures/fig_target_trends.png)
![fig_correlation](figures/fig_correlation.png)
