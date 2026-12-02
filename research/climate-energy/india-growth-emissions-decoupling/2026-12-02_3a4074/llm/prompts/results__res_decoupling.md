<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
PAPER TITLE: Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters

TASK: Write the narrative for this RESULTS subsection (2-3 paragraphs, 200-320 words). Report the numbers precisely, refer to every listed figure and table token at least once, and interpret statistical uncertainty honestly. Do not speculate about causes beyond the evidence. Subsection: Degree of Decoupling.

FIGURE/TABLE TOKENS YOU MUST USE: {fig:fig_indexed_growth}, {fig:fig_decoupling}

FACTS (the only numbers you may use):
{
 "decoupling": {
  "method": "Tapio (2005) elasticity e = %Δtarget / %ΔGDP over 5-year periods and the whole window",
  "rows": [
   {
    "country": "Brazil",
    "period": "1990-2022",
    "gdp_change_pct": 168.87,
    "target_change_pct": 119.82,
    "elasticity": 0.71,
    "tapio_class": "weak decoupling"
   },
   {
    "country": "China",
    "period": "1990-2022",
    "gdp_change_pct": 696.6,
    "target_change_pct": 370.0,
    "elasticity": 0.531,
    "tapio_class": "weak decoupling"
   },
   {
    "country": "Germany",
    "period": "1990-2022",
    "gdp_change_pct": 93.97,
    "target_change_pct": -36.48,
    "elasticity": -0.388,
    "tapio_class": "strong decoupling"
   },
   {
    "country": "United Kingdom",
    "period": "1990-2022",
    "gdp_change_pct": 73.69,
    "target_change_pct": -48.43,
    "elasticity": -0.657,
    "tapio_class": "strong decoupling"
   },
   {
    "country": "Indonesia",
    "period": "1990-2022",
    "gdp_change_pct": 387.11,
    "target_change_pct": 377.67,
    "elasticity": 0.976,
    "tapio_class": "expansive coupling"
   },
   {
    "country": "India",
    "period": "1990-1995",
    "gdp_change_pct": 25.05,
    "target_change_pct": 31.25,
    "elasticity": 1.248,
    "tapio_class": "expansive negative decoupling"
   },
   {
    "country": "India",
    "period": "1995-2000",
    "gdp_change_pct": 28.09,
    "target_change_pct": 25.2,
    "elasticity": 0.897,
    "tapio_class": "expansive coupling"
   },
   {
    "country": "India",
    "period": "2000-2005",
    "gdp_change_pct": 33.81,
    "target_change_pct": 23.11,
    "elasticity": 0.683,
    "tapio_class": "weak decoupling"
   },
   {
    "country": "India",
    "period": "2005-2010",
    "gdp_change_pct": 42.87,
    "target_change_pct": 42.11,
    "elasticity": 0.982,
    "tapio_class": "expansive coupling"
   },
   {
    "country": "India",
    "period": "2010-2015",
    "gdp_change_pct": 37.87,
    "target_change_pct": 32.8,
    "elasticity": 0.866,
    "tapio_class": "expansive coupling"
   },
   {
    "country": "India",
    "period": "2015-2020",
    "gdp_change_pct": 21.02,
    "target_change_pct": 8.47,
    "elasticity": 0.403,
    "tapio_class": "weak decoupling"
   },
   {
    "country": "India",
    "period": "2020-2022",
    "gdp_change_pct": 17.11,
    "target_change_pct": 16.64,
    "elasticity": 0.972,
    "tapio_class": "expansive coupling"
   },
   {
    "country": "India",
    "period": "1990-2022",
    "gdp_change_pct": 498.3,
    "target_change_pct": 383.05,
    "elasticity": 0.769,
    "tapio_class": "weak decoupling"
   },
   {
    "country": "United States",
    "period": "1990-2022",
    "gdp_change_pct": 110.73,
    "target_change_pct": -1.25,
    "elasticity": -0.011,
    "tapio_class": "strong decoupling"
   }
  ]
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

