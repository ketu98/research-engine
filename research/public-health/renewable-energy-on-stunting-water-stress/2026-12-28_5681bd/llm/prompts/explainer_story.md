<!-- SYSTEM -->
You explain research to the general public, like a good science journalist. Use short, simple sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.

<!-- PROMPT -->
Write the framing for a 3-minute explainer video about this study, for people with no background.

Study title: Impact of Renewable Energy on Stunting and Water Stress in India and Similar Economies
Research question: How does the adoption of renewable energy affect stunting and water stress in India and similar economies?
Country: India
Measures: sh_sta_stnt_me_zs = Prevalence of stunting, height for age (% of children under 5); sh_xpd_chex_gd_zs = Current health expenditure (% of GDP); eg_fec_rnew_zs = Renewable energy consumption (% of total final energy consumption); er_h2o_fwst_zs = Level of water stress (% of available freshwater resources); er_h2o_fwag_zs = Annual freshwater withdrawals, agriculture (% of total freshwater withdrawal); ag_lnd_irig_ag_zs = Agricultural irrigated land (% of total agricultural land)

Verified findings (the ONLY numbers you may use):
- In India, prevalence of stunting, height for age fell by 282 percentage points, from 362% in 2000 to 80% in 2023.
- Among 7 countries compared, India is the third-highest; Indonesia is highest (140%) and China lowest (16%).
- For current health expenditure, the study found no clear link once each country's own differences were taken into account.
- For renewable energy consumption, the study found no clear link once each country's own differences were taken into account.
- For annual freshwater withdrawals, agriculture, the study found no clear link once each country's own differences were taken into account.
- For agricultural irrigated land, the study found no clear link once each country's own differences were taken into account.

Policy ideas from the paper:
- Increase renewable energy consumption to reduce stunting rates in India and similar economies.
- Implement policies to enhance agricultural irrigation efficiency to mitigate water stress.
- Invest in health expenditure to further reduce stunting rates, complementing renewable energy efforts.
- Promote sustainable agricultural practices to reduce water usage and improve water stress levels.
- Strengthen water management systems to balance the benefits of renewable energy and water resource sustainability.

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
