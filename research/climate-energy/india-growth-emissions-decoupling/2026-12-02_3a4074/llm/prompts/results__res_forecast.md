<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
PAPER TITLE: Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters

TASK: Write the narrative for this RESULTS subsection (2-3 paragraphs, 200-320 words). Report the numbers precisely, refer to every listed figure and table token at least once, and interpret statistical uncertainty honestly. Do not speculate about causes beyond the evidence. Subsection: Forecast and Target Gap.

FIGURE/TABLE TOKENS YOU MUST USE: {fig:fig_forecast}, {fig:fig_goal_gap}, {tab:tab_forecast}

FACTS (the only numbers you may use):
{
 "forecast": {
  "model": "ETS(A,Ad,N) on log values (damped additive trend), 95% prediction intervals",
  "backtest_holdout_years": [
   2021,
   2025
  ],
  "backtest_mape_pct": {
   "ets_damped": 10.24,
   "log_linear_trend": 8.67,
   "naive_drift": 6.31
  },
  "best_backtest": "naive_drift",
  "last_observed": {
   "year": 2025,
   "value": 3203.406
  },
  "horizon_end": {
   "year": 2035,
   "mean": 4304.13,
   "lo95": 3524.14,
   "hi95": 5256.74
  }
 },
 "goal_gap": {
  "goals": [
   {
    "description": "Updated first NDC (2022): reduce the emissions intensity of GDP by 45% by 2030 from the 2005 level",
    "unit": "kg CO2 per int-$ (PPP)",
    "base_year": 2005,
    "base_value": 0.315,
    "goal_year": 2030,
    "goal_value": 0.173,
    "last_year": 2022,
    "last_value": 0.269,
    "reduction_achieved_pct": 14.5,
    "historical_annual_change_pct": -0.92,
    "required_annual_change_pct": -5.37,
    "projected_goal_year": {
     "mean": 0.265,
     "lo95": 0.223,
     "hi95": 0.315
    },
    "projected_reduction_pct": 15.9,
    "on_track": false,
    "gdp_cagr_recent10_pct": 5.64,
    "target_in_goal_year_if_goal_met": 2814.0,
    "target_in_goal_year_projected": 4302.0,
    "target_last_year": 2821.4
   },
   {
    "description": "NDC 2031-2035 (April 2026): reduce the emissions intensity of GDP by 47% by 2035 from the 2005 level",
    "unit": "kg CO2 per int-$ (PPP)",
    "base_year": 2005,
    "base_value": 0.315,
    "goal_year": 2035,
    "goal_value": 0.167,
    "last_year": 2022,
    "last_value": 0.269,
    "reduction_achieved_pct": 14.5,
    "historical_annual_change_pct": -0.92,
    "required_annual_change_pct": -3.61,
    "projected_goal_year": {
     "mean": 0.264,
     "lo95": 0.206,
     "hi95": 0.338
    },
    "projected_reduction_pct": 16.1,
    "on_track": false,
    "gdp_cagr_recent10_pct": 5.64,
    "target_in_goal_year_if_goal_met": 3567.6,
    "target_in_goal_year_projected": 5646.2,
    "target_last_year": 2821.4
   }
  ],
  "official_benchmarks": [
   "India's BUR-4 (Dec 2024) and NDC 2031-35 report a 36% reduction in GHG emissions intensity of GDP between 2005 and 2020 (official GHG inventory, national-accounts GDP)."
  ]
 },
 "official_benchmarks": [
  "India's BUR-4 (Dec 2024) and NDC 2031-35 report a 36% reduction in GHG emissions intensity of GDP between 2005 and 2020 (official GHG inventory, national-accounts GDP)."
 ]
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

