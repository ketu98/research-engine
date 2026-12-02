<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
PAPER TITLE: Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters

TASK: Write the narrative for this RESULTS subsection (2-3 paragraphs, 200-320 words). Report the numbers precisely, refer to every listed figure and table token at least once, and interpret statistical uncertainty honestly. Do not speculate about causes beyond the evidence. Subsection: Correlates and Panel Estimates.

FIGURE/TABLE TOKENS YOU MUST USE: {fig:fig_correlation}, {tab:tab_regression}

FACTS (the only numbers you may use):
{
 "correlation": {
  "method": "Pearson correlation of annual log-growth rates (first differences for % shares)",
  "pooled": {
   "co2": {
    "co2": 1.0,
    "gdp": 0.662,
    "population": 0.34,
    "energy": 0.859,
    "renew_share": -0.524,
    "coal_share": 0.512
   },
   "gdp": {
    "co2": 0.662,
    "gdp": 1.0,
    "population": 0.26,
    "energy": 0.666,
    "renew_share": -0.319,
    "coal_share": 0.112
   },
   "population": {
    "co2": 0.34,
    "gdp": 0.26,
    "population": 1.0,
    "energy": 0.34,
    "renew_share": -0.26,
    "coal_share": 0.183
   },
   "energy": {
    "co2": 0.859,
    "gdp": 0.666,
    "population": 0.34,
    "energy": 1.0,
    "renew_share": -0.381,
    "coal_share": 0.429
   },
   "renew_share": {
    "co2": -0.524,
    "gdp": -0.319,
    "population": -0.26,
    "energy": -0.381,
    "renew_share": 1.0,
    "coal_share": -0.242
   },
   "coal_share": {
    "co2": 0.512,
    "gdp": 0.112,
    "population": 0.183,
    "energy": 0.429,
    "renew_share": -0.242,
    "coal_share": 1.0
   }
  },
  "focus_with_target": {
   "gdp": 0.755,
   "population": 0.09,
   "energy": 0.821,
   "renew_share": -0.289,
   "coal_share": 0.276
  },
  "pooled_with_target": {
   "gdp": 0.662,
   "population": 0.34,
   "energy": 0.859,
   "renew_share": -0.524,
   "coal_share": 0.512
  },
  "n_obs": 245
 },
 "panel_regression": {
  "model": "two-way fixed effects OLS: log co2 on drivers, country and year effects; standard errors clustered by country",
  "dependent": "log co2",
  "coefficients": [
   {
    "term": "log GDP (PPP, constant int-$)",
    "id": "gdp",
    "coef": 0.347,
    "se": 0.073,
    "p_value": 0.0,
    "ci95": [
     0.204,
     0.491
    ]
   },
   {
    "term": "log Population",
    "id": "population",
    "coef": -0.103,
    "se": 0.189,
    "p_value": 0.585,
    "ci95": [
     -0.473,
     0.267
    ]
   },
   {
    "term": "log Primary energy consumption",
    "id": "energy",
    "coef": 0.756,
    "se": 0.052,
    "p_value": 0.0,
    "ci95": [
     0.655,
     0.857
    ]
   },
   {
    "term": "Renewables share of primary energy (pp)",
    "id": "renew_share",
    "coef": -0.015,
    "se": 0.003,
    "p_value": 0.0,
    "ci95": [
     -0.021,
     -0.01
    ]
   },
   {
    "term": "Coal share of primary energy (pp)",
    "id": "coal_share",
    "coef": 0.006,
    "se": 0.001,
    "p_value": 0.0,
    "ci95": [
     0.004,
     0.007
    ]
   }
  ],
  "n_obs": 231,
  "n_countries": 7,
  "years": [
   1990,
   2022
  ],
  "r2_within": 0.992,
  "r2_overall": 1.0,
  "note": "Few clusters: treat p-values as indicative."
 }
}

REFERENCES (cite as [@key]):
- friedlingstein2023gcb: Global Carbon Budget 2023 (2023)
- owid2024co2: CO2 and Greenhouse Gas Emissions (2023)
- ei2025review: Statistical Review of World Energy (2025)
- kaya1997: Environment, Energy, and Economy: Strategies for Sustainability (1997)
- ang2005lmdi: The LMDI approach to decomposition analysis: a practical guide (2005)
- tapio2005: Towards a theory of decoupling: degrees of decoupling in the EU and the case of road traffic in Finland between 1970 and 2001 (2005)
- haberl2020decoupling: A systematic review of the evidence on decoupling of GDP, resource use and GHG emissions, part II: synthesizing the insights (2020)
- hubacek2021decoupling: Evidence of decoupling consumption-based CO2 emissions from economic growth (2021)
- raupach2007drivers: Global and regional drivers of accelerating CO2 emissions (2007)
- lequere2019drivers: Drivers of declining CO2 emissions in 18 developed economies (2019)
- peters2017indicators: Key indicators to track current progress and future ambition of the Paris Agreement (2017)
- ipcc2022wg3: Climate Change 2022: Mitigation of Climate Change. Contribution of Working Group III to the Sixth Assessment Report of the Intergovernmental Panel on Climate Change (2022)
- indiandc2022: India's Updated First Nationally Determined Contribution Under Paris Agreement (2021--2030) (2022)
- indiandc2026: India's Nationally Determined Contribution (2031--2035) (2026)
- indiabur4: India: Fourth Biennial Update Report to the United Nations Framework Convention on Climate Change (2024)
- hyndman2021fpp3: Forecasting: Principles and Practice (2021)
- maddison2023: Maddison Project Database 2023 (2023)

