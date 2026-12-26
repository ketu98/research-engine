<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Impact of Renewable Energy on Urbanization and Stunting in India and Similar Economies
Research question: How does the adoption of renewable energy affect urbanization and stunting rates in India and similar economies?
Country: India
Measures: renewable_energy = Renewable energy consumption (% of total final energy consumption); urban_population = Urban population (% of total population); stunting = Prevalence of stunting (% of children under 5)

Verified findings (the ONLY numbers you may use):
- For renewable energy consumption, the study found no clear link once each country's own differences were taken into account.

Policy ideas from the paper:
- Increase investment in renewable energy to support urbanization and improve health outcomes in India.
- Implement policies that promote renewable energy consumption to reduce stunting rates among children under 5.
- Develop targeted interventions based on the accuracy of predictive models to enhance urban planning and public health.
- Monitor and adjust urban development strategies to ensure sustainable growth and address health disparities.
- Invest in health infrastructure and services to support the growing urban population in line with renewable energy advancements.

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
