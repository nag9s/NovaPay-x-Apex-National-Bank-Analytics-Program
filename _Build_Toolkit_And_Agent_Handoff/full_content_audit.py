#!/usr/bin/env python3
"""Comprehensive quantitative, terminological, and pedagogical audit across the entire NovaPay x Apex repo."""

import csv
import json
import re
from pathlib import Path
import docx
from pptx import Presentation

REPO = Path("/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program")
OUT = Path("/home/antigravity/work/full_audit_report.txt")

lines = []
def log(s=""):
    lines.append(s)

# 1. Inspect ALL .docx files (word count, paragraphs, tables, leftover 'Visa', thin sections, key metrics)
log("====================================================================")
log("1. WORD DOCUMENTS (.docx) AUDIT")
log("====================================================================")
metric_patterns = [
    ("Visa_brand", r"\bVisa\b"),
    ("AUC_8463", r"0\.8463"),
    ("AUC_8478", r"0\.8478"),
    ("Loss_133k", r"133,?150"),
    ("Loss_132k", r"132,?850"),
    ("Loss_67k", r"67,?650"),
    ("Loss_62k", r"62,?500"),
    ("VIF_14", r"14\.17"),
    ("VIF_15", r"15\.19"),
    ("OLS_9452", r"0\.9452"),
    ("OLS_9380", r"0\.9380"),
    ("ARI_9915", r"0\.9915"),
    ("ARI_9946", r"0\.9946"),
    ("Sil_5794", r"0\.5794"),
    ("Sil_5672", r"0\.5672"),
]

for dp in sorted(REPO.rglob("*.docx")):
    if any(x in str(dp) for x in [".git", "Archive"]):
        continue
    doc = docx.Document(dp)
    paras = [p.text.strip() for p in doc.paragraphs if p.text.strip()]
    tbl_cells = []
    for t in doc.tables:
        for r in t.rows:
            for c in r.cells:
                tbl_cells.append(c.text.strip())
    full_txt = "\n".join(paras + tbl_cells)
    words = len(full_txt.split())
    hits = {k: len(re.findall(pat, full_txt)) for k, pat in metric_patterns}
    hits = {k: v for k, v in hits.items() if v > 0}
    imgs = len(doc.inline_shapes)
    h1s = [p.text.strip() for p in doc.paragraphs if p.style and "Heading 1" in p.style.name and p.text.strip()]
    log(f"- {dp.relative_to(REPO)}: words={words}, paras={len(paras)}, tables={len(doc.tables)}, images={imgs}, hits={hits}")
    if h1s:
        log(f"    H1s({len(h1s)}): {h1s[:8]}")

# 2. Inspect Certification Bank CSV / XLSX vs Docx
log("\n====================================================================")
log("2. CERTIFICATION EXAM (.csv / .docx) AUDIT")
log("====================================================================")
csv_path = REPO / "08_Certification_And_Capstone/29Q_Certification_Bank_LMS.csv"
with csv_path.open(encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
log(f"CSV rows: {len(rows)} | Columns: {list(rows[0].keys()) if rows else []}")
csv_txt = csv_path.read_text(encoding="utf-8")
for k, pat in metric_patterns:
    c = len(re.findall(pat, csv_txt))
    if c:
        log(f"  CSV match {k}: {c}")
# Check explanations/rationales length in CSV
for idx, r in enumerate(rows[:5], 1):
    log(f"  Sample Q{idx} keys lens: " + ", ".join(f"{k}={len(str(v))}" for k, v in r.items()))

# 3. Inspect ALL 28 active notebooks (.ipynb)
log("\n====================================================================")
log("3. NOTEBOOKS (.ipynb) AUDIT (ALL 28 ACTIVE)")
log("====================================================================")
for nb_path in sorted(REPO.rglob("*.ipynb")):
    if any(x in str(nb_path) for x in [".git", "Archive"]):
        continue
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    cells = nb.get("cells", [])
    md_cells = [c for c in cells if c["cell_type"] == "markdown"]
    code_cells = [c for c in cells if c["cell_type"] == "code"]
    executed = sum(1 for c in code_cells if c.get("outputs") or c.get("execution_count"))
    md_words = sum(len("".join(c.get("source", [])).split()) for c in md_cells)
    full_nb = "\n".join("".join(c.get("source", [])) for c in cells)
    visa_hits = len(re.findall(r"\bVisa\b", full_nb))
    todos = len(re.findall(r"#\s*TODO", full_nb))
    hits = {k: len(re.findall(pat, full_nb)) for k, pat in metric_patterns if k != "Visa_brand"}
    hits = {k: v for k, v in hits.items() if v > 0}
    log(f"- {nb_path.relative_to(REPO)}: md={len(md_cells)} ({md_words}w), code={len(code_cells)} (exec={executed}), TODOs={todos}, Visa={visa_hits}, hits={hits}")

# 4. Inspect ALL 7 PowerPoint decks (.pptx) — slides, text depth, notes depth, commentary checks
log("\n====================================================================")
log("4. POWERPOINT SLIDE DECKS (.pptx) AUDIT (350 SLIDES + NOTES)")
log("====================================================================")
commentary_phrases = [
    r"\bSAY:", r"\bSHOW:", r"\bASK:", r"tell the class", r"tell participants",
    r"check here", r"read this", r"on this slide", r"point to", r"ask the room",
    r"facilitator note", r"instructor note",
]
for pptx_path in sorted(REPO.glob("0[1-7]_Mod*/*.pptx")):
    prs = Presentation(pptx_path)
    slide_word_counts = []
    note_word_counts = []
    note_para_counts = []
    short_slides = []
    short_notes = []
    commentary_slides = []
    visa_slides = 0
    all_deck_txt = []
    for i, s in enumerate(prs.slides, 1):
        stxt = "\n".join(sh.text_frame.text.strip() for sh in s.shapes if sh.has_text_frame and sh.text_frame.text.strip())
        # also include table cell text
        for sh in s.shapes:
            if sh.has_table:
                for row in sh.table.rows:
                    stxt += "\n" + " ".join(cell.text.strip() for cell in row.cells)
        ntxt = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide else ""
        all_deck_txt.append(stxt + "\n" + ntxt)
        sw = len(stxt.split())
        nw = len(ntxt.split())
        np_cnt = len([p for p in ntxt.split("\n\n") if p.strip()]) if ntxt else 0
        slide_word_counts.append(sw)
        note_word_counts.append(nw)
        note_para_counts.append(np_cnt)
        if sw < 45:
            short_slides.append((i, sw))
        if np_cnt < 4 or nw < 120:
            short_notes.append((i, np_cnt, nw))
        if re.search(r"\bVisa\b", stxt + " " + ntxt):
            visa_slides += 1
        for cp in commentary_phrases:
            if re.search(cp, ntxt, re.I):
                commentary_slides.append((i, cp))
                break
    joined = "\n".join(all_deck_txt)
    hits = {k: len(re.findall(pat, joined)) for k, pat in metric_patterns if k != "Visa_brand"}
    hits = {k: v for k, v in hits.items() if v > 0}
    log(f"- {pptx_path.relative_to(REPO)}: slides={len(prs.slides)}, avg_slide_w={sum(slide_word_counts)/len(prs.slides):.1f}, min_slide_w={min(slide_word_counts)}, avg_note_w={sum(note_word_counts)/len(prs.slides):.1f}, min_note_w={min(note_word_counts)}, min_paras={min(note_para_counts)}")
    log(f"    short_slides(<45w)={short_slides}, short_notes(<4p/<120w)={short_notes[:8]} (total {len(short_notes)}), commentary_hits={commentary_slides[:5]} (total {len(commentary_slides)}), visa_slides={visa_slides}")
    log(f"    metrics_hits={hits}")

OUT.write_text("\n".join(lines), encoding="utf-8")
print(f"Wrote audit report ({len(lines)} lines) -> {OUT}")
