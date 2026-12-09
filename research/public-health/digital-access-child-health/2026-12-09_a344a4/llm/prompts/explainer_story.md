<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Impact of Digital Access on Child Health Outcomes in India and Similar Economies
Research question: How does digital access influence stunting and child health outcomes in India and similar economies?
Country: India
Measures: stnt = Prevalence of stunting (% of children under 5); internet_access = Individuals using the Internet (% of population); mobile_subscriptions = Mobile cellular subscriptions (per 100 people); clean_energy_access = Access to clean fuels and technologies for cooking (% of population); sanitation_access = People using at least basic sanitation services (% of population)

Verified findings (the ONLY numbers you may use):
- In India, prevalence of stunting fell by 282 percentage points, from 362% in 2000 to 80% in 2023.
- Among 7 countries compared, India is the third-highest; Indonesia is highest (140%) and China lowest (16%).
- For individuals using the Internet, the study found no clear link once each country's own differences were taken into account.
- For mobile cellular subscriptions, the study found no clear link once each country's own differences were taken into account.
- For access to clean fuels and technologies for cooking, the study found no clear link once each country's own differences were taken into account.
- When people using at least basic sanitation services rose within a country, prevalence of stunting tended to go down.

Policy ideas from the paper:
- Increase digital access to improve child health outcomes in India and similar economies.
- Enhance clean energy and sanitation services to further reduce stunting rates.
- Implement targeted interventions in countries with high stunting rates, such as India and Indonesia.
- Promote policies that boost internet and mobile subscriptions to support child health.
- Strengthen sanitation infrastructure to complement digital access benefits.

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
