"""Command-line interface: `research run "topic"`, `research run --auto`, `research resume <folder>`, ..."""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

from . import storage
from .config import load_config
from .planner import load_catalog


def main(argv=None):
    ap = argparse.ArgumentParser(prog="research", description="Autonomous open-data research engine")
    ap.add_argument("--config", help="path to config.yaml")
    ap.add_argument("-v", "--verbose", action="store_true")
    sub = ap.add_subparsers(dest="cmd", required=True)

    r = sub.add_parser("run", help="research a topic end to end")
    r.add_argument("topic", nargs="?", help="catalog slug or free-text topic")
    r.add_argument("--auto", action="store_true", help="pick the most urgent catalog topic not yet researched")
    r.add_argument("--provider", help="override llm.provider (ollama|gemini|groq|manual|template|openai|anthropic)")
    r.add_argument("--model", help="override llm.model")
    r.add_argument("--style", choices=["ieee", "springer"], help="paper layout")
    r.add_argument("--root", help="output folder (default: research/)")

    rs = sub.add_parser("resume", help="continue a run (e.g. after pasting manual answers)")
    rs.add_argument("folder")
    rs.add_argument("--provider")

    ex = sub.add_parser("explain", help="make plain-language explainer videos for finished studies")
    ex.add_argument("folders", nargs="*", help="study folders (default: every completed study without a video)")
    ex.add_argument("--force", action="store_true", help="re-make videos that already exist")
    ex.add_argument("--provider", help="override llm.provider for the plain-language framing")

    sub.add_parser("topics", help="list the urgent-issues catalog")
    sub.add_parser("index", help="rebuild research/INDEX.md")
    sub.add_parser("list", help="list completed studies")

    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.DEBUG if a.verbose else logging.INFO,
                        format="%(asctime)s  %(levelname)-7s %(message)s", datefmt="%H:%M:%S")
    for noisy in ("matplotlib", "urllib3", "PIL", "fontTools"):
        logging.getLogger(noisy).setLevel(logging.WARNING)
    cfg = load_config(a.config)
    if getattr(a, "provider", None):
        cfg["llm"]["provider"] = a.provider
        cfg["_provider_overridden"] = True
    if getattr(a, "model", None):
        cfg["llm"]["model"] = a.model
    if getattr(a, "style", None):
        cfg["paper"]["style"] = a.style
        cfg["_style_overridden"] = True
    if getattr(a, "root", None):
        cfg["output_root"] = a.root

    from .pipeline import run_research
    if a.cmd == "run":
        out = run_research(cfg, a.topic, auto=a.auto)
        print(f"\nStudy folder: {out}")
    elif a.cmd == "resume":
        folder = Path(a.folder).resolve()
        cfg["output_root"] = str(folder.parents[2])
        out = run_research(cfg, run=folder)
        print(f"\nStudy folder: {out}")
    elif a.cmd == "explain":
        from . import explainer
        from .llm import get_llm
        from .pipeline import update_root_readme
        root = Path(cfg["output_root"])
        runs = [Path(f).resolve() for f in a.folders] or [
            (root / r["_path"]).resolve() for r in storage.all_runs(root) if r.get("status") == "complete"]
        failed = 0
        for run in runs:
            try:
                out = explainer.make(run, cfg, get_llm(cfg, run), force=a.force)
                print(f"{run.name}: {out}")
            except Exception as e:  # noqa: BLE001 - keep going with the other studies
                failed += 1
                logging.getLogger("research_engine").error("Explainer failed for %s: %s", run, e)
        update_root_readme(root)
        storage.rebuild_index(root)
        return 1 if failed else 0
    elif a.cmd == "topics":
        done = storage.done_slugs(Path(cfg["output_root"]))
        for e in sorted(load_catalog(), key=lambda e: -e.get("urgency", 0)):
            mark = "done" if e["slug"] in done else "    "
            print(f"[{mark}] urgency {e.get('urgency')}  {e['domain']:<18} {e['slug']}\n         {e['title']}")
    elif a.cmd == "index":
        print(storage.rebuild_index(Path(cfg["output_root"])))
    elif a.cmd == "list":
        for rr in storage.all_runs(Path(cfg["output_root"])):
            print(f"{rr.get('created', '')[:10]}  {rr.get('status', ''):<24} {rr['_path']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
