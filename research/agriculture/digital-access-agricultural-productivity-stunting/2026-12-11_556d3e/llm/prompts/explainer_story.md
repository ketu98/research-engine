<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Impact of Digital Access on Agricultural Productivity and Stunting in India and Similar Economies
Research question: How does digital access influence agricultural productivity and stunting in India and similar economies?
Country: India
Measures: ag_yld_crel_kg = Cereal yield (kg per hectare); sh_sta_stnt_ms_zs = Prevalence of stunting (% of children under 5); it_net_user_zs = Individuals using the Internet (% of population); it_cel_sets_p2 = Mobile cellular subscriptions (per 100 people)

Verified findings (the ONLY numbers you may use):
- In India, cereal yield rose by 57.5%, from 2,287 kg per hectare in 2000 to 3,602 kg per hectare in 2023.
- Among 7 countries compared, India is the 6th-highest; China is highest (6,424 kg per hectare) and Thailand lowest (3,088 kg per hectare).
- When individuals using the Internet rose within a country, cereal yield tended to go down.
- For mobile cellular subscriptions, the study found no clear link once each country's own differences were taken into account.

Policy ideas from the paper:
- Increase investment in digital infrastructure to enhance agricultural productivity.
- Promote digital literacy programs to improve Internet usage and its benefits.
- Implement policies to boost mobile subscription rates for better connectivity.
- Monitor and support the growth of agricultural technology to leverage digital tools.
- Integrate digital health interventions to reduce stunting rates.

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
