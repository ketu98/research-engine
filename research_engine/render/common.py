"""Shared helpers for renderers: citation order, figure/table numbering, roman numerals."""
from __future__ import annotations

import re

CITE_RE = re.compile(r"\[(@[^\]]+)\]")
TOKEN_RE = re.compile(r"\{(fig|tab):([a-z0-9_]+)\}")


def roman(n: int) -> str:
    vals = [(10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]
    out = ""
    for v, s in vals:
        while n >= v:
            out += s
            n -= v
    return out


def iter_text(paper):
    yield paper.get("abstract", "")
    for s in paper["sections"]:
        for b in s["blocks"]:
            if b["type"] == "para":
                yield b["text"]


def cite_keys(text: str) -> list[str]:
    out = []
    for m in CITE_RE.finditer(text):
        out += [k.strip().lstrip("@") for k in re.split(r"[;,]", m.group(1)) if k.strip()]
    return out


def citation_order(paper) -> list[str]:
    order: list[str] = []
    for t in iter_text(paper):
        for k in cite_keys(t):
            if k not in order:
                order.append(k)
    return order


def numbering(paper) -> dict:
    """Figure/table numbers by order of placement."""
    nums, f, t = {}, 0, 0
    for s in paper["sections"]:
        for b in s["blocks"]:
            if b["type"] == "figure" and b["id"] not in nums:
                f += 1
                nums[b["id"]] = ("fig", f)
            elif b["type"] == "table" and b["id"] not in nums:
                t += 1
                nums[b["id"]] = ("tab", t)
    return nums


def plain_text(paper) -> str:
    """Paper prose without markup (for similarity checking and word counts)."""
    parts = [paper["title"], paper.get("abstract", "")]
    for s in paper["sections"]:
        for b in s["blocks"]:
            if b["type"] == "para":
                parts.append(b["text"])
    txt = "\n\n".join(parts)
    txt = CITE_RE.sub("", txt)
    txt = TOKEN_RE.sub(lambda m: "Fig." if m.group(1) == "fig" else "Table", txt)
    return re.sub(r"\$[^$]*\$", "", txt)
