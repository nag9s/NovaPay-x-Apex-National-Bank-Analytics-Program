#!/usr/bin/env python3
"""
Build Instructor Speaker Notes across all 28 notebooks (.ipynb) AND 8 print/second-screen Word manuals (.docx):
1. Appends clean, collapsed HTML <details> drawers into existing preceding Markdown cells
   without shifting any cell index or clearing any output/image.
2. Generates 7 module companion guides (Mod1..7_Notebook_Speaker_Notes.docx) covering Pre-Read + Main labs,
   plus 1 CrestPay companion guide (CrestPay_Notebooks_Speaker_Notes.docx) covering all 7 Practice + 7 Solutions.
"""
import html
import os
import re
import sys
import nbformat
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

WORK = "/home/antigravity/work"
REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
PLOTS_DIR = f"{WORK}/nb_inspect/plots"

sys.path.insert(0, WORK)
import docx_theme as dt
from speaker_notes_lib import ALL_NOTES

START_TAG = "<!-- INSTRUCTOR_NOTES_START -->"
END_TAG = "<!-- INSTRUCTOR_NOTES_END -->"

NAVY_RGB = RGBColor(0x1A, 0x1F, 0x71)
SLATE_RGB = RGBColor(0x33, 0x41, 0x55)
MUTED_RGB = RGBColor(0x64, 0x74, 0x8B)
TEAL_RGB = RGBColor(0x00, 0x80, 0x80)


def md_inline_to_html(text: str) -> str:
    """Escape HTML safely and render **bold** and `code` inline without any # markdown headings."""
    s = html.escape(text, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code style='background:#eef2f7;padding:1px 4px;border-radius:3px;font-size:0.9em;'>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<b>\1</b>", s)
    return s


def clean_prose_for_docx(text: str) -> str:
    """Strip markdown syntax cleanly for plain executive Word body/callout paragraphs."""
    s = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    s = re.sub(r"`([^`]+)`", r"\1", s)
    return s


def render_html_drawer(note: dict, step_no: int | None = None) -> str:
    """Render one collapsed HTML <details> block (NO markdown # headers!)."""
    is_prac = bool(note.get("is_practice", False))
    cidx = note["code_idx"]
    title = html.escape(note["title"], quote=False)
    timing = html.escape(note["timing"], quote=False)
    cell_tag = f"Step {step_no} (Cell {cidx})" if step_no is not None else f"Cell {cidx}"

    if is_prac:
        border_col = "#D97706"
        bg_col = "#FFFBEB"
        summary_label = f"🎯 Read-Aloud Coaching Notes &amp; Table — {cell_tag}: {title} (No Spoilers) · {timing}"
        spoken_lbl = "Read-Aloud Coaching Notes (No Spoilers)"
        stmt_hdr = ["Construct &amp; Parameter Hint", "Concept &amp; Arguments Purpose", "Sanity Target &amp; Common Slip"]
    else:
        border_col = "#1A1F71"
        bg_col = "#F8FAFC"
        summary_label = f"🎙️ Read-Aloud Speaker Notes &amp; Table — {cell_tag}: {title} ({timing})"
        spoken_lbl = "Read-Aloud Speaker Notes"
        stmt_hdr = ["Code Statement &amp; Key Parameters", "What It Executes / Arguments Explained", "Output / Graph Interpretation &amp; Watchouts"]

    spoken_paras = [p.strip() for p in re.split(r"\n\s*\n", note["spoken"].strip()) if p.strip()]
    spoken_html_inner = "".join(f"<p style='margin:6px 0;'>{md_inline_to_html(p)}</p>" for p in spoken_paras)

    rows_html = []
    for stmt, what, why in note["statements"]:
        rows_html.append(
            "<tr>"
            f"<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:30%;'><code>{html.escape(stmt, quote=False)}</code></td>"
            f"<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:34%;'>{md_inline_to_html(what)}</td>"
            f"<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:36%;'>{md_inline_to_html(why)}</td>"
            "</tr>"
        )
    out_row_lbl = "Expected Sanity Target" if is_prac else "Executed Output Summary"
    out_row_note = "Target validation threshold (no spoilers)" if is_prac else "Reconciled seed=42 output benchmark"
    rows_html.append(
        "<tr style='background:#f8fafc;'>"
        f"<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:30%;'><b>{out_row_lbl}</b></td>"
        f"<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:34%;'>{md_inline_to_html(note['output_interp'])}</td>"
        f"<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:36%;'>{out_row_note}</td>"
        "</tr>"
    )
    if note.get("diagram_interp"):
        rows_html.append(
            "<tr style='background:#f1f5f9;'>"
            "<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:30%;'><b>Graph / Visual Interpretation</b></td>"
            f"<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:34%;'>{md_inline_to_html(note['diagram_interp'])}</td>"
            "<td style='border:1px solid #cbd5e1;padding:6px;vertical-align:top;width:36%;'>Panel axes, visual proof &amp; pattern reading</td>"
            "</tr>"
        )

    block = (
        f"<details style='margin-top:10px;border:1px solid #cbd5e1;border-left:4px solid {border_col};"
        f"border-radius:4px;background:{bg_col};padding:6px 10px;'>\n"
        f"<summary style='cursor:pointer;font-weight:600;color:{border_col};font-size:0.95em;'>"
        f"{summary_label}</summary>\n"
        "<div style='margin-top:8px;font-size:0.92em;line-height:1.48;color:#1e293b;'>\n"
        f"<div style='background:#ffffff;border:1px solid #cbd5e1;border-left:3px solid {border_col};border-radius:4px;padding:8px 12px;margin:4px 0 10px 0;'>\n"
        f"<div style='font-weight:700;color:{border_col};margin-bottom:4px;'>{spoken_lbl}</div>\n"
        f"{spoken_html_inner}\n"
        "</div>\n"
        "<table style='width:100%;border-collapse:collapse;margin:8px 0;background:#ffffff;font-size:0.92em;'>\n"
        "<thead><tr style='background:#1A1F71;color:#ffffff;'>"
        f"<th style='border:1px solid #cbd5e1;padding:6px;text-align:left;'>{stmt_hdr[0]}</th>"
        f"<th style='border:1px solid #cbd5e1;padding:6px;text-align:left;'>{stmt_hdr[1]}</th>"
        f"<th style='border:1px solid #cbd5e1;padding:6px;text-align:left;'>{stmt_hdr[2]}</th>"
        "</tr></thead>\n"
        f"<tbody>{''.join(rows_html)}</tbody>\n"
        "</table>\n"
        "</div>\n</details>"
    )
    return block


def inject_notes_into_notebooks():
    """Idempotently inject collapsed HTML <details> drawers into all 28 notebooks."""
    total_drawers = 0
    for rel, notes in sorted(ALL_NOTES.items()):
        path = f"{REPO}/{rel}"
        nb = nbformat.read(path, as_version=4)

        # Strip any prior injected notes first for clean idempotency
        for cell in nb.cells:
            if cell.cell_type == "markdown" and START_TAG in cell.source:
                cell.source = re.sub(
                    rf"\n*{re.escape(START_TAG)}.*?{re.escape(END_TAG)}",
                    "",
                    cell.source,
                    flags=re.S,
                ).rstrip()

        # Group by target_md_idx preserving ascending code_idx order & compute logical Code Step 1..N
        notes_sorted = sorted(notes, key=lambda x: x["code_idx"])
        step_map = {e["code_idx"]: step_i for step_i, e in enumerate(notes_sorted, 1)}
        by_md = {}
        for entry in notes_sorted:
            assert entry["target_md_idx"] == entry["code_idx"] - 1, (
                f"{rel} C{entry['code_idx']} not 1-to-1 adjacent with MD C{entry['target_md_idx']}"
            )
            by_md.setdefault(entry["target_md_idx"], []).append(entry)

        orig_len = len(nb.cells)
        for md_idx, entries in sorted(by_md.items()):
            assert nb.cells[md_idx].cell_type == "markdown", f"{rel} C{md_idx} is not markdown!"
            drawers_html = "\n\n".join(render_html_drawer(e, step_no=step_map[e["code_idx"]]) for e in entries)
            total_drawers += len(entries)
            base_src = nb.cells[md_idx].source.rstrip()
            nb.cells[md_idx].source = f"{base_src}\n\n{START_TAG}\n{drawers_html}\n{END_TAG}"

        assert len(nb.cells) == orig_len, f"Cell count mutated in {rel}!"
        nbformat.write(nb, path)
    print(f"Injected {total_drawers} 1-to-1 collapsed <details> note drawers across {len(ALL_NOTES)} notebooks (zero cell shifts).")


def add_code_box_docx(doc: Document, title: str, code_text: str):
    """Render a compact shaded monospace code panel inside Word (zero truncation on analytics code)."""
    # Trim verbose identical setup generator definitions so code boxes stay crisp & focused
    lines = code_text.splitlines()
    compact_lines = []
    skip_loader = False
    for line in lines:
        if line.startswith("def load_novapay_apex_data") or line.startswith("def load_crestpay_horizon_data"):
            compact_lines.append("# [Deterministic seed=42 data generator function embedded in cell — body condensed]")
            skip_loader = True
        elif skip_loader and (line.startswith("cardholders_df,") or line.startswith("merchants_df,")):
            skip_loader = False
            compact_lines.append(line)
        elif not skip_loader:
            compact_lines.append(line)
    clean_code = "\n".join(compact_lines).strip()

    tbl = doc.add_table(rows=1, cols=1)
    cell = tbl.cell(0, 0)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F1F5F9"/>'))
    tcPr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        '<w:left w:val="single" w:sz="18" w:color="334155"/>'
        '<w:top w:val="single" w:sz="4" w:color="CBD5E1"/>'
        '<w:right w:val="single" w:sz="4" w:color="CBD5E1"/>'
        '<w:bottom w:val="single" w:sz="4" w:color="CBD5E1"/>'
        '</w:tcBorders>'
    ))
    mar = OxmlElement("w:tcMar")
    for side, val in [("top", "80"), ("bottom", "80"), ("left", "140"), ("right", "120")]:
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), val)
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcPr.append(mar)

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(2)
    r_hdr = p0.add_run(title)
    r_hdr.bold = True
    r_hdr.font.size = Pt(8.5)
    r_hdr.font.color.rgb = NAVY_RGB

    p1 = cell.add_paragraph()
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(0)
    p1.paragraph_format.line_spacing = 1.08
    r_code = p1.add_run(clean_code)
    r_code.font.name = "DejaVu Sans Mono"
    r_code.font.size = Pt(7.6)
    r_code.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def add_spoken_script_box_docx(doc: Document, label: str, body_text: str, style: str = "navy"):
    """Render a multi-paragraph verbatim read-aloud speaker script panel (page-breakable, styled inline code)."""
    is_gold = (style == "gold")
    bg_hex = "FFFBEB" if is_gold else "EFF6FF"
    accent_hex = "D97706" if is_gold else "1A1F71"
    lbl_rgb = RGBColor(0x92, 0x40, 0x0E) if is_gold else NAVY_RGB

    tbl = doc.add_table(rows=1, cols=1)
    cell = tbl.cell(0, 0)
    cell.width = Inches(7.14)
    tcPr = cell._tc.get_or_add_tcPr()
    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{bg_hex}"/>'))
    tcPr.append(parse_xml(
        f'<w:tcBorders {nsdecls("w")}>'
        f'<w:left w:val="single" w:sz="24" w:color="{accent_hex}"/>'
        '<w:top w:val="single" w:sz="4" w:color="CBD5E1"/>'
        '<w:right w:val="single" w:sz="4" w:color="CBD5E1"/>'
        '<w:bottom w:val="single" w:sz="4" w:color="CBD5E1"/>'
        '</w:tcBorders>'
    ))
    mar = OxmlElement("w:tcMar")
    for side, val in [("top", "110"), ("bottom", "100"), ("left", "180"), ("right", "160")]:
        el = OxmlElement(f"w:{side}")
        el.set(qn("w:w"), val)
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcPr.append(mar)

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(4)
    p0.paragraph_format.keep_with_next = True
    r_hdr = p0.add_run(label.upper())
    r_hdr.bold = True
    r_hdr.font.name = "Segoe UI"
    r_hdr.font.size = Pt(9.0)
    r_hdr.font.color.rgb = lbl_rgb

    paras = [p.strip() for p in re.split(r"\n\s*\n", body_text.strip()) if p.strip()]
    for idx, para_txt in enumerate(paras):
        # Clean bold stars cleanly while preserving inline `code` highlights
        cleaned_txt = re.sub(r"\*\*([^*]+)\*\*", r"\1", para_txt)
        p_body = cell.add_paragraph()
        p_body.paragraph_format.space_before = Pt(0)
        p_body.paragraph_format.space_after = Pt(0 if idx == len(paras) - 1 else 5)
        p_body.paragraph_format.line_spacing = 1.16

        tokens = re.split(r"(`[^`]+`)", cleaned_txt)
        for tok in tokens:
            if not tok:
                continue
            if tok.startswith("`") and tok.endswith("`"):
                rc = p_body.add_run(tok[1:-1])
                rc.font.name = "DejaVu Sans Mono"
                rc.font.size = Pt(8.8)
                rc.font.color.rgb = NAVY_RGB
            else:
                rb = p_body.add_run(tok)
                rb.font.name = "Segoe UI"
                rb.font.size = Pt(9.5)
                rb.font.color.rgb = SLATE_RGB

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)


def append_notebook_to_docx(doc: Document, rel: str, notes: list, is_crestpay_doc: bool = False):
    """Append full notebook breakdown (cells, code, statements, plots, coach/speaker notes) to Document."""
    nb = nbformat.read(f"{REPO}/{rel}", as_version=4)
    fname = os.path.basename(rel)
    is_prac = any(n.get("is_practice") for n in notes)

    role_tag = (
        "CRESTPAY PRACTICE LAB (COACHING — NO SPOILERS)"
        if is_prac
        else ("CRESTPAY SOLUTIONS DEBRIEF" if is_crestpay_doc else ("PRE-READ LAB" if "00_PreRead" in fname else "MAIN LIVE LAB"))
    )
    banner_col = "D97706" if is_prac else ("0F766E" if is_crestpay_doc else "1A1F71")
    dt.add_chapter_banner(
        doc,
        role_tag,
        fname.replace(".ipynb", "").replace("_", " "),
        f"Source Path: {rel} · Total Code Cells Covered: {len(notes)}",
        bg_hex=banner_col,
    )

    # Overview index table for quick classroom jumping
    notes_sorted = sorted(notes, key=lambda x: x["code_idx"])
    ov_rows = [
        [f"Step {s_no} (Cell {n['code_idx']})", n["title"], n["timing"], "Yes (Plot Attached)" if n["plot_file"] else "Console / Data"]
        for s_no, n in enumerate(notes_sorted, 1)
    ]
    dt.add_styled_table(
        doc,
        ["Code Step (Cell)", "Topic / Analytical Construct", "Pacing", "Artifact Type"],
        ov_rows,
        col_widths=[1.20, 3.10, 1.35, 1.35],
        font_size=8.5,
    )

    for s_no, n in enumerate(notes_sorted, 1):
        cidx = n["code_idx"]
        code_src = nb.cells[cidx].source
        cell_tag = f"Step {s_no} (Cell {cidx})"
        dt.add_section_heading(doc, f"{cell_tag}: {n['title']}  [{n['timing']}]", space_before=12, space_after=4, size=12.0)

        code_label = f"Starter Exercise Stub — {cell_tag} (Keep Spoilers Hidden)" if n.get("is_practice") else f"Executed Code — {cell_tag}"
        add_code_box_docx(doc, code_label, code_src)

        add_spoken_script_box_docx(
            doc,
            "Read-Aloud Coaching Notes (No Spoilers)"
            if n.get("is_practice")
            else "Read-Aloud Speaker Notes",
            n["spoken"],
            style="gold" if n.get("is_practice") else "navy",
        )

        stmt_rows = [[s, clean_prose_for_docx(w), clean_prose_for_docx(y)] for s, w, y in n["statements"]]
        stmt_rows.append(
            [
                "Expected Sanity Target" if n.get("is_practice") else "Executed Output Summary",
                clean_prose_for_docx(n["output_interp"]),
                "Target validation threshold (no spoilers)" if n.get("is_practice") else "Reconciled seed=42 output benchmark",
            ]
        )
        if n.get("diagram_interp"):
            stmt_rows.append(
                [
                    "Graph / Visual Interpretation",
                    clean_prose_for_docx(n["diagram_interp"]),
                    "Panel axes, visual proof & pattern reading",
                ]
            )
        tbl_hdr = (
            ["Construct & Parameter Hint", "Concept & Arguments Purpose", "Sanity Target & Common Slip"]
            if n.get("is_practice")
            else ["Code Statement & Key Parameters", "What It Executes / Arguments Explained", "Output / Graph Interpretation & Watchouts"]
        )
        dt.add_styled_table(doc, tbl_hdr, stmt_rows, col_widths=[2.05, 2.35, 2.60], font_size=8.4)

        if n.get("plot_file"):
            plot_path = f"{PLOTS_DIR}/{n['plot_file']}"
            dt.add_figure(doc, plot_path, f"Figure — Executed Plot from {fname} ({cell_tag})", width_in=6.55)


def build_word_manuals():
    """Create the 7 module guides + 1 CrestPay companion guide."""
    module_specs = [
        ("01_Mod1_Foundations_And_Economics/Mod1_Notebook_Speaker_Notes.docx",
         "Module 1: Banking Foundations & Four-Party Economics",
         "Pre-Read Python Essentials + Main Live Lab Blueprint (seed=42)",
         [
             "01_Mod1_Foundations_And_Economics/00_PreRead_Mod1_Python_DataStructures_Foundations.ipynb",
             "01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb",
         ]),
        ("02_Mod2_Python_NumPy_Pandas_Viz/Mod2_Notebook_Speaker_Notes.docx",
         "Module 2: Python, NumPy, Pandas & Visual Storytelling",
         "Pre-Read Array/Join Constructs + Main Live Engineering & Chart Lab",
         [
             "02_Mod2_Python_NumPy_Pandas_Viz/00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb",
             "02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb",
         ]),
        ("03_Mod3_Descriptive_Stats_Portfolio/Mod3_Notebook_Speaker_Notes.docx",
         "Module 3: Descriptive Statistics & Portfolio Correlation",
         "Pre-Read Shape/Correlation Mechanics + Main Live Portfolio Risk Lab",
         [
             "03_Mod3_Descriptive_Stats_Portfolio/00_PreRead_Mod3_Statistics_Correlation_Constructs.ipynb",
             "03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb",
         ]),
        ("04_Mod4_Diagnostic_EDA_FeatureEng/Mod4_Notebook_Speaker_Notes.docx",
         "Module 4: Diagnostic EDA, Imputation & Feature Engineering",
         "Pre-Read Missing/Outlier/Split Traps + Main Live Data Repair Lab",
         [
             "04_Mod4_Diagnostic_EDA_FeatureEng/00_PreRead_Mod4_EDA_Preprocessing_Constructs.ipynb",
             "04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb",
         ]),
        ("05_Mod5_Spend_Forecasting_Regression/Mod5_Notebook_Speaker_Notes.docx",
         "Module 5: Spend Forecasting, VIF Audit & Regularized Regression",
         "Pre-Read OLS/Shrinkage Constructs + Main Live CFO Spend & WAPE Lab",
         [
             "05_Mod5_Spend_Forecasting_Regression/00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb",
             "05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb",
         ]),
        ("06_Mod6_Default_Risk_Classification/Mod6_Notebook_Speaker_Notes.docx",
         "Module 6: Default Risk Scoring, Ensembles & SR 11-7 Governance",
         "Pre-Read LogReg/Tree Constructs + Main Live CRO Cutoff & ECOA Lab",
         [
             "06_Mod6_Default_Risk_Classification/00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb",
             "06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb",
         ]),
        ("07_Mod7_Cardholder_Segmentation/Mod7_Notebook_Speaker_Notes.docx",
         "Module 7: Unsupervised Persona Discovery & Production MLOps",
         "Pre-Read Clustering/PCA Constructs + Main Live CMO Personas & PSI Lab",
         [
             "07_Mod7_Cardholder_Segmentation/00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb",
             "07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb",
         ]),
    ]

    built_paths = []
    for rel_out, title, subtitle, nb_list in module_specs:
        doc = Document()
        dt.set_page_margins(doc)
        dt.set_header_footer(
            doc,
            f"NovaPay × Apex National Bank | {title.split(':')[0]} Instructor Notebook Notes",
            "CONFIDENTIAL FACILITATOR EDITION · Canonical seed=42 Single Source of Truth",
        )
        dt.add_chapter_banner(
            doc,
            "INSTRUCTOR NOTEBOOK COMPANION MANUAL",
            title,
            subtitle,
            bg_hex="1A1F71",
        )
        dt.add_callout_box(
            doc,
            "Reference Guide Structure (Zero Commentary + Tables)",
            (
                "Pair this second-screen manual alongside Google Colab during delivery. Every Pre-Read and Main Lab code cell provides "
                "pure first-person read-aloud speaker notes with zero facilitator commentary, paired directly with an executed code panel, "
                "a structured Code Statement, Parameter & Output Reference Table, and executed figures."
            ),
            style="gold",
        )
        cov_rows = []
        for nb_rel in nb_list:
            nb_notes = ALL_NOTES[nb_rel]
            n_plots = sum(1 for x in nb_notes if x.get("plot_file"))
            role = "Pre-Read Prep Lab" if "00_PreRead" in nb_rel else "Main Live Classroom Lab"
            cov_rows.append([os.path.basename(nb_rel), role, str(len(nb_notes)), f"{n_plots} Plot(s)" if n_plots else "Tables / Console"])
        dt.add_section_heading(doc, "Manual Contents & Notebook Coverage", space_before=10, space_after=4, size=11.5)
        dt.add_styled_table(
            doc,
            ["Notebook File", "Delivery Role", "Code Cells", "Embedded Visuals"],
            cov_rows,
            col_widths=[3.10, 1.85, 0.90, 1.15],
            font_size=8.6,
        )
        for nb_rel in nb_list:
            doc.add_page_break()
            append_notebook_to_docx(doc, nb_rel, ALL_NOTES[nb_rel], is_crestpay_doc=False)

        out_path = f"{REPO}/{rel_out}"
        doc.save(out_path)
        built_paths.append(out_path)
        print(f"Saved Word guide: {rel_out}")

    # 8th Word manual: CrestPay Practice & Solutions (all 14 notebooks grouped Module 1..7)
    cp_out_rel = "09_Practice_And_Solutions_CrestPay/CrestPay_Notebooks_Speaker_Notes.docx"
    cp_doc = Document()
    dt.set_page_margins(cp_doc)
    dt.set_header_footer(
        cp_doc,
        "CrestPay × Horizon Commerce | Practice & Solutions Instructor Guide",
        "CONFIDENTIAL FACILITATOR EDITION · B2B Transfer Benchmark (seed=42)",
    )
    dt.add_chapter_banner(
        cp_doc,
        "TRANSFER BENCHMARK FACILITATOR MANUAL (MODULES 1–7)",
        "CrestPay × Horizon Commerce: Practice Coaching & Solutions Notes",
        "Complete Coaching Hints (No Spoilers) for 7 Practice Labs + Full Code/Plot Debriefs for 7 Solutions Notebooks",
        bg_hex="0F766E",
    )
    dt.add_callout_box(
        cp_doc,
        "B2B Merchant Acquiring Benchmark Rules",
        (
            "CrestPay × Horizon Commerce transfers every NovaPay credit-card construct into B2B e-commerce merchant working-capital lending "
            "(2.10% blended take rate, $8,000 Missed Default vs. $240 False Decline = 33.3x cost asymmetry). Use Practice sections during lab work time "
            "(non-spoiling coaching cues & syntax rescues), then switch cleanly to the paired Solutions debrief right after."
        ),
        style="gold",
    )

    practice_nbs = sorted(k for k in ALL_NOTES if "Practice_Notebooks" in k)
    solutions_nbs = sorted(k for k in ALL_NOTES if "Solutions_Notebooks" in k)
    assert len(practice_nbs) == 7 and len(solutions_nbs) == 7

    cp_cov_rows = []
    for p_rel, s_rel in zip(practice_nbs, solutions_nbs):
        mod_num = os.path.basename(p_rel)[:2]
        n_cp_plots = sum(1 for x in ALL_NOTES[s_rel] if x.get("plot_file"))
        cp_cov_rows.append([
            f"Module {int(mod_num)}",
            os.path.basename(p_rel),
            os.path.basename(s_rel),
            f"{len(ALL_NOTES[p_rel])} / {len(ALL_NOTES[s_rel])} ({n_cp_plots} fig)"
        ])
    dt.add_section_heading(cp_doc, "CrestPay Modules 1–7 Paired Coverage Index", space_before=10, space_after=4, size=11.5)
    dt.add_styled_table(
        cp_doc,
        ["Module", "Practice Notebook (Coaching)", "Solutions Notebook (Debrief)", "Cells / Figs"],
        cp_cov_rows,
        col_widths=[0.85, 2.55, 2.60, 1.00],
        font_size=8.2,
    )

    for p_rel, s_rel in zip(practice_nbs, solutions_nbs):
        cp_doc.add_page_break()
        append_notebook_to_docx(cp_doc, p_rel, ALL_NOTES[p_rel], is_crestpay_doc=True)
        cp_doc.add_page_break()
        append_notebook_to_docx(cp_doc, s_rel, ALL_NOTES[s_rel], is_crestpay_doc=True)

    cp_out_path = f"{REPO}/{cp_out_rel}"
    cp_doc.save(cp_out_path)
    built_paths.append(cp_out_path)
    print(f"Saved Word guide: {cp_out_rel}")
    return built_paths


if __name__ == "__main__":
    inject_notes_into_notebooks()
    build_word_manuals()
    print("ALL 28 NOTEBOOKS + 8 WORD SPEAKER NOTE MANUALS BUILT SUCCESSFULLY!")
