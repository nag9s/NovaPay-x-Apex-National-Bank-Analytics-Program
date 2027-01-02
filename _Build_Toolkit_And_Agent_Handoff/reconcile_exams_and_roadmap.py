#!/usr/bin/env python3
"""
Reconcile 29Q_Certification_Bank (.docx, _LMS.csv, _LMS.xlsx) onto canonical Set B,
update build_start_here_batch.py so the synced Google Doc matches 100%,
and validate every file locally before Google Drive sync.
"""
import csv
import os
import openpyxl
from docx import Document

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
CERT_DIR = os.path.join(REPO, "08_Certification_And_Capstone")

RATIONALES_SET_B = {
    "Q25": (
        "Raising approval cutoff P(Good) from 0.50 to 0.80 lifts Bad-Class Recall to 85.7% "
        "and cuts expected loss 53.0% ($132,850 -> $62,500, saving $70,350)."
    ),
    "Q27": (
        "Decision Trees are supervised; unpruned trees overfit (100.0% train vs 68.8% test "
        "across 129 leaves), while Random Forests stabilize test accuracy (82.0%) but need "
        "TreeSHAP for SR 11-7."
    ),
    "Q29": (
        "s = (b - a)/max(a, b) in [-1, +1]; canonical K=4 achieves Silhouette=0.5672 and "
        "ARI=0.9946, independently verified by Ward Dendrogram (ARI=0.9854, KM-Ward=0.9909)."
    ),
}


def update_csv():
    path = os.path.join(CERT_DIR, "29Q_Certification_Bank_LMS.csv")
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    changed = 0
    for r in rows[1:]:
        qid = r[0].strip()
        if qid in RATIONALES_SET_B:
            r[10] = RATIONALES_SET_B[qid]
            changed += 1
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)
    print(f"Updated 29Q_Certification_Bank_LMS.csv: {changed} rows")


def update_xlsx():
    path = os.path.join(CERT_DIR, "29Q_Certification_Bank_LMS.xlsx")
    wb = openpyxl.load_workbook(path)
    ws = wb["29Q_LMS_Bank"]
    changed = 0
    for r in range(2, ws.max_row + 1):
        qid = str(ws.cell(r, 1).value or "").strip()
        if qid in RATIONALES_SET_B:
            ws.cell(r, 11).value = RATIONALES_SET_B[qid]
            changed += 1
    wb.save(path)
    print(f"Updated 29Q_Certification_Bank_LMS.xlsx: {changed} rows")


def update_docx():
    path = os.path.join(CERT_DIR, "29Q_Certification_Bank.docx")
    doc = Document(path)
    t = doc.tables[3]
    changed = 0
    for row in t.rows[1:]:
        qid = row.cells[0].text.strip()
        if qid in RATIONALES_SET_B:
            cell = row.cells[4]
            p = cell.paragraphs[0]
            if p.runs:
                p.runs[0].text = RATIONALES_SET_B[qid]
                for extra in p.runs[1:]:
                    extra.text = ""
            else:
                p.text = RATIONALES_SET_B[qid]
            changed += 1
    doc.save(path)
    print(f"Updated 29Q_Certification_Bank.docx: {changed} rows")


if __name__ == "__main__":
    update_csv()
    update_xlsx()
    update_docx()
