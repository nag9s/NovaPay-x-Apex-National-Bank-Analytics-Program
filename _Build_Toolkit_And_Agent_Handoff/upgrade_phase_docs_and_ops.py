import os
import re
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
import docx_theme as T

SRC_DIR = "/home/antigravity/work/docx_src"
OUT_DIR = "/home/antigravity/work/docx_out"

TEXT_REPLACEMENTS = [
    ("Master_Slide_Deck.pptx", "Mod1_50Slides–Mod7_50Slides (Google Slides)"),
    ("Master_Slide_Deck", "Mod1_50Slides–Mod7_50Slides (Google Slides)"),
    ("5-PART ARCHITECTURAL BREAKDOWN:", "KEY CONCEPT:"),
    ("100% 5-Part Concept Standard (What • Why • How • When • Visa × Apex Use-Case) + Callouts",
     "Concept Cards (What • Why • How • When • Visa × Apex) + Practical Callouts"),
    ("100% Canonical Verified via load_visa_apex_data(seed=42)",
     "Deterministic seed=42 portfolio data (load_visa_apex_data)"),
    ("100% Validated LMS-Safe Questions", "Certification Review Questions"),
    ("Validated LMS-Safe Questions", "Review Questions"),
    ("Certified LMS-Safe Validated", "Exam-Aligned"),
    ("Celebrate the teachable moment! Remind the room", "Pause and point out"),
    ("Celebrate the teachable moment! Remind room", "Pause and point out"),
    ("Guide learners to upload", "Have the room open"),
    ("Welcome everyone! Over the next 16 hours, we are NOT going to analyze toy flower petals or random housing tables. You are stepping into a live joint analytics engagement",
     "Let's skip toy datasets. Over the next 16 hours we work one issuing-bank portfolio—Visa and Apex National Bank—end to end."),
    ("Congratulations! Your K-Means model",
     "Your team's K-Means model"),
]


def clean_prose_text(txt, is_code=False):
    if not txt:
        return txt
    out = txt
    for old, new in TEXT_REPLACEMENTS:
        out = out.replace(old, new)
    if not is_code:
        out = re.sub(r"`([^`\n]+)`", r"\1", out)
    return out


def clean_paragraph(p, is_code=False):
    full = p.text
    cleaned = clean_prose_text(full, is_code=is_code)
    if cleaned != full and p.runs:
        # Preserve run structure if possible, else replace across runs cleanly
        for r in p.runs:
            r.text = clean_prose_text(r.text, is_code=is_code)
        # Check cross-run string
        if p.text != cleaned:
            first_run = p.runs[0]
            first_run.text = cleaned
            for r in p.runs[1:]:
                r.text = ""


def classify_callout_style(txt, existing_fill):
    u = txt.upper()
    ef = (existing_fill or "").upper()
    if any(k in u for k in ["CONFIDENTIAL", "TRAP ALERT", "SYNTAX TRAP", "CRITICAL:", "NOT* TRUE", "NEVER BLAST"]):
        return "red" if ("CONFIDENTIAL" in u or "CRITICAL" in u or "SYNTAX TRAP" in u or "NOT* TRUE" in u) else "gold"
    if ef in ("FDEDEC", "FEF2F2"):
        return "red"
    if ef in ("FFFBEB", "FEF9E7"):
        return "gold"
    if ef in ("F0FDFA", "E8F6F3"):
        return "teal"
    return "navy"


def cell_highlight_for_value(txt):
    t = txt.strip()
    if not t:
        return None
    # Risk highlights (Soft Red)
    risk_markers = [
        "41.57%", "44.77%", "74.7%", "78.1%", "TypeError", "arr.size()", "arr.resixe",
        "df[isnull.sum()]", "Needs Coaching", "NEVER blast", "Stimulates spend on 74.7%",
        "100.0% Train", "70.8% Test", "drops 4", "92.1%", "30,335",
    ]
    if any(m in t for m in risk_markers):
        return ("FDEDEC", T.RGB_RED, True)
    # Positive/Champion highlights (Soft Teal)
    win_markers = [
        "6.87%", "81.0%", "Exemplary (5 pts)", "1,366,385.73", "0.5794", "0.9915",
        "0.9811", "84.4%", "82.0%", "0.8463", "SAFE", "Zero local footprint",
    ]
    if any(m in t for m in win_markers):
        return ("ECFDF5", T.RGB_TEAL, True)
    return None


def insert_figure_after_paragraph(doc, match_substr, img_path, caption, width_in=6.45):
    target_p = None
    for p in doc.paragraphs:
        if match_substr in p.text:
            target_p = p
            break
    if target_p is None:
        # Also search inside single-cell banner tables or table paragraphs? Fallback append
        return False

    # Create picture paragraph and caption paragraph using temporary helper then move XML after target_p
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(5)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(7)
    rc = p_cap.add_run(caption)
    T.format_run(rc, size=8.6, italic=True, color=T.RGB_MUTED)

    target_p._p.addnext(p_cap._p)
    target_p._p.addnext(p_img._p)
    return True


def insert_figure_after_table_matching(doc, tbl_match_substr, img_path, caption, width_in=6.45):
    target_tbl = None
    for tbl in doc.tables:
        if any(tbl_match_substr in c.text for r in tbl.rows for c in r.cells):
            target_tbl = tbl
            break
    if target_tbl is None:
        return False

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(5)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    p_img.add_run().add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(7)
    rc = p_cap.add_run(caption)
    T.format_run(rc, size=8.6, italic=True, color=T.RGB_MUTED)

    target_tbl._tbl.addnext(p_cap._p)
    target_tbl._tbl.addnext(p_img._p)
    return True


def upgrade_doc_tables_and_text(doc, content_width=6.9):
    # Clean paragraphs
    for p in doc.paragraphs:
        clean_paragraph(p, is_code=False)

    # Upgrade tables
    for t_idx, tbl in enumerate(doc.tables):
        n_rows = len(tbl.rows)
        n_cols = len(tbl.columns) if n_rows else 0
        if n_rows == 0 or n_cols == 0:
            continue

        c0_fill = (tbl.cell(0, 0)._tc.xpath(".//w:shd/@w:fill") or [""])[0].upper()
        c0_txt = tbl.cell(0, 0).text.strip()

        # Check code block (2x1 dark header #2C3E50)
        if n_rows == 2 and n_cols == 1 and c0_fill == "2C3E50":
            for p in tbl.cell(0, 0).paragraphs:
                clean_paragraph(p, is_code=True)
            T.set_cell_margins(tbl.cell(0, 0), top=70, bottom=70, left=120, right=120)
            T.set_cell_margins(tbl.cell(1, 0), top=90, bottom=90, left=120, right=120)
            T.set_cell_borders(tbl.cell(0, 0), top=(6, "2C3E50"), bottom=(6, T.TEAL_HEX), left=None, right=None)
            T.set_cell_borders(tbl.cell(1, 0), top=None, bottom=(6, "CBD5E1"), left=(18, "2C3E50"), right=(4, "CBD5E1"))
            continue

        # Check Banner (t_idx==0 or dark navy/teal 1x1 header)
        if n_rows == 1 and n_cols == 1 and c0_fill in ("1A1F71", "142668", "0F3D4C", "008080"):
            for p in tbl.cell(0, 0).paragraphs:
                clean_paragraph(p, is_code=False)
            T.set_row_cant_split(tbl.rows[0])
            T.set_cell_shading(tbl.cell(0, 0), T.NAVY_HEX if c0_fill != "008080" else T.TEAL_HEX)
            T.set_cell_margins(tbl.cell(0, 0), top=130, bottom=130, left=170, right=170)
            T.set_cell_borders(tbl.cell(0, 0), bottom=(18, T.VISA_GOLD_HEX))
            continue

        # Check 1x1 Callouts / Q&A Cards
        if n_rows == 1 and n_cols == 1:
            for p in tbl.cell(0, 0).paragraphs:
                clean_paragraph(p, is_code=False)
            # Determine if Q&A card vs Executive Callout
            is_quiz = c0_txt.startswith("Q") and ("Prompt:" in c0_txt or "Options:" in c0_txt)
            style = "navy" if is_quiz else classify_callout_style(c0_txt, c0_fill)
            styles = {
                "navy": ("EFF6FF" if not is_quiz else "F8FAFC", T.NAVY_HEX, T.RGB_NAVY),
                "gold": ("FFFBEB", T.GOLD_HEX, T.RGB_GOLD_DARK),
                "red": ("FEF2F2", T.RED_HEX, T.RGB_RED),
                "teal": ("F0FDFA", T.TEAL_HEX, T.RGB_TEAL),
            }
            bg_h, acc_h, lbl_rgb = styles[style]
            T.set_row_cant_split(tbl.rows[0])
            T.set_cell_shading(tbl.cell(0, 0), bg_h)
            T.set_cell_margins(tbl.cell(0, 0), top=95, bottom=95, left=160, right=140)
            T.set_cell_borders(
                tbl.cell(0, 0),
                top=(4, T.BORDER_HEX),
                left=(24 if not is_quiz else 14, acc_h),
                bottom=(4, T.BORDER_HEX),
                right=(4, T.BORDER_HEX),
            )
            if tbl.cell(0, 0).paragraphs and tbl.cell(0, 0).paragraphs[0].runs:
                for r in tbl.cell(0, 0).paragraphs[0].runs:
                    r.font.color.rgb = lbl_rgb
                    r.bold = True
            continue

        # Multi-row tables (Metadata 2-col, Concept Cards 6x2, or Data Tables)
        # Clean text inside every cell first
        for r in tbl.rows:
            for c in r.cells:
                for p in c.paragraphs:
                    clean_paragraph(p, is_code=False)

        is_metadata = (n_cols == 2 and c0_fill in ("EEF2F7", "F4F6F9", "F4F6FA"))
        if is_metadata:
            for r_i, row in enumerate(tbl.rows):
                T.set_row_cant_split(row)
                T.set_cell_shading(row.cells[0], "EEF2FF")
                T.set_cell_shading(row.cells[1], "FFFFFF" if r_i % 2 == 0 else T.ZEBRA_HEX)
                for c in row.cells:
                    T.set_cell_margins(c, top=75, bottom=75, left=110, right=110)
                    b_bot = (8, T.NAVY_HEX) if r_i == n_rows - 1 else (4, "E2E8F0")
                    b_top = (8, T.NAVY_HEX) if r_i == 0 else (4, "E2E8F0")
                    T.set_cell_borders(c, top=b_top, bottom=b_bot, left=None, right=None)
                for p in row.cells[0].paragraphs:
                    for run in p.runs:
                        run.bold = True
                        run.font.color.rgb = T.RGB_NAVY_DARK
        else:
            # Header + Zebra Data Table + Highlights!
            tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
            for r_i, row in enumerate(tbl.rows):
                T.set_row_cant_split(row)
                if r_i == 0:
                    T.set_row_header(row)
                for c_i, cell in enumerate(row.cells):
                    cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                    T.set_cell_margins(cell, top=78, bottom=78, left=100, right=100)
                    if r_i == 0:
                        T.set_cell_shading(cell, T.NAVY_HEX)
                        T.set_cell_borders(cell, top=(8, T.NAVY_HEX), bottom=(12, T.VISA_GOLD_HEX), left=None, right=None)
                        for p in cell.paragraphs:
                            for run in p.runs:
                                run.font.color.rgb = T.RGB_WHITE
                                run.bold = True
                    else:
                        is_concept_row5 = (n_rows == 6 and n_cols == 2 and r_i == 5 and c_i == 1)
                        hl = cell_highlight_for_value(cell.text) if c_i > 0 or "Visa" in cell.text else None
                        if is_concept_row5:
                            T.set_cell_shading(cell, "FFFBEB")
                        elif hl:
                            bg_h, txt_rgb, is_b = hl
                            T.set_cell_shading(cell, bg_h)
                            for p in cell.paragraphs:
                                for run in p.runs:
                                    run.font.color.rgb = txt_rgb
                                    run.bold = is_b
                        else:
                            default_bg = "EEF2F7" if (n_rows == 6 and n_cols == 2 and c_i == 0) else ("FFFFFF" if (r_i - 1) % 2 == 0 else T.ZEBRA_HEX)
                            T.set_cell_shading(cell, default_bg)
                            if n_rows == 6 and n_cols == 2 and c_i == 0:
                                for p in cell.paragraphs:
                                    for run in p.runs:
                                        run.font.color.rgb = T.RGB_NAVY_DARK
                                        run.bold = True
                        b_bot = (8, T.NAVY_HEX) if r_i == n_rows - 1 else (4, "E2E8F0")
                        T.set_cell_borders(cell, top=(4, "E2E8F0"), bottom=b_bot, left=None, right=None)


def process_all():
    os.makedirs(OUT_DIR, exist_ok=True)
    targets = [
        "Phase1_Ch0_Ch1_Visa_Apex_Textbook.docx",
        "Phase2_Ch2_Visa_Apex_Textbook.docx",
        "Phase3_Ch3_Visa_Apex_Textbook_v2.docx",
        "Mod7_Capstone_Brief_Rubric.docx",
        "Onboarding_Troubleshooting_Kit.docx",
        "29Q_Certification_Bank.docx",
    ]
    for name in targets:
        src = os.path.join(SRC_DIR, name)
        out = os.path.join(OUT_DIR, name)
        doc = Document(src)

        if name in ("Phase1_Ch0_Ch1_Visa_Apex_Textbook.docx", "Phase2_Ch2_Visa_Apex_Textbook.docx"):
            T.set_page_margins(doc, top=0.65, bottom=0.65, left=0.72, right=0.72)
        else:
            T.set_page_margins(doc, top=0.60, bottom=0.60, left=0.62, right=0.62)

        upgrade_doc_tables_and_text(doc)

        # Embed high-DPI charts contextually!
        if name == "Phase1_Ch0_Ch1_Visa_Apex_Textbook.docx":
            insert_figure_after_table_matching(
                doc, "Economic Lever",
                "/home/antigravity/work/charts_mod1/m1_chart_asymmetric_pnl.png",
                "Figure 0.1B: Why one $5,000 charge-off wipes out interchange earned across $270,270 of clean purchases.",
                width_in=6.5,
            )
        elif name == "Phase2_Ch2_Visa_Apex_Textbook.docx":
            insert_figure_after_table_matching(
                doc, "Column Name",
                "/home/antigravity/work/charts_mod2/mod2_null_audit.png",
                "Figure 2.1B: Bureau missingness audit (9 NaNs = 0.9%) and Visa tier anomaly scan.",
                width_in=6.5,
            )
        elif name == "Phase3_Ch3_Visa_Apex_Textbook_v2.docx":
            insert_figure_after_paragraph(
                doc, "3.1 Measures of Central Tendency",
                "/home/antigravity/work/charts_mod3/mod3_tier_mean_vs_median.png",
                "Figure 3.0A: Tier-by-tier Mean vs. Median spend showing tail pull across all four card products.",
                width_in=6.5,
            )
            insert_figure_after_paragraph(
                doc, "3.3 Distribution Shape:",
                "/home/antigravity/work/charts_mod3/mod3_three_shapes_skewness.png",
                "Figure 3.0B: Negative vs. symmetric (age skew +0.29) vs. right-skewed card spend (skew +2.515).",
                width_in=6.5,
            )
            insert_figure_after_paragraph(
                doc, "3.4 Covariance & Correlation",
                "/home/antigravity/work/charts_mod3/mod3_util_and_collinearity.png",
                "Figure 3.0C: Utilization default separation (r = -0.5590) and severe collinearity (prev_quarter_spend vs. avg_monthly_spend, r = +0.9990).",
                width_in=6.5,
            )
        elif name == "Mod7_Capstone_Brief_Rubric.docx":
            insert_figure_after_table_matching(
                doc, "Evaluation Criterion",
                "/home/antigravity/work/charts_mod7/mod7_psi_and_ab_mlops.png",
                "Figure C.2: Measurement & Drift benchmark — Monthly PSI triggers (>0.25 Red Alert) & 10% randomized holdout lift.",
                width_in=6.6,
            )
        elif name == "Onboarding_Troubleshooting_Kit.docx":
            insert_figure_after_table_matching(
                doc, "Day & Slot",
                "/home/antigravity/work/charts_mod1/m1_chart_crispdm_effort.png",
                "Program Effort Breakdown: Why 40–50% of our 16-hour roadmap prioritizes Data Prep & Validation before fitting ML.",
                width_in=6.5,
            )

        doc.save(out)
        print(f"Upgraded {out}: {os.path.getsize(out)/1024:.1f} KB, imgs={len(doc.inline_shapes)}")


if __name__ == "__main__":
    process_all()
