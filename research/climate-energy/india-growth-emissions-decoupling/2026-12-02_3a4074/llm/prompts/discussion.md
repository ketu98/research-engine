<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
PAPER TITLE: Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters

TASK: Write the DISCUSSION AND POLICY SOLUTIONS section (5-6 paragraphs, 550-700 words). Interpret the findings against each hypothesis (supported / partly supported / not supported), compare with the literature using citations, explain measurement differences with official figures if FACTS lists official benchmarks, and then propose 4-5 concrete, evidence-linked solutions, each tied to a specific finding.

FACTS (the only numbers you may use):
{
 "title": "Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters",
 "question": "How far has India's economic growth decoupled from its fossil CO2 emissions since 1990, which drivers (population, affluence, energy intensity, carbon intensity of energy) explain the change, and is the current trajectory consistent with India's 2030 emissions-intensity target?\n",
 "hypotheses": [
  "H1: India shows relative (weak) but not absolute decoupling of CO2 from GDP.",
  "H2: Falling energy intensity of GDP is the main offsetting driver, while carbon intensity of energy has barely improved because of coal dependence.",
  "H3: On current trends India meets its 2030 intensity target, but absolute emissions keep rising, so the target alone does not bend the emissions curve."
 ],
 "focus_country": "India",
 "comparators": [
  "China",
  "United States",
  "United Kingdom",
  "Germany",
  "Brazil",
  "Indonesia"
 ],
 "target": {
  "label": "CO2 emissions",
  "unit": "Mt CO2"
 },
 "indicators": {
  "co2": {
   "label": "CO2 emissions",
   "unit": "Mt CO2"
  },
  "gdp": {
   "label": "GDP (PPP, constant int-$)",
   "unit": "int-$"
  },
  "population": {
   "label": "Population",
   "unit": "persons"
  },
  "energy": {
   "label": "Primary energy consumption",
   "unit": "TWh"
  },
  "coal_co2": {
   "label": "CO2 from coal",
   "unit": "Mt CO2"
  },
  "co2_per_capita": {
   "label": "CO2 per capita",
   "unit": "t CO2/person"
  },
  "renew_share": {
   "label": "Renewables share of primary energy",
   "unit": "%"
  },
  "coal_share": {
   "label": "Coal share of primary energy",
   "unit": "%"
  },
  "lowcarbon_elec": {
   "label": "Low-carbon share of electricity",
   "unit": "%"
  }
 },
 "data_sources": [
  "Our World in Data"
 ],
 "coverage": {
  "co2": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 252
  },
  "co2_per_capita": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 252
  },
  "coal_co2": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 252
  },
  "coal_share": {
   "countries": 7,
   "years": [
    1990,
    2024
   ],
   "obs": 245
  },
  "energy": {
   "countries": 7,
   "years": [
    1990,
    2024
   ],
   "obs": 245
  },
  "gdp": {
   "countries": 7,
   "years": [
    1990,
    2022
   ],
   "obs": 231
  },
  "lowcarbon_elec": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 251
  },
  "population": {
   "countries": 7,
   "years": [
    1990,
    2025
   ],
   "obs": 252
  },
  "renew_share": {
   "countries": 7,
   "years": [
    1990,
    2024
   ],
   "obs": 245
  }
 },
 "official_benchmarks": [
  "India's BUR-4 (Dec 2024) and NDC 2031-35 report a 36% reduction in GHG emissions intensity of GDP between 2005 and 2020 (official GHG inventory, national-accounts GDP)."
 ],
 "descriptive": {
  "focus": [
   {
    "indicator": "co2",
    "label": "CO2 emissions",
    "unit": "Mt CO2",
    "first_year": 1990,
    "first_value": 584.082,
    "last_year": 2025,
    "last_value": 3203.406,
    "change_pct": 448.5,
    "cagr_pct": 4.98,
    "mean": 1628.439,
    "sd": 828.518,
    "n": 36
   },
   {
    "indicator": "gdp",
    "label": "GDP (PPP, constant int-$)",
    "unit": "int-$",
    "first_year": 1990,
    "first_value": 1750993000000.0,
    "last_year": 2022,
    "last_value": 10476248645535.0,
    "change_pct": 498.3,
    "cagr_pct": 5.75,
    "mean": 4891528457878.0,
    "sd": 2764508926762.934,
    "n": 33
   },
   {
    "indicator": "population",
    "label": "Population",
    "unit": "persons",
    "first_year": 1990,
    "first_value": 864972221.0,
    "last_year": 2025,
    "last_value": 1463865527.0,
    "change_pct": 69.2,
    "cagr_pct": 1.51,
    "mean": 1186971260.222,
    "sd": 184665903.757,
    "n": 36
   },
   {
    "indicator": "energy",
    "label": "Primary energy consumption",
    "unit": "TWh",
    "first_year": 1990,
    "first_value": 2300.701,
    "last_year": 2024,
    "last_value": 11336.057,
    "change_pct": 392.7,
    "cagr_pct": 4.8,
    "mean": 5804.678,
    "sd": 2720.787,
    "n": 35
   },
   {
    "indicator": "coal_co2",
    "label": "CO2 from coal",
    "unit": "Mt CO2",
    "first_year": 1990,
    "first_value": 366.505,
    "last_year": 2025,
    "last_value": 2132.609,
    "change_pct": 481.9,
    "cagr_pct": 5.16,
    "mean": 1033.333,
    "sd": 558.927,
    "n": 36
   },
   {
    "indicator": "co2_per_capita",
    "label": "CO2 per capita",
    "unit": "t CO2/person",
    "first_year": 1990,
    "first_value": 0.675,
    "last_year": 2025,
    "last_value": 2.188,
    "change_pct": 224.1,
    "cagr_pct": 3.42,
    "mean": 1.301,
    "sd": 0.485,
    "n": 36
   },
   {
    "indicator": "renew_share",
    "label": "Renewables share of primary energy",
    "unit": "%",
    "first_year": 1990,
    "first_value": 8.068,
    "last_year": 2024,
    "last_value": 9.146,
    "change_pp": 1.08,
    "mean": 7.108,
    "sd": 1.103,
    "n": 35
   },
   {
    "indicator": "coal_share",
    "label": "Coal share of primary energy",
    "unit": "%",
    "first_year": 1990,
    "first_value": 55.76,
    "last_year": 2024,
    "last_value": 56.578,
    "change_pp": 0.82,
    "mean": 54.605,
    "sd": 1.843,
    "n": 35
   },
   {
    "indicator": "lowcarbon_elec",
    "label": "Low-carbon share of electricity",
    "unit": "%",
    "first_year": 1990,
    "first_value": 25.319,
    "last_year": 2025,
    "last_value": 26.653,
    "change_pp": 1.33,
    "mean": 19.576,
    "sd": 2.777,
    "n": 36
   }
  ],
  "latest_by_country": [
   {
    "iso3": "CHN",
    "country": "China",
    "co2": 12417.493,
    "co2_year": 2025,
    "gdp": 26966016991166.0,
    "population": 1416096093.0,
    "energy": 48987.102,
    "coal_co2": 8843.185,
    "co2_per_capita": 8.769,
    "renew_share": 17.472,
    "coal_share": 52.807,
    "lowcarbon_elec": 41.651
   },
   {
    "iso3": "USA",
    "country": "United States",
    "co2": 5035.562,
    "co2_year": 2025,
    "gdp": 19493170182843.0,
    "population": 347275809.0,
    "energy": 26528.611,
    "coal_co2": 756.769,
    "co2_per_capita": 14.5,
    "renew_share": 12.05,
    "coal_share": 8.333,
    "lowcarbon_elec": 43.002
   },
   {
    "iso3": "IND",
    "country": "India",
    "co2": 3203.406,
    "co2_year": 2025,
    "gdp": 10476248645535.0,
    "population": 1463865527.0,
    "energy": 11336.057,
    "coal_co2": 2132.609,
    "co2_per_capita": 2.188,
    "renew_share": 9.146,
    "coal_share": 56.578,
    "lowcarbon_elec": 26.653
   },
   {
    "iso3": "IDN",
    "country": "Indonesia",
    "co2": 821.803,
    "co2_year": 2025,
    "gdp": 3500093638879.0,
    "population": 285721230.0,
    "energy": 2984.731,
    "coal_co2": 462.812,
    "co2_per_capita": 2.876,
    "renew_share": 10.954,
    "coal_share": 43.848,
    "lowcarbon_elec": 18.09
   },
   {
    "iso3": "DEU",
    "country": "Germany",
    "co2": 573.466,
    "co2_year": 2025,
    "gdp": 3909612753939.0,
    "population": 84075075.0,
    "energy": 3195.441,
    "coal_co2": 160.174,
    "co2_per_capita": 6.821,
    "renew_share": 23.968,
    "coal_share": 13.88,
    "lowcarbon_elec": 59.092
   },
   {
    "iso3": "BRA",
    "country": "Brazil",
    "co2": 496.686,
    "co2_year": 2025,
    "gdp": 3187412907763.0,
    "population": 212812397.0,
    "energy": 3919.054,
    "coal_co2": 55.048,
    "co2_per_capita": 2.334,
    "renew_share": 49.616,
    "coal_share": 3.863,
    "lowcarbon_elec": 88.716
   },
   {
    "iso3": "GBR",
    "country": "United Kingdom",
    "co2": 319.884,
    "co2_year": 2025,
    "gdp": 2615230634906.0,
    "population": 69551334.0,
    "energy": 1936.96,
    "coal_co2": 5.279,
    "co2_per_capita": 4.599,
    "renew_share": 21.293,
    "coal_share": 2.45,
    "lowcarbon_elec": 64.418
   }
  ]
 },
 "trend": {
  "BRA": {
   "country": "Brazil",
   "slope_per_year": 8.776,
   "ci95": [
    7.045,
    10.507
   ],
   "p_value": 0.0,
   "r2": 0.864,
   "recent10_slope": 0.655,
   "years": [
    1990,
    2025
   ]
  },
  "CHN": {
   "country": "China",
   "slope_per_year": 323.043,
   "ci95": [
    296.684,
    349.402
   ],
   "p_value": 0.0,
   "r2": 0.962,
   "recent10_slope": 316.251,
   "years": [
    1990,
    2025
   ]
  },
  "DEU": {
   "country": "Germany",
   "slope_per_year": -10.957,
   "ci95": [
    -12.913,
    -9.001
   ],
   "p_value": 0.0,
   "r2": 0.91,
   "recent10_slope": -27.062,
   "years": [
    1990,
    2025
   ]
  },
  "GBR": {
   "country": "United Kingdom",
   "slope_per_year": -9.075,
   "ci95": [
    -10.732,
    -7.418
   ],
   "p_value": 0.0,
   "r2": 0.877,
   "recent10_slope": -10.383,
   "years": [
    1990,
    2025
   ]
  },
  "IDN": {
   "country": "Indonesia",
   "slope_per_year": 17.394,
   "ci95": [
    15.43,
    19.359
   ],
   "p_value": 0.0,
   "r2": 0.959,
   "recent10_slope": 30.31,
   "years": [
    1990,
    2025
   ]
  },
  "IND": {
   "country": "India",
   "slope_per_year": 76.987,
   "ci95": [
    68.085,
    85.888
   ],
   "p_value": 0.0,
   "r2": 0.958,
   "recent10_slope": 97.653,
   "years": [
    1990,
    2025
   ]
  },
  "USA": {
   "country": "United States",
   "slope_per_year": -15.417,
   "ci95": [
    -34.001,
    3.168
   ],
   "p_value": 0.104,
   "r2": 0.169,
   "recent10_slope": -37.905,
   "years": [
    1990,
    2025
   ]
  }
 },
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
 },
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

