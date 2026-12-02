"""Pluggable LLM providers. Free-first: Ollama (local), Gemini / Groq free tiers, manual (web chat), template.

Every call is cached in <run>/llm/ so a run can be resumed without re-asking the model.
"""
from __future__ import annotations

import json
import logging
import os
from pathlib import Path

import requests

log = logging.getLogger(__name__)


class PendingManualResponses(Exception):
    """Raised by the manual provider when prompts are waiting for a human to paste replies."""

    def __init__(self, pending: list[Path]):
        self.pending = pending
        super().__init__(f"{len(pending)} prompt(s) waiting for answers")


class LLM:
    name = "base"

    def __init__(self, cfg: dict, run_dir: Path | None = None):
        self.cfg = cfg
        self.llm_cfg = cfg.get("llm", {})
        self.model = self.llm_cfg.get("model")
        self.temperature = float(self.llm_cfg.get("temperature", 0.3))
        self.run_dir = Path(run_dir) if run_dir else None

    # -- cache ------------------------------------------------------------
    def _cache_path(self, key: str) -> Path | None:
        if not self.run_dir:
            return None
        p = self.run_dir / "llm" / "cache" / f"{key}.md"
        p.parent.mkdir(parents=True, exist_ok=True)
        return p

    def generate(self, prompt: str, system: str = "", key: str = "call") -> str:
        cp = self._cache_path(key)
        if cp and cp.exists() and cp.read_text(encoding="utf-8").strip():
            return cp.read_text(encoding="utf-8")
        text = self._generate(prompt, system, key).strip()
        if self.run_dir:
            (self.run_dir / "llm" / "prompts").mkdir(parents=True, exist_ok=True)
            (self.run_dir / "llm" / "prompts" / f"{key}.md").write_text(
                f"<!-- SYSTEM -->\n{system}\n\n<!-- PROMPT -->\n{prompt}\n", encoding="utf-8")
        if cp:
            cp.write_text(text, encoding="utf-8")
        return text

    def _generate(self, prompt: str, system: str, key: str) -> str:  # pragma: no cover
        raise NotImplementedError

    def available(self) -> bool:
        return True

    @property
    def is_template(self) -> bool:
        return False


class OllamaLLM(LLM):
    name = "ollama"

    def available(self) -> bool:
        try:
            r = requests.get(self.llm_cfg.get("ollama_url", "http://localhost:11434") + "/api/tags", timeout=3)
            return r.ok
        except requests.RequestException:
            return False

    def _generate(self, prompt, system, key):
        url = self.llm_cfg.get("ollama_url", "http://localhost:11434") + "/api/chat"
        body = {"model": self.model or "qwen2.5:7b", "stream": False,
                "options": {"temperature": self.temperature, "num_ctx": 8192},
                "messages": ([{"role": "system", "content": system}] if system else [])
                + [{"role": "user", "content": prompt}]}
        r = requests.post(url, json=body, timeout=900)
        r.raise_for_status()
        return r.json()["message"]["content"]


class OpenAICompatLLM(LLM):
    """OpenAI, Groq (free tier) and any OpenAI-compatible endpoint."""
    name = "openai"
    base_url = "https://api.openai.com/v1"
    env_key = "OPENAI_API_KEY"
    default_model = "gpt-4o-mini"

    def available(self) -> bool:
        return bool(os.environ.get(self.env_key))

    def _generate(self, prompt, system, key):
        headers = {"Authorization": f"Bearer {os.environ[self.env_key]}"}
        body = {"model": self.model or self.default_model, "temperature": self.temperature,
                "messages": ([{"role": "system", "content": system}] if system else [])
                + [{"role": "user", "content": prompt}]}
        r = requests.post(self.llm_cfg.get("base_url", self.base_url) + "/chat/completions",
                          json=body, headers=headers, timeout=300)
        r.raise_for_status()
        return r.json()["choices"][0]["message"]["content"]


class GroqLLM(OpenAICompatLLM):
    name = "groq"
    base_url = "https://api.groq.com/openai/v1"
    env_key = "GROQ_API_KEY"
    default_model = "llama-3.3-70b-versatile"


class GeminiLLM(LLM):
    name = "gemini"

    def available(self) -> bool:
        return bool(os.environ.get("GEMINI_API_KEY"))

    def _generate(self, prompt, system, key):
        model = self.model or "gemini-2.0-flash"
        url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
        body = {"contents": [{"role": "user", "parts": [{"text": prompt}]}],
                "generationConfig": {"temperature": self.temperature}}
        if system:
            body["systemInstruction"] = {"parts": [{"text": system}]}
        r = requests.post(url, json=body, params={"key": os.environ["GEMINI_API_KEY"]}, timeout=300)
        r.raise_for_status()
        return "".join(p.get("text", "") for p in r.json()["candidates"][0]["content"]["parts"])


class AnthropicLLM(LLM):
    name = "anthropic"

    def available(self) -> bool:
        return bool(os.environ.get("ANTHROPIC_API_KEY"))

    def _generate(self, prompt, system, key):
        headers = {"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"}
        body = {"model": self.model or "claude-haiku-5-5", "max_tokens": 4096,
                "temperature": self.temperature, "system": system,
                "messages": [{"role": "user", "content": prompt}]}
        r = requests.post("https://api.anthropic.com/v1/messages", json=body, headers=headers, timeout=300)
        r.raise_for_status()
        return "".join(b.get("text", "") for b in r.json()["content"])


class ManualLLM(LLM):
    """Human-in-the-loop: prompts go to <run>/llm/manual/NN_key.prompt.md.
    Paste each into any free web chat (ChatGPT, Claude, Gemini), save the reply as NN_key.answer.md,
    then `research resume <run>`."""
    name = "manual"

    def __init__(self, cfg, run_dir=None):
        super().__init__(cfg, run_dir)
        self.pending: list[Path] = []
        self._counter = 0

    def _generate(self, prompt, system, key):
        d = self.run_dir / "llm" / "manual"
        d.mkdir(parents=True, exist_ok=True)
        self._counter += 1
        existing = sorted(d.glob(f"*_{key}.prompt.md"))
        stem = existing[0].name.replace(".prompt.md", "") if existing else f"{self._counter:02d}_{key}"
        pfile, afile = d / f"{stem}.prompt.md", d / f"{stem}.answer.md"
        if afile.exists() and afile.read_text(encoding="utf-8").strip():
            return afile.read_text(encoding="utf-8")
        pfile.write_text((f"{system}\n\n---\n\n" if system else "") + prompt, encoding="utf-8")
        if not afile.exists():
            afile.write_text("", encoding="utf-8")
        self.pending.append(pfile)
        return ""  # writer treats empty as "pending"


class TemplateLLM(LLM):
    """No model at all: the writer falls back to deterministic templates."""
    name = "template"

    @property
    def is_template(self) -> bool:
        return True

    def _generate(self, prompt, system, key):
        return ""


PROVIDERS = {"ollama": OllamaLLM, "openai": OpenAICompatLLM, "groq": GroqLLM, "gemini": GeminiLLM,
             "anthropic": AnthropicLLM, "manual": ManualLLM, "template": TemplateLLM}


def get_llm(cfg: dict, run_dir: Path | None = None) -> LLM:
    name = cfg.get("llm", {}).get("provider", "ollama")
    llm = PROVIDERS[name](cfg, run_dir)
    if llm.available():
        log.info("LLM provider: %s (%s)", name, llm.model)
        return llm
    fb = cfg.get("llm", {}).get("fallback", "template")
    log.warning("LLM provider '%s' unavailable; falling back to '%s'", name, fb)
    return PROVIDERS[fb](cfg, run_dir)


def extract_json(text: str):
    """Pull the first JSON object/array out of an LLM reply."""
    text = text.strip()
    if "```" in text:
        for chunk in text.split("```"):
            chunk = chunk.strip()
            if chunk.startswith("json"):
                chunk = chunk[4:]
            try:
                return json.loads(chunk)
            except json.JSONDecodeError:
                continue
    for open_c, close_c in (("{", "}"), ("[", "]")):
        s, e = text.find(open_c), text.rfind(close_c)
        if s != -1 and e > s:
            try:
                return json.loads(text[s:e + 1])
            except json.JSONDecodeError:
                pass
    return None
