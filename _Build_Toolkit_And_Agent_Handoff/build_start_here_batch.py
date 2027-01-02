#!/usr/bin/env python3
"""Generate batch JSON for the Google Drive '00_START_HERE_Program_Roadmap' guide."""

import json
from pathlib import Path

ROOT_ID = "1KfJunVVWa-6wJPAa3RjnKdTtuyodM2sM"
FOLDER_IDS = json.loads(Path("/home/antigravity/work/drive_folder_ids.json").read_text())

def folder_url(name: str) -> str:
    return f"https://drive.google.com/drive/folders/{FOLDER_IDS[name]}"

def drive_file(fid: str) -> str:
    return f"https://drive.google.com/file/d/{fid}/view"

def colab(fid: str) -> str:
    return f"https://colab.research.google.com/drive/{fid}"

def slides(fid: str) -> str:
    return f"https://docs.google.com/presentation/d/{fid}/edit"

NAVY = "#1E2761"
BODY = "#202124"
MUTED = "#5F6368"
LINK = "#1A73E8"
TEAL = "#00695C"
GREEN = "#137333"

FILES = {
    "onboard": ("Onboarding & Troubleshooting Kit", drive_file("15P5IjiCZSyEBbznfA34xx7mtSb0ibpQT")),
    "coursebook": ("Master Coursebook (Ch0–Ch7 Unified)", drive_file("1c5utNmsIYYw_FtT94coDNEorGA-3dhX8")),
    "binder": ("Master Instructor Binder (Mod1–Mod7)", drive_file("1ys035dvM8CLr0XsO0rIfkB9oKfzEWCJO")),
    "exam_doc": ("29Q Certification Exam Bank", drive_file("182NGn3nvAe_o5ooQ4ZC-dGKrJbLE5TZP")),
    "exam_xlsx": ("LMS Question Bank (XLSX)", drive_file("1CrmAKoBrwxFIpopOMBbpco1gccLzGahd")),
    "exam_csv": ("LMS Import CSV", drive_file("18fuBzBQOvJaBrrpehf0Zy7aKt3y41ueD")),
    "rubric": ("Mod7 Capstone Brief & 20-Pt Rubric", drive_file("10f2uoqpkSfW-cmQA4vKySJr-5VVokw4G")),
}

MODULES = [
    ("Mod 1 (Hrs 1–2)", "Foundations & Payments Economics", "01_Mod1_Foundations_And_Economics",
     "1B7JFfDMyU-Eakaf4G6vr0HWPDkx9eROO", "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8",
     "1LA1WyZ7iS1tqN6HtnIqiTtUFgJ6Bai_U", "1AurKy9qqENFKu3KyqJjMfJrGpRbvxD6U", "11Nr8LGiM-tZMJm_A2HK_WZEUdl9WcEYx"),
    ("Mod 2 (Hrs 3–5)", "Python, NumPy, Pandas & Visuals", "02_Mod2_Python_NumPy_Pandas_Viz",
     "1u0KKnGsWxn54vGVPvMOxv2Ojcr2BRSJN", "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM",
     "1KFoRDmFzUomUwyQhHDFpvHqRTsImDnH9", "1LAXprlVcSEEi-CQl7MZZ_WdYVbnZWevh", "15kzC0Fl1DMgESTJAoONZcglo8JHaJFGe"),
    ("Mod 3 (Hr 6)", "Descriptive Statistics & Telemetry", "03_Mod3_Descriptive_Stats_Portfolio",
     "1oTd_dCh22FpQMIQO9VfMpJZQRuNhAoZq", "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18",
     "1YTohItb47s--sjaJywbsplCYJHrOztJS", "1gAIj7bkJi5waKJ68k1NBbGRGXwh9_yCq", "1ehpmXI2vbp3KBxC5lEGGGT0IS1uq8ABE"),
    ("Mod 4 (Hrs 7–8)", "Diagnostic EDA & Pipelines", "04_Mod4_Diagnostic_EDA_FeatureEng",
     "1W1PPmJ4awYCWOTI3yg0Du-rKQGjfqdOR", "1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000",
     "1ZJnzo70A9wCynAFghsHT4f_2nDmCqNdW", "1XHvr-RsHtZFbnKVKpI5ZkEv42IDqd7wh", None),
    ("Mod 5 (Hrs 9–10)", "CFO Spend Forecasting (LassoCV α=11.94, R²=0.9811)", "05_Mod5_Spend_Forecasting_Regression",
     "161VVgI0qgIMfYmJqy1T1-V9Bs-Veeq2p", "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0",
     "1RQK64UpR_-TVHRHGNRnIdY6oVVIeu1Ul", "177urs7sGqqaL6toIoG6Vf40v7sCuTuP5", None),
    ("Mod 6 (Hrs 11–14)", "CRO Default Risk (AUC=0.8478, -53.0% Loss Cut)", "06_Mod6_Default_Risk_Classification",
     "12C_8PhLmNI0GfAGZJWg6lIe5I50naVUe", "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE",
     "1Eqlzh37-Y08__vaQiHW3v1-qf2hpGpA6", "1fTDZwyvalamwjd9gZ4mxcPY_uOjgGdKS", None),
    ("Mod 7 (Hrs 15–16)", "CMO Personas (K=4, ARI=0.9946) & PSI MLOps", "07_Mod7_Cardholder_Segmentation",
     "1hG13BFxHiwsqfFR7-Dw4QldIT5h5o26E", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0",
     "1Gecu-GEeez1uV-QBH0HEiF-mVzxyaGvr", "1yTJWYNzZA6n_X1pN6hw8S-d8FunzksmG", None),
]

def run_link(text: str, url: str, bold: bool = False, size: float = 8.5):
    return {
        "text": text,
        "url": url,
        "text_color": LINK,
        "bold": bold,
        "italic": False,
        "font_family": "Roboto",
        "font_size": size,
    }

def run_plain(text: str, bold: bool = False, color: str = BODY, size: float = 8.5):
    return {
        "text": text,
        "bold": bold,
        "italic": False,
        "text_color": color,
        "font_family": "Roboto",
        "font_size": size,
    }

folder_rows = [
    [[run_plain("Folder", True, "#FFFFFF")],
     [run_plain("Audience", True, "#FFFFFF")],
     [run_plain("Contents & When to Open", True, "#FFFFFF")]],
    [[run_link("00_Masters_And_Onboarding", folder_url("00_Masters_And_Onboarding"), True)],
     [run_plain("Everyone (First)")],
     [run_link("Onboarding Kit", FILES["onboard"][1]), run_plain(" (Day 0 tech setup), "),
      run_link("Master Coursebook", FILES["coursebook"][1]), run_plain(" (full Ch0–Ch7 guide), and "),
      run_link("Master Instructor Binder", FILES["binder"][1]), run_plain(".")]],
    [[run_link("01_Mod1 through 07_Mod7", folder_url("01_Mod1_Foundations_And_Economics"), True)],
     [run_plain("Session Delivery")],
     [run_plain("Module-by-module folders holding the Pre-Read notebook, 50-Slide teaching deck (with presenter notes), Live Lab notebook, and Facilitator Playbook.")]],
    [[run_link("08_Certification_And_Capstone", folder_url("08_Certification_And_Capstone"), True)],
     [run_plain("Closing Assessment")],
     [run_link("29Q Exam Bank", FILES["exam_doc"][1]), run_plain(" (80% / 24-of-29 passing bar), "),
      run_link("LMS Excel", FILES["exam_xlsx"][1]), run_plain(" / "), run_link("CSV", FILES["exam_csv"][1]),
      run_plain(", and the "), run_link("Mod 7 Capstone Rubric", FILES["rubric"][1]), run_plain(".")]],
    [[run_link("09_Practice_And_Solutions_CrestPay", folder_url("09_Practice_And_Solutions_CrestPay"), True)],
     [run_plain("Optional Extra Practice")],
     [run_plain("Standalone 7-module CrestPay Horizon merchant case study organized into Practice Notebooks and Solutions Notebooks.")]],
    [[run_link("_Build_Toolkit_And_Agent_Handoff", "https://drive.google.com/drive/folders/1OpE7e7G8Tg_4wz9JtxHjbOxsxCz-ttGG", True)],
     [run_plain("Developers / AI Agents")],
     [run_link("AGENT_HANDOFF_CONTEXT.md", drive_file("19hsI7vL7Qb0dKdOFbmVnM3V6CUdoq_9k")), run_plain(", "),
      run_link("NEXT_AGENT_PROMPT.md", drive_file("11223GXP08h2e-ztS-8OsDBN4jiSpkCSF")), run_plain(", and "),
      run_link("Source Bundle ZIP", drive_file("1-dS_lD8GRbcHaO0hUiejNPlQRtjWpoR-")), run_plain(" for seamless agent takeover.")]],
    [[run_plain("Archive (Superseded) & _Archive_Deprecated", True, MUTED)],
     [run_plain("Reference Only", False, MUTED)],
     [run_plain("Retired v1 drafts and legacy slide decks preserved strictly for audit trail; do not use for live delivery.", False, MUTED)]],
]

module_rows = [
    [[run_plain("Module & Hours", True, "#FFFFFF")],
     [run_plain("Core Focus", True, "#FFFFFF")],
     [run_plain("Step 1: Pre-Read", True, "#FFFFFF")],
     [run_plain("Step 2: Slides", True, "#FFFFFF")],
     [run_plain("Step 3: Live Lab", True, "#FFFFFF")],
     [run_plain("Facilitator Docs", True, "#FFFFFF")]],
]
for label, focus, fkey, pre_id, sld_id, lab_id, pb_id, ch_id in MODULES:
    docs_cell = [run_link("Playbook", drive_file(pb_id))]
    if ch_id:
        docs_cell.extend([run_plain("  •  "), run_link("Chapter Doc", drive_file(ch_id))])
    module_rows.append([
        [run_link(label, folder_url(fkey), True)],
        [run_plain(focus)],
        [run_link("Open Colab", colab(pre_id))],
        [run_link("50-Slide Deck", slides(sld_id))],
        [run_link("Open Colab", colab(lab_id))],
        docs_cell,
    ])

ops = [
    {"op": "set-default-style", "font_family": "Roboto", "font_size": 10, "text_color": BODY, "line_spacing": 115},
    {"op": "heading", "text": "Start Here: Program Roadmap & Navigation Guide", "level": "TITLE",
     "font_family": "Roboto", "font_size": 20, "bold": True, "text_color": NAVY, "space_below": 3},
    {"op": "rich-text", "font_size": 9.5, "runs": [
        run_plain("NovaPay × Apex Analytics  •  ", False, MUTED, 9.5),
        run_plain("Baseline: ", True, MUTED, 9.5),
        run_plain("seed=42  •  ", False, MUTED, 9.5),
        run_link("Open Drive Root", f"https://drive.google.com/drive/folders/{ROOT_ID}", True, 9.5),
        run_plain("  •  ", False, MUTED, 9.5),
        run_link("Open GitHub Repo", "https://github.com/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program", True, 9.5),
    ]},
    {"op": "horizontal-rule"},

    {"op": "heading", "text": "1. Quick Start — What to Open First", "level": "2",
     "font_family": "Roboto", "font_size": 14.5, "bold": True, "text_color": NAVY, "space_above": 9, "space_below": 3},
    {"op": "rich-text", "paragraph_bg_color": "#E8F0FE", "font_size": 10, "space_above": 2, "space_below": 3, "runs": [
        run_plain("Start Rule: ", True, NAVY, 10),
        run_plain("Before opening individual module folders, start inside ", False, BODY, 10),
        {"text": "00_Masters_And_Onboarding", "url": folder_url("00_Masters_And_Onboarding"),
         "text_color": LINK, "bold": True, "italic": False, "font_family": "Roboto", "font_size": 10},
        run_plain(" to confirm Colab/JupyterLite access via the Onboarding Kit and pick your track below.", False, BODY, 10),
    ]},
    {"op": "append",
     "text": "This curriculum powers an end-to-end 16-hour applied analytics program built around a 1,000-cardholder Apex National Bank portfolio (seed=42). Rather than teaching algorithms on toy data, every module progresses across CRISP-DM from 1.85% interchange vs. $5,000 charge-off economics through three core C-suite production models (explained mathematically in Section 5 below).",
     "font_family": "Roboto", "font_size": 10, "text_color": BODY, "space_above": 3, "space_below": 3},
    {"op": "rich-text", "bullet_preset": "BULLET_DISC_CIRCLE_SQUARE", "space_above": 2, "space_below": 1, "runs": [
        run_plain("Learners / Participants", True, NAVY, 10),
        run_plain(": Complete Day-0 setup in the ", False, BODY, 10),
        {"text": "Onboarding & Troubleshooting Kit", "url": FILES["onboard"][1], "text_color": LINK, "italic": False, "font_family": "Roboto", "font_size": 10},
        run_plain(", run each module's 00_PreRead notebook before class, follow along in the 01–07 Live Lab notebooks, and keep the ", False, BODY, 10),
        {"text": "Master Coursebook (Ch0–Ch7)", "url": FILES["coursebook"][1], "text_color": LINK, "italic": False, "font_family": "Roboto", "font_size": 10},
        run_plain(" beside you (paired with standalone Ch0–Ch3 books in folders 01–03).", False, BODY, 10),
    ]},
    {"op": "rich-text", "bullet_preset": "BULLET_DISC_CIRCLE_SQUARE", "space_above": 1, "space_below": 1, "runs": [
        run_plain("Facilitators / Instructors", True, TEAL, 10),
        run_plain(": Open the ", False, BODY, 10),
        {"text": "Master Instructor Binder (Mod1–Mod7)", "url": FILES["binder"][1], "text_color": LINK, "italic": False, "font_family": "Roboto", "font_size": 10},
        run_plain(" for program pacing, present each module's Mod1–Mod7 50-Slide Google Slides deck (slides 1–35 core + slides 36–50 deep-dive clinics with spoken presenter notes), and use the Phase1–Phase7 Playbooks for timing cues.", False, BODY, 10),
    ]},
    {"op": "rich-text", "bullet_preset": "BULLET_DISC_CIRCLE_SQUARE", "space_above": 1, "space_below": 3, "runs": [
        run_plain("Program Evaluators / Self-Study", True, GREEN, 10),
        run_plain(": Grade Module 7 breakout pitches using the ", False, BODY, 10),
        {"text": "20-Point Capstone Rubric", "url": FILES["rubric"][1], "text_color": LINK, "italic": False, "font_family": "Roboto", "font_size": 10},
        run_plain(", administer the ", False, BODY, 10),
        {"text": "29Q Certification Exam", "url": FILES["exam_doc"][1], "text_color": LINK, "italic": False, "font_family": "Roboto", "font_size": 10},
        run_plain(" (passing bar 80% / 24 of 29), and assign optional CrestPay Horizon notebooks for extra hands-on reinforcement.", False, BODY, 10),
    ]},

    {"op": "heading", "text": "2. Top-Level Drive Folder Map", "level": "2",
     "font_family": "Roboto", "font_size": 14.5, "bold": True, "text_color": NAVY, "space_above": 9, "space_below": 3},
    {"op": "append",
     "text": "Top-level folders are numbered sequentially from 00 to 09 so your Drive window sorts automatically in chronological delivery order. Click any folder name below to jump directly inside that directory.",
     "font_family": "Roboto", "font_size": 10, "text_color": BODY, "space_below": 3},
    {"op": "insert-table",
     "table_rich_data": folder_rows,
     "table_header_bg_color": NAVY,
     "table_header_text_color": "#FFFFFF",
     "table_header_bold": True,
     "table_font_family": "Roboto",
     "table_font_size": 8.5,
     "table_col_widths": [178, 73, 200],
     "table_border_color": "#DADCE0",
     "table_border_width": 0.5},
    {"op": "append",
     "text": "Note on Archives: Deprecated drafts inside Archive (Superseded) and _Archive_Deprecated are preserved intentionally for audit traceability and never needed for live delivery.",
     "font_family": "Roboto", "font_size": 9, "italic": True, "text_color": MUTED, "space_above": 3, "space_below": 3},

    {"op": "heading", "text": "3. Module-by-Module Delivery Sequence (Hours 1–16)", "level": "2",
     "font_family": "Roboto", "font_size": 14.5, "bold": True, "text_color": NAVY, "space_above": 9, "space_below": 3},
    {"op": "append",
     "text": "Follow each module strictly in sequence from Module 1 through Module 7. Within each folder, complete the Pre-Read notebook first, teach or review from the 50-Slide Google Slides deck alongside the Live Lab notebook, and consult the Facilitator Playbook for lab debriefs.",
     "font_family": "Roboto", "font_size": 10, "text_color": BODY, "space_below": 3},
    {"op": "insert-table",
     "table_rich_data": module_rows,
     "table_header_bg_color": NAVY,
     "table_header_text_color": "#FFFFFF",
     "table_header_bold": True,
     "table_font_family": "Roboto",
     "table_font_size": 8.5,
     "table_col_widths": [89, 122, 52, 58, 52, 78],
     "table_border_color": "#DADCE0",
     "table_border_width": 0.5},
    {"op": "append",
     "text": "Tip for Instructors: Slides 1–35 in each deck cover the core classroom timed curriculum; Slides 36–50 provide optional quantitative deep dives, boardroom debates, and rapid-fire drills if cohorts finish labs early.",
     "font_family": "Roboto", "font_size": 9, "italic": True, "text_color": MUTED, "space_above": 3, "space_below": 3},

    {"op": "heading", "text": "4. Master Manuals, Assessments & Bonus Case Study", "level": "2",
     "font_family": "Roboto", "font_size": 14.5, "bold": True, "text_color": NAVY, "space_above": 9, "space_below": 3},
    {"op": "append",
     "text": "Beyond the seven core classroom folders, three specialized resource sets unify full-program highlights, LMS certification testing, and independent post-course practice. Folders 01–03 hold extended standalone chapter textbooks (Ch0–Ch3), while Modules 4–7 are delivered in full depth through the Jupyter notebooks and slide decks alongside the unified overview manual.",
     "font_family": "Roboto", "font_size": 10, "text_color": BODY, "space_below": 3},
    {"op": "rich-text", "paragraph_bg_color": "#FEF7E0", "font_size": 9.5, "space_below": 3, "runs": [
        run_plain("Bonus Track Tip: ", True, BODY, 9.5),
        run_plain("For independent hands-on practice on a fresh FinTech SMB dataset without altering NovaPay class outputs, open folder 09 (CrestPay × Horizon Commerce: 2.10% take-rate vs. $8,000 default charge-off) via ", False, BODY, 9.5),
        {"text": "Master_Coursebook_Ch0_Ch7_Unified.docx", "url": FILES["coursebook"][1], "text_color": LINK, "bold": True, "italic": False, "font_family": "Roboto", "font_size": 9.5},
        run_plain(" and 09_Practice_And_Solutions_CrestPay.", False, BODY, 9.5),
    ]},

    {"op": "heading", "text": "5. Quantitative Mandates Explained (What Metrics Mean in Banking P&L)", "level": "2",
     "font_family": "Roboto", "font_size": 14.5, "bold": True, "text_color": NAVY, "space_above": 10, "space_below": 3},
    {"op": "rich-text", "bullet_preset": "BULLET_DISC_CIRCLE_SQUARE", "space_above": 2, "space_below": 3, "runs": [
        run_plain("CFO Spend Forecasting — LassoCV L1 (R² = 0.9811, RMSE = $447): ", True, NAVY, 10),
        run_plain("Treasury forecasts unseen next-quarter card spend ($570–$15,954 across n=200 holdout accounts) to size Apex's 1.85% interchange revenue pool. Because avg_monthly_spend correlates at r = +0.999 with trailing spend (VIF = 15.19), unpenalized OLS weights swing unstably; scaled LassoCV (alpha = 11.94) minimizes SSR + alpha * sum(|beta_j|), zeroing tenure, age, and utilization cleanly. R² = 0.9811 (Adjusted R² = 0.9802, vs. 0.7643 1-feature OLS and 0.9380 / $809 Clean 6f OLS) means 98.11% of spend variance is explained, while RMSE = $447 (7.31% WAPE) bounds single-card misses so unbiased errors (-$3.66 mean) cancel to just 0.07% portfolio revenue error.", False, BODY, 10),
    ]},
    {"op": "rich-text", "bullet_preset": "BULLET_DISC_CIRCLE_SQUARE", "space_above": 1, "space_below": 3, "runs": [
        run_plain("CRO Default Risk Scoring — Logistic Regression (ROC-AUC = 0.8478, Loss Cut 53.0%: $132,850 → $62,500): ", True, TEAL, 10),
        run_plain("Classifies repayment probability P(Good|x) = 1 / (1 + exp(-(b0 + b^T z))) on n=250 test accounts with transparent SR 11-7 / ECOA log-odds reason codes and top probability calibration (Brier = 0.1367, PR-AUC = 0.9123). ROC-AUC = 0.8478 (82.0% Test Acc) means a randomly drawn Good account scores safer than a Bad account 84.8% of the time (vs. depth-15 trees collapsing 100.0% → 68.8% across 129 leaves). Under Expected Loss = (FP * $5,000) + (FN * $150), raising approval cutoff from p >= 0.50 (26 FP, 19 FN → $132,850) to p >= 0.80 (11 FP, 50 FN → $62,500) lifts Bad Recall from 66.2% to 85.7% and saves $70,350 (-53.0%), alongside clean Bayes prior-odds recalibration (+2.1350 shift to 95/5).", False, BODY, 10),
    ]},
    {"op": "rich-text", "bullet_preset": "BULLET_DISC_CIRCLE_SQUARE", "space_above": 1, "space_below": 4, "runs": [
        run_plain("CMO Cardholder Personas — Unsupervised K-Means (K = 4, ARI = 0.9946): ", True, GREEN, 10),
        run_plain("Segments all 1,000 standardized accounts across 5 behavioral metrics with zero outcome labels exposed (unscaled spend's 57,938x variance wrecks ARI down to 0.5404 without StandardScaler). Minimizing inertia drops WCSS 65.0% from K=2 → K=4 (1,718.4 → 602.1; CH peaks at 2,424.8; Silhouette = 0.5672), cleanly isolating Affluent Travelers (n=218, $8,532, 7.34% def), Everyday Prime (n=329, $3,473, 23.40% def), High-Util Revolvers (n=258, 78.0% util, 74.42% def → credit freeze, no spend promos), and Dormants (n=195, $387, 11.79% def). Post-hoc ARI = 0.9946 (Ward = 0.9854; KM–Ward = 0.9909) confirms 99.5% latent recovery, governed monthly via PSI drift (<0.10 / 0.10–0.25 / >0.25; Month 6 = 1.7190) and a 10% holdout control (920/80).", False, BODY, 10),
    ]},
    {"op": "horizontal-rule"},
    {"op": "append",
     "text": "NovaPay × Apex National Bank Analytics Program  •  Canonical seed=42 Curriculum Directory",
     "alignment": "CENTER", "font_family": "Roboto", "font_size": 8, "italic": True, "text_color": "#9AA0A6", "space_above": 2},
]

out_path = Path("/home/antigravity/work/start_here_batch.json")
out_path.write_text(json.dumps(ops, indent=2))
print(f"Wrote {out_path} ({len(ops)} batch ops)")

