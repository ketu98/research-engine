"""Turn a topic (catalog slug, free text, or --auto) into a structured research plan."""
from __future__ import annotations

import json
import logging
import re
from importlib import resources

import yaml

from .llm import LLM, extract_json

log = logging.getLogger(__name__)

PLAN_FIELDS = ["slug", "domain", "title", "question", "hypotheses", "focus_country", "comparators",
               "years", "indicators", "analyses", "keywords", "literature_queries"]
DEFAULT_ANALYSES = ["descriptive", "trend", "correlation", "panel_regression", "forecast"]


def load_catalog() -> list[dict]:
    text = resources.files("research_engine").joinpath("catalog/topics.yaml").read_text(encoding="utf-8")
    return yaml.safe_load(text)


def slugify(text: str, maxlen: int = 60) -> str:
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:maxlen].rstrip("-") or "topic"


def _tokens(s: str) -> set[str]:
    stop = {"the", "and", "of", "in", "a", "an", "to", "for", "on", "is", "how", "what", "why", "with", "india"}
    return {w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in stop and len(w) > 2}


def match_catalog(topic: str, catalog: list[dict]) -> tuple[dict | None, float]:
    t = _tokens(topic)
    best, best_score = None, 0.0
    for e in catalog:
        words = _tokens(" ".join([e["slug"], e["title"], e["question"], " ".join(e.get("keywords", []))]))
        score = len(t & words) / max(1, len(t))
        if score > best_score:
            best, best_score = e, score
    return best, best_score


def pick_auto(catalog: list[dict], done_slugs) -> dict | None:
    """Most urgent catalog topic not yet researched; None when the catalog is exhausted."""
    remaining = [e for e in catalog if e["slug"] not in set(done_slugs)]
    return sorted(remaining, key=lambda e: (-e.get("urgency", 0), e["slug"]))[0] if remaining else None


def load_wdi() -> dict:
    text = resources.files("research_engine").joinpath("catalog/wdi_indicators.yaml").read_text(encoding="utf-8")
    return yaml.safe_load(text)


PROPOSE_PROMPT = """Propose ONE new, urgent, real-world problem that can be studied quantitatively with the World Bank
indicators listed below, preferably one affecting India and comparable countries, where evidence could point to
concrete solutions. It must differ from these completed studies:
{done}

Available indicators (code: name):
{wdi}

Reply with one line only: a concise research topic (max 20 words)."""


def propose_topic(llm: LLM, done_titles: list[str]) -> str | None:
    wdi = load_wdi()
    lines = "\n".join(f"{c}: {n}" for grp in wdi.values() for c, n in grp.items())
    reply = llm.generate(PROPOSE_PROMPT.format(done="\n".join(f"- {t}" for t in done_titles) or "- none", wdi=lines),
                         PLANNER_SYSTEM, key="propose_topic")
    reply = (reply or "").strip().strip('"').splitlines()[0] if reply and reply.strip() else ""
    return reply or None


PLANNER_SYSTEM = (
    "You are a careful research methodologist. You design quantitative, reproducible studies that use only "
    "public open data. You never invent indicator codes: use World Bank WDI codes you are certain exist, or "
    "Our World in Data column names from the owid co2/energy datasets."
)

PLANNER_PROMPT = """Design a quantitative research plan for the topic below. Return ONLY JSON with these keys:
slug (kebab-case), domain (kebab-case field, e.g. public-health), title (7-12 words, journal style, no question mark),
question, hypotheses (2-3 strings starting "H1:", "H2:"...), focus_country (ISO3, default IND),
comparators (4-6 ISO3 codes), years ([start, end]),
indicators (3-7 objects: id, label, unit, source ("worldbank" or "owid"), code, dataset (owid only: "co2" or "energy"),
role ("target" exactly once, others "driver" or "context")),
analyses (subset of {analyses}), keywords (4-7), literature_queries (2-3 search strings).

Topic: {topic}

Example of the expected shape:
{example}
"""


def plan_with_llm(topic: str, llm: LLM, catalog: list[dict]) -> dict | None:
    example = {k: catalog[1][k] for k in PLAN_FIELDS if k in catalog[1]}
    wdi = load_wdi()
    codes = "\n".join(f"{c}: {n}" for grp in wdi.values() for c, n in grp.items())
    prompt = PLANNER_PROMPT.format(topic=topic, example=json.dumps(example, separators=(",", ":")),
                                   analyses=", ".join(DEFAULT_ANALYSES)) + \
        "\nUse source \"worldbank\" and ONLY these indicator codes:\n" + codes
    reply = llm.generate(prompt, PLANNER_SYSTEM, key="plan")
    plan = extract_json(reply) if reply else None
    if not isinstance(plan, dict):
        return None
    valid = {c for grp in wdi.values() for c in grp}
    plan["indicators"] = [i for i in plan.get("indicators", [])
                          if i.get("source") != "worldbank" or i.get("code") in valid]
    if len(plan["indicators"]) < 2:
        return None
    missing = [k for k in ("title", "question", "indicators") if k not in plan]
    if missing:
        log.warning("LLM plan missing %s", missing)
        return None
    return plan


def normalise(plan: dict, topic: str | None = None) -> dict:
    plan = dict(plan)
    plan.setdefault("slug", slugify(plan.get("title", topic or "topic")))
    plan["slug"] = slugify(plan["slug"])
    plan["domain"] = slugify(plan.get("domain", "general"))
    plan.setdefault("focus_country", "IND")
    plan.setdefault("comparators", [])
    plan.setdefault("years", [2000, 2024])
    plan.setdefault("analyses", DEFAULT_ANALYSES)
    plan.setdefault("keywords", [])
    plan.setdefault("hypotheses", [])
    plan.setdefault("literature_queries", [plan.get("title", topic or "")])
    plan.setdefault("seed_references", [])
    targets = [i for i in plan["indicators"] if i.get("role") == "target"]
    if not targets:
        plan["indicators"][0]["role"] = "target"
    plan["topic_input"] = topic
    return plan


def make_plan(topic: str | None, llm: LLM, auto: bool = False, done_slugs=None, done_titles=None,
              last_run=None) -> dict:
    """done_slugs: completed slugs; last_run: {slug: ISO date of latest completed run}."""
    catalog = load_catalog()
    if auto or not topic:
        entry = pick_auto(catalog, done_slugs or set())
        if entry:
            log.info("Auto-selected urgent topic from catalog: %s", entry["slug"])
            return normalise(entry, entry["title"])
        if not llm.is_template:
            new = propose_topic(llm, list(done_titles or []))
            if new:
                log.info("Catalog exhausted; model proposed a new topic: %s", new)
                plan = plan_with_llm(new, llm, catalog)
                if plan and plan.get("slug") not in set(done_slugs or []):
                    return normalise(plan, new)
        # refresh the catalog study whose latest run is oldest (new data, new run folder)
        last_run = last_run or {}
        entry = sorted(catalog, key=lambda e: (last_run.get(e["slug"], ""), -e.get("urgency", 0)))[0]
        log.info("Refreshing the oldest study with new data: %s", entry["slug"])
        return normalise(entry, entry["title"])
    for e in catalog:
        if topic.strip().lower() == e["slug"]:
            return normalise(e, topic)
    entry, score = match_catalog(topic, catalog)
    if not llm.is_template:
        plan = plan_with_llm(topic, llm, catalog)
        if plan:
            return normalise(plan, topic)
    if entry and score >= 0.34:
        log.info("Using closest catalog topic '%s' (match %.0f%%)", entry["slug"], 100 * score)
        return normalise(entry, topic)
    raise SystemExit(
        "No AI model is reachable to plan a new topic, and it does not match the catalog.\n"
        "Start Ollama (`ollama serve`) or set a free GEMINI_API_KEY / GROQ_API_KEY, or pick a catalog topic "
        "with `research topics`.")
