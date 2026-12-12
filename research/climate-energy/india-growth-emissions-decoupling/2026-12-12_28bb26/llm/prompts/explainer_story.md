<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: India's Economic Growth and CO2 Emissions: Relative Decoupling, Coal Dependence, and Future Trajectories
Research question: How far has India's economic growth decoupled from its fossil CO2 emissions since 1990, which drivers (population, affluence, energy intensity, carbon intensity of energy) explain the change, and is the current trajectory consistent with India's 2030 emissions-intensity target?

Country: India
Measures: co2 = CO2 emissions (Mt CO2); gdp = GDP (PPP, constant int-$) (int-$); population = Population (persons); energy = Primary energy consumption (TWh); renew_share = Renewables share of primary energy (%); coal_share = Coal share of primary energy (%)

Verified findings (the ONLY numbers you may use):
- In India, CO2 emissions grew to about 5.5 times its starting level, from 584 million tonnes in 1990 to 3,203 million tonnes in 2025.
- Among 7 countries compared, India is the third-highest; China is highest (12,417 million tonnes) and the United Kingdom lowest (320 million tonnes).
- When GDP rose within a country, CO2 emissions tended to go up.
- For population, the study found no clear link once each country's own differences were taken into account.
- When primary energy consumption rose within a country, CO2 emissions tended to go up.
- When renewables share of primary energy rose within a country, CO2 emissions tended to go down.
- When coal share of primary energy rose within a country, CO2 emissions tended to go up.
- Official goal: Updated first NDC (2022): reduce the emissions intensity of GDP by 45% by 2030 from the 2005 level. Achieved by 2022: 14.5% cut; projected by 2030: 20.5% cut (not on track).
- Forecast for 2035: about 4,124 million tonnes (likely range 3,377 million tonnes to 5,035 million tonnes).

Policy ideas from the paper:
- Increase the share of low-carbon energy sources to reduce the carbon intensity of energy, thereby decoupling emissions from economic growth.
- Implement policies to improve energy efficiency and reduce the energy intensity of GDP, which has shown a significant improvement in recent years.
- Enhance the enforcement of existing emission reduction targets and introduce new measures to ensure that the 2030 and 2035 targets are met.
- Promote the use of renewable energy to decrease reliance on coal, which has contributed significantly to the increase in CO2 emissions.
- Strengthen international cooperation and technology transfer to support India's transition to a low-carbon economy.

Return JSON with exactly these keys:
{"plain_title": "max 8 words, a plain title",
 "measure_name": "2-4 everyday lowercase words for the main measure, e.g. water stress",
 "question": "the research question in plain words, max 20 words",
 "hook": ["2 short sentences that make a viewer care, ending with the question the study asks"],
 "why": {"say": ["2-3 sentences on why this matters to ordinary people"], "points": ["2-3 on-screen phrases, max 6 words each"]},
 "problem": ["2 sentences stating the problem in everyday terms"],
 "meaning": {"say": ["2-3 sentences on what the findings mean together"], "points": ["2-3 phrases, max 6 words"]},
 "glossary": {"<measure id>": "one plain sentence saying what the measure means, with an everyday comparison"},
 "solutions": [{"short": "max 7 words", "because": "the finding it answers, max 12 words", "say": "one sentence on what to do"}  (3 or 4 items, based on the policy ideas and findings)],
 "takeaway": "one sentence: the single thing to remember"}
Rules: do not invent numbers or facts; only use numbers from the verified findings; never claim a cause that the findings do not state; keep every sentence under 25 words.
