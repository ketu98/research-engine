<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
Rewrite each paragraph below in fresh wording so that it does not repeat the phrasing of other
papers, keeping it formal, precise and of similar length. You MUST keep, character for character: every $...$ math
segment, every [@key] citation, every {tab:...} or {fig:...} token, every number and every model name.
Return ONLY a JSON array of strings with exactly 5 elements, in the same order.

[
 "The study assembles an annual country panel for India and 6 comparator economies (Bulgaria, China, Pakistan, Russian Federation, South Africa, Brazil) covering 2000--2023. The outcome variable is prevalence of stunting, height for age (% of children under 5). All series were retrieved programmatically from World Bank WDI; {tab:tab_data} lists each series, its unit, coverage and source. Raw downloads, the processed panel and the provenance log are archived with the paper for reproducibility.",
 "Long-run trends are estimated by ordinary least squares of each country's outcome on calendar year, with heteroskedasticity- and autocorrelation-consistent (HAC) standard errors. Because levels of trending series are spuriously correlated, associations between variables are measured on annual growth rates, $\\Delta \\ln x_{t}$, or on first differences for percentage shares.",
 "Associations between the outcome and its proximate drivers are estimated with a two-way fixed-effects model on 154 country-year observations (2000--2021):",
 "where $\\alpha_{i}$ and $\\tau_{t}$ are country and year effects, continuous drivers enter in logarithms (coefficients are elasticities) and percentage shares enter in levels. Standard errors are clustered by country; with few clusters, inference is treated as indicative.",
 "Because no single specification is correct a priori, 7 explanatory models were compared: pooled OLS, country fixed effects, country fixed effects with country-specific trends, first-difference OLS, ridge regression, random forest and gradient boosting. Each was evaluated with blocked time-series cross-validation (3 folds of 4 years: training on earlier years, testing on the following block) by the root-mean-square error of the log outcome, and driver importance was measured by permutation importance. The two-way fixed-effects model is retained for inference on elasticities."
]
