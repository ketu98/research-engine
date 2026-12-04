"""Configuration loading (config.yaml merged over defaults)."""
from __future__ import annotations

import copy
import os
from pathlib import Path

import yaml

DEFAULTS: dict = {
    "author": {"name": "Aniket Ghosh", "affiliation": "Independent Researcher",
               "city": "Bangalore, India", "email": ""},
    "llm": {"provider": "ollama", "model": "qwen2.5:7b", "ollama_url": "http://localhost:11434",
            "temperature": 0.3, "fallback": "template"},
    "paper": {"style": "ieee", "max_references": 25, "forecast_horizon": 10},
    "keys": {"data_gov_in": "DATA_GOV_IN_API_KEY", "semantic_scholar": "S2_API_KEY"},
    "output_root": "research",
    # plain-language explainer video per study, written to explainers/<domain>/<topic>/<run>/
    # voice: "tara" (Kokoro af_heart), "reginald" (Kokoro bm_george), any "kokoro:<id>" or a Piper voice name;
    # speed: length scale (>1 is slower and calmer)
    "explainer": {"enabled": True, "voice": "tara", "speaker": None, "speed": 1.12,
                  "formats": ["landscape", "portrait"]},
}


def _merge(base: dict, over: dict) -> dict:
    out = copy.deepcopy(base)
    for k, v in (over or {}).items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = v
    return out


def load_config(path: str | os.PathLike | None = None) -> dict:
    candidates = [Path(path)] if path else [Path("config.yaml"), Path.home() / ".research-engine.yaml"]
    for p in candidates:
        if p.exists():
            with open(p, encoding="utf-8") as f:
                return _merge(DEFAULTS, yaml.safe_load(f) or {})
    return copy.deepcopy(DEFAULTS)


def secret(cfg: dict, name: str) -> str | None:
    env_name = cfg.get("keys", {}).get(name, name)
    return os.environ.get(env_name) or None
