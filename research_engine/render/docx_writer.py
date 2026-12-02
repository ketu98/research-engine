"""Native Word (.docx) renderer in IEEE conference layout (Springer: single column), plus Word->PDF fallback."""
from __future__ import annotations

import logging
import re
import shutil
import subprocess
from pathlib import Path

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

from ..sources.literature import format_reference, ref_link
from .common import CITE_RE, TOKEN_RE, citation_order, numbering, roman

log = logging.getLogger(__name__)
FONT = "Times New Roman"

LATEX_TO_UNI = [(r"\Delta", "Δ"), (r"\ln", "ln"), (r"\le", "≤"), (r"\ge", "≥"), (r"\cdot", "·"), (r"\in", "∈"),
                (r"\alpha", "α"), (r"\tau", "τ"), (r"\beta", "β"), (r"\varepsilon", "ε"), (r"\%", "%"),
                (r"\{", "{"), (r"\}", "}"), (r"\,", " ")]


def math_to_text(m: str) -> str:
    for a, b in LATEX_TO_UNI:
        m = m.replace(a, b)
    m = re.sub(r"_\{([^}]*)\}", r"\1", m)
    m = re.sub(r"\^\{([^}]*)\}", r"\1", m)
    m = re.sub(r"[_^]", "", m)
    return m.replace("{", "").replace("}", "").replace(" ", " ") if len(m) < 4 else m.replace("{", "").replace("}", "")


def _cols(section, n: int, space_twips: int = 360):
    sectPr = section._sectPr
    for c in sectPr.findall(qn("w:cols")):
        sectPr.remove(c)
    cols = OxmlElement("w:cols")
    cols.set(qn("w:num"), str(n))
    cols.set(qn("w:space"), str(space_twips))
    sectPr.append(cols)


def _margins(section, style):
    if style == "springer":
        section.page_width, section.page_height = Inches(8.27), Inches(11.69)
        section.left_margin = section.right_margin = Inches(1.73)
        section.top_margin, section.bottom_margin = Inches(1.95), Inches(1.95)
    else:
        section.page_width, section.page_height = Inches(8.5), Inches(11)
        section.left_margin = section.right_margin = Inches(0.625)
        section.top_margin, section.bottom_margin = Inches(0.75), Inches(1.0)


def _run(p, text, size=None, bold=False, italic=False, smallcaps=False, sub=False, sup=False):
    r = p.add_run(text)
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    if size:
        r.font.size = Pt(size)
    r.bold, r.italic = bold, italic
    r.font.small_caps = smallcaps
    r.font.subscript, r.font.superscript = sub, sup
    return r


LINK_BLUE = RGBColor(0x1F, 0x5F, 0xBF)


def _hyperlink(p, text, size, url=None, anchor=None):
    """Clickable run: external URL or internal bookmark anchor."""
    h = OxmlElement("w:hyperlink")
    if url:
        h.set(qn("r:id"), p.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink",
                                          is_external=True))
    else:
        h.set(qn("w:anchor"), anchor)
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    fonts = OxmlElement("w:rFonts")
    fonts.set(qn("w:ascii"), FONT)
    fonts.set(qn("w:hAnsi"), FONT)
    rpr.append(fonts)
    col = OxmlElement("w:color")
    col.set(qn("w:val"), "1F5FBF")
    rpr.append(col)
    if url:
        u = OxmlElement("w:u")
        u.set(qn("w:val"), "single")
        rpr.append(u)
    if size:
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(int(size * 2)))
        rpr.append(sz)
    r.append(rpr)
    t = OxmlElement("w:t")
    t.text = text
    t.set(qn("xml:space"), "preserve")
    r.append(t)
    h.append(r)
    p._p.append(h)


def _bookmark(p, name, bid):
    start = OxmlElement("w:bookmarkStart")
    start.set(qn("w:id"), str(bid))
    start.set(qn("w:name"), name)
    end = OxmlElement("w:bookmarkEnd")
    end.set(qn("w:id"), str(bid))
    p._p.insert(0, start)
    p._p.append(end)


def _rich(p, text: str, cite_num: dict, nums: dict, size=10, math=False, italic=False, bold=False):
    """Write text with citations -> [n], tokens -> Fig. n / Table N, CO2 subscript, $math$ -> unicode."""
    def cite(m):
        ns = sorted({cite_num[k.strip().lstrip("@")] for k in re.split(r"[;,]", m.group(1))
                     if k.strip().lstrip("@") in cite_num})
        if not ns:
            return ""
        # compress ranges: [1]-[3]
        out, i = [], 0
        while i < len(ns):
            j = i
            while j + 1 < len(ns) and ns[j + 1] == ns[j] + 1:
                j += 1
            out.append(f"\x04{ns[i]}\x05–\x04{ns[j]}\x05" if j - i >= 2 else ", ".join(f"\x04{n}\x05" for n in ns[i:j + 1]))
            i = j + 1
        return " " + ", ".join(out)
    text = CITE_RE.sub(cite, text).replace("  ", " ").replace(" .", ".").replace(" ,", ",")

    def tok(m):
        kind, n = nums.get(m.group(2), (m.group(1), 0))
        return f"Fig. {n}" if kind == "fig" else f"Table {roman(n)}"
    text = TOKEN_RE.sub(tok, text).replace("--", "–")
    if math:
        text = re.sub(r"\$([^$]+)\$", lambda m: "\x02" + math_to_text(m.group(1)) + "\x03", text)
        text = text.replace(r"\%", "%")
    for part in re.split(r"(\x02[^\x03]*\x03|\bCO2\b|\x04\d+\x05)", text):
        if not part:
            continue
        if part.startswith("\x04"):
            n = part[1:-1]
            _hyperlink(p, f"[{n}]", size, anchor=f"ref_{n}")
        elif part == "CO2":
            _run(p, "CO", size, bold, italic)
            _run(p, "2", size, bold, italic, sub=True)
        elif part.startswith("\x02"):
            _run(p, part[1:-1], size, bold, True)
        else:
            _run(p, part, size, bold, italic)


def _para(doc, align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=True, before=0, after=0):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.alignment = align
    pf.first_line_indent = Inches(0.14) if indent else None
    pf.space_before, pf.space_after = Pt(before), Pt(after)
    pf.line_spacing = 1.0
    return p


def _border(cell, top=None, bottom=None):
    tcPr = cell._tc.get_or_add_tcPr()
    b = OxmlElement("w:tcBorders")
    for side, val in (("top", top), ("bottom", bottom)):
        if val:
            el = OxmlElement(f"w:{side}")
            el.set(qn("w:val"), "single")
            el.set(qn("w:sz"), str(val))
            el.set(qn("w:color"), "000000")
            b.append(el)
    tcPr.append(b)


def render(paper: dict, run: Path) -> Path:
    style = paper.get("style", "ieee")
    two_col = style != "springer"
    order = citation_order(paper)
    cite_num = {k: i + 1 for i, k in enumerate(order)}
    nums = numbering(paper)
    figs = {f["id"]: f for f in paper["figures"]}
    col_w = 3.45 if two_col else 4.8
    page_w = 7.2 if two_col else 4.8

    doc = Document()
    st = doc.styles["Normal"]
    st.font.name, st.font.size = FONT, Pt(10)
    st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
    sec = doc.sections[0]
    _margins(sec, style)
    _cols(sec, 1)
    a = paper["author"]

    p = _para(doc, WD_ALIGN_PARAGRAPH.CENTER, False, 0, 10)
    _rich(p, paper["title"], {}, nums, size=24 if two_col else 14, bold=not two_col)
    p = _para(doc, WD_ALIGN_PARAGRAPH.CENTER, False, 0, 0)
    _run(p, a["name"], 11)
    for line in [a["affiliation"], a["city"]] + ([a["email"]] if a.get("email") else []):
        p = _para(doc, WD_ALIGN_PARAGRAPH.CENTER, False, 0, 0)
        _run(p, line, 10, italic=two_col)
    _para(doc, indent=False, after=6)

    def abstract_and_kw(container_doc):
        p = _para(container_doc, indent=False, after=4)
        if two_col:
            _run(p, "Abstract", 9, bold=True, italic=True)
            _run(p, "—", 9, bold=True)
            _rich(p, paper["abstract"], cite_num, nums, size=9, bold=True)
            p = _para(container_doc, indent=False, after=6)
            _run(p, "Index Terms", 9, bold=True, italic=True)
            _run(p, "—" + (lambda k: k[:1].upper() + k[1:])(", ".join(paper["keywords"])) + ".", 9, bold=True)
        else:
            _run(p, "Abstract. ", 9, bold=True)
            _rich(p, paper["abstract"], cite_num, nums, size=9)
            p = _para(container_doc, indent=False, after=6)
            _run(p, "Keywords: ", 9, bold=True)
            _run(p, " · ".join(paper["keywords"]), 9)

    if two_col:
        new = doc.add_section(WD_SECTION.CONTINUOUS)
        _cols(new, 2)
    abstract_and_kw(doc)

    def heading(text, n):
        p = _para(doc, WD_ALIGN_PARAGRAPH.CENTER if two_col else WD_ALIGN_PARAGRAPH.LEFT, False, 8, 4)
        if two_col:
            _run(p, f"{roman(n)}. ", 10, smallcaps=True) if n else None
            _run(p, text, 10, smallcaps=True)
        else:
            _run(p, f"{n} {text}" if n else text, 12, bold=True)

    def figure(f):
        wide = f.get("wide") and two_col
        if wide:
            s1 = doc.add_section(WD_SECTION.CONTINUOUS)
            _cols(s1, 1)
        p = _para(doc, WD_ALIGN_PARAGRAPH.CENTER, False, 6, 2)
        p.add_run().add_picture(f["png"], width=Inches(page_w if wide else col_w))
        p.paragraph_format.keep_with_next = True
        cp = _para(doc, WD_ALIGN_PARAGRAPH.JUSTIFY, False, 0, 8)
        _run(cp, f"Fig. {nums[f['id']][1]}. ", 8)
        _rich(cp, f["caption"].replace("CO$_2$", "CO2").replace("$", ""), cite_num, nums, size=8)
        if wide:
            s2 = doc.add_section(WD_SECTION.CONTINUOUS)
            _cols(s2, 2)

    def table(tid, t):
        wide = two_col  # Word handles tables reliably only in single-column sections
        if wide:
            s1 = doc.add_section(WD_SECTION.CONTINUOUS)
            _cols(s1, 1)
        cp = _para(doc, WD_ALIGN_PARAGRAPH.CENTER, False, 8, 0)
        _run(cp, f"TABLE {roman(nums[tid][1])}", 8)
        cp = _para(doc, WD_ALIGN_PARAGRAPH.CENTER, False, 0, 3)
        _rich(cp, t["caption"], cite_num, nums, size=8)
        for r in cp.runs:
            r.font.small_caps = True
        tbl = doc.add_table(rows=1 + len(t["rows"]), cols=len(t["header"]))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        al = t.get("align", "l" * len(t["header"]))
        lens = [max(len(str(r[i])) for r in [t["header"]] + t["rows"]) + 2 for i in range(len(t["header"]))]
        total_w = page_w if len(t["header"]) > 2 else min(page_w, 4.2)
        widths = [Inches(total_w * L / sum(lens)) for L in lens]
        for ri in range(len(tbl.rows)):
            for ci, w in enumerate(widths):
                tbl.cell(ri, ci).width = w
        for ri, row in enumerate([t["header"]] + t["rows"]):
            for ci, val in enumerate(row):
                cell = tbl.cell(ri, ci)
                cell.text = ""
                cp2 = cell.paragraphs[0]
                cp2.paragraph_format.alignment = {"l": WD_ALIGN_PARAGRAPH.LEFT, "r": WD_ALIGN_PARAGRAPH.RIGHT,
                                                  "c": WD_ALIGN_PARAGRAPH.CENTER}[al[ci]]
                cp2.paragraph_format.space_after = Pt(0)
                _rich(cp2, str(val), cite_num, nums, size=8, bold=ri == 0)
                _border(cell, top=8 if ri == 0 else None,
                        bottom=4 if ri == 0 else (8 if ri == len(t["rows"]) else None))
        if t.get("note"):
            np_ = _para(doc, WD_ALIGN_PARAGRAPH.LEFT, False, 2, 6)
            _run(np_, t["note"], 7)
        else:
            _para(doc, indent=False, after=4)
        if wide:
            s2 = doc.add_section(WD_SECTION.CONTINUOUS)
            _cols(s2, 2)

    eq_n = 0
    for si, s in enumerate(paper["sections"], 1):
        heading(s["title"], si)
        sub = 0
        for b in s["blocks"]:
            if b["type"] == "para":
                p = _para(doc)
                _rich(p, b["text"], cite_num, nums, math=b.get("math", False))
            elif b["type"] == "subheading":
                sub += 1
                p = _para(doc, WD_ALIGN_PARAGRAPH.LEFT, False, 6, 3)
                _run(p, (f"{chr(64 + sub)}. " if two_col else f"{si}.{sub} ") + b["text"], 10,
                     italic=two_col, bold=not two_col)
            elif b["type"] == "equation":
                eq_n += 1
                p = _para(doc, WD_ALIGN_PARAGRAPH.LEFT, False, 4, 4)
                tw = Inches(col_w if two_col else page_w)
                p.paragraph_format.tab_stops.add_tab_stop(int(tw / 2), WD_TAB_ALIGNMENT.CENTER)
                p.paragraph_format.tab_stops.add_tab_stop(tw - Inches(0.05), WD_TAB_ALIGNMENT.RIGHT)
                _run(p, "\t")
                _run(p, b["plain"], 10, italic=True)
                _run(p, f"\t({eq_n})", 10)
            elif b["type"] == "figure" and b["id"] in figs:
                figure(figs[b["id"]])
            elif b["type"] == "table" and b["id"] in paper["tables"]:
                table(b["id"], paper["tables"][b["id"]])

    for title, text in (("Data Availability", paper["data_availability"]), ("Acknowledgment", paper["ai_disclosure"])):
        heading(title, 0)
        p = _para(doc)
        _rich(p, text, cite_num, nums)
    heading("References", 0)
    by_key = {r["key"]: r for r in paper["references"]}
    for k in order:
        if k not in by_key:
            continue
        p = _para(doc, WD_ALIGN_PARAGRAPH.LEFT, False, 0, 1)
        p.paragraph_format.left_indent = Inches(0.3)
        p.paragraph_format.first_line_indent = Inches(-0.3)
        _run(p, f"[{cite_num[k]}]\t{format_reference(by_key[k])} ", 8)
        link = ref_link(by_key[k])
        if link:
            _hyperlink(p, link, 8, url=link)
        _bookmark(p, f"ref_{cite_num[k]}", 1000 + cite_num[k])
    out = run / "paper" / "paper.docx"
    doc.core_properties.title = paper["title"]
    doc.core_properties.author = a["name"]
    doc.save(out)
    return out


def docx_to_pdf(docx: Path) -> Path | None:
    """Fallback PDF when LaTeX is unavailable: MS Word (docx2pdf) on Windows/macOS, else LibreOffice."""
    out = docx.with_suffix(".pdf")
    try:
        from docx2pdf import convert  # optional
        convert(str(docx), str(out))
        return out if out.exists() else None
    except Exception:
        pass
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    if soffice:
        subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", str(docx.parent), str(docx)],
                       capture_output=True, timeout=300)
        return out if out.exists() else None
    log.warning("No LaTeX, Word or LibreOffice found: only the .docx was produced")
    return None
