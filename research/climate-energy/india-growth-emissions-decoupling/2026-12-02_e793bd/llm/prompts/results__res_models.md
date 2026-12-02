<!-- SYSTEM -->
You are an experienced academic author writing for an IEEE Transactions / Springer Nature journal. Write precise, formal, third-person scientific prose. Absolute rules: (1) use ONLY numbers that appear in the FACTS block, rounded sensibly; never invent statistics, studies, dates or quotations; (2) cite only keys from the REFERENCES block, written as [@key] or [@key1; @key2], and never cite anything else; (3) refer to figures and tables only with the given tokens such as {fig:fig_kaya_lmdi} or {tab:tab_regression}; (4) output plain paragraphs separated by blank lines, with no headings, bullet points, markdown or bold text; (5) write in your own words; do not copy sentences from the reference abstracts.

<!-- PROMPT -->
PAPER TITLE: Is India Decoupling Economic Growth from CO2 Emissions? A Kaya-LMDI and Forecasting Analysis Against Major Emitters

TASK: Write the narrative for this RESULTS subsection (2-3 paragraphs, 200-320 words). Report the numbers precisely, refer to every listed figure and table token at least once, and interpret statistical uncertainty honestly. Do not speculate about causes beyond the evidence. Subsection: Model Competition.

FIGURE/TABLE TOKENS YOU MUST USE: {fig:fig_model_competition}, {tab:tab_models}

FACTS (the only numbers you may use):
{"forecast":{"model":"ensemble_top3","model_family":"ensemble (theta, damped_ets_AAdN, log_linear_trend)","selection":"mean MAPE over rolling-origin folds","cv":{"horizon":5,"folds":6,"scheme":"expanding window, rolling origin"},"pi_method":"split-conformal (95th percentile of absolute rolling-origin CV errors of the ensemble members)","leaderboard":[{"model":"ensemble_top3","family":"ensemble (theta, damped_ets_AAdN, log_linear_trend)","folds":6,"mape":5.254,"rmse":173.263,"mase":1.624,"rank":1},{"model":"theta","family":"Theta method","folds":6,"mape":5.546,"rmse":174.478,"mase":1.784,"rank":2},{"model":"damped_ets_AAdN","family":"exponential smoothing","folds":6,"mape":6.722,"rmse":217.354,"mase":2.132,"rank":3},{"model":"log_linear_trend","family":"regression","folds":6,"mape":8.491,"rmse":259.773,"mase":2.675,"rank":4},{"model":"holt_ets_AAN","family":"exponential smoothing","folds":6,"mape":8.508,"rmse":265.626,"mase":2.651,"rank":5},{"model":"naive_drift","family":"benchmark","folds":6,"mape":8.523,"rmse":265.992,"mase":2.655,"rank":6},{"model":"ridge_autoregression","family":"machine learning","folds":6,"mape":8.595,"rmse":268.126,"mase":2.68,"rank":7},{"model":"auto_arima","family":"ARIMA","folds":6,"mape":10.027,"rmse":312.729,"mase":3.195,"rank":8},{"model":"gradient_boosting_autoregression","family":"machine learning","folds":6,"mape":13.111,"rmse":417.87,"mase":4.251,"rank":9}],"best_cv_mape_pct":5.254,"candidates_tried":9,"arima_order":[1,1,0],"last_observed":{"year":2025,"value":3203.406},"horizon_end":{"year":2035,"mean":4662.59,"lo95":3768.3,"hi95":5769.11}},"regression_models":{"leaderboard":[{"model":"first_difference_ols","family":"linear","folds":3,"rmse_log":0.0267,"mape":1.812,"rank":1},{"model":"country_fe_with_trends","family":"linear","folds":3,"rmse_log":0.0434,"mape":3.496,"rank":2},{"model":"country_fixed_effects","family":"linear","folds":3,"rmse_log":0.0549,"mape":4.214,"rank":3},{"model":"ridge_fe","family":"regularised linear","folds":3,"rmse_log":0.0566,"mape":4.628,"rank":4},{"model":"pooled_ols","family":"linear","folds":3,"rmse_log":0.0818,"mape":6.307,"rank":5},{"model":"gradient_boosting","family":"machine learning","folds":3,"rmse_log":0.0947,"mape":7.471,"rank":6},{"model":"random_forest","family":"machine learning","folds":3,"rmse_log":0.1496,"mape":12.603,"rank":7}],"best":"first_difference_ols","selection_metric":"RMSE of log outcome, blocked time-series CV","cv":{"folds":3,"block_years":4,"scheme":"train on earlier years, test on next block"},"importance_model":"country_fe_with_trends","permutation_importance":[{"driver":"energy","importance":1.048},{"driver":"gdp","importance":0.2225},{"driver":"population","importance":0.1357},{"driver":"coal_share","importance":0.04912},{"driver":"renew_share","importance":0.02379}]}}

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

