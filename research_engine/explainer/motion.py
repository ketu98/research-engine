"""Animated-infographic renderer for explainer videos (motion graphics drawn with Skia).

Every frame is a pure function of time: background drift, kinetic text, icons that draw themselves, charts that
plot themselves in step with the narration, counters, wipes between scenes and word-by-word captions.
Each scene is encoded to its own file (in parallel) and the files are joined without re-encoding.
"""
from __future__ import annotations

import json
import math
import re
import subprocess
from functools import lru_cache
from pathlib import Path

import skia

W, H, FPS = 1920, 1080, 30
ASSETS = Path(__file__).resolve().parent.parent / "render" / "assets"
BG = (246, 244, 239)
INK = (29, 29, 31)
MUTED = (107, 107, 112)
CARD = (255, 255, 255)
GREY = (205, 200, 190)
GOOD, BAD = (46, 125, 79), (192, 57, 43)
ACCENTS = {"water": (31, 111, 178), "climate-energy": (46, 125, 79), "public-health": (192, 57, 43),
           "economy": (176, 112, 20), "education": (122, 75, 176)}
DOMAIN_ICON = {"water": "droplets", "climate-energy": "earth", "public-health": "heart-pulse", "economy": "coins",
               "education": "graduation-cap", "agriculture": "wheat", "environment": "trees"}
WIPE = 0.7          # seconds the scene-change wipe takes (centred on the cut)
CAP_Y = 1036        # bottom of the caption pill
PORTRAIT = False


def set_format(fmt: str):
    """landscape = 1920x1080 (YouTube), portrait = 1080x1920 (Shorts, Reels, phones)."""
    global W, H, CAP_Y, PORTRAIT
    PORTRAIT = fmt == "portrait"
    W, H = (1080, 1920) if PORTRAIT else (1920, 1080)
    CAP_Y = 1770 if PORTRAIT else 1036


def L(key):
    """Layout values for the current format."""
    land = {"mx": 96, "kick_y": 136, "head_y": 208, "head_size": 60, "head_lines": 2, "bottom": 900,
            "chart": (250, 300, W - 250, 840)}
    port = {"mx": 72, "kick_y": 236, "head_y": 318, "head_size": 62, "head_lines": 3, "bottom": 1500,
            "chart": (150, 640, W - 90, 1420)}
    return (port if PORTRAIT else land)[key]

ICON_WORDS = [
    (r"river|well|lake|ocean|sea\b", "waves"), (r"rain|flood|monsoon", "cloud-rain"),
    (r"irrigat|farm|crop|harvest|agricult|wheat|rice", "wheat"), (r"food|meal|nutrition", "utensils"),
    (r"price|cost|money|spend|bill|pay|fund|budget|financ", "indian-rupee"), (r"income|salary|wage|rich|wealth|gdp", "wallet"),
    (r"debt|loan|borrow", "hand-coins"), (r"insur", "shield-check"), (r"invest", "piggy-bank"),
    (r"city|cities|urban|town", "building-2"), (r"rural|village|home|house", "house"),
    (r"people|population|famil|citizen|household|public\b", "users"), (r"child|baby|infant", "baby"),
    (r"hospital|clinic", "hospital"), (r"doctor|treat|care\b|medical|medicine|patient", "stethoscope"),
    (r"health|disease|life expect", "heart-pulse"), (r"drug|pill", "pill"),
    (r"coal|mine|mining", "pickaxe"), (r"electric|power|grid", "zap"), (r"solar|\bsun", "sun"), (r"wind", "wind"),
    (r"energy|fuel|oil|gas\b", "fuel"), (r"emission|co2|carbon|pollut|smoke", "cloud"), (r"\bair\b", "wind"),
    (r"heat|warm|temperat|climate", "thermometer"), (r"factor|industr|manufactur", "factory"),
    (r"efficien|productiv|per drop|value", "gauge"), (r"rule|law|policy|govern|enforce|official", "landmark"),
    (r"track|monitor|measure|data|statistic|number", "chart-line"), (r"storage|store|reservoir|tank", "database"),
    (r"target|goal", "target"), (r"proof|cause|pattern|link", "search"), (r"countr|world|global|compar", "globe"),
    (r"revis|report|publish|open\b", "file-text"), (r"school|educat|learn|student", "graduation-cap"),
    (r"job|work|employ", "briefcase"), (r"transport|car\b|bus|vehicle", "bus"), (r"tech|digital|ai\b", "cpu"),
    (r"peak|year|time|future|forecast", "calendar"), (r"growth|grow|rise|rising|increase", "trending-up"),
    (r"fall|decline|cut|reduce|lower", "trending-down"), (r"uncertain|limit|caution|risk", "triangle-alert"),
    (r"pressure|stress|strain", "gauge"), (r"single|lever|one\b", "search"),
    (r"idea|solution|help", "lightbulb"), (r"\bwater|drop|drink", "droplets"),
]


def icon_for(text: str, default: str = "sparkles") -> str:
    t = text.lower()
    return next((ic for pat, ic in ICON_WORDS if re.search(pat, t)), default)


# ------------------------------------------------------------------ primitives
def clamp(x):
    return 0.0 if x < 0 else 1.0 if x > 1 else x


def p(t, t0, d):
    return clamp((t - t0) / d) if d > 0 else float(t >= t0)


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def ease_io(x):
    x = clamp(x)
    return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2


def ease_back(x):
    x = clamp(x)
    c1 = 1.70158
    return 1 + (c1 + 1) * (x - 1) ** 3 + c1 * (x - 1) ** 2


def c4(rgb, a=1.0):
    return skia.Color4f(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255, max(0.0, min(1.0, a)))


def mix(a, b, k):
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def paint(rgb, a=1.0, stroke=None):
    pt = skia.Paint(AntiAlias=True)
    pt.setColor4f(c4(rgb, a))
    if stroke:
        pt.setStyle(skia.Paint.kStroke_Style)
        pt.setStrokeWidth(stroke)
        pt.setStrokeCap(skia.Paint.kRound_Cap)
        pt.setStrokeJoin(skia.Paint.kRound_Join)
    return pt


@lru_cache(None)
def _tf(weight):
    return skia.Typeface.MakeFromFile(str(ASSETS / "fonts" / f"Inter-{weight}.otf"))


@lru_cache(None)
def font(weight, size):
    f = skia.Font(_tf(weight), size)
    f.setSubpixel(True)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    return f


def tw(s, f):
    return f.measureText(s)


def wrap(text, f, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = f"{cur} {w}".strip()
        if tw(t, f) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def fit(text, weight, size, maxw, max_lines, min_size=26):
    while True:
        f = font(weight, size)
        lines = wrap(text, f, maxw)
        if len(lines) <= max_lines or size <= min_size:
            return f, lines
        size -= 2


@lru_cache(None)
def _icons():
    return json.loads((ASSETS / "icons" / "lucide.json").read_text())


@lru_cache(None)
def icon_path(name):
    path = skia.Path()
    for c in _icons().get(name) or _icons()["sparkles"]:
        op = c[0]
        if op == "M":
            path.moveTo(c[1], c[2])
        elif op == "L":
            path.lineTo(c[1], c[2])
        elif op == "C":
            path.cubicTo(*c[1:])
        elif op == "Q":
            path.quadTo(*c[1:])
        elif op == "Z":
            path.close()
    return path


def draw_icon(c, name, cx, cy, size, rgb, prog=1.0, alpha=1.0, width=2.0):
    if prog <= 0 or alpha <= 0:
        return
    c.save()
    c.translate(cx - size / 2, cy - size / 2)
    c.scale(size / 24, size / 24)
    pt = paint(rgb, alpha, stroke=width)
    if prog < 0.999:
        pt.setPathEffect(skia.TrimPathEffect.Make(0, prog))
    c.drawPath(icon_path(name), pt)
    c.restore()


def badge(c, name, cx, cy, r, ac, t0, t, solid=True):
    k = ease_back(p(t, t0, .5))
    if k <= 0:
        return
    if solid:
        c.drawCircle(cx, cy + 6, r * k, paint(INK, .10 * min(1, k)))
        c.drawCircle(cx, cy, r * k, paint(ac))
        draw_icon(c, name, cx, cy, r * 1.05, (255, 255, 255), ease_out(p(t, t0 + .2, .8)), width=2.1)
    else:
        c.drawCircle(cx, cy, r * k, paint(ac, .13))
        draw_icon(c, name, cx, cy, r * 1.05, ac, ease_out(p(t, t0 + .2, .8)), width=2.1)


def kinetic(c, text, x, y, f, rgb, t0, t, maxw, lh=1.18, center=False, stagger=.035, rise=26.0, alpha=1.0,
            lines=None):
    """Words rise and fade in one after another. y is the first baseline. Returns the y below the block."""
    lines = lines or wrap(text, f, maxw)
    i = 0
    sp = tw(" ", f)
    for li, line in enumerate(lines):
        words = line.split(" ")
        xx = x + ((maxw - tw(line, f)) / 2 if center else 0)
        yy = y + li * f.getSize() * lh
        for w in words:
            k = ease_out(p(t, t0 + i * stagger, .55))
            if k > 0:
                c.drawString(w, xx, yy + (1 - k) * rise, f, paint(rgb, k * alpha))
            xx += tw(w, f) + sp
            i += 1
    return y + len(lines) * f.getSize() * lh


def rrect(c, x, y, w, h, r, pt):
    c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r), pt)


def shadow_card(c, x, y, w, h, r=22, a=1.0):
    pt = paint(INK, .07 * a)
    pt.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    rrect(c, x, y + 10, w, h, r, pt)
    rrect(c, x, y, w, h, r, paint(CARD, a))


def fmtv(v, unit, short=False):
    u = unit or ""
    if u.startswith("%"):
        return f"{v:.1f}%"
    a = abs(v)
    if a >= 1e12:
        s = f"{v / 1e12:.1f}T"
    elif a >= 1e9:
        s = f"{v / 1e9:.1f}B"
    elif a >= 1e6 and short:
        s = f"{v / 1e6:.1f}M"
    elif a >= 100:
        s = f"{v:,.0f}"
    else:
        s = f"{v:.3g}"
    return ("$" + s) if "$" in u else s


def nice_ticks(lo, hi, n=5):
    span = hi - lo or abs(hi) or 1
    raw = span / n
    mag = 10 ** math.floor(math.log10(raw))
    step = next(m * mag for m in (1, 2, 2.5, 5, 10) if m * mag >= raw)
    a = math.floor(lo / step) * step
    out = []
    while a <= hi + 1e-9:
        out.append(a)
        a += step
    return out


# ------------------------------------------------------------------ shared layers
def background(c, t, ac):
    c.clear(c4(BG))
    blobs = [(300, 260, 620, .23, .10), (1650, 820, 700, .17, .08), (1500, 120, 420, .31, .06)] if not PORTRAIT else \
        [(200, 400, 620, .23, .10), (900, 1500, 760, .17, .08), (950, 260, 420, .31, .06)]
    for i, (bx, by, r, sp, a) in enumerate(blobs):
        x = bx + 70 * math.sin(t * sp + i * 2)
        y = by + 50 * math.cos(t * sp * .8 + i)
        pt = skia.Paint(AntiAlias=True)
        pt.setShader(skia.GradientShader.MakeRadial(skia.Point(x, y), r, [c4(ac, a), c4(ac, 0)]))
        c.drawCircle(x, y, r, pt)
    off = (t * 8) % 48
    pts = [skia.Point(x + 24, y - off + 48) for x in range(0, W, 48) for y in range(0, H + 48, 48)]
    c.drawPoints(skia.Canvas.kPoints_PointMode, pts, paint(INK, .045, stroke=3))


def header(c, ctx, idx, frac):
    ac = ctx["accent"]
    mx = L("mx")
    y = 150 if PORTRAIT else 66
    c.drawString("THE RESEARCH, EXPLAINED", mx, y, font("Bold", 24 if PORTRAIT else 22), paint(ac))
    if not PORTRAIT:
        f = font("Regular", 22)
        title = ctx["title"]
        c.drawString(title, W - mx - tw(title, f), y, f, paint(MUTED))
    c.drawRect(skia.Rect.MakeLTRB(mx, y + 22, W - mx, y + 25), paint((222, 218, 210)))
    c.drawRect(skia.Rect.MakeLTRB(mx, y + 22, mx + (W - 2 * mx) * frac, y + 25), paint(ac))


def kicker(c, text, t, ac, t0=0.15):
    k = ease_out(p(t, t0, .5))
    if k <= 0:
        return
    mx, y = L("mx"), L("kick_y")
    c.drawRect(skia.Rect.MakeXYWH(mx, y - 10, 36 * k, 6), paint(ac))
    c.drawString(text.upper(), mx + 50 - 12 * (1 - k), y, font("Bold", 26), paint(ac, k))


def heading(c, text, t, t0=.3, size=None, y=None, maxw=None):
    maxw = maxw or W - 2 * L("mx")
    f, lines = fit(text, "Bold", size or L("head_size"), maxw, L("head_lines"), 40)
    return kinetic(c, text, L("mx"), y or L("head_y"), f, INK, t0, t, maxw, lh=1.12, lines=lines, stagger=.03)


def caption(c, cue, t, ac):
    a, b, text = cue
    k = ease_out(p(t, a - .12, .25))
    if k <= 0:
        return
    f, lines = fit(text, "SemiBold", 40 if PORTRAIT else 38, W - (150 if PORTRAIT else 420), 3 if PORTRAIT else 2, 28)
    lh = f.getSize() * 1.28
    bw = max(tw(l, f) for l in lines) + 84
    bh = lh * len(lines) + 34
    x, y = (W - bw) / 2, CAP_Y - bh + (1 - k) * 18
    rrect(c, x, y, bw, bh, 22, paint(INK, .9 * k))
    total = max(1, len(text.replace(" ", "")))
    done, sp = 0, tw(" ", f)
    for li, line in enumerate(lines):
        xx = (W - tw(line, f)) / 2
        yy = y + 17 + lh * li + f.getSize() * .98
        for w in line.split(" "):
            when = a + (b - a) * done / total
            on = ease_out(p(t, when - .05, .18))
            col = mix((150, 150, 156), (255, 255, 255), on)
            c.drawString(w, xx, yy, f, paint(col, k))
            xx += tw(w, f) + sp
            done += len(w)


def wipe(c, u, ac):
    """u in 0..1: a slanted accent panel sweeps left to right, fully covering the screen at u = 0.5."""
    if u <= 0 or u >= 1:
        return
    e = ease_io(u)
    sk = 260
    for off, col, a in ((-140, mix(ac, (255, 255, 255), .55), 1), (0, ac, 1)):
        left = -W - sk - 140 + e * (2 * W + 2 * sk + 280) + off
        path = skia.Path()
        path.moveTo(left + sk, 0)
        path.lineTo(left + W + sk, 0)
        path.lineTo(left + W, H)
        path.lineTo(left, H)
        path.close()
        c.drawPath(path, paint(col, a))


# ------------------------------------------------------------------ scenes
def sc_title(c, ctx, s, t, T):
    ac = ctx["accent"]
    cy, ty, tsize = (620, 980, 84) if PORTRAIT else (320, 560, 92)
    side = 80 if PORTRAIT else 180
    pulse = 1 + .025 * math.sin(t * 2.2)
    k = ease_back(p(t, .1, .6))
    if k > 0:
        for i, a in enumerate((.10, .06)):
            c.drawCircle(W / 2, cy, (150 + 46 * i) * k * pulse, paint(ac, a))
    badge(c, ctx["icon"], W / 2, cy, 112, ac, .15, t)
    f, lines = fit(s["heading"], "Bold", tsize, W - 2 * side, 3 if PORTRAIT else 2, 56)
    y = kinetic(c, s["heading"], side, ty, f, INK, .55, t, W - 2 * side, center=True, lines=lines, stagger=.06, rise=40)
    u = ease_out(p(t, 1.3, .7))
    c.drawRect(skia.Rect.MakeXYWH(W / 2 - 90 * u, y - 30, 180 * u, 7), paint(ac))
    sw = W - (180 if PORTRAIT else 560)
    f2, l2 = fit(s.get("sub", ""), "Regular", 38 if PORTRAIT else 36, sw, 4 if PORTRAIT else 2, 28)
    y2 = kinetic(c, s.get("sub", ""), (W - sw) / 2, y + 50, f2, MUTED, 1.5, t, sw, center=True, lines=l2, stagger=.02)
    cr = f"Research by {ctx['author']}"
    fc = font("SemiBold", 30)
    c.drawString(cr, (W - tw(cr, fc)) / 2, y2 + 46, fc, paint(INK, ease_out(p(t, 2.3, .6))))


def sc_statement(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    bx, by = (W / 2, 600) if PORTRAIT else (330, 560)
    pulse = 1 + .03 * math.sin(t * 2)
    c.drawCircle(bx, by, 190 * ease_back(p(t, .2, .6)) * pulse, paint(ac, .08))
    badge(c, "circle-help", bx, by, 130, ac, .25, t)
    if PORTRAIT:
        f, lines = fit(s["heading"], "Bold", 66, W - 160, 7, 40)
        kinetic(c, s["heading"], 80, 920, f, INK, .6, t, W - 160, lh=1.2, lines=lines, stagger=.05, center=True)
    else:
        f, lines = fit(s["heading"], "Bold", 68, W - 760, 5, 40)
        hgt = len(lines) * f.getSize() * 1.2
        kinetic(c, s["heading"], 620, 560 - hgt / 2 + f.getSize() * .8, f, INK, .6, t, W - 760, lh=1.2, lines=lines,
                stagger=.05)


def _reveal_times(s, beats):
    pts = s.get("points") or []
    rv = s.get("reveal") or [len(pts)] * len(beats)
    out = []
    for i in range(len(pts)):
        b = next((j for j, n in enumerate(rv) if n > i), len(beats) - 1)
        out.append(beats[b][0] if b > 0 else .9 + .25 * i)
    return out


def sc_points(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    top = heading(c, s["heading"], t) + 10
    pts = s.get("points") or []
    if not pts:
        return
    times = _reveal_times(s, ctx["beats"])
    if not PORTRAIT and len(pts) <= 3 and all(len(x) <= 48 for x in pts):
        return _tiles(c, ctx, s, t, pts, times, top)
    mx = L("mx")
    top += 40 if PORTRAIT else 0
    bottom = L("bottom") - (60 if s.get("note") else 0)
    gap = 26 if PORTRAIT else 22
    h = min(210 if PORTRAIT else 140, (bottom - top - gap * (len(pts) - 1)) / len(pts))
    current = max([i for i, tt in enumerate(times) if t >= tt] or [-1])
    for i, (txt, t0) in enumerate(zip(pts, times)):
        k = ease_out(p(t, t0, .6))
        if k <= 0:
            continue
        y = top + i * (h + gap)
        x = mx + 90 * (1 - k)
        shadow_card(c, x, y, W - 2 * mx, h, 22, k)
        if i == current:
            rrect(c, x, y, W - 2 * mx, h, 22, paint(ac, .9 * ease_out(p(t, t0 + .2, .4)), stroke=3))
        r = min(54 if PORTRAIT else 40, h * .32)
        badge(c, s.get("icons", [None] * len(pts))[i] or icon_for(txt), x + 40 + r, y + h / 2, r, ac, t0 + .1, t)
        f, lines = fit(txt, "SemiBold", 44 if PORTRAIT else (40 if h >= 110 else 34), W - 2 * mx - 3 * r - 120,
                       3 if PORTRAIT else 2, 26)
        lh = f.getSize() * 1.2
        ty = y + h / 2 - lh * len(lines) / 2 + f.getSize() * .9
        kinetic(c, txt, x + 2 * r + 80, ty, f, INK, t0 + .2, t, W, lh=1.2, lines=lines, stagger=.025, rise=14)
    if s.get("note"):
        f = font("Regular", 25)
        nf, nl = fit(s["note"][:150], "Regular", 25, W - 2 * L("mx"), 2, 20)
        kinetic(c, "", L("mx"), L("bottom") - 20, nf, MUTED, 1.0, t, W, lines=nl, stagger=.01)


def _tiles(c, ctx, s, t, pts, times, top):
    """Up to three big icon tiles side by side."""
    ac = ctx["accent"]
    n = len(pts)
    gap = 48
    w = min(520, (W - 192 - gap * (n - 1)) / n)
    x0 = (W - (w * n + gap * (n - 1))) / 2
    y, h = max(top + 30, 330), 500
    current = max([i for i, tt in enumerate(times) if t >= tt] or [-1])
    for i, (txt, t0) in enumerate(zip(pts, times)):
        k = ease_out(p(t, t0, .6))
        if k <= 0:
            continue
        x = x0 + i * (w + gap)
        yy = y + 70 * (1 - k)
        shadow_card(c, x, yy, w, h, 28, k)
        if i == current:
            rrect(c, x, yy, w, h, 28, paint(ac, .9 * ease_out(p(t, t0 + .2, .4)), stroke=4))
        bob = 6 * math.sin(t * 2.1 + i)
        cx, cy = x + w / 2, yy + 170 + bob
        c.drawCircle(cx, cy, 118 * ease_back(p(t, t0 + .05, .6)), paint(ac, .10))
        badge(c, (s.get("icons") or [None] * n)[i] or icon_for(txt), cx, cy, 82, ac, t0 + .1, t)
        f, lines = fit(txt, "Bold", 40, w - 70, 3, 28)
        kinetic(c, txt, x + 35, yy + 345, f, INK, t0 + .3, t, w - 70, lh=1.22, center=True, lines=lines,
                stagger=.04, rise=16)


def _axes(c, t, x0, y0, x1, y1, lo, hi, unit, years, t0=.4):
    ticks = [v for v in nice_ticks(lo, hi, 4) if lo <= v <= hi]
    fl = font("Regular", 24)
    for i, v in enumerate(ticks):
        k = ease_out(p(t, t0 + i * .06, .6))
        y = y1 - (v - lo) / (hi - lo) * (y1 - y0)
        c.drawLine(x0, y, x0 + (x1 - x0) * k, y, paint((221, 217, 209), 1, stroke=1.6))
        lab = fmtv(v, unit, short=True).replace(".0%", "%")
        c.drawString(lab, x0 - 16 - tw(lab, fl), y + 8, fl, paint(MUTED, k))
    ya, yb = years[0], years[-1]
    step = 5 if yb - ya > 12 else 2
    for yr in range(int(math.ceil(ya / step) * step), int(yb) + 1, step):
        x = x0 + (yr - ya) / (yb - ya or 1) * (x1 - x0)
        k = ease_out(p(t, t0 + .3, .6))
        s = str(yr)
        c.drawString(s, x - tw(s, fl) / 2, y1 + 40, fl, paint(MUTED, k))


def _partial(points, frac):
    """Points of a polyline drawn up to frac (0..1) of its x-extent, plus the head point."""
    if frac <= 0:
        return [points[0]], points[0]
    n = len(points) - 1
    pos = frac * n
    i = int(min(n - 1, math.floor(pos)))
    u = pos - i
    head = (points[i][0] + (points[i + 1][0] - points[i][0]) * u, points[i][1] + (points[i + 1][1] - points[i][1]) * u)
    return points[: i + 1] + [head], head


def _chip(c, text, x, y, ac, k, icon=None, fsize=30, anchor="center"):
    if k <= 0:
        return
    f = font("Bold", fsize)
    w = tw(text, f) + (fsize * 1.5 if icon else 0) + 44
    h = fsize * 1.9
    if anchor == "center":
        x -= w / 2
    elif anchor == "right":
        x -= w
    c.save()
    c.translate(x + w / 2, y + h / 2)
    c.scale(.6 + .4 * ease_back(k), .6 + .4 * ease_back(k))
    c.translate(-(x + w / 2), -(y + h / 2))
    rrect(c, x, y + 6, w, h, h / 2, paint(INK, .10 * k))
    rrect(c, x, y, w, h, h / 2, paint(ac, k))
    xx = x + 22
    if icon:
        draw_icon(c, icon, xx + fsize * .6, y + h / 2, fsize * 1.15, (255, 255, 255), 1, k, width=2.4)
        xx += fsize * 1.5
    c.drawString(text, xx, y + h / 2 + fsize * .36, f, paint((255, 255, 255), k))
    c.restore()


def sc_trend(c, ctx, s, t, T):
    ac, F, ser = ctx["accent"], ctx["F"], ctx["series"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    yrs, vals = ser["years"], ser["values"]
    lo, hi = min(vals), max(vals)
    pad = (hi - lo) * .25 or abs(hi) * .1 or 1
    lo, hi = lo - pad, hi + pad * .8
    if lo < 0 <= min(vals):
        lo = 0
    x0, y0, x1, y1 = L("chart")
    _axes(c, t, x0, y0, x1, y1, lo, hi, F["unit"], yrs)
    pts = [(x0 + (y - yrs[0]) / (yrs[-1] - yrs[0]) * (x1 - x0), y1 - (v - lo) / (hi - lo) * (y1 - y0))
           for y, v in zip(yrs, vals)]
    beats = ctx["beats"]
    ta = beats[0][0] + .7
    tb = max(ta + 3.0, beats[min(1, len(beats) - 1)][1])
    frac = ease_io(p(t, ta, tb - ta))
    drawn, head = _partial(pts, frac)
    if frac > 0:
        area = skia.Path()
        area.moveTo(drawn[0][0], y1)
        for q in drawn:
            area.lineTo(*q)
        area.lineTo(drawn[-1][0], y1)
        area.close()
        ap = skia.Paint(AntiAlias=True)
        ap.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [c4(ac, .22), c4(ac, 0)]))
        c.drawPath(area, ap)
        line = skia.Path()
        line.moveTo(*drawn[0])
        for q in drawn[1:]:
            line.lineTo(*q)
        c.drawPath(line, paint(ac, 1, stroke=7))
        c.drawCircle(head[0], head[1], 18 + 4 * math.sin(t * 6), paint(ac, .18))
        c.drawCircle(head[0], head[1], 11, paint((255, 255, 255)))
        c.drawCircle(head[0], head[1], 7, paint(ac))
        idx = frac * (len(vals) - 1)
        i = min(len(vals) - 2, int(idx))
        cur = vals[i] + (vals[i + 1] - vals[i]) * (idx - i)
        yr = yrs[0] + (yrs[-1] - yrs[0]) * frac
        if frac < 1:
            f = font("Bold", 34)
            lab = fmtv(cur, F["unit"], short=True)
            c.drawString(lab, head[0] - tw(lab, f) / 2, head[1] - 34, f, paint(INK))
            fy = font("SemiBold", 24)
            ys = str(int(round(yr)))
            c.drawString(ys, head[0] - tw(ys, fy) / 2, head[1] + 48, fy, paint(MUTED))
    k0 = ease_out(p(t, ta - .1, .5))
    rising = vals[-1] >= vals[0]
    _chip(c, fmtv(vals[0], F["unit"], True), pts[0][0] - 10, pts[0][1] + (24 if rising else -90), INK, k0,
          fsize=26, anchor="left")
    ke = p(t, tb, .5)
    _chip(c, fmtv(vals[-1], F["unit"], True), pts[-1][0] + 10, pts[-1][1] + (-96 if rising else 24), ac, ke,
          fsize=34, anchor="right")
    if len(beats) > 2:
        tr = F.get("trend") or {}
        if tr.get("change_pp") is not None:
            txt = f"{'+' if tr['change_pp'] > 0 else '−'}{abs(tr['change_pp']):.1f} points"
        elif tr.get("change_pct") is not None:
            r = 1 + tr["change_pct"] / 100
            txt = f"{r:.1f}× in {tr['last_year'] - tr['first_year']} years" if r >= 2 else \
                f"{'+' if tr['change_pct'] > 0 else '−'}{abs(tr['change_pct']):.0f}%"
        else:
            txt = ""
        if txt:
            _chip(c, txt, (x0 + x1) / 2, y0 - 10, GOOD if not rising else BAD, p(t, beats[2][0], .5),
                  icon="trending-up" if rising else "trending-down", fsize=34)


def sc_compare(c, ctx, s, t, T):
    ac, F = ctx["accent"], ctx["F"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    rows = F["compare"]["rows"]
    beats = ctx["beats"]
    n = len(rows)
    top, bottom = (640, 1460) if PORTRAIT else (300, 880)
    gap = (bottom - top) / n
    bh = min(64, gap * .62)
    xl, xr = (290, W - 210) if PORTRAIT else (470, W - 330)
    vmax = max(r[1] for r in rows)
    fn, fv = font("Regular", 32), font("Bold", 32)
    t_rank = beats[1][0] if len(beats) > 1 else 3
    t_ext = beats[2][0] if len(beats) > 2 else 5
    for i, (name, v, focus) in enumerate(rows):
        y = top + i * gap
        t0 = .6 + i * .14
        k = ease_out(p(t, t0, 1.0))
        if focus:
            hk = ease_out(p(t, t_rank, .5))
            if hk > 0:
                rrect(c, L("mx") - 16, y - (gap - bh) / 2 + 2, (W - 2 * L("mx") + 32) * hk, gap - 4, 18, paint(ac, .10))
        nm = name.replace("the ", "")
        fnt = font("Bold", 32) if focus else fn
        c.drawString(nm, xl - 24 - tw(nm, fnt), y + bh / 2 + 11, fnt, paint(INK if focus else MUTED, ease_out(p(t, t0 - .2, .4))))
        w = (xr - xl) * v / vmax * k
        if w > 0:
            rrect(c, xl, y, max(w, bh * .3), bh, 10, paint(ac if focus else GREY))
            lab = fmtv(v * k, F["unit"])
            c.drawString(lab, xl + w + 16, y + bh / 2 + 11, fv, paint(INK, min(1, k * 1.5)))
        if i in (0, n - 1) and not PORTRAIT:
            tag = "Highest" if i == 0 else "Lowest"
            kk = p(t, t_ext + (0 if i == 0 else 1.2), .45)
            if kk > 0:
                lab = fmtv(v, F["unit"])
                _chip(c, tag, xl + w + 16 + tw(lab, fv) + 24, y + bh / 2 - 26, INK, kk, fsize=22, anchor="left")
        if focus:
            rk = p(t, t_rank + .3, .5)
            cx, cy, anc = (W / 2, top - 120, "center") if PORTRAIT else (W - 96, y + bh / 2 - 31, "right")
            _chip(c, f"#{F['compare']['rank']} of {n}", cx, cy, ac, rk,
                  icon="trophy" if F['compare']['rank'] == 1 else "globe", fsize=30, anchor=anc)


def _bt(ctx, i, default=None):
    """Start time of sentence i in the current scene."""
    b = ctx["beats"]
    if 0 <= i < len(b):
        return b[i][0]
    return default if default is not None else (b[-1][0] if b else 0)


def sc_stats(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    cx, cy, R = (W / 2, 610, 120) if PORTRAIT else (400, 580, 150)
    for k in range(3):
        ph = ((t * .45 + k / 3) % 1)
        c.drawCircle(cx, cy, R + 190 * ph, paint(ac, .22 * (1 - ph), stroke=4))
    badge(c, ctx["icon"], cx, cy, R, ac, .3, t)
    stats = s.get("stats") or []
    n_prob = len(s["say"]) - len(stats)
    if PORTRAIT:
        x0, w, ytxt, ycard, step, ch = 72, W - 144, 1120, 900, 290, 250
    else:
        x0, w, ytxt, ycard, step, ch = 760, W - 760 - 96, 590, 330, 290, 250
    first_stat = _bt(ctx, n_prob, T)
    for j in range(n_prob):
        a = _bt(ctx, j)
        b = _bt(ctx, j + 1, T)
        if a - .1 <= t < b and t < first_stat:
            out = 1 - p(t, b - .35, .35)
            f, lines = fit(s["say"][j], "SemiBold", 50, w, 6 if PORTRAIT else 5, 34)
            hgt = len(lines) * f.getSize() * 1.25
            kinetic(c, s["say"][j], x0, ytxt - hgt / 2 + f.getSize() * .8, f, INK, a, t, w, lh=1.25, lines=lines,
                    stagger=.03, alpha=out, center=PORTRAIT)
    for i, st in enumerate(stats):
        t0 = _bt(ctx, n_prob + i, T)
        k = ease_out(p(t, t0, .6))
        if k <= 0:
            continue
        y = ycard + i * step + 60 * (1 - k)
        shadow_card(c, x0, y, w, ch, 26, k)
        cnt = st["value"] * ease_out(p(t, t0 + .1, 1.4))
        f = font("Bold", 120)
        c.drawString(fmtv(cnt, st["unit"]), x0 + 50, y + 140, f, paint(ac, k))
        fl, ll = fit(st["label"], "SemiBold", 32, w - 100, 2, 22)
        kinetic(c, st["label"], x0 + 52, y + 188, fl, MUTED, t0 + .4, t, w - 100, lines=ll, stagger=.02, lh=1.15)


def _arrow(c, x0, y0, x1, y1, rgb, k, dashed=False, width=6):
    if k <= 0:
        return
    xe, ye = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
    pt = paint(rgb, 1, stroke=width)
    if dashed:
        pt.setPathEffect(skia.DashPathEffect.Make([18, 14], 0))
    c.drawLine(x0, y0, xe, ye, pt)
    if k > .95:
        ang = math.atan2(y1 - y0, x1 - x0)
        path = skia.Path()
        path.moveTo(xe, ye)
        path.lineTo(xe - 26 * math.cos(ang - .45), ye - 26 * math.sin(ang - .45))
        path.lineTo(xe - 26 * math.cos(ang + .45), ye - 26 * math.sin(ang + .45))
        path.close()
        c.drawPath(path, paint(rgb))


def sc_flow(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    steps = s.get("steps") or []
    n = len(steps)
    if not n:
        return
    times = [_bt(ctx, i + 1, .8 + i) for i in range(n)]
    cur = max([i for i, tt in enumerate(times) if t >= tt] or [-1])
    if PORTRAIT:
        x, ya, yb = 190, 600, 1440
        ys = [ya + i * (yb - ya) / max(1, n - 1) for i in range(n)]
        pts = [(x, y) for y in ys]
        r0 = 58
    else:
        y = 520
        xs = [200 + i * (W - 400) / max(1, n - 1) for i in range(n)] if n > 1 else [W / 2]
        pts = [(x, y) for x in xs]
        r0 = 72
    for i in range(n - 1):
        k = ease_io(p(t, times[i + 1] - .45, .45)) if i + 1 <= cur + 1 else 0
        if k > 0:
            (ax, ay), (bx, by) = pts[i], pts[i + 1]
            dx, dy = (0, r0 + 8) if PORTRAIT else (r0 + 8, 0)
            c.drawLine(ax + dx, ay + dy, ax + dx + (bx - ax - 2 * dx) * k, ay + dy + (by - ay - 2 * dy) * k,
                       paint(ac, .55, stroke=6))
    sp = (W - 400) / max(1, n - 1) if n > 1 else 600
    for i, st in enumerate(steps):
        t0 = times[i]
        if t < t0 - .05:
            continue
        px, py = pts[i]
        r = r0 * (1.08 if i == cur else 1)
        if i == cur:
            ph = (t * .8) % 1
            c.drawCircle(px, py, r + 10 + 40 * ph, paint(ac, .3 * (1 - ph), stroke=4))
        badge(c, st["icon"], px, py, r, ac, t0, t)
        num = font("Bold", 24)
        k = ease_out(p(t, t0 + .2, .4))
        c.drawCircle(px + r * .72, py - r * .72, 22 * ease_back(k), paint(INK))
        if k > 0:
            ns = str(i + 1)
            c.drawString(ns, px + r * .72 - tw(ns, num) / 2, py - r * .72 + 9, num, paint((255, 255, 255), k))
        col = INK if i == cur else MUTED
        if PORTRAIT:
            mw = W - px - r0 - 100
            f, lines = fit(st["label"], "SemiBold", 40, mw, 2, 26)
            hh = len(lines) * f.getSize() * 1.15
            kinetic(c, st["label"], px + r0 + 40, py - hh / 2 + f.getSize() * .85, f, col, t0 + .25, t, mw,
                    lines=lines, stagger=.03, rise=14, lh=1.15)
        else:
            mw = min(sp - 30, 330)
            f, lines = fit(st["label"], "SemiBold", 32, mw, 3, 22)
            kinetic(c, st["label"], px - mw / 2, py + 150, f, col, t0 + .25, t, mw, center=True, lines=lines,
                    stagger=.03, rise=14)


def sc_drivers(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    items = s.get("items") or []
    n = len(items)
    mx = L("mx")
    top, bottom = (620, 1500) if PORTRAIT else (330, 880)
    gap = min(260 if PORTRAIT else 170, (bottom - top) / max(1, n))
    tname = ctx["F"]["label_l"]
    for i, d in enumerate(items):
        t0 = _bt(ctx, i + 2, 1 + i)
        k = ease_out(p(t, t0, .5))
        if k <= 0:
            continue
        y = top + i * gap
        h = gap - 26
        shadow_card(c, mx, y, W - 2 * mx, h, 22, k)
        if d["clear"]:
            lab, ic = ("goes up" if d["up"] else "goes down"), ("trending-up" if d["up"] else "trending-down")
        else:
            lab, ic = "no clear link", "circle-help"
        col = ac if d["clear"] else GREY
        if PORTRAIT:
            r = 38
            cy1, cy2 = y + h * .3, y + h * .72
            badge(c, icon_for(d["name"], "activity"), mx + 30 + r, cy1, r, ac, t0 + .05, t, solid=False)
            f, lines = fit(d["name"], "SemiBold", 34, W - 2 * mx - 160, 1, 22)
            kinetic(c, d["name"], mx + 2 * r + 50, cy1 + 12, f, INK, t0 + .1, t, W, lines=lines, rise=10)
            ka = ease_io(p(t, t0 + .5, .8))
            _arrow(c, mx + 40, cy2, mx + 360, cy2, col, ka, dashed=not d["clear"])
            _chip(c, lab, mx + 200, cy2 - 21, ac if d["clear"] else MUTED, p(t, t0 + 1.2, .45), icon=ic, fsize=22)
            badge(c, ctx["icon"], mx + 420, cy2, r, ac, t0 + 1.1, t, solid=d["clear"])
            c.drawString(tname, mx + 420 + r + 20, cy2 + 11, font("SemiBold", 32), paint(INK, ease_out(p(t, t0 + 1.2, .4))))
        else:
            cy = y + h / 2
            badge(c, icon_for(d["name"], "activity"), 170, cy, h * .3, ac, t0 + .05, t, solid=False)
            f, lines = fit(d["name"], "SemiBold", 34, 520, 2, 24)
            kinetic(c, d["name"], 240, cy - (len(lines) - 1) * 21 + 12, f, INK, t0 + .1, t, 520, lines=lines, rise=10)
            ka = ease_io(p(t, t0 + .5, .8))
            _arrow(c, 800, cy, 1250, cy, col, ka, dashed=not d["clear"])
            _chip(c, lab, 1025, cy - 78, ac if d["clear"] else MUTED, p(t, t0 + 1.2, .45), icon=ic, fsize=24)
            badge(c, ctx["icon"], 1330, cy, h * .3, ac, t0 + 1.1, t, solid=d["clear"])
            c.drawString(tname, 1330 + h * .3 + 24, cy + 11, font("SemiBold", 30), paint(INK, ease_out(p(t, t0 + 1.2, .4))))


def sc_race(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    board = s.get("board") or []
    n = len(board)
    if not n:
        return
    top, bottom = (660, 1460) if PORTRAIT else (310, 860)
    gap = (bottom - top) / n
    bh = min(48, gap * .62)
    xl, xr = (330, W - 190) if PORTRAIT else (480, W - 420)
    emax = max(e for _, e in board) or 1
    t_win = _bt(ctx, 2, 6)
    t_bench = _bt(ctx, 3, T)
    c.drawString("average error on unseen years (shorter is better)", xl, top - 22, font("Regular", 24),
                 paint(MUTED, ease_out(p(t, .6, .5))))
    for i, (name, e) in enumerate(board):
        y = top + i * gap
        t0 = _bt(ctx, 0) + .8 + i * .18
        k = ease_out(p(t, t0, 1.1))
        win = i == 0
        bench = name == "Simple trend"
        if win:
            hk = ease_out(p(t, t_win, .5))
            if hk > 0:
                rrect(c, L("mx") - 16, y - (gap - bh) / 2 + 2, (W - 2 * L("mx") + 32) * hk, gap - 4, 16, paint(ac, .10))
        fn = font("Bold" if win else "Regular", 28 if PORTRAIT else 30)
        c.drawString(name, xl - 22 - tw(name, fn), y + bh / 2 + 10, fn, paint(INK if win else MUTED, ease_out(p(t, t0 - .2, .4))))
        w = max(10, (xr - xl) * e / emax) * k
        col = ac if win else ((150, 146, 138) if bench and t >= t_bench else GREY)
        rrect(c, xl, y, w, bh, 10, paint(col))
        lab = f"{e * k:.2f}%" if e < 10 else f"{e * k:.1f}%"
        c.drawString(lab, xl + w + 14, y + bh / 2 + 10, font("Bold", 28), paint(INK, min(1, k * 1.4)))
        if win:
            cx, cy, anc = (W / 2, top - 150, "center") if PORTRAIT else (W - 96, y + bh / 2 - 29, "right")
            _chip(c, f"Winner: {name}" if PORTRAIT else "Winner", cx, cy, ac, p(t, t_win + .2, .5), icon="trophy",
                  fsize=28 if PORTRAIT else 26, anchor=anc)
        if bench and not PORTRAIT:
            _chip(c, "Just extend the trend", W - 96, y + bh / 2 - 26, MUTED, p(t, t_bench, .5), fsize=22, anchor="right")


def sc_solutions(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    top = heading(c, s["heading"], t) + 10
    items = s.get("items") or []
    n = len(items)
    if not n:
        return
    gap = 22
    mx = L("mx")
    top += 30 if PORTRAIT else 0
    gap = 24 if PORTRAIT else 18
    h = min(230 if PORTRAIT else 140, ((L("bottom") - 10 if PORTRAIT else 860) - top - gap * (n - 1)) / n)
    times = [_bt(ctx, i + 1, 1 + i) for i in range(n)]
    cur = max([i for i, tt in enumerate(times) if t >= tt] or [-1])
    for i, (it, t0) in enumerate(zip(items, times)):
        k = ease_out(p(t, t0, .6))
        if k <= 0:
            continue
        y = top + i * (h + gap)
        x = mx + 90 * (1 - k)
        shadow_card(c, x, y, W - 2 * mx, h, 22, k)
        if i == cur:
            rrect(c, x, y, W - 2 * mx, h, 22, paint(ac, .9 * ease_out(p(t, t0 + .2, .4)), stroke=3))
        r = min(40, h * .22 if PORTRAIT else h * .3)
        badge(c, icon_for(it["short"], "") or icon_for(it["say"], "lightbulb"), x + 40 + r, y + h / 2, r, ac, t0 + .1, t)
        tx = x + 2 * r + 80
        has_b = bool(it.get("because"))
        if PORTRAIT:
            mw = W - mx - tx - 30
            f, ls = fit(it["short"], "Bold", 38, mw, 2, 26)
            yy = kinetic(c, it["short"], tx, y + 62, f, INK, t0 + .15, t, mw, lines=ls, stagger=.03, rise=12, lh=1.1)
            if has_b:
                fb, lb = fit("Because: " + it["because"], "Regular", 28, mw, 2, 20)
                kb = ease_out(p(t, t0 + .5, .5))
                kinetic(c, "", tx, yy + 4, fb, MUTED, t0 + .5, t, mw, lines=lb, stagger=.01, rise=6, lh=1.15)
            continue
        f = font("Bold", 38 if h > 120 else 32)
        ty = y + h / 2 + (-8 if has_b else 13)
        kinetic(c, it["short"], tx, ty, f, INK, t0 + .15, t, W, stagger=.03, rise=12)
        if has_b:
            fb = font("Regular", 27 if h > 120 else 24)
            kb = ease_out(p(t, t0 + .5, .5))
            lab = "Because: "
            c.drawString(lab, tx, ty + 44, font("Bold", fb.getSize()), paint(ac, kb))
            c.drawString(it["because"], tx + tw(lab, font("Bold", fb.getSize())), ty + 44, fb, paint(MUTED, kb))


def sc_forecast(c, ctx, s, t, T):
    ac, F, ser = ctx["accent"], ctx["F"], ctx["series"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    f = F["forecast"]
    yrs, vals = ser["years"], ser["values"]
    path = f.get("path") or []
    fy = [yrs[-1]] + [q["year"] for q in path]
    fm = [vals[-1]] + [q["mean"] for q in path]
    flo = [vals[-1]] + [q["lo95"] for q in path]
    fhi = [vals[-1]] + [q["hi95"] for q in path]
    allv = vals + flo + fhi
    lo, hi = min(allv), max(allv)
    pad = (hi - lo) * .2 or abs(hi) * .1 or 1
    lo, hi = lo - pad, hi + pad
    if lo < 0 <= min(allv):
        lo = 0
    x0, y0, x1, y1 = L("chart")
    xa, xb = yrs[0], fy[-1]
    X = lambda yr: x0 + (yr - xa) / (xb - xa) * (x1 - x0)
    Y = lambda v: y1 - (v - lo) / (hi - lo) * (y1 - y0)
    _axes(c, t, x0, y0, x1, y1, lo, hi, F["unit"], [xa, xb])
    kh = ease_io(p(t, .3, 1.4))
    pts = [(X(a), Y(b)) for a, b in zip(yrs, vals)]
    drawn, _ = _partial(pts, kh)
    if len(drawn) > 1:
        line = skia.Path()
        line.moveTo(*drawn[0])
        for q in drawn[1:]:
            line.lineTo(*q)
        c.drawPath(line, paint(INK, 1, stroke=5))
    kn = ease_out(p(t, .9, .5))
    if kn > 0:
        c.drawLine(X(yrs[-1]), y0, X(yrs[-1]), y0 + (y1 - y0) * kn, paint(MUTED, .5, stroke=2))
        fl = font("SemiBold", 24)
        c.drawString("today", X(yrs[-1]) + 12, y0 + 24, fl, paint(MUTED, kn))
    tb = _bt(ctx, 2, T)
    kb = ease_out(p(t, tb, 1.0))
    if kb > 0 and len(fy) > 1:
        band = skia.Path()
        band.moveTo(X(fy[0]), Y(fhi[0]))
        for a, b in zip(fy[1:], fhi[1:]):
            band.lineTo(X(a), Y(b))
        for a, b in zip(reversed(fy), reversed(flo)):
            band.lineTo(X(a), Y(b))
        band.close()
        c.drawPath(band, paint(ac, .2 * kb))
    tf = _bt(ctx, 1, 2)
    kf = ease_io(p(t, tf, 2.2))
    fpts = [(X(a), Y(b)) for a, b in zip(fy, fm)]
    dr, head = _partial(fpts, kf)
    if kf > 0 and len(dr) > 1:
        line = skia.Path()
        line.moveTo(*dr[0])
        for q in dr[1:]:
            line.lineTo(*q)
        pt = paint(ac, 1, stroke=7)
        pt.setPathEffect(skia.DashPathEffect.Make([22, 14], -t * 40))
        c.drawPath(line, pt)
        c.drawCircle(head[0], head[1], 18 + 4 * math.sin(t * 6), paint(ac, .2))
        c.drawCircle(head[0], head[1], 9, paint(ac))
    _chip(c, f"{fm[-1]:.1f}%" if F["unit"].startswith("%") else fmtv(fm[-1], F["unit"], True), fpts[-1][0],
          fpts[-1][1] - 100, ac, p(t, tf + 2.2, .5), fsize=34, anchor="right")
    _chip(c, f"{fy[-1]}", fpts[-1][0], y1 + 10, INK, p(t, tf + 2.2, .5), fsize=22, anchor="right")


def sc_goal(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    g = s["goal"]
    target = (1 - g["goal_value"] / g["base_value"]) * 100 if g.get("base_value") else 45
    ach, proj = g["reduction_achieved_pct"], g["projected_reduction_pct"]
    vmax = max(target, proj, ach) * 1.2
    x0, x1, y = (110, W - 110, 900) if PORTRAIT else (200, W - 200, 600)
    X = lambda v: x0 + (x1 - x0) * v / vmax
    f = font("SemiBold", 30)
    fdesc, ld = fit(g["description"].split(":")[-1].strip(), "Regular", 36 if PORTRAIT else 34, x1 - x0, 3, 24)
    kinetic(c, "", x0, 600 if PORTRAIT else 360, fdesc, MUTED, .8, t, x1 - x0, lines=ld, stagger=.02)
    rrect(c, x0, y - 30, x1 - x0, 60, 30, paint((226, 222, 214)))
    kp = ease_out(p(t, _bt(ctx, 2, 3), 1.4))
    if kp > 0:
        rrect(c, x0, y - 30, max(60, X(proj) - x0) * kp, 60, 30, paint(ac, .3))
    ka = ease_out(p(t, _bt(ctx, 1, 2), 1.4))
    if ka > 0:
        rrect(c, x0, y - 30, max(60, (X(ach) - x0) * ka), 60, 30, paint(ac))
        c.drawString(f"{ach * ka:.1f}% cut so far", x0 + 10, y + 90, f, paint(INK, min(1, ka * 2)))
    if kp > 0:
        lab = f"{proj:.1f}% expected by {g['goal_year']}"
        c.drawString(lab, min(max(x0, X(proj) - tw(lab, f) / 2), x1 - tw(lab, f)), y - 60, f, paint(ac, kp))
    kt = ease_back(p(t, .9, .6))
    if kt > 0:
        xt = X(target)
        c.drawLine(xt, y - 110, xt, y + 50, paint(INK, 1, stroke=4))
        draw_icon(c, "flag", xt + 22, y - 118, 44, BAD, 1, min(1, kt))
        lab = f"Target: {target:.0f}% cut by {g['goal_year']}"
        fb = font("Bold", 30)
        c.drawString(lab, min(max(x0, xt - tw(lab, fb) / 2), x1 - tw(lab, fb)), y + 170 - 50 + (60 if PORTRAIT else 0),
                     fb, paint(INK, min(1, kt)))
    kv = p(t, _bt(ctx, 3, T), .5)
    _chip(c, "On track" if g["on_track"] else "Not on track", W / 2, 1300 if PORTRAIT else 760,
          GOOD if g["on_track"] else BAD, kv,
          icon="circle-check" if g["on_track"] else "circle-x", fsize=40)


def sc_kaya(c, ctx, s, t, T):
    ac = ctx["accent"]
    kicker(c, s.get("kicker", ""), t, ac)
    heading(c, s["heading"], t)
    parts = s.get("parts") or []
    n = len(parts)
    span = max(abs(v) for _, v in parts) or 1
    lo = min(0, min(v for _, v in parts))
    hi = max(0, max(v for _, v in parts))
    y0, y1 = (700, 1260) if PORTRAIT else (340, 800)
    Y = lambda v: y1 - (v - lo) / (hi - lo) * (y1 - y0)
    zero = Y(0)
    m = L("mx")
    c.drawLine(m, zero, W - m, zero, paint(MUTED, ease_out(p(t, .5, .6)), stroke=2))
    bw = min(230, (W - 2 * m) / n - 50)
    xs = [m + 30 + i * (W - 2 * m - 60 - bw) / max(1, n - 1) for i in range(n)]
    c.drawString("Million tonnes of CO2 added (+) or removed (−)", m, y0 - 40, font("Regular", 24),
                 paint(MUTED, ease_out(p(t, .6, .5))))
    for i, (name, v) in enumerate(parts):
        t0 = _bt(ctx, i + 1, 1 + i)
        k = ease_out(p(t, t0, .9))
        col = BAD if v > 0 else GOOD
        top, bot = (Y(v * k), zero) if v > 0 else (zero, Y(v * k))
        if k > 0:
            rrect(c, xs[i], top, bw, max(2, bot - top), 12, paint(col))
            lab = f"{'+' if v > 0 else '−'}{abs(v * k):,.0f}"
            fv = font("Bold", 34 if PORTRAIT else 40)
            c.drawString(lab, xs[i] + (bw - tw(lab, fv)) / 2, (top - 16) if v > 0 else (bot + 48), fv, paint(INK))
        f, lines = fit(name, "SemiBold", 28 if PORTRAIT else 30, bw + 40, 3, 20)
        kinetic(c, name, xs[i] - 20, y1 + (100 if lo < 0 else 60), f, INK, t0 - .1, t, bw + 40, center=True,
                lines=lines, rise=10)


def sc_end(c, ctx, s, t, T):
    ac = ctx["accent"]
    by, ky, hy, cy, side = (520, 700, 810, 1540, 70) if PORTRAIT else (250, 400, 490, 820, 180)
    pulse = 1 + .03 * math.sin(t * 2)
    c.drawCircle(W / 2, by, 120 * ease_back(p(t, .1, .6)) * pulse, paint(ac, .10))
    badge(c, ctx["icon"], W / 2, by, 84, ac, .15, t)
    kicker_txt = (s.get("kicker") or "").upper()
    fk = font("Bold", 28)
    c.drawString(kicker_txt, (W - tw(kicker_txt, fk)) / 2, ky, fk, paint(ac, ease_out(p(t, .3, .5))))
    f, lines = fit(s["heading"], "Bold", 62, W - 2 * side, 7 if PORTRAIT else 4, 40)
    kinetic(c, s["heading"], side, hy, f, INK, .5, t, W - 2 * side, lh=1.22, center=True, lines=lines, stagger=.045)
    _chip(c, "Full paper and data: in the study folder" if PORTRAIT else
          "Full paper, data and code: in this study's folder", W / 2, cy, INK, p(t, _bt(ctx, 1, 4), .5),
          icon="file-text", fsize=26 if PORTRAIT else 28)


SCENES = {"title": sc_title, "statement": sc_statement, "points": sc_points, "stats": sc_stats, "flow": sc_flow,
          "drivers": sc_drivers, "race": sc_race, "solutions": sc_solutions, "goal": sc_goal, "end": sc_end}
CHARTS = {"trend": sc_trend, "compare": sc_compare, "forecast": sc_forecast, "kaya": sc_kaya}


def draw_scene(c, ctx, s, t, T):
    if s["kind"] == "chart":
        fn = CHARTS.get(s["chart"])
        if fn:
            return fn(c, ctx, s, t, T)
    fn = SCENES.get(s["kind"])
    if fn:
        return fn(c, ctx, s, t, T)
    # fallback: heading + points
    return sc_points(c, ctx, s, t, T)


# ------------------------------------------------------------------ frame + encode
def make_ctx(script, tl, i):
    sc = tl["scenes"][i]
    dom = script.get("domain", "")
    return {"accent": ACCENTS.get(dom, (91, 75, 183)), "icon": DOMAIN_ICON.get(dom, "lightbulb"),
            "title": script["title"], "author": script.get("author", ""), "F": script["findings"],
            "series": script.get("series") or {}, "beats": sc["beats"]}


def render_frame(c, script, tl, tg, captions=True):
    scenes = tl["scenes"]
    i = max(j for j, s in enumerate(scenes) if s["start"] <= tg or j == 0)
    i = min(i, len(scenes) - 1)
    sc = scenes[i]
    ctx = make_ctx(script, tl, i)
    t = tg - sc["start"]
    background(c, tg, ctx["accent"])
    z = 1 + .035 * ease_io(t / sc["dur"])
    c.save()
    c.translate(W / 2, H * .45)
    c.scale(z, z)
    c.translate(-W / 2, -H * .45)
    draw_scene(c, ctx, script["scenes"][i], t, sc["dur"])
    c.restore()
    header(c, ctx, i, (i + min(1, t / sc["dur"])) / len(scenes))
    cue = next((q for q in tl["cues"] if q[0] - .15 <= tg < q[1] + .35), None)
    if captions and cue and not (i > 0 and t < WIPE / 2) and not (i < len(scenes) - 1 and sc["dur"] - t < WIPE / 2):
        caption(c, cue, tg, ctx["accent"])
    # wipe across scene boundaries
    for j in range(1, len(scenes)):
        b = scenes[j]["start"]
        if abs(tg - b) < WIPE / 2:
            nxt = ACCENTS.get(script.get("domain", ""), (91, 75, 183))
            wipe(c, (tg - b) / WIPE + .5, nxt)


def render_scene_file(args):
    script, tl, i, out, fmt = args
    set_format(fmt)
    sc = tl["scenes"][i]
    n = int(round(sc["dur"] * FPS))
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    tmp = Path(out).with_name(Path(out).stem + ".part.mp4")
    cmd = ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS),
           "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
           "-g", str(FPS * 2), str(tmp)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for k in range(n):
        tg = sc["start"] + k / FPS
        render_frame(c, script, tl, tg)
        proc.stdin.write(surf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"ffmpeg failed on scene {i}")
    tmp.rename(out)
    return out


def still(script, tl, tg, out: Path, fmt: str = "landscape", captions=True):
    set_format(fmt)
    surf = skia.Surface(W, H)
    render_frame(surf.getCanvas(), script, tl, tg, captions)
    surf.makeImageSnapshot().save(str(out), skia.kPNG)


# ------------------------------------------------------------------ timeline (narration drives the animation)
LEAD, GAP, TAIL = 0.65, 0.35, 0.7


def build_timeline(script, voice):
    """Synthesise each sentence, then lay scenes and sentence beats on one clock."""
    import numpy as np
    from .voice import RATE
    scenes, cues, chunks, t0 = [], [], [], 0.0
    for s in script["scenes"]:
        clips = [voice.say(x) for x in s["say"]]
        parts = [np.zeros(int(RATE * LEAD), np.float32)]
        beats = []
        for j, a in enumerate(clips):
            st = sum(len(q) for q in parts) / RATE
            beats.append((st, st + len(a) / RATE))
            cues.append((t0 + st, t0 + st + len(a) / RATE, s["say"][j]))
            parts += [a, np.zeros(int(RATE * (TAIL if j == len(clips) - 1 else GAP)), np.float32)]
        audio = np.concatenate(parts)
        nf = int(np.ceil(len(audio) / RATE * FPS))
        audio = np.concatenate([audio, np.zeros(int(round(nf / FPS * RATE)) - len(audio), np.float32)])
        scenes.append({"start": t0, "dur": nf / FPS, "beats": beats})
        chunks.append(audio)
        t0 += nf / FPS
    return {"scenes": scenes, "cues": cues, "duration": t0}, np.concatenate(chunks)
