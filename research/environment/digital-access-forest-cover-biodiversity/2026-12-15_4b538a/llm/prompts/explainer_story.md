<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Impact of Digital Access on Forest Cover and Biodiversity in India and Similar Economies
Research question: How does digital access impact forest cover and biodiversity in India and similar economies?
Country: India
Measures: ag_lnd_frst_zs = Forest area (% of land area); it_net_user_zs = Internet users (% of population); it_cel_sets_p2 = Mobile cellular subscriptions (per 100 people)

Verified findings (the ONLY numbers you may use):
- In India, forest area rose by 1.7 percentage points, from 22.7% in 2000 to 24.4% in 2023.
- Among 7 countries compared, India is the 5th-highest; Brazil is highest (58.9%) and Bangladesh lowest (14.4%).
- When internet users rose within a country, forest area tended to go up.
- For mobile cellular subscriptions, the study found no clear link once each country's own differences were taken into account.

Policy ideas from the paper:
- Expand internet access to enhance forest conservation efforts in India.
- Implement policies that leverage digital tools to monitor and protect forest areas in India.
- Focus on increasing mobile subscriptions to improve overall digital penetration, which may indirectly benefit forest cover.
- Develop targeted interventions to increase internet usage among rural populations to support forest preservation.
- Promote health policies that could indirectly support environmental conservation efforts.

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
