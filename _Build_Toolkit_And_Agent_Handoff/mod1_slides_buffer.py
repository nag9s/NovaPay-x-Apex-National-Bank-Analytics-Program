from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx_theme import (
    NAVY, NAVY_DARK, NAVY_MID, GOLD, TEAL, RED, NEUTRAL_BG, WHITE, SLATE, MUTED, BORDER,
    FONT_MAIN, add_blank_slide, add_header, add_footer, add_callout,
    add_kpi_card, add_panel_card, add_chevron_flow, add_styled_table, add_code_panel,
    add_fitted_picture, set_notes
)

CHARTS = "/home/antigravity/work/charts_mod1"


def build_buffer_slides(prs, M):
    # =========================================================================
    # SLIDE 36: BUFFER & DEEP-DIVE RESERVE DIVIDER
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "FACILITATOR BUFFER RESERVE • SLIDES 36–50", "Deep-Dive Reserve: Boardroom Debates, Code Clinics & Governance", "BUFFER 36/50", badge_bg=TEAL, badge_fg=WHITE)

    tracks = [
        ("TRACK A (SLIDES 37–40)", "Socratic Debates", "CFO vs CRO, VIP protection, SR 11-7 & 70/30 base rate", NAVY, WHITE),
        ("TRACK B (SLIDES 41–45)", "Edge-Case Clinics", "Inner-join 996 trap, 9 NaNs, leakage, sensitivity, Colab ops", TEAL, WHITE),
        ("TRACK C (SLIDES 46–48)", "Regulated Governance", "SR 11-7 3 Pillars, ECOA Reg B, Phase 6 PSI & 10% A/B", NAVY_MID, WHITE),
        ("TRACK D (SLIDES 49–50)", "Glossary & Drills", "10 banking terms, 4 extra flashcards & Mod-2 checklist", GOLD, NAVY_DARK),
    ]
    add_chevron_flow(s, tracks, top=1.22, height=1.52)

    add_panel_card(s, 0.50, 2.98, 6.07, 2.96, "WHEN TO DEPLOY THIS 15-SLIDE RESERVE", [
        ("Fast Cohorts:", "When learners finish NB01 Cells 1–7 ahead of schedule (+10 to +20 mins)."),
        ("Executive Sponsors:", "Use Slides 37–40 & 46–48 when Risk/Finance VPs join live."),
        ("Technical Cohorts:", "Use Slides 41–45 for deeper Pandas join, NaN, and leakage clinics."),
        ("Self-Study Packet:", "Distribute full 50-slide PDF post-session as reference manual.")
    ], accent=NAVY, body_size=10.2)

    add_panel_card(s, 6.76, 2.98, 6.07, 2.96, "CANONICAL CONSISTENCY GUARANTEE", [
        ("Zero Metric Drift:", "Every buffer debate and clinic uses exact seed=42 benchmarks."),
        ("Reconciled Targets:", "Links seamlessly to Mod 4 (P99 $13,899), Mod 5 (Lasso R²=0.9811), Mod 6 (LogReg AUC=0.8463), and Mod 7 (K=4 Sil=0.5794)."),
        ("Full Speaker Notes:", "Every slide includes structured SAY / SHOW / ASK cues.")
    ], accent=TEAL, body_size=10.2)

    add_callout(s, "FACILITATOR PACING RULE",
                "Slides 1–35 deliver the complete 60-minute Module 1 curriculum. Treat Slides 36–50 as modular plug-and-play expansions tailored to your cohort's technical or executive profile.",
                style="teal")
    add_footer(s, 36, right_tag="Module 1 Buffer & Deep-Dive Reserve")
    set_notes(s, "BUFFER GUIDE | Reserve Architecture Overview",
              "This divider marks the start of our 15-slide Buffer & Deep-Dive Reserve. Whenever an enterprise cohort races through Cell 7 early, or when a Chief Risk Officer asks a sharp governance question, jump straight to the matching track here.",
              "Highlight the 4 reserve tracks across the top chevrons: Debates, Code Clinics, Governance, and Glossary/Drills.",
              "Ask the room: 'Which reserve track sounds most valuable for your day job—boardroom risk trade-offs, Python edge-case clinics, or SR 11-7 governance?'")

    # =========================================================================
    # SLIDE 37: BOARDROOM DEBATE 1 — CFO VS CRO PLATINUM DILEMMA
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "BOARDROOM DEBATE 1 • P&L TENSION", "CFO vs. CRO: Should Apex Restrict Visa Platinum Credit Limits?", "BUFFER 37/50", badge_bg=TEAL, badge_fg=WHITE)

    add_panel_card(s, 0.50, 1.20, 6.07, 3.25, "CFO GROWTH CASE — PROTECT SPEND VOLUME", [
        ("Scale:", "Visa Platinum holds 332 accounts (33.2% of portfolio—largest tier!)."),
        ("Revenue:", "Generates $960,645.44 quarterly spend (24.9% of total book) and $17,771.94 in interchange."),
        ("Risk of Cuts:", "Blanket credit-line freezes push prime Platinum transactors to rival issuers (FN = $150/acct + churn).")
    ], accent=NAVY, body_size=10.2)

    add_panel_card(s, 6.76, 1.20, 6.07, 3.25, "CRO RISK CASE — CONTAIN 41.57% DEFAULT HOTSPOT", [
        ("Loss Volume:", "Platinum suffers 138 defaults = 44.8% of ALL 308 portfolio charge-offs!"),
        ("Stress Signal:", "Carries peak 44.77% utilization on an $8,782.53 average credit limit."),
        ("P&L Math:", "138 defaults × $5,000 = ~$690K exposure vs just $17.8K quarterly interchange fee pool.")
    ], accent=RED, bg=RGBColor(0xFE, 0xF2, 0xF2), body_size=10.2)

    add_kpi_card(s, 0.50, 4.64, 3.97, 1.32, "PLATINUM UTILIZATION", "44.77%", "Highest tier stress (vs Infinite 19.41%)", RED)
    add_kpi_card(s, 4.68, 4.64, 3.97, 1.32, "PLATINUM DEFAULT COUNT", "138 / 308 Bad", "41.57% cohort rate (Risk Hotspot)", NAVY)
    add_kpi_card(s, 8.86, 4.64, 3.97, 1.32, "MOD 6 SURGICAL FIX", "Cutoff 0.50→0.80", "Cuts loss 49% ($133K→$67.7K)", TEAL)

    add_callout(s, "SOCRATIC SYNTHESIS",
                "Don't cut Platinum blindly by card label! Predictive classification (Module 6) separates safe Platinum transactors from high-utilization revolvers, slashing expected loss 49% without alienating good spenders.",
                style="gold")
    add_footer(s, 37, right_tag="Module 1 Reserve: Boardroom Debate 1")
    set_notes(s, "BUFFER DEBATE 1 | CFO vs CRO Platinum Dilemma",
              "Split the room into two sides: half represent the CFO defending Platinum's $960.6K spend stream, half represent the CRO staring at 138 Platinum defaults (41.57%). Let them argue for 4 minutes before revealing the ML solution.",
              "Point to the 3 bottom KPI cards showing how Module 6 probability cutoff tuning (0.50 -> 0.80) resolves the clash surgically.",
              "Ask both sides: 'How can data science preserve the healthy half of Visa Platinum while starving the 41.57% default tail?'")

    # =========================================================================
    # SLIDE 38: BOARDROOM DEBATE 2 — PROTECTING VISA INFINITE VIPs
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "BOARDROOM DEBATE 2 • SEGMENT PROTECTION", "Protecting the 160 Visa Infinite VIPs From Blunt Global Rules", "BUFFER 38/50", badge_bg=TEAL, badge_fg=WHITE)

    add_kpi_card(s, 0.50, 1.20, 2.93, 1.32, "ACCOUNT SHARE", "160 (16.0%)", "Smallest tier by headcount", NAVY)
    add_kpi_card(s, 3.63, 1.20, 2.93, 1.32, "SPEND SHARE", "35.5% ($1.37M)", "$8,539.91 avg quarterly spend", GOLD, val_color=NAVY)
    add_kpi_card(s, 6.76, 1.20, 2.93, 1.32, "DEFAULT RATE", "6.87% (11 Bad)", "Lowest risk tier in portfolio", TEAL)
    add_kpi_card(s, 9.89, 1.20, 2.94, 1.32, "GLOBAL IQR FENCE", "$7,763 (TRAP!)", "Slices straight through VIPs!", RED)

    add_panel_card(s, 0.50, 2.72, 6.07, 3.22, "THE BLUNT GLOBAL RULE FAILURE", [
        ("Naive Global IQR:", "In Module 4, pooled Tukey 1.5×IQR caps spend at $7,763—flagging 167 accounts!"),
        ("VIP Collateral Damage:", "Visa Infinite averages $8,539.91 spend and $28,427.50 credit limit."),
        ("Commercial Risk:", "Treating legitimate Infinite travel/luxury spend as 'anomalies' freezes your best cards.")
    ], accent=RED, body_size=10.0)

    add_panel_card(s, 6.76, 2.72, 6.07, 3.22, "THE TIER-AWARE SOLUTION (MOD 4 & 7)", [
        ("P99 Winsorization:", "Capping at the 99th percentile ($13,899) + spend_outlier_flag catches ONLY the 10 true anomalies ($20.4K–$30.3K)."),
        ("Persona Strategy:", "Module 7 isolates Affluent Global Travelers (n=218, $8,532 avg, 7.3% def) for 5× travel-point retention."),
        ("Cross-Border Lift:", "Preserves high-margin foreign spend.")
    ], accent=TEAL, body_size=10.0)

    add_callout(s, "SOCRATIC BOARDROOM PROMPT",
                "Why must an analyst ALWAYS inspect outliers stratified by card_tier before deleting or capping high-dollar rows? Because one tier's anomaly ($10K Classic) is another tier's Tuesday (Visa Infinite)!",
                style="navy")
    add_footer(s, 38, right_tag="Module 1 Reserve: Boardroom Debate 2")
    set_notes(s, "BUFFER DEBATE 2 | Protecting Visa Infinite VIPs",
              "Visa Infinite is Apex National Bank's crown jewel: 16% of accounts generate 35.5% of spend ($1,366,385.73) with only 11 defaults (6.87%). Yet a naive global IQR threshold of $7,763 sits BELOW Infinite's average spend of $8,539.91!",
              "Compare the red Global IQR KPI card ($7,763) with the gold Spend Share card ($8,539.91 avg).",
              "Ask: 'If an automated fraud rule flags every purchase above $7,763 as an outlier, what happens to Apex Bank's top 160 VIPs by Friday?'")

    # =========================================================================
    # SLIDE 39: BOARDROOM DEBATE 3 — ACCURACY VS EXPLAINABILITY (SR 11-7)
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "BOARDROOM DEBATE 3 • MODEL RISK", "Explainability vs. Ensemble Power Under SR 11-7 & ECOA", "BUFFER 39/50", badge_bg=TEAL, badge_fg=WHITE)

    headers = ["Candidate Classifier (Mod 6, n=250)", "Test Acc", "ROC-AUC", "Adverse Action Explainability", "SR 11-7 Committee Verdict"]
    rows = [
        ["Logistic Regression (Scaled)", "81.2%", "0.8463 ★", "HIGH — Exact monotonic Log-Odds & Odds Ratios", "Baseline Champion for underwriting & adverse notices"],
        ["Unpruned Decision Tree (d=15, 120 leaves)", "70.8%", "0.6773", "UNSTABLE — 100.0% Train memorization cliff!", "REJECTED — Severe variance fails out-of-sample audit"],
        ["Pruned Decision Tree (GridSearchCV d=4)", "76.4%", "0.7908", "VERY HIGH — Transparent 4-level policy flowchart", "Strong challenger for human-readable branch policy"],
        ["Random Forest (200 trees, d=8)", "82.0% ★", "0.8161", "LOW (Black Box) — Needs SHAP Top-4 reason codes", "Approved ONLY with SHAP + quarterly PSI audit"],
    ]
    fills = {
        (0, 2): (RGBColor(0xD1, 0xFA, 0xE5), TEAL, True),
        (1, 1): (RGBColor(0xFE, 0xE2, 0xE2), RED, True),
        (3, 1): (RGBColor(0xEE, 0xF2, 0xFF), NAVY, True),
    }
    add_styled_table(s, headers, rows, left=0.50, top=1.20, width=12.333, height=3.40,
                     col_widths=[2.95, 1.05, 1.15, 3.55, 3.633], cell_fills=fills, font_size=9.5)

    add_panel_card(s, 0.50, 4.78, 12.333, 1.18, "THE REGULATED BANKING DEBATE", [
        ("Question for Model Risk Committee:", "Notice Logistic Regression beats Random Forest on ROC-AUC (0.8463 vs 0.8161) while Random Forest edges Test Accuracy (82.0% vs 81.2%). Would you deploy Logistic Regression directly—or pay the SHAP governance overhead for Random Forest?")
    ], accent=NAVY, body_size=10.2)

    add_callout(s, "ECOA ADVERSE ACTION REALITY",
                "Under US Equal Credit Opportunity Act (Reg B), declining credit requires specific principal reasons ('High credit utilization', 'Recent 30+ DPD late payments')—impossible with raw unexplained ensembles.",
                style="red")
    add_footer(s, 39, right_tag="Module 1 Reserve: Boardroom Debate 3")
    set_notes(s, "BUFFER DEBATE 3 | Accuracy vs Explainability",
              "Preview the exact Module 6 trade-off here in Module 1 so learners understand why business framing includes governance constraints. Look at the numbers: Logistic Regression posts top ROC-AUC (0.8463), while 200-tree Random Forest posts top accuracy (82.0%).",
              "Highlight Row 2 (unpruned DT 100% train -> 70.8% test cliff) and Row 4 (SHAP requirement for Random Forest).",
              "Ask: 'As Apex Bank's Chief Compliance Officer, which model would you sign off on first—and what documentation must accompany Random Forest?'")

    # =========================================================================
    # SLIDE 40: BOARDROOM DEBATE 4 — COHORT 30.8% VS PRIME 3% BASE RATE
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "BOARDROOM DEBATE 4 • SAMPLING & CALIBRATION", "Why Lab Default Is 30.80% vs. 3% Real-World Prime Portfolios", "BUFFER 40/50", badge_bg=TEAL, badge_fg=WHITE)

    add_fitted_picture(s, f"{CHARTS}/m1_chart_base_rate_context.png", 0.50, 1.24, 7.95, 4.71)

    add_panel_card(s, 8.65, 1.24, 4.18, 2.25, "WHY TRAIN ON ~70/30?", [
        ("Class Signal:", "At 3% default, predicting 'All Good' scores 97% accuracy while catching 0% of charge-offs."),
        ("German Credit Heritage:", "Matches the classic UCI 70/30 benchmark so models learn crisp default boundaries.")
    ], accent=NAVY, body_size=9.8)

    add_panel_card(s, 8.65, 3.65, 4.18, 2.30, "PRIOR-ODDS RECALIBRATION", [
        ("Deployment Rule:", "Never ship raw 30.8% probabilities into a 3% prime book without Bayes prior-odds adjustment."),
        ("Expected Loss Fix:", "Keeps credit pricing & loss reserves mathematically calibrated to live base rates.")
    ], accent=RED, body_size=9.8)

    add_callout(s, "FAQ DEFLECTION MASTERED",
                "When a banking stakeholder asks 'Why is default 30.8% when our real card book runs 3%?', explain balanced risk sampling + Module 6 prior-odds recalibration!",
                style="gold")
    add_footer(s, 40, right_tag="Module 1 Reserve: Boardroom Debate 4")
    set_notes(s, "BUFFER DEBATE 4 | 30.8% Cohort vs 3% Prime Base Rate",
              "Experienced banking learners ALWAYS ask why our cohort default rate is 30.80% when prime portfolios average 2%–5%. Use this chart to validate their domain instinct and teach balanced risk-model sampling.",
              "Contrast the top bar (69.2% Good / 30.8% Bad) with the bottom bar (97.0% Good / 3.0% Bad).",
              "Ask: 'If a bank model is trained on a 97/3 book and predicts All Good, what is its Accuracy—and what happens to Bad-Class Recall?' (97% Accuracy, 0% Recall!)")

    # =========================================================================
    # SLIDE 41: CODE CLINIC 1 — RELATIONAL INNER JOIN TRAP (1,000 -> 996)
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CODE CLINIC 1 • DATA INTEGRITY", "Relational Join Trap: How Inner Joins Silently Drop 4 Dormant Cards", "BUFFER 41/50", badge_bg=NAVY_MID, badge_fg=WHITE)

    code_c1 = (
        "# TRAP: Default how='inner' drops 4 dormant accounts!\n"
        "txn_agg = transactions_df.groupby('customer_id')['txn_amount'].agg(['count', 'sum'])\n\n"
        "bad_merge = pd.merge(cardholders_df, txn_agg, on='customer_id')  # inner default!\n"
        "print('Inner join rows:', len(bad_merge))  # -> 996 rows (4 LOST!)\n\n"
        "# FIX: Always use how='left' + fillna(0) for zero-txn accounts\n"
        "safe_merge = pd.merge(cardholders_df, txn_agg, on='customer_id', how='left')\n"
        "safe_merge[['count', 'sum']] = safe_merge[['count', 'sum']].fillna(0)\n"
        "print('Left join rows :', len(safe_merge))  # -> 1,000 rows PRESERVED!"
    )
    add_code_panel(s, "PYTHON CLINIC — INNER VS. LEFT JOIN AUDIT", code_c1, 0.50, 1.20, 7.20, 3.35, code_size=8.6)

    add_panel_card(s, 0.50, 4.70, 7.20, 1.26, "ASSERTION GUARDRAIL FOR PRODUCTION PIPELINES", [
        "assert len(merged_df) == len(cardholders_df), 'Cardholder rows dropped during merge!'  # Catches silent drops immediately."
    ], accent=TEAL, body_size=9.8)

    add_panel_card(s, 7.90, 1.20, 4.93, 2.25, "THE 4 SILENTLY DROPPED ACCOUNTS", [
        ("Exact IDs:", "APEX-10168, APEX-10187, APEX-10444, APEX-10853."),
        ("Why Missing:", "Zero authorized transactions in the 6,000-row Q1 log."),
        ("Business Harm:", "CMO loses the exact dormant cards needing activation offers!")
    ], accent=RED, bg=RGBColor(0xFE, 0xF2, 0xF2), body_size=9.8)

    add_panel_card(s, 7.90, 3.60, 4.93, 2.36, "COMPETENCY BRIDGE (MOD 2)", [
        ("pd.merge():", "Joins on shared column keys (customer_id)."),
        ("df.join():", "Joins on DataFrame row index by default (Q08)."),
        ("pd.concat():", "Stacks matching tables vertically along axis=0 (Q14).")
    ], accent=NAVY, body_size=9.8)

    add_callout(s, "PIPELINE HYGIENE RULE",
                "Never change row count silently during feature enrichment: always print shape before and after every pd.merge() or df.join() and assert primary-key preservation.",
                style="gold")
    add_footer(s, 41, right_tag="Module 1 Reserve: Code Clinic 1")
    set_notes(s, "BUFFER CODE CLINIC 1 | Inner Join 1,000 -> 996 Trap",
              "Walk through this exact Python bug that hits real teams every week. In Pandas, pd.merge() defaults to how='inner'. Because 4 dormant Visa accounts posted zero transactions in transactions_df, an inner join silently drops your roster from 1,000 to 996.",
              "Show the 4 dormant IDs on the right and the assertion guardrail below the code panel.",
              "Ask: 'If you drop dormant cards before clustering in Module 7, how will the CMO know how big the Dormant persona actually is?'")

    # =========================================================================
    # SLIDE 42: CODE CLINIC 2 — THE 9 NANS ZERO-FILL VS MEDIAN TRAP
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CODE CLINIC 2 • MISSINGNESS TRIAGE", "9 NaNs (0.9%) in bureau_snapshot_df: Why Zero-Fill Corrupts Credit Risk", "BUFFER 42/50", badge_bg=NAVY_MID, badge_fg=WHITE)

    code_c2 = (
        "# Audit exact missingness in bureau_snapshot_df (1,000 x 6)\n"
        "print(bureau_snapshot_df.isnull().sum())\n"
        "# credit_utilization_pct    9  (0.9%)\n\n"
        "# WRONG: Zero-fill scores unknown risk as 0% debt!\n"
        "bad_fill = bureau_snapshot_df['credit_utilization_pct'].fillna(0)\n\n"
        "# RIGHT: Training-fold Median Imputation (+ missing flag)\n"
        "med_val = X_train['credit_utilization_pct'].median()  # 26.83%\n"
        "X_train['util_missing_flag'] = X_train['credit_utilization_pct'].isnull().astype(int)"
    )
    add_code_panel(s, "PYTHON CLINIC — MISSINGNESS AUDIT & IMPUTATION", code_c2, 0.50, 1.20, 6.95, 3.25, code_size=8.5)

    add_panel_card(s, 0.50, 4.62, 6.95, 1.34, "LEAK-FREE SCIKIT-LEARN PIPELINE PREVIEW (MOD 4)", [
        "Use SimpleImputer(strategy='median', add_indicator=True) inside ColumnTransformer fitted ONLY on X_train—never across full 1,000 rows before splitting!"
    ], accent=NAVY, body_size=9.8)

    headers = ["Treatment Strategy", "Rows Kept", "Post-Median", "Post-SD", "Banking Verdict"]
    rows = [
        ["Listwise Drop (.dropna)", "991 (Drops 9)", "26.83%", "27.39%", "Breaks 1,000-ID roster parity"],
        ["Zero-Fill (.fillna(0))", "1,000", "Distorted ↓", "Inflated ↑", "CORRUPT — scores unknown as 0% debt"],
        ["Median Impute (+ flag)", "1,000 ★", "26.83% ★", "27.28%", "OPTIMAL — preserves skewed center"],
    ]
    fills = {
        (1, 4): (RGBColor(0xFE, 0xE2, 0xE2), RED, True),
        (2, 4): (RGBColor(0xD1, 0xFA, 0xE5), TEAL, True),
    }
    add_styled_table(s, headers, rows, left=7.65, top=1.20, width=5.18, height=4.76,
                     col_widths=[1.48, 0.85, 0.85, 0.72, 1.28], cell_fills=fills, font_size=8.8)

    add_callout(s, "CERTIFICATION LINK (Q09, Q10 & Q18)",
                "Pandas represents missing numbers as NaN (never 0.0), audited via df.isnull().sum(). Median imputation preserves the exact 26.83% median across all 1,000 accounts.",
                style="teal")
    add_footer(s, 42, right_tag="Module 1 Reserve: Code Clinic 2")
    set_notes(s, "BUFFER CODE CLINIC 2 | 9 NaNs Zero-Fill vs Median",
              "Every learner saw '(Missing: 9)' in Cell 1. Here is why that tiny 0.9% gap matters so much: credit_utilization_pct is right-skewed and our #1 default driver. Filling NaNs with 0 falsely classifies unknown applicants into our lowest-risk 0% utilization bucket!",
              "Walk across the 3-row table comparing Drop (991 rows), Zero-Fill (corrupt), and Median Impute (preserves exact 26.83% median and all 1,000 IDs).",
              "Ask: 'Why must SimpleImputer.fit() happen AFTER train_test_split rather than on the full 1,000-row table?' (To prevent test-set leakage!)")

    # =========================================================================
    # SLIDE 43: CODE CLINIC 3 — TEMPORAL LEAKAGE AUDIT CHECKLIST
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CODE CLINIC 3 • TARGET LEAKAGE", "Temporal Cutoff Audit: Stopping Look-Ahead Bias Before Modeling", "BUFFER 43/50", badge_bg=NAVY_MID, badge_fg=WHITE)

    headers = ["Feature Candidate", "Available at Decision T0?", "Use for Spend (Mod 5)?", "Use for Default (Mod 6)?", "Use for K-Means (Mod 7)?"]
    rows = [
        ["prev_quarter_spend", "YES (Historical T−1)", "ALLOWED (Predictor)", "ALLOWED (Predictor)", "ALLOWED (Behavior)"],
        ["credit_utilization_pct", "YES (Bureau Snapshot)", "ALLOWED (Predictor)", "ALLOWED (Predictor)", "ALLOWED (Behavior)"],
        ["next_quarter_spend", "NO (Future T+1)", "TARGET y (No X!)", "FORBIDDEN (Leakage!)", "FORBIDDEN (Target!)"],
        ["GoodBad (Default 1/0)", "NO (Future Outcome)", "FORBIDDEN (Leakage!)", "TARGET y (No X!)", "FORBIDDEN (Post-hoc!)"],
        ["true_persona", "NO (Latent Ground Truth)", "FORBIDDEN (Metadata)", "FORBIDDEN (Metadata)", "FORBIDDEN (ARI audit only!)"],
    ]
    fills = {
        (2, 3): (RGBColor(0xFE, 0xCA, 0xCA), RED, True),
        (2, 4): (RGBColor(0xFE, 0xCA, 0xCA), RED, True),
        (3, 2): (RGBColor(0xFE, 0xCA, 0xCA), RED, True),
        (3, 4): (RGBColor(0xFE, 0xCA, 0xCA), RED, True),
        (4, 4): (RGBColor(0xFE, 0xCA, 0xCA), RED, True),
    }
    add_styled_table(s, headers, rows, left=0.50, top=1.20, width=12.333, height=3.20,
                     col_widths=[2.45, 2.25, 2.50, 2.55, 2.583], cell_fills=fills, font_size=9.5)

    code_c3 = (
        "# Mandatory Pre-Modeling Guardrail (Enforced in Mod 4-7)\n"
        "LEAK_COLS = ['customer_id', 'next_quarter_spend', 'GoodBad', 'true_persona']\n"
        "X_features = [c for c in cardholders_df.columns if c not in LEAK_COLS]\n"
        "assert 'GoodBad' not in X_features and 'next_quarter_spend' not in X_features"
    )
    add_code_panel(s, "PYTHON ASSERTION — TARGET EXCLUSION FIREWALL", code_c3, 0.50, 4.58, 12.333, 1.38, code_size=8.8)

    add_callout(s, "THE 'TOO GOOD TO BE TRUE' RULE",
                "In production banking, if your holdout AUC jumps to 0.99 overnight, stop celebrating—nine times out of ten, a post-event field like charge_off_date or next_quarter_spend leaked into X!",
                style="red")
    add_footer(s, 43, right_tag="Module 1 Reserve: Code Clinic 3")
    set_notes(s, "BUFFER CODE CLINIC 3 | Temporal Leakage Audit",
              "Target leakage is the #1 reason models crush lab benchmarks and crash in live banking. Walk row by row through our decision-time T0 firewall: any column realized AFTER decision time T0 cannot sit inside X.",
              "Point to the red FORBIDDEN cells and the Python assertion snippet at bottom.",
              "Ask: 'Why is GoodBad forbidden inside Module 7 K-Means even though GoodBad exists in cardholders_df?' (Because K-Means is Unsupervised, and real-time new cardholders have no GoodBad label yet!)")

    # =========================================================================
    # SLIDE 44: CODE CLINIC 4 — INTERCHANGE BREAK-EVEN SENSITIVITY
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CODE CLINIC 4 • FINANCIAL MODELING", "Interchange Sensitivity: Break-Even Healthy Spend Across EAD & Rates", "BUFFER 44/50", badge_bg=NAVY_MID, badge_fg=WHITE)

    add_fitted_picture(s, f"{CHARTS}/m1_chart_interchange_sensitivity.png", 0.50, 1.24, 8.00, 4.71)

    add_panel_card(s, 8.70, 1.24, 4.13, 2.22, "BREAK-EVEN FORMULA", [
        ("Equation:", "Break-Even Spend = EAD ÷ Interchange Rate."),
        ("Base Case:", "$5,000 ÷ 0.0185 = $270,270.27 (~70.2 avg accounts)."),
        ("At 1.50% Fee:", "$5,000 ÷ 0.0150 = $333,333.33 (~86.6 avg accounts)!")
    ], accent=NAVY, body_size=9.8)

    add_panel_card(s, 8.70, 3.62, 4.13, 2.32, "WHY CROSS-BORDER MATTERS", [
        ("Margin Cushion:", "Cross-border & Infinite volume yield higher effective fees (2.20% line), cutting break-even to $227K."),
        ("Regulated Pressure:", "Interchange fee caps squeeze thin-margin tiers—making default recall existential.")
    ], accent=TEAL, body_size=9.8)

    add_callout(s, "CFO SENSITIVITY INSIGHT",
                "If regulatory fee compression drops net issuer yield from 1.85% to 1.50%, a single $5,000 default wipes out $333K of healthy spend (+23% more volume needed just to break even!).",
                style="gold")
    add_footer(s, 44, right_tag="Module 1 Reserve: Code Clinic 4")
    set_notes(s, "BUFFER CODE CLINIC 4 | Interchange Sensitivity",
              "Our base module uses an illustrative 1.85% fee pool and $5,000 EAD, yielding $270,270 break-even spend. This sensitivity chart shows how fast the penalty escalates if EAD hits $10,000 ($541K spend wiped out) or if net fee margins compress to 1.50%.",
              "Point to the gold highlight dot at ($5,000, $270K) on the middle Navy curve.",
              "Ask: 'At a 1.50% net fee rate, how much healthy spend is wiped out by a single $10,000 Platinum/Signature charge-off?' ($666,667!)")

    # =========================================================================
    # SLIDE 45: CODE CLINIC 5 — CLOUD LAB FAILOVER & REPRODUCIBILITY OPS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "CODE CLINIC 5 • RUNTIME OPERATIONS", "Zero-Friction Cloud Lab Failover & Reproducibility Protocol", "BUFFER 45/50", badge_bg=NAVY_MID, badge_fg=WHITE)

    headers = ["Classroom Issue", "Symptom Observed", "Immediate 30-Second Fix (Zero-Friction)"]
    rows = [
        ["Corporate Firewall Blocks Colab", "colab.research.google.com times out", "Switch to https://jupyter.org/try-jupyter/lab/ (client-side WebAssembly)"],
        ["Stale / Modified DataFrame", "Cell 3 spend ≠ $3,850,911.53", "Re-run Cell 1 load_visa_apex_data(seed=42) to reset clean state"],
        ["Seaborn Import Delay", "ModuleNotFoundError on JupyterLite", "NB01 Cell 3 auto-installs or use pure Matplotlib fallback cleanly"],
        ["Charts Clipped on Laptop", "Right axis labels overlap sidebar", "Zoom browser to 125% and collapse Colab left navigation pane"],
        ["Out-of-Order Execution", "NameError: cardholders_df not defined", "Click Runtime → Run Before (or Run All) top-to-bottom"],
    ]
    add_styled_table(s, headers, rows, left=0.50, top=1.20, width=12.333, height=4.74,
                     col_widths=[3.05, 3.65, 5.633], font_size=9.8)

    add_callout(s, "ONBOARDING KIT SYNC",
                "Full troubleshooting scripts, sponsor T−3 day email templates, and local Python 3.10+ requirements live inside Onboarding_Troubleshooting_Kit.docx in the root repository.",
                style="teal")
    add_footer(s, 45, right_tag="Module 1 Reserve: Code Clinic 5")
    set_notes(s, "BUFFER CODE CLINIC 5 | Cloud Runtime Operations",
              "Keep this ops cheatsheet handy during live cohorts. Nine out of ten student hiccups are simply running Cell 3 before Cell 1, or a corporate VPN blocking Colab—both fixed in under 30 seconds via Run All or JupyterLite.",
              "Point across all 5 common classroom symptoms and 30-second fixes.",
              "Ask: 'If a learner runs Cell 4 and sees NameError: cardholders_df not defined, which cell did they skip?' (Cell 1!)")

    # =========================================================================
    # SLIDE 46: GOVERNANCE EXTENSION 1 — SR 11-7 THREE PILLARS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "GOVERNANCE EXTENSION 1 • FEDERAL RESERVE SR 11-7", "Bank Model Risk Management: Three Pillars Applied to Visa × Apex", "BUFFER 46/50", badge_bg=RED, badge_fg=WHITE)

    pillars_sr = [
        ("PILLAR 1: CONCEPTUAL SOUNDNESS", [
            ("Mandate:", "Prove mathematical design, feature rationale & domain logic match banking reality."),
            ("Visa × Apex Proof:", "Median imputation (26.83%), Tier-aware P99 ($13,899) over global IQR, One-Hot A30–A34 (avoiding fake ordinal rank), and VIF collinearity audit (14.17).")
        ], NAVY),
        ("PILLAR 2: ONGOING MONITORING", [
            ("Mandate:", "Verify models stay calibrated as macro spending, inflation, and borrower behavior shift."),
            ("Visa × Apex Proof:", "Monthly PSI population drift tracking (<0.10 / 0.10–0.25 / >0.25 retrain), CSI feature drift, and 10% randomized Champion–Challenger A/B holdouts.")
        ], TEAL),
        ("PILLAR 3: OUTCOMES & CHALLENGE", [
            ("Mandate:", "Benchmark out-of-sample generalization & challenge black-box assumptions independently."),
            ("Visa × Apex Proof:", "Stratified holdout backtesting (n=200/250), unpruned DT overfitting rejection (100%→70.8%), Ward vs K-Means cross-check (ARI 0.9915 / 0.9794).")
        ], GOLD),
    ]
    for i, (st, si, sa) in enumerate(pillars_sr):
        add_panel_card(s, 0.50 + i * 4.18, 1.20, 3.97, 4.74, st, si,
                       accent=sa, title_color=NAVY if sa == GOLD else sa, body_size=10.2)

    add_callout(s, "WHY SR 11-7 STARTS IN HOUR 1",
                "Documentation is NOT a post-hoc slide deck created after deployment—every decision from seed=42 data hygiene in Mod 1–4 to SHAP and PSI in Mod 6–7 forms your audit trail.",
                style="navy")
    add_footer(s, 46, right_tag="Module 1 Reserve: SR 11-7 Governance")
    set_notes(s, "BUFFER GOVERNANCE 1 | Federal Reserve SR 11-7",
              "For regulated banks like Apex National Bank, Federal Reserve SR 11-7 (and global equivalents from PRA, EBA, and MAS) defines three pillars for every production risk or pricing model: Conceptual Soundness, Ongoing Monitoring, and Independent Outcomes Challenge.",
              "Show how specific Visa × Apex design choices across Modules 1–7 satisfy each pillar.",
              "Ask: 'Why does independent validation reject an unpruned Decision Tree with 100% training accuracy under Pillar 3?' (Overfitting fails out-of-sample stability!)")

    # =========================================================================
    # SLIDE 47: GOVERNANCE EXTENSION 2 — ECOA / REG B FAIR LENDING
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "GOVERNANCE EXTENSION 2 • FAIR LENDING", "ECOA / Regulation B: Adverse Action Reasons & Proxy Screening", "BUFFER 47/50", badge_bg=RED, badge_fg=WHITE)

    ecoa = [
        ("1. PROHIBITED BASES EXCLUSION", "Never train credit/pricing models on race, gender, religion, marital status, national origin, or age discrimination—verify strict feature governance in CRISP-DM Phase 1.", RED),
        ("2. PROXY VARIABLE AUDITING", "Screen seemingly neutral attributes (e.g., ZIP codes, merchant mixes, or card_tier) for hidden disparate impact across protected cohorts before approval.", GOLD),
        ("3. SPECIFIC ADVERSE ACTION REASONS", "ECOA mandates clear customer denial notices ('High credit utilization', 'Recent 30+ DPD delinquency')—served natively by LogReg coefficients or SHAP Top-4 codes.", NAVY),
        ("4. DISPARATE IMPACT & LESS DISCRIMINATORY ALTERNATIVE", "Compare approval & Bad-Class Recall parity across segments; document why chosen model maximizes predictive validity with minimal bias.", TEAL),
    ]
    for i, (et, eb, ea) in enumerate(ecoa):
        col = i % 2; row = i // 2
        add_panel_card(s, 0.50 + col * 6.26, 1.20 + row * 2.40, 6.07, 2.22, et, [eb],
                       accent=ea, title_color=NAVY if ea == GOLD else ea, body_size=10.2)

    add_callout(s, "NO BLACK-BOX EXCUSES",
                "'The Random Forest said No' is illegal under ECOA Reg B. Always pair non-linear ensembles with local SHAP feature attributions or interpretable Logistic Regression scorecards.",
                style="red")
    add_footer(s, 47, right_tag="Module 1 Reserve: ECOA Fair Lending")
    set_notes(s, "BUFFER GOVERNANCE 2 | ECOA / Reg B Compliance",
              "Whenever a predictive model declines a credit application or shrinks a credit line, Equal Credit Opportunity Act (ECOA / Reg B) rules require specific, truthful principal reasons for adverse action and zero disparate impact on prohibited bases.",
              "Walk through the 4 cards: Prohibited Exclusion, Proxy Auditing, Adverse Action Reason Codes, and Less Discriminatory Alternatives.",
              "Ask: 'If you drop Age or Zip Code, can a Random Forest still reconstruct them via proxy features? How do we test for that?'")

    # =========================================================================
    # SLIDE 48: GOVERNANCE EXTENSION 3 — CRISP-DM PHASE 6 PRODUCTION CONTROLS
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "GOVERNANCE EXTENSION 3 • CRISP-DM PHASE 6", "Production Monitoring Spec: PSI Drift Thresholds & Champion–Challenger", "BUFFER 48/50", badge_bg=RED, badge_fg=WHITE)

    headers = ["Production Control", "Metric / Threshold", "Status Band", "Automated Operational Action"]
    rows = [
        ["Population Stability Index (PSI)", "PSI < 0.10", "GREEN — Stable", "Continue automated scoring; log monthly KPI"],
        ["Population Stability Index (PSI)", "0.10 ≤ PSI ≤ 0.25", "AMBER — Watchlist", "Audit feature CSI (util, spend, cross-border)"],
        ["Population Stability Index (PSI)", "PSI > 0.25", "RED — Drift Alert", "Trigger immediate CRISP-DM Phase 3–5 retrain"],
        ["Champion–Challenger A/B", "10% Randomized Control", "LIVE CAUSAL AUDIT", "Prove incremental interchange lift vs baseline"],
        ["Artifact Persistence", "Saved Scaler + Model", "ZERO TRAINING SKEW", "Apply exact X_train StandardScaler to live cards"],
    ]
    fills = {
        (0, 2): (RGBColor(0xD1, 0xFA, 0xE5), TEAL, True),
        (1, 2): (RGBColor(0xFF, 0xF7, 0xD6), RGBColor(0x92, 0x40, 0x0E), True),
        (2, 2): (RGBColor(0xFE, 0xE2, 0xE2), RED, True),
    }
    add_styled_table(s, headers, rows, left=0.50, top=1.20, width=12.333, height=4.74,
                     col_widths=[3.10, 2.35, 2.30, 4.583], cell_fills=fills, font_size=9.8)

    add_callout(s, "CLOSING THE 16-HOUR LOOP",
                "Notice how Module 1's CRISP-DM Phase 6 vision connects directly to Module 7's final deployment blueprint: saved pipelines, PSI governance, and 10% randomized holdouts.",
                style="teal")
    add_footer(s, 48, right_tag="Module 1 Reserve: Phase 6 Production Controls")
    set_notes(s, "BUFFER GOVERNANCE 3 | Phase 6 Production Controls",
              "Models rot in production when macro inflation, travel patterns, or credit demand shift. Here is the exact Phase 6 monitoring specification Apex National Bank sets in Hour 1 and implements in Hour 16.",
              "Point across Green (<0.10), Amber (0.10–0.25), and Red (>0.25) PSI bands plus the 10% Champion–Challenger control group.",
              "Ask: 'Why does a 10% randomized holdout prove causal lift far better than comparing January spend to December spend?' (Controls for seasonality!)")

    # =========================================================================
    # SLIDE 49: EXECUTIVE BANKING & ANALYTICS GLOSSARY
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "REFERENCE DESK • GLOSSARY", "Ten Essential Visa × Apex Banking & Analytics Terms", "BUFFER 49/50", badge_bg=GOLD, badge_fg=NAVY_DARK)

    headers = ["Term", "Concise Executive Definition & Visa × Apex Anchor"]
    rows = [
        ["Interchange Fee Pool", "Transaction fee shared across issuing ecosystems (1.85% = $71,241.86 on $3.85M Q1 spend)."],
        ["Charge-Off / EAD", "Unpaid principal balance written off at default (~$5,000 EAD wipes out $270,270 spend)."],
        ["Credit Utilization (%)", "Statement balance ÷ credit limit (35.48% portfolio avg; 9 NaNs in bureau_snapshot_df)."],
        ["Four-Party Model", "Open-loop rails linking Cardholder, Merchant, Acquirer, Visa Network, and Issuing Bank."],
        ["CRISP-DM", "6-phase iterative lifecycle: Bus Und → Data Und → Data Prep (45%) → Model → Eval → Deploy."],
        ["Descriptive vs. Predictive", "Summarizing past ledgers (Descriptive) vs probabilistically forecasting future outcomes (Predictive)."],
        ["Target Leakage", "Illegally including post-decision outcomes (next_quarter_spend, GoodBad) inside training features X."],
        ["False Positive (Good=1)", "Approving an Actual 0 (Defaulter) as 1 (Good), incurring ~$5,000 loss vs $150 FN opportunity cost."],
        ["SR 11-7 / ECOA Reg B", "Banking model-risk governance requiring conceptual soundness, PSI monitoring, and denial reasons."],
        ["PSI (Population Stability)", "Distribution drift score triggering model retraining when PSI exceeds 0.25 in Phase 6."],
    ]
    add_styled_table(s, headers, rows, left=0.50, top=1.18, width=12.333, height=4.82,
                     col_widths=[2.95, 9.383], font_size=9.2)

    add_callout(s, "CROSS-FUNCTIONAL FLUENCY",
                "Speaking both Risk/Finance language (EAD, Interchange, Charge-Off, ECOA) and ML language (Target Leakage, PSI, False Positive) separates senior advisors from code-only analysts.",
                style="navy")
    add_footer(s, 49, right_tag="Module 1 Reserve: Executive Glossary")
    set_notes(s, "BUFFER REFERENCE | Executive Glossary",
              "Distribute this glossary slide as a quick desk reference so non-banking data scientists master payment terminology and finance/risk stakeholders master analytics terminology.",
              "Point out how each definition ties directly to canonical seed=42 numbers.",
              "Ask learners to pick one unfamiliar term from the list and explain it in plain English to a neighbor.")

    # =========================================================================
    # SLIDE 50: EXTRA COMPETENCY FLASHCARDS & PRE-MODULE-2 CHECKLIST
    # =========================================================================
    s = add_blank_slide(prs)
    add_header(s, "BUFFER CLOSEOUT • FLASHCARDS & READINESS", "Bonus Certification Drills & Day-1 Pre-Module-2 Checklist", "BUFFER 50/50", badge_bg=GOLD, badge_fg=NAVY_DARK)

    add_panel_card(s, 0.50, 1.20, 6.40, 4.74, "4 BONUS RAPID-FIRE FLASHCARDS (ANSWERS IN NOTES)", [
        ("Drill A:", "Can a predictive model trained on 10 years of Visa data EVER guarantee with 100% certainty what an account will spend next quarter?"),
        ("Drill B:", "A dashboard displays last year's monthly spend growth (+34.63%). Which Analytics Maturity tier is this?"),
        ("Drill C:", "Which CRISP-DM phase consumes 40%–50% of enterprise analytics effort—and corresponds to Module 4?"),
        ("Drill D:", "At 1.85% interchange, how much healthy spend is wiped out by ONE $5,000 card default?")
    ], accent=NAVY, body_size=10.0)

    add_panel_card(s, 7.12, 1.20, 5.71, 4.74, "PRE-MODULE-2 READINESS CHECKLIST", [
        ("1. Cloud Tab Open:", "Google Colab or JupyterLite running cleanly without firewall errors."),
        ("2. Seed Verified:", "Cell 1 outputs 1,000×16, 1,000×6 (Missing: 9), 6,000×7, 24×5."),
        ("3. KPI Anchors Locked:", "$3,850,911.53 spend, 35.48% util, 30.80% default, 14.22% cross-border."),
        ("4. Framing Mastered:", "Regression (next_quarter_spend) vs Classification (GoodBad) vs Clustering."),
        ("5. Next Notebook Ready:", "Download/stage 02_Python_NumPy_Pandas_Viz.ipynb (4 Hours).")
    ], accent=TEAL, body_size=10.0)

    add_callout(s, "MODULE 1 COMPLETE — LAUNCHING MODULE 2",
                "You are officially cleared for Module 2 (4 Hours): Python, NumPy array traps (.size vs .size(), reshape vs resize), Pandas joins (1,000 → 996), and Boxplots!",
                style="gold")
    add_footer(s, 50, right_tag="Module 1 Complete (50/50 Slides)")
    set_notes(s, "BUFFER CLOSEOUT | Bonus Flashcards & Readiness",
              "Flashcard Answers — Drill A: NO (predictive analytics estimates probabilities/trends, never 100% certainty). Drill B: Descriptive Analytics (past data). Drill C: Phase 3 Data Preparation (40%–50%). Drill D: ~$270,270 ($5,000 / 0.0185).",
              "Have learners check off all 5 Readiness Checklist items on the right before opening 02_Python_NumPy_Pandas_Viz.ipynb.",
              "Final check: 'Who is ready to open Module 2 and catch those 4 dormant accounts and 10 extreme Boxplot outliers in Python?'")
