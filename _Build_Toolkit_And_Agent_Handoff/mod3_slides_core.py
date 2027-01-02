import os
import json
from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

CH = "/home/antigravity/work/charts_mod3"
MASTER_IMG5 = "/home/antigravity/work/extracted_master_imgs/mslide05_img4.png"
FOOTER_TAG = "Module 3: Descriptive Statistics & Correlation"

with open("/home/antigravity/work/mod3_metrics.json") as f:
    M3 = json.load(f)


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
    r.text = "ENTERPRISE DATA ANALYTICS & PREDICTIVE MODELING  •  MODULE 3 OF 7 (HOUR 6)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.75), Inches(1.22), Inches(11.9), Inches(1.75))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Descriptive Statistics & Telemetry:\nCentral Tendency, Dispersion, Skew & Correlation"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(33); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tb3 = s.shapes.add_textbox(Inches(0.75), Inches(3.05), Inches(11.8), Inches(0.55))
    r3 = tb3.text_frame.paragraphs[0].add_run()
    r3.text = "1-Hour Statistical Deep-Dive  |  03_Descriptive_Stats_Portfolio.ipynb (seed=42)  |  3 Cert Items (Q15–Q17)"
    r3.font.name = T.FONT_MAIN; r3.font.size = T.Pt(14.5); r3.font.color.rgb = T.RGBColor(0xE2, 0xE8, 0xF0)

    kpis = [
        ("MEAN VS MEDIAN SPEND", "$3,851 / $2,964", "+$887 right-skew gap (+2.515)", T.GOLD),
        ("RANGE EXPLOSION", "+120.0% Jump", "10 fliers vs IQR +3.5%", T.RED),
        ("TOP RISK SIGNAL", "r = -0.559", "Util% vs GoodBad standing", T.TEAL),
        ("VIF COLLINEARITY", "r = +0.999", "PrevSpend vs AvgMoSpend (core)", T.GOLD),
    ]
    for i, (lbl, val, sub, acc) in enumerate(kpis):
        T.add_kpi_card(s, 0.75 + i * 3.00, 3.92, 2.82, 1.68, lbl, val, sub,
                       accent=acc, bg=T.RGBColor(0x22, 0x29, 0x7A), val_color=T.WHITE)
        for shp in list(s.shapes)[-3:]:
            if shp.has_text_frame:
                for par in shp.text_frame.paragraphs:
                    for run in par.runs:
                        if run.text == lbl:
                            run.font.color.rgb = T.GOLD
                        elif run.text == sub:
                            run.font.color.rgb = T.RGBColor(0xCB, 0xD5, 0xE1)

    T.add_callout(s, "MODULE 3 ANALYTICAL MANDATE",
                  "Translate Module 2 visual instincts into rigorous mathematical proof—proving why outliers yank Range +120% while Median/IQR remain calm, and handing 3 audited hazards to Module 4.",
                  style="gold", left=0.75, top=5.88, width=11.82, height=0.86)

    tb_f = s.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(11.8), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = "Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  Module 3 of 7  •  Slide 1 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "00:00–03:00 | Module 3 Cover & Overview",
                "Welcome to Hour 6 (Module 3: Descriptive Statistics)! In Module 2 our Boxplot spotted 10 glowing red dots above $18K and our Heatmap showed utilization separating Good vs Bad. Now we put exact math behind every visual—proving Mean ($3,850.91) > Median ($2,963.57) under +2.515 right skew, measuring Range +120% vs IQR +3.5%, and flagging our r=+0.999 collinearity trap before modeling.",
                "Have learners open `03_Descriptive_Stats_Portfolio.ipynb` in Colab/Jupyter and execute Cell 1.",
                "Looking back at APEX-10642 ($30,335 Visa Classic), which dispersion metric will explode most dramatically—Range or Interquartile Range?")

    # =========================================================================
    # SLIDE 2: 60-Minute Session Pacing
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • 60-MINUTE RUN OF SHOW", "1-Hour Statistical Blueprint: 4 Pacing Blocks & Handoff Hazards", "CORE 02/35")
    T.add_chevron_flow(s, [
        ("00–15 MIN", "Central\nTendency", "Mean $3,851 vs\nMedian $2,964\nacross 4 tiers", T.NAVY, T.WHITE),
        ("15–32 MIN", "Dispersion &\nResistance", "Range +120% vs\nIQR +3.5%; SD\nddof=1 & CV%", T.TEAL, T.WHITE),
        ("32–46 MIN", "Symmetry &\nSkewness", "+2.515 Spend,\n+3.617 Txns,\nInfinite 0.296", T.NAVY_MID, T.WHITE),
        ("46–60 MIN", "Correlation &\nMod 4 Handoff", "-1<=r<=+1, r=-0.559,\nr=+0.999, 3 Cert\nCheckpoints", T.GOLD, T.NAVY_DARK),
    ], top=1.22, height=1.75)
    T.add_styled_table(s,
        ["Block", "Timing", "Focus & Core Figures", "Certification Competency Anchored"],
        [
            ["Block 1", "00–15 min", "Mean vs Median across Classic→Infinite; CFO reporting tension", "Right-skew gap Mean > Median preview"],
            ["Block 2", "15–32 min", "6-feature Dispersion Table; Outlier impact Range vs IQR; Bessel ddof=1", "Q15: Metric most affected by outliers (Range/SD)"],
            ["Block 3", "32–46 min", "3-shape skewness diagnostic; +2.515 Spend vs +3.617 Txn; Infinite 0.296", "Q16: Mean > Median => Positive / Right-Skewed"],
            ["Block 4", "46–60 min", "Pearson [-1, +1] vs Spearman rank; 3 Mod 4 Hazards; Quiz Q3.1–Q3.5", "Q17: Pearson Correlation Bounds [-1 to +1]"],
        ],
        left=0.50, top=3.20, width=12.333, height=2.68, col_widths=[1.2, 1.4, 5.4, 4.333], font_size=9.5
    )
    T.add_callout(s, "MODULE GOAL",
                  "By Minute 60, every analyst must diagnose dataset skew, select resistant vs sensitive stats, compute Pearson vs Spearman bounds, and state all 3 Module 4 repair mandates.",
                  style="teal")
    T.add_footer(s, 2, 50, FOOTER_TAG)
    T.set_notes(s, "03:00–05:00 | 60-Minute Curriculum Architecture",
                "This tight 1-hour module lays the mathematical foundation for everything in Modules 4 through 7. Every block directly tests one of the 3 certification competencies (Q15, Q16, Q17) plus prepares the exact handoff to Feature Engineering.",
                "Walk horizontally across the 4 chevrons and confirm timing targets.",
                "Why do we analyze Descriptive Statistics BEFORE touching imputation or Winsorization in Module 4? (We must measure baseline shape before transforming data!)")

    # =========================================================================
    # SLIDE 3: Canonical Master Overview Chart (mslide05_img4.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • PORTFOLIO TELEMETRY DASHBOARD", "Canonical Descriptive Snapshot: Right Skew & Core Correlations", "CORE 03/35")
    T.add_fitted_picture(s, MASTER_IMG5, 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "THREE HAZARDS HANDED OFF TO MODULE 4 (MASTER DECK ANCHOR)",
                  "(1) 10 spend anomalies ($20.4K–$30.3K / >$18K) pull Mean ($3,851) well above Median ($2,964) & inflate Range +120%; (2) 9 NaNs (0.9%) sit in Bureau Util%; (3) PrevSpend vs AvgMoSpend correlate at r = +0.999!",
                  style="navy")
    T.add_footer(s, 3, 50, FOOTER_TAG)
    T.set_notes(s, "05:00–08:00 | Master Portfolio Descriptive Snapshot",
                "Project the canonical Master Coursebook visualization side-by-side: on the left, our histogram + KDE of trailing spend proves Mean ($3,851) is pulled right past Median ($2,964). On the right, the Core Portfolio Pearson Correlation heatmap shows three vital numbers: Util% vs GoodBad = -0.56 (-0.559), PrevSpend vs NextSpend = +0.97, and PrevSpend vs AvgMoSpend = +1.00 (+0.999).",
                "Walk learners from left histogram dashed red Mean line to right heatmap bottom row (`GoodBad`).",
                "Look at the top-left corners of the heatmap (`1.00`, `0.97`)—why is a correlation of 0.999 between two predictor columns dangerous in Regression?")

    # =========================================================================
    # SLIDE 4: 5-Part Concept Breakdown — Central Tendency
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • 5-PART CONCEPT BREAKDOWN", "Central Tendency: Balancing Mean, Median & Mode in Banking", "CORE 04/35")
    T.add_five_part_grid(
        s, "CENTRAL TENDENCY (MEAN • MEDIAN • MODE)",
        what_txt=[("Definition:", "Three centers summarizing a feature: Mean = sum(x)/n (balance point), Median = 50th percentile (sorted midpoint), and Mode (peak count)."),
                  ("Core Contrast:", "Mean weights every dollar equally so extreme VIPs pull it upward; Median depends strictly on rank order.")],
        why_txt=[("Banking Need:", "Product teams confuse Finance totals with typical cardholder behavior—triggers set at inflated Means demotivate >55% of users."),
                 ("P&L Balance:", "Mean recovers exact total portfolio spend (N x Mean); Median isolates true middle-card velocity.")],
        how_txt=[("Pandas & Math:", "Compute Mean via df['col'].mean() and Median via .median(); use Median + IQR for skewed spend, Mean x N for CFO accrual."),
                 ("Decision Check:", "Compare Mean vs Median first—if Mean > Median by >15%, extreme positive spenders are pulling the average.")],
        when_txt=[("Best Fit:", "Tier benchmarking (Mod 3), selecting Median Imputation (26.83%) over Mean (35.58%) in Mod 4, and skew tests."),
                  ("Watch Out:", "Never sell a bonus promo benchmarked solely on Mean spend without checking Median reachability.")],
        visa_txt=[("Business Problem:", "Marketing proposes setting a Q2 portfolio cashback bonus threshold at the $3,850.91 Mean spend ($1,564 in Classic)."),
                  ("Worked Walkthrough:", "10 outliers ($20.4K–$30.3K) inflate portfolio Mean $887 above Median ($2,963.57)—excluding >55% of holders (>70% in Classic, Median $656)!"),
                  ("Action & Result:", "Anchoring rewards slightly above Median ($3,200 portfolio / $800 Classic) activates middle-mass spend while Fraud queues audit the 10 spikes.")]
    )
    T.add_callout(s, "BANKING RULE OF THUMB",
                  "Never quote Mean spend without Median right next to it! If `Mean > Median`, a minority of high-value or anomalous accounts is driving the headline average.",
                  style="gold")
    T.add_footer(s, 4, 50, FOOTER_TAG)
    T.set_notes(s, "08:00–12:00 | 5-Part Breakdown: Central Tendency",
                "Explain why Mean and Median answer TWO different business questions. The Mean ($3,850.91) multiplies by 1,000 accounts to match CFO ledger revenue ($3,850,911.53). The Median ($2,963.57) tells Marketing what the 500th typical cardholder actually swiped.",
                "Highlight the $887.34 Mean-minus-Median gap across the Visa × Apex box.",
                "If APEX-10642 jumped from $30,335 to $300,335 by a decimal typo, how much would the portfolio Mean move vs the portfolio Median?")

    # =========================================================================
    # SLIDE 5: Tier-Level Mean vs Median Deep-Dive
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • SEGMENT CENTRAL TENDENCY", "Tier Breakdown: Why Skew Collapses as Cardholders Reach Visa Infinite", "CORE 05/35")
    T.add_fitted_picture(s, f"{CH}/mod3_tier_mean_vs_median.png", 0.50, 1.22, 8.20, 4.72)
    T.add_styled_table(s,
        ["Card Tier", "Mean", "Median", "Gap", "Skew"],
        [
            ["Classic (278)", "$1,564", "$656", "+138%", "8.48"],
            ["Platinum (332)", "$2,894", "$2,750", "+5.2%", "5.98"],
            ["Signature (230)", "$4,735", "$3,520", "+34.5%", "3.14"],
            ["Infinite (160)", "$8,540", "$8,543", "-0.03%", "0.30"],
        ],
        left=8.85, top=1.22, width=3.98, height=2.55, col_widths=[1.25, 0.72, 0.72, 0.67, 0.62], font_size=8.4,
        cell_fills={(0, 4): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (3, 4): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_panel_card(s, 8.85, 3.92, 3.98, 2.02, "KEY SEGMENT DISCOVERY", [
        ("Classic Mislead:", "Mean `$1,564` is MORE THAN DOUBLE the typical Classic cardholder (`$656`) due to outliers!"),
        ("Infinite Calm:", "Visa Infinite has Skew `+0.30`: Mean (`$8,540`) ~ Median (`$8,543`)!"),
    ], accent=T.NAVY, body_size=9.3)
    T.add_callout(s, "CROSS-SELL STRATEGY INSIGHT",
                  "Setting Classic bonus spend thresholds at the `$1,564` Mean misses >50% of Classic cardholders whose real median baseline sits at just `$656` per quarter!",
                  style="red")
    T.add_footer(s, 5, 50, FOOTER_TAG)
    T.set_notes(s, "12:00–16:00 | Mean vs Median Across the 4 Visa Tiers",
                "Look at the huge shift across tiers: in Visa Classic (n=278), skew is an astonishing 8.48—pulling Mean ($1,564) more than double Median ($656)! By contrast, Visa Infinite (n=160) has Skew 0.30—virtually symmetric—so Mean ($8,540) and Median ($8,543) sit within $3 of each other!",
                "Point to Classic bar gap vs Infinite near-equal bars on the grouped chart.",
                "Why is Visa Classic skewness (+8.48) so much larger than Visa Infinite (+0.30)? (Dormant near-zero Classic swipes plus classic-tier extreme outliers like $30,335!)")

    # =========================================================================
    # SLIDE 6: Case Study — CFO Bonus Threshold Backfire
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • BUSINESS CASE STUDY", "Why Reporting Mean Without Median Breaks Classic Retention Campaigns", "CORE 06/35")
    T.add_panel_card(s, 0.50, 1.25, 5.95, 4.65, "SCENARIO A: MEAN-ANCHORED PROMO (FAILS)", [
        ("Headline Report:", "'Avg Classic account spends $1,563.82/qtr — set Cashback Bonus trigger at $1,600!'"),
        ("Reality Check:", "Typical Classic Median is $655.56 (half of Classic accounts spend <$656!)."),
        ("Customer Reaction:", "70%+ of Classic cardholders find $1,600 unreachable and shift spend to rival debit/credit cards!"),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.88, 1.25, 5.95, 4.65, "SCENARIO B: MEDIAN + IQR TARGETING (WINS)", [
        ("Corrected Diagnostic:", "Report Total Pool (`$434.7K = 278 × $1,564`) to CFO Finance, AND Median (`$656`, IQR `$2,090`) to Marketing!"),
        ("Actionable Trigger:", "Set Classic activation challenge slightly above Median (`$800/qtr`) to lift middle-mass velocity."),
        ("Outlier Split:", "Audit the Classic outliers (`$21K–$30K`) separately in Fraud/Upgrade queues."),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "GOLDEN REPORTING CONTRACT",
                  "Never force a single number to play two roles: Mean sums to total dollars for CFO P&L reconciliation; Median tracks the typical cardholder without outlier distortion.",
                  style="gold")
    T.add_footer(s, 6, 50, FOOTER_TAG)
    T.set_notes(s, "16:00–18:00 | Classic Tier Misreporting Case Study",
                "Bring central tendency alive for business leaders: setting a Visa Classic campaign trigger using the $1,564 Mean sets an unreachable hurdle for the typical $656 Classic cardholder.",
                "Contrast Scenario A failure vs Scenario B dual-metric contract.",
                "If Finance needs to accrue total quarterly interchange across 278 Classic cards, do they multiply 278 × $656 Median or 278 × $1,564 Mean? (Mean! Only Means sum cleanly to totals!)")

    # =========================================================================
    # SLIDE 7: 5-Part Concept Breakdown — Dispersion
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • 5-PART CONCEPT BREAKDOWN", "Measures of Dispersion: Quantifying Spread & Outlier Resistance", "CORE 07/35")
    T.add_five_part_grid(
        s, "DISPERSION (RANGE • VARIANCE • STD DEV • IQR)",
        what_txt=[("Definition:", "Metrics quantifying spread around center: Range = Max - Min, Variance s² = sum((x - x_bar)²)/(n-1), SD = sqrt(s²), and IQR = Q3 - Q1."),
                  ("Sensitivity Ladder:", "Range reacts 100% to extremes; SD squares tail errors; IQR tracks only the resistant middle 50%.")],
        why_txt=[("Banking Need:", "Two segments can share a ~$2,900 center while carrying 10x different spend volatility or fraud exposure."),
                 ("Scaling Shield:", "Unchecked tail spikes inflate global SD and distort downstream StandardScaler normalization in Mod 4.")],
        how_txt=[("Pandas & Math:", "Compute sample SD via df.std(ddof=1), IQR via q(0.75)-q(0.25), and unitless CV% = (SD / Mean) x 100."),
                 ("Pairing Rule:", "Report Mean +/- SD for calm symmetric cohorts (Infinite CV=15.4%); pair Median + IQR for skewed tiers (Classic CV=152.6%).")],
        when_txt=[("Best Fit:", "Cross-tier volatility comparisons, outlier stress tests, and choosing P99 ($13,899) over global IQR ($7,763)."),
                  ("Watch Out:", "NumPy np.std() defaults to ddof=0 (population)—pass ddof=1 for sample estimates matching Pandas.")],
        visa_txt=[("Business Problem:", "Risk wants stable spend volatility benchmarks across 1,000 cards despite 10 outliers between $20.4K and $30.3K."),
                  ("Worked Walkthrough:", "Including those 10 fliers jumps Range +120.0% ($13,754 -> $30,255) and SD +23.1% ($2,879 -> $3,545), while IQR nudges +3.5% ($2,238 -> $2,316)."),
                  ("Action & Result:", "Flags prev_quarter_spend (CV = 92.1%) as Volatility Hazard #1 and justifies Median/IQR metrics for Campaign ops.")]
    )
    T.add_callout(s, "EXAM Q15 CONNECTION",
                  "Memorize sensitivity hierarchy from most fragile to most robust: Range (depends ONLY on Max & Min!) → Variance / SD (squares deviations) → IQR (middle 50% only).",
                  style="gold")
    T.add_footer(s, 7, 50, FOOTER_TAG)
    T.set_notes(s, "18:00–21:00 | 5-Part Breakdown: Dispersion & Spread",
                "Now move from center to spread (Block 2). Why can't center alone describe portfolio risk? Because dispersion measures tail volatility. Notice the sensitivity hierarchy: Range uses ONLY the two most extreme points (`Max - Min`), so one $30,335 anomaly swings Range by +120%!",
                "Walk clockwise around the 5-Part Grid focusing on the +120.0% vs +3.5% contrast.",
                "Which dispersion statistic ignores the extreme top 25% and bottom 25% completely? (Interquartile Range = Q3 - Q1!)")

    # =========================================================================
    # SLIDE 8: Complete 6-Feature Portfolio Dispersion Table
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • COMPLETE PORTFOLIO MATRIX", "Verified seed=42 Dispersion Audit Across All 6 Continuous Features", "CORE 08/35")
    rows = []
    for d in M3["disp"]:
        is_money = d["feature"] in ("prev_quarter_spend", "next_quarter_spend", "credit_limit")
        def fmt(v):
            if is_money: return f"${v:,.0f}"
            if d["feature"] == "annual_income_k": return f"${v:,.1f}K"
            if d["feature"] == "credit_utilization_pct": return f"{v:.1f}%"
            return f"{v:.1f}"
        rows.append([d["feature"], fmt(d["mean"]), fmt(d["median"]), fmt(d["sd"]), fmt(d["iqr"]), fmt(d["range"]), f"{d['cv_pct']:.1f}%", f"{d['skew']:+.3f}"])
    T.add_styled_table(s,
        ["Feature (n=1,000)", "Mean", "Median", "Std Dev", "IQR", "Range", "CV%", "Skew"],
        rows, left=0.50, top=1.22, width=12.333, height=4.60,
        col_widths=[2.65, 1.35, 1.35, 1.35, 1.35, 1.65, 1.20, 1.433], font_size=9.3,
        cell_fills={(0, 5): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (0, 7): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (0, 6): (T.RGBColor(0xFE, 0xF9, 0xE7), T.NAVY_DARK, True)}
    )
    T.add_callout(s, "TABLE AUDIT TAKEAWAY",
                  "`prev_quarter_spend` leads the entire portfolio in Range distortion (`$30,255`), Relative Spread (`CV = 92.1%`), and Skewness (`+2.515`)—making it Hazard #1 handed to Module 4!",
                  style="navy")
    T.add_footer(s, 8, 50, FOOTER_TAG)
    T.set_notes(s, "21:00–25:00 | 6-Feature Portfolio Dispersion Table",
                "Here is our complete audited baseline from `03_Descriptive_Stats_Portfolio.ipynb` across all 6 core numeric features. Notice how `prev_quarter_spend` exhibits the highest relative volatility (`CV = 92.1%`) and strongest positive skewness (`+2.515`).",
                "Point to Row 1 (`prev_quarter_spend`) highlighted Range ($30,255), CV (92.1%), and Skew (+2.515).",
                "Look at `credit_utilization_pct`: why is Mean `35.48%` while Median is `26.68%` (and `26.83%` in the 991-row Bureau file)? (Same right skew: +0.758!)")

    # =========================================================================
    # SLIDE 9: Outlier Explosion Proof (Range +120% vs IQR +3.5%)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • EMPIRICAL OUTLIER EXPERIMENT (EXAM Q15)", "The Dispersion Stress Test: 10 Anomalies Inflate Range +120.0% vs. IQR +3.5%", "EXAM Q15", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_fitted_picture(s, f"{CH}/mod3_range_vs_iqr_resistance.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.35, "NUMERICAL PROOF (PREV SPEND)", [
        ("Range Collapse:", "Excl 10 fliers: `$13,754` → Full: `$30,255` (+120.0%)!"),
        ("Std Dev Shift:", "`$2,879` → `$3,545` (+23.1%, squared leverage!)."),
        ("IQR Calmness:", "`$2,238` → `$2,316` (only +3.5%!)."),
        ("Median Calmness:", "`$2,943` → `$2,964` (only +0.7%!)."),
    ], accent=T.RED, body_size=9.3)
    T.add_panel_card(s, 9.05, 3.72, 3.78, 2.22, "WHY RANGE BREAKS FIRST", [
        ("Zero Interior Memory:", "`Range = Max - Min` ignores 998 middle observations—so just 1 extreme point (`$30,335`) doubles the metric!"),
    ], accent=T.TEAL, body_size=9.4)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q15)",
                  "Which measure of dispersion is MOST heavily influenced by extreme outliers? Range (and SD/Variance, which square extreme deviations)—never Median or IQR!",
                  style="red")
    T.add_footer(s, 9, 50, FOOTER_TAG)
    T.set_notes(s, "25:00–28:00 | Range vs IQR Outlier Stress Test (Q15)",
                "Run this exact before-and-after experiment live in Cell 3: drop the 10 anomalies >= $18K and compare all five metrics. Range skyrockets +120.0% from $13,754 to $30,255, Std Dev jumps +23.1%, while Median shifts 0.7% and IQR moves only 3.5%! That proves empirically why Q15 answers Range (with SD second) and never IQR.",
                "Highlight the stark red top bar (`+120.0%`) vs teal bottom bars (`+3.5%`, `+0.7%`).",
                "If APEX-10642 jumped to $100,000 tomorrow, how much would the IQR of `prev_quarter_spend` change? (Zero dollars—Q3 and Q1 rank positions don't budge!)")

    # =========================================================================
    # SLIDE 10: Variance & Bessel's Correction (ddof=1 vs ddof=0)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • PRECISION CODE AUDIT", "Bessel's Correction Trap: Why Pandas .std() != NumPy .std() by Default!", "CORE 10/35")
    T.add_code_panel(s, "LIVE VERIFICATION IN PYTHON (Pandas ddof=1 vs NumPy ddof=0)",
"""import numpy as np
s = cardholders_df["prev_quarter_spend"]

# Pandas defaults to SAMPLE Std Dev (divides by N - 1, ddof=1):
print("Pandas s.std():       ", round(s.std(), 2))           # -> $3,545.12 (Sample)

# NumPy defaults to POPULATION Std Dev (divides by N, ddof=0):
print("NumPy np.std(s):      ", round(np.std(s), 2))         # -> $3,543.35 (Population!)
print("NumPy ddof=1 match:   ", round(np.std(s, ddof=1), 2)) # -> $3,545.12 (EXACT MATCH)""",
        0.50, 1.22, 7.60, 4.72, code_size=8.9)
    T.add_panel_card(s, 8.30, 1.22, 4.53, 4.72, "STATISTICAL & AUDIT RATIONALE", [
        ("What Is Bessel's Correction?", "Dividing squared deviations by `n - 1` (`ddof=1`) corrects downward bias when estimating population variance from a finite sample."),
        ("Big vs Small N:", "At `n=1,000` (`spend`), bias is small (`$3,545.12 vs $3,543.35`). Inside a 12-month matrix (`n=12`), `ddof=0` understates volatility by ~4.4%!"),
        ("Scikit-Learn Note:", "`StandardScaler` uses `ddof=0` by default (`np.std`), which is fine for ML scaling—but statistical risk reports MUST specify `ddof=1`!"),
    ], accent=T.NAVY, body_size=9.7)
    T.add_callout(s, "RISK ENGINE STANDARD",
                  "Whenever calling `np.std()` or `np.var()` inside statistical audits or confidence intervals, explicitly pass `ddof=1` so NumPy matches Pandas & R!",
                  style="gold")
    T.add_footer(s, 10, 50, FOOTER_TAG)
    T.set_notes(s, "28:00–30:00 | Bessel's Correction ddof=1 vs ddof=0",
                "Catch a subtle silent bug that trips up even senior analysts: Pandas `.std()` defaults to `ddof=1` (sample, dividing by `N-1`), while NumPy `np.std()` defaults to `ddof=0` (population, dividing by `N`). On 12 monthly figures, forgetting `ddof=1` understates volatility by ~4.4%!",
                "Point directly at `$3,545.12` vs `$3,543.35` in the code readout.",
                "Which library uses `ddof=0` by default (`Pandas` or `NumPy`)—and when does the discrepancy exceed 4%?")

    # =========================================================================
    # SLIDE 11: Coefficient of Variation (CV%) Scale-Free Dispersion
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • SCALE-FREE DISPERSION", "Coefficient of Variation (CV%): Comparing Dollars vs. % vs. Months", "CORE 11/35")
    T.add_fitted_picture(s, f"{CH}/mod3_cv_and_bounds.png", 0.50, 1.22, 8.25, 4.72)
    T.add_panel_card(s, 8.95, 1.22, 3.88, 2.35, "WHY RAW SD MISLEADS ACROSS UNITS", [
        ("Apples vs Oranges:", "Credit Limit SD = `$8,883`; Util% SD = `27.5%`. You CANNOT compare `$` to `%`!"),
        ("Formula:", "`CV% = (SD / Mean) × 100%` normalizes volatility relative to scale."),
    ], accent=T.TEAL, body_size=9.5)
    T.add_panel_card(s, 8.95, 3.72, 3.88, 2.22, "APEX VOLATILITY LEADERBOARD", [
        ("#1 Prev Spend:", "`92.1%` CV (extreme heterogeneity + skew)"),
        ("#2 Util%:", "`77.4%` CV (bimodal 20% vs 78% split)"),
        ("#6 Income:", "`45.4%` CV (most stable portfolio pillar)"),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "WHEN CV% FAILS (BOUNDARY RULE)",
                  "Only use Coefficient of Variation on strictly positive ratio variables (spend, income, tenure). Never compute CV when Mean sits near zero (returns blow up toward infinity)!",
                  style="teal")
    T.add_footer(s, 11, 50, FOOTER_TAG)
    T.set_notes(s, "30:00–32:00 | Coefficient of Variation (CV%)",
                "Focus on the left chart (`CV%`). Why can't we directly compare Credit Limit SD ($8,883) against Utilization SD (27.5%)? Different units and magnitudes! Dividing SD by Mean creates dimensionless `CV%`, showing `prev_quarter_spend` (92.1% CV) is over twice as volatile relatively as `annual_income_k` (45.4%).",
                "Highlight how the left chart ranks all 6 numeric columns cleanly on one percentage scale.",
                "Why shouldn't a risk analyst compute `CV = SD / Mean` on monthly net P&L profit/loss series that swings between -$10K and +$10K? (Mean near 0 makes CV explode!)")

    # =========================================================================
    # SLIDE 12: 5-Part Concept Breakdown — Shape & Skewness
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • 5-PART CONCEPT BREAKDOWN", "Symmetry & Skewness: Reading Distribution Tails & Ordering Rules", "EXAM Q16", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_five_part_grid(
        s, "SKEWNESS & TAIL ASYMMETRY (LEFT • SYMMETRIC • RIGHT)",
        what_txt=[("Definition:", "Third-moment asymmetry index: Skew = 0 (Symmetric bell), Skew > 0 (Right/Positive tail), Skew < 0 (Left/Negative tail)."),
                  ("Visual Hook:", "Whichever side holds the thin stretched tail pulls the Arithmetic Mean first.")],
        why_txt=[("Banking Need:", "Skew determines whether Mean/SD assumptions hold cleanly OR fail under fat extreme tails."),
                 ("Model Stability:", "Severe positive spend skew violates linear OLS errors unless outliers are Winsorized or logged.")],
        how_txt=[("Pandas & Check:", "Compute sample skewness via df['col'].skew() (matching scipy.stats.skew(bias=False))."),
                 ("Mean vs Median:", "Compare centers visually: Mean > Median => Positive/Right Skew; Mean < Median => Negative/Left Skew.")],
        when_txt=[("Best Fit:", "Diagnosing spend, income, and payment distributions before choosing StandardScaler or P99 caps."),
                  ("Watch Out:", "Never run +/- 3 SD outlier cuts on heavily right-skewed card spend—use percentiles instead.")],
        visa_txt=[("Business Problem:", "Analytics assumes Visa spend follows a neat symmetric curve before setting fraud and promo thresholds."),
                  ("Worked Walkthrough:", "Portfolio spend posts Skew = +2.515 (Mean $3,851 > Median $2,964) and Q1 txns post +3.617, whereas Infinite VIPs post +0.296."),
                  ("Action & Result:", "Proves Global 3-SD/IQR fences misfire on skewed books, motivating Tier-Aware P99 ($13,899) in Module 4.")]
    )
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q16)",
                  "Exact exam question: When Mean > Median (`$3,851 > $2,964`), which way is the distribution skewed? Positive / Right-skewed (tail stretches toward larger positive values)!",
                  style="gold")
    T.add_footer(s, 12, 50, FOOTER_TAG)
    T.set_notes(s, "32:00–37:00 | 5-Part Breakdown: Skewness Rules (Q16)",
                "Transition into Block 3 (Symmetry & Skewness). Teach the unbreakable visual memory hook: The tail ALWAYS pulls the Mean like a heavy anchor! So if the tail drags right (`Mean > Median`), it is Positive / Right-skewed (Exam Q16!).",
                "Walk clockwise through the 5-Part Grid tying `+2.515` Spend and `+3.617` Transactions directly back to Q16.",
                "If on-time bill payment rates sit clustered near 95–100% with a long tail dragging down toward 25%, is Mean < Median or Mean > Median? (Mean < Median → Negative/Left Skew!)")

    # =========================================================================
    # SLIDE 13: Three Distribution Shapes Side-by-Side
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • SHAPE DIAGNOSTICS", "Negative vs. Symmetric vs. Positive Skew: Mean vs. Median Ordering", "CORE 13/35")
    T.add_fitted_picture(s, f"{CH}/mod3_three_shapes_skewness.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "THREE-SHAPE ORDERING LAW",
                  "Left (Negative, -1.69): Mean (88.0) < Median (91.9)  |  Center (Infinite Near-Symmetric, +0.296): Mean ($8,540) ≈ Median ($8,543)  |  Right (Portfolio Right-Skew, +2.515): Mean ($3,851) > Median ($2,964).",
                  style="red")
    T.add_footer(s, 13, 50, FOOTER_TAG)
    T.set_notes(s, "37:00–42:00 | Comparing All Three Skewness Shapes",
                "Display all three distribution geometries cleanly side by side. Notice the middle panel isn't synthetic—it is our real `Visa Infinite` tier (`Skew +0.296`, Mean $8,540 right atop Median $8,543)! Compare that against the full portfolio on the right (`Skew +2.515`), where red dashed Mean ($3,851) sits far right of gold Median ($2,964).",
                "Trace the red dashed Mean vs solid Median vertical lines across all 3 panels.",
                "If `txns_df['txn_amount']` has Skew = +3.617, which statistic lies farther right on the X-axis: Mean ticket (`$87.73`) or Median ticket (`$44.78`)?")

    # =========================================================================
    # SLIDE 14: Kurtosis & Fat-Tail Banking Risk
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • TAIL RISK EXTENSION", "Beyond Skew: Fat-Tail Kurtosis in $526.4K Q1 Transaction Tickets", "CORE 14/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "TXN SKEWNESS", "+3.617", "Even steeper than spend (2.515)", accent=T.RED, val_color=T.RED)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "TXN MEAN TICKET", "$87.73", "Across 6,000 Q1 transactions", accent=T.NAVY)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "INFINITE SKEW", "+0.296", "Gaussian-like VIP spend band", accent=T.TEAL)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "AGE SKEWNESS", "+0.286", "Balanced demographic cohort", accent=T.GOLD)
    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.85, "WHY FAT TAILS MATTER TO BANK CREDIT & FRAUD TEAMS", [
        ("Normal Bell-Curve Fallacy:", "Under a true Gaussian distribution (`Kurtosis = 3` / excess `0`), events >4 standard deviations occur once in 15,787 observations."),
        ("Banking Tail Reality:", "In Visa card spending (`Skew +2.515`, excess Kurtosis `>9`), 10 accounts (`1.0%`) exceed 4 SD (`$20.4K–$30.3K`)—150× more often than Normal theory predicts!"),
        ("Action:", "Never apply Normal `Mean ± 3 SD` z-score cutoffs blindly on right-skewed spend; Module 4 deploys non-parametric Tier/Percentile thresholds (`P99 = $13,899`)."),
    ], accent=T.NAVY, body_size=10.1)
    T.add_callout(s, "PREVENTING FALSE FRAUD ALERTS",
                  "Symmetric `age` (+0.286) and `Visa Infinite` (+0.296) obey Bell-curve intuition cleanly; transaction amounts (+3.617) demand percentile-based rules!",
                  style="teal")
    T.add_footer(s, 14, 50, FOOTER_TAG)
    T.set_notes(s, "42:00–46:00 | Kurtosis & Fat-Tail Banking Risk",
                "Briefly introduce Kurtosis (tail weight) alongside Skewness before entering Correlation. Under a Gaussian curve, 4-SD events are 1-in-15,000; in Apex's right-skewed card spend, 10 accounts (`1%`) sit beyond 4 SD! That prepares learners for Module 4's P99 fence.",
                "Contrast near-Gaussian `Infinite (+0.296)` and `age (+0.286)` against heavy-tailed `txn_amount (+3.617)`.",
                "Why did naive z-score (`> Mean + 3 SD`) thinking underestimate the chance of a $30,000 anomaly?")

    # =========================================================================
    # SLIDE 15: 5-Part Concept Breakdown — Covariance & Pearson Correlation
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • 5-PART CONCEPT BREAKDOWN", "Covariance vs. Pearson Correlation: Normalizing to Exact [-1, +1]", "CORE 15/35")
    T.add_five_part_grid(
        s, "COVARIANCE & PEARSON CORRELATION (r)",
        what_txt=[("Definition:", "Covariance sums joint shifts in raw units X*Y; Pearson r = Cov(X,Y) / (SD_X * SD_Y) standardizes strength and sign strictly inside [-1.0, +1.0]."),
                  ("Spearman Contrast:", "Spearman rho runs Pearson on sorted ranks (1..N), resisting outliers and nonlinear monotone curves.")],
        why_txt=[("Banking Need:", "Unscaled Covariance (+2.4e7) shifts if dollars turn into cents; unitless r lets CRO compare income, limit, and utilization fairly."),
                 ("Dual Signal:", "Strong |r| with target Y forecasts well; strong |r| between inputs X1 and X2 flags collinearity.")],
        how_txt=[("Pandas & Math:", "Compute df.corr(numeric_only=True) or pearsonr(x, y); plot sns.heatmap(..., annot=True, vmin=-1, vmax=1)."),
                 ("Bounds Proof:", "By Cauchy-Schwarz, |Cov(X,Y)| <= SD_X * SD_Y always—guaranteeing -1 <= r <= +1 with zero exceptions.")],
        when_txt=[("Best Fit:", "Screening linear feature signals, flagging VIF collinearity before OLS (Mod 5), and checking bivariate risk."),
                  ("Watch Out:", "Pair Pearson with a Scatterplot + Spearman rho—extreme outliers mask strong linear relationships.")],
        visa_txt=[("Business Problem:", "Risk ranks default predictors while Forecasting checks if quarterly spend and avg monthly spend carry duplicate signal."),
                  ("Worked Walkthrough:", "Util% vs GoodBad posts r = -0.559 (#1 risk signal), core PrevSpend vs AvgMoSpend hits r = +0.999, and 10 fliers drag Prev/Next from +0.97 to +0.77."),
                  ("Action & Result:", "Promotes Utilization into Mod 6 LogReg (AUC 0.8463) and triggers Mod 5 VIF pruning + Lasso (alpha=25).")]
    )
    T.add_callout(s, "CORRELATION GOLDEN INTERPRETATION",
                  "`r = +1.0` perfect upward line | `r = 0.0` zero linear link (could still be U-shaped nonlinear!) | `r = -1.0` perfect downward line.",
                  style="navy")
    T.add_footer(s, 15, 50, FOOTER_TAG)
    T.set_notes(s, "46:00–49:00 | Block 4: Covariance & Pearson r",
                "Now enter Block 4 (Correlation & Bounds). Stress why analysts divide Covariance by both standard deviations: unscaled Covariance between Income ($K) and Spend ($) changes by 1,000x if you convert `$K` into `$`! Pearson `r` strips all units and guarantees bounds strictly inside `[-1, +1]`.",
                "Walk the 5-Part Grid focusing on the `r = Cov(X,Y)/(SD_X*SD_Y)` formula.",
                "If a classmate computes Pearson `r = +1.42` between income and spend, what do you know immediately without checking their data? (Math bug—impossible outside `[-1, +1]`!)")

    # =========================================================================
    # SLIDE 16: Correlation Bounds [-1, +1] Spectrum (Exam Q17)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • MATHEMATICAL BOUNDS (EXAM Q17)", "Exact Cauchy–Schwarz Guarantee: Pearson r Always Sits Between -1 and +1", "EXAM Q17", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_fitted_picture(s, f"{CH}/mod3_cv_and_bounds.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q17)",
                  "Exact exam question: What are the theoretical minimum and maximum values of Pearson's correlation coefficient `r`? `-1` to `+1` (`-1.0 <= r <= +1.0`, never outside!).",
                  style="gold")
    T.add_footer(s, 16, 50, FOOTER_TAG)
    T.set_notes(s, "49:00–51:00 | Exact Correlation Bounds -1 to +1 (Q17)",
                "Zoom into the visual spectrum on the right side (`[-1.0, +1.0]`) showing every major Apex relationship placed accurately on the number line: Util% vs GoodBad at `-0.559`, Late12m at `-0.440`, near-zero Age at `+0.036`, Income vs NextSpend at `+0.89`, and Core Collinearity at `+0.999`.",
                "Verify every learner locks in `[-1, +1]` for Certification Q17.",
                "Does a correlation of `r = -0.559` mean a WEAKER relationship than `r = +0.40`, or a STRONGER relationship? (Stronger magnitude `0.559 > 0.40`—the minus sign only indicates inverse direction!)")

    # =========================================================================
    # SLIDE 17: Top Risk Signal (r=-0.559) & Collinearity Alert (r=+0.999)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • DUAL PORTFOLIO DISCOVERY", "CRO Risk Signal (Util% r = -0.559) & Mod 5 VIF Alert (Core r = +0.999)", "CORE 17/35")
    T.add_fitted_picture(s, f"{CH}/mod3_util_and_collinearity.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.30, "LEFT: CRO RISK SIGNAL", [
        ("Util% vs GoodBad:", "`r = -0.5590` (strongest negative feature link!)."),
        ("Mean Gap:", "Bad (0) averages `~60%` util vs Good (1) `~25%`."),
        ("Interpretation:", "Higher utilization drives standing DOWN toward `0` (Default)."),
    ], accent=T.RED, body_size=9.3)
    T.add_panel_card(s, 9.05, 3.68, 3.78, 2.26, "RIGHT: COLLINEARITY HAZARD", [
        ("Linear Twin:", "Core `avg_monthly_spend` ≈ `prev_quarter_spend / 3` (`r = +0.9990`)."),
        ("Mod 5 Crisis:", "Leaving both in OLS yields VIF = 14.17 until Lasso drops redundant weight!"),
    ], accent=T.NAVY, body_size=9.3)
    T.add_callout(s, "HIGH CORRELATION: GOOD BETWEEN X & Y, DANGEROUS BETWEEN X1 & X2",
                  "Love `r = -0.559` or `r = +0.97` between a feature `X` and target `Y`! Fear `r = +0.999` between TWO input predictors `X1` and `X2`!",
                  style="red")
    T.add_footer(s, 17, 50, FOOTER_TAG)
    T.set_notes(s, "51:00–53:00 | Util% Default Signal vs Multicollinearity Trap",
                "Draw the vital distinction every predictive modeler must grasp: high `|r|` between predictor `X` and target `Y` (`Util% vs GoodBad = -0.559`, `Prev vs Next = +0.97`) is GOLD. High `|r|` between two predictors `X1` and `X2` (`PrevSpend vs AvgMoSpend = +0.999` core) is MULTICOLLINEARITY (`VIF = 14.17` in Module 5)!",
                "Contrast the left risk separation boxplot against the tight right collinearity scatter line.",
                "Why does a high correlation between TWO input columns (`X1` and `X2`) confuse Ordinary Least Squares regression?")

    # =========================================================================
    # SLIDE 18: Pearson Linear r vs. Spearman Rank rho Under Outliers
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • OUTLIER CORRUPTION IN CORRELATION", "Pearson (r) vs. Spearman Rank (rho): How 10 Fliers Mask Core Linearity", "CORE 18/35")
    T.add_fitted_picture(s, f"{CH}/mod3_pearson_vs_spearman.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.35, "LEFT: OUTLIER DRAG (+0.97 → +0.77)", [
        ("Clean Core (n=990):", "`PrevSpend` vs `NextSpend` runs near-exact (`r = +0.97`)!"),
        ("10 Red X Anomalies:", "Because trailing spikes regress toward mean next quarter, raw Pearson plunges to `+0.77`!"),
    ], accent=T.RED, body_size=9.4)
    T.add_panel_card(s, 9.05, 3.72, 3.78, 2.22, "RIGHT: SPEARMAN RANK SHIELD", [
        ("How Spearman Works:", "Replaces dollar values with rank `1..1,000` before computing Pearson!"),
        ("Payoff:", "Immune to `$30,335` magnitude jumps & monotonic curves!"),
    ], accent=T.TEAL, body_size=9.4)
    T.add_callout(s, "DIAGNOSTIC TIP BEFORE DROPPING FEATURES",
                  "Whenever raw Pearson looks surprisingly low despite tight visual clustering, check Spearman rho AND isolate outliers—otherwise you might delete your strongest predictor!",
                  style="gold")
    T.add_footer(s, 18, 50, FOOTER_TAG)
    T.set_notes(s, "53:00–55:00 | Pearson r vs Spearman Rank Correlation",
                "Show why Cell 6 of Notebook 03 pairs Pearson `r` with Spearman `rho`: those 10 red-X outliers pull raw Pearson down from `+0.97` to `+0.77`, hiding how tightly trailing spend predicts next quarter spend! Spearman rank correlation converts values to ranks `1..1,000` first, staying unaffected by extreme `$30K` spikes.",
                "Point to the red X anomalies bottom-right of the core trend on the left scatter plot.",
                "If feature A predicts Y monotonically as `Y = A^3` (exponential curve), which gives `+1.0`—Pearson or Spearman? (Spearman = +1.0!)")

    # =========================================================================
    # SLIDE 19: Causation Trap & Confounders
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • ANALYTICAL JUDGMENT", "Correlation != Causation: The $40,600 Credit Limit Confounding Trap", "CORE 19/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "NAIVE CAUSAL CONCLUSION (DANGEROUS!)", [
        ("Observed Correlation:", "`credit_limit` vs `GoodBad` correlates at `r = +0.36`!"),
        ("Naive Proposal:", "'Doubling every Classical customer's credit limit from $5K to $25K will cut defaults by 36%!'"),
        ("Why That Bankrupts Apex:", "Raising limits for high-risk, stressed borrowers hands them larger runway to draw down right before charging off—turning a `$5,000` FP loss into `$25,000`!"),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "TRUE CAUSAL DAG (CONFOUNDER = INCOME / HISTORY)", [
        ("Hidden Confounder:", "`annual_income_k` drives BOTH higher `credit_limit` (`r = +0.87`) AND healthier `GoodBad` repayment (`r = +0.36`)!"),
        ("Control Mechanism:", "Always stratify by Tier/Income first OR run A/B Champion–Challenger credit-line experiments (Module 7) before policy rollouts!"),
        ("Interview Gold:", "Observational correlations score RISK (`GoodBad`), NOT causal treatment policy (`Limit Increase`)."),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "CRITICAL CREDIT RISK SEPARATION",
                  "Predictive models exploit correlation (`r = -0.559`, `r = +0.36`) to forecast WHO defaults; only controlled randomized experiments establish WHAT happens if you alter credit limits!",
                  style="navy")
    T.add_footer(s, 19, 50, FOOTER_TAG)
    T.set_notes(s, "55:00–56:00 | Correlation vs Causation Banking Trap",
                "Hit this boardroom survival lesson hard: `credit_limit` correlates positively (+0.36) with `GoodBad`, NOT because bigger credit lines cure defaults, but because Apex previously granted higher limits to high-income customers! Blindly raising limits on stressed Platinum accounts inflates loss given default.",
                "Trace Income → Limit and Income → GoodBad as the true common cause.",
                "If Limit and Income correlate at `+0.87`, how do we measure the real causal impact of raising a credit limit by $2,000? (A randomized 10% holdout experiment!)")

    # =========================================================================
    # SLIDE 20: Notebook 03 Walkthrough — Central Tendency & Dispersion Cells
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "NOTEBOOK 03 WALKTHROUGH • CELLS 2–4", "Reproducing Tier Means, Dispersion Table & Outlier Shifts in Code", "CORE 20/35")
    T.add_code_panel(s, "CELLS 2–4 CANONICAL EXECUTION (03_Descriptive_Stats_Portfolio.ipynb)",
"""# 1. Central Tendency Across Full Portfolio & Tiers
print(df['prev_quarter_spend'].agg(['mean', 'median']))       # $3,850.91 vs $2,963.57
print(df.groupby('card_tier')['prev_quarter_spend'].agg(['count', 'mean', 'median', 'skew']))

# 2. Outlier Stress Test (n=1,000 Full vs n=990 Clean < $18,000)
s_full = df['prev_quarter_spend']
s_core = s_full[s_full < 18000]
range_jump = (s_full.ptp() - s_core.ptp()) / s_core.ptp() * 100  # -> +120.0%!
iqr_jump   = ((s_full.quantile(.75)-s_full.quantile(.25)) /
              (s_core.quantile(.75)-s_core.quantile(.25)) - 1) * 100  # -> +3.5%!

# 3. Sample Variance (ddof=1) & Coefficient of Variation (%)
cv_pct = df[num_cols].std(ddof=1) / df[num_cols].mean() * 100""",
        0.50, 1.22, 8.20, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 4.72, "CODE SHORTCUT HIGHLIGHTS", [
        (".ptp() Peak-to-Peak:", "NumPy/Pandas shorthand for `max() - min()` (Exact Range = `$30,255.30` full vs `$13,753.57` core)."),
        (".agg(['mean', 'median']):", "Generates clean side-by-side summary metrics in 1 line across any Series or `groupby`."),
        ("Exact Output Lock:", "Mean `$3,850.91` | Med `$2,963.57` | SD `$3,545.12` | IQR `$2,315.75` | Skew `+2.515`."),
    ], accent=T.TEAL, body_size=9.5)
    T.add_callout(s, "NOTEBOOK RECONCILIATION CHECK",
                  "Ensure `cardholders_df['prev_quarter_spend'] < 18000` yields exact `n=990` clean rows—proving all 10 extreme boxplot dots sit >= `$18,000` (`$20,386–$30,335`).",
                  style="gold")
    T.add_footer(s, 20, 50, FOOTER_TAG)
    T.set_notes(s, "56:00–57:00 | Notebook 03 Code Walkthrough Part 1",
                "Briefly review the exact Pandas expressions from Notebook 03 Cells 2–4: `.agg(['mean', 'median'])`, `.ptp()` for Range, `.quantile(.75) - .quantile(.25)` for IQR, and `std(ddof=1) / mean() * 100` for CV%.",
                "Confirm learners observe +120.0% range jump vs +3.5% IQR jump right in their Colab output.",
                "Wait—does `.quantile(0.50)` return the exact same value as `.median()`? (Yes, 50th percentile == Median!)")

    # =========================================================================
    # SLIDE 21: Notebook 03 Walkthrough — Skewness & Correlation Heatmap Cells
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "NOTEBOOK 03 WALKTHROUGH • CELLS 5–7", "Computing Skewness, Pearson/Spearman Bounds & Core Correlation Heatmaps", "CORE 21/35")
    T.add_code_panel(s, "CELLS 5–7 CANONICAL CODE (03_Descriptive_Stats_Portfolio.ipynb)",
"""from scipy.stats import skew, pearsonr, spearmanr

# 1. Exact Sample Skewness (unbiased bias=False matches pandas .skew())
print("Portfolio Spend Skew:", round(df['prev_quarter_spend'].skew(), 3))   # -> +2.515
print("Q1 Txn Amount Skew:  ", round(txns_df['txn_amount'].skew(), 3))        # -> +3.617

# 2. Pearson (Linear) vs Spearman (Rank) Comparison
r_core, _  = pearsonr(df_core['prev_quarter_spend'], df_core['next_quarter_spend'])  # +0.97
r_twin, _  = pearsonr(df_core['prev_quarter_spend'], df_core['avg_monthly_spend'])   # +0.999
r_risk, _  = pearsonr(df['credit_utilization_pct'], df['GoodBad'])                   # -0.559

# 3. Annotated Correlation Matrix Heatmap (Core Portfolio)
sns.heatmap(df_core[corr_cols].corr(), annot=True, fmt=".2f", cmap="RdBu_r", vmin=-1, vmax=1)""",
        0.50, 1.22, 8.20, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 4.72, "HEATMAP CONFIGURATION RULES", [
        ("Diverging Palette:", "ALWAYS use `cmap='RdBu_r'` or `'coolwarm'` for correlations so `+1` red/blue opposes `-1`."),
        ("Symmetric Anchors:", "ALWAYS pass `vmin=-1, vmax=1, center=0`! Without this, Matplotlib stretches `-0.56` to full dark extreme—misleading executives!"),
        ("Decimal Precision:", "`fmt='.2f'` (`annot=True`) keeps all cells crisp inside 8×8 matrices."),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "CRITICAL PLOTTING HYGIENE (`vmin=-1, vmax=1`)",
                  "Always hardcode `vmin=-1, vmax=1` inside `sns.heatmap(corr)` so color intensity reflects true mathematical correlation bounds `-1 <= r <= +1`!",
                  style="teal")
    T.add_footer(s, 21, 50, FOOTER_TAG)
    T.set_notes(s, "57:00–58:00 | Notebook 03 Code Walkthrough Part 2",
                "Highlight two critical Python plotting habits in Cells 5–7: `pandas .skew()` matches `scipy.stats.skew(..., bias=False)` (+2.515), and `sns.heatmap(corr)` MUST fix `vmin=-1, vmax=1` to preserve honest visual perception across the true `[-1, +1]` domain.",
                "Point to `vmin=-1, vmax=1` on the code block.",
                "Why did `bureau_snapshot_df['credit_utilization_pct']` need `.dropna()` before passing to `scipy.stats.pearsonr()`, whereas `df.corr()` worked without it? (`df.corr()` drops NaNs pairwise automatically, while `scipy.stats.pearsonr()` returns `nan` if ANY `NaN` exists!)")

    # =========================================================================
    # SLIDE 22: The 3 Quantitative Hazards Handed Off to Module 4
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • MANDATORY GOVERNANCE HANDOFF", "Three Audited Hazards Passed From Module 3 to Feature Prep", "CORE 22/35")
    hazards = [
        ("HAZARD 1: EXTREME OUTLIERS & SKEW", [
            ("Statistical Proof:", "10 anomalies (`$20.4K–$30.3K`, led by `APEX-10642`) drive +2.515 Skew, yank Mean `$887` past Median, & blow up Range +120.0%."),
            ("Mod 4 Repair Plan:", "Reject naive Global IQR (`$7,763`, harms Infinite VIPs); apply Tier-Aware P99 Winsorization (`$13,899`) + `spend_outlier_flag`."),
        ], T.RED),
        ("HAZARD 2: BUREAU MISSINGNESS (9 NaNs)", [
            ("Statistical Proof:", "`bureau_snapshot_df` (`1,000 × 6`) hides 9 missing `NaN` values (`0.9%`) inside #1 default feature `credit_utilization_pct` (`r = -0.559`)!"),
            ("Mod 4 Repair Plan:", "Apply Median Imputation (`26.83%`) fit ONLY on `X_train`, preserving exact center without zero-fill debt distortion!"),
        ], T.GOLD),
        ("HAZARD 3: MULTICOLLINEARITY (r = +0.999)", [
            ("Statistical Proof:", "`prev_quarter_spend` and `avg_monthly_spend` move in lockstep (core `r = +0.9990`) across healthy accounts."),
            ("Mod 4/5 Repair Plan:", "Audit Variance Inflation Factor (VIF = 14.17 in Mod 5) and resolve via Clean Feature Drop or L1 Lasso (`alpha=25`)!"),
        ], T.NAVY),
    ]
    for i, (hh, hitems, acc) in enumerate(hazards):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + i * 4.18, 1.25, 3.98, 4.65, hh, hitems, accent=acc, title_color=tc, body_size=9.9)
    T.add_callout(s, "SINGLE-SOURCE CONTINUITY CHECKPOINT",
                  "Notice how NOTHING in this course is disconnected theory: every single Module 4 transformation (Median Impute, P99 Winsorization, VIF Pruning) fixes an exact Module 3 statistical proof!",
                  style="teal")
    T.add_footer(s, 22, 50, FOOTER_TAG)
    T.set_notes(s, "58:00–59:00 | Three Quantitative Hazards Handed Off to Module 4",
                "Anchor the conclusion of Module 3 right onto Master Slide 5's three handoff hazards: (1) 10 spend outliers skewing +2.515 and +120% Range -> cured by P99 Winsorization; (2) 9 Bureau NaNs inside our strongest r=-0.559 risk signal -> cured by zero-leakage Median Imputation; (3) r=+0.999 collinearity -> cured by VIF auditing & Lasso in Module 5.",
                "Highlight all 3 cards side-by-side showing Problem (Mod 3) → Solution (Mod 4/5).",
                "Wait—for Hazard 2 (9 missing utilization values), what would happen to `r = -0.559` if an analyst hastily ran `.fillna(0)` instead of Median Imputation? (Missing default accounts get scored as 0% debt!)")

    # =========================================================================
    # SLIDE 23: Module 3 Audit Lab Prompt
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • IN-CLASS STATISTICAL LAB", "5-Minute Quantitative Verification Drill Across Apex Portfolio Data", "LAB 23/35", badge_bg=T.TEAL, badge_fg=T.WHITE)
    lab_q = [
        ("1. TIER CV% VOLATILITY CHECK", "Which Visa card tier shows the LOWEST relative volatility (`CV = SD / Mean × 100`) on `prev_quarter_spend`—Classic or Infinite?", T.NAVY),
        ("2. ROBUST VS FRAGILE SPREAD", "Excluding the 10 accounts `>= $18,000`, compute the exact percentage drop in Range vs IQR on `prev_quarter_spend`.", T.RED),
        ("3. BESSEL SAMPLE DELTA", "Compare `credit_limit.std(ddof=1)` (Pandas) vs `np.std(credit_limit, ddof=0)` (NumPy) across the 1,000 cardholders.", T.TEAL),
        ("4. CORRELATION RANKING", "Rank the top 3 features correlated (by absolute `|r|`) with target `next_quarter_spend` in the clean core portfolio (`< $18K`).", T.GOLD),
    ]
    for i, (lh, lb, acc) in enumerate(lab_q):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 2) * 6.26, 1.22 + (i // 2) * 2.44, 6.06, 2.26, lh, [lb], accent=acc, title_color=tc, body_size=10.2)
    T.add_callout(s, "INSTRUCTOR TIMING CUE",
                  "Use either live coding (3–5 mins) or oral cold-calling during fast 1-hour cohorts; reveal Slide 24 verified answers right after.",
                  style="navy")
    T.add_footer(s, 23, 50, FOOTER_TAG)
    T.set_notes(s, "LAB SLIDE 23 | Quick Statistical Verification Drill",
                "If time allows inside the 60-minute window, give learners 3–4 minutes to verify these 4 numbers directly in Cell 7 or predict them orally before advancing to Slide 24.",
                "Highlight Task 1 (Classic vs Infinite CV%) and Task 4 (top predictors of next_quarter_spend).",
                "Before running code, estimate Visa Infinite's CV% (`SD $1,316 / Mean $8,540`) vs Visa Classic's (`SD $2,387 / Mean $1,564`)!")

    # =========================================================================
    # SLIDE 24: Audit Lab Verified Solutions
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • VERIFIED LAB OUTPUTS", "Audit Drill Reference Solutions (Reconciled to seed=42)", "CORE 24/35")
    T.add_styled_table(s,
        ["Drill Task", "Exact Calculation & Code", "Verified Result & Business Proof"],
        [
            ["1. Tier CV%", "`SD / Mean × 100` by `card_tier`", "Visa Infinite: 15.4% (`$1,316/$8,540`) vs Classic: 152.6% (`$2,387/$1,564` — 10× noisier!)"],
            ["2. Range vs IQR", "`s_full` vs `s_full < $18K` (`n=990`)", "Range inflates +120.0% (`$13,754→$30,255`) while IQR shifts only +3.5% (`$2,238→$2,316`)."],
            ["3. Bessel Delta", "`credit_limit.std(ddof=1)` vs `ddof=0`", "Sample `ddof=1`: $8,882.67 vs Population `ddof=0`: $8,878.23 (`+$4.44`)."],
            ["4. NextSpend Core |r|", "`df_core.corr()['next_quarter_spend']`", "#1 `prev_quarter_spend` (+0.97), #2 `credit_limit` (+0.92), #3 `annual_income_k` (+0.89)."],
        ],
        left=0.50, top=1.22, width=12.333, height=3.15, col_widths=[1.85, 3.65, 6.833], font_size=9.4,
        cell_fills={(0, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (3, 2): (T.RGBColor(0xFE, 0xF9, 0xE7), T.NAVY_DARK, True)}
    )
    T.add_kpi_card(s, 0.50, 4.50, 3.00, 1.46, "INFINITE CV%", "15.4%", "Hyper-consistent VIP core", accent=T.TEAL)
    T.add_kpi_card(s, 3.61, 4.50, 3.00, 1.46, "CLASSIC CV%", "152.6%", "10× higher relative volatility", accent=T.RED, val_color=T.RED)
    T.add_kpi_card(s, 6.72, 4.50, 3.00, 1.46, "NEXTSPEND TOP r", "+0.97", "PrevSpend lags predict CFO rev", accent=T.NAVY)
    T.add_kpi_card(s, 9.83, 4.50, 3.00, 1.46, "LIMIT SIGNAL", "+0.92", "Drives Mod 5 OLS/Lasso R²", accent=T.GOLD)
    T.add_callout(s, "MODELING FORECAST PREVIEW",
                  "Because `prev_quarter_spend (+0.97)`, `credit_limit (+0.92)`, and `annual_income_k (+0.89)` correlate strongly with `next_quarter_spend`, Module 5 Clean Multiple OLS achieves `R² = 0.9452`!",
                  style="gold")
    T.add_footer(s, 24, 50, FOOTER_TAG)
    T.set_notes(s, "LAB SOLUTIONS 24 | Verified Reference Answers",
                "Look at Drill #1: Visa Classic CV% (`152.6%`) is nearly TEN TIMES more volatile relative to its mean than Visa Infinite (`15.4%`)! And Drill #4 directly foreshadows Module 5: those `+0.97`, `+0.92`, and `+0.89` linear predictors let Regression hit `R² = 0.9452–0.9811`!",
                "Point to the 15.4% vs 152.6% KPI cards to celebrate the analytical insight.",
                "Which tier requires Tier-Aware outlier governance most urgently—Infinite (15.4% CV) or Classic (152.6% CV)? (Classic & Platinum!)")

    # =========================================================================
    # SLIDE 25: CFO vs CRO Statistical Reporting Charter
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • EXECUTIVE GOVERNANCE", "Stakeholder Statistical Charter: Choosing the Exact Metric by Mandate", "CORE 25/35")
    T.add_styled_table(s,
        ["Executive / Mandate", "Business Question", "Required Metric Choice", "Forbidden Mistake"],
        [
            ["CFO (Spend Growth)", "Total Q1 portfolio revenue & reserve accrual?", "N × Mean (`1,000 × $3,850.91 = $3,850,911.53`)", "Multiplying `N × Median` (`$2.96M` loses `$887K` of real spend!)"],
            ["CMO (Typical User)", "What does a typical Classic customer spend?", "Median (`$656`) + IQR (`$2,090`)", "Setting retention hurdles at distorted Mean (`$1,564`)!"],
            ["CRO (Credit Risk)", "How tightly does Utilization track default risk?", "Pearson `r = -0.559` + Bimodal Hist", "Quoting `35.48% Mean Util` alone without risk separation!"],
            ["Model Validation", "Is input data healthy before training OLS?", "Skew (`+2.515`), Spearman `rho`, NaN count (`9`)", "Training OLS blindly on Range-distorted raw tables (`+120%`)!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[2.10, 3.00, 3.70, 3.533], font_size=9.3
    )
    T.add_callout(s, "ENTERPRISE ANALYST DISCIPLINE",
                  "Match the statistical lens strictly to the decision: Totals always need Arithmetic Mean; Typical customer behavior under positive skew ALWAYS needs Median + IQR!",
                  style="teal")
    T.add_footer(s, 25, 50, FOOTER_TAG)
    T.set_notes(s, "GOVERNANCE SLIDE 25 | CFO vs CMO vs CRO Charter",
                "Resolve the classic executive argument cleanly: 'Wait—you said Median beats Mean for Classic spend, so why use Mean for the $3.85M CFO portfolio total?' Answer: Mean is the ONLY center whose product `N × Mean` reconstructs exact total portfolio dollars!",
                "Contrast Rows 1 (`CFO = N × Mean`) and 2 (`CMO = Median + IQR`).",
                "If Finance multiplies `1,000 × Median ($2,963.57)`, how many real portfolio dollars disappear off the income statement? (Nearly $887,341!)")

    # =========================================================================
    # SLIDE 26: Top 5 Statistical Pitfalls in Production
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • DEFENSIVE STATISTICS", "Five Descriptive Statistics Pitfalls That Sabotage Banking Models", "CORE 26/35")
    T.add_styled_table(s,
        ["#", "Statistical Pitfall", "Concrete Banking Failure Mode", "Verified Correction"],
        [
            ["1", "Mixing `ddof=0` vs `ddof=1`", "`np.std()` understates small-cohort risk SD vs `df.std()`.", "Explicitly pass `ddof=1` in NumPy (`np.std(x, ddof=1)`)."],
            ["2", "Pearson `r` Alone on Skew/Curves", "10 outliers pull `Prev/Next r` down (`0.97→0.77`); misses U-shapes.", "Always pair Scatterplot + Pearson `r` + Spearman `rho`."],
            ["3", "Confusing `r = +0.36` with Causation", "Raising Classic credit limits raises losses despite `+0.36` correlation.", "Control for Income/History confounders or run 10% A/B tests."],
            ["4", "Bimodal Mean Fallacy", "`35.48%` mean utilization hides `~20%` Good vs `~78%` Bad peaks.", "Split distributions by target class (`Good=1` vs `Bad=0`) first!"],
            ["5", "Forgetting Correlation Bounds `[-1, +1]`", "Reporting `Cov(Limit, Spend)` (`+2.4e7`) or unbounded scores in slides.", "Normalize to Pearson `r` strictly within `[-1.0, +1.0]`."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.45, 2.75, 4.65, 4.483], font_size=9.4,
        cell_fills={(r, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True) for r in range(5)}
    )
    T.add_callout(s, "ANALYTICS REVIEW CHECKLIST",
                  "Any executive deck citing correlations, spreads, or averages must pass all 5 checks before going to Credit Committee.",
                  style="red")
    T.add_footer(s, 26, 50, FOOTER_TAG)
    T.set_notes(s, "PITFALLS SLIDE 26 | Five Production Statistical Pitfalls",
                "Highlight Pitfalls #2 (`Pearson distorted by outliers`) and #4 (`Bimodal Mean Illusion` at 35.48%)—both happen invisibly if analysts never plot histograms or scatter plots first.",
                "Walk row 1 through 5 concisely.",
                "Why is an unscaled Covariance of `+24,500,000` nearly impossible for a Risk Committee to interpret compared to `r = +0.86`?")

    # =========================================================================
    # SLIDE 27: Certification Checkpoint Q15 (Outlier Influence on Dispersion)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q15", "Exam Checkpoint Q15: Which Dispersion Measure Is Most Sensitive to Outliers?", "EXAM Q15", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #15):", "Which statistical measure of spread/dispersion is MOST heavily influenced by extreme outliers in a dataset?"),
        ("Correct Answer:", "Range (`Max - Min`) — and secondarily Standard Deviation / Variance (`ddof=1`)."),
        ("Resistant Contrast:", "Interquartile Range (`IQR = Q3 - Q1`) and Median stay rock-steady!"),
    ], accent=T.RED, body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA × APEX PORTFOLIO PROOF (seed=42)", [
        ("Without 10 Fliers (`<$18K`):", "Range = `$13,754`, SD = `$2,879`, IQR = `$2,238`."),
        ("With 10 Fliers (`n=1,000`):", "Range = `$30,255` (+120.0%!), SD = `$3,545` (+23.1%), IQR = `$2,316` (only +3.5%!)."),
        ("Mathematical Reason:", "`Range = Max - Min` relies 100% on the single largest and smallest numbers—zero protection from `10` outliers!"),
    ], accent=T.NAVY, body_size=10.3)
    T.add_callout(s, "EXAM OPTION DISCRIMINATOR",
                  "If an MCQ gives `[Mean, Median, Mode, Range]` or asks `[IQR, Median, Range, Mode]` for dispersion distortion: pick Range immediately!",
                  style="gold")
    T.add_footer(s, 27, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q15 SLIDE 27 | Dispersion Outlier Sensitivity",
                "Lock in Certification Question 15 cleanly: Range (`Max - Min`) explodes +120.0% from $13,754 to $30,255 under just 10 outliers, whereas IQR moves only +3.5%.",
                "Contrast both cards—prompt/answer on the left, empirical seed=42 proof on the right.",
                "Why is Variance / Standard Deviation MORE resistant than Range yet LESS resistant than IQR? (Squared deviations pull SD +23.1%, vs +120% Range vs +3.5% IQR!)")

    # =========================================================================
    # SLIDE 28: Certification Checkpoint Q16 (Skewness Direction)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q16", "Exam Checkpoint Q16: When Mean > Median, What Is the Skew Direction?", "EXAM Q16", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #16):", "If the Mean of a credit card spend dataset is significantly greater than the Median, what is the distribution's skewness?"),
        ("Correct Answer:", "Positive / Right-Skewed (`Skew > 0`)."),
        ("Mirror Rule:", "If `Mean < Median` → Negative / Left-Skewed (`Skew < 0`); If `Mean ≈ Median` → Symmetric (`Skew ≈ 0`)."),
    ], accent=T.GOLD, title_color=T.RGBColor(0x9A, 0x6B, 0x00), body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA × APEX PORTFOLIO PROOF (seed=42)", [
        ("Portfolio Quarter Spend:", "Mean `$3,850.91` > Median `$2,963.57` → Verified Skewness = `+2.515` (Right-Skewed!)."),
        ("Classic Tier Spend:", "Mean `$1,563.82` > Median `$655.56` → Extreme Skew = `+8.482`!"),
        ("Infinite Tier Contrast:", "Mean `$8,539.91` ≈ Median `$8,542.94` → Skew = `+0.296` (Near-Symmetric!)."),
    ], accent=T.TEAL, body_size=10.3)
    T.add_callout(s, "VISUAL TAIL MEMORY HOOK",
                  "Right tail = High `$30,335` outliers pulling the Mean right above the Median → Right-Skewed / Positive Skew!",
                  style="teal")
    T.add_footer(s, 28, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q16 SLIDE 28 | Skewness Direction Lock",
                "Lock in Certification Question 16 cleanly: Mean ($3,850.91) > Median ($2,963.57) proves Positive / Right-Skewed (+2.515). Remember: the tail points right and pulls the Mean with it!",
                "Point to the Classic (+8.482) vs Infinite (+0.296) side comparison.",
                "Without calculating `.skew()`, just seeing Mean = $8,540 and Median = $8,543 tells you what about Visa Infinite? (Almost perfectly symmetric!)")

    # =========================================================================
    # SLIDE 29: Certification Checkpoint Q17 (Correlation Coefficient Bounds)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q17", "Exam Checkpoint Q17: Valid Bounds of Pearson Correlation Coefficient r", "EXAM Q17", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #17):", "What are the exact minimum and maximum possible bounds of Pearson's correlation coefficient `r`?"),
        ("Correct Answer:", "`-1` to `+1` (`-1.0 <= r <= +1.0`)."),
        ("Boundary Semantics:", "`-1.0` = Exact inverse line; `0.0` = No linear relationship; `+1.0` = Exact positive line."),
    ], accent=T.NAVY, body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA × APEX ANCHORS ACROSS [-1, +1]", [
        ("Strong Negative Default:", "`Util%` vs `GoodBad` → `r = -0.5590`."),
        ("Near-Zero Linear Link:", "`Age` vs `Spend` → `r ≈ +0.036`."),
        ("Strong Target Signal:", "`PrevSpend` vs `NextSpend` → `r = +0.97` (core)."),
        ("Collinear Boundary Alert:", "`PrevSpend` vs `AvgMoSpend` → `r = +0.999` (touching `+1.0` ceiling!)."),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "EXAM CONTRAST TRAP",
                  "Do NOT confuse Pearson `r` bounds (`-1 to +1`) with `R²` Coefficient of Determination bounds (`0 to +1` in Module 5 Regression) or Probability bounds (`0 to 1` in Module 6)!",
                  style="red")
    T.add_footer(s, 29, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q17 SLIDE 29 | Correlation Bounds -1 to +1 Lock",
                "Lock in Certification Question 17 cleanly: Correlation bounds are ALWAYS `-1 to +1`. Flag the red callout trap: students often confuse `r` (`-1 to +1`) with Regression `R²` (`0 to 1`) later in Module 5!",
                "Highlight `-0.5590` and `+0.999` sitting inside `[-1, +1]`.",
                "If feature X and target Y have `r = -0.80`, what does OLS `R² = r²` equal in Simple Regression? (`(-0.80)^2 = +0.64` — always non-negative!)")

    # =========================================================================
    # SLIDE 30: Phase 3 Textbook Mastery Quiz Q3.1–Q3.5
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • PHASE 3 MASTERY CHECK", "Full 5-Question Phase 3 Textbook Review (Q3.1 – Q3.5)", "CORE 30/35")
    T.add_styled_table(s,
        ["Item", "Phase 3 Textbook Question", "Verified Canonical Answer"],
        [
            ["Q3.1", "Which measure of spread (Range, Variance/SD, IQR) is most distorted by outliers?", "Range (`+120.0%` jump `$13,754 → $30,255`) — followed by SD/Variance; IQR rises only `+3.5%`."],
            ["Q3.2", "Spend Mean `$3,850.91` vs Median `$2,963.57` — skewness direction?", "Positive / Right-skewed (`+2.515`); 10 high-spend outliers pull the Mean right of Median."],
            ["Q3.3", "Permissible bounds of Pearson correlation `r` (`Util% vs GoodBad`)?", "`-1.0` to `+1.0` (`-1` perfect inverse, `0` no linear link, `+1` perfect positive; `Util% = -0.559`)."],
            ["Q3.4", "Why check `CV%` before comparing Credit Limit SD (`$8,883`) vs Util% SD (`27.5%`)?", "Raw SD carries incompatible dollar vs `%` units; `CV% = (SD/Mean)×100` compares normalized volatility (`68.2% vs 77.4%`)."],
            ["Q3.5", "What do `r = +0.999` (`Prev vs AvgMo`) and `9 NaNs` demand in Module 4?", "Drop/regularize redundant twin (`VIF = 14.17` in Mod 5) and Median-Impute `credit_utilization_pct` (`26.83%`)."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.75, 4.95, 6.633], font_size=9.1
    )
    T.add_callout(s, "UNIFIED CURRICULUM CHECK",
                  "Notice Q3.1–Q3.3 match Certification Q15–Q17 verbatim, while Q3.4–Q3.5 build deeper engineering rigor on CV% and Module 4 prep.",
                  style="gold")
    T.add_footer(s, 30, 50, FOOTER_TAG)
    T.set_notes(s, "MASTERY QUIZ 30 | Full Phase 3 Review Q3.1–Q3.5",
                "Run through all 5 items from `Phase3_Ch3_Visa_Apex_Textbook_v2.docx` cleanly so both exam drills (Q3.1–Q3.3) and engineering synthesis (Q3.4–Q3.5) feel automatic.",
                "Pause on Q3.4 to remind everyone why `$8,883` Limit SD cannot be compared directly to `27.5%` Util SD without CV%.",
                "Any questions across Q3.1–Q3.5 before turning to our Statistical Decision Tree?")

    # =========================================================================
    # SLIDE 31: Interactive Decision Tree — Choosing the Right Statistic
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • ANALYST WORKFLOW", "Descriptive Decision Tree: Center, Spread & Correlation Selection", "CORE 31/35")
    T.add_chevron_flow(s, [
        ("STEP 1: PLOT FIRST", "Hist + Boxplot", "Never compute stats\nblind—check symmetry\n& red fliers first!", T.NAVY, T.WHITE),
        ("STEP 2: CHECK SKEW", "|Skew| < 0.5?\n(e.g. Infinite)", "YES → Mean ± SD\nNO → Median & IQR\n(+ CV% if > 0)", T.TEAL, T.WHITE),
        ("STEP 3: CHECK LINK", "Scatter (X, Y)\nLinear vs Monotonic", "Linear/Clean → Pearson\nOutliers/Curve →\nSpearman rho", T.GOLD, T.NAVY_DARK),
        ("STEP 4: HANDOFF", "Audit Red Flags", "Skew > 1 → Winsorize\nNaNs > 0 → Med Impute\n|r(X1,X2)| > .85 → VIF", T.RED, T.WHITE),
    ], top=1.25, height=1.82)
    T.add_panel_card(s, 0.50, 3.30, 6.00, 2.62, "APPLIED TO VISA CLASSIC (Skew +8.48, CV 152.6%)", [
        ("Center/Spread Choice:", "Report Median `$656` [IQR `$2,090`] for typical user; reserve Mean `$1,564` strictly for total revenue rollups."),
        ("Pipeline Action:", "Cap extreme Classic spenders (`$21K–$30K`) via Module 4 P99 Winsorization (`$13,899`)."),
    ], accent=T.RED, body_size=9.8)
    T.add_panel_card(s, 6.83, 3.30, 6.00, 2.62, "APPLIED TO VISA INFINITE (Skew +0.30, CV 15.4%)", [
        ("Center/Spread Choice:", "Symmetric VIP band—Mean `$8,540` ± SD `$1,316` works seamlessly alongside Median `$8,543`!"),
        ("Pipeline Action:", "Do NOT let global IQR cutoffs (`$7,763`) touch healthy Visa Infinite spenders!"),
    ], accent=T.TEAL, body_size=9.8)
    T.add_callout(s, "TWO TIERS, TWO STATISTICAL PLAYBOOKS",
                  "Blindly applying one statistical rule across Classic and Infinite either obscures Classic outliers or deletes Infinite VIPs!",
                  style="navy")
    T.add_footer(s, 31, 50, FOOTER_TAG)
    T.set_notes(s, "WORKFLOW SLIDE 31 | Statistical Decision Workflow",
                "Give analysts a concrete 4-step workflow they can follow on any fresh banking table on Monday morning: Plot first → Check Skew (`|Skew| < 0.5`?) → Check Linearity vs Outliers (`Pearson` vs `Spearman`) → Document Handoff Repairs.",
                "Contrast the Classic vs Infinite bottom cards showing why segmentation + statistics go hand in hand.",
                "In Step 4, what exact threshold of predictor-to-predictor `|r|` triggers a collinearity / VIF audit? (`|r| > 0.85`—and our `Prev vs AvgMo` sits at `0.999`!)")

    # =========================================================================
    # SLIDE 32: Empirical Rule vs Chebyshev Inequality on Visa Tiers
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • DISTRIBUTION REALITY CHECK", "Why Gaussian 68–95–99.7 Rules Work on Infinite Yet Fail Classic", "CORE 32/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "VISA INFINITE (Skew +0.30 → 68–95–99.7 HOLDS)", [
        ("Mean ± 1 SD:", "`$8,540 ± $1,316` = `$7,224 – $9,856` (~68% of VIPs fit cleanly inside!)."),
        ("Mean ± 2 SD:", "`$8,540 ± $2,632` = `$5,908 – $11,172` (~95% bounds sit cleanly positive)."),
        ("Result:", "Parametric Gaussian intervals match actual VIP spend quartiles closely."),
    ], accent=T.TEAL, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA CLASSIC (Skew +8.48 → GAUSSIAN COLLAPSES!)", [
        ("Naive Mean ± 1 SD:", "`$1,564 ± $2,387` = `-$823 to $3,951` — NEGATIVE lower spend makes ZERO physical sense!"),
        ("Chebyshev Bound:", "Distribution-free Chebyshev (`>= 1 - 1/k²` = 75% within 2 SD) handles arbitrary skew—OR better yet, quote `[Q1, Median, Q3]` percentiles!"),
        ("Lesson:", "Negative `Mean - 1·SD` is an instant red flag of severe positive skewness!"),
    ], accent=T.RED, body_size=10.1)
    T.add_callout(s, "1-SECOND SKEW SHORTCUT TEST",
                  "Whenever `Standard Deviation > Mean` (`CV% > 100%`, like Classic `CV = 152.6%`) on a non-negative dollar variable, the distribution CANNOT be symmetric Gaussian!",
                  style="red")
    T.add_footer(s, 32, 50, FOOTER_TAG)
    T.set_notes(s, "REALITY CHECK 32 | Empirical Rule Failure on Skewed Classic Tier",
                "Demonstrate a classic real-world math sanity test: for Visa Classic, Mean = $1,564 and SD = $2,387. If someone quotes 'Mean ± 1 SD' ($1,564 - $2,387 = -$823), they just claimed negative dollar credit spend! Whenever `SD > Mean` on non-negative dollars (`CV > 100%`), abandon Gaussian intervals and report quantiles.",
                "Highlight the -$823 nonsensical lower limit on Visa Classic vs clean [$7,224–$9,856] on Visa Infinite.",
                "Does a negative `Mean - SD` automatically mean the dataset has negative numbers, or extreme positive skew? (Extreme positive skew!)")

    # =========================================================================
    # SLIDE 33: One-Glance Module 3 Formula & Pandas Cheat Sheet
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • STATISTICAL REFERENCE", "Formula & Pandas One-Liner Cheat Sheet for Portfolio Audits", "CORE 33/35")
    T.add_styled_table(s,
        ["Statistic", "Mathematical Expression", "Python / Pandas Code", "Apex Canonical Value (`prev_spend`)"],
        [
            ["Arithmetic Mean", "x̄ = (1/n) · Σ xᵢ", "s.mean()", "$3,850.91"],
            ["Median (P50)", "Middle sorted value (`Q2`)", "s.median()", "$2,963.57"],
            ["Sample Std Dev", "s = sqrt( Σ(xᵢ - x̄)² / (n - 1) )", "s.std(ddof=1)", "$3,545.12  (np.std needs ddof=1!)"],
            ["IQR (Resistant)", "IQR = Q3 (75%) - Q1 (25%)", "s.quantile(.75) - s.quantile(.25)", "$2,315.75  (+3.5% under outliers)"],
            ["Range (Fragile)", "Range = max(x) - min(x)", "s.max() - s.min()  /  s.ptp()", "$30,255.30 (+120.0% outlier explosion!)"],
            ["Coeff. of Variation", "CV% = (s / x̄) × 100", "s.std(ddof=1) / s.mean() * 100", "92.1% portfolio (15.4% Inf / 152.6% Clas)"],
            ["Skewness", "Sample Fisher-Pearson 3rd moment", "s.skew()", "+2.515 (Right-skewed: Mean > Median)"],
            ["Pearson Correlation", "r = Cov(X,Y) / (s_X · s_Y) ∈ [-1, +1]", "df.corr(numeric_only=True)", "Util vs GoodBad -0.559; Core +0.999"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[2.05, 3.25, 3.55, 3.483], font_size=9.1
    )
    T.add_callout(s, "ALL-IN-ONE MODULE 3 BOOKMARK",
                  "Keep Slide 33 beside `03_Descriptive_Stats_Portfolio.ipynb` during open-book team workshops—every formula, Pandas syntax, and seed=42 anchor sits cleanly here.",
                  style="gold")
    T.add_footer(s, 33, 50, FOOTER_TAG)
    T.set_notes(s, "CHEAT SHEET 33 | Formulas & Pandas Syntax Reference",
                "Give learners one concise bookmark uniting all 8 statistics covered in Module 3 along with their exact Pandas syntax and canonical `seed=42` numbers.",
                "Spot-check Range (`s.ptp()`) vs IQR (`quantile(.75) - quantile(.25)`) and remind everyone of `ddof=1`.",
                "Ready to verify how Module 3 links directly into Module 4's Diagnostic EDA?")

    # =========================================================================
    # SLIDE 34: Program Synthesis — From Stats to Feature Pipelines
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • CONTINUITY ARCHITECTURE", "How Every Descriptive Discovery Directly Dictates Module 4 Engineering", "CORE 34/35")
    T.add_styled_table(s,
        ["Module 3 Statistical Discovery", "Severity", "Module 4 Pipeline Transformation", "Downstream Impact (Mods 5–7)"],
        [
            ["`bureau_snapshot_df` has 9 NaNs (`0.9%`)", "CRITICAL", "Zero-Leakage Median Imputation (`26.83%` median preserved!)", "Retains all 1,000 IDs for LogReg & K-Means"],
            ["10 extreme outliers pull Skew `+2.515` & Range `+120%`", "HIGH", "Tier-Aware P99 Winsorization (`$13,899`) + `spend_outlier_flag`", "Rescues OLS/Lasso RMSE (`$447`) & K-Means clusters"],
            ["`Util%` correlates `r = -0.559` with `GoodBad`", "OPPORTUNITY", "Engineer `utilization_income_stress` (`r = -0.587` / `-0.547`) & `spend_to_limit`", "Boosts Mod 6 LogReg ROC-AUC to `0.8463`"],
            ["`PrevSpend` vs `AvgMoSpend` correlate `r = +0.999`", "HIGH", "Flag VIF = 14.17 & test Clean vs Lasso (`alpha=25`) L1 shrinkage", "Top regression accuracy (`R² = 0.9811, MAPE 10.81%`)"],
        ],
        left=0.50, top=1.25, width=12.333, height=4.60, col_widths=[3.45, 1.25, 4.15, 3.483], font_size=9.3,
        cell_fills={(0, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (2, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_callout(s, "CRISP-DM PHASE 2 → PHASE 3 TRANSITION COMPLETE",
                  "Data Understanding (Hours 1–6) ends only after quantitative anomalies are measured and converted into concrete Data Preparation tickets!",
                  style="teal")
    T.add_footer(s, 34, 50, FOOTER_TAG)
    T.set_notes(s, "SYNTHESIS 34 | Direct Map From Module 3 Stats to Module 4 Code",
                "Trace all 4 rows cleanly so learners appreciate how CRISP-DM Phase 2 (Data Understanding) generates the exact requirements checklist for CRISP-DM Phase 3 (Data Preparation in Module 4).",
                "Point to each row showing statistical discovery on the left and exact Python pipeline fix in the middle.",
                "If someone jumped straight from Module 2 raw CSVs into Module 5 Linear Regression without fixing Hazards 1–3, which error metric would suffer first? (`NaN ValueError` on LogReg/Lasso, plus exploded OLS errors from `$30,335`!)")

    # =========================================================================
    # SLIDE 35: Core Close & Bridge to Module 4
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 3 • CLOSEOUT & MODULE 4 PREVIEW", "Bridge to Module 4: Imputation, P99 Winsorization & The A34 Reveal", "CORE 35/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "MEDIAN IMPUTATION", "26.83% Exact", "Fixes 9 NaNs (27.39% SD)", accent=T.TEAL)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "P99 WINSORIZE CAP", "$13,899 Cap", "+ spend_outlier_flag (10 accts)", accent=T.GOLD)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "A34 REVEAL (χ²=38.5)", "81.0% vs 44.1%", "Cramér's V = 0.196 (OHE!)", accent=T.NAVY)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "LATE PAY JUMP", "19.1% → 79.6%", "4.17× default multiplier (2+ late)", accent=T.RED, val_color=T.RED)

    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.82, "WHAT HAPPENS NEXT IN MODULE 4 (04_Diagnostic_EDA_FeatureEng.ipynb — 2 HOURS)", [
        ("1. Missing-Value Triage (9 NaNs):", "Prove why Zero-Fill lies about debt and Median Imputation (`26.83%`) preserves center—and MUST fit strictly inside `X_train`."),
        ("2. Global IQR ($7,763) vs. Tier P99 ($13,899):", "Expose why textbook IQR falsely chops Visa Infinite VIPs, and implement P99 Winsorization + `spend_outlier_flag`."),
        ("3. Counterintuitive CreditHistory `A34` (`81.0%` Good!):", "Run Chi-Square (`χ² = 38.53, V = 0.196`) and enforce `OneHotEncoder(drop='first')` instead of ordinal `0..4` encoding."),
        ("4. Domain Ratios & Zero-Leakage `ColumnTransformer`:", "Build `utilization_income_stress`, scale-sensitive vs tree-invariant matrix, and 3 Exam Checkpoints (`Q18–Q20`)."),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "HOUR 6 WRAP-UP PROMPT",
                  "Quick pulse check before launching Module 4: In `CreditHistory`, does `A34 ('Critical / Other Credits')` turn out BETTER or WORSE than `A30 ('No Credits Taken')`? Prepare to be shocked in Module 4!",
                  style="gold")
    T.add_footer(s, 35, 50, FOOTER_TAG)
    T.set_notes(s, "CLOSEOUT 35/50 | Bridge to Module 4",
                "Close Hour 6 cleanly and build anticipation for our 2-hour Module 4 Diagnostic EDA sprint: we will solve the 9 NaNs, compare Global IQR ($7,763) against Tier-Aware P99 ($13,899), uncover the counterintuitive CreditHistory `A34` (`81.0%` Good!) Chi-Square finding, and wrap everything in leak-free Scikit-Learn `ColumnTransformer` pipelines!",
                "Highlight the 4 KPI teaser cards leading into `04_Diagnostic_EDA_FeatureEng.ipynb`.",
                "Why must all scalers and median imputers be wrapped inside a Pipeline and `.fit()` strictly on `X_train` rather than the full 1,000 rows?")
