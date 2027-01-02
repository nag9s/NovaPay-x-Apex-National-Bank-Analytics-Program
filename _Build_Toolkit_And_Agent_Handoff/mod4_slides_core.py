import os
from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

CH = "/home/antigravity/work/charts_mod4"
MASTER_IMG6 = "/home/antigravity/work/extracted_master_imgs/mslide06_img4.png"
MASTER_IMG7 = "/home/antigravity/work/extracted_master_imgs/mslide07_img4.png"
FOOTER_TAG = "Module 4: Diagnostic EDA & Feature Engineering"


def build_core_slides(prs):
    # =========================================================================
    # SLIDE 1: Hero Title
    # =========================================================================
    s = T.add_blank_slide(prs)
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = T.NAVY_DARK
    bar_t = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    bar_t.fill.solid(); bar_t.fill.fore_color.rgb = T.GOLD; bar_t.line.fill.background()
    bar_l = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.14), Inches(0.18), Inches(7.36))
    bar_l.fill.solid(); bar_l.fill.fore_color.rgb = T.TEAL; bar_l.line.fill.background()

    tb = s.shapes.add_textbox(Inches(0.75), Inches(0.70), Inches(11.8), Inches(0.40))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "ENTERPRISE DATA ANALYTICS & PREDICTIVE MODELING  •  MODULE 4 OF 7 (HOURS 7–8)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.75), Inches(1.22), Inches(11.9), Inches(1.75))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Diagnostic EDA, Feature Engineering\n& Leak-Free Preprocessing Pipelines"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(34); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tb3 = s.shapes.add_textbox(Inches(0.75), Inches(3.05), Inches(11.8), Inches(0.55))
    r3 = tb3.text_frame.paragraphs[0].add_run()
    r3.text = "2-Hour Data Preparation Lab  |  04_Diagnostic_EDA_FeatureEng.ipynb (seed=42)  |  3 Cert Items (Q18–Q20)"
    r3.font.name = T.FONT_MAIN; r3.font.size = T.Pt(14.5); r3.font.color.rgb = T.RGBColor(0xE2, 0xE8, 0xF0)

    kpis = [
        ("MEDIAN IMPUTATION", "26.83% Exact", "Fixes 9 NaNs (27.39% SD)", T.TEAL),
        ("P99 WINSORIZE CAP", "$13,899 Cap", "Saves 118/160 Infinite VIPs", T.GOLD),
        ("A34 SURVIVORSHIP", "81.0% vs 44.1%", "χ²=38.53, Cramér's V=0.196", T.GOLD),
        ("DELINQUENCY CLIFF", "4.17x Default", "19.10% → 79.63% (2+ lates)", T.RED),
    ]
    for i, (lbl, val, sub, acc) in enumerate(kpis):
        T.add_kpi_card(s, 0.75 + i * 3.00, 3.92, 2.82, 1.68, lbl, val, sub,
                       accent=acc, bg=T.RGBColor(0x22, 0x29, 0x7A), val_color=T.WHITE)
        for shp in list(s.shapes)[-3:]:
            if shp.has_text_frame:
                for par in shp.text_frame.paragraphs:
                    for run in par.runs:
                        if run.text == lbl: run.font.color.rgb = T.GOLD
                        elif run.text == sub: run.font.color.rgb = T.RGBColor(0xCB, 0xD5, 0xE1)

    T.add_callout(s, "CRISP-DM PHASE 3 (40–50% OF ANALYTICS EFFORT)",
                  "We cure all 3 audited Module 3 hazards: impute 9 NaNs without leakage, isolate 10 outliers via P99 ($13,899) instead of chopping VIPs at $7,763, and encode CreditHistory cleanly.",
                  style="gold", left=0.75, top=5.88, width=11.82, height=0.86)

    tb_f = s.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(11.8), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = "Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  Module 4 of 7  •  Slide 1 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "00:00–05:00 | Module 4 Cover & Data Prep Mandate",
                "Welcome to Hours 7–8 (Module 4: Diagnostic EDA & Feature Engineering)! CRISP-DM Phase 3 consumes half of real enterprise analytics time because garbage-in guarantees garbage-out models. Today we cure the 9 bureau NaNs via Median Imputation (26.83%), rescue our $1.37M Visa Infinite VIP tier from naive $7,763 IQR filtering using Tier-Aware P99 ($13,899), uncover the A34 81.0% survivorship surprise, and build zero-leakage ColumnTransformer pipelines.",
                "Have learners open `04_Diagnostic_EDA_FeatureEng.ipynb` and run Cell 1 (`seed=42`).",
                "Before we run Cell 2: why did Module 1 emphasize that raw `credit_utilization_pct` NaNs CANNOT be filled with 0?")

    # =========================================================================
    # SLIDE 2: 2-Hour Session Pacing Architecture
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • 120-MINUTE RUN OF SHOW", "2-Hour Data Preparation Blueprint: Four Applied Engineering Blocks", "CORE 02/35")
    T.add_chevron_flow(s, [
        ("00–30 MIN", "Missing-Value\nTriage (9 NaNs)", "Drop vs Mean vs\nMedian (26.83%)\n& Zero-Fill Trap", T.NAVY, T.WHITE),
        ("30–60 MIN", "Outliers: IQR\nvs. P99 Cap", "$7,763 damage vs\n$13,899 P99 Cap\n+ outlier_flag", T.RED, T.WHITE),
        ("60–90 MIN", "Cross-Tab & Chi2\n(A34 Reveal)", "A34 81.0% Good,\nχ²=38.53, 4.17x\nLate Pay Cliff", T.TEAL, T.WHITE),
        ("90–120 MIN", "Ratios, Scaling\n& ColumnTrans.", "Stress ratios,\nStandardScaler,\nZero Leakage (Q18-20)", T.GOLD, T.NAVY_DARK),
    ], top=1.22, height=1.75)
    T.add_styled_table(s,
        ["Block", "Window", "Core Artifacts & Outcomes", "Exam & Governance Ties"],
        [
            ["Block 1", "00–30 min", "bureau_snapshot_df (1,000 × 6); Median Impute 26.83% vs Mean 27.18%", "Zero-fill prohibition & train-only fit rule"],
            ["Block 2", "30–60 min", "Global IQR $7,763 (167 accts) vs P99 $13,899 (10 outliers) + flag", "Protecting Visa Infinite ($1.37M spend engine)"],
            ["Block 3", "60–90 min", "CreditHistory χ²=38.53, V=0.196; Late pay 19.1% → 79.63% (4.17x)", "Q18: One-Hot Encoding (drop='first'), not 0–4"],
            ["Block 4", "90–120 min", "4 domain ratios; Scaling matrix; Leak-free ColumnTransformer", "Q19 (Data Leakage) & Q20 (Standard vs MinMax)"],
        ],
        left=0.50, top=3.20, width=12.333, height=2.68, col_widths=[1.2, 1.5, 5.4, 4.233], font_size=9.5
    )
    T.add_callout(s, "HOUR 7–8 OUTCOME",
                  "By Minute 120, all 1,000 cardholders sit inside a clean, capped, ratio-enriched, one-hot encoded, and leak-free `(1000, 17)` / `(750, p)` modeling matrix.",
                  style="teal")
    T.add_footer(s, 2, 50, FOOTER_TAG)
    T.set_notes(s, "05:00–08:00 | 2-Hour Module 4 Pacing Plan",
                "Here is our 120-minute execution plan across 4 crisp 30-minute engineering blocks. Every block produces a concrete feature-engineering artifact ready for Modules 5, 6, and 7 plus anchors Certification Questions Q18, Q19, and Q20.",
                "Walk horizontally across the 4 chevrons noting the exact break at 01:00.",
                "Why does ColumnTransformer pipeline architecture sit at the end of Module 4 right before Module 5 modeling?")

    # =========================================================================
    # SLIDE 3: Canonical Missingness Audit (mslide06_img4.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • MISSINGNESS TRIAGE", "Canonical Bureau Missingness Audit (1,000 × 6) & Imputation Impact", "CORE 03/35")
    T.add_fitted_picture(s, MASTER_IMG6, 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "ZERO-LEAKAGE & ZERO-FILL RULE (MASTER SLIDE 6)",
                  "Median imputation (n=1,000) preserves the exact 26.83% median and shifts Std Dev by only 0.11 pts while retaining all 1,000 customer_ids. NEVER fill missing credit utilization with 0!",
                  style="navy")
    T.add_footer(s, 3, 50, FOOTER_TAG)
    T.set_notes(s, "08:00–13:00 | Master Missingness & Imputation Comparison",
                "Display our canonical Bureau Missingness comparison (`mslide06_img4.png`): on the left, exactly 9 missing values (0.9%) sit inside `credit_utilization_pct`—our #1 default signal (`r = -0.559`). On the right, observe how Listwise Drop loses 9 customer IDs, Mean Impute distorts the median up to `27.18%`, while Median Impute keeps exact `26.83%` median and barely touches Std Dev (`27.50% -> 27.39%`).",
                "Point to the rightmost bars (`Median Impute n=1,000`) showing preserved `26.83` yellow bar.",
                "In skewed banking feeds, why does Mean Imputation push the sample Median upward (`26.83% -> 27.18%`)?")

    # =========================================================================
    # SLIDE 4: 5-Part Concept Breakdown — Missing-Data Mechanisms
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • 5-PART CONCEPT BREAKDOWN", "Missing-Value Mechanisms (MCAR / MAR / MNAR) & Triage Policy", "CORE 04/35")
    T.add_five_part_grid(
        s, "MISSING DATA TRIAGE (MCAR/MAR/MNAR & MEDIAN IMPUTATION)",
        what_txt=[("MCAR / MAR / MNAR:", "MCAR = random bureau timeout; MAR = tied to observed tier/age; MNAR = uncollected value itself drives missingness (hidden debt)."),
                  ("Triage Rule:", "Diagnose why values disappeared BEFORE deciding between dropping rows or imputing centers.")],
        why_txt=[("Banking Need:", "Linear/Logistic models crash on NaNs (ValueError), while dropping rows cuts live accounts out of credit decisions."),
                 ("Zero-Fill Trap:", "Replacing unknown utilization with 0.0 falsely scores risky null bureau profiles as debt-free!")],
        how_txt=[("Pipeline Rule:", "Fit SimpleImputer(strategy='median', add_indicator=True) strictly on X_train so no test statistics leak."),
                 ("Worked Check:", "Mean impute inflates skewed median (26.83% -> 27.18%); Median impute keeps exact 26.83% center!")],
        when_txt=[("Best Fit:", "Mandatory whenever df.isnull().sum() > 0 before feature scaling, OLS/LogReg, or distance clustering."),
                  ("Watch Out:", "Never compute imputation medians over train + test combined—always learn parameters from training folds only.")],
        visa_txt=[("Business Problem:", "bureau_snapshot_df (1,000 x 6) hides 9 random NaNs (0.9%) inside credit_utilization_pct (r = -0.559 default driver)."),
                  ("Worked Walkthrough:", "Listwise drop shrinks portfolio (1,000 -> 991) and fillna(0) invents 0% debt; train-fit Median Impute fills 26.83% across all 1,000 IDs."),
                  ("Action & Result:", "Preserves exact 26.83% median (SD shifts just -0.11 pt to 27.39%) and keeps live scoring APIs crash-proof.")]
    )
    T.add_callout(s, "PRODUCTION RETENTION MANDATE",
                  "In live credit scoring pipelines, dropping `NaN` rows means refusing to generate a score for an active cardholder—ALWAYS build an explicit `SimpleImputer` in production!",
                  style="gold")
    T.add_footer(s, 4, 50, FOOTER_TAG)
    T.set_notes(s, "13:00–19:00 | 5-Part Breakdown: Missing Data Triage",
                "Walk learners through MCAR, MAR, and MNAR using real banking intuition: a bureau timeout (`0.9%` MCAR) differs completely from MNAR (borrowers omitting income because it's unstable). Also emphasize production reality: `dropna()` in exploration drops 9 rows (`991`), whereas production scoring CANNOT crash when a live applicant's bureau utilization temporarily returns null.",
                "Walk the 5-Part Grid tying `SimpleImputer(strategy='median')` directly to live API resiliency.",
                "If missingness were MNAR (only delinquent borrowers missing bureau utilization), should we just impute the median, or ALSO add a `util_missing_flag = 1` column? (Add the flag!)")

    # =========================================================================
    # SLIDE 5: Exact Statistical Impact Table (9 NaNs Comparison)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • STATISTICAL REPRODUCIBILITY", "Benchmarking 4 Missing-Data Strategies on credit_utilization_pct", "CORE 05/35")
    T.add_styled_table(s,
        ["Strategy", "Rows Retained", "Mean (%)", "Median (%)", "Std Dev (%)", "Verdict for Apex Production"],
        [
            ["Observed Non-Null Baseline", "991 (Drops 9)", "35.58%", "26.83%", "27.50%", "Reference ground truth distribution"],
            ["Listwise Drop (`dropna`)", "991 (-0.9%)", "35.58%", "26.83%", "27.50%", "Identical stats, but breaks `1,000` customer alignment & fails live null API calls"],
            ["Zero-Fill (`fillna(0)`)", "1,000", "35.26%", "26.55%", "27.57%", "FORBIDDEN: False 0% debt scores high-risk missing accounts as ultra-safe!"],
            ["Mean Impute (`35.58%`)", "1,000", "35.58%", "27.18%", "27.38%", "Shifts median +0.35 pts due to right skew (+0.758)"],
            ["Median Impute (`26.83%`)", "1,000", "35.50%", "26.83%", "27.39%", "WINNER: Exact median preserved (-0.11 pt SD shift) & keeps all 1,000 IDs!"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.15, col_widths=[2.45, 1.45, 1.15, 1.25, 1.25, 4.783], font_size=9.2,
        cell_fills={(4, 3): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (2, 5): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_code_panel(s, "NOTEBOOK 04 CELL 3 VERIFIED AUDIT SNIPPET",
"""med_val = train_bureau["credit_utilization_pct"].median()   # -> 26.83% on observed
from sklearn.impute import SimpleImputer
num_imputer = SimpleImputer(strategy="median", add_indicator=True)  # Optionally keeps missingness flag!""",
        0.50, 4.52, 12.333, 1.40, code_size=9.0)
    T.add_callout(s, "WHY add_indicator=True IS GOLD IN CREDIT SCORING",
                  "Setting `add_indicator=True` on `SimpleImputer(strategy='median')` fills `26.83%` AND appends a binary `missingindicator` feature in case missingness itself correlates with default!",
                  style="teal")
    T.add_footer(s, 5, 50, FOOTER_TAG)
    T.set_notes(s, "19:00–25:00 | Strategy Benchmarking Table & SimpleImputer",
                "Compare all four strategies numerically on Slide 5: Zero-Fill falsely marks unknown utilization as 0% debt (row 3), Mean Imputation nudges the skewed median up to 27.18%, while Median Imputation retains all 1,000 IDs and preserves 26.83% median exactly!",
                "Highlight `add_indicator=True` in the code snippet as a pro Scikit-Learn parameter.",
                "If a model uses `add_indicator=True`, how many columns leave the `SimpleImputer` if 1 column had NaNs during `.fit()`? (2 columns: original + binary flag!)")

    # =========================================================================
    # SLIDE 6: The Fatal Zero-Fill Fallacy
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • DOMAIN SEMANTICS TRAP", "Zero != Unknown: Why .fillna(0) Breaks Credit Risk & Income Feeds", "CORE 06/35")
    T.add_panel_card(s, 0.50, 1.25, 5.95, 4.65, "WHEN .fillna(0) IS CORRUPTION (FORBIDDEN)", [
        ("credit_utilization_pct:", "`NaN` means bureau data failed to arrive—filling `0%` tells Logistic Regression (`r = -0.559`) an unknown borrower has ZERO debt!"),
        ("annual_income_k:", "Filling `0` invents zero-income billionaires (`utilization / 0 = inf` crash in ratio engineering!)."),
        ("age / tenure_months:", "Zero-filling creates newborn customers or zero-day accounts that corrupt tree splits."),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.88, 1.25, 5.95, 4.65, "WHEN .fillna(0) IS CORRECT (SAFE ACTIVITY COUNTS)", [
        ("After Left-Merge on Transactions:", "Remember our 4 dormant cardholders from Module 2 (`1,000 vs 996`)?"),
        ("q1_txn_count / q1_txn_total_usd:", "An absence from `transactions_df` genuinely means ZERO Q1 card swipes (`$0.00` spend, `0` count)!"),
        ("Golden Rule:", "Before typing `.fillna(0)`, ask: Does 'missing in the source feed' mean LITERALLY ZERO events, or UNKNOWN sensor/bureau telemetry?"),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "DOMAIN TEST BEFORE EVERY IMPUTE",
                  "Activity logs (`q1_txn_count`) allow `fillna(0)` when missing = inactive; Bureau/Demographic attributes (`credit_utilization_pct`) require Median Imputation or explicit `'Missing'` category!",
                  style="red")
    T.add_footer(s, 6, 50, FOOTER_TAG)
    T.set_notes(s, "25:00–30:00 | Zero != Missing Banking Semantics",
                "Contrast Module 2's 4 dormant customers (where missing in `transactions_df` legitimately means 0 swipes → `fillna(0)`) against Module 4's 9 bureau NaNs (where missing means unknown utilization → `fillna(0)` injects false 0% debt!). Also note `util / 0 = inf` division crash if income were ever zero-filled.",
                "Pause for 30 seconds before Block 2 Outliers.",
                "If `credit_limit` had missing values, would `.fillna(0)` break `spend_to_limit_ratio = spend / credit_limit`? (Yes—division by zero!)")

    # =========================================================================
    # SLIDE 7: Canonical Outliers & CreditHistory Snapshot (mslide07_img4.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • OUTLIER & CATEGORICAL SNAPSHOT", "Canonical EDA Findings: P99 Spend Cap ($13,899) & The A34 Reveal (81.0%)", "CORE 07/35")
    T.add_fitted_picture(s, MASTER_IMG7, 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "TWO COMMERCIAL BREAKTHROUGHS (MASTER SLIDE 7)",
                  "Left: Global IQR fence ($7,763) slices through Visa Infinite VIPs; P99 cap ($13,899) + flag isolates the 10 true anomalies. Right: A34 hits 81.0% Good vs 44.1% A30 — ALWAYS One-Hot Encode (drop='first')!",
                  style="gold")
    T.add_footer(s, 7, 50, FOOTER_TAG)
    T.set_notes(s, "30:00–34:00 | Master Outlier & CreditHistory Visual",
                "Present the Master Deck twin visual (`mslide07_img4.png`): on the left, see the dotted gray Global IQR fence (`$7,763`) slicing right through the middle of the `Visa Infinite` box! Now look up at the dashed gold P99 cap (`$13,899`)—it passes cleanly above ALL normal Infinite accounts while isolating the 10 red outlier fliers! On the right, witness `A34` topping 81% Good standing.",
                "Trace the dotted $7,763 line vs dashed gold $13,899 line across the 4 boxes.",
                "Just looking at that left boxplot: roughly what percentage of Visa Infinite cardholders sit ABOVE the dotted gray $7,763 fence? (Nearly 75%!)")

    # =========================================================================
    # SLIDE 8: 5-Part Concept Breakdown — Outlier Governance (IQR vs P99)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • 5-PART CONCEPT BREAKDOWN", "Outlier Governance: Why Global IQR Fails Stratified Portfolios", "CORE 08/35")
    T.add_five_part_grid(
        s, "TUKEY IQR FENCE VS. TIER-AWARE P99 WINSORIZATION",
        what_txt=[("Definition:", "Outlier governance caps or flags extreme values so squared-error regression and K-Means centroids aren't hijacked by anomalies."),
                  ("Winsorize vs Drop:", "Winsorization clips extreme tails to a ceiling while keeping every customer row—unlike deletion.")],
        why_txt=[("Banking Need:", "Textbook Global Tukey IQR assumes one uniform group, ignoring Classic ($656 median) vs Infinite ($8,543 median) tiers."),
                 ("VIP Danger:", "A blind global fence treats legitimate luxury/travel cardholders as data errors.")],
        how_txt=[("Tukey Fence Math:", "Portfolio Q3 ($4,177) + 1.5 x IQR ($2,391) = $7,763.50—slices right under Infinite's normal spend!"),
                 ("Tier-Aware P99:", "Fit p99 = X_train['spend'].quantile(0.99) ($13,899.10), build spend_outlier_flag first, then .clip(upper=p99).")],
        when_txt=[("Best Fit:", "Right-skewed continuous features (Skew +2.515, Range +120%) entering linear models or clustering."),
                  ("Watch Out:", "NEVER clip evaluation targets y_test—and NEVER build spend_outlier_flag AFTER clipping!")],
        visa_txt=[("Business Problem:", "10 spend spikes ($20.4K–$30.3K, led by Classic APEX-10642 at $30,335) inflate OLS Max Error to $13,901."),
                  ("Worked Walkthrough:", "Global IQR ($7,763) flags 167 accounts (73.8% = 118/160 Infinite VIPs!); P99 ($13,899) leaves 158/160 VIPs intact."),
                  ("Action & Result:", "Cuts max range 54%, drops skew (+2.515 -> +1.07), and powers Mod 5 Lasso down to $1,178 max error.")]
    )
    T.add_callout(s, "VIP RETENTION GOVERNANCE",
                  "Never deploy unsegmented univariate statistical filters on multi-tier banking portfolios—what looks like a 'Classic outlier' may be normal Visa Infinite revenue!",
                  style="red")
    T.add_footer(s, 8, 50, FOOTER_TAG)
    T.set_notes(s, "34:00–40:00 | 5-Part Breakdown: Outlier Winsorization",
                "Walk learners through Winsorization (named after biostatistician Charles Winsor): instead of deleting anomalous rows (`dropna`-style attrition) or crushing genuine VIPs with a low global fence, Winsorization caps values at a clean upper percentile (`P99 = $13,899`) AND saves a binary `spend_outlier_flag` so tree/risk models still know who surged past $13,899.",
                "Contrast Deletion vs Global IQR ($7,763) vs P99 Winsorization + Flag ($13,899).",
                "Why do we add `spend_outlier_flag` instead of simply overwriting `prev_quarter_spend` with no audit marker?")

    # =========================================================================
    # SLIDE 9: Quantifying Global IQR Damage (73.8% Infinite VIPs Hit!)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • QUANTIFIED COLLATERAL DAMAGE", "Proof: Global IQR ($7,763) Flags 73.8% of Visa Infinite Margin Engine", "CORE 09/35")
    T.add_fitted_picture(s, f"{CH}/mod4_iqr_vs_p99_damage.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.35, "GLOBAL IQR ($7,763) CASUALTIES", [
        ("Classic (278):", "`2` accts (`0.7%`)"),
        ("Platinum (332):", "`6` accts (`1.8%`)"),
        ("Signature (230):", "`41` accts (`17.8%`)"),
        ("Infinite (160):", "`118` accts (`73.8%` WIPED!)"),
        ("Total Flagged:", "`167` accts (`16.7%` of bank!)."),
    ], accent=T.RED, body_size=9.2)
    T.add_panel_card(s, 9.05, 3.72, 3.78, 2.22, "P99 WIN ($13,899.10) PRECISION", [
        ("Max Spend Cut:", "`$30,335 → $13,899` (-54% range!)."),
        ("VIP Protection:", "`158/160` healthy Infinite cards completely untouched!"),
        ("Anomalies Isolated:", "Catches top 1% (`10` extreme accts)."),
    ], accent=T.TEAL, body_size=9.2)
    T.add_callout(s, "COMMERCIAL DISASTER AVERTED",
                  "Remember Module 1: Visa Infinite is only 16% of accounts (`160`) yet drives 35.5% of spend (`$1.37M`) at 6.87% default! Clobbering `118/160` Infinite VIPs destroys Model 5 spend forecasts!",
                  style="red")
    T.add_footer(s, 9, 50, FOOTER_TAG)
    T.set_notes(s, "40:00–48:00 | Quantifying Global IQR Collateral Damage",
                "Look at those red bars on Slide 9: textbook Tukey `Q3 + 1.5*IQR = $7,763.49` flags 167 accounts—including 118 out of 160 Visa Infinite VIPs (73.8%) and 41 Signature accounts! Compare against the Teal P99 bars (`$13,899.10`), which cleanly cut tail range by 54% while leaving genuine VIP behavior intact.",
                "Highlight the 73.8% (118) red Visa Infinite spike on the left chart.",
                "Suppose your manager asked you to cap outliers separately WITHIN each card tier (`P99` per tier) vs Portfolio `P99 ($13,899)`—which protects `APEX-10642` Classic `$30,335` best?")

    # =========================================================================
    # SLIDE 10: Winsorization + Outlier Flag Code Implementation
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • PRODUCTION WINSORIZATION CODE", "Implementing Leak-Free P99 Capping & Outlier Audit Flagging", "CORE 10/35")
    T.add_code_panel(s, "CELL 5 CANONICAL WINSORIZATION & FLAG PATTERN",
"""# Step 1: Compute P99 Cap ONLY on Training Split in production (full portfolio audit ~$13,899.10)
p99_cap = X_train["prev_quarter_spend"].quantile(0.99)   # ~$13,899.10

# Step 2: Preserve anomaly telemetry BEFORE clipping!
for split in (X_train, X_test):
    split["spend_outlier_flag"] = (split["prev_quarter_spend"] > p99_cap).astype(int)
    split["spend_capped"]       = split["prev_quarter_spend"].clip(upper=p99_cap)

# Audit Verification (Portfolio seed=42):
# Exact P99 = $13,899.10 | Flagged Anomalies > $18K = 10 accounts
# Skewness drops: +2.515 -> +1.07 | Max Error in Regression plunges: $13,901 (OLS) -> $1,178 (Lasso!)""",
        0.50, 1.22, 8.25, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.95, 1.22, 3.88, 4.72, "TWO MANDATORY CODE RULES", [
        ("1. Order of Operations:", "Create `spend_outlier_flag` BEFORE `.clip(upper=p99_cap)`—once capped, `> p99_cap` turns False everywhere!"),
        ("2. Separate Target Protection:", "Wait—clip FEATURES (`prev_quarter_spend`), NEVER clip future test target values (`y_test next_quarter_spend`) when scoring RMSE!"),
        ("3. Audit Column Name:", "Never overwrite raw `prev_quarter_spend` silently in DBs; store `spend_capped` beside raw ledger spend."),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "SUBTLE BUG PREVENTION",
                  "If you compute `p99_cap` from `X_train` and save it as a fixed model artifact, future high-spend anomalies in `X_test` are automatically bounded safely before inference!",
                  style="gold")
    T.add_footer(s, 10, 50, FOOTER_TAG)
    T.set_notes(s, "48:00–60:00 | P99 Winsorization Code Walkthrough",
                "Walk line by line through the production capping pattern before the 60-minute midpoint. Spot the #1 ordering bug: if you call `.clip()` BEFORE computing `spend_outlier_flag`, every flag becomes 0! And warn everyone: cap predictor `X`, never alter `y_test` ground truth.",
                "Highlight `split['spend_outlier_flag']` coming BEFORE `split['spend_capped']`.",
                "Take a 5-minute stretch break at 01:00—when we return, we solve why Bureau Code `A34 ('Critical Account')` beats `A30` (`81% vs 44%`)!")

    # =========================================================================
    # SLIDE 11: 5-Part Concept Breakdown — Diagnostic Cross-Tab & Chi-Square
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • 5-PART CONCEPT BREAKDOWN", "Categorical Diagnostics: Frequency Cross-Tabs, Chi-Square (χ²) & Cramér's V", "CORE 11/35")
    T.add_five_part_grid(
        s, "CROSSTAB + CHI-SQUARE INDEPENDENCE TEST (χ² & CRAMÉR'S V)",
        what_txt=[("Definition:", "Cross-tab compares row default rates across text categories; Chi-Square tests significance vs chance, while Cramér's V scales strength [0, 1]."),
                  ("Effect Formula:", "V = sqrt(chi2 / (N x (min(r, c) - 1))) separates real signal strength from huge sample-size p-values.")],
        why_txt=[("Banking Need:", "Pearson r requires numbers—you cannot pass bureau codes (A30–A34 or Visa Tier) directly into .corr()."),
                 ("Encoding Check:", "Reveals whether risk increases smoothly (monotonic) or zigzags—guiding Ordinal vs One-Hot choice.")],
        how_txt=[("Python Calls:", "Build counts via ct = pd.crosstab(df['CreditHistory'], df['GoodBad']); pass to chi2, p, dof, _ = chi2_contingency(ct)."),
                 ("Percent View:", "Set normalize='index' inside pd.crosstab to read Good% vs Bad% per bureau tier directly.")],
        when_txt=[("Best Fit:", "Screening every categorical feature before encoding (OneHotEncoder vs ordinal integer mapping)."),
                  ("Watch Out:", "With N = 100K+ bank rows, tiny noise shows p < 0.001—check Cramér's V (V >= 0.15 = meaningful lift).")],
        visa_txt=[("Business Problem:", "Bureau codes run A30 ('No Credits') to A34 ('Critical Account')—junior analysts assume A34 means worst risk."),
                  ("Worked Walkthrough:", "Crosstab + Chi-Square yields chi2 = 38.53, p = 8.70e-8, V = 0.196—showing A34 hits 81.0% Good vs A30 at only 44.1%!"),
                  ("Action & Result:", "Exposes underwriting survivorship zigzag and mandates OneHotEncoder(drop='first') instead of backward 0–4 ordinal labels.")]
    )
    T.add_callout(s, "WHY CRAMÉR'S V COMPLEMENTS P-VALUE",
                  "With big `N=100,000+` bank datasets, tiny meaningless gaps yield `p < 0.001`. Cramér's `V = 0.196` measures true strength regardless of sample size (`V >= 0.15` = solid banking signal)!",
                  style="teal")
    T.add_footer(s, 11, 50, FOOTER_TAG)
    T.set_notes(s, "60:00–66:00 | 5-Part Breakdown: Crosstab, Chi-Square & Cramér's V",
                "Welcome back to Hour 8 (Block 3)! Pearson correlation measures numbers vs numbers; Chi-Square (`pd.crosstab` + `chi2_contingency`) tests categories vs categories. Notice why both `p` (`8.70e-08`) and Cramér's `V` (`0.196`) matter: `p` rejects random chance, while `V` scales strength cleanly from 0 to 1.",
                "Walk clockwise across the 5-Part Grid.",
                "Why couldn't we just run `df['CreditHistory'].corr(df['GoodBad'])` directly in Pandas? (Strings `A30–A34` throw a ValueError—you must inspect via Crosstab / Chi-Square first!)")

    # =========================================================================
    # SLIDE 12: Counterintuitive CreditHistory A34 Reveal + Table
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • THE A34 SURVIVORSHIP REVEAL", "Diagnostic Paradox: Why CreditHistory A34 Outperforms A30 (81.0% vs 44.1%)", "CORE 12/35")
    T.add_fitted_picture(s, f"{CH}/mod4_late_pay_and_a34.png", 0.50, 1.22, 8.20, 4.72)
    T.add_styled_table(s,
        ["Code", "Bad (0)", "Good (1)", "Good %"],
        [
            ["A30 (No Credits)", "19", "15", "44.1%"],
            ["A31 (All Paid This Bank)", "21", "26", "55.3%"],
            ["A32 (Existing Paid)", "174", "347", "66.6%"],
            ["A33 (Delay in Past)", "36", "57", "61.3%"],
            ["A34 (Critical/Other)", "58", "247", "81.0%"],
        ],
        left=8.85, top=1.22, width=3.98, height=2.65, col_widths=[1.75, 0.70, 0.72, 0.81], font_size=8.4,
        cell_fills={(0, 3): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (4, 3): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_panel_card(s, 8.85, 4.00, 3.98, 1.94, "SURVIVORSHIP MECHANISM", [
        ("Chi-Square Proof:", "`χ² = 38.53, p = 8.70e-8, V = 0.196`."),
        ("Why A34 Wins:", "Veteran multi-bank borrowers (`A34`) who passed Apex's underwriting screen show higher seasoned resilience than unproven thin-file `A30` (`44.1%`)!"),
    ], accent=T.NAVY, body_size=9.1)
    T.add_callout(s, "CRITICAL BANKING DISCOVERY",
                  "Had an analyst guessed blindly from label names ('Critical = worst = 4, No Credits = best = 0') and used Ordinal 0–4 encoding, the slope would point 100% BACKWARD!",
                  style="red")
    T.add_footer(s, 12, 50, FOOTER_TAG)
    T.set_notes(s, "66:00–74:00 | The Counterintuitive CreditHistory A34 Finding",
                "Stop and savor this genuine classic German-Credit / Apex-Bank revelation: look at the table on the right! Thin-file `A30` posts ONLY 44.1% Good (`55.9%` default!), `A32` posts 66.6%, `A33` dips to 61.3%, and `A34` ('Critical / Other Credits Existing') hits a stunning 81.0% Good (`χ² = 38.53, V = 0.196`)! That is multi-lender underwriting survivorship in action—proving why non-monotonic bureau codes MUST NEVER be ordinally numbered 0–4.",
                "Trace the upward zigzag line (`44.1% -> 55.3% -> 66.6% -> 61.3% -> 81.0%`) on the right plot.",
                "Notice the dip from `A32` (66.6%) down to `A33` (61.3%) and jump up to `A34` (81.0%): can any single straight line (`Ordinal 0, 1, 2, 3, 4`) in Logistic Regression accurately fit an up-down-up zigzag?")

    # =========================================================================
    # SLIDE 13: Categorical Encoding Strategy — Ordinal Trap vs OneHot(drop='first')
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • ENCODING GOVERNANCE (EXAM Q18)", "One-Hot Encoding (drop='first') vs. The Ordinal 0–4 & Dummy Traps", "EXAM Q18", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 5.95, 2.35, "BAD: ORDINAL MAPPING {A30:0 ... A34:4}", [
        ("Fake Spacing Assumption:", "Forces linear Logistic Regression to assume `A34` is `4×` worse (or better) than `A31` along one rigid line."),
        ("Zigzag Failure:", "Cannot model `A32 (66.6%) > A33 (61.3%) < A34 (81.0%)` non-monotonic risk shifts!"),
    ], accent=T.RED, body_size=9.7)
    T.add_panel_card(s, 0.50, 3.75, 5.95, 2.18, "GOOD: OneHotEncoder(drop='first')", [
        ("Independent Weights:", "Gives `A31`, `A32`, `A33`, `A34` individual log-odds weights vs `A30` baseline!"),
        ("Dummy Trap Fix:", "`drop='first'` drops 1 reference column (`K - 1 = 4`) so columns never sum to `1.0` (`VIF = ∞` avoided)!"),
    ], accent=T.TEAL, body_size=9.7)
    T.add_code_panel(s, "ONE-HOT ENCODING + DUMMY TRAP VERIFICATION",
"""# Pattern 1 (Pandas Quick Exploration):
X = pd.get_dummies(df, columns=["card_tier", "CreditHistory"], drop_first=True, dtype=int)
# Creates 3 Tier dummies (Base=Classic) + 4 CreditHistory dummies (Base=A30)

# Pattern 2 (Production Scikit-Learn Pipeline — ZERO Leakage!):
from sklearn.preprocessing import OneHotEncoder
ohe = OneHotEncoder(drop="first", handle_unknown="ignore", sparse_output=False)
# Note: Only pass handle_unknown='ignore' cleanly (drop='first' + ignore warns cleanly in modern sklearn)""",
        6.68, 1.25, 6.15, 4.68, code_size=8.6)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q18)",
                  "Exam Rule: How should unordered or non-monotonic categorical text features (`CreditHistory`, `card_tier`) be encoded before Linear/Logistic Regression? One-Hot Encoding / Dummy Variables!",
                  style="gold")
    T.add_footer(s, 13, 50, FOOTER_TAG)
    T.set_notes(s, "74:00–82:00 | One-Hot Encoding & Dummy Variable Trap (Q18)",
                "Cement Exam Q18: categorical codes without true numeric spacing MUST use One-Hot Encoding (Dummy Variables) — NOT ordinal integers `0, 1, 2, 3, 4`! Also highlight `drop='first'`: keeping all 5 columns alongside an OLS intercept creates exact collinearity (`A30+A31+A32+A33+A34 == 1`) known as the Dummy Variable Trap.",
                "Contrast both left cards (`Ordinal Trap` vs `drop='first'`) and highlight `pd.get_dummies(..., drop_first=True)` vs `OneHotEncoder`.",
                "If `card_tier` has 4 levels (Classic, Platinum, Signature, Infinite), how many dummy columns remain after `drop='first'`? (3 columns!)")

    # =========================================================================
    # SLIDE 14: Delinquency Cliff Discovery (4.17× Multiplier)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • DELINQUENCY NON-LINEARITY", "Late Payments Cliff: Default Risk Jumps 4.17x From 0 to 2+ Late Events", "CORE 14/35")
    T.add_fitted_picture(s, f"{CH}/mod4_late_pay_and_a34.png", 0.50, 1.22, 8.20, 4.72)
    T.add_panel_card(s, 8.88, 1.22, 3.95, 2.35, "EXACT CLIFF TELEMETRY (LEFT)", [
        ("0 Late (n=712):", "`19.10%` Bad (`136` defaults / `576` Good)"),
        ("1 Late (n=180):", "`47.78%` Bad (`86` defaults / `94` Good)"),
        ("2+ Late (n=108):", "`79.63%` Bad (`86` defaults / `22` Good)"),
        ("Risk Multiplier:", "`79.63 / 19.10 = 4.17x` default jump!"),
    ], accent=T.RED, body_size=9.3)
    T.add_panel_card(s, 8.88, 3.72, 3.95, 2.22, "POLICY & TREE PREVIEW", [
        ("Threshold Trigger:", "Recall Hour 1 `assign_risk_band(util, late >= 2) -> High Risk`—this 79.63% empirical cliff validates our rule!"),
        ("Tree Split Power:", "Explains why Module 6 Trees branch immediately at `late >= 1.5`!"),
    ], accent=T.TEAL, body_size=9.3)
    T.add_callout(s, "CREDIT POLICY VALIDATION",
                  "Almost 4 out of 5 cardholders (`79.63%`) hitting 2+ trailing late payments default—justifying automatic credit-line freezes paired with utilization monitoring.",
                  style="red")
    T.add_footer(s, 14, 50, FOOTER_TAG)
    T.set_notes(s, "82:00–90:00 | Delinquency Risk Cliff (4.17x Multiplier)",
                "Shift attention to the left panel (`Delinquency Nonlinearity`): at 0 late payments (`n=712`), default rate is 19.10%. At 1 late payment (`n=180`), it more than doubles to 47.78%. At 2+ late payments (`n=108`), it skyrockets to 79.63%—a 4.17× default multiplier validating Module 2's `assign_risk_band` policy!",
                "Point directly at the teal → gold → red staircase reaching 79.63%.",
                "Even if `late_payments_12m = 0`, 136 accounts (`19.10%`) still defaulted—what OTHER variable pushes healthy payers into default? (High `credit_utilization_pct`!)")

    # =========================================================================
    # SLIDE 15: 5-Part Concept Breakdown — Domain Feature Engineering
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • 5-PART CONCEPT BREAKDOWN", "Domain Banking Feature Engineering: Turning Raw Columns Into Signals", "CORE 15/35")
    T.add_five_part_grid(
        s, "ENGINEERED FINANCIAL RATIOS & INTERACTION SIGNALS",
        what_txt=[("Definition:", "Constructing ratios (Util / Income, Spend / Limit, Spend / TxnCount) and outlier flags from raw columns to expose compound credit stress."),
                  ("Ratio Power:", "Captures multiplicative risk—70% utilization hits far harder on $35K income than $200K income.")],
        why_txt=[("Banking Need:", "Linear OLS/LogReg add variables separately (w1*Util + w2*Income), missing compound debt-to-earnings stress."),
                 ("Signal Lift:", "Engineering utilization_income_stress jumps default correlation to r = -0.587 (beating standalone income at +0.36)!")],
        how_txt=[("Zero-Div Guard:", "Use np.maximum(txn_count, 1) in denominators so 4 dormant zero-swipe accounts never produce inf or NaN."),
                 ("Order of Ops:", "Engineer ratios AFTER Median imputation & P99 spend capping, and BEFORE StandardScaler.")],
        when_txt=[("Best Fit:", "Banking risk scorecards, line turnover velocity monitoring, and high-ticket persona clustering (Mod 5–7)."),
                  ("Watch Out:", "Check VIF after adding ratios—correlated denominators can trigger collinearity handled by Lasso in Mod 5.")],
        visa_txt=[("Business Problem:", "Two Platinum holders both carry 65% utilization—one earns $140K/yr and the other earns just $38K/yr."),
                  ("Worked Walkthrough:", "utilization_income_stress scores 1.71 vs 0.46 (separating defaults at r = -0.587), while spend_to_limit tracks turnover velocity (r = -0.277)."),
                  ("Action & Result:", "Equips Mod 5–7 with 4 interpretable banking signals while guarding against zero-division crashes on all 1,000 IDs.")]
    )
    T.add_callout(s, "DOMAIN EDGE OVER GENERIC AUTOML",
                  "Generic AI tools don't know payments economics; banking ratios (`Spend / Credit Limit` = line velocity, `Util / Income` = debt-to-earnings burden) unlock true predictive lift.",
                  style="gold")
    T.add_footer(s, 15, 50, FOOTER_TAG)
    T.set_notes(s, "90:00–94:00 | Block 4: Domain Feature Engineering",
                "Welcome to Block 4 (final 30 minutes)! Raw CRM/bureau fields treat income and utilization separately—yet 70% utilization on a $35K earner signals far sharper stress than 70% utilization on a $200K earner. That's why we engineer ratios!",
                "Walk the 5-Part Grid highlighting the division guard `max(total_txn_count_qtr, 1)`.",
                "Remember those 4 dormant accounts with 0 transactions? What happens to `spend_capped / total_txn_count_qtr` if you forget `np.maximum(..., 1)`? (`ZeroDivisionError / NaN / inf`!)")

    # =========================================================================
    # SLIDE 16: Engineered Ratios Telemetry & Impact
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • MASTER RATIO CATALOGUE", "Four Engineered Visa × Apex Features & Empirical Target Correlations", "CORE 16/35")
    T.add_styled_table(s,
        ["Engineered Feature", "Exact Mathematical Formula", "Banking Meaning & Signal Strength"],
        [
            ["utilization_income_stress", "`util_imputed / annual_income_k`", "Captures debt burden relative to earnings capacity (`r = -0.587` / `-0.547` vs GoodBad!)"],
            ["spend_to_limit_ratio", "`spend_capped / credit_limit`", "Quarterly credit-line turnover velocity (`r = -0.2768` vs GoodBad; separates revolvers)"],
            ["avg_ticket_size", "`spend_capped / max(total_txn_count_qtr, 1)`", "Distinguishes high-ticket luxury travel (`$344` Infinite) from frequent micro-swipes"],
            ["spend_outlier_flag", "`(prev_quarter_spend > 13899.10).astype(int)`", "Binary 0/1 audit marker preserving top-1% (`10` anomalies) after P99 capping"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.00, col_widths=[2.65, 4.10, 5.583], font_size=9.4,
        cell_fills={(0, 0): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (3, 0): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_kpi_card(s, 0.50, 4.42, 3.00, 1.50, "STRESS CORRELATION", "r = -0.587", "Strong default signal (Slide 8)", accent=T.TEAL)
    T.add_kpi_card(s, 3.61, 4.42, 3.00, 1.50, "SPEND/LIMIT LINK", "r = -0.2768", "Line turnover velocity vs GoodBad", accent=T.NAVY)
    T.add_kpi_card(s, 6.72, 4.42, 3.00, 1.50, "INCOME/LIMIT LINK", "r = -0.2702", "Credit cushion vs GoodBad", accent=T.GOLD)
    T.add_kpi_card(s, 9.83, 4.42, 3.00, 1.50, "ZERO-DIV GUARD", "max(txns, 1)", "Safe on 4 dormant accounts", accent=T.RED)
    T.add_callout(s, "ENGINEERING SAFETY RULE",
                  "Remember to drop `spend_capped` vs raw `prev_quarter_spend` redundancy and inspect VIF before leaving all ratios inside unregularized OLS (Module 5)!",
                  style="navy")
    T.add_footer(s, 16, 50, FOOTER_TAG)
    T.set_notes(s, "94:00–98:00 | Engineered Ratio Catalogue & Signals",
                "Detail all 4 Master Slide 8 engineered features cleanly side by side. Notice how `utilization_income_stress` achieves `r = -0.587` (`Master Slide 8`), beating standalone income (`+0.36`), and how `max(total_txn_count_qtr, 1)` protects against division by zero on our 4 zero-activity dormant accounts!",
                "Point to the 4 KPI metric cards confirming exact correlations.",
                "Why did `avg_txn_ticket` post near-zero correlation (`r = +0.0203`) with `GoodBad`, yet still helps Module 7 Customer Segmentation? (Affluent travelers have huge average tickets even if both Dormant & Everyday pay on time!)")

    # =========================================================================
    # SLIDE 17: Feature Selection & Redundancy Pre-Audit
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • PRE-MODELING AUDIT", "Target Isolation & Collinearity Pruning Before Entering Module 5", "CORE 17/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "THREE NON-FEATURE COLUMNS TO EXCLUDE STRICTLY", [
        ("1. Identifier Keys (`customer_id`):", "Arbitrary IDs (`APEX-10001..APEX-11000`) carry zero predictive generalization—memorizing IDs causes pure overfitting!"),
        ("2. Future Targets (`next_quarter_spend`, `GoodBad`):", "NEVER feed `GoodBad` when predicting spend or vice versa across future horizons if unavailable at scoring time!"),
        ("3. Hidden Ground Truth (`true_persona`):", "Latent synthetic cluster label (`0..3`)—MUST be dropped completely in Module 7 Unsupervised Clustering (used ONLY post-hoc for `ARI = 0.9915`)!"),
    ], accent=T.RED, body_size=9.9)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "COLLINEARITY PRUNING CHECK (MOD 3 → MOD 5)", [
        ("Redundant Pair:", "`prev_quarter_spend` vs `avg_monthly_spend` correlate at `r = +0.999` (core) → `VIF = 14.17`!"),
        ("Module 5 Experiment Plan:", "Compare OLS WITH `avg_monthly_spend` (`VIF=14.17`, noisy weights) vs Clean Multiple OLS (`avg_monthly_spend` removed, `R²=0.9452`) vs Lasso L1 (`α=25`) (`R²=0.9811`)!"),
        ("Payoff:", "Feature preparation makes explicit choices about redundancy instead of blindly dumping all 16 columns into `.fit()`."),
    ], accent=T.TEAL, body_size=9.9)
    T.add_callout(s, "ZERO TARGET CONTAMINATION MANDATE",
                  "Audit `X.columns` explicitly right before `train_test_split`: confirm `customer_id`, `true_persona`, and cross-mandate targets never slip into `X`!",
                  style="red")
    T.add_footer(s, 17, 50, FOOTER_TAG)
    T.set_notes(s, "98:00–101:00 | Feature Pruning & Target Exclusion Governance",
                "Catch three subtle disasters before any learner touches Scikit-Learn in Module 5: leaking `customer_id`, feeding `true_persona` into Clustering (`ARI = 1.0` cheating!), and leaving redundant `avg_monthly_spend` inside unregularized OLS (`VIF = 14.17`).",
                "Walk through all 3 forbidden columns on the left panel.",
                "In Module 7 Unsupervised Clustering, if someone forgets to drop `true_persona` and `GoodBad`, what happens—and why would that ruin executive credibility?")

    # =========================================================================
    # SLIDE 18: 5-Part Concept Breakdown — Feature Scaling (Standard vs MinMax)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • 5-PART CONCEPT BREAKDOWN", "Feature Scaling: Why $40,600 Limits Drown Out Late Payments Without z-Scores", "EXAM Q20", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_five_part_grid(
        s, "STANDARDSCALER (Z-SCORE) VS. MINMAXSCALER ([0, 1])",
        what_txt=[("Definition:", "StandardScaler centers features to Mean = 0, SD = 1 via z = (x - mu)/sd; MinMaxScaler maps into [0, 1] via (x - min)/(max - min)."),
                  ("Worked Z-Score:", "A card with $26,000 limit (mean $11,400, sd $8,883) maps cleanly to z = (26,000 - 11,400) / 8,883 = +1.64 SD.")],
        why_txt=[("Banking Need:", "Credit limits ($40.6K) dwarf late_payments (0–3) by >10,000x, drowning delinquency in L1/L2 penalties, LogReg, and K-Means."),
                 ("Equal Voice:", "Scaling gives behavioral frequency, risk flags, and dollars fair mathematical weight.")],
        how_txt=[("Leakage Shield:", "Wrap StandardScaler() inside ColumnTransformer so Mean and SD fit strictly on X_train before transforming X_test."),
                 ("Tail Alternative:", "If outliers aren't P99-capped first, RobustScaler uses (x - Median) / IQR cleanly.")],
        when_txt=[("MUST Scale:", "Ridge, Lasso, ElasticNet, Logistic Regression, K-Means, Agglomerative Clustering, PCA."),
                  ("Scale-Invariant:", "Decision Trees and Random Forests split monotonically on rank thresholds—zero scaling needed.")],
        visa_txt=[("Business Problem:", "Unscaled limits ($40.6K) overwhelm late counts (0–3) and cross-border ratios during distance clustering and L1 regularization."),
                  ("Worked Walkthrough:", "Any remaining $30,335 outlier crushes MinMaxScaler for 990 core users into [0.0, 0.35], while StandardScaler holds clean Mean=0, SD=1 resolution."),
                  ("Action & Result:", "Powers Mod 5 Lasso (RMSE $447) and lets Mod 7 K-Means achieve clean 4-persona separation (Silhouette 0.5794).")]
    )
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q20)",
                  "Exam Rule: `StandardScaler` standardizes features to Mean = 0, Standard Deviation = 1 (`z-score`). `MinMaxScaler` maps strictly to `[0, 1]` (but is outlier-fragile!).",
                  style="gold")
    T.add_footer(s, 18, 50, FOOTER_TAG)
    T.set_notes(s, "101:00–104:00 | 5-Part Breakdown: Feature Scaling (Q20)",
                "Clarify Q20 definitively: `StandardScaler` transforms every feature to `Mean = 0, SD = 1` (`z-score`). Why do banks prefer `StandardScaler` over `MinMaxScaler`? Because MinMax divides by `max - min` (remember Range +120%!) so a single outlier squishes 99% of customers near zero!",
                "Highlight `credit_limit` ($40,600) vs `late_payments_12m` (0–3) scale imbalance.",
                "In L1 Lasso (`α=25`, Mod 5), what happens to feature coefficients if one predictor is measured in pennies (`385,000`) and another in years (`4`) without `StandardScaler`? (The penalty crushes years unfairly!)")

    # =========================================================================
    # SLIDE 19: Visualizing StandardScaler vs. MinMaxScaler + Ratios
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • EMPIRICAL SCALER PROOF (EXAM Q20)", "Visual Proof: Stress-Ratio Separation & StandardScaler Outlier Resilience", "CORE 19/35")
    T.add_fitted_picture(s, f"{CH}/mod4_engineered_and_scalers.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.30, "LEFT: RATIO SIGNAL", [
        ("Separation:", "Bad (0) borrowers carry dramatically steeper `utilization_income_stress` medians than healthy payers (`1`)!"),
        ("Effect:", "Captures joint debt-to-income shock cleanly."),
    ], accent=T.TEAL, body_size=9.3)
    T.add_panel_card(s, 9.05, 3.68, 3.78, 2.26, "RIGHT: SCALER COMPARISON", [
        ("Red MinMax [0, 1]:", "Crushes 990 core accounts tightly into `[0.0, 0.35]`!"),
        ("Teal StandardScaler:", "Spreads customers smoothly (`Mean=0, SD=1`) preserving true signal resolution!"),
    ], accent=T.NAVY, body_size=9.3)
    T.add_callout(s, "ROBUSTSCALER ALTERNATIVE",
                  "If you ever CANNOT winsorize heavy tails beforehand, `RobustScaler()` scales by `(x - Median) / IQR`—completely immune to `$30,335` anomalies!",
                  style="teal")
    T.add_footer(s, 19, 50, FOOTER_TAG)
    T.set_notes(s, "104:00–106:00 | Engineered Ratio Boxplot & Scaler KDE",
                "Zoom into the right KDE plot comparing `StandardScaler` vs `MinMaxScaler`: notice how the red `MinMaxScaler` curve jams almost everyone below 0.35 because `$30,335` stole 1.0, whereas teal `StandardScaler` gives smooth z-scores (`Mean=0, SD=1`)!",
                "Point to the clean median separation in `utilization_income_stress` on the left panel.",
                "Which scaler uses Median and IQR instead of Mean and SD? (`RobustScaler`!)")

    # =========================================================================
    # SLIDE 20: Mandatory Scaling Governance Matrix
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • MODEL GOVERNANCE MATRIX", "Which Algorithms MUST Be Scaled vs. Which Are Scale-Invariant?", "CORE 20/35")
    T.add_fitted_picture(s, f"{CH}/mod4_scaling_matrix.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "RULE ACROSS MODULES 5, 6 & 7",
                  "ANY model using Regularization Penalties (Ridge/Lasso), Gradient Weights (LogReg), or Euclidean/Variance Distances (K-Means/Ward/PCA) MUST scale; Tree threshold splits are scale-invariant!",
                  style="navy")
    T.add_footer(s, 20, 50, FOOTER_TAG)
    T.set_notes(s, "106:00–108:00 | Scaling Matrix Across Mods 5, 6 & 7",
                "Memorize this governance matrix before entering Modules 5–7: Left side (`MUST SCALE`) includes Ridge, Lasso, ElasticNet, Logistic Regression, K-Means, Ward Clustering, and PCA. Right side (`SCALE-INVARIANT`) contains Decision Trees and Random Forests because binary cuts like `util > 49.5%` depend only on monotonic ordering, NOT units!",
                "Connect both columns directly to Modules 5, 6, and 7 ahead.",
                "Wait—does scaling change a Decision Tree's accuracy at all? (No—0% change! Keeping Trees unscaled makes tree split rules directly human-readable in real dollars!)")

    # =========================================================================
    # SLIDE 21: Zero-Leakage Pipeline Flow (Exam Q19)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • LEAKAGE PREVENTION ARCHITECTURE (EXAM Q19)", "Zero Data Leakage Rule: Split FIRST — Fit Imputers & Scalers ONLY on X_train!", "EXAM Q19", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_fitted_picture(s, f"{CH}/mod4_pipeline_leakage.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q19)",
                  "Exact exam question: Why MUST `SimpleImputer`, `StandardScaler`, and `OneHotEncoder` be fit STRICTLY on `X_train` and only `.transform()` called on `X_test`? To prevent Data Leakage!",
                  style="red")
    T.add_footer(s, 21, 50, FOOTER_TAG)
    T.set_notes(s, "108:00–111:00 | Zero-Leakage Pipeline Flow (Q19)",
                "Project this red-vs-teal workflow diagram and burn Q19 into every learner's muscle memory: if you fit `StandardScaler` or `SimpleImputer` BEFORE `train_test_split`, `X_test` mean, standard deviation, and median leak backward into `X_train`! Always split FIRST (`train_test_split`), then `.fit(X_train)` inside `Pipeline`, and strictly `.transform(X_test)`.",
                "Trace Step 1 (`Split FIRST`) → Step 2 (`fit on X_train`) → Step 3 (`transform X_test`).",
                "What happens during 5-fold Cross-Validation (`GridSearchCV`, Mod 6) if you scaled `X_train` once before calling CV vs wrapping `StandardScaler` INSIDE a Scikit-Learn `Pipeline`? (Scaling outside CV still leaks validation-fold stats—Pipeline stops CV leakage too!)")

    # =========================================================================
    # SLIDE 22: Production ColumnTransformer Code Pattern
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • PRODUCTION SKLEARN CODE", "Writing a Zero-Leakage ColumnTransformer + Pipeline in 14 Lines", "CORE 22/35")
    T.add_code_panel(s, "CANONICAL PRODUCTION PIPELINE (Master Slide 8 & Notebook 04 Pattern)",
"""from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

preprocessor = ColumnTransformer(transformers=[
    ("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num_cols),
    ("cat", OneHotEncoder(drop="first", sparse_output=False), cat_cols),
])
X_train_ready = preprocessor.fit_transform(X_train)   # FITS medians, means, SDs ONLY on X_train!
X_test_ready  = preprocessor.transform(X_test)        # APPLIES frozen X_train parameters!""",
        0.50, 1.22, 12.333, 4.65, code_size=8.8)
    T.add_callout(s, "ONE-ARTIFACT PRODUCTION DEPLOYMENT",
                  "Wrapping `preprocessor` + estimator into one `Pipeline([('prep', preprocessor), ('clf', LogisticRegression())])` lets Apex serialize ONE `.joblib` artifact guaranteeing identical live scoring!",
                  style="teal")
    T.add_footer(s, 22, 50, FOOTER_TAG)
    T.set_notes(s, "111:00–113:00 | ColumnTransformer Code Pattern",
                "Show learners how concise zero-leakage engineering actually is in Scikit-Learn: 14 lines bundle numeric median imputation + `StandardScaler` cleanly beside `OneHotEncoder(drop='first')` inside `ColumnTransformer`. One `.fit_transform(X_train)` and `.transform(X_test)` eliminates every manual leakage bug forever.",
                "Highlight line 14 (`fit_transform(X_train)`) vs line 15 (`transform(X_test)`).",
                "Why did line 7 pass `stratify=y` inside `train_test_split`? (Ensures exact `69.2% Good / 30.8% Bad` ratio in both train and holdout splits!)")

    # =========================================================================
    # SLIDE 23: Model-Ready Encoded Feature Matrix Verification (1,000 × 17)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • PRE-MODELING VERIFICATION", "Auditing the 17-Column Model-Ready Feature Matrix & Scaled Moments", "CORE 23/35")
    T.add_panel_card(s, 0.50, 1.22, 6.10, 4.70, "ENCODED FEATURE SCHEMA (NB04 CELL 9: 1,000 × 17)", [
        ("Numeric Core + Ratios (10):", "`age`, `annual_income_k`, `credit_limit`, `credit_utilization_pct` (0 NaNs!), `tenure_months`, `late_payments_12m`, `spend_capped`, `cross_border_pct`, `spend_to_limit_ratio`, `avg_txn_ticket`."),
        ("Card Tier Dummies (3):", "`card_tier_Visa Infinite`, `_Platinum`, `_Signature` (Reference = `Visa Classic`)."),
        ("CreditHistory Dummies (4):", "`CreditHistory_A31`, `_A32`, `_A33`, `_A34` (Reference = `A30` baseline)."),
        ("Zero Missingness Proof:", "`isnull().sum().sum() == 0` verified!"),
    ], accent=T.NAVY, body_size=9.5)
    T.add_styled_table(s,
        ["X_train Verification Metric", "Before Scaling", "After fit_transform(X_train)"],
        [
            ["annual_income_k Mean / SD", "$84.7K / $38.4K", "Mean = 0.00  |  SD = 1.00"],
            ["credit_limit Mean / SD", "$13,030 / $8,883", "Mean = 0.00  |  SD = 1.00"],
            ["credit_utilization_pct Mean / SD", "35.50% / 27.39%", "Mean = 0.00  |  SD = 1.00"],
            ["X_test Mean / SD (from X_train params)", "Test split scale", "Near ~0.00 / ~1.00 (NEVER refit on X_test!)"],
            ["Missing Values (`NaN` count)", "9 NaNs in Bureau", "0 NaNs across 100% of matrix!"],
        ],
        left=6.80, top=1.22, width=6.03, height=4.70, col_widths=[2.35, 1.48, 2.20], font_size=8.7,
        cell_fills={(r, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for r in [0, 1, 2, 4]}
    )
    T.add_callout(s, "GREEN LIGHT CHECKLIST PASSED",
                  "Note why `X_test` scaled mean/SD sits *near* 0.00/1.00 rather than identically 0.00/1.00—that subtle discrepancy PROVES zero data leakage from `X_test`!",
                  style="gold")
    T.add_footer(s, 23, 50, FOOTER_TAG)
    T.set_notes(s, "113:00–115:00 | Verifying the 17-Column Transformed Matrix",
                "Verify every detail in NB04 Cell 9: 10 continuous features + 3 Tier dummies + 4 CreditHistory dummies = 17 clean numeric columns with zero NaNs and exact `Mean = 0.00, SD = 1.00` on `X_train`. Point out a pro QA sanity check: if `X_test` scaled mean is EXACTLY 0.000000, someone accidentally ran `fit_transform(X_test)` and leaked test statistics!",
                "Check Row 4 on the table (`Near ~0.00 / ~1.00`) and explain why slight offset proves clean generalization.",
                "What reference category gets absorbed into the model intercept when `drop_first=True` creates `_Platinum, _Signature, _Infinite`? (`Visa Classic`!)")

    # =========================================================================
    # SLIDE 24: Module 4 Guided Practice Lab Brief (Cell 11)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • GUIDED PRACTICE LAB (CELL 11)", "10-Minute Feature Prep Sprint: Ratios, Imputation Parity & Late Cliff", "LAB 24/35", badge_bg=T.TEAL, badge_fg=T.WHITE)
    tasks4 = [
        ("TASK 1 • ENGINEERED RATIO CORRELATIONS", "Compute correlations of `spend_to_limit_ratio`, `avg_txn_ticket`, and `income_to_limit_ratio` against `GoodBad`. Which engineered ratio correlates most strongly?", T.NAVY),
        ("TASK 2 • POST-TREATMENT ZERO-NaN VERIFY", "Compare `df_dropped` vs `df_med_imp` total missing counts via `.isnull().sum().sum()`. Confirm BOTH reach `0` while comparing final row counts (`991` vs `1,000`).", T.TEAL),
        ("TASK 3 • DELINQUENCY CLIFF LIFT", "Verify default rates for `late_payments_12m == 0` vs `>= 2` and calculate the exact relative risk multiplier (`lift ratio`).", T.RED),
        ("TASK 4 • LEAK-FREE PIPELINE AUDIT", "Build a `ColumnTransformer` with Median Impute + `StandardScaler` + `OneHotEncoder(drop='first')` and confirm `X_train` mean/SD = `0.00 / 1.00`.", T.GOLD),
    ]
    for i, (th, tb_s, acc) in enumerate(tasks4):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 2) * 6.26, 1.22 + (i // 2) * 2.44, 6.06, 2.26, th, [tb_s], accent=acc, title_color=tc, body_size=10.1)
    T.add_callout(s, "LAB SPRINT PROMPT (CELL 11)",
                  "Verify every output matches the reconciled `seed=42` numbers on Slide 25 before entering certification review!",
                  style="gold")
    T.add_footer(s, 24, 50, FOOTER_TAG)
    T.set_notes(s, "LAB SLIDE 24 | Module 4 Guided Practice Lab",
                "Give cohorts 5–8 minutes in Cell 11 of Notebook 04 to reproduce the 4 lab verification tasks cleanly before revealing Slide 25.",
                "Highlight Task 1 (checking `spend_to_limit_ratio`) and Task 3 (`4.17x` late lift).",
                "Remember: in Task 3, is `GoodBad == 1` Good or Default? (`GoodBad == 1` is Good, so Default Rate = `(1 - df['GoodBad'].mean()) * 100`!)")

    # =========================================================================
    # SLIDE 25: Guided Practice Lab Verified Outputs
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • VERIFIED LAB OUTPUTS", "Module 4 Guided Lab Solutions: Exact Reconciled seed=42 Results", "CORE 25/35")
    T.add_styled_table(s,
        ["Task", "Canonical Verification Code", "Verified Exact Output (seed=42)"],
        [
            ["1. Ratio Correlations", "`eda_df[ratios + ['GoodBad']].corr()['GoodBad']`", "`spend_to_limit: -0.2768`, `income_to_limit: -0.2702`, `avg_ticket: +0.0203`"],
            ["2. Missingness Parity", "`df_dropped.isnull().sum().sum()` vs `df_med_imp`", "`df_dropped: 0 NaNs (991 rows)` | `df_med_imp: 0 NaNs (1,000 rows, 26.83% med)`"],
            ["3. Delinquency Cliff", "`1 - mean(GoodBad)` at `late==0` vs `late>=2`", "`0 late: 19.10% default` → `2+ late: 79.63% default` (4.17x risk jump!)"],
            ["4. ColumnTransformer", "`prep.fit_transform(X_train)` → `X_test`", "`(750, 17)` train scaled `mean=0.00 / sd=1.00`; `(250, 17)` leak-free test!"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.10, col_widths=[2.05, 4.45, 5.833], font_size=9.3,
        cell_fills={(1, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (2, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_kpi_card(s, 0.50, 4.48, 3.00, 1.48, "IMPUTED TOTAL NaNs", "0 / 1,000", "26.83% median preserved", accent=T.TEAL)
    T.add_kpi_card(s, 3.61, 4.48, 3.00, 1.48, "LATE PAY LIFT", "4.17x", "19.10% → 79.63% Default", accent=T.RED, val_color=T.RED)
    T.add_kpi_card(s, 6.72, 4.48, 3.00, 1.48, "SPEND/LIMIT RATIO", "r = -0.2768", "Top velocity ratio vs GoodBad", accent=T.NAVY)
    T.add_kpi_card(s, 9.83, 4.48, 3.00, 1.48, "PIPELINE MATRIX", "17 Cols Ready", "Leak-free fit on X_train only", accent=T.GOLD)
    T.add_callout(s, "LAB SIGN-OFF",
                  "100% numeric reconciliation confirmed across missingness, P99 outlier capping, delinquency nonlinearity, and leak-free ColumnTransformer output.",
                  style="teal")
    T.add_footer(s, 25, 50, FOOTER_TAG)
    T.set_notes(s, "LAB SOLUTIONS 25 | Verified Notebook 04 Outputs",
                "Walk learners crisply across all 4 solution rows and KPI cards confirming `0 NaNs`, `4.17x` late lift, `-0.2768` spend-to-limit velocity signal, and the 17-column scaled matrix.",
                "Highlight how `(1 - df['GoodBad'].mean())` converts `Good=1` survival rate directly into Bad default probability.",
                "All 4 lab checks verified cleanly?")

    # =========================================================================
    # SLIDE 26: Top 6 Production Feature Prep Pitfalls
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • DEFENSIVE PIPELINE AUDITING", "Six Preprocessing Mistakes That Silently Corrupt Production Risk Scores", "CORE 26/35")
    T.add_styled_table(s,
        ["#", "Preprocessing Pitfall", "Concrete Banking Failure", "Production Fix"],
        [
            ["1", "Fitting Scaler/Imputer Before Split", "Test holdout mean/SD leaks into train (`fake high AUC`) → Q19.", "Wrap in `Pipeline` + `ColumnTransformer`; fit ONLY on `X_train`."],
            ["2", "Zero-Filling `credit_utilization_pct`", "Scores unknown bureau accounts as 0% debt-free (`9` risky rows hidden).", "Impute with `X_train` median (`26.83%`) + optional missing indicator."],
            ["3", "Global IQR Filter (`$7,763`) on Spend", "Slices through `118/160 (73.8%)` of Visa Infinite VIP margin engine!", "Use Tier-Aware `P99` capping (`$13,899`) + `spend_outlier_flag`."],
            ["4", "Ordinal `0–4` Encoding on `A30–A34`", "Assumes monotonic order when `A34` is `81.0%` Good vs `A30` `44.1%`! → Q18.", "Always apply `OneHotEncoder(drop='first')` on nominal codes."],
            ["5", "Forgetting `drop='first'` in Dummies", "Dummy Trap: all 5 OHE cols sum to `1.0`, making OLS singular!", "Pass `drop='first'` (pandas `drop_first=True`) cleanly."],
            ["6", "Passing Unscaled `$40K` Limits to Lasso/KMeans", "Dollar scale dominates penalties/Euclidean distances over `0–3` lates!", "Mandate `StandardScaler` (`z-score`) before penalized/distance models."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.45, 3.05, 4.45, 4.383], font_size=9.2,
        cell_fills={(r, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True) for r in range(6)}
    )
    T.add_callout(s, "SR 11-7 PRE-MODELING GATE",
                  "Model Validation teams check ALL 6 of these traps first during code review—eliminating them here puts your models in the top 5% of banking rigor!",
                  style="red")
    T.add_footer(s, 26, 50, FOOTER_TAG)
    T.set_notes(s, "PITFALLS 26 | Six Preprocessing Mistakes to Never Ship",
                "Review all 6 production feature-prep pitfalls—notice how Traps #1, #4, and #6 align cleanly with Certification Q18, Q19, and Q20!",
                "Pause on Trap #3 (`Global IQR = $7,763` harming 73.8% of Visa Infinite VIPs).",
                "Of these 6 traps, which two fail WITHOUT raising any Python error or warning? (Almost all 6! Traps 1, 2, 3, 4, and 6 fail 100% silently!)")

    # =========================================================================
    # SLIDE 27: Certification Checkpoint Q18 (One-Hot Encoding Categorical Features)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q18", "Exam Checkpoint Q18: Encoding Categorical Features Before Machine Learning", "EXAM Q18", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #18):", "How should nominal categorical features (such as `CreditHistory` or `card_tier`) be encoded before linear/distance ML algorithms?"),
        ("Correct Answer:", "One-Hot Encoding (Dummy Variables) via `pd.get_dummies(..., drop_first=True)` or `OneHotEncoder(drop='first')`."),
        ("Why Ordinal 0–4 Fails:", "Implies false arithmetic distance & ranking (`A34 = 4 × A31`)."),
    ], accent=T.GOLD, title_color=T.RGBColor(0x9A, 0x6B, 0x00), body_size=10.2)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA × APEX A34 EVIDENCE (χ² = 38.53, V = 0.196)", [
        ("Observed Non-Monotonic Curve:", "`A30`: 44.1% Good → `A31`: 55.3% → `A32`: 66.6% → `A33`: 61.3% (dip!) → `A34`: 81.0% Good!"),
        ("With One-Hot (`drop='first'`):", "Creates 4 binary indicators (`A31, A32, A33, A34`) relative to `A30`, letting LogReg assign exact log-odds independently to every bureau status!"),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "DUMMY TRAP GUARDRAIL",
                  "Always pass `drop_first=True` / `drop='first'` for linear/logistic models so 4 dummies + intercept never create exact collinearity!",
                  style="gold")
    T.add_footer(s, 27, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q18 SLIDE 27 | Categorical One-Hot Encoding",
                "Lock in Certification Question 18: encode unordered or non-monotonic categorical text via One-Hot Encoding (`drop='first'`), backed by our `A30 (44.1%) -> A33 (61.3%) -> A34 (81.0%)` non-monotonic Chi-Square proof.",
                "Highlight both the prompt/key card on the left and the exact A30–A34 curve on the right.",
                "Even if `card_tier` HAS a tier order (Classic → Infinite), why does `OneHotEncoder` still beat naive `0, 1, 2, 3` in OLS Regression? (Average spend jumps are nonlinear: $1.56K → $2.89K → $4.74K → $8.54K!)")

    # =========================================================================
    # SLIDE 28: Certification Checkpoint Q19 (Preventing Data Leakage)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q19", "Exam Checkpoint Q19: Fitting Scalers & Imputers Strictly on X_train", "EXAM Q19", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #19):", "Why must `SimpleImputer` and `StandardScaler` fit strictly on `X_train` and NEVER on the combined `Train + Test` dataset?"),
        ("Correct Answer:", "To prevent Data Leakage (Test information peeking into training statistics, producing falsely optimistic holdout scores)."),
        ("Code Standard:", "`X_train_sc = pipe.fit_transform(X_train)` followed strictly by `X_test_sc = pipe.transform(X_test)`."),
    ], accent=T.RED, body_size=10.2)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "LIVE SCORING PRODUCTION PARALLEL", [
        ("Think Like Production:", "Tomorrow morning, ONE new Apex applicant requests a credit card—you CANNOT recompute `median` or `SD` from future customers you haven't met yet!"),
        ("Frozen Artifacts:", "Production systems apply frozen training constants (`med = 26.83%`, `μ`, `σ`) via Scikit-Learn `Pipeline`."),
        ("Visual Sanity Proof:", "`X_test` scaled mean/SD sits near `~0.00 / ~1.00`, not exactly `0.000`."),
    ], accent=T.NAVY, body_size=10.1)
    T.add_callout(s, "LEAKAGE TEST RULE",
                  "Ask one question before every preprocessing step: 'Would my model know this exact median, cap, or standard deviation when scoring ONE live customer tomorrow morning?'",
                  style="red")
    T.add_footer(s, 28, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q19 SLIDE 28 | Data Leakage Prevention Lock",
                "Lock in Certification Question 19: always split `X_train` / `X_test` FIRST, and fit imputers/scalers/encoders strictly on `X_train` to prevent Data Leakage.",
                "Use the '1 live applicant tomorrow morning' intuition on the right card—everyone remembers that forever.",
                "Wait—does `drop='first'` categorical mapping or `p99_cap` percentile also need to be fit only on `X_train`? (YES! Everything estimated from data values fits ONLY on `X_train`!)")

    # =========================================================================
    # SLIDE 29: Certification Checkpoint Q20 (StandardScaler vs MinMaxScaler)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q20", "Exam Checkpoint Q20: StandardScaler (Mean=0, SD=1) vs. MinMaxScaler ([0, 1])", "EXAM Q20", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #20):", "Which scaler standardizes numerical columns to `Mean = 0` and `Standard Deviation = 1` vs rescaling to `[0, 1]`?"),
        ("Correct Answer:", "StandardScaler computes z-scores `z = (x - μ)/σ` (`Mean = 0, SD = 1`), whereas MinMaxScaler maps `(x - min)/(max - min)` strictly into `[0, 1]`."),
        ("Outlier Winner:", "`StandardScaler` preserves interior resolution when extreme tails exist; `MinMaxScaler` collapses 99% of customers near zero!"),
    ], accent=T.TEAL, body_size=10.2)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "MOD 5–7 DEPLOYMENT REMINDER", [
        ("Uses StandardScaler (`0 / 1`):", "Module 5 Ridge/Lasso/ElasticNet (`α=25`); Module 6 Logistic Regression (`AUC 0.8463`); Module 7 K-Means & PCA (`Sil 0.5794`)."),
        ("Needs NO Scaling:", "Module 6 Single Decision Tree & Random Forest (200 trees, `d=8`)."),
        ("Exact NB04 Check:", "`X_train` scaled `annual_income_k` mean = `0.00`, SD = `1.00`."),
    ], accent=T.NAVY, body_size=10.1)
    T.add_callout(s, "EXAM CONTRAST SUMMARY",
                  "`StandardScaler` = centered at `0`, unit SD `1` (unbounded extremes, robust); `MinMaxScaler` = bounded `[0, 1]` (crushed if Range explodes `+120%`!).",
                  style="gold")
    T.add_footer(s, 29, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q20 SLIDE 29 | StandardScaler vs MinMaxScaler Lock",
                "Lock in Certification Question 20: `StandardScaler` sets `Mean=0, SD=1`; `MinMaxScaler` sets `[Min=0, Max=1]`. Remind everyone which models in Modules 5–7 rely on `StandardScaler` vs tree invariance.",
                "Highlight `StandardScaler` usage in Lasso (`α=25`), LogReg (`0.8463`), and K-Means (`0.5794`).",
                "If a Decision Tree sees `StandardScaler` features vs raw dollars, which produces cleaner risk-policy thresholds for branch underwriters? (Raw unscaled dollars!)")

    # =========================================================================
    # SLIDE 30: Phase 4 Mastery Quiz (Q4.1–Q4.5)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • MASTERY SYNTHESIS QUIZ", "Five-Point Diagnostic EDA & Feature Prep Mastery Check (Q4.1–Q4.5)", "CORE 30/35")
    T.add_styled_table(s,
        ["Item", "Diagnostic Feature Prep Question", "Verified Canonical Solution"],
        [
            ["Q4.1", "Why did Median Imputation (`26.83%`) beat Mean & Zero-Fill on 9 Bureau NaNs?", "Preserves exact `26.83%` median (`SD 27.39%`, -0.11 pt), retains all `1,000` IDs, and never falsifies 0% debt."],
            ["Q4.2", "Why reject Global IQR (`$7,763`) for Tier-Aware P99 (`$13,899`) + flag?", "Global IQR wrongly hits `118/160 (73.8%)` of Infinite VIPs; P99 caps ONLY top `1%` (`10` extreme accts)."],
            ["Q4.3", "What proves Ordinal `0–4` fails on `CreditHistory` (`χ² = 38.53, V = 0.196`)?", "Non-monotonic curve (`A30 44.1% → A32 66.6% → A33 61.3% → A34 81.0%`) requires `OneHotEncoder(drop='first')`."],
            ["Q4.4", "Why wrap Imputer + Scaler inside `ColumnTransformer` after splitting?", "Prevents Test Data Leakage (`Q19`) and bundles clean reproducible scoring in one `Pipeline`."],
            ["Q4.5", "Which Mod 6 classifiers do NOT require `StandardScaler`?", "Decision Trees & Random Forests (scale-invariant threshold splits); LogReg & K-Means MUST scale."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.75, 4.95, 6.633], font_size=9.1
    )
    T.add_callout(s, "ALL 20 CERTIFICATION ITEMS THROUGH MOD 4 MASTERED (69% OF EXAM)",
                  "With Modules 1–4 complete, learners have already covered Q01 through Q20 (`20 / 29 = 69%`) of the entire Certification Bank!",
                  style="teal")
    T.add_footer(s, 30, 50, FOOTER_TAG)
    T.set_notes(s, "MASTERY QUIZ 30 | Full 5-Question Module 4 Review",
                "Run rapidly through Q4.1–Q4.5 confirming mastery across all five pillars: Median Imputation, P99 Winsorization, CreditHistory A34 One-Hot, Zero-Leakage Pipelines, and Tree Scale-Invariance.",
                "Pause on Q4.2 (`118/160 VIPs protected`) and celebrate reaching 20/29 exam topics covered!",
                "Any single hesitation across Q4.1–Q4.5 before we preview Module 5 Regression?")

    # =========================================================================
    # SLIDE 31: Pre-Modeling Data Quality Audit Gate (17-Column Matrix)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • QUALITY ASSURANCE CHECKLIST", "Five-Gate Production Sign-Off Before Launching Supervised ML (Mods 5–7)", "CORE 31/35")
    gates = [
        ("GATE 1: ZERO NaNs", "0 missing entries across all `1,000 × 17` features; `bureau` `26.83%` median preserved cleanly via train-only `SimpleImputer`.", T.TEAL),
        ("GATE 2: OUTLIERS BOUNDED", "10 spend spikes (`$20.4K–$30.3K`) capped at `P99 = $13,899` into `spend_capped` alongside `spend_outlier_flag=1`; 0 VIPs harmed.", T.GOLD),
        ("GATE 3: CLEAN ENCODING", "`card_tier` (`3`) & `CreditHistory` (`4`) one-hot encoded with `drop='first'`; zero ordinal `0–4` bias, zero dummy trap.", T.NAVY),
        ("GATE 4: RATIOS & LEAK-FREE", "`utilization_income_stress` & `spend_to_limit_ratio` computed with `max(txns,1)`; splits executed strictly BEFORE fitting transforms.", T.RED),
    ]
    for i, (gh, gb, acc) in enumerate(gates):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 2) * 6.26, 1.22 + (i // 2) * 2.44, 6.06, 2.26, gh, [gb], accent=acc, title_color=tc, body_size=10.1)
    T.add_callout(s, "GATE 5: TARGET HYGIENE & SCALING GOVERNANCE VERIFIED",
                  "`customer_id` and `true_persona` strictly excluded from all training matrices; `StandardScaler` active for Mod 5/6/7 penalized & distance models, bypassed for Trees.",
                  style="navy")
    T.add_footer(s, 31, 50, FOOTER_TAG)
    T.set_notes(s, "SIGN-OFF SLIDE 31 | Five-Gate Modeling Readiness Checklist",
                "Walk every team through our formal 5-Gate Checklist before moving into Predictive Modeling (Hours 9–16). Every gate directly unlocks stable performance across Regression, Classification, and Clustering.",
                "Verify all 5 gates hit green status.",
                "If any of Gates 1–5 fails silently, which module breaks worst: Module 5 OLS, Module 6 LogReg, or Module 7 K-Means? (All three break!)")

    # =========================================================================
    # SLIDE 32: Feature Engineering Decision Tree Workflow
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • REUSABLE PLAYBOOK", "Repeatable Feature Preparation Decision Tree for Any Banking Dataset", "CORE 32/35")
    T.add_chevron_flow(s, [
        ("1. SPLIT FIRST", "Train / Test\nPartition", "Holdout untouched;\nstratify if target\nis classification", T.RED, T.WHITE),
        ("2. CLEAN & CAP", "NaNs & Tails\nFit on Train", "Activity->0; Bureau->\nMedian + Ind;\nP99 Cap + Flag", T.NAVY, T.WHITE),
        ("3. ENCODE & RATIO", "OHE & Domain\nSignals", "OHE(drop='first'),\nguarded ratios\n(Stress, Velocity)", T.TEAL, T.WHITE),
        ("4. SCALE / ROUTE", "Algorithm\nRouting", "StandardScaler for\nReg/LogReg/KMeans;\nRaw for Trees", T.GOLD, T.NAVY_DARK),
    ], top=1.28, height=1.80)
    T.add_panel_card(s, 0.50, 3.32, 12.333, 2.58, "HOW THIS 4-STEP ORDER ELIMINATES EVERY PRODUCTION BUG", [
        ("Why Split Moves to #1:", "Splitting BEFORE capping (`P99`), imputing (`26.83%`), or scaling guarantees 0.0% Test Leakage (Exam Q19)."),
        ("Why Impute & Cap Happen Before Ratios:", "Imputing `credit_utilization_pct` BEFORE computing `utilization_income_stress` keeps all 1,000 ratios finite; capping `spend_capped` BEFORE `spend_to_limit_ratio` prevents `$30,335` ratio explosions!"),
        ("Why Scaling Moves to #4:", "Engineering ratios FIRST (using dollars & %) keeps ratios intuitive, then `StandardScaler` normalizes everything cleanly right before `.fit()`!"),
    ], accent=T.TEAL, body_size=9.9)
    T.add_callout(s, "SEQUENCE IS EVERYTHING IN PIPELINES",
                  "Reorder even one step—like scaling BEFORE computing `spend / credit_limit`—and `0 / 0` standardized divisions explode to infinity!",
                  style="gold")
    T.add_footer(s, 32, 50, FOOTER_TAG)
    T.set_notes(s, "WORKFLOW SLIDE 32 | Correct Sequence of Feature Transformations",
                "Highlight why ORDER matters just as much as choice of transformation: Split → Impute/Cap → Ratios/OHE → Scale. Point out the classic mistake: computing `spend / credit_limit` AFTER calling `StandardScaler()` divides centered z-scores near zero (`-0.2 / 0.001 = -200`)!",
                "Trace the 4 chevrons left to right emphasizing Step 1 Split First and Step 4 Scale Last.",
                "Why MUST ratios like `spend / credit_limit` be engineered BEFORE `StandardScaler()` instead of AFTER?")

    # =========================================================================
    # SLIDE 33: Executive Value Summary — Quantified ROI of Clean EDA
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • EXECUTIVE VALUE SUMMARY", "How Feature Hygiene Protects Apex's $1.37M VIP Margin & Score Accuracy", "CORE 33/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "VIP REVENUE SAVED", "$1.37M Engine", "118/160 Infinite VIPs spared", accent=T.TEAL)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "ERROR SLASH (MOD 5)", "RMSE $1,578 → $447", "72% lower spend forecast error", accent=T.NAVY)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "A34 RISK ACCURACY", "+36.9 pt Span", "81.0% vs 44.1% captured cleanly", accent=T.GOLD)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "LEAKAGE RATE", "0.00%", "SR 11-7 Pipeline verified", accent=T.RED)
    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.82, "C-SUITE TAKEAWAY: DATA PREP IS NOT JANITORIAL WORK—IT IS P&L PROTECTION", [
        ("CFO Protection:", "Keeping all 1,000 IDs (`Median 26.83%`) and sparing Visa Infinite (`P99 $13,899`) lets Module 5 Lasso forecast spend within `$358 MAE` / `10.81% MAPE`!"),
        ("CRO Protection:", "Properly One-Hot encoding `A34` (`81%` Good), flagging 2+ lates (`4.17x` cliff), and building `utilization_income_stress` drives `0.8463 ROC-AUC` and slashes default loss 49%!"),
        ("Compliance Protection:", "Eliminating `Data Leakage` (`Q19`) and false Ordinal assumptions (`Q18`) ensures models pass Federal Reserve SR 11-7 & ECOA audits on Day 1."),
    ], accent=T.NAVY, body_size=10.1)
    T.add_callout(s, "ROI ANCHOR",
                  "Spend 50% of project rigor on Module 4 Diagnostics & Pipelines so Modules 5, 6, and 7 execute seamlessly with zero structural surprises.",
                  style="gold")
    T.add_footer(s, 33, 50, FOOTER_TAG)
    T.set_notes(s, "VALUE SLIDE 33 | Quantifying ROI of Data Preparation",
                "Remind executives and engineers alike why CRISP-DM Phase 3 gets half of total budget: protecting 118 Infinite VIPs saves the $1.37M margin engine, bounding 10 spikes slashes next-quarter error 72%, and zero-leakage pipelines secure regulatory clearance.",
                "Connect each C-suite stakeholder (CFO, CRO, Compliance) directly to the 4 KPI cards.",
                "Would you rather have a complex Deep Neural Network on leaky/unscaled raw CSVs, or clean Logistic/Lasso Regression on Module 4's audited 17-column pipeline?")

    # =========================================================================
    # SLIDE 34: Program Synthesis — Halfway Mark (8 of 16 Hours Complete)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • HALFWAY MILESTONE (HOUR 8 OF 16)", "Day 1 Data Foundation Complete: Ready to Enter Predictive ML (Day 2)", "CORE 34/35")
    T.add_chevron_flow(s, [
        ("HOURS 1–5\nMODS 1 & 2", "Economics &\nPython Stack", "$3.85M P&L,\n9 NaNs, 4 Dormant,\n12 Cert Items", T.NAVY, T.WHITE),
        ("HOUR 6\nMOD 3", "Descriptive\nStatistics", "Mean $3,851 vs\n$2,964, +120% Range,\nUtil r=-0.559", T.NAVY_MID, T.WHITE),
        ("HOURS 7–8\nMOD 4", "EDA & Feature\nPipelines", "Med 26.83%, P99\n$13,899, A34 OHE,\nZero Leakage!", T.TEAL, T.WHITE),
        ("HOURS 9–16\nMODS 5–7", "CFO / CRO / CMO\nML Engines", "Lasso R2=.981,\nLogReg AUC=.846,\nK=4 Sil=.579", T.GOLD, T.NAVY_DARK),
    ], top=1.28, height=1.78)
    T.add_panel_card(s, 0.50, 3.32, 6.00, 2.58, "WHAT YOU MASTERED ACROSS HOURS 1–8", [
        ("Business Economics:", "Four-Party Interchange, `$5,000` FP vs `$150` FN loss math."),
        ("Engineering & Stats:", "NumPy/Pandas, Boxplots, Skew `+2.515`, `[-1, +1]` Bounds."),
        ("Feature Craft:", "Median Impute, Tier-Aware P99, Chi-Square `A34`, Leak-Free `ColumnTransformer`."),
    ], accent=T.TEAL, body_size=9.7)
    T.add_panel_card(s, 6.83, 3.32, 6.00, 2.58, "WHAT UNLOCKS ACROSS HOURS 9–16", [
        ("Mod 5 (2h) CFO:", "Spend Regression (`Simple OLS → Clean OLS → Ridge/Lasso/ElasticNet`)."),
        ("Mod 6 (4h) CRO:", "Default Classification (`LogReg 0.8463` + Cutoff `$67.6K` + `RF 82%` + SHAP)."),
        ("Mod 7 (2h) CMO:", "Unsupervised `K=4` Personas (`ARI 0.9915`) + PSI + Capstone + 29Q Exam!"),
    ], accent=T.NAVY, body_size=9.7)
    T.add_callout(s, "50% PROGRAM MILESTONE",
                  "Hours 1–8 built an unshakeable data foundation (20/29 Cert competencies complete). Now pivot straight into Supervised Modeling in Hours 9–16!",
                  style="navy")
    T.add_footer(s, 34, 50, FOOTER_TAG)
    T.set_notes(s, "MILESTONE 34 | Halfway Point Synthesis (Hour 8 Complete)",
                "Celebrate hitting the exact 8-hour halfway milestone of our 16-hour program! Hours 1–8 covered Business Understanding, Python/Pandas, Stats, and Feature Prep; Hours 9–16 deploy three full machine-learning engines solving our CFO, CRO, and CMO mandates.",
                "Trace the 4 chevrons celebrating 20/29 certification competencies locked in.",
                "Who feels confident that every number inside our 1,000-customer modeling dataset is now explained from first principles?")

    # =========================================================================
    # SLIDE 35: Core Close & Bridge to Module 5
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 4 • CLOSEOUT & HANDOFF", "Bridge to Module 5: CFO Spend Forecasting & VIF Regularization", "CORE 35/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "SIMPLE OLS BASELINE", "R² = 0.7643", "RMSE $1,578 | MAPE 24.18%", accent=T.RED, val_color=T.RED)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "CLEAN MULTIPLE OLS", "R² = 0.9452", "Adj R² 0.9423 | RMSE $761", accent=T.NAVY)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "COLLINEAR VIF", "VIF = 14.17", "avg_monthly_spend audit", accent=T.GOLD)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "LASSO CHAMPION (α=25)", "R² = 0.9811", "RMSE $447 | MAE $358 | 10.81%", accent=T.TEAL)

    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.82, "WHAT HAPPENS NEXT IN MODULE 5 (05_Spend_Forecasting_Regression.ipynb — 2 HOURS)", [
        ("1. CFO Mandate (`next_quarter_spend`, 80/20 split `n=200`):", "Watch OLS climb from `R² = 0.7643` (`Simple`) → `0.9452` (`Clean Multiple`) as Module 4 features take effect!"),
        ("2. Multicollinearity Diagnosis (`VIF = 14.17`):", "Resolve the `r = +0.999` collinear twin flagged in Module 3 using VIF diagnostics and L1/L2 Regularization."),
        ("3. Regularization Bake-Off (Scaled Pipeline):", "Benchmark Ridge (L2 `α=10`) vs ElasticNet vs Lasso (L1 `α=25`), hitting `R² = 0.9811, RMSE = $447, Max Error = $1,178`!"),
        ("4. LINE Residual Diagnostics & Exam Q21–Q23:", "Master Residual Assumptions, `Adjusted R²` penalizing noise features, and OLS `R²` vs `RMSE` selection."),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "BRIDGE PROMPT TO MODULE 5",
                  "Question heading into Regression: Notice Max Error drops from `$13,901` (Simple OLS) to `$5,180` (Clean Multiple OLS) to `$1,178` (Lasso `α=25`)—what does Lasso do to redundant predictors cleanly?",
                  style="gold")
    T.add_footer(s, 35, 50, FOOTER_TAG)
    T.set_notes(s, "CLOSEOUT 35/50 | Bridge to Module 5 Regression",
                "Transition seamlessly to Module 5 (`05_Spend_Forecasting_Regression.ipynb`): 'Our 1,000 Apex cardholders are clean, capped at $13,899, one-hot encoded, ratio-enriched, and leak-free. Next, we solve the CFO Spend Growth Mandate—climbing from Simple OLS (R² 0.7643, RMSE $1,578) to Clean Multiple OLS (0.9452) to our Lasso L1 Champion (R² 0.9811, RMSE $447, MAPE 10.81%)!'",
                "Point to all 4 regression KPI teaser cards across the top row.",
                "Ready to benchmark OLS vs Ridge vs Lasso on our clean Module 4 feature matrix?")
