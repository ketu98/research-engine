"""Slides for the explainer video: big, simple charts (matplotlib) and 1920x1080 frames (Pillow)."""
from __future__ import annotations

import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FONT_DIR = Path(__file__).resolve().parent.parent / "render" / "assets" / "fonts"
BG = (246, 244, 239)
INK = (29, 29, 31)
MUTED = (107, 107, 112)
CARD = (255, 255, 255)
ACCENTS = {"water": (31, 111, 178), "climate-energy": (46, 125, 79), "public-health": (192, 57, 43),
           "economy": (176, 112, 20), "education": (122, 75, 176)}
CAPTION_TOP = 950


def accent(domain: str):
    return ACCENTS.get(domain, (91, 75, 183))


def font(weight: str, size: int):
    f = {"regular": "Inter-Regular.otf", "semibold": "Inter-SemiBold.otf", "bold": "Inter-Bold.otf"}[weight]
    try:
        return ImageFont.truetype(str(FONT_DIR / f), size)
    except OSError:
        return ImageFont.load_default(size)


def _hex(c):
    return "#%02x%02x%02x" % c


# ------------------------------------------------------------------ charts
def _mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib import font_manager
    for f in FONT_DIR.glob("*.otf"):
        font_manager.fontManager.addfont(str(f))
    plt.rcParams.update({"font.family": "Inter", "font.size": 22, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#9a9a9f", "axes.labelcolor": _hex(INK),
                         "xtick.color": _hex(MUTED), "ytick.color": _hex(MUTED), "axes.grid": True,
                         "grid.color": "#dcd9d2", "grid.linewidth": 1, "axes.axisbelow": True,
                         "figure.facecolor": _hex(BG), "axes.facecolor": _hex(BG), "savefig.facecolor": _hex(BG)})
    return plt


def _fmt_axis(v, unit):
    if unit.startswith("%"):
        return f"{v:.0f}%"
    if abs(v) >= 1e12:
        return f"{v / 1e12:.0f}T"
    if abs(v) >= 1e9:
        return f"{v / 1e9:.0f}B"
    if abs(v) >= 1e6:
        return f"{v / 1e6:.0f}M"
    if abs(v) >= 100:
        return f"{v:,.0f}"
    return f"{v:.3g}"


def _unit_label(unit: str) -> str:
    return {"Mt CO2": "million tonnes of CO2", "Mt CO2e": "million tonnes of CO2e", "int-$": "international $",
            "persons": "people"}.get(unit, unit)


def chart_trend(script, out: Path, size=(16.8, 7.0)):
    plt = _mpl()
    from matplotlib.ticker import FuncFormatter
    s, F = script["series"], script["findings"]
    ac = _hex(accent(script["domain"]))
    fig, ax = plt.subplots(figsize=size, dpi=100)
    ax.plot(s["years"], s["values"], color=ac, lw=5, solid_capstyle="round")
    ax.fill_between(s["years"], s["values"], min(s["values"]) - 0.08 * (max(s["values"]) - min(s["values"]) + 1e-9),
                    color=ac, alpha=0.08)
    rising = s["values"][-1] >= s["values"][0]
    for x, y, ha, up in ((s["years"][0], s["values"][0], "left", not rising),
                         (s["years"][-1], s["values"][-1], "right", rising)):
        ax.scatter([x], [y], s=160, color=ac, zorder=5, edgecolor="white", linewidth=3)
        ax.annotate(_fmt_axis(y, F["unit"]) if not F["unit"].startswith("%") else f"{y:.1f}%", (x, y),
                    xytext=(0, 24 if up else -30), textcoords="offset points", ha=ha, va="bottom" if up else "top",
                    fontsize=30, fontweight="bold", color=_hex(INK))
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fmt_axis(v, F["unit"])))
    ax.set_ylabel(_unit_label(F["unit"]), fontsize=20, color=_hex(MUTED))
    ax.grid(axis="x", visible=False)
    ax.margins(x=0.04, y=0.22)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def chart_compare(script, out: Path, size=(16.8, 7.0)):
    plt = _mpl()
    F = script["findings"]
    rows = F["compare"]["rows"]
    ac = _hex(accent(script["domain"]))
    fig, ax = plt.subplots(figsize=size, dpi=100)
    names = [r[0].replace("the ", "") for r in rows][::-1]
    vals = [r[1] for r in rows][::-1]
    cols = [ac if r[2] else "#c9c5bc" for r in rows][::-1]
    bars = ax.barh(names, vals, color=cols, height=0.66)
    for b, v in zip(bars, vals):
        ax.text(b.get_width() + max(vals) * 0.01, b.get_y() + b.get_height() / 2,
                f"{v:.1f}%" if F["unit"].startswith("%") else _fmt_axis(v, F["unit"]),
                va="center", fontsize=24, fontweight="bold", color=_hex(INK))
    for lab in ax.get_yticklabels():
        if lab.get_text() == F["country"].replace("the ", ""):
            lab.set_fontweight("bold")
            lab.set_color(_hex(INK))
    ax.tick_params(axis="y", labelsize=26, length=0)
    ax.grid(axis="y", visible=False)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.spines["left"].set_visible(False)
    ax.set_xlim(0, max(vals) * 1.15)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def chart_forecast(script, out: Path, size=(16.8, 7.0)):
    plt = _mpl()
    from matplotlib.ticker import FuncFormatter
    s, F = script["series"], script["findings"]
    f = F["forecast"]
    ac = _hex(accent(script["domain"]))
    fig, ax = plt.subplots(figsize=size, dpi=100)
    ax.plot(s["years"], s["values"], color=_hex(INK), lw=4, label="Measured")
    path = f["path"]
    if path:
        xs = [s["years"][-1]] + [p["year"] for p in path]
        mean = [s["values"][-1]] + [p["mean"] for p in path]
        lo = [s["values"][-1]] + [p["lo95"] for p in path]
        hi = [s["values"][-1]] + [p["hi95"] for p in path]
        ax.fill_between(xs, lo, hi, color=ac, alpha=0.18, lw=0, label="Likely range")
        ax.plot(xs, mean, color=ac, lw=5, ls=(0, (2, 1.4)), label="Forecast")
        ax.scatter([xs[-1]], [mean[-1]], s=170, color=ac, zorder=5, edgecolor="white", linewidth=3)
        ax.annotate(f"{mean[-1]:.1f}%" if F["unit"].startswith("%") else _fmt_axis(mean[-1], F["unit"]),
                    (xs[-1], mean[-1]), xytext=(-10, 26), textcoords="offset points", ha="right", fontsize=30,
                    fontweight="bold", color=ac)
        ax.axvline(s["years"][-1], color="#b8b4ab", lw=1.5, ls=":")
    ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: _fmt_axis(v, F["unit"])))
    ax.set_ylabel(_unit_label(F["unit"]), fontsize=20, color=_hex(MUTED))
    ax.grid(axis="x", visible=False)
    ax.legend(frameon=False, loc="upper left", fontsize=22, ncol=3)
    ax.margins(x=0.03, y=0.2)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def chart_kaya(script, scene, out: Path, size=(16.8, 7.0)):
    plt = _mpl()
    parts = scene["parts"]
    fig, ax = plt.subplots(figsize=size, dpi=100)
    names = [textwrap.fill(p[0], 16) for p in parts]
    vals = [p[1] for p in parts]
    cols = ["#c0392b" if v > 0 else "#2e7d4f" for v in vals]
    bars = ax.bar(names, vals, color=cols, width=0.6)
    span = max(abs(v) for v in vals)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + (span * 0.03 if v >= 0 else -span * 0.03),
                f"{'+' if v > 0 else '−'}{abs(v):,.0f}", ha="center", va="bottom" if v >= 0 else "top",
                fontsize=30, fontweight="bold", color=_hex(INK))
    ax.axhline(0, color="#6b6b70", lw=1.5)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.text(0, 1.02, "Million tonnes of CO2 added (+) or removed (−)", transform=ax.transAxes, fontsize=20,
            color=_hex(MUTED))
    ax.tick_params(axis="x", labelsize=22, length=0)
    ax.grid(axis="x", visible=False)
    ax.set_ylim(min(0, min(vals)) - span * 0.2, max(0, max(vals)) + span * 0.2)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def make_charts(script, tmp: Path) -> dict:
    out = {}
    for s in script["scenes"]:
        if s["kind"] != "chart":
            continue
        p = tmp / f"chart_{s['id']}.png"
        if s["chart"] == "trend" and script["series"].get("years"):
            chart_trend(script, p)
        elif s["chart"] == "compare":
            chart_compare(script, p)
        elif s["chart"] == "forecast" and script["series"].get("years"):
            chart_forecast(script, p)
        elif s["chart"] == "kaya":
            chart_kaya(script, s, p)
        else:
            continue
        out[s["id"]] = p
    return out


# ------------------------------------------------------------------ frames
def _wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = f"{cur} {w}".strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _fit(draw, text, weight, size, width, max_lines, min_size=28):
    while True:
        f = font(weight, size)
        lines = _wrap(draw, text, f, width)
        if len(lines) <= max_lines or size <= min_size:
            return f, lines[:max_lines] if len(lines) > max_lines else lines
        size -= 4


def _text_block(draw, xy, lines, fnt, fill, spacing=1.22, anchor_center=False, width=None):
    x, y = xy
    lh = int(fnt.size * spacing)
    for ln in lines:
        if anchor_center:
            draw.text((x + (width - draw.textlength(ln, font=fnt)) / 2, y), ln, font=fnt, fill=fill)
        else:
            draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y


def frame(script, scene, idx_scene, n_scenes, beat: int, caption: str, chart: Path | None) -> Image.Image:
    ac = accent(script["domain"])
    im = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(im)
    # header
    d.text((96, 52), "THE RESEARCH, EXPLAINED", font=font("bold", 24), fill=ac)
    tag = script["title"]
    ft = font("regular", 24)
    if d.textlength(tag, font=ft) > 900:
        tag = textwrap.shorten(tag, 70, placeholder="…")
    d.text((W - 96 - d.textlength(tag, font=ft), 52), tag, font=ft, fill=MUTED)
    d.rectangle((96, 92, W - 96, 95), fill=(222, 218, 210))
    d.rectangle((96, 92, 96 + int((W - 192) * (idx_scene + 1) / n_scenes), 95), fill=ac)
    k = scene["kind"]
    top = 140
    if k == "title":
        f, lines = _fit(d, scene["heading"], "bold", 96, W - 360, 3)
        y = 300 if len(lines) < 3 else 250
        y = _text_block(d, (180, y), lines, f, INK, anchor_center=True, width=W - 360)
        d.rectangle((W / 2 - 60, y + 30, W / 2 + 60, y + 36), fill=ac)
        fs, sl = _fit(d, scene["sub"], "regular", 40, W - 460, 3)
        y = _text_block(d, (230, y + 76), sl, fs, MUTED, anchor_center=True, width=W - 460)
        d.text((W / 2 - d.textlength(f"Research by {script['author']}", font=font("semibold", 30)) / 2, y + 40),
               f"Research by {script['author']}", font=font("semibold", 30), fill=INK)
    else:
        if scene.get("kicker"):
            d.text((96, top), scene["kicker"].upper(), font=font("bold", 30), fill=ac)
            top += 52
        if k in ("statement", "end"):
            f, lines = _fit(d, scene["heading"], "bold", 72, W - 300, 5)
            box_h = len(lines) * int(f.size * 1.25) + 120
            y0 = max(top + 20, (CAPTION_TOP + top) / 2 - box_h / 2 - 20)
            d.rounded_rectangle((96, y0, W - 96, y0 + box_h), radius=28, fill=CARD)
            d.rectangle((96, y0 + 28, 108, y0 + box_h - 28), fill=ac)
            _text_block(d, (156, y0 + 60), lines, f, INK, spacing=1.25)
            if k == "end":
                t = "Full paper, data and code: in this study's folder"
                d.text((96, y0 + box_h + 40), t, font=font("semibold", 32), fill=MUTED)
        else:
            f, lines = _fit(d, scene["heading"], "bold", 60, W - 192, 2, min_size=40)
            top = _text_block(d, (96, top), lines, f, INK, spacing=1.15) + 24
        if k == "points":
            pts = scene.get("points") or []
            n_show = (scene.get("reveal") or [len(pts)] * (beat + 1))[beat] if pts else 0
            avail = CAPTION_TOP - 40 - top - (50 if scene.get("note") else 0)
            gap = 22
            h = min(150, (avail - gap * max(0, len(pts) - 1)) / max(1, len(pts)))
            fsz = 40 if h >= 120 else 34
            for i, p in enumerate(pts):
                y = top + i * (h + gap)
                on = i < n_show
                if on:
                    d.rounded_rectangle((96, y, W - 96, y + h), radius=20, fill=CARD)
                else:
                    d.rounded_rectangle((96, y, W - 96, y + h), radius=20, outline=(228, 224, 216), width=2)
                d.ellipse((132, y + h / 2 - 22, 176, y + h / 2 + 22), fill=ac if on else (214, 210, 202))
                d.text((154, y + h / 2), str(i + 1), font=font("bold", 26), fill="white", anchor="mm")
                fp, pl = _fit(d, p, "semibold", fsz, W - 400, 2, min_size=26)
                lh = int(fp.size * 1.2)
                _text_block(d, (210, y + h / 2 - lh * len(pl) / 2), pl, fp, INK if on else (196, 192, 184),
                            spacing=1.2)
            if scene.get("note"):
                fn = font("regular", 26)
                note = textwrap.shorten(scene["note"], 150, placeholder="…")
                d.text((96, CAPTION_TOP - 60), note, font=fn, fill=MUTED)
        elif k == "chart" and chart:
            c = Image.open(chart).convert("RGB")
            maxw, maxh = W - 192, CAPTION_TOP - 20 - top
            r = min(maxw / c.width, maxh / c.height)
            c = c.resize((int(c.width * r), int(c.height * r)), Image.LANCZOS)
            im.paste(c, (int((W - c.width) / 2), int(top)))
        elif k == "number":
            fv = font("bold", 220)
            d.text((96, top - 10), scene["value"], font=fv, fill=ac)
            vx = 96 + d.textlength(scene["value"], font=fv) + 40
            fl, ll = _fit(d, scene["label"], "semibold", 52, W - vx - 96, 2)
            _text_block(d, (vx, top + 70), ll, fl, INK)
            y = top + 280
            for i, p in enumerate(scene.get("points", [])):
                if beat < 2 + i:
                    break
                d.rounded_rectangle((96, y, W - 96, y + 110), radius=20, fill=CARD)
                d.text((140, y + 55), p, font=font("semibold", 40), fill=INK, anchor="lm")
                y += 132
        elif k == "goal":
            g = scene["goal"]
            items = [("Target", f"{g['description'].split(':')[-1].strip()[:1].upper()}"
                                f"{g['description'].split(':')[-1].strip()[1:]}", INK),
                     (f"Achieved by {g['last_year']}", f"{g['reduction_achieved_pct']:.1f}% cut", INK),
                     (f"Expected by {g['goal_year']}", f"{g['projected_reduction_pct']:.1f}% cut", INK),
                     ("Verdict", "On track" if g["on_track"] else "Not on track",
                      (46, 125, 79) if g["on_track"] else (192, 57, 43))]
            y = top
            for i, (lab, val, col) in enumerate(items):
                if beat < i:
                    break
                d.rounded_rectangle((96, y, W - 96, y + 150), radius=20, fill=CARD)
                d.text((140, y + 30), lab.upper(), font=font("bold", 24), fill=MUTED)
                fv, vl = _fit(d, val, "bold", 44, W - 330, 1, min_size=28)
                d.text((140, y + 70), vl[0], font=fv, fill=col)
                y += 170
    # caption
    if caption:
        d.rectangle((0, CAPTION_TOP, W, H), fill=(29, 29, 31))
        fc, cl = _fit(d, caption, "semibold", 38, W - 240, 2, min_size=28)
        lh = int(fc.size * 1.25)
        _text_block(d, (120, CAPTION_TOP + (H - CAPTION_TOP - lh * len(cl)) / 2 - 4), cl, fc, (255, 255, 255),
                    spacing=1.25, anchor_center=True, width=W - 240)
    return im
