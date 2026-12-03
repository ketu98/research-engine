"""LaTeX renderer (IEEEtran / llncs with built-in fallbacks) and PDF compilation."""
from __future__ import annotations

import logging
import re
import shutil
import subprocess
import zipfile
from importlib import resources
from pathlib import Path

from ..sources.literature import to_bibtex
from .common import CITE_RE, TOKEN_RE, citation_order

log = logging.getLogger(__name__)

UNICODE_MAP = {"Δ": r"$\Delta$", "≥": r"$\geq$", "≤": r"$\leq$", "×": r"$\times$", "−": r"$-$", "±": r"$\pm$",
               "≈": r"$\approx$", "₂": r"\textsubscript{2}", "²": r"\textsuperscript{2}", "→": r"$\rightarrow$",
               "β": r"$\beta$", "α": r"$\alpha$", "τ": r"$\tau$", "ε": r"$\varepsilon$", "‰": r"\textperthousand{}"}


def esc(s: str) -> str:
    s = s.replace("\\", r"\textbackslash{}")
    for a, b in (("&", r"\&"), ("%", r"\%"), ("$", r"\$"), ("#", r"\#"), ("_", r"\_"), ("{", r"\{"),
                 ("}", r"\}"), ("~", r"\textasciitilde{}"), ("^", r"\textasciicircum{}")):
        s = s.replace(a, b)
    s = s.replace(r"\textbackslash\{\}", r"\textbackslash{}")
    for a, b in UNICODE_MAP.items():
        s = s.replace(a, b)
    s = s.replace('"', "''")
    return re.sub(r"\bCO2\b", r"CO\\textsubscript{2}", s)


def inline(text: str, math: bool = False) -> str:
    """Convert writer markup to LaTeX."""
    holders = {}

    def hold(v):
        k = f"\x00{len(holders)}\x00"
        holders[k] = v
        return k
    text = CITE_RE.sub(lambda m: hold(r"~\cite{" + ",".join(k.strip().lstrip("@") for k in re.split(r"[;,]", m.group(1))) + "}"), text)
    text = TOKEN_RE.sub(lambda m: hold(("Fig.~" if m.group(1) == "fig" else "Table~") + r"\ref{" + m.group(2) + "}"), text)
    if math:
        text = re.sub(r"\$([^$]+)\$", lambda m: hold("$" + m.group(1) + "$"), text)
        # methods text is authored by us: keep deliberate LaTeX escapes such as \% and en-dash
        text = text.replace(r"\%", "\x01")
    out = esc(text).replace("\x01", r"\%")
    for k, v in holders.items():
        out = out.replace(k, v)
    return out.replace(" ~", "~")


def _cap(s: str) -> str:
    return s[:1].upper() + s[1:]


def _table(tid, t, n_cols_wide):
    env = "table*" if t.get("wide") else "table"
    al = t.get("align", "l" * len(t["header"]))
    lines = [rf"\begin{{{env}}}[!t]", r"\centering", rf"\caption{{{esc(t['caption'])}}}", rf"\label{{{tid}}}",
             r"\footnotesize", r"\setlength{\tabcolsep}{4pt}", rf"\begin{{tabular}}{{{al}}}", r"\toprule",
             " & ".join(rf"\textbf{{{esc(h)}}}" for h in t["header"]) + r" \\", r"\midrule"]
    for row in t["rows"]:
        lines.append(" & ".join(esc(str(c)) for c in row) + r" \\")
    lines += [r"\bottomrule", r"\end{tabular}"]
    if t.get("note"):
        lines.append(rf"\\[2pt]\parbox{{\linewidth}}{{\scriptsize {esc(t['note'])}}}")
    lines.append(rf"\end{{{env}}}")
    return "\n".join(lines)


def _figure(f):
    env = "figure*" if f.get("wide") else "figure"
    width = r"\textwidth" if f.get("wide") else r"\columnwidth"
    return "\n".join([rf"\begin{{{env}}}[!t]", r"\centering",
                      rf"\includegraphics[width={width}]{{figures/{Path(f['pdf']).name}}}",
                      rf"\caption{{{inline(f['caption'].replace('$_2$', '2').replace('CO$', 'CO'))}}}",
                      rf"\label{{{f['id']}}}", rf"\end{{{env}}}"])


def build_tex(paper: dict) -> str:
    style = paper.get("style", "ieee")
    a = paper["author"]
    figs = {f["id"]: f for f in paper["figures"]}
    if style == "springer":
        head = [r"\IfFileExists{llncs.cls}{\documentclass[runningheads]{llncs}}"
                r"{\documentclass[10pt]{article}\usepackage{springerlike}}"]
        author = [rf"\author{{{esc(a['name'])}}}",
                  rf"\institute{{{esc(a['affiliation'])}, {esc(a['city'])}" +
                  (rf" \email{{{esc(a['email'])}}}" if a.get("email") else "") + "}"]
        kw = [r"\keywords{" + r" \and ".join(esc(k) for k in paper["keywords"]) + "}"]
        bst = r"\IfFileExists{splncs04.bst}{\bibliographystyle{splncs04}}{\bibliographystyle{unsrt}}"
    else:
        head = [r"\IfFileExists{IEEEtran.cls}{\documentclass[journal]{IEEEtran}}"
                r"{\documentclass[10pt,twocolumn,letterpaper]{article}\usepackage{ieeelike}}"]
        author = [r"\author{\IEEEauthorblockN{" + esc(a["name"]) + r"}\\ \IEEEauthorblockA{" + esc(a["affiliation"]) +
                  r"\\ " + esc(a["city"]) + (r"\\ " + esc(a["email"]) if a.get("email") else "") + "}}"]
        kw = [r"\begin{IEEEkeywords}", _cap(", ".join(esc(k) for k in paper["keywords"])) + ".",
              r"\end{IEEEkeywords}"]
        bst = r"\IfFileExists{IEEEtran.bst}{\bibliographystyle{IEEEtran}}{\bibliographystyle{ieeetr}}"
    L = head + [r"\usepackage{amsmath,amssymb,bm}", r"\usepackage{graphicx}", r"\usepackage{booktabs}",
                r"\usepackage{cite}", r"\usepackage{textcomp}", r"\usepackage{stfloats}",
                r"\usepackage{xcolor}", r"\definecolor{linkblue}{HTML}{1F5FBF}",
                r"\usepackage[colorlinks=true,citecolor=linkblue,linkcolor=linkblue,urlcolor=linkblue]{hyperref}", r"\usepackage{url}", r"\def\UrlBreaks{\do\/\do-}",
                r"\renewcommand{\boldsymbol}[1]{\bm{#1}}",
                "", rf"\title{{{esc(paper['title'])}}}"] + author + \
        [r"\begin{document}", r"\maketitle", r"\begin{abstract}", inline(paper["abstract"]), r"\end{abstract}"] + kw
    for s in paper["sections"]:
        L += ["", rf"\section{{{esc(s['title'])}}}"]
        for b in s["blocks"]:
            if b["type"] == "para":
                L.append(inline(b["text"], b.get("math", False)) + "\n")
            elif b["type"] == "subheading":
                L.append(rf"\subsection{{{esc(b['text'])}}}")
            elif b["type"] == "equation":
                L.append(r"\begin{equation}" + "\n" + b["latex"] + "\n" + rf"\label{{{b['label']}}}" + "\n" + r"\end{equation}")
            elif b["type"] == "figure" and b["id"] in figs:
                L.append(_figure(figs[b["id"]]))
            elif b["type"] == "table" and b["id"] in paper["tables"]:
                L.append(_table(b["id"], paper["tables"][b["id"]], 2))
    L += ["", r"\section*{Data Availability}", inline(paper["data_availability"]),
          "", r"\section*{Acknowledgment}", inline(paper["ai_disclosure"]),
          "", bst, r"\bibliography{references}", r"\end{document}", ""]
    return "\n".join(L)


def render(paper: dict, run: Path) -> dict:
    pdir = run / "paper"
    (pdir / "figures").mkdir(parents=True, exist_ok=True)
    for f in paper["figures"]:
        shutil.copy(f["pdf"], pdir / "figures" / Path(f["pdf"]).name)
    for sty in ("ieeelike.sty", "springerlike.sty"):
        (pdir / sty).write_text(resources.files("research_engine").joinpath(f"render/assets/{sty}")
                                .read_text(encoding="utf-8"), encoding="utf-8")
    order = citation_order(paper)
    by_key = {r["key"]: r for r in paper["references"]}
    (pdir / "references.bib").write_text(to_bibtex([by_key[k] for k in order if k in by_key]), encoding="utf-8")
    (pdir / "main.tex").write_text(build_tex(paper), encoding="utf-8")
    with zipfile.ZipFile(pdir / "overleaf_upload.zip", "w", zipfile.ZIP_DEFLATED) as z:
        for p in ["main.tex", "references.bib", "ieeelike.sty", "springerlike.sty"]:
            z.write(pdir / p, p)
        for p in (pdir / "figures").iterdir():
            z.write(p, f"figures/{p.name}")
    return {"tex": pdir / "main.tex", "pdf": compile_pdf(pdir)}


def compile_pdf(pdir: Path) -> Path | None:
    if not shutil.which("pdflatex"):
        log.warning("pdflatex not found: PDF will be produced from the Word file instead")
        return None
    log_lines = []

    def run(cmd):
        p = subprocess.run(cmd, cwd=pdir, capture_output=True, text=True, timeout=300)
        log_lines.append(p.stdout[-4000:])
        return p.returncode
    rc = run(["pdflatex", "-interaction=nonstopmode", "main.tex"])
    if shutil.which("bibtex"):
        run(["bibtex", "main"])
    run(["pdflatex", "-interaction=nonstopmode", "main.tex"])
    rc = run(["pdflatex", "-interaction=nonstopmode", "main.tex"])
    (pdir / "latex_build.log").write_text("\n".join(log_lines), encoding="utf-8")
    pdf = pdir / "main.pdf"
    if pdf.exists():
        shutil.move(pdf, pdir / "paper.pdf")
        for ext in (".aux", ".bbl", ".blg", ".out", ".log"):
            (pdir / f"main{ext}").unlink(missing_ok=True)
        return pdir / "paper.pdf"
    log.error("LaTeX compilation failed (rc=%s); see paper/latex_build.log", rc)
    return None
