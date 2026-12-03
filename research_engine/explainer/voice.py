"""Free, offline narration with Piper (open-source neural text-to-speech).

The voice model (~60 MB) is downloaded once from the Piper GitHub release and cached in
~/.cache/research-engine/voices. Fallbacks: espeak-ng if installed, otherwise silence (the video still has
burnt-in captions).
"""
from __future__ import annotations

import logging
import re
import shutil
import subprocess
import tarfile
import wave
from pathlib import Path

import numpy as np

log = logging.getLogger(__name__)

RATE = 22050
VOICE_URL = "https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-{name}.tar.gz"
CACHE = Path.home() / ".cache" / "research-engine" / "voices"

_DECADES = {"19": "nineteen", "20": "twenty"}


def speakable(text: str) -> str:
    """Rewrite symbols the voice would misread."""
    t = text
    t = re.sub(r"\$(\d[\d,]*\.?\d*)\s*(trillion|billion|million)", r"\1 \2 dollars", t)
    t = re.sub(r"\$(\d[\d,]*\.?\d*)", r"\1 dollars", t)
    t = re.sub(r"\b(\d{4})\s*[–-]\s*(\d{4})\b", r"\1 to \2", t)
    t = re.sub(r"\b(19|20)(\d)0s\b", lambda m: f"{_DECADES[m.group(1)]} {['hundreds','tens','twenties','thirties','forties','fifties','sixties','seventies','eighties','nineties'][int(m.group(2))]}", t)
    t = re.sub(r"\bMt\b", "million tonnes", t)
    t = re.sub(r"\bpp\b", "percentage points", t)
    t = re.sub(r"\bvs\.?\b", "versus", t)
    t = re.sub(r"~\s*", "about ", t)
    t = t.replace("CO2", "C O 2").replace("CO₂", "C O 2").replace("≈", "about ").replace("&", "and")
    t = t.replace("(", ", ").replace(")", ", ").replace("—", ", ").replace("–", ", ")
    t = re.sub(r"\s+,", ",", t)
    t = re.sub(r",\s*,", ",", t)
    return re.sub(r"\s+", " ", t).strip()


class Voice:
    def __init__(self, name: str = "en-us-lessac-medium", length_scale: float = 1.0):
        self.name, self.length_scale = name, length_scale
        self.kind = "silent"
        self._piper = None
        model = self._model()
        if model:
            try:
                from piper import PiperVoice
                self._piper = PiperVoice.load(str(model))
                self.kind = "piper"
            except Exception as e:  # noqa: BLE001
                log.warning("Piper voice could not be loaded (%s)", e)
        if self.kind == "silent" and shutil.which("espeak-ng"):
            self.kind = "espeak"
        if self.kind == "silent":
            log.warning("No text-to-speech available: the explainer will have captions but no narration. "
                        "Install it with: pip install piper-tts")

    def _model(self) -> Path | None:
        onnx = CACHE / self.name / f"{self.name}.onnx"
        if onnx.exists():
            return onnx
        try:
            import piper  # noqa: F401
            import requests
        except ImportError:
            return None
        try:
            CACHE.mkdir(parents=True, exist_ok=True)
            tgz = CACHE / f"{self.name}.tar.gz"
            log.info("Downloading the narration voice %s (one time)", self.name)
            with requests.get(VOICE_URL.format(name=self.name), stream=True, timeout=120) as r:
                r.raise_for_status()
                with open(tgz, "wb") as f:
                    for chunk in r.iter_content(1 << 20):
                        f.write(chunk)
            (CACHE / self.name).mkdir(exist_ok=True)
            with tarfile.open(tgz) as t:
                for m in t.getmembers():
                    if m.isfile() and Path(m.name).name.startswith(self.name):
                        m.name = Path(m.name).name
                        t.extract(m, CACHE / self.name)
            tgz.unlink(missing_ok=True)
            return onnx if onnx.exists() else None
        except Exception as e:  # noqa: BLE001
            log.warning("Narration voice download failed (%s)", e)
            return None

    @property
    def license_note(self) -> str:
        return {"piper": f"Narration: Piper text-to-speech, voice {self.name}",
                "espeak": "Narration: eSpeak NG", "silent": "No narration (captions only)"}[self.kind]

    def say(self, text: str, est_wps: float = 2.6) -> np.ndarray:
        """Mono float32 samples at RATE."""
        t = speakable(text)
        if self.kind == "piper":
            from piper import SynthesisConfig
            got = list(self._piper.synthesize(t, syn_config=SynthesisConfig(length_scale=self.length_scale)))
            chunks = [c.audio_float_array for c in got]
            sr = got[0].sample_rate if got else RATE
            a = np.concatenate(chunks).astype(np.float32) if chunks else np.zeros(1, np.float32)
            return a if sr == RATE else _resample(a, sr, RATE)
        if self.kind == "espeak":
            p = subprocess.run(["espeak-ng", "-v", "en-us", "-s", "155", "--stdout", t], capture_output=True)
            import io
            with wave.open(io.BytesIO(p.stdout)) as w:
                sr = w.getframerate()
                a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
            return _resample(a, sr, RATE)
        return np.zeros(int(RATE * max(1.6, len(t.split()) / est_wps)), np.float32)


def _resample(a, sr, to):
    if sr == to:
        return a
    x = np.linspace(0, len(a) / sr, int(len(a) * to / sr), endpoint=False)
    return np.interp(x, np.arange(len(a)) / sr, a).astype(np.float32)


def write_wav(path: Path, a: np.ndarray):
    a = np.clip(a, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(RATE)
        w.writeframes((a * 32767).astype(np.int16).tobytes())
