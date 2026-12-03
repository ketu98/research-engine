"""Plain-language explainer video for every study.

For research/<domain>/<topic>/<run>/ it writes explainers/<domain>/<topic>/<run>/:
  explainer.mp4   1920x1080 narrated video with burnt-in captions (about 3 minutes)
  captions.srt    subtitles (for YouTube or a video player)
  script.md       the narration as readable text
  script.json     scenes, narration and the verified findings they use
  paper.pdf       copy of the paper the video explains
  README.md
"""
from __future__ import annotations

import datetime as dt
import logging
import shutil
import subprocess
import tempfile
from pathlib import Path

import numpy as np

from .. import storage
from . import script as script_mod
from .visuals import H, W, frame, make_charts
from .voice import RATE, Voice, write_wav

log = logging.getLogger(__name__)

FPS = 30
LEAD, GAP, TAIL, XFADE, DIP = 0.45, 0.32, 0.75, 0.25, 0.25
ENC = ["-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-tune", "stillimage", "-pix_fmt", "yuv420p",
       "-r", str(FPS), "-g", str(FPS * 4)]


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
    out = out_dir_for(run, cfg)
    if (out / "explainer.mp4").exists() and not force:
        log.info("Explainer already exists: %s", out)
        return out
    out.mkdir(parents=True, exist_ok=True)
    sc = script_mod.build(run, llm, author=(cfg.get("author") or {}).get("name", "the author"))
    script_mod.save(sc, out / "script.json")
    (out / "script.md").write_text(script_mod.to_markdown(sc), encoding="utf-8")
    voice = Voice(ex_cfg.get("voice", "en-us-lessac-medium"), float(ex_cfg.get("speed", 1.0)))
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        charts = make_charts(sc, tmp)
        parts, cues, t0 = [], [], 0.0
        n = len(sc["scenes"])
        for i, scene in enumerate(sc["scenes"]):
            clips = [voice.say(s) for s in scene["say"]]
            durs, audio = [], [np.zeros(int(RATE * LEAD), np.float32)]
            for j, c in enumerate(clips):
                last = j == len(clips) - 1
                start = t0 + sum(len(a) for a in audio) / RATE
                audio += [c, np.zeros(int(RATE * (TAIL if last else GAP)), np.float32)]
                cues.append((start, start + len(c) / RATE, scene["say"][j]))
                durs.append(len(c) / RATE + (TAIL if last else GAP) + (LEAD if j == 0 else 0))
            a = np.concatenate(audio)
            frames_n = int(np.ceil(len(a) / RATE * FPS))
            a = np.concatenate([a, np.zeros(int(round(frames_n / FPS * RATE)) - len(a), np.float32)])
            durs[-1] += frames_n / FPS - sum(durs)
            write_wav(tmp / f"{scene['id']}.wav", a)
            pngs = []
            for b, cap in enumerate(scene["say"]):
                p = tmp / f"{scene['id']}_{b:02d}.png"
                frame(sc, scene, i, n, b, cap, charts.get(scene["id"])).save(p)
                pngs.append(p)
            parts.append(_scene_video(pngs, durs, tmp / f"{scene['id']}.mp4"))
            t0 += frames_n / FPS
        _concat(parts, [tmp / f"{s['id']}.wav" for s in sc["scenes"]], tmp, out / "explainer.mp4")
        # a still of the title for thumbnails / README
        frame(sc, sc["scenes"][0], 0, n, 0, "", None).save(out / "thumbnail.png")
    (out / "captions.srt").write_text(_srt(cues), encoding="utf-8")
    pdf = run / "paper" / "paper.pdf"
    if pdf.exists():
        shutil.copy2(pdf, out / "paper.pdf")
    (out / "README.md").write_text(_readme(sc, run, out, t0, voice), encoding="utf-8")
    rel = out.resolve().relative_to(explainer_root(cfg).resolve().parent).as_posix()
    storage.update_manifest(run, explainer=rel)
    _link_in_study_readme(run, rel)
    rebuild_index(explainer_root(cfg), Path(cfg["output_root"]))
    log.info("Explainer video: %s (%.0f s)", out / "explainer.mp4", t0)
    return out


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


def _scene_video(pngs, durs, out: Path) -> Path:
    bg = "0xF6F4EF"
    total = sum(durs)
    cmd = ["ffmpeg", "-y", "-v", "error"]
    for p in pngs:
        cmd += ["-framerate", str(FPS), "-i", str(p)]
    f, last = [], len(pngs) - 1
    for k, d in enumerate(durs):
        dd = d + (XFADE if k < last else 0)
        f.append(f"[{k}:v]format=yuv420p,loop=-1:1,trim=duration={dd:.4f},setpts=PTS-STARTPTS[v{k}]")
    cur, off = "v0", 0.0
    for k in range(1, len(pngs)):
        off += durs[k - 1]
        f.append(f"[{cur}][v{k}]xfade=transition=fade:duration={XFADE}:offset={off:.4f}[x{k}]")
        cur = f"x{k}"
    f.append(f"[{cur}]fade=t=in:st=0:d={DIP}:color={bg},fade=t=out:st={total - DIP:.4f}:d={DIP}:color={bg},"
             f"trim=duration={total:.4f}[out]")
    tmp = out.with_name(out.stem + ".part.mp4")
    _run(cmd + ["-filter_complex", ";".join(f), "-map", "[out]", *ENC, str(tmp)])
    tmp.rename(out)
    return out


def _concat(videos, wavs, tmp: Path, out: Path):
    lst = tmp / "list.txt"
    lst.write_text("".join(f"file '{v.as_posix()}'\n" for v in videos))
    silent = tmp / "video.mp4"
    _run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(silent)])
    a = np.concatenate([_read_wav(w) for w in wavs])
    write_wav(tmp / "audio.wav", a)
    part = out.with_name(out.stem + ".part.mp4")
    _run(["ffmpeg", "-y", "-v", "error", "-i", str(silent), "-i", str(tmp / "audio.wav"), "-map", "0:v", "-map", "1:a",
          "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "128k",
          "-movflags", "+faststart", str(part)])
    part.replace(out)


def _read_wav(p):
    import wave
    with wave.open(str(p)) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768


def _ts(t):
    ms = int(round(t * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def _srt(cues) -> str:
    return "\n".join(f"{i}\n{_ts(a)} --> {_ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(cues, 1))


def _readme(sc, run: Path, out: Path, secs: float, voice) -> str:
    rel_study = Path(*([".."] * 4)) / "research" / run.relative_to(run.parents[2])
    F = sc["findings"]
    L = [f"# {sc['title']}", "", f"A plain-language video explainer of the paper **{sc['paper_title']}**.", "",
         "[![Explainer video](thumbnail.png)](explainer.mp4)", "",
         f"- **Video:** [explainer.mp4](explainer.mp4) ({int(secs // 60)} min {int(secs % 60)} s, with captions)",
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
              f"`{r.get('domain')}` · {created[:10]} · [Watch]({p}/explainer.mp4) · [Captions]({p}/captions.srt) · "
              f"[Script]({p}/script.md) · [Paper]({p}/paper.pdf)", ""]
    ex_root.mkdir(parents=True, exist_ok=True)
    (ex_root / "README.md").write_text("\n".join(L), encoding="utf-8")
