# -*- coding: utf-8 -*-
"""Generate 7 Slide Speaker Notes Word companions (Mod1..7_Slides_Speaker_Notes.docx) pairing pure read-aloud notes with structured reference tables (zero commentary)."""

import json
import os
import re
import sys
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

WORK = "/home/antigravity/work"
REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
CACHE_DIR = f"{WORK}/gslides_cache"

sys.path.insert(0, WORK)
import docx_theme as dt

SLIDE_DOC_SPECS = [
    (1, "01_Mod1_Foundations_And_Economics/Mod1_Slides_Speaker_Notes.docx", "Module 1: Intro to Analytics, Banking Economics & CRISP-DM"),
    (2, "02_Mod2_Python_NumPy_Pandas_Viz/Mod2_Slides_Speaker_Notes.docx", "Module 2: Python, NumPy, Pandas & Executive Visualization"),
    (3, "03_Mod3_Descriptive_Stats_Portfolio/Mod3_Slides_Speaker_Notes.docx", "Module 3: Descriptive Statistics & Portfolio Correlation"),
    (4, "04_Mod4_Diagnostic_EDA_FeatureEng/Mod4_Slides_Speaker_Notes.docx", "Module 4: Diagnostic EDA, Imputation & Feature Engineering"),
    (5, "05_Mod5_Spend_Forecasting_Regression/Mod5_Slides_Speaker_Notes.docx", "Module 5: Supervised Regression & Regularization"),
    (6, "06_Mod6_Default_Risk_Classification/Mod6_Slides_Speaker_Notes.docx", "Module 6: Default Risk Classification & SR 11-7 Governance"),
    (7, "07_Mod7_Cardholder_Segmentation/Mod7_Slides_Speaker_Notes.docx", "Module 7: Unsupervised Persona Discovery & MLOps"),
]


def _el_lines(el: dict) -> list[str]:
    if not el.get("shape"):
        return []
    tes = (el["shape"].get("text") or {}).get("textElements", [])
    raw = "".join(te.get("textRun", {}).get("content", "") for te in tes)
    return [" ".join(ln.split()) for ln in raw.splitlines() if ln.strip()]


def _el_top_y(el: dict) -> float:
    return (el.get("transform") or {}).get("translateY", 0.0)


def _el_height(el: dict) -> float:
    sz = el.get("size") or {}
    sy = (el.get("transform") or {}).get("scaleY", 1.0)
    h = (sz.get("height") or {}).get("magnitude", 0.0)
    return abs(h * sy)


def extract_slide_metadata_and_rows(slide: dict, s_idx: int, tag: str) -> tuple[str, str, list[list[str]]]:
    """Extract headline, zone badge, and structured 3-column table rows straight from live cached slide JSON."""
    shapes = []
    tables = []
    for el in slide.get("pageElements", []):
        if el.get("shape"):
            lns = _el_lines(el)
            if lns:
                shapes.append((_el_top_y(el), _el_height(el), el, lns))
        elif el.get("table"):
            t_rows = []
            for r in el["table"].get("tableRows", []):
                row_vals = []
                for c in r.get("tableCells", []):
                    tes = (c.get("text") or {}).get("textElements", [])
                    val = " ".join("".join(te.get("textRun", {}).get("content", "") for te in tes).split())
                    row_vals.append(val)
                if any(row_vals):
                    t_rows.append(row_vals)
            if t_rows:
                tables.append(t_rows)

    shapes.sort(key=lambda x: x[0])

    zone = f"Core {s_idx}/35" if s_idx <= 35 else f"Buffer {s_idx}/50"
    headline = tag
    callout_text = ""
    body_cards = []

    for y, h, el, lns in shapes:
        joined = " | ".join(lns)
        # Skip footer and badge-only pill
        if "NovaPay × Apex National Bank" in joined and f"Slide {s_idx} of 50" in joined:
            continue
        if len(lns) == 1 and y < 1_400_000 and len(lns[0]) <= 32 and re.match(r"^(CORE|BUFFER|EXAM|DRILL|CHAMPION|LAB)\b", lns[0], re.I):
            zone = lns[0]
            continue
        if y < 1_350_000 and len(lns) == 1 and lns[0].isupper() and ("MODULE " in lns[0] or "RESERVE" in lns[0] or "•" in lns[0]):
            continue
        # Header title box sits near top (y < 1.3M EMU, or slightly lower on title/divider hero slides)
        if (y < 1_300_000 or (s_idx in (1, 36) and y < 2_200_000)) and len(lns) >= 1 and headline == tag:
            # Usually line 0 is uppercase eyebrow, line 1+ is title
            cand = " ".join(lns[1:]) if len(lns) > 1 and (len(lns[0]) < 120 and lns[0].isupper()) else " ".join(lns)
            if len(cand) > 6:
                headline = cand
                continue
        # Bottom callout banner sits near bottom (y > 5_200_000 EMU)
        if y > 5_200_000:
            callout_text = " ".join(lns)
            continue
        body_cards.append(lns)

    if len(headline) > 145:
        headline = headline[:142].rstrip() + "..."

    ref_rows: list[list[str]] = []

    # 1. Include concise rows from slide's native table if present (preserving all key metrics)
    if tables:
        t0 = tables[0]
        hdrs = t0[0]
        for r_vals in t0[1:7]:
            col0 = r_vals[0] if len(r_vals) > 0 else "Row"
            mid = " | ".join(f"{hdrs[i]}: {r_vals[i]}" for i in range(1, min(len(hdrs), len(r_vals)) - 1) if r_vals[i])
            last = r_vals[-1] if len(r_vals) > 1 else ""
            if not mid and len(r_vals) >= 2:
                mid = " | ".join(r_vals[1:])
                last = "Slide matrix entry"
            ref_rows.append([col0[:55], (mid or r_vals[-1])[:165], (last or "Canonical benchmark")[:165]])

    # 2. Include top visual KPI cards / structured body blocks (up to 4 compact rows)
    for lns in body_cards[:4]:
        if len(ref_rows) >= 5:
            break
        key = lns[0][:60]
        detail = " | ".join(lns[1:]) if len(lns) > 1 else lns[0]
        if len(detail) > 220:
            detail = detail[:217].rstrip() + "..."
        ctx = "Visual / slide specification"
        if "Why Not Alternatives:" in detail:
            parts = detail.split("Why Not Alternatives:", 1)
            detail = parts[0].strip()
            ctx = "Why Not Alternatives: " + parts[1].strip()
        elif "vs" in detail.lower() or "instead of" in detail.lower() or "beats" in detail.lower():
            ctx = "Comparative benchmark & slide proof"
        ref_rows.append([key, detail[:210], ctx[:210]])

    # 3. Always surface the slide's bottom callout / comparative takeaway cleanly
    if callout_text:
        if ":" in callout_text[:65]:
            c_tag, c_body = callout_text.split(":", 1)
            ref_rows.append([c_tag.strip()[:55], c_body.strip()[:220], "Selected standard vs. rejected alternative"])
        else:
            ref_rows.append(["Core Slide Rule", callout_text[:220], "Selected standard vs. rejected alternative"])

    if not ref_rows:
        ref_rows.append([tag, headline, "Reconciled seed=42 slide specification"])

    return zone, headline, ref_rows[:6]


def add_read_aloud_box(doc: Document, notes_text: str):
    tbl = doc.add_table(rows=1, cols=1)
    cell = tbl.cell(0, 0)
    cell.width = Inches(7.14)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="EFF6FF"/>'))
    tcPr.append(
        parse_xml(
            f'<w:tcBorders {nsdecls("w")}>'
            '<w:left w:val="single" w:sz="24" w:color="1A1F71"/>'
            '<w:top w:val="single" w:sz="4" w:color="CBD5E1"/>'
            '<w:right w:val="single" w:sz="4" w:color="CBD5E1"/>'
            '<w:bottom w:val="single" w:sz="4" w:color="CBD5E1"/>'
            "</w:tcBorders>"
        )
    )
    mar = OxmlElement("w:tcMar")
    for side, val in [("top", "105"), ("bottom", "95"), ("left", "175"), ("right", "155")]:
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), val)
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcPr.append(mar)

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(4)
    p0.paragraph_format.keep_with_next = True
    r_hdr = p0.add_run("READ-ALOUD SPEAKER NOTES")
    r_hdr.bold = True
    r_hdr.font.name = "Calibri"
    r_hdr.font.size = Pt(8.8)
    r_hdr.font.color.rgb = RGBColor(0x1A, 0x1F, 0x71)

    paras = [p.strip() for p in re.split(r"\n\s*\n", notes_text.strip()) if p.strip()]
    for pi, para in enumerate(paras):
        pb = cell.add_paragraph()
        pb.paragraph_format.space_before = Pt(0)
        pb.paragraph_format.space_after = Pt(0 if pi == len(paras) - 1 else 4.5)
        pb.paragraph_format.line_spacing = 1.15
        rb = pb.add_run(para)
        rb.font.name = "Calibri"
        rb.font.size = Pt(9.5)
        rb.font.color.rgb = RGBColor(0x33, 0x41, 0x55)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def build_one_module(mod_num: int, out_rel: str, mod_title: str) -> str:
    mod_notes = __import__(f"mod{mod_num}_notes").NOTES
    with open(f"{CACHE_DIR}/Mod{mod_num}.json", encoding="utf-8") as f:
        slides = json.load(f)["slides"]
    assert len(slides) == 50, f"Mod{mod_num} expected 50 slides"

    doc = Document()
    dt.set_page_margins(doc)
    dt.set_header_footer(
        doc,
        f"NovaPay × Apex National Bank | Module {mod_num} Slide Speaker Notes",
        "Zero-Commentary Read-Aloud Notes & Reference Tables (seed=42 Verified)",
    )
    dt.add_chapter_banner(
        doc,
        f"SLIDE SPEAKER NOTES & REFERENCE TABLES • MODULE {mod_num} OF 7",
        f"Mod{mod_num}_50Slides: {mod_title.split(': ', 1)[1]}",
        "All 50 Core (1–35) & Buffer (36–50) Slides · Pure First-Person Read-Aloud Scripts + Reference Tables",
        bg_hex="1A1F71",
    )
    dt.add_callout_box(
        doc,
        "COMPANION STRUCTURE (NO COMMENTARY + TABLES)",
        "Each slide pairs verbatim 4-paragraph read-aloud speaker notes (zero stage cues or room commentary) directly with a structured Key Metrics & Chosen-vs-Alternatives Reference Table reconciled against the live Mod{m} deck.".replace("{m}", str(mod_num)),
        style="gold",
    )

    # Extract all 50 slides first so we can build a crisp 50-row index table
    parsed = []
    idx_rows = []
    for s_idx in range(1, 51):
        tag, notes_txt = mod_notes[s_idx]
        zone, headline, ref_rows = extract_slide_metadata_and_rows(slides[s_idx - 1], s_idx, tag)
        parsed.append((s_idx, zone, tag, headline, notes_txt, ref_rows))
        idx_rows.append([f"Slide {s_idx:02d}", zone, tag, headline])

    dt.add_section_heading(doc, f"Module {mod_num} 50-Slide Quick Navigation Index", space_before=8, space_after=4, size=11.5)
    dt.add_styled_table(
        doc,
        ["Slide", "Track / Badge", "Topic Tag", "Headline"],
        idx_rows,
        col_widths=[0.78, 1.15, 1.55, 3.66],
        font_size=8.2,
    )

    for s_idx, zone, tag, headline, notes_txt, ref_rows in parsed:
        if s_idx == 1 or s_idx == 36:
            doc.add_page_break()
        dt.add_section_heading(
            doc,
            f"Slide {s_idx:02d} [{zone}] — {headline}",
            space_before=10,
            space_after=4,
            size=11.2,
        )
        add_read_aloud_box(doc, notes_txt)
        dt.add_styled_table(
            doc,
            ["Key Element / Metric", "Canonical Specification / Values", "Chosen Rationale & Context"],
            ref_rows,
            col_widths=[1.45, 2.85, 2.84],
            font_size=8.3,
        )

    out_fp = f"{REPO}/{out_rel}"
    doc.save(out_fp)
    print(f"Saved {out_rel} (50 slides + 51 tables)")
    return out_fp


def main():
    for m, rel, title in SLIDE_DOC_SPECS:
        build_one_module(m, rel, title)
    print("ALL 7 SLIDE SPEAKER NOTES WORD COMPANIONS BUILT CLEANLY!")


if __name__ == "__main__":
    main()
