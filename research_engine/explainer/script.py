"""Plain-language explainer script for a finished study.

Every number, direction and comparison on screen comes straight from the analysis results, so the video cannot
contradict the data. An AI model only writes the framing (hook, why it matters, plain definitions, solutions,
takeaway); any sentence it writes containing a number that is not in the results is dropped, and missing parts
fall back to text taken from the paper.
"""
from __future__ import annotations

import json
import logging
import re
from pathlib import Path

from .. import storage, writer
from ..llm import extract_json
from ..quality.standards import _known_numbers, _unverified_in

log = logging.getLogger(__name__)

COUNTRY_NAMES = {"Egypt, Arab Rep.": "Egypt", "Viet Nam": "Vietnam", "Korea, Rep.": "South Korea",
                 "Iran, Islamic Rep.": "Iran", "Russian Federation": "Russia", "Turkiye": "Türkiye",
                 "Venezuela, RB": "Venezuela", "Yemen, Rep.": "Yemen", "Lao PDR": "Laos", "Kyrgyz Republic": "Kyrgyzstan",
                 "Slovak Republic": "Slovakia", "Gambia, The": "The Gambia", "Congo, Dem. Rep.": "DR Congo",
                 "United States": "the United States", "United Kingdom": "the United Kingdom"}

MODEL_PLAIN = {
    "gradient_boosting_autoregression": "a machine-learning model (gradient boosting)",
    "ensemble_top3": "an average of the three best methods",
    "ridge_autoregression": "a regression on the series' own past values",
    "damped_ets_AAdN": "a smoothing model that gradually slows the trend",
    "holt_ets_AAN": "a smoothing model that follows the trend",
    "theta": "the Theta method, a classic trend model",
    "auto_arima": "an ARIMA statistical model",
    "naive_drift": "simply extending the past average trend",
    "log_linear_trend": "a straight-line growth trend",
}

KAYA_PLAIN = {"population": "More people", "affluence": "Higher incomes",
              "energy_intensity": "Energy used per unit of output", "carbon_intensity": "Carbon in the energy mix"}

STORY_SYSTEM = ("You explain research to the general public, like a good science journalist. Use short, simple "
                "sentences a 14-year-old understands. No jargon, no equations, no citations. Reply with JSON only.")


# ------------------------------------------------------------------ formatting helpers
def country(name: str) -> str:
    return COUNTRY_NAMES.get(name, name.split(",")[0])


def _cap(s: str) -> str:
    return s[:1].upper() + s[1:] if s else s


def _sig(v: float, nd: int = 1) -> str:
    a = abs(v)
    if a >= 100:
        return f"{v:,.0f}"
    if a >= 10:
        return f"{v:,.{nd}f}".rstrip("0").rstrip(".") if nd else f"{v:,.0f}"
    if a >= 1:
        return f"{v:.{max(nd, 1)}f}".rstrip("0").rstrip(".")
    return f"{v:.2f}".rstrip("0").rstrip(".")


def fmt(v: float, unit: str) -> str:
    """A value with its unit, written the way a person would say it."""
    u = (unit or "").strip()
    if u.startswith("%"):
        return f"{_sig(v)}%"
    if u in ("Mt CO2", "Mt CO2e", "Mt"):
        return f"{v:,.0f} million tonnes"
    if u in ("persons", "people"):
        return f"{v / 1e9:.2f} billion people" if v >= 1e9 else f"{v / 1e6:,.0f} million people"
    if "$" in u and abs(v) >= 1e9:
        return f"${v / 1e12:.1f} trillion" if abs(v) >= 1e12 else f"${v / 1e9:,.0f} billion"
    if "per m3" in u or "per m³" in u:
        return f"${v:.2f} of output per cubic metre of water"
    if "$" in u:
        return f"${v:,.0f}"
    if u == "years":
        return f"{v:.1f} years"
    if u.startswith("t ") and "person" in u:
        return f"{v:.1f} tonnes per person"
    if u == "TWh":
        return f"{v:,.0f} terawatt-hours"
    return f"{_sig(v, 2)} {u}".strip()


def change_phrase(d: dict) -> str:
    unit = d.get("unit", "")
    if d.get("change_pp") is not None:
        x = d["change_pp"]
        return f"{'rose' if x > 0 else 'fell'} by {_sig(abs(x))} percentage points"
    x = d.get("change_pct")
    if x is None:
        return "changed"
    if x >= 100:
        return f"grew to about {_sig(1 + x / 100)} times its starting level"
    if x <= -50:
        return f"fell by more than half ({_sig(abs(x))}%)"
    return f"{'rose' if x > 0 else 'fell'} by {_sig(abs(x))}%" if unit else "changed"


def ordinal(n: int) -> str:
    return {1: "highest", 2: "second-highest", 3: "third-highest"}.get(n, f"{n}th-highest")


# ------------------------------------------------------------------ deterministic findings
def _focus(res, ind):
    return next((x for x in (res.get("descriptive") or {}).get("focus", []) if x["indicator"] == ind), None)


def plain_name(label: str) -> str:
    for pre in ("Level of ", "Total "):
        if label.startswith(pre):
            label = label[len(pre):]
    return label[:1].lower() + label[1:] if not label[:2].isupper() else label


def findings(plan, res, name: str | None = None) -> dict:
    """All facts the video states, computed from results.json."""
    tgt = res["target"]
    lab = res["indicators"][tgt]["label"]
    unit = res["indicators"][tgt]["unit"]
    cname = country(res.get("focus_name") or plan["focus_country"])
    out = {"target": tgt, "label": lab, "label_l": name or plain_name(lab),
           "unit": unit, "country": cname}
    d = _focus(res, tgt)
    if d:
        out["trend"] = {**d, "first": fmt(d["first_value"], unit), "last": fmt(d["last_value"], unit),
                        "change": change_phrase({**d, "unit": unit})}
    rows = [r for r in (res.get("descriptive") or {}).get("latest_by_country", []) if r.get(tgt) is not None]
    if len(rows) >= 3:
        rows = sorted(rows, key=lambda r: -r[tgt])
        rank = next((i + 1 for i, r in enumerate(rows) if r["iso3"] == plan["focus_country"]), None)
        out["compare"] = {"rows": [(country(r["country"]), r[tgt], r["iso3"] == plan["focus_country"]) for r in rows],
                          "year": rows[0].get(f"{tgt}_year"), "rank": rank, "n": len(rows),
                          "top": (country(rows[0]["country"]), fmt(rows[0][tgt], unit)),
                          "bottom": (country(rows[-1]["country"]), fmt(rows[-1][tgt], unit))}
    pr = res.get("panel_regression") or {}
    drivers = []
    for c in pr.get("coefficients", []):
        meta = res["indicators"].get(c.get("id"), {})
        name = re.sub(r"\s*\([^)]*\)", "", meta.get("label") or c["term"]).strip()
        low = name if name[:2].isupper() else name[:1].lower() + name[1:]
        if c.get("p_value") is not None and c["p_value"] < 0.05:
            way = "up" if c["coef"] > 0 else "down"
            drivers.append({"name": name, "clear": True, "up": way == "up",
                            "say": f"When {low} rose within a country, "
                                   f"{out['label_l']} tended to go {way}."})
        else:
            drivers.append({"name": name, "clear": False,
                            "say": f"For {low}, the study found no clear link once "
                                   f"each country's own differences were taken into account."})
    if drivers:
        out["drivers"] = {"items": drivers, "n_countries": pr.get("n_countries")}
    k = res.get("kaya_lmdi")
    if k:
        row = next((r for r in k.get("by_country", []) if r["iso3"] == plan["focus_country"]), None)
        if row:
            out["kaya"] = row
    g = (res.get("goal_gap") or {}).get("goals") or []
    if g:
        out["goal"] = g[0]
    f = res.get("forecast")
    if f and f.get("horizon_end"):
        e = f["horizon_end"]
        lo = f.get("last_observed") or {}
        rel = (e["mean"] - lo["value"]) / abs(lo["value"]) if lo.get("value") else None
        out["forecast"] = {"year": e["year"], "mean": fmt(e["mean"], unit), "lo": fmt(e["lo95"], unit),
                           "vs_now": None if rel is None else ("about the same as" if abs(rel) < 0.02 else
                                                               "higher than" if rel > 0 else "lower than"),
                           "now": fmt(lo["value"], unit) if lo.get("value") is not None else None,
                           "now_year": lo.get("year"),
                           "hi": fmt(e["hi95"], unit), "path": f.get("path", []), "last": f.get("last_observed"),
                           "n_models": f.get("candidates_tried")}
    acc = res.get("accuracy") or {}
    if acc.get("forecast"):
        a = acc["forecast"]
        board = [(MODEL_SHORT.get(r["model"], r["model"]), r["mape"])
                 for r in sorted((f or {}).get("leaderboard", []), key=lambda r: r["mape"])][:9]
        out["accuracy"] = {"model": MODEL_PLAIN.get(a.get("model_id"), a.get("model")), "mape": a["mape_pct"],
                           "bench": (acc.get("forecast_benchmark") or {}).get("accuracy_pct"), "board": board}
    return out


def findings_text(F: dict) -> list[str]:
    L = []
    if F.get("trend"):
        t = F["trend"]
        L.append(f"In {F['country']}, {F['label_l']} {t['change']}, from {t['first']} in {t['first_year']} "
                 f"to {t['last']} in {t['last_year']}.")
    if F.get("compare"):
        c = F["compare"]
        L.append(f"Among {c['n']} countries compared, {F['country']} is the {ordinal(c['rank'])}; "
                 f"{c['top'][0]} is highest ({c['top'][1]}) and {c['bottom'][0]} lowest ({c['bottom'][1]}).")
    for d in (F.get("drivers") or {}).get("items", []):
        L.append(d["say"])
    if F.get("goal"):
        g = F["goal"]
        L.append(f"Official goal: {g['description']}. Achieved by {g['last_year']}: {_sig(g['reduction_achieved_pct'])}% "
                 f"cut; projected by {g['goal_year']}: {_sig(g['projected_reduction_pct'])}% cut "
                 f"({'on' if g['on_track'] else 'not on'} track).")
    if F.get("forecast"):
        f = F["forecast"]
        L.append(f"Forecast for {f['year']}: about {f['mean']} (likely range {f['lo']} to {f['hi']}).")
    return L


MODEL_SHORT = {"gradient_boosting_autoregression": "Gradient boosting", "ensemble_top3": "Top-3 average",
               "ridge_autoregression": "Ridge regression", "damped_ets_AAdN": "Damped smoothing",
               "holt_ets_AAN": "Holt smoothing", "theta": "Theta", "auto_arima": "ARIMA", "naive_drift": "Simple trend",
               "log_linear_trend": "Growth line"}


def problem_stats(plan, res, F) -> list[dict]:
    """The one or two headline numbers that state the problem."""
    out = []
    t = F.get("trend")
    if t:
        out.append({"value": t["last_value"], "unit": F["unit"], "label": f"{_cap(F['label_l'])} in {F['country']}, "
                    f"{t['last_year']}", "icon": None,
                    "say": f"In {t['last_year']}, {F['label_l']} in {F['country']} stood at {t['last']}."})
    for d in (res.get("descriptive") or {}).get("focus", []):
        ind = next((i for i in plan["indicators"] if i["id"] == d["indicator"]), {})
        if ind.get("role") == "driver" and str(d.get("unit") or ind.get("unit", "")).startswith("%"):
            lab = re.sub(r"\s*\([^)]*\)", "", d["label"])
            rest = str(d.get("unit") or ind.get("unit", "")).lstrip("%").strip()
            out.append({"value": d["last_value"], "unit": "%",
                        "label": f"{lab}{' (' + rest + ')' if rest else ''}, {d['last_year']}", "icon": None,
                        "say": f"And {lab[:1].lower() + lab[1:]} is {fmt(d['last_value'], '%')}"
                               f"{' ' + rest if rest else ''}."})
            break
    return out[:2]


def method_steps(plan, res, F, src_txt, years, comps) -> list[dict]:
    """What the study actually did, in plain steps (only the analyses it really ran)."""
    n_years = (years[1] - years[0] + 1) if years and years[0] and years[1] else None
    st = [{"icon": "database", "label": f"{n_years} years of official data" if n_years else "Official open data",
           "say": f"It collected {n_years} years of official data from {src_txt}." if n_years else
                  f"It collected official data from {src_txt}."},
          {"icon": "globe", "label": f"{F['country']} + {len(comps)} countries",
           "say": f"It put {F['country']} side by side with {len(comps)} other countries."}]
    if res.get("trend"):
        st.append({"icon": "chart-line", "label": "Measured the trend",
                   "say": "It measured how fast things changed, and whether the change is real or just noise."})
    if res.get("kaya_lmdi"):
        st.append({"icon": "chart-pie", "label": "Split the change into causes",
                   "say": "It split the change into its causes, like separating a bill into its items."})
    if res.get("panel_regression"):
        st.append({"icon": "search", "label": "Tested what moves it",
                   "say": f"It tested which factors move {F['label_l']} up or down."})
    if res.get("goal_gap"):
        st.append({"icon": "target", "label": "Checked the official target",
                   "say": "It checked progress against the official target."})
    if res.get("forecast"):
        n = (res["forecast"] or {}).get("candidates_tried")
        st.append({"icon": "trophy", "label": f"{n} models competed to forecast" if n else "Forecast the future",
                   "say": f"And it made {n} forecasting models compete, then used the most accurate one to look ahead."
                   if n else "And it forecast the next ten years."})
    return st[:6]


# ------------------------------------------------------------------ AI-written framing
def _story_prompt(plan, paper, F) -> str:
    ids = [i["id"] for i in plan["indicators"] if i.get("role") in ("target", "driver")]
    summ = paper.get("summary") or {}
    return (
        "Write the framing for a 3-minute explainer video about this study, for people with no background.\n\n"
        f"Study title: {paper['title']}\nResearch question: {plan['question']}\n"
        f"Country: {F['country']}\nMeasures: " + "; ".join(
            f"{i['id']} = {i['label']} ({i.get('unit', '')})" for i in plan["indicators"] if i["id"] in ids) +
        "\n\nVerified findings (the ONLY numbers you may use):\n- " + "\n- ".join(findings_text(F)) +
        "\n\nPolicy ideas from the paper:\n- " + "\n- ".join(summ.get("proposed_solutions", [])[:5]) +
        "\n\nReturn JSON with exactly these keys:\n"
        '{"plain_title": "max 8 words, a plain title",\n'
        ' "measure_name": "2-4 everyday lowercase words for the main measure, e.g. water stress",\n'
        ' "question": "the research question in plain words, max 20 words",\n'
        ' "hook": ["2 short sentences that make a viewer care, ending with the question the study asks"],\n'
        ' "why": {"say": ["2-3 sentences on why this matters to ordinary people"], "points": ["2-3 on-screen phrases, max 6 words each"]},\n'
        ' "problem": ["2 sentences stating the problem in everyday terms"],\n'
        ' "meaning": {"say": ["2-3 sentences on what the findings mean together"], "points": ["2-3 phrases, max 6 words"]},\n'
        ' "glossary": {"<measure id>": "one plain sentence saying what the measure means, with an everyday comparison"},\n'
        ' "solutions": [{"short": "max 7 words", "because": "the finding it answers, max 12 words", "say": "one sentence on what to do"}  (3 or 4 items, based on the policy ideas and findings)],\n'
        ' "takeaway": "one sentence: the single thing to remember"}\n'
        "Rules: do not invent numbers or facts; only use numbers from the verified findings; never claim a cause "
        "that the findings do not state; keep every sentence under 25 words.")


def _clean_story(raw, derived) -> dict:
    """Keep only well-formed parts whose numbers are all verified."""
    if not isinstance(raw, dict):
        return {}

    def ok(s):
        return isinstance(s, str) and s.strip() and len(s) < 300 and not _unverified_in(s, derived, {})

    out = {}
    if ok(raw.get("plain_title")) and len(raw["plain_title"].split()) <= 12:
        out["plain_title"] = raw["plain_title"].strip().rstrip(".")
    if ok(raw.get("measure_name")) and len(raw["measure_name"].split()) <= 5:
        out["measure_name"] = raw["measure_name"].strip().rstrip(".")
    if ok(raw.get("question")) and len(raw["question"].split()) <= 30:
        out["question"] = raw["question"].strip()
    hook = [s for s in (raw.get("hook") or []) if ok(s)]
    if hook:
        out["hook"] = hook[:3]
    why = raw.get("why") or {}
    if isinstance(why, dict):
        say = [s for s in why.get("say") or [] if ok(s)]
        pts = [s for s in why.get("points") or [] if ok(s) and len(s.split()) <= 9]
        if say:
            out["why"] = {"say": say[:3], "points": pts[:3]}
    prob = [s for s in (raw.get("problem") or []) if ok(s)]
    if prob:
        out["problem"] = prob[:3]
    mean = raw.get("meaning") or {}
    if isinstance(mean, dict):
        say = [s for s in mean.get("say") or [] if ok(s)]
        if say:
            out["meaning"] = {"say": say[:3], "points": [s for s in mean.get("points") or [] if ok(s)][:3]}
    gl = raw.get("glossary") or {}
    if isinstance(gl, dict):
        out["glossary"] = {k: v for k, v in gl.items() if ok(v)}
    sols = [{**s, "because": s.get("because") if ok(s.get("because")) else ""} for s in raw.get("solutions") or []
            if isinstance(s, dict) and ok(s.get("short")) and ok(s.get("say"))]
    if sols:
        out["solutions"] = sols[:4]
    if ok(raw.get("takeaway")):
        out["takeaway"] = raw["takeaway"].strip()
    return out


def story(plan, paper, F, facts, llm=None) -> dict:
    derived = _known_numbers({"tables": paper.get("tables", {})}, facts)
    got = {}
    if llm is not None:  # a cached answer (llm/cache/explainer_story.md) is used even without a live model
        try:
            got = _clean_story(extract_json(llm.generate(_story_prompt(plan, paper, F), STORY_SYSTEM,
                                                         key="explainer_story")), derived)
        except Exception as e:  # noqa: BLE001 - the video still renders from the template framing
            log.warning("Explainer framing by AI failed (%s); using text from the paper", e)
    summ = paper.get("summary") or {}
    tmpl = {
        "plain_title": writer.shorten_title(paper["title"], 10),
        "hook": [f"This video explains a new study in plain language.", plan["question"]],
        "why": {"say": [s for s in re.split(r"(?<=\.)\s+", summ.get("problem_statement", "")) if s][:2]
                or [plan["question"]], "points": []},
        "glossary": {},
        "problem": [s for s in re.split(r"(?<=\.)\s+", summ.get("problem_statement", "")) if s][:2] or [plan["question"]],
        "solutions": [{"short": " ".join(s.split()[:7]).rstrip(",.;:"), "say": s}
                      for s in summ.get("proposed_solutions", [])[:4]],
        "takeaway": summ.get("one_line") or (findings_text(F) or [paper["title"]])[0],
    }
    return {**tmpl, **got, "ai": bool(got)}


# ------------------------------------------------------------------ scenes
def build(run: Path, llm=None, author: str = "Aniket Ghosh") -> dict:
    paper = storage.read_json(run / "paper" / "paper.json")
    res = storage.read_json(run / "analysis" / "results.json")
    plan = storage.read_json(run / "plan.json")
    prov = storage.read_json(run / "data" / "sources.json", []) or []
    facts = writer.build_facts(plan, res, prov)
    F = findings(plan, res)
    S = story(plan, paper, F, facts, llm)
    if S.get("measure_name"):
        F = findings(plan, res, S["measure_name"])
    question = S.get("question") or plan["question"]
    srcs = sorted({p.get("source", "") for p in prov if p.get("status") == "ok" and p.get("source")})
    src_names = {"world bank": "the World Bank", "our world in data": "Our World in Data", "owid": "Our World in Data",
                 "who": "the World Health Organization", "data.gov.in": "India's Open Government Data platform",
                 "imf": "the IMF", "united nations": "the United Nations"}

    def _src(s):
        return next((v for k, v in src_names.items() if k in s.lower()), s)
    src_txt = " and ".join(dict.fromkeys(_src(s) for s in srcs)) or "public open data"
    cov = res.get("coverage") or {}
    years = plan.get("years") or [cov.get("first_year"), cov.get("last_year")]
    comps = [country(res["countries"].get(c, c)) for c in plan.get("comparators", [])]

    sc = []
    tt = S["plain_title"]
    # 1. the problem ------------------------------------------------------------
    sc.append({"kind": "title", "heading": tt, "sub": question,
               "say": [tt + ("" if tt[-1:] in "?!." else "."), "Here is the research, explained in plain language."]})
    stats = problem_stats(plan, res, F)
    sc.append({"kind": "stats", "kicker": "The problem", "heading": S.get("problem_title") or "The problem",
               "stats": stats, "say": S["problem"] + [x["say"] for x in stats]})
    why = S["why"]
    sc.append({"kind": "points", "kicker": "Why it matters", "heading": "Why should you care?",
               "points": why.get("points", []), "say": why["say"],
               "reveal": _reveal(len(why["say"]), len(why.get("points", [])), lead=0)})
    sc.append({"kind": "statement", "kicker": "The research question", "heading": question, "say": S["hook"]})
    # 2. what the study did -----------------------------------------------------------
    steps = method_steps(plan, res, F, src_txt, years, comps)
    sc.append({"kind": "flow", "kicker": "How the study worked", "heading": "What the study did",
               "steps": steps, "say": ["Here is what the study actually did, step by step."] + [x["say"] for x in steps]})
    ind = [i for i in plan["indicators"] if i.get("role") in ("target", "driver")][:4]
    gl = S.get("glossary", {})
    if gl:
        pts = [re.sub(r"\s*\([^)]*\)", "", i["label"]) for i in ind]
        say = ["First, a quick guide to what was measured."] + \
              [gl.get(i["id"]) or f"{_cap(i['label'])} is measured in {i.get('unit', 'its own units')}." for i in ind]
        sc.append({"kind": "points", "kicker": "Key terms", "heading": "What the numbers mean",
                   "points": pts, "say": say, "reveal": _reveal(len(say), len(pts), lead=1)})
    # 3. what it found ------------------------------------------------------------------
    if F.get("trend"):
        t = F["trend"]
        sc.append({"kind": "chart", "chart": "trend", "kicker": "Finding 1: the trend",
                   "heading": f"{_cap(F['label_l'])} in {F['country']}",
                   "say": [f"The first finding is the trend.",
                           f"In {t['first_year']}, {F['label_l']} was {t['first']}. By {t['last_year']} it was {t['last']}.",
                           f"So over {t['last_year'] - t['first_year']} years, it {t['change']}."]})
    if F.get("compare"):
        c = F["compare"]
        sc.append({"kind": "chart", "chart": "compare", "kicker": "Finding 2: compared with others",
                   "heading": f"Where {F['country']} stands ({c['year']})",
                   "say": [f"Next, the study compared {F['country']} with other countries.",
                           f"In {c['year']}, {F['country']} was the {ordinal(c['rank'])} of the {c['n']} countries.",
                           f"{_cap(c['top'][0])} was highest at {c['top'][1]}, and {c['bottom'][0]} was lowest at "
                           f"{c['bottom'][1]}."]})
    n_find = 3
    if F.get("kaya"):
        k = F["kaya"]
        parts = [(KAYA_PLAIN[f], k[f]) for f in ("population", "affluence", "energy_intensity", "carbon_intensity")]
        say = [f"Then it asked what drove the change. Between {k['start']} and {k['end']}, {F['label_l']} in "
               f"{F['country']} changed by {fmt(k['total_change'], F['unit'])}, and the study split that into four causes."]
        for name, v in parts:
            say.append(f"{name}: {'added' if v > 0 else 'removed'} {fmt(abs(v), F['unit'])}.")
        sc.append({"kind": "chart", "chart": "kaya", "kicker": f"Finding {n_find}: what drove it",
                   "heading": "Four forces behind the change", "say": say, "parts": parts})
        n_find += 1
    if F.get("drivers"):
        dr = F["drivers"]
        say = [f"The study then tested what goes with {F['label_l']} rising or falling.",
               "It compared changes inside each country over time, so fixed differences between countries do not "
               "distort the picture."] + [d["say"] for d in dr["items"][:4]]
        sc.append({"kind": "drivers", "kicker": f"Finding {n_find}: what is linked to it",
                   "heading": f"What moves {F['label_l']}?", "items": dr["items"][:4], "say": say})
        n_find += 1
    if F.get("goal"):
        g = F["goal"]
        say = [f"The study also checked the official target: {g['description'].split(':')[-1].strip()}.",
               f"By {g['last_year']}, the cut achieved was {_sig(g['reduction_achieved_pct'])}%.",
               f"At the current pace, it reaches about {_sig(g['projected_reduction_pct'])}% by {g['goal_year']}.",
               "So on this measure, the target is " + ("within reach." if g["on_track"] else "not on track.")]
        sc.append({"kind": "goal", "kicker": f"Finding {n_find}: the official target", "heading": "Are we on track?",
                   "goal": g, "say": say})
        n_find += 1
    if F.get("forecast"):
        f = F["forecast"]
        a = F.get("accuracy") or {}
        say = ["Finally, the study looked ahead.",
               f"Its best model expects about {f['mean']} by {f['year']}"
               + (f", {f['vs_now']} the {f['now']} of {f['now_year']}." if f.get("vs_now") else "."),
               f"The likely range is between {f['lo']} and {f['hi']}."]
        sc.append({"kind": "chart", "chart": "forecast", "kicker": f"Finding {n_find}: the outlook",
                   "heading": f"What comes next for {F['label_l']}", "say": say})
        if a.get("board"):
            n = len(a["board"])
            say = [f"How reliable is that forecast? The study made {n} forecasting methods compete.",
                   "Each had to predict years it had not seen, like a practice exam.",
                   f"The winner, {a['model']}, was off by about {_sig(a['mape'])}% on average."]
            if a.get("bench") is not None:
                say.append(f"Simply extending the past trend was off by about {_sig(100 - a['bench'])}%.")
            sc.append({"kind": "race", "kicker": "How sure are we?", "heading": "The forecasting contest",
                       "board": a["board"], "say": say})
    # 4. what it means and how it helps --------------------------------------------------
    mean = S.get("meaning") or {}
    if mean.get("say"):
        sc.append({"kind": "points", "kicker": "What it means", "heading": "So what does this tell us?",
                   "points": mean.get("points", []), "say": mean["say"],
                   "reveal": _reveal(len(mean["say"]), len(mean.get("points", [])), lead=0)})
    sols = S.get("solutions") or []
    if sols:
        say = ["Based on these findings, the study proposes solutions."]
        for x in sols:
            b = x.get("because", "").rstrip(".")
            say.append(f"{b}. {x['say']}" if b else x["say"])
        sc.append({"kind": "solutions", "kicker": "The solutions", "heading": "How the study suggests fixing it",
                   "items": sols, "say": say})
    nc = (F.get("drivers") or {}).get("n_countries")
    lim = ["Links, not proof of cause"] + ([f"Only {nc} countries compared"] if nc else []) + \
          ["Forecasts assume the past continues"]
    say = ["A few honest limits.", "The study finds patterns in the data; it does not prove what causes what."] + \
          ([f"It compares only {nc} countries, so some results are uncertain."] if nc else []) + \
          ["And forecasts assume the past pattern continues, so new policies can change the outcome."]
    sc.append({"kind": "points", "kicker": "Keep in mind", "heading": "The limits of this study", "points": lim,
               "say": say, "reveal": _reveal(len(say), len(lim), lead=1)})
    sc.append({"kind": "end", "kicker": "The takeaway", "heading": S["takeaway"],
               "say": [S["takeaway"], "The full paper, with all the data and methods, is in this folder.",
                       f"Research by {author}. Thanks for watching."]})
    for i, s in enumerate(sc):
        s["id"] = f"s{i + 1:02d}"
    return {"title": S["plain_title"], "paper_title": paper["title"], "domain": plan.get("domain", ""),
            "country": F["country"], "author": author, "framing_by_ai": S["ai"], "findings": F, "scenes": sc,
            "series": _series(run, plan, res)}


def _reveal(n_say: int, n_pts: int, lead: int = 1) -> list[int]:
    """How many points are visible during each spoken sentence."""
    out = []
    for i in range(n_say):
        out.append(max(0, min(n_pts, i - lead + 1)))
    if out:
        out[-1] = n_pts
    return out


def _series(run, plan, res) -> dict:
    """Data the charts need: the focus country's history of the target."""
    import pandas as pd
    p = run / "data" / "processed" / "panel.csv"
    if not p.exists():
        return {}
    df = pd.read_csv(p)
    tgt = res["target"]
    s = df[(df["iso3"] == plan["focus_country"]) & df[tgt].notna()][["year", tgt]]
    return {"years": s["year"].astype(int).tolist(), "values": s[tgt].astype(float).tolist()}


def to_markdown(script: dict) -> str:
    L = [f"# {script['title']}", "", f"Plain-language explainer of the paper *{script['paper_title']}*.", ""]
    for s in script["scenes"]:
        L += [f"## {s.get('kicker') or 'Intro'}: {s['heading']}", "", " ".join(s["say"]), ""]
    return "\n".join(L)


def save(script: dict, path: Path):
    path.write_text(json.dumps(script, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
