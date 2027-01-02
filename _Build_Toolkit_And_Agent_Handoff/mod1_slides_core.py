import json
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx_theme import (
    NAVY, NAVY_DARK, NAVY_MID, GOLD, TEAL, RED, NEUTRAL_BG, WHITE, SLATE, MUTED, BORDER,
    FONT_MAIN, FONT_MONO, add_blank_slide, add_header, add_footer, add_callout,
    add_kpi_card, add_panel_card, add_chevron_flow, add_five_part_grid,
    add_styled_table, add_code_panel, add_fitted_picture, set_notes
)

CHARTS = "/home/antigravity/work/charts_mod1"


def build_core_slides(prs, M):
    # =========================================================================
    # SLIDE 1: COVER SLIDE
    # =========================================================================
    s = add_blank_slide(prs)
    bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid(); bg.fill.fore_color.rgb = NAVY
    bg.line.fill.background()

    gold_top = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.12))
    gold_top.fill.solid(); gold_top.fill.fore_color.rgb = GOLD; gold_top.line.fill.background()

    teal_side = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.12), Inches(0.18), Inches(7.38))
    teal_side.fill.solid(); teal_side.fill.fore_color.rgb = TEAL; teal_side.line.fill.background()

    # Hero text block
    tb = s.shapes.add_textbox(Inches(0.75), Inches(0.75), Inches(11.8), Inches(3.25))
    tf = tb.text_frame; tf.word_wrap = True
    p0 = tf.paragraphs[0]
    p0.text = "ENTERPRISE DATA ANALYTICS & PREDICTIVE MODELING SERIES  •  MODULE 1 OF 7 (HOUR 1)"
    p0.font.name = FONT_MAIN; p0.font.size = Pt(11); p0.font.bold = True; p0.font.color.rgb = GOLD
    p0.space_after = Pt(12)

    p1 = tf.add_paragraph()
    p1.text = "Visa × Apex National Bank\nIntroduction to Analytics, Payment Economics & CRISP-DM"
    p1.font.name = FONT_MAIN; p1.font.size = Pt(31); p1.font.bold = True; p1.font.color.rgb = WHITE
    p1.space_after = Pt(14)

    p2 = tf.add_paragraph()
    p2.text = "Single-Partner Continuity Deck (50 Slides: 35 Core + 15 Reserve)  |  Canonical seed=42 Verified  |  01_Intro_Visa_Apex_Blueprint.ipynb"
    p2.font.name = FONT_MAIN; p2.font.size = Pt(13); p2.font.color.rgb = RGBColor(0xCB, 0xD5, 0xE1)

    # 4 Hero KPI Cards
    kpis_1 = [
        ("PORTFOLIO SCOPE", "1,000 / 6,000", "Cardholders × Txns (4 Tables)", GOLD, NAVY_MID, WHITE),
        ("TRAILING QTR SPEND", "$3,850,911.53", "$3,850.91 Avg  |  $71,241.86 Fee", TEAL, NAVY_MID, WHITE),
        ("COHORT RISK RATE", "30.80% Bad", "692 Good / 308 Bad (35.48% Util)", RED, NAVY_MID, WHITE),
        ("PROGRAM DELIVERY", "16 Hrs / 7 Labs", "Zero-Install Colab  •  29 Exam Items", GOLD, NAVY_MID, WHITE),
    ]
    for i, (lbl, val, sub, acc, cbg, vc) in enumerate(kpis_1):
        card = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75 + i * 3.00), Inches(4.25), Inches(2.80), Inches(1.48))
        card.fill.solid(); card.fill.fore_color.rgb = cbg
        card.line.color.rgb = acc; card.line.width = Pt(1.2)
        tbar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.75 + i * 3.00), Inches(4.25), Inches(2.80), Inches(0.08))
        tbar.fill.solid(); tbar.fill.fore_color.rgb = acc; tbar.line.fill.background()
        ktb = s.shapes.add_textbox(Inches(0.90 + i * 3.00), Inches(4.40), Inches(2.50), Inches(1.22))
        ktf = ktb.text_frame; ktf.word_wrap = True; ktf.margin_left = ktf.margin_top = 0
        kp0 = ktf.paragraphs[0]; kp0.text = lbl; kp0.font.name = FONT_MAIN; kp0.font.size = Pt(8.5); kp0.font.bold = True; kp0.font.color.rgb = GOLD; kp0.space_after = Pt(4)
        kp1 = ktf.add_paragraph(); kp1.text = val; kp1.font.name = FONT_MAIN; kp1.font.size = Pt(18.5); kp1.font.bold = True; kp1.font.color.rgb = vc; kp1.space_after = Pt(4)
        kp2 = ktf.add_paragraph(); kp2.text = sub; kp2.font.name = FONT_MAIN; kp2.font.size = Pt(9.2); kp2.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)

    add_callout(s, "EXECUTIVE MANDATE",
                "Zero toy iris/housing datasets: all 16 hours solve CFO Spend Growth, CRO Default Loss ($5,000 FP vs. $150 FN), and CMO Persona Discovery on ONE unified Visa × Apex National Bank portfolio.",
                style="gold", left=0.75, top=6.05, width=11.80, height=0.88)

    tb_f = s.shapes.add_textbox(Inches(0.75), Inches(7.08), Inches(11.80), Inches(0.28))
    pf = tb_f.text_frame.paragraphs[0]
    pf.text = "Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  •  Module 1: Business Understanding  •  Slide 1 of 50"
    pf.font.name = FONT_MAIN; pf.font.size = Pt(8.5); pf.font.color.rgb = RGBColor(0x94, 0xA3, 0xB8)

    set_notes(s, "00:00–02:00 | Module 1 Cover & Program Launch",
              "Welcome to Hour 1 of 16 in the Visa × Apex National Bank Applied Analytics Program. Over the next two days, we leave disconnected toy datasets behind and step inside a realistic issuing-bank engagement anchored on 1,000 Visa accounts and 6,000 transactions.",
              "Point across the 4 KPI anchor cards: $3,850,911.53 trailing quarterly spend, $71,241.86 illustrative interchange fee pool at 1.85%, and a 30.80% cohort default rate (692 Good / 308 Bad).",
              "Ask the cohort: 'Who has worked in a training where you learned Python on flower petals on Monday and still felt lost looking at real bank tables on Friday?'")

    # =========================================================================
    # SLIDE 2: EXECUTIVE CONTEXT & 3 C-SUITE MANDATES
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • EXECUTIVE OPENING SCENARIO", "One Issuing Bank, Three Urgent C-Suite Mandates", "CORE 02/35")
    add_kpi_card(s, 0.50, 1.18, 2.93, 1.28, "24-MO PORTFOLIO GROWTH", "+34.63%", "$3.16M → $4.25M monthly spend", TEAL)
    add_kpi_card(s, 3.63, 1.18, 2.93, 1.28, "TRAILING QTR SPEND", "$3,850,911.53", "$3,850.91 avg across 1,000 cards", NAVY)
    add_kpi_card(s, 6.76, 1.18, 2.93, 1.28, "DEFAULT RISK EXPOSURE", "30.80% Bad", "308 defaults (Platinum 41.57%)", RED)
    add_kpi_card(s, 9.89, 1.18, 2.94, 1.28, "DORMANT CAPACITY", "19.5%–20%", "Low-engagement cards <$400 spend", GOLD, val_color=NAVY)

    mandates = [
        ("1. CFO MANDATE — SPEND & REVENUE", [
            ("Executive Pain:", "Quarterly interchange revenue misses budget when seasonal card spend shifts unexpectedly."),
            ("Core Question:", "How many dollars will each active cardholder spend next quarter?"),
            ("Analytical Spec:", "Supervised Regression on continuous next_quarter_spend (Module 5: Lasso R² = 0.9811, RMSE = $447).")
        ], NAVY),
        ("2. CRO MANDATE — DEFAULT PREVENTION", [
            ("Executive Pain:", "One $5,000 principal charge-off erases interchange earned from $270,270 of healthy volume."),
            ("Core Question:", "Which accounts carry high default probability next billing cycle?"),
            ("Analytical Spec:", "Supervised Classification on binary GoodBad (Module 6: LogReg AUC = 0.8463, SR 11-7 / ECOA ready).")
        ], RED),
        ("3. CMO MANDATE — PERSONA ACTIVATION", [
            ("Executive Pain:", "Blanket 2% cashback blasts waste margin on Affluent VIPs and trigger losses on Revolvers."),
            ("Core Question:", "What natural behavioral personas exist without using target labels?"),
            ("Analytical Spec:", "Unsupervised Clustering on 5 behavioral dimensions (Module 7: K=4, Silhouette = 0.5794, PSI drift).")
        ], TEAL),
    ]
    for idx, (m_title, m_items, m_acc) in enumerate(mandates):
        add_panel_card(s, 0.50 + idx * 4.18, 2.66, 3.97, 3.30, m_title, m_items, accent=m_acc, body_size=10.0)

    add_callout(s, "ARCHITECTURAL RULE",
                "Great data scientists NEVER open scikit-learn in Minute 5. Module 1 translates CFO, CRO, and CMO pain into formal CRISP-DM charters before writing a single predictive model.",
                style="navy")
    add_footer(s, 2)
    set_notes(s, "02:00–05:00 | Executive Opening Scenario",
              "Monday morning at Apex National Bank: monthly spend climbed 34.63% from $3.16M in Jan 2025 to $4.25M in Dec 2026, yet defaults hit 30.80% in our cohort. Leadership hands us three distinct mandates: CFO forecasting, CRO default triage, and CMO segmentation.",
              "Contrast the three vertical mandate cards: Navy (CFO Regression), Red (CRO Classification), and Teal (CMO Unsupervised Clustering).",
              "Ask: 'Which executive mandate feels most urgent at your own bank right now—growing top-line spend or stopping credit charge-offs?'")

    # =========================================================================
    # SLIDE 3: MODULE 1 LEARNING OBJECTIVES & 60-MINUTE RUN-OF-SHOW
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • LEARNING ROADMAP", "60-Minute Delivery Pacing & Five Core Competencies", "CORE 03/35")
    flow = [
        ("00–08 MIN", "1. Bank Hook", "4-Party P&L & $5K vs $270K math", NAVY, WHITE),
        ("08–20 MIN", "2. Maturity", "Descriptive vs. Predictive + noise", TEAL, WHITE),
        ("20–32 MIN", "3. CRISP-DM", "6-phase loop & 45% Data Prep", NAVY_MID, WHITE),
        ("32–42 MIN", "4. Framing", "3-question task litmus test", GOLD, NAVY_DARK),
        ("42–54 MIN", "5. Cloud Lab", "NB01 Cells 1–7 (seed=42)", NAVY, WHITE),
        ("54–60 MIN", "6. Quiz & Bridge", "Cert check → Module 2", TEAL, WHITE),
    ]
    add_chevron_flow(s, flow, top=1.18, height=1.36)

    objs = [
        ("Objective 1 — Maturity Taxonomy", "Distinguish Descriptive, Diagnostic, Predictive, and Prescriptive analytics—and prove why summarizing past data is NOT predictive analytics.", NAVY),
        ("Objective 2 — Uncertainty Principle", "Articulate real-world predictive applications (weather, portfolios, voice-to-text, Visa fraud) and why models output probabilities, never guarantees.", TEAL),
        ("Objective 3 — CRISP-DM Governance", "Structure end-to-end banking projects across CRISP-DM Phases 1–6 while protecting against target leakage and SR 11-7 / ECOA gaps.", NAVY_MID),
        ("Objective 4 — Cloud Lab Baseline", "Execute 01_Intro_Visa_Apex_Blueprint.ipynb zero-install and verify $3,850,911.53 spend, 9 bureau NaNs, and 4 tier risk profiles.", GOLD),
    ]
    for idx, (ot, ob, oa) in enumerate(objs):
        col = idx % 2
        row = idx // 2
        add_panel_card(s, 0.50 + col * 6.26, 2.76 + row * 1.62, 6.07, 1.46, ot, [ob], accent=oa, body_size=10.2)

    add_callout(s, "CERTIFICATION ALIGNMENT",
                "Module 1 directly anchors Competencies Q01 (Descriptive vs. Predictive Analytics) and Q02 (Probabilistic Uncertainty & Real-World Applications) in the 29-Question Certification Exam.",
                style="gold")
    add_footer(s, 3)
    set_notes(s, "05:00–07:00 | Pacing & Learning Objectives",
              "Here is our exact 60-minute roadmap for Hour 1. Notice we spend the first 42 minutes mastering business economics, analytical maturity, CRISP-DM, and problem framing, followed by a 12-minute live cloud lab execution and a closing certification checkpoint.",
              "Point to the 6-step chevron run-of-show across the top and the 4 competency blocks below.",
              "Ask learners to open Google Colab or JupyterLite now in a background browser tab so we hit the ground running at Minute 42.")

    # =========================================================================
    # SLIDE 4: 7-MODULE END-TO-END SOLUTION ARCHITECTURE
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "PROGRAM ARCHITECTURE • 16 HOURS", "7-Module End-to-End Analytics Solution Architecture", "CORE 04/35")
    headers = ["Mod", "Module Title & Duration", "Cloud Notebook", "CRISP-DM Phase", "Canonical Verified Benchmark (seed=42)"]
    rows = [
        ["01", "Intro to Analytics (1h)", "01_Intro_Visa_Apex_Blueprint.ipynb", "1. Business Und.", "$3,850,911.53 spend | 30.80% def | 1.85% fee ($71.2K)"],
        ["02", "Python, NumPy, Pandas & Viz (4h)", "02_Python_NumPy_Pandas_Viz.ipynb", "2. Data Und.", ".size vs .size() | inner join 1,000→996 | 10 Boxplot fliers"],
        ["03", "Descriptive Statistics (1h)", "03_Descriptive_Stats_Portfolio.ipynb", "2. Data Und.", "Mean $3,850.91 vs Med $2,963.57 | r=−0.559 | r=0.999"],
        ["04", "Diagnostic EDA & Features (2h)", "04_Diagnostic_EDA_FeatureEng.ipynb", "3. Data Prep", "9 NaNs (26.83% med) | P99 $13,899 | A34=81.0% Good"],
        ["05", "Predictive: Regression (2h)", "05_Spend_Forecasting_Regression.ipynb", "4–5. Model/Eval", "Simple R²=0.7643 → Clean R²=0.9452 → Lasso R²=0.9811"],
        ["06", "Predictive: Classification (4h)", "06_Default_Risk_Classification.ipynb", "4–5. Model/Eval", "LogReg AUC=0.8463 | RF Acc=82.0% | Cutoff 0.80: −49% loss"],
        ["07", "Clustering & Personas (2h)", "07_Cardholder_Segmentation.ipynb", "4–6. Deploy", "K=4 Sil=0.5794, ARI=0.9915 | Revolvers 74.7% def | PSI"],
    ]
    add_styled_table(s, headers, rows, left=0.50, top=1.18, width=12.333, height=4.78,
                     col_widths=[0.55, 2.70, 3.25, 1.55, 4.283], bold_rows=[0], font_size=9.5)

    add_callout(s, "SINGLE-PARTNER CONTINUITY",
                "Every module shares ONE deterministic engine — load_visa_apex_data(seed=42). You can launch any notebook standalone without broken CSV paths while tracking the exact same 1,000 Apex cardholders.",
                style="teal")
    add_footer(s, 4)
    set_notes(s, "07:00–09:00 | 7-Module Solution Architecture",
              "Look left-to-right across the entire 16-hour journey. Every notebook connects to the exact same 1,000 Apex National Bank accounts. Today's Module 1 row (highlighted) establishes our Business Understanding charter and historical KPI baselines.",
              "Highlight Column 5 showing how Module 1's $3.85M spend and 30.80% default rate evolve into Module 5 Lasso spend forecasts (R²=0.9811), Module 6 Risk classification (AUC=0.8463), and Module 7 K=4 personas.",
              "Ask: 'Notice Module 2 (4 hours) and Module 6 (4 hours) carry half our classroom hours—why do banking teams invest heavily in wrangling and risk classification?'")

    # =========================================================================
    # SLIDE 5: ZERO-INSTALL CLOUD LAB ARCHITECTURE
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "TECHNICAL OPERATIONS • CLOUD LABS", "Zero-Install Browser Architecture: Colab & JupyterLite", "CORE 05/35")

    add_panel_card(s, 0.50, 1.18, 6.00, 2.85, "OPTION A — GOOGLE COLAB (PRIMARY)", [
        ("1. Launch:", "Open https://colab.research.google.com in Chrome, Edge, or Safari."),
        ("2. Upload:", "File → Upload Notebook → select 01_Intro_Visa_Apex_Blueprint.ipynb."),
        ("3. Execute:", "Click Runtime → Run All (executes Cell 1 in ~1.2 seconds)."),
        ("4. Advantage:", "Full Python 3.10+ runtime with scikit-learn, statsmodels, and seaborn pre-cached.")
    ], accent=NAVY, body_size=10.2)

    add_panel_card(s, 6.833, 1.18, 6.00, 2.85, "OPTION B — JUPYTERLITE (FIREWALL BACKUP)", [
        ("1. Launch:", "Open https://jupyter.org/try-jupyter/lab/ (zero Google sign-in required)."),
        ("2. Upload:", "Drag and drop .ipynb file directly into the left JupyterLab file browser."),
        ("3. Execute:", "Runs 100% client-side inside browser WebAssembly (Pyodide kernel)."),
        ("4. Advantage:", "Bypasses strict bank corporate firewalls blocking Colab cloud VMs.")
    ], accent=TEAL, body_size=10.2)

    pillars = [
        ("ZERO LOCAL INSTALL", "0 Packages", "No Anaconda, PATH, or admin rights needed", NAVY),
        ("ZERO EXTERNAL CSV", "0 File Errors", "Pure NumPy/Pandas generator inside Cell 1", TEAL),
        ("DETERMINISTIC SEED", "seed = 42", "Every screen matches to the exact cent", GOLD),
        ("STANDALONE MODULES", "7 / 7 Ready", "Open Mod 05 or 07 without prior state", NAVY_MID),
    ]
    for i, (l, v, su, ac) in enumerate(pillars):
        add_kpi_card(s, 0.50 + i * 3.13, 4.24, 2.94, 1.66, l, v, su, accent=ac, val_color=NAVY if ac == GOLD else ac)

    add_callout(s, "INSTRUCTOR PRE-FLIGHT TIP",
                "Zoom your browser to 125%–135% and collapse the Colab left file drawer so remote participants can read every table and matplotlib annotation cleanly on 13-inch laptops.",
                style="gold")
    add_footer(s, 5)
    set_notes(s, "09:00–11:00 | Zero-Install Cloud Lab Architecture",
              "Traditional data workshops burn 45 to 90 minutes on IT firewall tickets and Python dependency conflicts. Our notebooks solve that permanently: Cell 1 embeds load_visa_apex_data(seed=42) in pure NumPy and Pandas—no external URLs, no CSV uploads.",
              "Point out Option A (Google Colab) vs Option B (JupyterLite WebAssembly backup at jupyter.org/try-jupyter/lab/ if a corporate bank laptop blocks Google Drive).",
              "Ask: 'Does everyone have access to either Google Colab or Jupyter.org on their work machine today?'")

    # =========================================================================
    # SLIDE 6: MASTER DATA DICTIONARY PART 1 — cardholders_df (1,000 x 16)
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MASTER SCHEMA • PRIMARY TABLE", "cardholders_df (1,000 × 16): Features, Financials & Targets", "CORE 06/35")
    headers = ["Feature Group", "Exact Columns (16 Total)", "Canonical Range / Distribution", "Curriculum Role"]
    rows = [
        ["Identity & Tier", "customer_id, age, annual_income_k, card_tier", "APEX-10001..11000 | Age 21–75 | Income $28K–$260K | 4 Tiers", "Primary join key & card-tier stratification (Mod 1–7)"],
        ["Credit & Bureau", "credit_limit, credit_utilization_pct, tenure_months, late_payments_12m, CreditHistory", "Limit $2K–$50K | Util 0.5%–99.0% (avg 35.48%) | Late 0–4 | A30–A34", "Risk signals, A34 cross-tab & stress ratios (Mod 3–6)"],
        ["Spend & Velocity", "prev_quarter_spend, avg_monthly_spend, total_txn_count_qtr, cross_border_pct", "Prev $80–$30.3K (10 outliers) | Mo $25–$5.1K | Txns 2–260 | XB 0–65%", "Spend forecasting, VIF=14.17 & K-Means clustering (Mod 3–7)"],
        ["Regression Target", "next_quarter_spend (float64)", "Strictly positive > $570.39 (Continuous USD)", "SUPERVISED REGRESSION TARGET (Mod 5 only — forbid in Mod 4/7)"],
        ["Classification Target", "GoodBad (int64)", "Binary: 1 = Good (692 / 69.2%) | 0 = Bad (308 / 30.8%)", "SUPERVISED CLASSIFICATION TARGET (Mod 6; post-hoc Mod 7)"],
        ["Audit Persona", "true_persona (object)", "4 latent banking segments (Affluent, Everyday, Revolver, Dormant)", "EXCLUDED during K-Means .fit(); post-hoc ARI=0.9915 check (Mod 7)"],
    ]
    fills = {
        (3, 0): (RGBColor(0xEE, 0xF2, 0xFF), NAVY, True),
        (4, 0): (RGBColor(0xFE, 0xF2, 0xF2), RED, True),
        (5, 0): (RGBColor(0xF0, 0xFD, 0xFA), TEAL, True),
    }
    add_styled_table(s, headers, rows, left=0.50, top=1.18, width=12.333, height=4.78,
                     col_widths=[1.80, 3.60, 3.65, 3.283], cell_fills=fills, font_size=9.4)

    add_callout(s, "TARGET LEAKAGE FIREWALL",
                "Three columns (next_quarter_spend, GoodBad, true_persona) are NEVER predictors! Feeding next_quarter_spend into current risk models creates fatal look-ahead bias.",
                style="red")
    add_footer(s, 6)
    set_notes(s, "11:00–13:00 | Master Data Dictionary Part 1",
              "Before modeling, every analyst must know all 16 columns of cardholders_df cold. Notice we separate them into three input groups—Identity/Tier, Credit/Bureau, and Spend/Velocity—and three protected output/audit columns at the bottom.",
              "Highlight rows 4–6: next_quarter_spend is strictly positive so MAPE works in Module 5, GoodBad encodes 1=Good / 0=Bad (692 vs 308), and true_persona is strictly held out during Module 7 clustering.",
              "Ask: 'If an analyst accidentally leaves next_quarter_spend inside X when predicting GoodBad, what happens to Test Accuracy—and why is that illegal in banking?'")

    # =========================================================================
    # SLIDE 7: MASTER DATA DICTIONARY PART 2 — 4-TABLE RELATIONAL ECOSYSTEM
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MASTER SCHEMA • MULTI-TABLE ARCHITECTURE", "Four Synchronized Tables Generated Identically at seed=42", "CORE 07/35")

    tables_meta = [
        ("1. cardholders_df (1,000 × 16)", [
            ("Grain:", "1 row per Apex Visa account (APEX-10001..11000)."),
            ("Special Trait:", "Clean master table containing 10 injected spend anomalies ($20,386–$30,335) for outlier labs."),
            ("Modules:", "Core backbone across Modules 1 through 7.")
        ], NAVY),
        ("2. bureau_snapshot_df (1,000 × 6)", [
            ("Grain:", "6 external bureau & utilization features aligned 1-to-1."),
            ("Special Trait:", "EXACT 9 NaNs (0.9%) in credit_utilization_pct for missing-value triage."),
            ("Modules:", "Missingness audit & imputation (Modules 2 & 4).")
        ], RED),
        ("3. transactions_df (6,000 × 7)", [
            ("Grain:", "Granular Q1 purchase log across 6 merchant categories."),
            ("Special Trait:", "Only 996 unique customer_ids — 4 dormant accounts have 0 txns (drops 1,000→996 on inner join!)."),
            ("Modules:", "Relational merge/join/groupby labs (Modules 1 & 2).")
        ], TEAL),
        ("4. monthly_portfolio_df (24 × 5)", [
            ("Grain:", "24 monthly macro observations (Jan 2025 – Dec 2026)."),
            ("Special Trait:", "Captures +34.63% portfolio spend climb ($3.16M → $4.25M) and seasonal wave."),
            ("Modules:", "Time-series Line Charts & KPIs (Modules 1 & 2).")
        ], GOLD),
    ]
    for i, (tt, ti, ta) in enumerate(tables_meta):
        col = i % 2; row = i // 2
        add_panel_card(s, 0.50 + col * 6.26, 1.18 + row * 2.40, 6.07, 2.22, tt, ti, accent=ta,
                       title_color=NAVY if ta == GOLD else ta, body_size=10.2)

    add_callout(s, "RELATIONAL JOIN TRAP PREVIEW",
                "Only 996 of 1,000 accounts appear in transactions_df: APEX-10168, APEX-10187, APEX-10444, and APEX-10853 are dormant. Always use pd.merge(..., how='left') in Module 2!",
                style="gold")
    add_footer(s, 7)
    set_notes(s, "13:00–15:00 | Four-Table Ecosystem",
              "Real bank analytics never lives in a single CSV flat file. Our seed=42 generator mirrors production warehousing by splitting cardholder profiles, external credit bureau snapshots, raw merchant transactions, and macro time series into four synchronized DataFrames.",
              "Point to Table 2 (exact 9 NaNs = 0.9%) and Table 3 (4 dormant accounts missing from transactions_df).",
              "Ask: 'If you run an inner join between cardholders_df and aggregated transactions_df, how many rows silently vanish?' (4 rows: 1,000 → 996!)")

    # =========================================================================
    # SLIDE 8: FOUR-PARTY PAYMENT ECONOMICS — NATIVE FLOW DIAGRAM
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • BUSINESS UNDERSTANDING", "Four-Party Payment Economics: How Visa & Apex Bank Earn & Lose", "CORE 08/35")

    four_party = [
        ("PARTY 1", "Cardholder", "Apex consumer taps Visa card; receives credit line & rewards", TEAL, WHITE),
        ("PARTY 2", "Merchant", "Accepts Visa across 6 categories (Groceries #1 @ $131.6K)", NAVY_MID, WHITE),
        ("PARTY 3", "Acquirer", "Merchant's bank settles authorization & pays interchange", SLATE, WHITE),
        ("PARTY 4", "Visa Network", "Global rails routing 6,000 txns & fraud scoring in ms", GOLD, NAVY_DARK),
        ("ISSUER", "Apex Nat'l Bank", "Underwrites credit, earns 1.85% fee pool, absorbs defaults", NAVY, WHITE),
    ]
    add_chevron_flow(s, four_party, top=1.20, height=1.62)

    levers = [
        ("LEVER 1: INTERCHANGE FEE POOL", [
            ("Mechanism:", "Every approved purchase earns ~1.85% illustrative fee ($71,241.86 on $3,850,911.53 spend)."),
            ("Cross-Border Boost:", "14.22% of txns are cross-border—carrying higher yield."),
            ("Module 5 Link:", "Forecast next_quarter_spend accurately for CFO planning.")
        ], NAVY),
        ("LEVER 2: CREDIT LOSS / WRITE-OFF", [
            ("Mechanism:", "When an account defaults (GoodBad = 0), Apex Bank writes off principal on its balance sheet."),
            ("Cohort Reality:", "308 defaults (30.80%); Visa Platinum hits 41.57% default."),
            ("Module 6 Link:", "Maximize Bad-Class Recall to stop $5,000 charge-offs.")
        ], RED),
        ("LEVER 3: ACTIVATION & WALLET SHARE", [
            ("Mechanism:", "Dormant accounts incur servicing & compliance overhead with near-zero interchange."),
            ("Cohort Reality:", "~19.5%–20% low-engagement cards spend <$400/qtr."),
            ("Module 7 Link:", "Cluster 4 behavioral personas for targeted CMO offers.")
        ], TEAL),
    ]
    for i, (lt, li, la) in enumerate(levers):
        add_panel_card(s, 0.50 + i * 4.18, 3.04, 3.97, 2.92, lt, li, accent=la, body_size=9.8)

    add_callout(s, "OPEN-LOOP ECONOMICS RULE",
                "Visa provides the global network rails and advisory intelligence, while Apex National Bank owns the credit underwriting balance sheet. Models must serve BOTH revenue growth and loss containment.",
                style="gold")
    add_footer(s, 8)
    set_notes(s, "00:00–04:00 (Review) | Four-Party Payment Model",
              "Unlike closed-loop issuers that act as both issuer and acquirer, Visa runs an open-loop Four-Party ecosystem. Walk left to right: Cardholder buys from Merchant; Acquirer routes transaction across Visa's network rails to Apex National Bank as Issuer.",
              "Connect each of the 3 P&L Lever cards directly to Modules 5, 6, and 7.",
              "Ask: 'Who absorbs the $5,000 principal loss if an Apex cardholder stops paying their bill—the merchant, Visa, or Apex National Bank?' (Apex National Bank!)")

    # =========================================================================
    # SLIDE 9: PORTFOLIO HEALTH BASELINE & 24-MONTH TRAJECTORY
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • DESCRIPTIVE SNAPSHOT", "Executive Baseline: $3.85M Quarterly Spend & 24-Month Growth", "CORE 09/35")

    add_kpi_card(s, 0.50, 1.18, 2.93, 1.24, "TOTAL QTR SPEND", "$3,850,911.53", "$3,850.91 avg  |  $2,963.57 med", NAVY)
    add_kpi_card(s, 3.63, 1.18, 2.93, 1.24, "1.85% INTERCHANGE POOL", "$71,241.86", "Quarterly revenue proxy", TEAL)
    add_kpi_card(s, 6.76, 1.18, 2.93, 1.24, "AVG UTILIZATION", "35.48%", "Across 1,000 sampled accounts", GOLD, val_color=NAVY)
    add_kpi_card(s, 9.89, 1.18, 2.94, 1.24, "COHORT DEFAULT RATE", "30.80%", "692 Good (69.2%) / 308 Bad", RED)

    add_fitted_picture(s, f"{CHARTS}/m1_chart_24m_trend.png", 0.50, 2.58, 8.25, 3.38)

    add_panel_card(s, 8.95, 2.58, 3.88, 3.38, "24-MONTH MACRO TELEMETRY", [
        ("Start (Jan 2025):", "$3,159,521.33 spend ($58,451.14 fee pool, 787 active cards)."),
        ("End (Dec 2026):", "$4,253,795.89 spend ($78,695.22 fee pool, 870 active cards)."),
        ("Cumulative 24M:", "$88.69M spend generating $1.64M illustrative interchange."),
        ("Executive Tension:", "Top-line growth looks stellar—yet cohort default rate sits at 30.80%.")
    ], accent=TEAL, body_size=9.8)

    add_callout(s, "DESCRIPTIVE REALITY CHECK",
                "Growth at the portfolio top line often masks concentrated segment credit stress underneath. Never present a rising revenue line chart without pairing it with default-rate diagnostics.",
                style="navy")
    add_footer(s, 9)
    set_notes(s, "04:00–06:00 | Executive Portfolio Snapshot",
              "Here is our canonical seed=42 dashboard baseline. Over 24 months, monthly portfolio spend expanded 34.63% from $3.16M to $4.25M. In the trailing quarter, our 1,000 sampled accounts generated $3,850,911.53 in spend and $71,241.86 in interchange.",
              "Point from the 4 KPI cards down to the 24-month trajectory chart and right-hand telemetry box.",
              "Ask: 'If you are the CEO looking ONLY at this left chart, what decision might you make—and why could it backfire without the right KPI card?'")

    # =========================================================================
    # SLIDE 10: ASYMMETRIC P&L ECONOMICS ($5,000 FP VS $150 FN)
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • UNIT ECONOMICS", "Asymmetric P&L: Why One $5,000 Default Wipes Out $270,270 Spend", "CORE 10/35")

    add_fitted_picture(s, f"{CHARTS}/m1_chart_asymmetric_pnl.png", 0.50, 1.22, 8.45, 4.28)

    add_kpi_card(s, 9.15, 1.22, 3.68, 1.32, "BREAK-EVEN SPEND RATIO", "$270,270", "$5,000 EAD ÷ 1.85% interchange = 70.2 avg accts", RED)
    add_kpi_card(s, 9.15, 2.70, 3.68, 1.32, "FALSE POSITIVE (FP) COST", "$5,000", "Approving a Bad=0 defaulter as Good=1", NAVY)
    add_kpi_card(s, 9.15, 4.18, 3.68, 1.32, "FALSE NEGATIVE (FN) COST", "$150 (33.3× Lower)", "Declining a healthy Good=1 customer", TEAL)

    add_callout(s, "STRATEGIC BRIDGE TO MODULE 6",
                "This 33.3× asymmetry explains why raw Classification Accuracy misleads banks! Raising the P(Good) approval threshold from 0.50 to 0.80 in Module 6 slashes expected credit loss by 49% ($133,150 → $67,650).",
                style="red")
    add_footer(s, 10)
    set_notes(s, "06:00–08:00 | Asymmetric Banking P&L",
              "Hammer this math into memory because it drives our entire 16-hour modeling strategy: at an illustrative 1.85% interchange rate, earning back a single $5,000 principal default requires $270,270.27 in healthy card spend—roughly 70 average accounts!",
              "Walk across the log-scale bar on the left ($5,000 vs $270,270) and the error-cost bar on the right ($5,000 FP vs $150 FN).",
              "Ask: 'Which hurts Apex National Bank faster—declining one good customer ($150 missed fee) or approving one defaulter ($5,000 write-off)?'")

    # =========================================================================
    # SLIDE 11: VISA CARD TIER BREAKDOWN — STYLED HEAT-SHADED TABLE
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • PORTFOLIO SEGMENTATION", "Card-Tier Performance Audit: Infinite Engine vs. Platinum Hotspot", "CORE 11/35")

    headers = ["Visa Card Tier", "Accounts (%)", "Avg Qtr Spend", "Total Qtr Spend (%)", "1.85% Fee Pool", "Avg Util (%)", "Default Rate (%)"]
    rows = [
        ["Visa Classic", "278 (27.8%)", "$1,563.82", "$434,742.52 (11.3%)", "$8,042.74", "40.31%", "40.29% (112 Bad)"],
        ["Visa Platinum", "332 (33.2%)", "$2,893.51", "$960,645.44 (24.9%)", "$17,771.94", "44.77%", "41.57% (138 Bad)"],
        ["Visa Signature", "230 (23.0%)", "$4,735.38", "$1,089,137.84 (28.3%)", "$20,149.05", "27.41%", "20.43% (47 Bad)"],
        ["Visa Infinite", "160 (16.0%)", "$8,539.91", "$1,366,385.73 (35.5%)", "$25,278.14", "19.41%", "6.87% (11 Bad)"],
        ["PORTFOLIO TOTAL", "1,000 (100%)", "$3,850.91", "$3,850,911.53 (100%)", "$71,241.86", "35.48%", "30.80% (308 Bad)"],
    ]
    fills = {
        (0, 6): (RGBColor(0xFE, 0xE2, 0xE2), RED, True),
        (1, 5): (RGBColor(0xFE, 0xE2, 0xE2), RED, True),
        (1, 6): (RGBColor(0xFE, 0xCA, 0xCA), RED, True),
        (3, 2): (RGBColor(0xFF, 0xF7, 0xD6), NAVY, True),
        (3, 3): (RGBColor(0xFF, 0xF7, 0xD6), NAVY, True),
        (3, 6): (RGBColor(0xD1, 0xFA, 0xE5), TEAL, True),
    }
    add_styled_table(s, headers, rows, left=0.50, top=1.20, width=12.333, height=3.65,
                     col_widths=[1.85, 1.55, 1.45, 2.30, 1.48, 1.35, 2.353],
                     cell_fills=fills, bold_rows=[4], font_size=10.2)

    add_panel_card(s, 0.50, 5.02, 5.98, 0.96, "RISK HOTSPOT: VISA PLATINUM", [
        "332 accounts (33.2%) carry peak 44.77% utilization and 41.57% default (138 defaults = 44.8% of all losses)."
    ], accent=RED, bg=RGBColor(0xFE, 0xF2, 0xF2), body_size=9.8)

    add_panel_card(s, 6.85, 5.02, 5.98, 0.96, "MARGIN ENGINE: VISA INFINITE", [
        "Just 160 accounts (16.0%) generate $1.37M (35.5% of spend) at 19.41% utilization and 6.87% default."
    ], accent=TEAL, bg=RGBColor(0xF0, 0xFD, 0xFA), body_size=9.8)

    add_callout(s, "CFO & CRO PORTFOLIO TAKEAWAY",
                "Treating all 1,000 cards identically destroys value: blunt spend caps alienate Visa Infinite VIPs, while unchecked Platinum limits bleed principal.",
                style="gold")
    add_footer(s, 11)
    set_notes(s, "08:00–10:00 (Lab Preview) | Tier Breakdown Table",
              "Look closely at the heat-shaded cells in this verified table. Visa Platinum has the largest headcount (332 cards), peak utilization (44.77%), and peak default rate (41.57%). Meanwhile, Visa Infinite represents only 16% of cards yet drives 35.5% of quarterly spend ($1.37M) with just 6.87% defaults.",
              "Point to the red-shaded Platinum cells and green/gold-shaded Infinite cells.",
              "Ask: 'If Finance installs a blanket $7,763 spend cap across the whole bank, which tier gets punished the hardest?' (Visa Infinite, whose average spend is $8,539.91!)")

    # =========================================================================
    # SLIDE 12: VISUALIZING TIER DIVERGENCE (CHART)
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • VISUAL DIAGNOSTICS", "Spend Power vs. Default Risk Across Visa Tiers", "CORE 12/35")

    add_fitted_picture(s, f"{CHARTS}/m1_chart_tier_dual.png", 0.50, 1.22, 8.15, 4.76)

    add_panel_card(s, 8.85, 1.22, 3.98, 1.48, "HYPOTHESIS 1: AFFLUENT RETENTION", [
        ("Finding:", "Infinite averages $8,539.91/qtr spend (5.5x Classic's $1,563.82) with 6x lower default (6.87% vs 40.29%)."),
        ("P&L Lever:", "160 VIPs generate $1.37M (35.5% of spend)—protecting them funds the bank.")
    ], accent=GOLD, title_color=NAVY, body_size=9.4)
    add_panel_card(s, 8.85, 2.86, 3.98, 1.48, "HYPOTHESIS 2: PLATINUM STRESS", [
        ("Finding:", "Mid-tier limits ($8.8K avg) lag spend appetite, driving 44.77% utilization and a portfolio-worst 41.57% default."),
        ("CRO Action:", "Must isolate healthy transactors from stressed revolvers before repricing.")
    ], accent=RED, body_size=9.4)
    add_panel_card(s, 8.85, 4.50, 3.98, 1.48, "HYPOTHESIS 3: FEATURE DISCOVERY", [
        ("Finding:", "Card tier alone misses behavioral risk—two Platinum users with identical limits behave differently."),
        ("Next Step:", "Mod 4 tests raw Utilization, Late Payments & Bureau History (A30–A34).")
    ], accent=TEAL, body_size=9.4)

    add_callout(s, "NOTEBOOK 01 CELL 4 CHECKPOINT",
                "This dual-axis bar + line graphic is generated automatically by Cell 4 of 01_Intro_Visa_Apex_Blueprint.ipynb—confirming exact visual parity on every learner laptop.",
                style="navy")
    add_footer(s, 12)
    set_notes(s, "10:00–12:00 | Dual-Axis Tier Visualization",
              "Visualizations reveal structural asymmetry instantaneously. As average quarterly spend rises left to right from $1,564 to $8,540, the red default-rate line drops sharply after Platinum.",
              "Trace the red line across Classic (40.29%), Platinum (41.57%), Signature (20.43%), and Infinite (6.87%).",
              "Ask: 'Why might Visa Platinum carry an even higher default rate than Visa Classic despite slightly higher average income?'")

    # =========================================================================
    # SLIDE 13: STRUCTURAL IMBALANCE (ACCOUNTS VS SPEND VS DEFAULTS)
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • CONCENTRATION ANALYSIS", "Pareto Concentration: 61% of Cards Drive 81.2% of Defaults", "CORE 13/35")

    add_fitted_picture(s, f"{CHARTS}/m1_chart_tier_share.png", 0.50, 1.24, 8.25, 4.69)

    add_kpi_card(s, 8.95, 1.24, 3.88, 1.45, "CLASSIC + PLATINUM LOSSES", "250 / 308 (81.2%)", "61.0% of accounts generate just 36.2% of spend", RED)
    add_kpi_card(s, 8.95, 2.86, 3.88, 1.45, "SIGNATURE + INFINITE SPEND", "$2.46M (63.8%)", "39.0% of cards produce only 18.8% of defaults", TEAL)
    add_kpi_card(s, 8.95, 4.48, 3.88, 1.45, "INFINITE LOSS EFFICIENCY", "3.6% Defaults", "Only 11 defaults vs 35.5% share of spend", GOLD, val_color=NAVY)

    add_callout(s, "EXECUTIVE ACTIONABILITY",
                "High-level portfolio averages hide Pareto skew: solving just Platinum + Classic underwriting risk addresses over four-fifths of Apex National Bank's total credit losses.",
                style="teal")
    add_footer(s, 13)
    set_notes(s, "12:00–14:00 | Pareto Concentration",
              "When we normalize accounts, total spend, and total defaults to 100% stacked bars, the Pareto imbalance becomes unmistakable. Classic and Platinum together represent 61% of cards, only 36.2% of spend, and a massive 81.2% (250 of 308) of all defaults!",
              "Compare the bottom bar (81.2% grey+teal defaults) against the middle bar (63.8% navy+gold spend).",
              "Ask: 'If you had 20 data scientists for Q2, where would you deploy half of them—optimizing Infinite UI colors or fixing Platinum/Classic credit risk?'")

    # =========================================================================
    # SLIDE 14: TRANSACTION TELEMETRY & DORMANT ACCOUNTS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • TRANSACTION LEDGER", "6,000-Transaction Telemetry, Cross-Border & Dormant Cards", "CORE 14/35")

    add_fitted_picture(s, f"{CHARTS}/m1_chart_merchant_channels.png", 0.50, 1.22, 8.70, 4.74)

    add_panel_card(s, 9.35, 1.22, 3.48, 2.28, "CROSS-BORDER & CHANNEL MIX", [
        ("Cross-Border:", "14.22% (853 of 6,000 txns) — prime Visa FX/network yield."),
        ("Contactless:", "47.33% tap-to-pay lead."),
        ("E-Com Token:", "30.85% digital wallet/web."),
        ("Chip (EMV):", "21.82% dip-card share.")
    ], accent=NAVY, body_size=9.5)

    add_panel_card(s, 9.35, 3.66, 3.48, 2.30, "4 DORMANT ACCOUNTS (0 TXNS)", [
        ("Missing IDs:", "APEX-10168, APEX-10187, APEX-10444, APEX-10853."),
        ("Join Impact:", "Inner join shrinks portfolio 1,000 → 996."),
        ("Lesson:", "Always left-join to keep inactive accounts visible for CMO reactivation.")
    ], accent=RED, bg=RGBColor(0xFE, 0xF2, 0xF2), body_size=9.5)

    add_callout(s, "MERCHANT VOLUME RANKING",
                "Groceries leads quarterly transaction volume at $131,573.26 (1,511 txns), followed by Dining ($117,365.86), E-Commerce ($111,008.96), Travel & Airlines ($75,098.47), Fuel ($60,991.42), and Luxury Retail ($30,367.79).",
                style="gold")
    add_footer(s, 14)
    set_notes(s, "14:00–16:00 | Transaction Telemetry",
              "Drilling into transactions_df (6,000 rows), Groceries leads volume at $131,573.26 while Contactless accounts for nearly half of authorizations (47.33%). Cross-border share stands at 14.22%—directly verified in NB01 Cell 7.",
              "Point out the 4 dormant cardholder IDs on the right box—if you inner-join transactions onto cardholders, those 4 customers disappear silently.",
              "Ask: 'Why is Luxury Retail lowest in total volume ($30.4K) yet still strategic for Visa Infinite marketing?'")

    # =========================================================================
    # SLIDE 15: ANALYTICS MATURITY LADDER — OVERVIEW
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • ANALYTICS MATURITY LADDER", "Four Analytical Tiers: From Historical Ledgers to Optimal Action", "CORE 15/35")

    ladder = [
        ("TIER 1 (PAST)", "Descriptive", "What happened? Baselines & KPIs (Mod 1–3)", NAVY, WHITE),
        ("TIER 2 (PAST)", "Diagnostic", "Why did it happen? EDA & root causes (Mod 4)", TEAL, WHITE),
        ("TIER 3 (FUTURE)", "Predictive", "What will likely happen? Probabilities (Mod 5–6)", GOLD, NAVY_DARK),
        ("TIER 4 (ACTION)", "Prescriptive", "What should we do? Personas & policy (Mod 7)", NAVY_MID, WHITE),
    ]
    add_chevron_flow(s, ladder, top=1.20, height=1.42)

    headers = ["Maturity Tier", "Question Answered", "Time Horizon", "Core Analytical Tools", "Visa × Apex Concrete Example"]
    rows = [
        ["1. Descriptive", "What happened?", "Historical (Past)", "Aggregations, Mean/Med, Line Charts (Mod 1–3)", "Spend grew +34.63% ($3.16M→$4.25M); default rate is 30.80%."],
        ["2. Diagnostic", "Why did it happen?", "Historical (Root)", "EDA, Cross-Tabs, Boxplots, Corr (Mod 4)", "High util drives defaults, yet bureau A34 posts 81.0% Good."],
        ["3. Predictive", "What will likely happen?", "Future (Probabilistic)", "OLS/Lasso, LogReg, DT, Random Forest (Mod 5–6)", "APEX-10004 has 68% default risk; APEX-10005 projected $9,150."],
        ["4. Prescriptive", "What should we take?", "Future (Optimization)", "K-Means Personas + Cutoffs + Policy (Mod 6–7)", "Lift cutoff 0.50→0.80 (−49% loss); 5× travel points for VIPs."],
    ]
    add_styled_table(s, headers, rows, left=0.50, top=2.82, width=12.333, height=3.14,
                     col_widths=[1.55, 1.85, 1.65, 3.15, 4.133], bold_rows=[0, 2], font_size=9.5)

    add_callout(s, "CERTIFICATION TRAP ALERT (Q01)",
                "Describing past data is STRICTLY Descriptive Analytics—even on a real-time executive BI dashboard! Predictive Analytics trains on past data only to forecast future outcomes.",
                style="red")
    add_footer(s, 15)
    set_notes(s, "08:00–11:00 | Analytics Maturity Ladder",
              "Walk up the four tiers of enterprise analytics maturity. Tier 1 Descriptive tells us what happened; Tier 2 Diagnostic tells us why; Tier 3 Predictive estimates what will likely happen; Tier 4 Prescriptive turns those forecasts into profitable bank rules.",
              "Contrast Tier 1 (Past) vs Tier 3 (Future Probabilistic) in the table.",
              "Ask the room: 'True or False: Predictive analytics is mainly used in describing the past data available to Apex Bank?' (FALSE!)")

    # =========================================================================
    # SLIDE 16: 5-PART BREAKDOWN — DESCRIPTIVE ANALYTICS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "5-PART CONCEPT STANDARD • TIER 1", "Descriptive Analytics ('What Happened?')", "CORE 16/35")
    add_five_part_grid(
        s, "Descriptive Analytics",
        [("Definition:", "Aggregating historical cardholder and transaction ledgers into totals, averages, medians, delinquency rates, and trends."),
         ("Core Question:", "Answers strictly 'What happened?' across a closed window without forecasting future behavior.")],
        [("Banking Need:", "Prevents Finance, Risk, and Marketing from entering executive meetings with conflicting portfolio numbers."),
         ("P&L Anchor:", "Establishes an audited spend and loss baseline before anyone tries to forecast revenue or size reserves.")],
        [("Methods:", "Execute groupby(), agg(sum, mean, median), value_counts(), and time-series plots strictly over observed events."),
         ("Worked Math:", "Interchange Pool = Total Spend x 1.85% -> $3,850,911.53 x 0.0185 = $71,241.86 across 1,000 cards.")],
        [("Best Fit:", "Quarterly CFO portfolio reviews, regulatory reporting, and auditing pipeline row counts (1,000 vs 996)."),
         ("Watch Out:", "Never sell a retrospective BI dashboard as 'Predictive AI'—portfolio averages conceal segment stress.")],
        [("Business Problem:", "Apex's CFO sees rising card marketing spend yet flattish net quarterly margin across 1,000 active cards."),
         ("Worked Walkthrough:", "Historical rollups show $3,850,911.53 trailing spend ($71,241.86 interchange), 35.48% avg utilization, and 30.80% defaults."),
         ("Action & Result:", "Proves 160 Infinite cards drive $1.37M (35.5% of spend), giving leadership a factual anchor for tier strategy.")]
    )
    add_callout(s, "IN PRACTICE",
                "Every modeling engagement starts with Descriptive ground truth—if Finance and Risk disagree on the baseline, the model fails in committee.",
                style="navy")
    add_footer(s, 16)
    set_notes(s, "11:00–13:00 | 5-Part Breakdown: Descriptive Analytics",
              "Every core concept in our 7 modules uses this exact 5-Part Standard: What, Why, How, When, and Visa × Apex Impact. Descriptive analytics creates the single source of truth across Finance and Risk.",
              "Point to Box 4 (When to Avoid) and Box 5 (exact $3,850,911.53 trailing spend).",
              "Ask: 'If an executive asks for last quarter's total Dining spend, which tier are we executing?' (Descriptive!)")

    # =========================================================================
    # SLIDE 17: 5-PART BREAKDOWN — DIAGNOSTIC ANALYTICS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "5-PART CONCEPT STANDARD • TIER 2", "Diagnostic Analytics ('Why Did It Happen?')", "CORE 17/35")
    add_five_part_grid(
        s, "Diagnostic Analytics",
        [("Definition:", "Investigative drill-down via stratified slices, boxplots, cross-tabs, chi-square tests, and correlations to isolate root drivers."),
         ("Core Question:", "Answers 'Why did it happen?' by separating structural segment effects from data quality anomalies.")],
        [("Banking Need:", "A 30.80% portfolio default rate won't tell Risk WHY Platinum spikes to 41.57% or whether $25K charges are fraud or VIPs."),
         ("Decision Value:", "Prevents teams from deleting legitimate luxury spenders or misreading bureau codes during feature prep.")],
        [("Methods:", "Slice by tier/bureau code, run pd.crosstab() + chi2_contingency(), audit NaNs, and test Pearson r in [-1, +1]."),
         ("Worked Math:", "CreditHistory x GoodBad yields chi-square = 38.53, Cramer's V = 0.196 (A34 posts 81.0% Good vs A30 at 44.1%).")],
        [("Best Fit:", "Mandatory before ML feature selection (Mod 3–4) to catch missingness, collinearity, and false global outliers."),
         ("Watch Out:", "Correlation (Util r = -0.559) proves linear association—never claim standalone causality without domain review.")],
        [("Business Problem:", "Risk flags Platinum cards for severe charge-offs (41.57%) while Engineering spots 9 bureau NaNs and $20K+ spend spikes."),
         ("Worked Walkthrough:", "Stratified checks link Platinum losses to 44.77% utilization (vs 19.41% Infinite) and prove the 10 spikes ($20.4K–$30.3K) are real VIPs."),
         ("Action & Result:", "Saves valid Infinite profiles from accidental deletion (Mod 4) and prioritizes utilization + late-payment predictors.")]
    )
    add_callout(s, "MODULE 4 BRIDGE",
                "Diagnostic EDA prevents garbage-in/garbage-out: 40%–50% of real banking data science happens right here in CRISP-DM Phases 2–3.",
                style="teal")
    add_footer(s, 17)
    set_notes(s, "13:00–15:00 | 5-Part Breakdown: Diagnostic Analytics",
              "Once Descriptive Analytics spots a red flag—like Platinum's 41.57% default rate—Diagnostic Analytics asks WHY. In Modules 3 and 4, we segment utilization, audit the 9 missing bureau records, and uncover the counterintuitive A34 bureau result.",
              "Walk through the 5 boxes, emphasizing the correlation-vs-causation caveat in Box 4.",
              "Ask: 'What diagnostic check would you run first to understand why Visa Platinum defaults twice as often as Signature?'")

    # =========================================================================
    # SLIDE 18: DIAGNOSTIC PREVIEW — UTILIZATION SURGE & DEFAULT RISK
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • DIAGNOSTIC TEASER", "Early Signal Preview: Utilization Surge Drives Default Risk", "CORE 18/35")

    add_fitted_picture(s, f"{CHARTS}/m1_chart_util_default_risk.png", 0.50, 1.24, 8.05, 4.72)

    add_panel_card(s, 8.75, 1.24, 4.08, 2.28, "NON-LINEAR RISK CLIFF", [
        ("0%–20% Util (n=354):", "Only 10.5% default rate (safe transactors)."),
        ("40%–60% Util (n=44):", "Crosses portfolio avg → 43.2% default."),
        ("80%–100% Util (n=101):", "Surges to 78.0% default (liquidity distress).")
    ], accent=RED, body_size=9.8)

    add_panel_card(s, 8.75, 3.68, 4.08, 2.28, "SIGNALS HANDED TO MOD 3–6", [
        ("Linear Corr:", "credit_utilization_pct vs GoodBad posts r = −0.559."),
        ("Engineered Stress:", "Dividing util by income lifts signal to r = −0.587 (Mod 4)."),
        ("Missingness Alert:", "9 NaNs sit right inside this top predictor!")
    ], accent=NAVY, body_size=9.8)

    add_callout(s, "WHY ZERO-FILL IMPUTATION IS LETHAL",
                "Because utilization is our #1 default driver (10.5% default at low util vs 78.0% at peak util), replacing those 9 missing bureau NaNs with 0 would falsely score risky unknowns as debt-free!",
                style="red")
    add_footer(s, 18)
    set_notes(s, "15:00–17:00 | Diagnostic Preview Chart",
              "Look at what happens the moment we bucket credit_utilization_pct into 20-point bands: default risk jumps more than 7× from 10.5% in the lowest band to 78.0% in the highest band! That is why replacing 9 NaNs with zero in Module 4 would corrupt underwriting.",
              "Trace the rising bar heights across the dashed 30.80% portfolio average line.",
              "Ask: 'Seeing this 10.5% vs 78.0% cliff, why is Median Imputation far safer than Zero-Fill for missing utilization?'")

    # =========================================================================
    # SLIDE 19: 5-PART BREAKDOWN — PREDICTIVE ANALYTICS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "5-PART CONCEPT STANDARD • TIER 3", "Predictive Analytics ('What Will Likely Happen?')", "CORE 19/35")
    add_five_part_grid(
        s, "Predictive Analytics",
        [("Definition:", "Training statistical and machine learning models on labeled history to forecast unseen future amounts (Regression) or event odds (Classification)."),
         ("Core Question:", "Answers 'What is likely to happen next?' with quantified confidence intervals or calibrated probabilities.")],
        [("Banking Need:", "Dashboards only count charge-offs AFTER principal is lost. Predictive scoring flags rising risk and spend shifts quarters ahead."),
         ("P&L Impact:", "Moves Credit Risk and Treasury from reactive write-off accounting to proactive line sizing and revenue forecasting.")],
        [("Pipeline:", "Split history into train/test holdouts, fit y_hat = f(X) without target leakage, and measure out-of-sample RMSE, MAPE, or ROC-AUC."),
         ("Worked Example:", "LogReg outputs z = +1.39 -> Odds = e^1.39 = 4:1 -> Probability P(Good) = 4 / (1 + 4) = 80.0%.")],
        [("Best Fit:", "Forecasting next_quarter_spend (Mod 5) or default probability P(Bad) (Mod 6) before the event occurs."),
         ("Watch Out:", "NEVER claim 100% certainty—every forecast carries residual error and fails if future data drifts from training history.")],
        [("Business Problem:", "Finance needs reliable spend budgets while Risk needs early warning on stressed Platinum cardholders before default hits."),
         ("Worked Walkthrough:", "Mod 5 scaled Lasso hits R^2 = 0.9811 (RMSE = $447) on spend; Mod 6 Logistic Regression hits AUC = 0.8463 (81.2% Test Acc) on GoodBad."),
         ("Action & Result:", "Powers quarterly interchange planning (+/- $447 per card) and ranks every active account by probability of default.")]
    )
    add_callout(s, "CERTIFICATION GOLD RULE (Q01 & Q02)",
                "Two non-negotiable truths: (1) Predictive analytics forecasts future outcomes/trends (NOT describing past data), and (2) It NEVER tells you what will surely happen in the future.",
                style="gold")
    add_footer(s, 19)
    set_notes(s, "17:00–19:00 | 5-Part Breakdown: Predictive Analytics",
              "Here is the heart of Certification Questions Q01 and Q02. Predictive analytics uses models like regression, logistic regression, decision trees, and random forests to estimate future outcomes and trends—probabilistically, never deterministically.",
              "Highlight Box 1 (models), Box 4 (what NOT to claim), and Box 5 (exact Module 5 R²=0.9811 and Module 6 AUC=0.8463 benchmarks).",
              "Ask: 'Does an 84.6% ROC-AUC model tell us with 100% certainty whether APEX-10042 will default?' (No—it ranks likelihood!)")

    # =========================================================================
    # SLIDE 20: PROBABILISTIC UNCERTAINTY (NB01 CELL 6 CHART)
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • THE UNCERTAINTY PRINCIPLE", "Why Predictive Models Estimate Trends — Never Crystal-Ball Certainty", "CORE 20/35")

    add_fitted_picture(s, f"{CHARTS}/m1_chart_predictive_uncertainty.png", 0.50, 1.22, 8.25, 4.76)

    add_panel_card(s, 8.95, 1.22, 3.88, 1.50, "1. STRONG TREND (r = 0.9718)", [
        "Core portfolio shows tight linear signal: ŷ = $948 + 1.15x across non-outlier accounts."
    ], accent=NAVY, body_size=9.8)

    add_panel_card(s, 8.95, 2.86, 3.88, 1.50, "2. IRREDUCIBLE DISPERSION", [
        "Two accounts both spending ~$4,000 in Q1 span $3,611 to $5,968 in Q2—a $2,357 spread!"
    ], accent=RED, body_size=9.8)

    add_panel_card(s, 8.95, 4.50, 3.88, 1.50, "3. EXPECTED VALUE DECISIONS", [
        "Models output intervals (±$900) and probabilities P(Good), never guarantees."
    ], accent=TEAL, body_size=9.8)

    add_callout(s, "EXECUTIVE REPORTING STANDARD",
                "Never present a single point forecast ($4,250) to a CFO without an error margin (RMSE $447 / MAPE 10.81%), and never present a credit decision without probability calibration.",
                style="gold")
    add_footer(s, 20)
    set_notes(s, "19:00–21:00 | Probabilistic Uncertainty Visual Proof",
              "This scatter plot from Notebook 01 Cell 6 is the single best visual rebuttal to anyone claiming AI predicts the future with certainty. Even with r = 0.9718, look at the two red dots at $4,000 trailing spend: one spent $3,611 next quarter, the other spent $5,968!",
              "Point directly to the vertical dotted red line bridging the two $4K dots inside the gold ±$900 uncertainty band.",
              "Ask: 'What real-life events could cause two identical $4,000 cardholders to diverge by $2,300 next quarter?' (Job change, holiday travel, medical bills!)")

    # =========================================================================
    # SLIDE 21: REAL-WORLD PREDICTIVE ANALYTICS APPLICATIONS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • INDUSTRY LANDSCAPE", "Real-World Applications of Predictive Analytics (Beyond Credit Cards)", "CORE 21/35")

    apps = [
        ("1. WEATHER FORECASTING", [
            ("Inputs:", "Barometric pressure, satellite telemetry, seasonal humidity."),
            ("Prediction:", "Expected temperature curves & storm path probabilities ('70% chance of rain')."),
            ("Uncertainty:", "Ensemble cone intervals widen over 7-day horizons.")
        ], TEAL),
        ("2. INVESTMENT PORTFOLIOS", [
            ("Inputs:", "Yield curves, equity volatility, macro earnings & covariance matrices."),
            ("Prediction:", "Expected risk-adjusted return & Value-at-Risk (VaR) stress scenarios."),
            ("Uncertainty:", "Sharpe optimization balances upside against tail risk.")
        ], NAVY),
        ("3. VOICE-TO-TEXT (NLP NUANCE)", [
            ("Inputs:", "Acoustic waveform frames in mobile messaging apps."),
            ("Prediction:", "Most probable sequence of phonemes and next words."),
            ("Taxonomy Note:", "Specialized under Speech/NLP in AI; grouped as predictive modeling here.")
        ], GOLD),
        ("4. REAL-TIME PAYMENTS (VISA)", [
            ("Inputs:", "6,000+ txn attributes, velocity, cross-border geolocation & merchant MCC."),
            ("Prediction:", "Millisecond fraud scores, Customer Lifetime Value (CLV) & default risk."),
            ("Uncertainty:", "Balances $5K FP loss vs customer friction ($150 FN).")
        ], NAVY_MID),
    ]
    for i, (at, ai, aa) in enumerate(apps):
        col = i % 2; row = i // 2
        add_panel_card(s, 0.50 + col * 6.26, 1.18 + row * 2.40, 6.07, 2.22, at, ai,
                       accent=aa, title_color=NAVY if aa == GOLD else aa, body_size=10.0)

    add_callout(s, "CERTIFICATION CHECKPOINT (VALIDATED BANK Q6)",
                "Weather forecasts, investment portfolio development, AND translating voice-to-text for mobile messaging are ALL recognized applications of Predictive Analytics ('All of the mentioned applications').",
                style="gold")
    add_footer(s, 21)
    set_notes(s, "21:00–23:00 | Real-World Applications",
              "Notice how every single real-world predictive system—from meteorological storm cones and investment portfolios to voice-to-text phone messaging and Visa real-time authorization—shares one trait: predicting unknown outputs under uncertainty.",
              "Point out Card 3's taxonomy note: voice-to-text sits under Speech/NLP in specialized AI teams, yet fundamentally predicts next-token probability.",
              "Ask: 'Which of those four applications is NOT predictive analytics—weather, portfolios, or voice-to-text?' (Trick question: ALL three ARE predictive analytics!)")

    # =========================================================================
    # SLIDE 22: 5-PART BREAKDOWN — PRESCRIPTIVE ANALYTICS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "5-PART CONCEPT STANDARD • TIER 4", "Prescriptive Analytics ('What Action Should We Take?')", "CORE 22/35")
    add_five_part_grid(
        s, "Prescriptive Analytics",
        [("Definition:", "Pairing predictive scores (ŷ, P(Good)) with financial cost matrices, policy guardrails, and optimization rules to recommend an action."),
         ("Core Question:", "Answers 'What should the bank do next?' so scores convert directly into automated credit or offer decisions.")],
        [("Banking Need:", "A probability score of 0.68 earns zero revenue by itself—Operations needs a clear rule: approve, cap limit, or call cardholder."),
         ("P&L Impact:", "Translates raw model predictions into saved charge-off dollars and higher net interchange per cohort.")],
        [("Decision Math:", "Minimize Expected Loss = P(Bad) x $5,000 vs Opportunity Cost = P(Good) x $150 to choose the profit-maximizing cutoff."),
         ("Worked Rule:", "Raising approval cutoff from P(Good) >= 0.50 to 0.80 trades minimal fee loss to slash charge-offs sharply.")],
        [("Best Fit:", "Credit line management, dynamic offer targeting, and Phase 6 A/B holdouts after SR 11-7 validation passes."),
         ("Watch Out:", "Never automate adverse actions on uncalibrated scores—ECOA requires accurate odds and explainable reason codes.")],
        [("Business Problem:", "At default cutoff 0.50, Apex approves 26 future defaulters in the 250-card test batch ($133,150 expected net loss)."),
         ("Worked Walkthrough:", "Mod 6 tunes cutoff to P(Good) >= 0.80 (raising Bad Recall 66.2% -> 84.4%) while Mod 7 routes K=4 personas to tailored offers."),
         ("Action & Result:", "Slashes test-batch expected loss 49% ($133,150 -> $67,650) and delivers 5x travel perks to Affluent VIPs without risking capital.")]
    )
    add_callout(s, "COMMERCIAL PAYOFF",
                "Prescriptive Analytics closes the last mile of P&L impact—turning Python predictions into automated credit policies and Champion–Challenger A/B campaigns.",
                style="teal")
    add_footer(s, 22)
    set_notes(s, "23:00–24:00 | 5-Part Breakdown: Prescriptive Analytics",
              "Prescriptive Analytics sits at the top of the ladder: it blends our forecasts with asymmetric financial costs and segment strategies to decide what Apex Bank should actually DO tomorrow morning.",
              "Highlight Box 3 (expected loss formula) and Box 5 (49% loss reduction via cutoff 0.80 + 4-persona marketing matrix).",
              "Ask: 'Why can't a bank jump straight to Prescriptive Analytics in Week 1 without Descriptive, Diagnostic, and Predictive steps first?'")

    # =========================================================================
    # SLIDE 23: CRISP-DM LIFECYCLE — 6-PHASE ITERATIVE FLOW
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • METHODOLOGY", "CRISP-DM: The 6-Phase Iterative Banking Engineering Loop", "CORE 23/35")

    crispdm = [
        ("PHASE 1", "Business Und.", "KPI tree, P&L charter & constraints (Mod 1)", NAVY, WHITE),
        ("PHASE 2", "Data Und.", "Ingest 4 tables, schema, benchmarks (Mod 2–3)", NAVY_MID, WHITE),
        ("PHASE 3", "Data Prep", "9 NaNs, P99 cap, OHE, scaling (Mod 4)", GOLD, NAVY_DARK),
        ("PHASE 4", "Modeling", "OLS/Lasso, LogReg/RF, K-Means (Mod 5–7)", TEAL, WHITE),
        ("PHASE 5", "Evaluation", "MAPE, Recall, AUC, SR 11-7 ROI (Mod 5–7)", NAVY, WHITE),
        ("PHASE 6", "Deployment", "Saved pipeline, PSI drift, 10% A/B (Mod 7)", SLATE, WHITE),
    ]
    add_chevron_flow(s, crispdm, top=1.18, height=1.38)

    headers = ["CRISP-DM Phase", "Core Engineering Outputs", "Iterative Feedback Loops", "Visa × Apex Guardrail"]
    rows = [
        ["1. Business Understanding", "KPI tree, target variable, success threshold", "Re-scoped if Evaluation fails ROI", "Align CFO spend & CRO loss limits before coding"],
        ["2. Data Understanding", "Schema audit, descriptive stats, boxplots", "Loops to Phase 1 if data missing", "Catch 9 NaNs, 10 anomalies & 4 dormant IDs early"],
        ["3. Data Preparation", "Imputation, P99 Winsorization, OHE, Scaler", "Loops from Phase 4/5 on leakage", "Fit ALL transformers strictly inside X_train"],
        ["4. Modeling", "Train OLS/Lasso, LogReg/DT/RF, K-Means", "Returns to Phase 3 for new ratios", "Verify target exclusion (no GoodBad in K-Means!)"],
        ["5. Evaluation", "Holdout RMSE/MAPE, Bad Recall, AUC, ARI", "Blocks bad models before Phase 6", "Confirm SR 11-7 / ECOA adverse-action readiness"],
        ["6. Deployment & Monitoring", "Scoring API, monthly PSI, 10% control", "Triggers re-training if PSI > 0.25", "70/30 prior-odds recalibration for prime base rate"],
    ]
    add_styled_table(s, headers, rows, left=0.50, top=2.76, width=12.333, height=3.20,
                     col_widths=[2.35, 3.45, 3.00, 3.533], bold_rows=[2], font_size=9.4)

    add_callout(s, "NOT A WATERFALL",
                "Real banking projects loop backwards continuously: discovering VIF = 14.17 in Phase 4 loops back to Phase 3 feature selection; unpruned DT overfitting (100%→70.8%) loops back to hyperparameter pruning.",
                style="navy")
    add_footer(s, 23)
    set_notes(s, "24:00–27:00 | CRISP-DM Lifecycle Overview",
              "CRISP-DM is the industry-standard, vendor-neutral blueprint that keeps corporate analytics teams from building brilliant models for the wrong problem. Walk clockwise from Phase 1 to Phase 6, and stress the backward feedback loops in Column 3.",
              "Point to Phase 3 (gold chevron and bold row) as the heavy lifting stage.",
              "Ask: 'If Phase 5 Evaluation reveals our model has 100% training accuracy and 70.8% test accuracy, do we push to Phase 6 Deployment or loop backward?'")

    # =========================================================================
    # SLIDE 24: 5-PART BREAKDOWN — CRISP-DM METHODOLOGY
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "5-PART CONCEPT STANDARD • METHODOLOGY", "CRISP-DM (Cross-Industry Standard Process for Data Mining)", "CORE 24/35")
    add_five_part_grid(
        s, "CRISP-DM Methodology",
        [("Definition:", "An industry-standard, vendor-neutral six-phase lifecycle (Business -> Data -> Prep -> Modeling -> Eval -> Deploy) with iterative feedback loops."),
         ("Core Contrast:", "Not a linear waterfall—discovering bad data in Phase 4 sends teams right back to Phase 1/3 before wasting compute.")],
        [("Banking Need:", "Roughly 60%–70% of corporate analytics pilots stall before production due to fuzzy business targets, leakage, or skipped sign-off."),
         ("Audit Value:", "Provides Risk Committees with documented stage gates from raw ledger extraction through SR 11-7 deployment.")],
        [("Mechanics:", "Lock P&L objective first (Ph 1), profile distributions (Ph 2), impute/winsorize cleanly (Ph 3), tune ML (Ph 4), validate ROI (Ph 5), monitor PSI (Ph 6)."),
         ("Stage Gate:", "Never let notebooks enter Phase 6 production without holdout testing and Champion–Challenger controls.")],
        [("Best Fit:", "Required framework across all regulated credit models, spend budgets, and enterprise ML launches."),
         ("Watch Out:", "Never jump straight to scikit-learn fit() on raw CSVs—skipping Phase 1 & Phase 3 is the #1 modeling failure.")],
        [("Business Problem:", "Apex's C-suite wants spend forecasts, default risk cuts, and CRM segments from 4 messy tables without losing auditability."),
         ("Worked Walkthrough:", "Mod 1 locks KPIs (Ph 1) -> Mod 2-3 audit distributions (Ph 2) -> Mod 4 fixes 9 NaNs & VIP caps (Ph 3) -> Mod 5-7 train & govern models (Ph 4-6)."),
         ("Action & Result:", "Delivers reproducible Lasso (R²=0.9811), LogReg (-49% loss), and K=4 personas guarded by monthly PSI checks.")]
    )
    add_callout(s, "SR 11-7 REGULATORY FIT",
                "Federal Reserve SR 11-7 model risk management maps directly onto CRISP-DM Phases 1, 5, and 6—requiring conceptual soundness, holdout testing, and ongoing PSI drift monitoring.",
                style="gold")
    add_footer(s, 24)
    set_notes(s, "27:00–29:00 | 5-Part Breakdown: CRISP-DM",
              "Here is CRISP-DM structured under our 5-Part Standard. Notice why 60%–70% of corporate ML initiatives fail: teams treat analytics as a Kaggle coding contest instead of an audited business engineering process.",
              "Show how each of our 7 modules maps cleanly to the 6 CRISP-DM phases in Box 5.",
              "Ask: 'Which phase of CRISP-DM do regulators audit most aggressively when an issuing bank declines a customer's credit line?' (Phases 1, 5, and 6!)")

    # =========================================================================
    # SLIDE 25: CRISP-DM EFFORT ALLOCATION & DATA PREP BOTTLENECK
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • REAL-WORLD EFFORT REALITY", "Why CRISP-DM Phase 3 (Data Prep) Consumes 40%–50% of Time", "CORE 25/35")

    add_fitted_picture(s, f"{CHARTS}/m1_chart_crispdm_effort.png", 0.50, 1.24, 8.05, 4.76)

    add_panel_card(s, 8.75, 1.24, 4.08, 1.50, "BOTTLENECK 1: MULTI-TABLE JOINS", [
        ("Schema Trap:", "Inner-joining 1,000 cardholders to 6,000 transactions silently drops 4 inactive cards (1,000 -> 996)."),
        ("Pipeline Fix:", "Use left joins from cardholders_df and validate exact 1,000-row parity after every merge.")
    ], accent=NAVY, body_size=9.2)

    add_panel_card(s, 8.75, 2.88, 4.08, 1.50, "BOTTLENECK 2: MISSING & OUTLIERS", [
        ("Null Fix:", "Impute the 9 bureau NaNs (0.9%) via training median (26.83%) to stop row loss."),
        ("VIP Guard:", "Replace global IQR ($7,763) with Tier-Aware P99 ($13,899) so Infinite stays intact.")
    ], accent=GOLD, title_color=NAVY, body_size=9.2)

    add_panel_card(s, 8.75, 4.52, 4.08, 1.50, "BOTTLENECK 3: ENCODING & LEAKAGE", [
        ("Category Math:", "One-Hot Encode A30–A34 (drop='first') so linear models avoid rank redundancy."),
        ("Leakage Shield:", "Fit StandardScaler strictly on X_train before touching any test or holdout row.")
    ], accent=RED, body_size=9.2)

    add_callout(s, "FACILITATOR REALITY CHECK",
                "Junior analysts spend 80% of energy trying 12 fancy algorithms on dirty data; Principal Data Scientists spend 45%+ engineering leak-free ratios like utilization_income_stress.",
                style="teal")
    add_footer(s, 25)
    set_notes(s, "29:00–32:00 | CRISP-DM Effort Allocation",
              "Look at the gold bar dominating this chart: Phase 3 Data Preparation consumes 40%–50% of a real banking data scientist's week, while actual ML training takes only 15%–20%. That is why Modules 2, 3, and 4 comprise half of our curriculum.",
              "Point to the gold Data Prep bar and the 3 specific Visa × Apex bottlenecks on the right.",
              "Ask: 'Why do you think cleaning 9 NaNs, capping 10 spend outliers, and preventing leakage takes twice as long as calling model.fit()?'")

    # =========================================================================
    # SLIDE 26: 5-PART BREAKDOWN — PROBLEM DEFINITION CANVAS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "5-PART CONCEPT STANDARD • PROBLEM FRAMING", "The Analytical Problem Definition Canvas & KPI Trees", "CORE 26/35")
    add_five_part_grid(
        s, "Problem Definition Canvas",
        [("Definition:", "A 5-part engineering contract locking Decision Owner, Unit of Analysis, Target & Time Window, ML Family, and Acceptance Metrics."),
         ("Core Contrast:", "Turns vague executive worries ('Platinum feels risky') into testable Python targets before coding begins.")],
        [("Banking Need:", "Without an agreed target column and prediction horizon, two analysts build incompatible models on identical data."),
         ("Alignment:", "Forces CFO, CRO, and Marketing to sign off on cost trade-offs (e.g., $5,000 default vs $150 fee) on Day 1.")],
        [("Workflow:", "Build a KPI Tree from P&L -> pick one target variable -> check target scale (USD vs 0/1 vs none) -> map Regression/Classification/Clustering."),
         ("Worked Check:", "Spend next quarter = continuous USD > $0 (Reg) | Default flag = discrete 0/1 (Class) | No label = K=4 Personas (Clust).")],
        [("Best Fit:", "Mandatory pre-modeling gate before touching notebooks in Modules 5, 6, or 7."),
         ("Watch Out:", "Never squeeze Classification algorithms onto dollar forecasts or apply Clustering to labeled underwriting approvals.")],
        [("Business Problem:", "Apex's steering committee simultaneously demands spend budgets, default containment, and campaign personas from one dataset."),
         ("Worked Walkthrough:", "Separates demand into 3 clean charters: next_quarter_spend (Reg), GoodBad (Class), and 5 scaled behavior features (Clust)."),
         ("Action & Result:", "Eliminates scope creep and gives Finance, Risk, and CMO unambiguous holdout KPIs (RMSE $447, AUC 0.8463, Sil 0.5794).")]
    )
    add_callout(s, "FRAMING RULE OF THUMB",
                "Target Type decides Algorithm Family: Continuous USD -> Regression | Discrete Class (0/1) -> Classification | No Target Label -> Clustering.",
                style="navy")
    add_footer(s, 26)
    set_notes(s, "32:00–35:00 | 5-Part Breakdown: Problem Definition Canvas",
              "No executive walks into a room asking for L1-penalized Lasso with alpha=25. They ask why quarterly spend missed forecast or why Platinum charge-offs jumped. The Problem Definition Canvas translates business anxiety into math.",
              "Walk through the 5 elements in Box 1 and the exact 3 Apex Bank charters in Box 5.",
              "Ask: 'If an executive asks for next quarter's spend AND default risk in the same sentence, can one single target column answer both?' (No—two distinct models!)")

    # =========================================================================
    # SLIDE 27: PROBLEM FRAMING DECISION MATRIX (3 PILLARS)
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • PROBLEM FRAMING WORKSHOP", "Translating Visa × Apex Executive Questions into ML Specifications", "CORE 27/35")

    add_panel_card(s, 0.50, 1.18, 3.97, 1.38, "TEST 1: 'HOW MUCH / MANY?'", [
        "Continuous numeric scale → SUPERVISED REGRESSION (e.g., spend, income, age, fuel price)."
    ], accent=NAVY, body_size=9.8)
    add_panel_card(s, 4.68, 1.18, 3.97, 1.38, "TEST 2: 'WHICH CATEGORY / YES-NO?'", [
        "Discrete class label → SUPERVISED CLASSIFICATION (e.g., Good/Bad default, spam, science doc)."
    ], accent=RED, body_size=9.8)
    add_panel_card(s, 8.86, 1.18, 3.97, 1.38, "TEST 3: 'WHAT HIDDEN GROUPS?'", [
        "Zero pre-existing labels → UNSUPERVISED CLUSTERING (e.g., 4 cardholder personas)."
    ], accent=TEAL, body_size=9.8)

    headers = ["Strategic Pillar", "Executive Stakeholder Question", "Target Variable & Type", "Learning Paradigm", "Primary Metrics", "Mod"]
    rows = [
        ["Pillar 1: Spend & Revenue (CFO)", "How many dollars will each active card spend next quarter?", "next_quarter_spend (Continuous > $0)", "Supervised Regression", "R², RMSE, MAE, MAPE", "05"],
        ["Pillar 2: Credit Loss Control (CRO)", "Which cardholders will default (Bad=0) vs pay duly (Good=1)?", "GoodBad (Binary Discrete: 1 / 0)", "Supervised Classification", "Confusion Matrix, Recall, AUC", "06"],
        ["Pillar 3: Rewards & Activation (CMO)", "What natural behavioral personas exist across our 1,000 cards?", "None (Targets strictly excluded!)", "Unsupervised Clustering", "Elbow SSE, Silhouette, ARI", "07"],
    ]
    add_styled_table(s, headers, rows, left=0.50, top=2.76, width=12.333, height=3.18,
                     col_widths=[2.35, 3.25, 2.35, 1.85, 1.98, 0.553], font_size=9.6)

    add_callout(s, "MODULE 5 DATA HYGIENE PREVIEW",
                "Notice Pillar 1 specifies next_quarter_spend > $0 (min = $570.39). Why? Because MAPE divides by actual y—meaning $0 dormant accounts break MAPE with division-by-zero infinity (switch to WAPE)!",
                style="gold")
    add_footer(s, 27)
    set_notes(s, "35:00–38:00 | Problem Framing Decision Matrix",
              "Teach the 3-Question Litmus Test across the top cards: 'How much?' maps to Regression, 'Which category?' maps to Classification, and 'What hidden groups?' maps to Clustering.",
              "Walk across all three rows of the Problem Framing Matrix connecting CFO, CRO, and CMO directly to Modules 5, 6, and 7.",
              "Ask: 'Why does Pillar 3 strictly exclude GoodBad and true_persona during training?' (Otherwise it's supervised cheating, not unsupervised discovery!)")

    # =========================================================================
    # SLIDE 28: REGRESSION VS CLASSIFICATION RAPID-FIRE DRILL
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • INTERACTIVE ROOM DRILL", "Rapid-Fire Task Classification: Regression vs. Classification vs. Clustering", "CORE 28/35")

    headers = ["Stakeholder / Benchmark Prompt", "Output Scale / Nature", "Correct Task", "Primary Metric / Anchor"]
    rows = [
        ["1. 'What was Visa Infinite's total Q4 interchange fee pool?'", "Historical summary ($25,278.14)", "Descriptive (No ML)", "Pandas groupby().sum()"],
        ["2. 'Why did Platinum default 2× higher than Signature?'", "Root-cause utilization comparison", "Diagnostic EDA", "Cross-tab & r = −0.559"],
        ["3. 'Predict a person's age or annual income or petroleum price.'", "Continuous numeric scale", "Supervised Regression", "RMSE, MAE, R², MAPE"],
        ["4. 'Predict whether a document is related to science (Yes/No).'", "Discrete binary category", "Supervised Classification", "Confusion Matrix, F1, AUC"],
        ["5. 'Predict exact next_quarter_spend for APEX-10042.'", "Continuous USD > $0", "Supervised Regression", "Lasso R²=0.9811, RMSE $447"],
        ["6. 'Flag whether APEX-10042 will default on next cycle (1/0).'", "Discrete binary class (GoodBad)", "Supervised Classification", "Bad-Class Recall (84.4%)"],
        ["7. 'Discover 4 natural cardholder groups for holiday promos.'", "No ground-truth labels", "Unsupervised Clustering", "Silhouette 0.5794 (K=4)"],
    ]
    fills = {
        (2, 2): (RGBColor(0xEE, 0xF2, 0xFF), NAVY, True),
        (3, 2): (RGBColor(0xFE, 0xF2, 0xF2), RED, True),
        (4, 2): (RGBColor(0xEE, 0xF2, 0xFF), NAVY, True),
        (5, 2): (RGBColor(0xFE, 0xF2, 0xF2), RED, True),
        (6, 2): (RGBColor(0xF0, 0xFD, 0xFA), TEAL, True),
    }
    add_styled_table(s, headers, rows, left=0.50, top=1.18, width=12.333, height=4.78,
                     col_widths=[4.65, 2.55, 2.35, 2.783], cell_fills=fills, font_size=9.6)

    add_callout(s, "CLASSIC EXAM DISTRACTOR",
                "Watch for prompts grouping Age, Income, Petroleum Price, and 'Is this document about science?'—ONLY the science document is Classification because Yes/No is discrete rather than continuous!",
                style="red")
    add_footer(s, 28)
    set_notes(s, "38:00–42:00 | Rapid-Fire Problem Framing Drill",
              "Read Rows 1–7 aloud one at a time and get instant room responses before revealing the task column. Notice Row 3 vs Row 4—Age, Income, and Petroleum Price are ALL continuous Regression tasks, whereas classifying a science document is discrete Classification.",
              "Point out the color-coding: Navy for Regression, Red for Classification, Teal for Unsupervised Clustering.",
              "Ask: 'If an executive asks us to predict whether a cardholder will spend MORE than $5,000 next quarter (Yes/No), did that become Regression or Classification?' (Classification—binary Yes/No!)")

    # =========================================================================
    # SLIDE 29: LIVE CLOUD LAB WALKTHROUGH 1 — CELL 1 ENV INIT
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CLOUD LAB WALKTHROUGH • CELL 1", "01_Intro_Visa_Apex_Blueprint.ipynb: Initializing seed=42", "LAB 29/35", badge_bg=TEAL, badge_fg=WHITE)

    code1 = (
        "# Cell 1 — Zero-Install Deterministic Data Engine\n"
        "cardholders_df, bureau_snapshot_df, transactions_df, monthly_portfolio_df = (\n"
        "    load_visa_apex_data(seed=42)\n"
        ")\n\n"
        "print(f'1. cardholders_df      : {cardholders_df.shape[0]:,} x {cardholders_df.shape[1]}')\n"
        "print(f'2. bureau_snapshot_df  : {bureau_snapshot_df.shape[0]:,} x {bureau_snapshot_df.shape[1]} '\n"
        "      f'(Missing: {int(bureau_snapshot_df.isnull().sum().sum())})')\n"
        "print(f'3. transactions_df     : {transactions_df.shape[0]:,} x {transactions_df.shape[1]}')\n"
        "print(f'4. monthly_portfolio_df: {monthly_portfolio_df.shape[0]:,} x {monthly_portfolio_df.shape[1]}')"
    )
    add_code_panel(s, "COLAB CODE — CELL 1 (DATA INITIALIZATION)", code1, 0.50, 1.20, 6.75, 3.05, code_size=8.6)

    out1 = (
        "Visa x Apex National Bank Data Environment Ready!\n"
        "  1. cardholders_df      : 1,000 rows x 16 columns\n"
        "  2. bureau_snapshot_df  : 1,000 rows x 6 columns (Missing: 9)\n"
        "  3. transactions_df     : 6,000 rows x 7 columns\n"
        "  4. monthly_portfolio_df: 24 rows x 5 columns"
    )
    add_code_panel(s, "VERIFIED STDOUT — MUST MATCH 100%", out1, 0.50, 4.40, 6.75, 1.56, code_size=8.8)

    add_panel_card(s, 7.45, 1.20, 5.38, 2.25, "VERIFICATION CHECKLIST (RUN ALL)", [
        ("Row Parity:", "Confirm exact 1,000, 1,000, 6,000, and 24 rows."),
        ("Missing Audit:", "Confirm EXACT 9 NaNs inside bureau_snapshot_df."),
        ("No CSV Needed:", "100% synthetic generator inside memory.")
    ], accent=TEAL, body_size=9.8)

    add_panel_card(s, 7.45, 3.60, 5.38, 2.36, "WHAT HAPPENS UNDER THE HOOD?", [
        ("rng = default_rng(42):", "Locks identical customer tiers, spend, defaults, and anomalies."),
        ("4 Latent Personas:", "Generates realistic correlations (Util vs GoodBad r = -0.559)."),
        ("9 Injected NaNs:", "Randomly masked in credit_utilization_pct (0.9%).")
    ], accent=NAVY, body_size=9.8)

    add_callout(s, "LIVE CLASSROOM CHECKPOINT",
                "Every learner MUST verify '(Missing: 9)' and '1,000 rows x 16 columns' in Cell 1 before moving to Cell 3—this guarantees zero environment drift across the entire cohort.",
                style="gold")
    add_footer(s, 29)
    set_notes(s, "42:00–45:00 | Live Cloud Lab: Cell 1",
              "Everyone upload 01_Intro_Visa_Apex_Blueprint.ipynb into Colab or JupyterLite and run Cell 1. Watch how fast all 4 tables materialize in memory with zero external downloads.",
              "Point to the exact stdout box: 1,000 x 16, 1,000 x 6 (Missing: 9), 6,000 x 7, and 24 x 5.",
              "Ask the room: 'Did everyone see Missing: 9 on bureau_snapshot_df? Drop a thumbs-up in chat if your numbers match!'")

    # =========================================================================
    # SLIDE 30: LIVE CLOUD LAB WALKTHROUGH 2 — CELLS 3–4 KPI & TIER CODE
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CLOUD LAB WALKTHROUGH • CELLS 3–4", "Computing Portfolio KPIs & Card-Tier Economics in Pandas", "LAB 30/35", badge_bg=TEAL, badge_fg=WHITE)

    code2 = (
        "# Cell 3 — Descriptive KPIs & Tier Aggregation\n"
        "total_qtr_spend = cardholders_df['prev_quarter_spend'].sum()\n"
        "est_interchange = total_qtr_spend * 0.0185\n"
        "default_rate = (1 - cardholders_df['GoodBad'].mean()) * 100\n\n"
        "tier_order = ['Visa Classic', 'Visa Platinum', 'Visa Signature', 'Visa Infinite']\n"
        "tier_summary = (\n"
        "    cardholders_df.groupby('card_tier')\n"
        "    .agg(accounts=('customer_id', 'count'),\n"
        "         avg_spend=('prev_quarter_spend', 'mean'),\n"
        "         total_spend=('prev_quarter_spend', 'sum'),\n"
        "         avg_util_pct=('credit_utilization_pct', 'mean'),\n"
        "         default_rate_pct=('GoodBad', lambda s: (1 - s.mean()) * 100))\n"
        "    .reindex(tier_order).round(2)\n"
        ")"
    )
    add_code_panel(s, "COLAB CODE — CELL 3 (DESCRIPTIVE AGGREGATION)", code2, 0.50, 1.20, 6.85, 4.74, code_size=8.4)

    add_panel_card(s, 7.55, 1.20, 5.28, 2.25, "VERIFIED STDOUT — PORTFOLIO SNAPSHOT", [
        ("Trailing Qtr Total Spend:", "$3,850,911.53 ($3,850.91 avg)"),
        ("Est. 1.85% Fee Pool:", "$71,241.86"),
        ("Average Credit Util:", "35.48%"),
        ("Good vs Bad Split:", "69.20% Good (692) / 30.80% Bad (308)")
    ], accent=NAVY, body_size=9.8)

    add_panel_card(s, 7.55, 3.62, 5.28, 2.32, "PANDAS SYNTAX SPOTLIGHT", [
        ("1 - s.mean():", "Because Good=1 and Bad=0, 1 - mean(GoodBad) yields exact Bad default rate!"),
        (".reindex(tier_order):", "Forces logical Classic → Infinite order instead of alphabetical sorting."),
        ("Cell 4 Dual Plot:", "Renders 24-month trend + tier spend/default dual-axis figure.")
    ], accent=TEAL, body_size=9.8)

    add_callout(s, "CODE DISCIPLINE RULE",
                "Notice .reindex(tier_order): Pandas groupby() sorts alphabetically (Classic → Infinite → Platinum → Signature) unless you explicitly enforce business hierarchy!",
                style="navy")
    add_footer(s, 30)
    set_notes(s, "45:00–48:00 | Live Cloud Lab: Cells 3–4",
              "Let's inspect Cell 3's Python mechanics. Because GoodBad is coded 1=Good and 0=Bad, taking 1 minus the mean gives the exact default rate (30.80%). Notice also how .reindex(tier_order) forces Classic → Platinum → Signature → Infinite order instead of alphabetical.",
              "Show the right-hand stdout box verifying $3,850,911.53 and $71,241.86.",
              "Ask: 'If GoodBad were coded 1=Default and 0=Good, how would that lambda expression change?' (Just s.mean() * 100!)")

    # =========================================================================
    # SLIDE 31: LIVE CLOUD LAB WALKTHROUGH 3 — CELLS 5–6 ROADMAP & UNCERTAINTY
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CLOUD LAB WALKTHROUGH • CELLS 5–6", "Program Roadmap Table & Visualizing Predictive Uncertainty", "LAB 31/35", badge_bg=TEAL, badge_fg=WHITE)

    code3 = (
        "# Cell 6 — Visualizing Predictive Uncertainty (Core r = 0.9718)\n"
        "core_df = cardholders_df[cardholders_df['prev_quarter_spend'] < 16000]\n"
        "slope, intercept = np.polyfit(\n"
        "    core_df['prev_quarter_spend'], core_df['next_quarter_spend'], 1\n"
        ")\n"
        "x_line = np.linspace(core_df['prev_quarter_spend'].min(),\n"
        "                     core_df['prev_quarter_spend'].max(), 100)\n"
        "y_line = slope * x_line + intercept\n"
        "ax.plot(x_line, y_line, color=VISA_NAVY, lw=2.5)\n"
        "ax.fill_between(x_line, y_line - 900, y_line + 900, alpha=0.20)"
    )
    add_code_panel(s, "COLAB CODE — CELL 6 (UNCERTAINTY BAND)", code3, 0.50, 1.20, 6.20, 3.05, code_size=8.4)

    add_panel_card(s, 0.50, 4.40, 6.20, 1.56, "WHY FILTER < $16,000 HERE?", [
        ("Clean Visual:", "Excludes the 10 extreme spend anomalies ($20.4K–$30.3K) so learners see the core linear relationship (r = 0.9718) before Module 3–4 outlier clinics.")
    ], accent=GOLD, title_color=NAVY, body_size=9.8)

    add_fitted_picture(s, f"{CHARTS}/m1_chart_predictive_uncertainty.png", 6.90, 1.20, 5.93, 3.22)

    add_panel_card(s, 6.90, 4.58, 5.93, 1.38, "CELL 6 KEY OUTPUTS", [
        ("Core Correlation:", "r = 0.9718 (vs r = 0.7656 when 10 outliers are included!)."),
        ("Fitted Slope:", "ŷ = $948 + 1.15 × prev_quarter_spend.")
    ], accent=TEAL, body_size=9.8)

    add_callout(s, "BRIDGE TO MODULE 3 & 5",
                "Notice how removing just 10 outliers jumps Pearson r from 0.7656 to 0.9718! In Module 3 we quantify that exact distortion, and in Module 5 we predict next_quarter_spend with Lasso R² = 0.9811.",
                style="teal")
    add_footer(s, 31)
    set_notes(s, "48:00–51:00 | Live Cloud Lab: Cells 5–6",
              "Run Cell 5 to print the 7-module roadmap DataFrame, then run Cell 6 to generate this scatter plot. Notice how Cell 6 isolates core_df (<$16,000) to avoid the 10 anomalies squeezing the plot scale.",
              "Point from the np.polyfit code directly to the Navy trendline and Gold ±$900 uncertainty band.",
              "Ask: 'What happened to Pearson r when those 10 anomalies were removed—and why?' (0.7656 jumped to 0.9718!)")

    # =========================================================================
    # SLIDE 32: LIVE CLOUD LAB WALKTHROUGH 4 — CELL 7 GUIDED PRACTICE LAB
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CLOUD LAB WALKTHROUGH • CELL 7", "Hands-On Practice Lab: VP of Risk Ad-Hoc Requests", "LAB 32/35", badge_bg=TEAL, badge_fg=WHITE)

    code4 = (
        "# Cell 7 — VP of Risk Guided Practice Solution\n"
        "cross_border_share = transactions_df['is_cross_border'].mean() * 100\n"
        "cat_volume = (\n"
        "    transactions_df.groupby('merchant_category')['txn_amount']\n"
        "    .sum().sort_values(ascending=False)\n"
        ")\n"
        "print(f'1. Cross-Border Share: {cross_border_share:.2f}%')\n"
        "print(f'2. Top Category: {cat_volume.index[0]} (${cat_volume.iloc[0]:,.2f})')"
    )
    add_code_panel(s, "COLAB CODE — CELL 7 (PRACTICE LAB)", code4, 0.50, 1.20, 6.20, 2.75, code_size=8.6)

    add_panel_card(s, 0.50, 4.10, 6.20, 1.86, "VERIFIED LAB ANSWERS (1 & 2)", [
        ("1. Cross-Border Share:", "14.22% of 6,000 transactions (853 foreign-currency txns)."),
        ("2. Top Category:", "Groceries ($131,573.26 across 1,511 txns), ahead of Dining ($117,365.86) and E-Commerce ($111,008.96).")
    ], accent=TEAL, body_size=9.8)

    headers = ["VP Request (Part 3)", "Correct Task Classification"]
    rows = [
        ["Request A: 'What was our total Dining spend last quarter?'", "Descriptive Analytics (Historical sum = $117,365.86)"],
        ["Request B: 'Predict exact next-quarter spend for APEX-10042.'", "Predictive — Regression (Continuous dollar output)"],
        ["Request C: 'Flag whether APEX-10042 will default on their card.'", "Predictive — Classification (Binary Good/Bad output)"],
    ]
    add_styled_table(s, headers, rows, left=6.90, top=1.20, width=5.93, height=4.76,
                     col_widths=[3.05, 2.88], font_size=9.6)

    add_callout(s, "FACILITATOR DEBRIEF CHECK",
                "Give learners 3 minutes to compute Requests 1–3 independently before scrolling down to the reference solution. Verify everyone hits exactly 14.22% and Groceries ($131,573.26).",
                style="gold")
    add_footer(s, 32)
    set_notes(s, "51:00–54:00 | Live Cloud Lab: Cell 7 Practice",
              "Here is our live 3-minute hands-on challenge from Apex Bank's VP of Risk. Learners compute cross-border share, rank merchant categories by dollar volume, and classify three business prompts.",
              "Verify 14.22% and Groceries ($131,573.26) in the bottom-left panel, then walk Requests A, B, and C on the right.",
              "Ask: 'Which request had NO machine learning at all—A, B, or C?' (Request A: total Dining spend last quarter is purely Descriptive!)")

    # =========================================================================
    # SLIDE 33: 4 BANKING PITFALLS & SR 11-7 / ECOA GUARDRAILS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • GOVERNANCE & RISK GUARDRAILS", "Four Deadly Banking Analytics Pitfalls & How to Prevent Them", "CORE 33/35")

    pitfalls = [
        ("PITFALL 1: DASHBOARD-AS-PREDICTION", [
            ("Trap:", "Marketing a historical BI scorecard of last quarter's defaults as a 'Predictive Risk Engine'."),
            ("Prevention:", "Enforce strict maturity taxonomy: past summaries = Descriptive; forward out-of-sample scores = Predictive.")
        ], NAVY),
        ("PITFALL 2: SELLING 'GUARANTEED' FORECASTS", [
            ("Trap:", "Quoting a point forecast ($4,250) without error margins or confidence bands."),
            ("Prevention:", "Always pair predictions with holdout RMSE/MAPE and probability calibration (72% default likelihood).")
        ], GOLD),
        ("PITFALL 3: TARGET LEAKAGE (LOOK-AHEAD BIAS)", [
            ("Trap:", "Feeding next_quarter_spend or post-default collections flags into current X—yielding fake 99% accuracy."),
            ("Prevention:", "Audit timestamps during CRISP-DM Phase 3: every predictor X must exist strictly BEFORE decision time.")
        ], RED),
        ("PITFALL 4: FAIR-LENDING & ECOA BLIND SPOTS", [
            ("Trap:", "Deploying black-box features or demographic proxies that cause disparate impact without Adverse Action reasons."),
            ("Prevention:", "Exclude protected attributes, screen proxies, and preserve SR 11-7 / ECOA SHAP reason codes (Module 6).")
        ], TEAL),
    ]
    for i, (pt, pi, pa) in enumerate(pitfalls):
        col = i % 2; row = i // 2
        add_panel_card(s, 0.50 + col * 6.26, 1.18 + row * 2.40, 6.07, 2.22, pt, pi,
                       accent=pa, title_color=NAVY if pa == GOLD else pa, body_size=10.0)

    add_callout(s, "REGULATED BANKING STANDARD (SR 11-7 / ECOA)",
                "A model that achieves 92% accuracy via target leakage or violates fair-lending explainability rules is WORSE than useless—it exposes Apex National Bank to regulatory enforcement.",
                style="red")
    add_footer(s, 33)
    set_notes(s, "54:00–56:00 | Pitfalls & Governance Guardrails",
              "Before we wrap Hour 1, lock in these four career-saving guardrails. Every one of these four pitfalls occurs regularly in real financial institutions—especially Pitfall 3 (target leakage) and Pitfall 4 (failing ECOA adverse-action explainability).",
              "Highlight the 4 guardrail cards in a 2×2 grid.",
              "Ask: 'If your model hits 99.4% test accuracy on your very first run in Python, should you celebrate or suspect Pitfall 3 Target Leakage?' (Suspect leakage immediately!)")

    # =========================================================================
    # SLIDE 34: CERTIFICATION CHECKPOINT — VERIFIED Q&As
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • CERTIFICATION CHECKPOINT", "Competency Audit: Validated Certification Questions (Q01, Q02 & Q1.3)", "CERT CHECK 34/35", badge_bg=RED, badge_fg=WHITE)

    qs = [
        ("Q01 (BANK Q13) — WHAT IS NOT TRUE ABOUT PREDICTIVE ANALYTICS?", [
            ("(A)", "Uses models like regression, decision trees, etc. [TRUE]"),
            ("(B)", "Used in describing the past data that is available. [FALSE — ANSWER!]"),
            ("(C)", "Used to predict future outcomes and trends. [TRUE]"),
            ("(D)", "Does not tell you what will surely happen in the future. [TRUE]"),
            ("Rationale:", "Describing past data is Descriptive Analytics, not Predictive.")
        ], RED),
        ("Q02 (BANK Q6) — PREDICTIVE ANALYTICS APPLICATIONS", [
            ("(A)", "Translating voice to text for mobile messaging [YES]"),
            ("(B)", "Investment portfolio development [YES]"),
            ("(C)", "Weather forecasts [YES]"),
            ("(D)", "All of the mentioned applications [CORRECT ANSWER!]"),
            ("Rationale:", "All 3 forecast probable outcomes from features under uncertainty.")
        ], NAVY),
        ("Q1.3 — SUPERVISED TASK FRAMING ON VISA × APEX", [
            ("Goal 1:", "Predict continuous dollar spend next quarter."),
            ("Goal 2:", "Predict whether cardholder will default (Yes/No)."),
            ("Answer:", "(B) Regression for spend; Classification for default."),
            ("Rationale:", "Continuous USD = Regression (Mod 5); Binary class = Classification (Mod 6).")
        ], TEAL),
    ]
    for i, (qt, qi, qa) in enumerate(qs):
        add_panel_card(s, 0.50 + i * 4.18, 1.18, 3.97, 4.78, qt, qi, accent=qa, body_size=9.7)

    add_callout(s, "29-QUESTION CERTIFICATION BENCHMARK",
                "Passing requires >= 80% (24 / 29 correct) in 35 minutes at the end of Module 7. Mastering Module 1 locks in 2 foundational points immediately.",
                style="gold")
    add_footer(s, 34)
    set_notes(s, "56:00–58:30 | Certification Checkpoint",
              "Let's run three rapid certification checks matching 29Q_Certification_Bank.docx. Pause after reading each prompt before confirming the rationale.",
              "Point across Q01 (Option B is NOT true), Q02 (Option D All of the mentioned), and Q1.3 (Option B Regression for spend, Classification for default).",
              "Ask the room to vote A, B, C, or D aloud for Q01 before clicking to explain why (B) describes Descriptive Analytics.")

    # =========================================================================
    # SLIDE 35: MODULE 1 WRAP-UP & BRIDGE TO MODULE 2
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "MODULE 1 • WRAP-UP & NEXT SESSION", "Hour 1 Complete: Ready for Python, NumPy, Pandas & Viz (4 Hours)", "CORE 35/35")

    add_kpi_card(s, 0.50, 1.18, 2.93, 1.32, "ECONOMIC ANCHOR", "$3,850,911.53", "1.85% fee ($71.2K) vs $5K default", NAVY)
    add_kpi_card(s, 3.63, 1.18, 2.93, 1.32, "RISK HOTSPOT", "41.57% Def", "Visa Platinum vs Infinite 6.87%", RED)
    add_kpi_card(s, 6.76, 1.18, 2.93, 1.32, "PROCESS CHARTER", "CRISP-DM", "Phase 3 Data Prep = 40%–50% effort", GOLD, val_color=NAVY)
    add_kpi_card(s, 9.89, 1.18, 2.94, 1.32, "LAB STATUS", "seed=42 Live", "4 tables verified (9 NaNs, 4 dormant)", TEAL)

    add_panel_card(s, 0.50, 2.70, 6.07, 3.24, "WHAT WE ACCOMPLISHED IN MODULE 1", [
        ("1. Unified Banking Story:", "Connected Visa network rails to Apex National Bank's issuing P&L."),
        ("2. Maturity & Uncertainty:", "Separated backward-looking Descriptive KPIs from probabilistic Predictive forecasts (r = 0.9718 ± band)."),
        ("3. Problem Framing:", "Mapped CFO (Mod 5), CRO (Mod 6), and CMO (Mod 7) mandates cleanly."),
        ("4. Cloud Verification:", "Executed Notebook 01 with zero local installs.")
    ], accent=NAVY, body_size=10.0)

    add_panel_card(s, 6.76, 2.70, 6.07, 3.24, "NEXT UP: MODULE 2 (4 HOURS • 12 EXAM ITEMS)", [
        ("Notebook:", "02_Python_NumPy_Pandas_Viz.ipynb"),
        ("Core Stack:", "Python → NumPy ndarrays → Pandas DataFrames → Matplotlib/Seaborn → Scikit-Learn."),
        ("Key Syntax Traps:", ".size vs .size() TypeError, reshape() vs resize(), .astype() vs .dtype, df.isnull().sum()."),
        ("Data Discovery:", "Catch 1,000 → 996 inner-join drop and plot 10 Boxplot spend fliers >$18,000.")
    ], accent=TEAL, body_size=10.0)

    add_callout(s, "CLOSING REFLECTION PROMPT",
                "Module 1 established WHAT happened ($3.85M spend, 30.80% default). In Module 2, you take direct control of Python, NumPy, and Pandas to wrangle, merge, and visualize the raw ledgers!",
                style="teal")
    add_footer(s, 35)
    set_notes(s, "58:30–60:00 | Module 1 Wrap-Up & Bridge to Module 2",
              "Congratulations on completing Module 1! We locked down Four-Party economics, proved why predictive analytics is probabilistic, mapped CRISP-DM, and verified our seed=42 cloud lab. Next up in Module 2 (4 hours), we master the 5-library Python stack covering 12 of the 29 exam competencies.",
              "Point across the 4 summary KPIs and the right-hand Module 2 preview box.",
              "Ask: 'What is ONE business question about Apex National Bank you are most excited to investigate when we open the raw tables in Module 2?'")
