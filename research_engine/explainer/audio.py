"""Royalty-free sound for explainer videos, synthesised from scratch: a soft ambient music bed that ducks under the
voice, a whoosh on every scene change and a light pop when something appears."""
from __future__ import annotations

import numpy as np

from .voice import RATE

# Cmaj7 - Am7 - Fmaj7 - G6, two bars each at 84 bpm
CHORDS = [[48, 55, 64, 71], [45, 52, 60, 67], [41, 48, 57, 64], [43, 50, 59, 64]]
BPM = 84


def _hz(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def music(seconds: float, seed: int = 0) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = int(seconds * RATE)
    t = np.arange(n) / RATE
    beat = 60 / BPM
    bar = 4 * beat
    out = np.zeros(n, np.float32)
    seg = 2 * bar
    for k in range(int(seconds // seg) + 1):
        ch = CHORDS[k % len(CHORDS)]
        s0 = int(k * seg * RATE)
        s1 = min(n, int((k + 1) * seg * RATE + 1.2 * RATE))
        if s0 >= n:
            break
        tt = t[s0:s1] - k * seg
        env = np.minimum(1, tt / 1.2) * np.clip((seg + 1.2 - tt) / 1.2, 0, 1)
        pad = np.zeros_like(tt)
        for m in ch:
            for det in (-0.12, 0.12):
                f = _hz(m + det)
                pad += np.sin(2 * np.pi * f * tt) + 0.25 * np.sin(2 * np.pi * 2 * f * tt)
        out[s0:s1] += (0.035 * env * pad).astype(np.float32)
        # gentle arpeggio, eighth notes, two octaves up
        notes = [ch[1] + 12, ch[2] + 12, ch[3] + 12, ch[2] + 12]
        for e in range(int(seg / (beat / 2))):
            st = s0 + int(e * beat / 2 * RATE)
            if st >= n:
                break
            ln = min(n - st, int(0.9 * RATE))
            te = np.arange(ln) / RATE
            f = _hz(notes[e % 4] + (12 if rng.random() < .15 else 0))
            pl = np.sin(2 * np.pi * f * te) * np.exp(-te * 5.5) * (0.55 + 0.45 * (e % 2 == 0))
            out[st:st + ln] += (0.028 * pl).astype(np.float32)
    # slow bass
    for k in range(int(seconds // bar) + 1):
        ch = CHORDS[(k // 2) % len(CHORDS)]
        st = int(k * bar * RATE)
        if st >= n:
            break
        ln = min(n - st, int(bar * RATE))
        te = np.arange(ln) / RATE
        out[st:st + ln] += (0.05 * np.sin(2 * np.pi * _hz(ch[0] - 12) * te) * np.exp(-te * 0.9)).astype(np.float32)
    fade = np.minimum(1, t / 2.0) * np.clip((seconds - t) / 3.0, 0, 1)
    return (out * fade).astype(np.float32)


def whoosh(d: float = 0.7, seed: int = 1) -> np.ndarray:
    rng = np.random.default_rng(seed)
    n = int(d * RATE)
    noise = rng.normal(0, 1, n).astype(np.float32)
    x = np.linspace(0, 1, n)
    sweep = 0.02 + 0.25 * np.sin(np.pi * x) ** 2          # filter opens then closes
    y = np.empty_like(noise)
    acc = 0.0
    for i, v in enumerate(noise):
        acc += sweep[i] * (v - acc)
        y[i] = acc
    env = np.sin(np.pi * x) ** 1.5
    return (0.55 * y * env / (np.abs(y).max() + 1e-9)).astype(np.float32)


def pop(freq: float = 880.0) -> np.ndarray:
    n = int(0.12 * RATE)
    te = np.arange(n) / RATE
    f = freq * (1 + 0.6 * np.exp(-te * 40))
    return (0.22 * np.sin(2 * np.pi * np.cumsum(f) / RATE) * np.exp(-te * 32)).astype(np.float32)


def _add(dst, src, at):
    s = int(at * RATE)
    if s >= len(dst) or s + len(src) <= 0:
        return
    a = max(0, -s)
    e = min(len(dst), s + len(src))
    dst[max(0, s):e] += src[a:a + e - max(0, s)]


def mix(voice: np.ndarray, boundaries: list[float], pops: list[float], music_level: float = 1.0) -> np.ndarray:
    n = len(voice)
    sec = n / RATE
    bed = music(sec)[:n] * music_level
    # duck the music while the voice speaks
    v = np.abs(voice)
    k = int(0.25 * RATE)
    env = np.convolve(v, np.ones(k) / k, mode="same")
    env = env / (env.max() + 1e-9)
    duck = 1 - 0.55 * np.clip(env * 4, 0, 1)
    out = voice.copy() + bed * duck
    w = whoosh()
    for b in boundaries:
        _add(out, w * 0.5, b - 0.35)
    for i, t0 in enumerate(pops):
        _add(out, pop(760 + 120 * (i % 3)) * 0.6, t0)
    peak = np.abs(out).max()
    return (out / peak * 0.89).astype(np.float32) if peak > 0.89 else out
