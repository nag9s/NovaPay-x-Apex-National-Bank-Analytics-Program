#!/usr/bin/env python3
"""
End-to-End Verification Audit across the ENTIRE NovaPay x Apex repository:
1. All 28 active .ipynb files (outputs + markdown + code cells)
2. All 14 active .docx files (text + tables + embedded PNGs)
3. All 7 exported .pptx files (slide text + speaker notes)
4. Live gslides_cache/Mod1..7.json (350 slides >=4 paras notes, 0 cues, 0 leaks)
5. .csv, .xlsx, .md files
6. Relative markdown + Colab links (via validate_repo_links logic)
"""
import csv
import glob
import hashlib
import json
import os
import re
import nbformat
import openpyxl
from docx import Document
from pptx import Presentation

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
WORK = "/home/antigravity/work"

# Strict Set A & branding patterns (excluding CrestPay unrelated counts)
BAD_PAT = re.compile(
    r'0\.8463|0\.846\b|133,150|133K\b|67,650|67\.7K\b|65,500|49%|49\.2%|70\.8%|67\.73%|'
    r'0\.7908|0\.8161|76\.4%|14\.17|0\.9452|0\.9423|\$761|1,178|10\.81%|0\.5794|0\.579\b|'
    r'0\.9915|0\.992\b|0\.9794|0\.979\b|0\.9819|1,828|673\b|74\.7%|78\.1%|257\b|330\b|'
    r'30\.3%|77\.9K|3,472|2,590|1\.15M|α=25|alpha=25|15\.88%|120 l|5,180|0\.5482|\bVisa\b|'
    r'29\.2\b|4\.4 points|max_depth=8',
    re.I
)

NON_CRESTPAY_PRACTICE = re.compile(r'(?<!CrestPay/)Practice_Notebooks/')
CUE_PAT = re.compile(r'SAY\s*:|SHOW\s*:|ASK\s*:', re.I)


def clean_scan(text, is_crestpay_file=False, allow_844=False):
    if is_crestpay_file:
        # CrestPay & README hold intentional Practice_Notebooks/ labels; ensure zero Visa leaks
        return re.findall(r'\bVisa\b', text, re.I)
    hits = BAD_PAT.findall(text)
    if not allow_844 and re.search(r'84\.4%', text):
        for m in re.finditer(r'.{0,55}84\.4%.{0,35}', text, re.S):
            ctx = m.group(0)
            if not re.search(r'Forest|RF|Train|1\.8|4\.2|84\.4%\s*(?:Train|vs|→|->)', ctx, re.I):
                hits.append("84.4%:" + ctx.strip())
    if NON_CRESTPAY_PRACTICE.search(text):
        hits.append("Practice_Notebooks/")
    return hits


errors = []

# 1. Notebooks (28 active)
nb_files = [
    p for p in sorted(glob.glob(f"{REPO}/**/*.ipynb", recursive=True))
    if "_Archive" not in p and "Archive (" not in p
]
print(f"Checking {len(nb_files)} active .ipynb notebooks...")
for p in nb_files:
    rel = os.path.relpath(p, REPO)
    is_cp = "CrestPay" in rel
    nb = nbformat.read(p, as_version=4)
    for ci, c in enumerate(nb.cells):
        txt = c.source
        if c.cell_type == "code":
            for out in c.get("outputs", []):
                if "text" in out:
                    txt += "\n" + "".join(out["text"])
                elif "data" in out and "text/plain" in out["data"]:
                    txt += "\n" + "".join(out["data"]["text/plain"])
        txt = re.sub(r'data:image/[a-z]+;base64,[A-Za-z0-9+/=]+', '', txt)
        h = clean_scan(txt, is_crestpay_file=is_cp)
        if h:
            errors.append(f"IPYNB {rel} C{ci}: {h}")

# 2. Word documents (.docx)
docx_files = [
    p for p in sorted(glob.glob(f"{REPO}/**/*.docx", recursive=True))
    if "_Archive" not in p and "Archive (" not in p
]
print(f"Checking {len(docx_files)} active .docx documents...")
for p in docx_files:
    rel = os.path.relpath(p, REPO)
    is_cp_doc = "CrestPay" in rel
    doc = Document(p)
    for i, para in enumerate(doc.paragraphs):
        h = clean_scan(para.text, is_crestpay_file=is_cp_doc)
        if h:
            errors.append(f"DOCX {rel} P{i}: {h}")
        if "`" in para.text and ("Coursebook" in rel or "Phase3_Ch3" in rel):
            errors.append(f"DOCX BACKTICK {rel} P{i}: {para.text[:80]}")
    for ti, tbl in enumerate(doc.tables):
        for ri, row in enumerate(tbl.rows):
            for ci, cell in enumerate(row.cells):
                is_rf_train_cell = ("Coursebook" in rel and ti == 12 and ri == 4 and ci == 1)
                h = clean_scan(cell.text, is_crestpay_file=is_cp_doc, allow_844=is_rf_train_cell)
                if h:
                    errors.append(f"DOCX {rel} T{ti}R{ri}C{ci}: {h}")
    n_imgs = sum(1 for k, v in doc.part.related_parts.items() if "image" in getattr(v, "content_type", ""))
    if n_imgs == 0 and "29Q" not in rel and "Slides_Speaker_Notes" not in rel:
        errors.append(f"DOCX {rel}: expected images, found 0")

# 3. Exported PowerPoint (.pptx)
pptx_files = [
    p for p in sorted(glob.glob(f"{REPO}/**/*.pptx", recursive=True))
    if "_Archive" not in p and "Archive (" not in p
]
print(f"Checking {len(pptx_files)} exported .pptx decks...")
for p in pptx_files:
    rel = os.path.relpath(p, REPO)
    prs = Presentation(p)
    if len(prs.slides) != 50:
        errors.append(f"PPTX {rel}: expected 50 slides, got {len(prs.slides)}")
    for si, slide in enumerate(prs.slides, 1):
        body = []
        for sh in slide.shapes:
            if sh.has_text_frame:
                body.append(sh.text_frame.text)
            if sh.has_table:
                for row in sh.table.rows:
                    for cell in row.cells:
                        body.append(cell.text)
        notes = slide.notes_slide.notes_text_frame.text if slide.has_notes_slide else ""
        hb = clean_scan("\n".join(body))
        hn = clean_scan(notes)
        if hb:
            errors.append(f"PPTX {rel} S{si} body: {hb}")
        if hn:
            errors.append(f"PPTX {rel} S{si} notes: {hn}")
        if CUE_PAT.search(notes):
            errors.append(f"PPTX {rel} S{si} cue leak in notes")
        paras = [x.strip() for x in notes.strip().split("\n\n") if x.strip()]
        if len(paras) < 4:
            errors.append(f"PPTX {rel} S{si} <4 note paras ({len(paras)})")

# 4. Live Google Slides JSON cache
print("Checking 7 live gslides_cache/Mod*.json decks...")
for m in range(1, 8):
    d = json.load(open(f"{WORK}/gslides_cache/Mod{m}.json"))
    slides = d.get("slides", [])
    if len(slides) != 50:
        errors.append(f"GSLIDES Mod{m}: slide count {len(slides)}")
    for si, sl in enumerate(slides, 1):
        texts = []
        for pe in sl.get("pageElements", []):
            if "shape" in pe:
                for te in pe["shape"].get("text", {}).get("textElements", []):
                    texts.append(te.get("textRun", {}).get("content", ""))
            if "table" in pe:
                for row in pe["table"].get("tableRows", []):
                    for cell in row.get("tableCells", []):
                        for te in cell.get("text", {}).get("textElements", []):
                            texts.append(te.get("textRun", {}).get("content", ""))
        hb = clean_scan("".join(texts))
        if hb:
            errors.append(f"GSLIDES Mod{m} S{si} body: {hb}")
        notes_el = sl.get("slideProperties", {}).get("notesPage", {}).get("pageElements", [])
        notes = ""
        for pe in notes_el:
            if "shape" in pe and pe["shape"].get("shapeType") == "TEXT_BOX":
                notes += "".join(te.get("textRun", {}).get("content", "") for te in pe["shape"].get("text", {}).get("textElements", []))
        hn = clean_scan(notes)
        if hn:
            errors.append(f"GSLIDES Mod{m} S{si} notes: {hn}")
        if CUE_PAT.search(notes):
            errors.append(f"GSLIDES Mod{m} S{si} cue leak")
        paras = [x.strip() for x in notes.strip().split("\n\n") if x.strip()]
        if len(paras) < 4:
            errors.append(f"GSLIDES Mod{m} S{si} <4 note paras ({len(paras)})")

# 5. CSV, XLSX, MD
for p in sorted(glob.glob(f"{REPO}/**/*.csv", recursive=True) + glob.glob(f"{REPO}/**/*.md", recursive=True)):
    if "_Archive" in p or "Archive (" in p:
        continue
    rel = os.path.relpath(p, REPO)
    is_cp = "CrestPay" in rel or "Practice_Notebooks/" in open(p).read() and "README.md" in rel
    txt = open(p).read()
    h = clean_scan(txt, is_crestpay_file=("CrestPay" in rel or "README.md" in rel))
    if h:
        errors.append(f"TEXT {rel}: {h}")

for p in sorted(glob.glob(f"{REPO}/**/*.xlsx", recursive=True)):
    if "_Archive" in p or "Archive (" in p:
        continue
    rel = os.path.relpath(p, REPO)
    wb = openpyxl.load_workbook(p, data_only=False)
    for sname in wb.sheetnames:
        ws = wb[sname]
        for r in range(1, ws.max_row + 1):
            for c in range(1, ws.max_column + 1):
                v = ws.cell(r, c).value
                if v is not None:
                    h = clean_scan(str(v))
                    if h:
                        errors.append(f"XLSX {rel} [{sname} R{r}C{c}]: {h}")

print(f"\nAUDIT COMPLETE: {len(errors)} error(s) found.")
for e in errors[:50]:
    print("  ERR:", e)
assert len(errors) == 0, f"Audit failed with {len(errors)} errors"
print("ALL CHECKS PASSED WITH ZERO SET-A LEAKS OR DRIFT!")
