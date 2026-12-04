"""Free, offline narration.

Default engine: Kokoro (open-source, Apache-2.0), the same voices as the India in Numbers cast:
"kokoro:af_heart" (TARA) or "kokoro:bm_george" (REGINALD). Its model files (~350 MB) download once from the
kokoro-onnx GitHub release. Piper voices ("en-us-lessac-medium", ...) are also supported. Fallbacks: espeak-ng if
installed, otherwise silence (the video still has burnt-in captions). Everything is cached in
~/.cache/research-engine/voices.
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

RATE = 24000
VOICE_URL = "https://github.com/rhasspy/piper/releases/download/v0.0.2/voice-{name}.tar.gz"
KOKORO_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{file}"
KOKORO_FILES = ("kokoro-v1.0.onnx", "voices-v1.0.bin")
CAST = {"tara": "kokoro:af_heart", "reginald": "kokoro:bm_george"}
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
    def __init__(self, name: str = "kokoro:af_heart", length_scale: float = 1.0, speaker: int | None = None):
        name = CAST.get(str(name).lower(), name)
        self.name, self.length_scale, self.speaker = name, length_scale, speaker
        self.kind = "silent"
        self._piper = None
        self._kokoro = None
        if name.startswith("kokoro:"):
            self._load_kokoro()
            if self.kind == "silent" and shutil.which("espeak-ng"):
                self.kind = "espeak"
            return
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

    def _load_kokoro(self):
        try:
            from kokoro_onnx import Kokoro
            import requests
        except ImportError:
            log.warning("kokoro-onnx is not installed: pip install kokoro-onnx")
            return
        d = CACHE / "kokoro"
        try:
            d.mkdir(parents=True, exist_ok=True)
            for f in KOKORO_FILES:
                if not (d / f).exists():
                    log.info("Downloading the narration voice model %s (one time)", f)
                    tmp = d / (f + ".part")
                    with requests.get(KOKORO_URL.format(file=f), stream=True, timeout=300) as r:
                        r.raise_for_status()
                        with open(tmp, "wb") as fh:
                            for chunk in r.iter_content(1 << 20):
                                fh.write(chunk)
                    tmp.rename(d / f)
            self._kokoro = Kokoro(str(d / KOKORO_FILES[0]), str(d / KOKORO_FILES[1]))
            self.kind = "kokoro"
        except Exception as e:  # noqa: BLE001
            log.warning("Kokoro voice could not be loaded (%s)", e)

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
        return {"kokoro": f"Narration: Kokoro text-to-speech (Apache-2.0), voice {self.name.split(':')[1]}",
                "piper": f"Narration: Piper text-to-speech, voice {self.name}"
                         + (f" (speaker {self.speaker}; LibriTTS, CC BY 4.0)" if "libritts" in self.name else ""),
                "espeak": "Narration: eSpeak NG", "silent": "No narration (captions only)"}[self.kind]

    def say(self, text: str, est_wps: float = 2.6) -> np.ndarray:
        """Mono float32 samples at RATE."""
        t = speakable(text)
        if self.kind == "kokoro":
            vid = self.name.split(":", 1)[1]
            lang = "en-gb" if vid[:1] == "b" else "en-us"
            a, sr = self._kokoro.create(t, voice=vid, speed=1 / self.length_scale, lang=lang)
            return _resample(np.asarray(a, np.float32), sr, RATE)
        if self.kind == "piper":
            from piper import SynthesisConfig
            got = list(self._piper.synthesize(t, syn_config=SynthesisConfig(
                speaker_id=self.speaker, length_scale=self.length_scale, noise_w_scale=0.6)))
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
