<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Impact of Renewable Energy on Economic Growth and Stunting in India and Similar Economies
Research question: How does renewable energy affect economic growth and stunting in India and similar economies?
Country: India
Measures: gdp_growth = GDP growth (annual %) (%); renewable_energy = Renewable energy consumption (% of total final energy consumption); stunting_rate = Prevalence of stunting (% of children under 5)

Verified findings (the ONLY numbers you may use):
- In India, GDP growth (annual %) rose by 3.4 percentage points, from 3.8% in 2000 to 7.2% in 2023.
- Among 7 countries compared, India is the highest; India is highest (7.2%) and Thailand lowest (2.2%).
- When renewable energy consumption rose within a country, GDP growth (annual %) tended to go down.

Policy ideas from the paper:
- Increase investment in renewable energy infrastructure to potentially boost economic growth
- Implement policies to reduce stunting rates by increasing access to renewable energy
- Promote urbanization to improve living standards and economic opportunities
- Enhance GDP per capita growth through sustainable energy practices
- Monitor and adjust renewable energy policies to address negative impacts on GDP growth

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
