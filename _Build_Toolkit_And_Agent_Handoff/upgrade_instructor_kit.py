import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
import docx_theme as T


def _add_say_show_ask_block(doc, header_title, say_txt, show_txt, ask_txt):
    header_title = header_title.replace("`", "")
    say_txt = say_txt.replace("`", "")
    show_txt = show_txt.replace("`", "")
    ask_txt = ask_txt.replace("`", "")
    tbl = doc.add_table(rows=4, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header spanning 2 cols
    c0 = tbl.cell(0, 0).merge(tbl.cell(0, 1))
    c0.width = Inches(7.14)
    T.set_cell_shading(c0, T.NAVY_HEX)
    T.set_cell_margins(c0, top=85, bottom=85, left=120, right=120)
    T.set_cell_borders(c0, top=(8, T.NAVY_HEX), bottom=(12, T.VISA_GOLD_HEX), left=None, right=None)
    T.set_row_cant_split(tbl.rows[0])
    T.set_row_header(tbl.rows[0])
    p = c0.paragraphs[0]
    p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
    T.format_run(p.add_run(header_title), size=9.4, bold=True, color=T.RGB_WHITE)

    cue_rows = [
        ("SAY (In the Room)", say_txt, "EEF2FF", T.NAVY_HEX, T.RGB_NAVY_DARK),
        ("SHOW (Screen & Code)", show_txt, "F0FDFA", T.TEAL_HEX, T.RGB_TEAL),
        ("ASK (Room Check)", ask_txt, "FFFBEB", T.GOLD_HEX, T.RGB_GOLD_DARK),
    ]
    for r_i, (tag, body, bg, accent_hex, tag_rgb) in enumerate(cue_rows, 1):
        row = tbl.rows[r_i]
        T.set_row_cant_split(row)
        c_tag, c_body = row.cells[0], row.cells[1]
        c_tag.width = Inches(1.55); c_body.width = Inches(5.59)
        c_tag.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        c_body.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

        T.set_cell_shading(c_tag, bg)
        T.set_cell_shading(c_body, "FFFFFF" if r_i % 2 == 1 else T.ZEBRA_HEX)
        T.set_cell_margins(c_tag, top=80, bottom=80, left=110, right=90)
        T.set_cell_margins(c_body, top=80, bottom=80, left=115, right=115)
        b_bot = (8, T.NAVY_HEX) if r_i == 3 else (4, "E2E8F0")
        T.set_cell_borders(c_tag, top=(4, "E2E8F0"), left=(18, accent_hex), bottom=b_bot, right=None)
        T.set_cell_borders(c_body, top=(4, "E2E8F0"), left=None, bottom=b_bot, right=None)

        pt = c_tag.paragraphs[0]; pt.paragraph_format.space_before = Pt(0); pt.paragraph_format.space_after = Pt(0)
        T.format_run(pt.add_run(tag), size=8.6, bold=True, color=tag_rgb)
        pb = c_body.paragraphs[0]; pb.paragraph_format.space_before = Pt(0); pb.paragraph_format.space_after = Pt(0)
        pb.paragraph_format.line_spacing = 1.14
        T.format_run(pb.add_run(body), size=9.1, color=T.RGB_SLATE)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0); sp.paragraph_format.space_after = Pt(4)


def build_master_binder():
    doc = Document()
    T.set_page_margins(doc, top=0.60, bottom=0.60, left=0.65, right=0.65)
    T.set_header_footer(
        doc,
        "VISA × APEX NATIONAL BANK  |  Facilitator Master Binder (Modules 1–7)",
        "Visa × Apex National Bank — Instructor Delivery Binder (Google Slides & Colab)",
    )
    T.add_chapter_banner(
        doc,
        "FACILITATOR MASTER BINDER  •  16-HOUR DELIVERY KIT",
        "Instructor Run-of-Show & Live Cues (Modules 1–7)",
        "Natural Solution Architect cues paired with Mod1_50Slides–Mod7_50Slides (Google Slides) and Cloud Notebooks 01–07.",
        bg_hex=T.NAVY_DARK_HEX,
    )

    T.add_section_heading(doc, "1. Two-Day Master Schedule & Live Anchor Numbers", space_before=6)
    T.add_styled_table(
        doc,
        ["Block", "Slide Deck & Notebook", "Duration", "Key Figures to Anchor in the Room (seed=42)"],
        [
            ["Day 1 • 09:00", "Mod1_50Slides  |  01_Intro", "60m", "$3.85M trailing spend  |  1.85% fee ($71.2K) vs $5K default ($270K)  |  Platinum 41.6% vs Infinite 6.9%"],
            ["Day 1 • 10:10", "Mod2_50Slides  |  02_Python", "240m", "Pandas built on NumPy  |  .size vs .size()  |  inner join drops 4 dormants (1,000→996)  |  10 boxplot outliers"],
            ["Day 1 • 15:25", "Mod3_50Slides  |  03_Stats", "60m", "Mean $3,851 vs Med $2,964  |  Range +120% vs IQR +3.5%  |  util r=-0.559  |  spend collinear r=0.999"],
            ["Day 1 • 16:30", "Mod4_50Slides  |  04_EDA", "120m", "9 NaNs (0.9%, med 26.83%)  |  IQR $7,763 hurts VIPs vs P99 $13,899  |  A34 81.0% Good (χ²=38.5)"],
            ["Day 2 • 09:00", "Mod5_50Slides  |  05_Reg", "120m", "Simple R²=0.764 → Multi R²=0.945 ($761) → Lasso R²=0.981 ($447 RMSE, VIF=14.17 cured)"],
            ["Day 2 • 11:15", "Mod6_50Slides  |  06_Class", "240m", "LogReg AUC=0.846  |  p≥0.80 cuts loss 49% ($133K→$67.7K)  |  DT 100%→70.8%  |  RF 82.0% Acc"],
            ["Day 2 • 16:30", "Mod7_50Slides  |  07_Seg", "120m", "K=4 Sil=0.579, ARI=0.992  |  Ward ARI=0.979  |  Revolvers 74.7% vs Affluent 7.3% def  |  PSI >0.25"],
        ],
        col_widths=[1.05, 1.85, 0.72, 3.52],
        font_size=8.6,
    )

    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod1/m1_chart_asymmetric_pnl.png",
        "Visual Hook for Hour 1: Start Day 1 here—$5,000 bad approval wipes out interchange on $270,270 of healthy volume.",
        width_in=6.4,
    )

    T.add_section_heading(doc, "2. Module-by-Module Room Cues (Human Solution Architect Cadence)")
    cues = [
        ("MODULE 1 (1 Hr) — Opening Hook, Four-Party P&L & CRISP-DM",
         "Don't open with Python imports—open with P&L stakes. One $5,000 default wipes out $270,270 of card swipes. Draw a clean line between historical reporting (Descriptive) and estimating future risk under uncertainty (Predictive).",
         "Open Mod1_50Slides (Google Slides) and run Cell 1 & Cell 4 of 01_Intro_Visa_Apex_Blueprint.ipynb ($3.85M total, Platinum 41.57% default).",
         "'Wait—can predictive analytics guarantee what one single customer will spend next Tuesday?' (No—it improves expected portfolio decisions under uncertainty.)"),
        ("MODULE 2 (4 Hrs) — Python, NumPy, Pandas Joins & Visuals",
         "Remind anyone coming from Excel why Pandas builds cleanly on NumPy C-arrays. Pause on four real-world errors everyone hits once: arr.size() parentheses crash, resize() mutating in place, inner joins dropping 4 quiet customers, and mixing .dtype vs .astype().",
         "Mod2_50Slides + 02_Python_NumPy_Pandas_Viz.ipynb Cells 2–10. Zoom into the 10 outlier dots past $18K on the Boxplot.",
         "'Quick room check: you want to spot spend anomalies across Classic, Platinum, Signature, and Infinite in one visual—which chart do you pull first?' (Boxplot.)"),
        ("MODULE 3 (1 Hr) — Skewed Spend, Spread & Collinearity",
         "Ask the CFO puzzle: why does Average spend say $3,851 while a typical customer spends $2,964? Ten anomalies pulled the Mean up $887 and doubled Range (+120%) while IQR barely moved (+3.5%). Point ahead to the r = 0.999 redundant spend column.",
         "Mod3_50Slides + 03_Descriptive_Stats_Portfolio.ipynb Heatmap (`r=-0.559` Utilization vs GoodBad, bounded in `[-1, +1]`).",
         "'If a slide deck claims correlation r = +1.25, what should you say in the meeting?' (Stop right there—Pearson r lives strictly inside [-1, +1].)"),
        ("MODULE 4 (2 Hrs) — 9 NaNs, Tier-Aware P99 Cap & A34 Bureau Trap",
         "Kill the instinct to fill missing utilization with 0—0% makes an unverified borrower look debt-free! Then spring the Infinite VIP trap: global IQR ($7,763) chops 74% of your best VIP spenders, while P99 ($13,899) isolates just the 10 broken anomalies.",
         "Mod4_50Slides + 04_Diagnostic_EDA_FeatureEng.ipynb showing A34 (81.0% Good) and leak-free Pipeline scaling.",
         "'Why keep CreditHistory as One-Hot columns (`drop='first'`) instead of numbering A30..A34 as 0 to 4?' (Because A34 beats A30—bureau codes aren't linear.)"),
        ("MODULE 5 (2 Hrs) — Regression Forecast, VIF & Lasso Selection",
         "Walk the error curve down: Simple OLS ($1,578 RMSE) → Multiple OLS ($761 RMSE) → scaled Lasso α=25 ($447 RMSE, R²=0.981). Call out VIF=14.17 on avg_monthly_spend and explain why WAPE replaces MAPE whenever real books carry $0 dormant months.",
         "Mod5_50Slides + 05_Spend_Forecasting_Regression.ipynb running RidgeCV/LassoCV cleanly inside StandardScaler Pipelines.",
         "'Which penalty actually pushes useless or duplicate features all the way to exact zero—Ridge or Lasso?' (Lasso L1.)"),
        ("MODULE 6 (4 Hrs) — Classification, Cutoffs & SR 11-7 Governance",
         "Sketch the 2×2 Confusion Matrix on the whiteboard first (`Good=1, Bad=0`) so FP = approving a $5K default never gets flipped. Show shifting LogReg cutoff from 0.50 → 0.80 cuts holdout loss 49% ($133K→$67.7K), and contrast Unpruned DT (100%→70.8%) against Random Forest (82%).",
         "Mod6_50Slides + 06_Default_Risk_Classification.ipynb ROI sweep + SHAP ECOA adverse-action translation table + 70/30 calibration curve.",
         "'Suppose Random Forest hits 82% accuracy but drops an applicant without telling Risk WHY—does that pass SR 11-7 / ECOA?' (Never without TreeSHAP reason codes!)"),
        ("MODULE 7 (2 Hrs) — K=4 Personas, CMO Simulation & Phase 6 Drift",
         "Quarantine GoodBad strictly before calling KMeans. Prove unscaled spend wrecks ARI (0.548→0.992), explain why K=2 (Sil=0.623) dangerously mixes Revolvers with Dormants, run the 25-min pitch simulation, and close with Monthly PSI (>0.25 retrain) & 10% holdouts.",
         "Mod7_50Slides + 07_Cardholder_Segmentation.ipynb + Mod7_Capstone_Brief_Rubric.docx.",
         "'To Team 3 (High-Util Revolvers): your cluster spends $2,590—why would pitching a 5x points bonus get rejected immediately by CRO?' (74.7% default risk!)"),
    ]
    for h, s_txt, sh_txt, a_txt in cues:
        _add_say_show_ask_block(
            doc,
            h.replace("`", ""),
            s_txt.replace("`", ""),
            sh_txt.replace("`", ""),
            a_txt.replace("`", ""),
        )

    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod6/mod6_sigmoid_and_pnl.png",
        "Visual Hook for Day 2 Risk Block: Cutoff 0.50 → 0.80 cuts expected credit losses 49% ($65,500 saved on n=250 holdout).",
        width_in=5.2,
    )

    T.add_callout_box(
        doc,
        "DAY-END OPS CHECKLIST  •  KEEP IT LIGHT",
        "• T-3 Days: Send Pre-Flight note from Onboarding_Troubleshooting_Kit.docx (Colab + Jupyter.org backup).\n"
        "• Hour 15: Hand out Mod7_Capstone_Brief_Rubric.docx for the 25-minute boardroom simulation.\n"
        "• Final 35 Mins: Run 29Q_Certification_Bank.docx (Part I closed-book) or load 29Q_Certification_Bank_LMS.csv (pass mark ≥ 80% = 24/29).",
        style="teal",
    )

    out_path = "/home/antigravity/work/docx_out/Master_Instructor_Binder_Mod1_Mod7.docx"
    doc.save(out_path)
    print(f"Saved {out_path}")


def build_phase1_playbook():
    doc = Document()
    T.set_page_margins(doc, top=0.60, bottom=0.60, left=0.65, right=0.65)
    T.set_header_footer(
        doc,
        "VISA × APEX NATIONAL BANK  |  Module 1 Facilitator Playbook (Hour 1)",
        "Module 1 Facilitator Guide — Companion to Mod1_50Slides",
    )
    T.add_chapter_banner(
        doc,
        "PHASE 1 FACILITATOR PLAYBOOK  •  HOUR 1 OF 16",
        "Module 1: Payment Economics, CRISP-DM & Problem Framing",
        "60-minute practical delivery script aligned to Mod1_50Slides (Google Slides) and 01_Intro_Visa_Apex_Blueprint.ipynb.",
        bg_hex=T.NAVY_HEX,
    )

    T.add_section_heading(doc, "1. Five-Minute Room Setup", space_before=6)
    T.add_styled_table(
        doc,
        ["Check", "Before Learners Log In", "Quick Fallback"],
        [
            ["Notebook Warm", "Open 01_Intro_Visa_Apex_Blueprint.ipynb in Colab and run Cell 1 once.", "Use https://jupyter.org/try-jupyter/lab/ (zero login needed)."],
            ["Projector Readability", "Set browser zoom 125%–135%; collapse Colab left file pane.", "Project Mod1_50Slides cleanly in browser fullscreen."],
            ["Three Numbers Cold", "$3.85M trailing spend  |  30.8% default  |  Platinum 41.57% vs Infinite 6.87%.", "Cell 3 prints all three live during Step 2."],
        ],
        col_widths=[1.45, 3.25, 2.44],
        font_size=8.9,
    )

    T.add_section_heading(doc, "2. Live 60-Minute Delivery Flow")
    blocks = [
        ("[00:00 – 08:00  |  8m]  Open With Apex's Real P&L Stake",
         "Tell the room straight: no iris flowers or Titanic datasets here. Today we work one live Visa × Apex issuing book across all 16 hours—starting with the math that wakes executives up: one $5,000 charge-off wipes out interchange from $270,270 of good purchases.",
         "Mod1_50Slides Slides 1–4 + Asymmetric P&L card.",
         "'In your day job, what bleeds a card portfolio faster—losing a traveler to a rival card, or letting a $5,000 revolver default slip through?'"),
        ("[08:00 – 20:00  |  12m]  Descriptive vs. Predictive Under Uncertainty",
         "Contrast backward reporting (Descriptive: 'what cleared last quarter?') with forward modeling (Predictive: 'what happens next?'). Cover weather forecasts, investment portfolios, and voice-to-text, hammering one rule: predictive models give odds, never 100% certainty.",
         "Mod1_50Slides Slides 7–11 (Analytics Maturity Ladder).",
         "'Quick poll: True or False—Predictive analytics is primarily used to summarize historical portfolio tables?' (False!)"),
        ("[20:00 – 32:00  |  12m]  Why Most Models Die in Notebooks (CRISP-DM)",
         "Explain why 60%+ of enterprise models never hit production: not broken syntax, but solving the wrong question or skipping data hygiene. Point ahead to how Phase 3 Data Prep eats 40–50% of real banking sprint time.",
         "Mod1_50Slides Slides 14–16 (6-Phase CRISP-DM Loop).",
         "'Why do data cleanup and leakage checks take half your week while fitting XGBoost or Logistic takes 15 minutes?'"),
        ("[32:00 – 42:00  |  10m]  3-Question Litmus Test (Problem Framing)",
         "Put vague stakeholder asks on screen and force learners to pick Task + Metric: continuous dollar/numeric target → Regression; binary category → Classification; zero label → Clustering.",
         "Mod1_50Slides Slides 18–20 (Framing Decision Matrix).",
         "Rapid-fire check: 'Forecast income?' (Reg), 'Flag spam/churn?' (Class), 'Group spend habits?' (Cluster)."),
        ("[42:00 – 54:00  |  12m]  Cloud Lab Kickoff (`01_Intro_Visa_Apex_Blueprint.ipynb`)",
         "Have everyone open Colab / Jupyter.org and run Cells 1–7. Celebrate zero CSV setup bugs; verify $3,850,911.53 spend and highlight the Platinum (41.57%) vs Infinite (6.87%) contrast.",
         "Cell 3 tier printout + Cell 6 spend uncertainty plot.",
         "'Confirm in chat: did everyone see 1,000 cardholders, 9 NaNs in bureau_snapshot_df, and Groceries leading at $131,573?'"),
        ("[54:00 – 60:00  |  6m]  Wrap & Bridge to Python Stack",
         "Hit Q1–Q4 certification checks cleanly, tease Module 2's Python/Pandas traps, and hand off smoothly into Hour 2.",
         "Mod1_50Slides Slides 31–33 (Q1–Q4 recap).",
         "'Which card tier will you watch closest once we start cleaning bureau features—Classic or Platinum?'"),
    ]
    for h, sa, sh, ak in blocks:
        _add_say_show_ask_block(doc, h, sa, sh, ak)

    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod1/m1_chart_tier_dual.png",
        "Classroom Reference Anchor: Share this side-by-side tier comparison right before breaking from Hour 1.",
        width_in=6.3,
    )

    T.add_section_heading(doc, "3. Honest Answers to Room Questions")
    T.add_styled_table(
        doc,
        ["What Analysts Often Ask", "Grounded Solution Architect Reply"],
        [
            ["Isn't voice-to-text NLP / Deep Learning, not classic Predictive Analytics?", "Fair point—in specialist AI orgs it sits under Speech/NLP, yet mathematically the decoder still predicts the next probable token from noisy audio features, so foundational curricula group it here."],
            ["Why train on synthetic seed=42 instead of live card tables?", "Live card tables hit PCI-DSS walls and external downloads break on bank proxies. Embedding load_visa_apex_data(seed=42) inside Cell 1 gives identical deterministic numbers on every laptop."],
            ["Why is default 30.8% when real prime books run 2–5%?", "Balanced ~70/30 samples give classifiers enough defaults to learn strong boundaries (just like UCI German Credit); in Module 6 we apply exact Bayes prior-odds recalibration to translate back to a 95/5 portfolio."],
        ],
        col_widths=[2.35, 4.79],
        font_size=8.9,
    )

    out_path = "/home/antigravity/work/docx_out/Phase1_Module1_Facilitator_Playbook.docx"
    doc.save(out_path)
    print(f"Saved {out_path}")


def build_phase2_playbook():
    doc = Document()
    T.set_page_margins(doc, top=0.60, bottom=0.60, left=0.65, right=0.65)
    T.set_header_footer(
        doc,
        "VISA × APEX NATIONAL BANK  |  Module 2 Facilitator Playbook (Hours 2–5)",
        "Module 2 Facilitator Guide — Companion to Mod2_50Slides",
    )
    T.add_chapter_banner(
        doc,
        "PHASE 2 FACILITATOR PLAYBOOK  •  HOURS 2–5 OF 16",
        "Module 2: Python, NumPy, Pandas & Executive Charts",
        "240-minute hands-on delivery script aligned to Mod2_50Slides (Google Slides) and 02_Python_NumPy_Pandas_Viz.ipynb.",
        bg_hex=T.NAVY_HEX,
    )

    T.add_section_heading(doc, "1. 4-Hour Session Pacing", space_before=6)
    T.add_styled_table(
        doc,
        ["Block", "Window", "Notebook Cells & Core Skills", "Exam Coverage"],
        [
            ["Hour 1", "000–055 (+5m)", "5-library stack architecture + Python dicts, loops & fee functions (Cells 1–2)", "Pandas on NumPy (Q3, Q14)"],
            ["Hour 2", "060–110 (+10m)", "NumPy vectorization, .size vs .size() trap, reshape vs resize, astype (Cells 3–4)", ".size (Q5), reshape (Q4), astype (Q6)"],
            ["Hour 3", "120–175 (+5m)", "Scores/NaN audit, loc/iloc filtering, left merge vs inner join 996 (Cells 5–7)", "NaN (Q10), isnull (Q9), joins (Q7–Q8)"],
            ["Hour 4", "180–240", "Matplotlib & Seaborn Line, Scatter, Boxplot outliers & Capstone Cell 11", "Line (Q11), Scatter (Q12), Boxplot (Q13)"],
        ],
        col_widths=[0.75, 1.25, 3.34, 1.80],
        font_size=8.8,
    )

    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod2/mod2_5lib_stack.png",
        "Visual Anchor for Hour 2: Keep coming back to how Pandas and Scikit-Learn rest cleanly on NumPy C-arrays.",
        width_in=6.2,
    )

    T.add_section_heading(doc, "2. Hour-by-Hour Coaching Script")
    blocks2 = [
        ("Hour 1 [00:00–00:55] — Core Python Rules Inside `calculate_visa_interchange`",
         "Don't dwell on academic Python trivia—show why banks wrap tier fee dicts and risk priority branches inside clean functions (`High Risk` before `Medium Risk`) instead of copy-pasting formula spaghetti across 20 cells.",
         "Mod2_50Slides Slides 4–11 + live edit Cell 2 (`late_payments=2` flips account to High Risk).",
         "'Call calculate_visa_interchange(5000, \"Visa Classic\", False)—what revenue pool lands at Apex?' ($72.50.)"),
        ("Hour 2 [01:00–01:50] — NumPy Speed, `.size` Trap & Non-Destructive `reshape()`",
         "Run YoY portfolio growth `(2026 - 2025) / 2025` vectorized with zero loops. Deliberately highlight `arr.size` vs `arr.size()` TypeError so nobody forgets attributes omit parentheses, and show `reshape(4, 3)` leaves the source untouched while `resize()` mutates in place.",
         "Mod2_50Slides Slides 13–19 + Cell 3 `TypeError` trace + Cell 4 Q1–Q4 matrix.",
         "'If `qtr_matrix` has shape `(4, 3)`, what do `qtr_matrix.shape` and `qtr_matrix.size` return—and what explodes on `.reshape(4, 4)`?'"),
        ("Hour 3 [02:00–02:55] — Pandas Joins (`1,000 → 996`), `NaN` Audits & Float Upcasting",
         "Walk the 10-row `Scores` lab cleanly (`df.isnull()` boolean table vs `.isnull().sum()` column counts). Then run Cell 7 side-by-side: `how='left'` retains all 1,000 Apex cardholders while an accidental `inner join` quietly deletes 4 dormant accounts!",
         "Mod2_50Slides Slides 20–26 + Cell 6 isolating 79 high-risk Platinum cards (>75% util).",
         "'Why did left-joining Q1 transaction counts turn integers into `5.0` floats?' (Because those 4 dormant cards got `NaN`, forcing float64!)"),
        ("Hour 4 [03:00–04:00] — Chart Selection Discipline & Cell 11 Capstone",
         "Lay out clear chart rules: sequential time → Line Chart (`$58.5K→$78.7K`), two continuous columns → Scatter Plot, catching anomalies across tiers → Boxplot (spotting 10 outliers past $18K). Give learners 12 minutes on Capstone Cell 11 before debrief.",
         "Mod2_50Slides Slides 27–33 + Cells 8–11 live outputs.",
         "'Looking at Classic's $30,335 spike in the Boxplot, would you trust Classic's mean spend tomorrow without investigating?'"),
    ]
    for h, sa, sh, ak in blocks2:
        _add_say_show_ask_block(doc, h, sa, sh, ak)

    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod2/mod2_null_audit.png",
        "Hour 3–4 Audit Check: Exact 9 NaNs in credit_utilization_pct and 10 extreme spend outliers resolved cleanly in Python.",
        width_in=6.2,
    )

    T.add_callout_box(
        doc,
        "15-SECOND CLASSROOM FIXES",
        "• `NameError: cardholders_df`: Colab reset over lunch → Runtime -> Run before (Ctrl+F8) restores state in 6 seconds.\n"
        "• `TypeError` on `arr.size()`: Explain `.size/.shape/.dtype` are stored properties (no `()`), whereas `reshape()` / `astype()` are methods.",
        style="gold",
    )

    out_path = "/home/antigravity/work/docx_out/Phase2_Module2_Facilitator_Playbook.docx"
    doc.save(out_path)
    print(f"Saved {out_path}")


if __name__ == "__main__":
    build_master_binder()
    build_phase1_playbook()
    build_phase2_playbook()
