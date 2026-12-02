"""Pluggable LLM providers. Free-first: Ollama (local), Gemini / Groq free tiers, manual (web chat), template.

Every call is cached in <run>/llm/ so a run can be resumed without re-asking the model.
"""
from __future__ import annotations

import json
import logging
import os
import re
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
        text = self._call_with_retry(prompt, system, key).strip()
        if self.run_dir:
            (self.run_dir / "llm" / "prompts").mkdir(parents=True, exist_ok=True)
            (self.run_dir / "llm" / "prompts" / f"{key}.md").write_text(
                f"<!-- SYSTEM -->\n{system}\n\n<!-- PROMPT -->\n{prompt}\n", encoding="utf-8")
        if cp:
            cp.write_text(text, encoding="utf-8")
        return text

    fallback: "LLM | None" = None
    max_prompt_chars: int | None = None

    def _call_with_retry(self, prompt, system, key, tries: int = 4) -> str:
        import time
        if self.max_prompt_chars and len(prompt) + len(system) > self.max_prompt_chars:
            prompt = prompt[: self.max_prompt_chars - len(system) - 200] + "\n[...truncated to fit the model's input limit]"
        last = None
        for i in range(tries):
            try:
                return self._generate(prompt, system, key)
            except ValueError as e:  # non-JSON or malformed reply (includes requests' JSONDecodeError)
                last = e
                break
            except requests.HTTPError as e:
                last = e
                code = e.response.status_code if e.response is not None else 0
                if code in (429, 500, 502, 503, 504) and i < tries - 1:
                    wait = int(e.response.headers.get("retry-after", 0) or 0) if e.response is not None else 0
                    time.sleep(min(max(wait, 15 * (i + 1)), 90))
                    continue
                break
            except requests.RequestException as e:
                last = e
                time.sleep(5 * (i + 1))
        log.warning("%s failed for '%s' (%s)%s", self.name, key, last,
                    f"; falling back to {self.fallback.name}" if self.fallback else "")
        self.failed_calls = getattr(self, "failed_calls", []) + [key]
        if self.fallback:
            return self.fallback._call_with_retry(prompt, system, key)
        return ""

    def _generate(self, prompt: str, system: str, key: str) -> str:  # pragma: no cover
        raise NotImplementedError

    def available(self) -> bool:
        return True

    @property
    def is_template(self) -> bool:
        return False


class OllamaLLM(LLM):
    """Free local open-source models (also used inside GitHub Actions, where the runner hosts Ollama itself)."""
    name = "ollama"
    max_prompt_chars = 30000

    def available(self) -> bool:
        try:
            r = requests.get(self.llm_cfg.get("ollama_url", "http://localhost:11434") + "/api/tags", timeout=5)
            if not r.ok:
                return False
            names = [m.get("name", "") for m in r.json().get("models", [])]
            want = self.model or "qwen2.5:7b"
            if not any(n == want or n.startswith(want + ":") or n.split(":")[0] == want for n in names):
                log.warning("Ollama is running but model '%s' is not pulled (have: %s)", want, names)
                return False
            return True
        except (requests.RequestException, ValueError):
            return False

    def _generate(self, prompt, system, key):
        url = self.llm_cfg.get("ollama_url", "http://localhost:11434") + "/api/chat"
        body = {"model": self.model or "qwen2.5:7b", "stream": False,
                "options": {"temperature": self.temperature, "num_ctx": 12288, "num_predict": 2048},
                "messages": ([{"role": "system", "content": system}] if system else [])
                + [{"role": "user", "content": prompt}]}
        r = requests.post(url, json=body, timeout=1800)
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


class GitHubModelsLLM(OpenAICompatLLM):
    """GitHub Models: free, rate-limited; in GitHub Actions the built-in GITHUB_TOKEN works (permissions: models: read)."""
    name = "github"
    base_url = "https://models.github.ai/inference"
    env_key = "GITHUB_TOKEN"
    default_model = "openai/gpt-4.1-mini"
    max_prompt_chars = 26000  # free tier: 8000 input tokens per request

    def available(self) -> bool:
        if not (os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_MODELS_TOKEN")):
            return False
        try:  # the endpoint must return a real chat completion, not a placeholder
            out = self._generate("Reply with the single word READY.", "", "probe")
            return "ready" in out.lower()
        except Exception as e:
            log.warning("GitHub Models probe failed: %s", e)
            return False

    def _generate(self, prompt, system, key):
        tok = os.environ.get("GH_MODELS_TOKEN") or os.environ["GITHUB_TOKEN"]
        body = {"model": self.model or self.default_model, "temperature": self.temperature, "max_tokens": 3500,
                "messages": ([{"role": "system", "content": system}] if system else [])
                + [{"role": "user", "content": prompt}]}
        r = requests.post(self.base_url + "/chat/completions", json=body, timeout=300,
                          headers={"Authorization": f"Bearer {tok}", "Accept": "application/vnd.github+json",
                                   "X-GitHub-Api-Version": "2022-11-28"})
        r.raise_for_status()
        if "json" not in r.headers.get("content-type", ""):
            raise ValueError(f"GitHub Models returned non-JSON ({r.headers.get('content-type')}): {r.text[:60]!r}")
        return r.json()["choices"][0]["message"]["content"]


class GroqLLM(OpenAICompatLLM):
    name = "groq"
    base_url = "https://api.groq.com/openai/v1"
    env_key = "GROQ_API_KEY"
    default_model = "auto"
    preference = ["gpt-oss-120b", "llama-3.3-70b", "llama-4", "qwen", "gpt-oss-20b", "llama-3.1-8b"]

    def available(self) -> bool:
        if not os.environ.get(self.env_key):
            return False
        try:
            r = requests.get(self.base_url + "/models", timeout=30,
                             headers={"Authorization": f"Bearer {os.environ[self.env_key]}"})
            r.raise_for_status()
            ids = [m["id"] for m in r.json().get("data", [])]
        except Exception as e:
            log.warning("Groq unavailable: %s", e)
            return False
        if not self.model or self.model == "auto" or self.model not in ids:
            pick = next((i for p in self.preference for i in ids if p in i and "guard" not in i), None)
            self.model = pick or (ids[0] if ids else None)
        return bool(self.model)


class GeminiLLM(LLM):
    """Google Gemini free tier. Model names change often, so the newest available Flash model is discovered
    from the API's model list unless a valid one is configured."""
    name = "gemini"
    default_model = "auto"

    def available(self) -> bool:
        if not os.environ.get("GEMINI_API_KEY"):
            return False
        try:
            r = requests.get("https://generativelanguage.googleapis.com/v1beta/models", timeout=30,
                             params={"key": os.environ["GEMINI_API_KEY"], "pageSize": 200})
            r.raise_for_status()
            models = [m for m in r.json().get("models", [])
                      if "generateContent" in m.get("supportedGenerationMethods", [])]
        except Exception as e:
            log.warning("Gemini unavailable: %s", e)
            return False
        names = [m["name"].split("/")[-1] for m in models]
        if self.model and self.model != "auto" and self.model in names:
            return True

        def score(n):
            bad = any(x in n for x in ("tts", "audio", "image", "live", "embedding", "thinking", "exp", "lite"))
            m = re.findall(r"gemini-(\d+)(?:\.(\d+))?", n)
            ver = [int(v) for v in m[0] if v] if m else [0]
            return (not bad, "flash" in n, "preview" not in n, ver, n.endswith("latest"))
        cands = sorted([n for n in names if n.startswith("gemini") and "flash" in n], key=score, reverse=True)
        self.model = cands[0] if cands else (names[0] if names else None)
        return bool(self.model)

    def _generate(self, prompt, system, key):
        model = self.model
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


PROVIDERS = {"github": GitHubModelsLLM, "ollama": OllamaLLM, "openai": OpenAICompatLLM, "groq": GroqLLM, "gemini": GeminiLLM,
             "anthropic": AnthropicLLM, "manual": ManualLLM, "template": TemplateLLM}


def get_llm(cfg: dict, run_dir: Path | None = None) -> LLM:
    """provider may be one name or a chain such as "github,gemini,groq,template": the first available provider
    is used and the rest become its runtime fallbacks (used if a call fails, e.g. rate limits)."""
    lc = cfg.get("llm", {})
    chain = [p.strip() for p in str(lc.get("provider", "ollama")).split(",") if p.strip()]
    fb = lc.get("fallback", "template")
    if fb and fb not in chain:
        chain.append(fb)
    models = lc.get("models") or {}
    built = []
    for name in chain:
        llm = PROVIDERS[name](cfg, run_dir)
        llm.model = models.get(name) or (lc.get("model") if len(chain) <= 2 and name == chain[0] else None) or getattr(
            llm, "default_model", None) or lc.get("model")
        if llm.available():
            built.append(llm)
        else:
            log.info("LLM provider '%s' not available", name)
    if not built:
        built = [TemplateLLM(cfg, run_dir)]
    for a, b in zip(built, built[1:]):
        a.fallback = b
    log.info("LLM provider: %s (%s)%s", built[0].name, built[0].model,
             " -> fallbacks " + ", ".join(x.name for x in built[1:]) if len(built) > 1 else "")
    return built[0]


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
