<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
PAPER TITLE: Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters

TASK: Write the INTRODUCTION (4-5 paragraphs, 450-600 words). Motivate why the problem is urgent, state the research gap, state the research question and hypotheses, and end with a paragraph listing the paper's contributions in prose. Cite 6-10 references.

FACTS (the only numbers you may use):
{
 "question": "How far has India's economic growth decoupled from its fossil CO2 emissions since 1990, which drivers (population, affluence, energy intensity, carbon intensity of energy) explain the change, and is the current trajectory consistent with India's 2030 emissions-intensity target?\n",
 "hypotheses": [
  "H1: India shows relative (weak) but not absolute decoupling of CO2 from GDP.",
  "H2: Falling energy intensity of GDP is the main offsetting driver, while carbon intensity of energy has barely improved because of coal dependence.",
  "H3: On current trends India meets its 2030 intensity target, but absolute emissions keep rising, so the target alone does not bend the emissions curve."
 ],
 "headline_results": {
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
  "kaya_lmdi": {
   "method": "Additive LMDI-I decomposition of the Kaya identity C = P·(G/P)·(E/G)·(C/E) (Ang, 2005)",
   "factors": {
    "population": "Population",
    "affluence": "Affluence (GDP per capita)",
    "energy_intensity": "Energy intensity of GDP",
    "carbon_intensity": "Carbon intensity of energy"
   },
   "by_country": [
    {
     "iso3": "BRA",
     "country": "Brazil",
     "start": 1990,
     "end": 2022,
     "target_start": 218.66,
     "target_end": 480.65,
     "total_change": 261.99,
     "population": 114.31,
     "affluence": 214.68,
     "energy_intensity": -39.51,
     "carbon_intensity": -27.49,
     "residual": -0.0
    },
    {
     "iso3": "CHN",
     "country": "China",
     "start": 1990,
     "end": 2022,
     "target_start": 2488.3,
     "target_end": 11695.01,
     "total_change": 9206.71,
     "population": 1257.81,
     "affluence": 11087.84,
     "energy_intensity": -2088.28,
     "carbon_intensity": -1050.65,
     "residual": -0.0
    },
    {
     "iso3": "DEU",
     "country": "Germany",
     "start": 1990,
     "end": 2022,
     "target_start": 1054.8,
     "target_end": 670.02,
     "total_change": -384.78,
     "population": 45.34,
     "affluence": 516.44,
     "energy_intensity": -725.74,
     "carbon_intensity": -220.81,
     "residual": 0.0
    },
    {
     "iso3": "GBR",
     "country": "United Kingdom",
     "start": 1990,
     "end": 2022,
     "target_start": 601.95,
     "target_end": 310.4,
     "total_change": -291.55,
     "population": 76.0,
     "affluence": 167.03,
     "energy_intensity": -340.55,
     "carbon_intensity": -194.03,
     "residual": 0.0
    },
    {
     "iso3": "IDN",
     "country": "Indonesia",
     "start": 1990,
     "end": 2022,
     "target_start": 157.38,
     "target_end": 751.75,
     "total_change": 594.38,
     "population": 159.03,
     "affluence": 442.79,
     "energy_intensity": -23.36,
     "carbon_intensity": 15.92,
     "residual": 0.0
    },
    {
     "iso3": "IND",
     "country": "India",
     "start": 1990,
     "end": 2022,
     "target_start": 584.08,
     "target_end": 2821.41,
     "total_change": 2237.33,
     "population": 709.61,
     "affluence": 1831.68,
     "energy_intensity": -445.53,
     "carbon_intensity": 141.56,
     "residual": -0.0
    },
    {
     "iso3": "USA",
     "country": "United States",
     "start": 1990,
     "end": 2022,
     "target_start": 5129.97,
     "target_end": 5065.99,
     "total_change": -63.99,
     "population": 1522.15,
     "affluence": 2277.83,
     "energy_intensity": -2988.09,
     "carbon_intensity": -875.88,
     "residual": 0.0
    }
   ],
   "focus_periods": [
    {
     "period": "1990-1995",
     "population": 70.18,
     "affluence": 79.85,
     "energy_intensity": 19.82,
     "carbon_intensity": 12.71,
     "total_change": 182.54
    },
    {
     "period": "1995-2000",
     "population": 83.22,
     "affluence": 129.55,
     "energy_intensity": -15.98,
     "carbon_intensity": -3.61,
     "total_change": 193.19
    },
    {
     "period": "2000-2005",
     "population": 93.36,
     "affluence": 217.35,
     "energy_intensity": -83.78,
     "carbon_intensity": -5.15,
     "total_change": 221.78
    },
    {
     "period": "2005-2010",
     "population": 104.91,
     "affluence": 400.22,
     "energy_intensity": -74.2,
     "carbon_intensity": 66.7,
     "total_change": 497.63
    },
    {
     "period": "2010-2015",
     "population": 127.72,
     "affluence": 495.77,
     "energy_intensity": -169.79,
     "carbon_intensity": 97.12,
     "total_change": 550.82
    },
    {
     "period": "2015-2020",
     "population": 126.96,
     "affluence": 316.3,
     "energy_intensity": -192.46,
     "carbon_intensity": -61.87,
     "total_change": 188.94
    },
    {
     "period": "2020-2022",
     "population": 42.18,
     "affluence": 370.95,
     "energy_intensity": -61.02,
     "carbon_intensity": 50.33,
     "total_change": 402.43
    }
   ],
   "focus_end_year": 2022
  },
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
  }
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

