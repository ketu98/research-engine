"""Plain-language explainer videos for every study, as animated infographics.

For research/<domain>/<topic>/<run>/ it writes explainers/<domain>/<topic>/<run>/:
  explainer.mp4            1920x1080 landscape (YouTube), narrated, with word-by-word captions
  explainer_vertical.mp4   1080x1920 portrait (Shorts, Reels, phones), same narration
  captions.srt             subtitles
  script.md / script.json  the narration and the verified findings it uses
  thumbnail.png, thumbnail_vertical.png
  paper.pdf                copy of the paper
  README.md
"""
from __future__ import annotations

import datetime as dt
import logging
import os
import shutil
import subprocess
import tempfile
from pathlib import Path

from .. import storage
from . import audio, motion
from . import script as script_mod
from .voice import Voice, write_wav

log = logging.getLogger(__name__)

FORMATS = {"landscape": ("explainer.mp4", "thumbnail.png"),
           "portrait": ("explainer_vertical.mp4", "thumbnail_vertical.png")}


def explainer_root(cfg: dict) -> Path:
    ex = cfg.get("explainer") or {}
    return Path(ex.get("output_root") or Path(cfg["output_root"]).parent / "explainers")


def out_dir_for(run: Path, cfg: dict) -> Path:
    rel = Path(run).resolve().relative_to(Path(cfg["output_root"]).resolve())
    return explainer_root(cfg) / rel


def make(run: Path, cfg: dict, llm=None, force: bool = False) -> Path | None:
    run = Path(run).resolve()
    ex_cfg = cfg.get("explainer") or {}
    if ex_cfg.get("enabled", True) is False:
        return None
    if not shutil.which("ffmpeg"):
        log.warning("ffmpeg not found: skipping the explainer video")
        return None
    formats = [f for f in ex_cfg.get("formats", list(FORMATS)) if f in FORMATS]
    out = out_dir_for(run, cfg)
    if not force and all((out / FORMATS[f][0]).exists() for f in formats):
        log.info("Explainer already exists: %s", out)
        return out
    out.mkdir(parents=True, exist_ok=True)
    sc = script_mod.build(run, llm, author=(cfg.get("author") or {}).get("name", "the author"))
    script_mod.save(sc, out / "script.json")
    (out / "script.md").write_text(script_mod.to_markdown(sc), encoding="utf-8")
    voice = Voice(ex_cfg.get("voice", "en-us-libritts-high"), float(ex_cfg.get("speed", 1.0)), ex_cfg.get("speaker"))
    tl, narration = motion.build_timeline(sc, voice)
    pops = [s["start"] + b[0] for s in tl["scenes"] for b in s["beats"][1:]]
    mixed = audio.mix(narration, [s["start"] for s in tl["scenes"][1:]], pops)
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        write_wav(tmp / "audio.wav", mixed)
        for fmt in formats:
            video, thumb = FORMATS[fmt]
            silent = _render(sc, tl, fmt, tmp)
            part = out / (Path(video).stem + ".part.mp4")
            _run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(tmp / "audio.wav"), "-map", "0:v",
                  "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000",
                  "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", str(part)])
            part.replace(out / video)
            motion.still(sc, tl, max(0.1, tl["scenes"][0]["dur"] - motion.WIPE), out / thumb, fmt, captions=False)
    (out / "captions.srt").write_text(_srt(tl["cues"]), encoding="utf-8")
    pdf = run / "paper" / "paper.pdf"
    if pdf.exists():
        shutil.copy2(pdf, out / "paper.pdf")
    (out / "README.md").write_text(_readme(sc, run, out, tl["duration"], voice, formats), encoding="utf-8")
    rel = out.resolve().relative_to(explainer_root(cfg).resolve().parent).as_posix()
    storage.update_manifest(run, explainer=rel)
    _link_in_study_readme(run, rel)
    rebuild_index(explainer_root(cfg), Path(cfg["output_root"]))
    log.info("Explainer videos: %s (%.0f s, %s)", out, tl["duration"], ", ".join(formats))
    return out


def _render(sc, tl, fmt, tmp: Path) -> Path:
    """Encode every scene in parallel, then join them without re-encoding."""
    from multiprocessing import get_context
    jobs = [(sc, tl, i, str(tmp / f"{fmt}_{i:02d}.mp4"), fmt) for i in range(len(tl["scenes"]))]
    n = max(1, min(len(jobs), os.cpu_count() or 1))
    with get_context("spawn").Pool(n) as pool:
        files = pool.map(motion.render_scene_file, jobs)
    lst = tmp / f"{fmt}_list.txt"
    lst.write_text("".join(f"file '{Path(f).as_posix()}'\n" for f in files))
    silent = tmp / f"{fmt}_silent.mp4"
    _run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(silent)])
    return silent


def _link_in_study_readme(run: Path, rel: str):
    readme = run / "README.md"
    if not readme.exists():
        return
    txt = readme.read_text(encoding="utf-8")
    if "explainer video" in txt.lower():
        return
    line = (f"- [Plain-language explainer video]({'../' * 4}{rel}/README.md): "
            "a narrated video for non-specialists, with captions")
    anchor = "- `paper/paper.docx`: editable Word version"
    if anchor in txt:
        readme.write_text(txt.replace(anchor, anchor + "\n" + line, 1), encoding="utf-8")


def _run(cmd):
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        raise RuntimeError(f"ffmpeg failed: {p.stderr[-1500:]}")


def _ts(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def _srt(cues) -> str:
    return "\n".join(f"{i}\n{_ts(a)} --> {_ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(cues, 1))


def _readme(sc, run: Path, out: Path, secs: float, voice, formats=("landscape",)) -> str:
    rel_study = Path(*([".."] * 4)) / "research" / run.relative_to(run.parents[2])
    F = sc["findings"]
    L = [f"# {sc['title']}", "", f"A plain-language video explainer of the paper **{sc['paper_title']}**.", "",
         "[![Explainer video](thumbnail.png)](explainer.mp4)", "",
         f"- **Video (landscape, 16:9):** [explainer.mp4](explainer.mp4) ({int(secs // 60)} min {int(secs % 60)} s, "
         "animated, with captions)"]
    if "portrait" in formats:
        L.append("- **Video (vertical, 9:16, for phones):** [explainer_vertical.mp4](explainer_vertical.mp4)")
    L += [
         "- **Subtitles:** [captions.srt](captions.srt)",
         "- **Read instead of watch:** [script.md](script.md)",
         "- **The paper:** [paper.pdf](paper.pdf)",
         f"- **Full study (data, code, notebook):** [{run.name}]({rel_study.as_posix()})", "",
         "## In one minute", ""]
    L += [f"- {x}" for x in script_mod.findings_text(F)]
    L += ["", "---", f"_Every number in the video is taken from the study's analysis results. "
                     f"{voice.license_note}. Generated {dt.date.today().isoformat()}._", ""]
    return "\n".join(L)


def rebuild_index(ex_root: Path, research_root: Path):
    """explainers/README.md: every explainer, newest first."""
    ex_root = Path(ex_root)
    rows = []
    for r in storage.all_runs(research_root):
        d = ex_root / r["_path"]
        if (d / "explainer.mp4").exists():
            rows.append((r.get("created", ""), r))
    rows.sort(key=lambda x: x[0], reverse=True)
    L = ["# Explainer videos", "",
         "Plain-language video explainers of every study in [research/](../research), for readers with no "
         "technical background. Each folder has the video (with captions), subtitles, the script and the paper.",
         "", f"_{len(rows)} explainers. Auto-updated after every run._", ""]
    for created, r in rows:
        p = r["_path"]
        title = (storage.read_json(ex_root / p / "script.json", {}) or {}).get("title") or r.get("title")
        L += [f"### [{title}]({p}/README.md)", "",
              f"`{r.get('domain')}` · {created[:10]} · [Watch]({p}/explainer.mp4) · "
              + (f"[Vertical]({p}/explainer_vertical.mp4) · " if (ex_root / p / "explainer_vertical.mp4").exists() else "")
              + f"[Captions]({p}/captions.srt) · "
              f"[Script]({p}/script.md) · [Paper]({p}/paper.pdf)", ""]
    ex_root.mkdir(parents=True, exist_ok=True)
    (ex_root / "README.md").write_text("\n".join(L), encoding="utf-8")
