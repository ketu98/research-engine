# Standards compliance report (IEEE)

**Score: 24/32 checks passed** · 4 fail · 4 warning · 8 pages · 3915 words

| Check | Status | Detail |
|---|---|---|
| Title is concise (≤ 14 words, no question mark) | ✅ PASS | 11 words |
| Abstract length (150-250 words) | ❌ FAIL | 305 words |
| Abstract has no citations / figure references | ✅ PASS | checked |
| Abstract is a single paragraph | ⚠️ WARN | checked |
| Keywords / Index Terms (3-10) | ✅ PASS | 4 keywords |
| Section present: introduction | ✅ PASS | Introduction, Related Work, Data and Methods, Results, Discussion and Policy Solutions, Limitations and Future Work, Conclusion |
| Section present: method | ✅ PASS | Introduction, Related Work, Data and Methods, Results, Discussion and Policy Solutions, Limitations and Future Work, Conclusion |
| Section present: result | ✅ PASS | Introduction, Related Work, Data and Methods, Results, Discussion and Policy Solutions, Limitations and Future Work, Conclusion |
| Section present: discussion | ✅ PASS | Introduction, Related Work, Data and Methods, Results, Discussion and Policy Solutions, Limitations and Future Work, Conclusion |
| Section present: conclusion | ✅ PASS | Introduction, Related Work, Data and Methods, Results, Discussion and Policy Solutions, Limitations and Future Work, Conclusion |
| Figure fig_target_trends placed, captioned and cited | ❌ FAIL | NOT referenced in text |
| Figure fig_correlation placed, captioned and cited | ✅ PASS | referenced in text |
| Figure fig_model_competition placed, captioned and cited | ✅ PASS | referenced in text |
| Figure fig_forecast placed, captioned and cited | ✅ PASS | referenced in text |
| Table tab_data cited in text | ✅ PASS | checked |
| Table tab_descriptive cited in text | ❌ FAIL | checked |
| Table tab_regression cited in text | ✅ PASS | checked |
| Table tab_models cited in text | ❌ FAIL | checked |
| Table tab_accuracy cited in text | ✅ PASS | checked |
| Table tab_forecast cited in text | ✅ PASS | checked |
| Every citation resolves to a reference | ✅ PASS | 7 cited |
| Number of references (≥ 15) | ⚠️ WARN | 7 cited |
| Recent literature (≥ 30% from last 5 years) | ⚠️ WARN | 1/7 from 2021 or later |
| Figures at ≥ 300 dpi with vector (PDF) versions | ✅ PASS | PNG 300 dpi + PDF vector |
| Page count (≤ 14) | ✅ PASS | 8 pages — IEEE journal layout (Transactions / Access articles typically 10-14 pages) |
| Every reference has a DOI or URL hyperlink | ✅ PASS | 7/7 linked |
| In-text citations are clickable (PDF and Word) | ✅ PASS | PDF hyperref links: on; Word hyperlinks: 24 |
| Reference links resolve | ✅ PASS | all links resolve |
| Data availability statement | ✅ PASS | present |
| Disclosure of AI-generated content (IEEE policy) | ✅ PASS | in Acknowledgment |
| Discussion evaluates each hypothesis | ⚠️ WARN | mentions [] |
| Numeric fact-check: all numbers in prose trace to computed results | ✅ PASS | all numbers verified |

## Sentences removed before publishing (numbers not supported by the analysis or the cited source)

- `3166`: Let's break down the information and analyze it in a structured way:

The dataset includes the following fields for each country:
`iso3`: ISO 3166-1 alpha-3 country code
`country`: Full country name
`debt`: Debt level as a percentage of GDP
`debt_year`: Year when the debt level was recorded
`growth`: Annual growth rate
`inflation`: Annual inflation rate

The trend analysis provides the following fields for each country:
`country`: Full country name
`slope_per_year`: Slope of the linear regression line per year
`ci95`: 95% confidence interval for the slope
`p_value`: P-value for the significance of the slope
`r2`: Coefficient of determination (R²)
`recent10_slope`: Slope of the linear regression line for the last 10 years
`years`: Years covered in the analysis

1.
- `84.3`: Here's a summary and some insights based on the data:
Debt: The debt levels vary significantly among countries, ranging from 0.5% (LIE) to 84.3% (VEN).
- `3166`: Variables:
`iso3`: ISO 3166-1 alpha-3 country code.
`country`: Full name of the country.
`debt`: Debt level as a percentage of GDP.
`debt_year`: Year when the debt level was recorded.
`growth`: Annual growth rate.
`inflation`: Annual inflation rate.

## Reference links

| Reference | Link | Status |
|---|---|---|
| blanchard2019public | https://doi.org/10.1257/aer.109.4.1197 | ok |
| woo2010public | https://doi.org/10.5089/9781455201853.001 | ok |
| forslund2011determinants | https://doi.org/10.1016/j.rdf.2011.09.004 | ok |
| garca2004risk | https://doi.org/10.3386/w10336 | ok |
| reis2022debt | https://doi.org/10.1257/jep.36.4.103 | ok |
| hostland2005assessing | https://doi.org/10.5089/9781451862454.001 | ok |
| akyz2007debt | https://doi.org/10.18356/189f9219-en | ok |

> Automated checks cover structure, formatting and internal consistency. Acceptance also depends on novelty, peer review and the target venue's scope; have a domain expert review before submission.
