from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

FOOTER_TAG = "Module 3: Buffer & Deep-Dive Reserve"


def build_buffer_slides(prs):
    # =========================================================================
    # SLIDE 36: Buffer Divider (Dark Navy + Crisp Light Footer)
    # =========================================================================
    s = T.add_blank_slide(prs)
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = T.NAVY_DARK
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    bar.fill.solid(); bar.fill.fore_color.rgb = T.GOLD; bar.line.fill.background()

    tb = s.shapes.add_textbox(Inches(0.65), Inches(0.85), Inches(12.0), Inches(0.42))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "FACILITATOR BUFFER & DEEP-DIVE RESERVE  •  SLIDES 36–50 (MATH PROOFS, DEBATES & CLINICS)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.65), Inches(1.40), Inches(12.0), Inches(1.15))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Module 3 Statistical Clinics,\nBudgeting Debates & Edge-Case Math"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(30); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tracks = [
        ("TRACK A • MATH & CODE (37–40)", "Why Variance squares deviations, ddof=0 vs ddof=1 drift, Log1p skew taming, Kendall tau vs Spearman rho.", T.TEAL),
        ("TRACK B • EXECUTIVE CLINICS (41–44)", "CFO Mean vs Median budgeting debate, Anscombe's Quartet illusion, conditional Good/Bad r, P10/P90/P99 deciles.", T.GOLD),
        ("TRACK C • GOV & DRILLS (45–50)", "VIF 14.17 weight instability, SR 11-7 PSI baseline, grouped agg skew, 10-term Glossary & Flashcards.", T.RED),
    ]
    for i, (th, tb_txt, acc) in enumerate(tracks):
        T.add_panel_card(s, 0.65 + i * 4.08, 3.00, 3.88, 2.55, th, [tb_txt],
                         accent=acc, bg=T.RGBColor(0x22, 0x29, 0x7A), title_color=T.GOLD, body_size=10.4)
        for shp in list(s.shapes)[-1:]:
            if shp.has_text_frame:
                for p in shp.text_frame.paragraphs[1:]:
                    for run in p.runs:
                        run.font.color.rgb = T.WHITE

    T.add_callout(s, "RESERVE DEPLOYMENT GUIDE",
                  "Deploy Tracks A–C whenever quantitative cohorts ask for mathematical derivations, executive budgeting nuance, or extra Q15–Q17 exam drills.",
                  style="gold", left=0.65, top=5.85, width=12.04, height=0.82)
    tb_f = s.shapes.add_textbox(Inches(0.65), Inches(6.95), Inches(12.0), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = f"Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  {FOOTER_TAG}  •  Slide 36 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "BUFFER SLIDE 36 | Statistical Reserve Directory",
                "Slides 36–50 provide 15 deep-dive statistical proofs, boardroom budgeting debates, and exam drills for advanced cohorts finishing the 1-hour core early.",
                "Pick the track aligned with your room's analytical background.",
                "Would your team prefer a math clinic on VIF / log transforms (Track A) or the CFO budgeting Mean-vs-Median debate (Track B)?")

    # =========================================================================
    # SLIDE 37: Math Clinic — Why Variance Squares Deviations
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 37/50 • MATHEMATICAL INTUITION", "Why Does Sample Variance Square Deviations Instead of Taking |x - x̄|?", "BUFFER 37/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 5.95, 4.65, "THREE REASONS MATH USES SQUARING", [
        ("1. Smooth Calculus Derivatives:", "`(x - μ)²` is differentiable everywhere—giving Ordinary Least Squares (`OLS`) its exact unique closed-form minimum!"),
        ("2. Variance Additivity:", "Independent risk shocks add cleanly by Variance: `Var(A + B) = Var(A) + Var(B)`—never true for Mean Absolute Deviation (`MAD`)."),
        ("3. Exponential Tail Sensitivity:", "A `$26K` residual error contributes `676M` squared vs only `$26K` linear—explaining why SD rose +23.1% while MAD rose far less!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_panel_card(s, 6.88, 1.25, 5.95, 4.65, "ROBUST ALTERNATIVE: MEDIAN ABSOLUTE DEVIATION (MAD)", [
        ("Definition:", "`MAD = median(|x - median(x)|)` completely ignores the 10 extreme outliers (`$20K–$30K`)!"),
        ("Practical Use:", "Fraud anomaly detectors compute Robust Z-score = `0.6745 × (x - median) / MAD` so extreme outliers cannot hide inside inflated SD!"),
        ("Unit Advantage:", "Just like IQR and Standard Deviation (`$3,545`), MAD is reported in clean original dollars (`$` instead of `$²`)."),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "CONNECTING VARIANCE TO LOSS FUNCTIONS",
                  "In Module 5 you will contrast RMSE (penalizes squared $1,578 outlier errors) vs MAE (linear $358 error)—the exact regression parallel of Variance vs MAD!",
                  style="gold")
    T.add_footer(s, 37, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 37 | Variance Squaring vs Robust MAD",
                "If learners ask why statistics squares errors instead of taking absolute deviations: squaring makes curves smooth for calculus (`OLS` and Ridge/Lasso L2), adds cleanly across independent risks, and amplifies outliers exponentially—which is why Module 5 checks BOTH RMSE and MAE!",
                "Highlight how Robust Z-score (`median + MAD`) stops fraudsters from hiding behind inflated SD.",
                "In a small sample `[100, 100, 100, 30000]`, why does SD explode while MAD stays near zero?")

    # =========================================================================
    # SLIDE 38: Code Clinic — Reconciling NumPy ddof=0 vs Pandas ddof=1
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 38/50 • PYTHON AUDIT CLINIC", "Small-Sample Volatility Trap: Reconciling np.std(ddof=0) vs. pd.std(ddof=1)", "BUFFER 38/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "SMALL-N CASE: 12 MONTHS OF 2025 PORTFOLIO SPEND (monthly_portfolio_df)",
"""import numpy as np
m25 = monthly_df.iloc[:12]["total_portfolio_spend"]

# Pandas sample SD (n - 1 = 11 degrees of freedom):
print("Pandas sample SD (ddof=1):  ", round(m25.std(), 2))            # -> $132,377.79

# Default NumPy population SD (n = 12 denominator):
print("NumPy default SD (ddof=0):  ", round(np.std(m25), 2))          # -> $126,742.20 (-4.26%!)
print("NumPy fixed (ddof=1):       ", round(np.std(m25, ddof=1), 2))  # -> $132,377.79 (Match!)""",
        0.50, 1.22, 8.20, 4.72, code_size=8.8)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 4.72, "FINANCIAL GOVERNANCE IMPACT", [
        ("-4.26% Error on N=12:", "Evaluating 12-month revenue volatility with `np.std()` understates risk by `$5,636/mo` due to dividing by `12` instead of `11`!"),
        ("Scikit-Learn Note:", "`StandardScaler` uses `ddof=0`, shifting scaled z-scores identically (`sqrt(n/(n-1))`) across train/test—harmless for ML, fatal for t-tests!"),
        ("Lint Rule:", "Require explicit `ddof=1` in all NumPy risk metrics."),
    ], accent=T.RED, body_size=9.5)
    T.add_callout(s, "FINANCE RECONCILIATION SAVE",
                  "Whenever Excel `=STDEV.S()` disagrees with a Python script using `np.std()`, missing `ddof=1` is the #1 culprit 99% of the time!",
                  style="red")
    T.add_footer(s, 38, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 38 | Reconciling Excel STDEV.S vs NumPy np.std",
                "Here is exact proof on our 12-month 2025 portfolio spend: `m25.std()` gives `$132,377.79` while default `np.std(m25)` drops 4.26% to `$126,742.20`! Always remember `STDEV.S` in Excel == `df.std()` in Pandas == `np.std(..., ddof=1)` in NumPy.",
                "Highlight exact -$5,636 monthly difference on n=12 observations.",
                "Which Excel function equals default `np.std(arr)` without `ddof=1`? (`=STDEV.P()` — population standard deviation!)")

    # =========================================================================
    # SLIDE 39: Probability Link — Log Transformation (np.log1p)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 39/50 • DISTRIBUTION ENGINEERING", "Taming +2.515 Spend & +3.617 Txn Skewness with Log Transformation", "BUFFER 39/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "STABILIZING SKEWNESS VIA np.log1p(x) WITHOUT DROPPING VIP DOLLARS",
"""import numpy as np
raw_sp  = cardholders_df["prev_quarter_spend"]
log_sp  = np.log1p(raw_sp)   # log(1 + x) safely handles $0 dormant accounts!

raw_txn = txns_df["txn_amount"]
log_txn = np.log1p(raw_txn)

# Compare Skewness Before vs After Log Compression:
# raw_sp.skew()  -> +2.515   ==>  log_sp.skew()  -> compresses extreme right tail dramatically!
# raw_txn.skew() -> +3.617   ==>  log_txn.skew() -> transforms multiplicative spend to additive!""",
        0.50, 1.22, 7.80, 4.72, code_size=8.8)
    T.add_panel_card(s, 8.50, 1.22, 4.33, 4.72, "MULTIPLICATIVE BANKING REALITY", [
        ("Why Spend Skews Right:", "Spending grows proportionally (`×1.5`, `×3`, `×10` across tiers)—a multiplicative process bounded below by `$0`."),
        ("Why np.log1p() Beats np.log():", "Remember our 4 zero-activity accounts? `np.log(0)` yields `-inf` and crashes OLS! `np.log1p(0) = log(1) = 0.0` cleanly."),
        ("Interpretability Tradeoff:", "Module 4 uses P99 Winsorization (`$13,899`) so dollar coefficients stay intuitive (`+$1` spend → `+$1` revenue) for CFOs!"),
    ], accent=T.NAVY, body_size=9.6)
    T.add_callout(s, "WHEN TO WINSORIZE VS LOG TRANSFORM",
                  "Use P99 Winsorization when CFOs need direct `$` slopes (Module 5 `next_quarter_spend`); use `np.log1p()` when modeling multi-decade skewed balances or wealth.",
                  style="gold")
    T.add_footer(s, 39, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 39 | Log Transforms vs P99 Winsorization",
                "Compare why banks choose between `np.log1p()` compression vs Module 4's P99 Winsorization: `log1p()` shrinks extreme `$30K` tails mathematically while safely returning `0.0` on dormant `$0` balances, whereas P99 capping preserves intuitive dollar scales for CFO spend forecasting.",
                "Spotlight `np.log1p(0) == 0` vs `np.log(0) == -inf`.",
                "What single risk happens if you take `np.log()` of `next_quarter_spend`, train OLS, and forget to invert predictions via `np.expm1()` before reporting to the CFO? (Predicted spend appears as `~8.4` instead of `$4,447`!)")

    # =========================================================================
    # SLIDE 40: Deep-Dive — Pearson r vs Spearman rho vs Kendall tau
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 40/50 • CORRELATION DEPTH CLINIC", "Three Correlation Lenses: Pearson (r) vs. Spearman (rho) vs. Kendall (tau)", "BUFFER 40/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Metric", "What It Computes", "Bounds", "When to Prefer in Apex Analytics"],
        [
            ["Pearson `r`", "Linear covariance scaled by `SD_X · SD_Y`", "`[-1, +1]`", "Default for clean continuous features (`Limit`, `Util%`, `Clean Spend`)."],
            ["Spearman `rho` (`ρ`)", "Pearson applied on rank integers `1..N`", "`[-1, +1]`", "Strong outliers (`10` fliers dragging `+0.97 → +0.77`) or curved monotonic links."],
            ["Kendall `tau-b` (`τ`)", "(Concordant - Discordant pairs) / Total pairs", "`[-1, +1]`", "Heavy rank ties (`late_payments_12m`: 0, 1, 2+; or `CreditHistory` ordinal grades)."],
        ],
        left=0.50, top=1.22, width=12.333, height=3.05, col_widths=[2.00, 3.80, 1.30, 5.233], font_size=9.5
    )
    T.add_code_panel(s, "ALL THREE MEASURES IN ONE SCIPY CALL",
"""from scipy.stats import pearsonr, spearmanr, kendalltau
r_p, _ = pearsonr(df["late_payments_12m"], df["GoodBad"])
r_s, _ = spearmanr(df["late_payments_12m"], df["GoodBad"])
r_k, _ = kendalltau(df["late_payments_12m"], df["GoodBad"])  # Handles heavy 0/1/2 ties cleanly!""",
        0.50, 4.45, 12.333, 1.48, code_size=9.0)
    T.add_callout(s, "ALL THREE STAY INSIDE EXACT [-1, +1] BOUNDS",
                  "Notice that regardless of Pearson, Spearman, or Kendall correlation formulation, the strict mathematical bounds remain `-1.0` to `+1.0`!",
                  style="teal")
    T.add_footer(s, 40, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 40 | Pearson vs Spearman vs Kendall",
                "For strong statistical analysts asking about discrete tie-heavy features like `late_payments_12m` (712 zeros!), introduce Kendall's tau-b alongside Pearson and Spearman. Remind everyone that all three respect the universal `[-1, +1]` bounds.",
                "Connect `late_payments_12m` directly to Module 4's `4.17x` delinquency jump finding.",
                "Does Kendall `tau` equal Pearson `r` numerically? No (`tau` counts concordant vs discordant pair inversions and is typically smaller in magnitude than Spearman), yet both agree in sign and stay bounded in `[-1, +1]`!")

    # =========================================================================
    # SLIDE 41: Boardroom Debate — CFO Mean vs CMO Median Budgeting
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 41/50 • SOCRATIC EXECUTIVE DEBATE", "Boardroom Clash: Finance Demanded Mean ($3,851); Marketing Demanded Median ($2,964)", "DEBATE 41/50", badge_bg=T.RED, badge_fg=T.WHITE)
    stances = [
        ("CFO TEAM: 'USE THE $3,850.91 MEAN!'", [
            ("Argument:", "'We must accrue `1,000 × $3,850.91 = $3,850,911.53` total spend × `1.85% = $71,241.86` interchange pool on the P&L!'"),
            ("Verdict:", "100% RIGHT for aggregate portfolio dollars—ONLY Mean sums identically to total revenue!"),
        ], T.NAVY),
        ("CMO TEAM: 'USE THE $2,963.57 MEDIAN!'", [
            ("Argument:", "'Setting customer spend promos off `$3,851` targets phantom `$30K` outliers instead of the typical `$2,964` cardholder (or `$656` Classic)!'"),
            ("Verdict:", "100% RIGHT for typical cardholder personas—Median ignores extreme skew!"),
        ], T.TEAL),
        ("PRINCIPAL DATA SCIENTIST SYNTHESIS", [
            ("Decision Rule:", "Report BOTH explicitly on every executive card: Total Pool (`N × Mean = $3.85M`), AND Typical Customer (`Med $2,964 | IQR $2,316`)!"),
            ("Why It Solves Both:", "Eliminates `$887K` accounting errors AND prevents over-optimistic Classic marketing quotas."),
        ], T.GOLD),
    ]
    for i, (sh, sitems, acc) in enumerate(stances):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + i * 4.18, 1.25, 3.98, 4.65, sh, sitems, accent=acc, title_color=tc, body_size=9.9)
    T.add_callout(s, "STOP ARGUING MEAN VS. MEDIAN—PAIR THEM BY PURPOSE",
                  "Slide 1 of Module 1 modeled this exact discipline on our KPI cards: Total Spend `$3,850,911.53` (`$3,850.91 avg`) alongside Median `$2,963.57`!",
                  style="navy")
    T.add_footer(s, 41, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 41 | Boardroom Role-Play: CFO vs CMO",
                "Run a 3-minute debate between CFO Finance and CMO Marketing teams. Both sides are right on their own turf—because Total Revenue requires `N × Mean`, while Typical Customer Targeting under right skew requires `Median + IQR`!",
                "Highlight how Module 1 Slide 9 already printed `$3,850.91 avg | $2,963.57 med` cleanly together.",
                "If Classic avg spend ($1,564) drives `$434.7K` total Classic revenue across 278 cards, how much revenue does `278 × Median ($656)` miss? (Over `$252K`—more than half of Classic tier volume comes from the upper tail!)")

    # =========================================================================
    # SLIDE 42: Visual Clinic — Anscombe's Quartet & Summary Blindness
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 42/50 • VISUALIZATION WARNING", "Why Summary Numbers Alone Lie: Anscombe's Quartet Proof", "BUFFER 42/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "FOUR DATASETS — IDENTICAL SUMMARY STATS!", [
        ("Identical Everywhere:", "Mean X = 9.0 | Mean Y = 7.50 | SD X = 3.32 | SD Y = 2.03 | Pearson `r = +0.816` | Same OLS Line (`Y = 3 + 0.5X`)!"),
        ("Dataset I:", "Clean healthy linear trend (OLS & Pearson `r` work cleanly)."),
        ("Dataset II:", "Smooth curved parabola (`r = +0.816` underfits apex curve!)."),
        ("Dataset III & IV:", "Exact line (`r=1.0`) hijacked by ONE outlier—just like our `10` anomalies dragging `+0.97` down to `+0.77`!"),
    ], accent=T.RED, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "MANDATORY APEX BANKING WORKFLOW", [
        ("Rule #1:", "Module 2 Boxplots/Scatters and Module 3 Mean/SD/`r` MUST ALWAYS run together—never summarize without plotting!"),
        ("Real Portfolio Parallel:", "Core `Income vs Spend` runs tightly (`r = +0.81`), while `10` vertical outlier points drag raw portfolio Pearson `r` down to `+0.63`—identical to Anscombe III/IV!"),
        ("Takeaway:", "Summary tables verify exact precision; scatterplots guarantee structural truth."),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "UNBREAKABLE ANALYST HABIT",
                  "Any time a colleague reports `r = +0.77` or `R² = 0.76` without showing the underlying scatter & residual plots, demand the visual first!",
                  style="gold")
    T.add_footer(s, 42, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 42 | Anscombe's Quartet & Plot-First Discipline",
                "Connect Module 2 (Visuals) and Module 3 (Stats) through Francis Anscombe's famous 1973 proof: four radically different scatter patterns share identical Means, Standard Deviations, OLS regression slopes, and Pearson `r = +0.816`!",
                "Point to Dataset III/IV as the exact textbook twin of Apex's 10 spend anomalies.",
                "How would you spot Dataset II (curved parabola) vs Dataset III (single outlier) before fitting Linear Regression? (Scatterplot + Residuals plot!)")

    # =========================================================================
    # SLIDE 43: Risk Clinic — Conditional Correlation Within Good vs Bad
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 43/50 • SEGMENTED CORRELATION CLINIC", "Conditional Signals: How Behavior Diverges Between Good vs. Bad Cohorts", "BUFFER 43/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Metric / Pattern", "Good Accounts (GoodBad=1, n=692)", "Bad Accounts (GoodBad=0, n=308)", "Strategic Risk Modeling Implication"],
        [
            ["Mean Credit Utilization%", "~24.6% (low peak near 20%)", "~59.8% (heavy surge past 75%)", "Strong negative global link `r = -0.559`; top LogReg weight!"],
            ["Portfolio Share & Tiers", "Infinite `93.1%` Good; Sign. `79.6%` Good", "Platinum `41.6%` Bad; Classic `40.3%` Bad", "Tier + Utilization interaction separates liquidity stress from VIP spend."],
            ["0 vs 2+ Late Payments", "`576` Good at 0 late (`80.9%` Good!)", "`86` of `108` (`79.6%` Bad!) at 2+ late", "Non-linear jump (`4.17×`) motivates tree depth splits & one-hot features."],
            ["Income & Limit Link", "Higher income fuels safe high-tier spend", "Even moderate income defaults if util >75%", "Inspires `utilization_income_stress = util / income_k` in Module 4!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[2.25, 2.85, 2.95, 4.283], font_size=9.2
    )
    T.add_callout(s, "SIMPSON'S PARADOX CHECK",
                  "Global correlations can hide subgroup reversals—always stratify correlations and medians separately across `GoodBad` (`0` vs `1`) and `card_tier`!",
                  style="navy")
    T.add_footer(s, 43, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 43 | Conditional Stratification Across Good vs Bad",
                "Show risk analysts why checking global correlation alone misses segment interactions: stratifying across Good (`692`) vs Bad (`308`) reveals both the massive utilization chasm (`~25%` vs `~60%`) and motivates the engineered ratio `utilization_income_stress` we build next in Module 4.",
                "Highlight Row 3 showing 80.9% healthy at 0 lates flipping to 79.6% default at 2+ lates.",
                "Why did global `prev_quarter_spend` correlate positively (`r = +0.20`) with `GoodBad`? (Affluent Infinite & Signature spenders default much less often!)")

    # =========================================================================
    # SLIDE 44: Quantiles, Deciles & P99 Tail Thresholds
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 44/50 • QUANTILE BENCHMARKING", "Deciles & Tail Percentiles: Setting Non-Parametric Triggers (P99 = $13,899)", "BUFFER 44/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "QUANTILE LADDER VIA np.percentile() / pd.Series.quantile()",
"""pcts = [0, 0.10, 0.25, 0.50, 0.75, 0.90, 0.99, 1.0]
q_table = cardholders_df["prev_quarter_spend"].quantile(pcts)
# Exact seed=42 Tail Check:
# P50 (Median) :  $2,963.57  |  P75 (Q3) : ~$3,590+  |  P99 Cap : $13,899.10  |  P100 Max : $30,335.30
# Notice the chasm from P99 ($13,899) -> P100 ($30,335): ONLY the top 1% (= 10 accounts!) jump +$16,436!""",
        0.50, 1.22, 12.333, 2.05, code_size=8.9)
    T.add_styled_table(s,
        ["Percentile", "Spend Cutoff", "Operational & Modeling Role at Visa × Apex"],
        [
            ["P10 / P25 (Q1)", "Low tail (~$450–$650)", "Identifies Dormant / low-velocity Classic accounts for reactivation promos"],
            ["P50 (Median)", "$2,963.57", "Typical portfolio spend center; immune to `$30K` extreme anomalies"],
            ["Global IQR Upper Fence", "$7,763 (`Q3 + 1.5·IQR`)", "TOO LOW — falsely clips healthy Visa Infinite VIPs (`$8,540` avg)!"],
            ["P99 Winsorization Cap", "$13,899.10", "Isolates EXACTLY top 1% (`10` accounts `$20.4K–$30.3K`) cleanly without harming VIPs!"],
        ],
        left=0.50, top=3.45, width=12.333, height=2.48, col_widths=[2.45, 2.35, 7.533], font_size=9.3,
        cell_fills={(3, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (2, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_callout(s, "QUANTILE-TO-ACTION DIRECT LINK",
                  "Plotting percentiles reveals why `$7,763` hurts Infinite VIPs while P99 = `$13,899` hits a crystal-clear cliff right between `$13,899` VIP ceiling and the `10` outliers (`$20.4K–$30.3K`)!",
                  style="gold")
    T.add_footer(s, 44, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 44 | Percentiles & The Exact P99 = $13,899 Bridge",
                "Show mathematically WHY Module 4 picks `P99 = $13,899.10` instead of textbook `Q3 + 1.5 × IQR ($7,763)`: Visa Infinite's healthy median sits at $8,543, so global IQR chops right through Apex's highest-margin customers! P99 sits cleanly above every normal Infinite customer while clipping all 10 extreme outliers.",
                "Contrast Row 3 ($7,763) vs Row 4 ($13,899).",
                "Out of 1,000 cardholders, exactly how many fall strictly above the 99th percentile (`P99`)? (1% of 1,000 = 10 accounts—our exact 10 red boxplot anomalies!)")

    # =========================================================================
    # SLIDE 45: Mathematical Intuition Behind Collinearity (VIF = 14.17)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 45/50 • MULTICOLLINEARITY CLINIC", "Why r = +0.999 Destabilizes Regression Weights (VIF = 14.17 Preview)", "BUFFER 45/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "THE COLLINEAR COEFFICIENT PARADOX", [
        ("Setup:", "`avg_monthly_spend` ≈ `prev_quarter_spend / 3` (`core r = +0.9990`)."),
        ("Math Definition of VIF:", "`VIF = 1 / (1 - R²_j)` where `R²_j` predicts feature `j` from all other inputs (`1 / (1 - 0.929) = 14.17`!)."),
        ("OLS Collapse:", "Infinitely many pairs (`+10·Prev - 27·AvgMo` vs `-100·Prev + 303·AvgMo`) produce IDENTICAL predictions—causing standard errors to blow up `sqrt(14.17) = 3.76×`!"),
    ], accent=T.RED, body_size=9.9)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "THREE GOVERNANCE CURES (MODULES 4 & 5)", [
        ("1. VIF Audit Threshold:", "`VIF > 5` = Moderate warning; `VIF > 10` (`14.17`!) = Serious multicollinearity violation requiring action."),
        ("2. Clean Feature Drop:", "Drop redundant `avg_monthly_spend` → Clean Multiple OLS (`R² = 0.9452`, stable interpretable weights)."),
        ("3. L1 Lasso Penalty (`α=25`):", "Shrinks one redundant twin cleanly toward zero → achieves program-best `R² = 0.9811, RMSE = $447`!"),
    ], accent=T.TEAL, body_size=9.9)
    T.add_callout(s, "MODULE 3 WARNING PAYS OFF IN MODULE 5",
                  "Spotting `r = +0.999` during Descriptive Statistics saves modelers from publishing nonsensical negative dollar weights in CFO Spend Forecasts!",
                  style="navy")
    T.add_footer(s, 45, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 45 | Mathematical Intuition of VIF = 14.17",
                "Give quantitative analysts the exact formula tying Module 3 correlation `r` to Module 5's `VIF = 14.17`: when predictors correlate nearly at `1.0`, `1 - R²` approaches `0`, inflating weight variance wildly. That explains both why `Clean Multiple OLS` drops `avg_monthly_spend` AND why `Lasso (L1)` excels.",
                "Highlight `VIF > 10` danger threshold and preview Module 5's `RMSE = $447` Lasso win.",
                "If a model uses two near-identical features with `r = +0.999`, does TEST prediction accuracy always suffer, or do individual feature WEIGHTS/p-values suffer first? (Weights & interpretability suffer first!)")

    # =========================================================================
    # SLIDE 46: Statistical Governance Under SR 11-7 & PSI Baseline
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 46/50 • MODEL RISK MANAGEMENT (SR 11-7)", "Archiving Descriptive Snapshots as Production Drift Baselines (PSI)", "BUFFER 46/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "WHY REGULATORS DEMAND BASELINE STATS", [
        ("Federal Reserve SR 11-7:", "Banks must store exact training deciles, medians, missingness rates (`0.9%`), and skew snapshots before deploying any credit score."),
        ("Production Silence:", "Upstream card-processor changes never raise Python errors—they silently shift `credit_utilization_pct` median `26.8% → 44%` or inflate `NaNs 0.9% → 12%`!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "MONTHLY MONITORING THRESHOLDS (MOD 7)", [
        ("PSI < 0.10 (Green):", "Population distribution matches our Module 3 training snapshot—safe to keep scoring."),
        ("0.10 <= PSI <= 0.25 (Amber):", "Moderate feature shift (e.g., holiday utilization spike)—trigger deep EDA audit."),
        ("PSI > 0.25 (Red):", "Significant population drift—halt automated credit decisions and trigger full model recalibration!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "END-TO-END PROGRAM ARCH",
                  "The exact descriptive statistics you compute in Module 3 become the reference `Expected %` distribution inside Module 7's monthly PSI monitoring dashboard!",
                  style="gold")
    T.add_footer(s, 46, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 46 | Connecting Module 3 Stats to SR 11-7 PSI",
                "Show risk compliance officers why Module 3 isn't throwaway exploration: saving baseline medians (`26.83%`), deciles, and missing rates creates the regulatory 'Expected' anchor needed for Module 7's Population Stability Index (`PSI < 0.10 / 0.10-0.25 / >0.25`).",
                "Walk the Green / Amber / Red PSI monitoring bands on the right card.",
                "If next quarter's `bureau_snapshot_df` feed jumps from `9 NaNs (0.9%)` to `15% NaNs` due to an API outage, should you still trust automated LogReg approvals without investigation?")

    # =========================================================================
    # SLIDE 47: Edge-Case Code Clinic — Grouped Skewness & Safe Quantiles
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 47/50 • PANDAS STATS CLINIC", "Safe Grouped Skewness & IQR Functions Without FutureWarnings", "BUFFER 47/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "PRODUCTION-CLEAN GROUPED DISPERSION REPORT ACROSS TIERS",
"""def iqr_fn(s):
    return s.quantile(0.75) - s.quantile(0.25)

def cv_pct_fn(s):
    return (s.std(ddof=1) / s.mean()) * 100.0 if s.mean() != 0 else np.nan

tier_report = (
    cardholders_df.groupby("card_tier", observed=True)["prev_quarter_spend"]
    .agg(n="count", mean="mean", median="median", sd=lambda s: s.std(ddof=1),
         iqr=iqr_fn, cv_pct=cv_pct_fn, skew="skew")
    .loc[["Visa Classic", "Visa Platinum", "Visa Signature", "Visa Infinite"]]
)""",
        0.50, 1.22, 8.30, 4.72, code_size=8.6)
    T.add_panel_card(s, 9.00, 1.22, 3.83, 4.72, "THREE PYTHON SAFETY TRICKS", [
        ("1. `s.mean() != 0` Guard:", "Prevents `ZeroDivisionError` inside CV% calculations on dormant cohorts."),
        ("2. `observed=True`:", "Silences Pandas categorical `FutureWarning` when `card_tier` is cast to `category`."),
        ("3. `.loc[ordered_list]`:", "Sorts Classic → Platinum → Signature → Infinite logically instead of alphabetically!"),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "WHY ALPHABETICAL TIER SORTING MISLEADS EXECUTIVES",
                  "Alphabetical sorting places `Classic → Infinite → Platinum → Signature`, scrambling credit hierarchy! Always `.loc[...]` enforce business tier ordering.",
                  style="gold")
    T.add_footer(s, 47, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 47 | Clean Grouped Stats Pattern",
                "Share three clean coding habits when producing summary statistics tables across categorical bank segments: custom named helper functions (`iqr_fn`, `cv_pct_fn` with zero guard), `observed=True`, and `.loc[tier_order]` so Visa Infinite never alphabetically precedes Visa Platinum!",
                "Point to the explicit `.loc[['Visa Classic', ...]]` tier ordering on line 11.",
                "In `.agg(sd=lambda s: s.std(ddof=1), skew='skew')`, how many observations are mathematically required before sample `skew()` is non-NaN? (At least `n >= 3`!)")

    # =========================================================================
    # SLIDE 48: Module 3 Executive Glossary (10 Key Terms)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 48/50 • EXECUTIVE GLOSSARY", "Module 3 Reference Lexicon: 10 Statistical Terms for Banking Teams", "BUFFER 48/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Term", "Crisp Statistical & Banking Definition"],
        [
            ["Arithmetic Mean", "Sum divided by N (`$3,850.91`); sensitive to outliers yet exact for total dollar budgeting (`N × Mean = $3.85M`)."],
            ["Median (P50)", "Exact middle observation (`$2,963.57`); immune to `$30,335` outliers; tracks typical cardholder spend."],
            ["Range (`Max - Min`)", "Simplest, MOST fragile dispersion measure—swells +120.0% (`$13.8K→$30.3K`) from 10 anomalies (Q15)."],
            ["IQR (`Q3 - Q1`)", "Middle 50% spread (`$2,315.75`); moves only +3.5% under outliers—ideal robust companion to Median."],
            ["Bessel's Correction", "Using `n - 1` (`ddof=1`) in sample Variance/SD (`$3,545.12`) vs `np.std()` default `ddof=0`."],
        ],
        left=0.50, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_styled_table(s,
        ["Term", "Crisp Statistical & Banking Definition"],
        [
            ["Coeff. of Variation", "`CV% = (SD / Mean) × 100` — dimensionless relative volatility (`15.4%` Infinite vs `152.6%` Classic)."],
            ["Right / Positive Skew", "Long right tail pulls Mean > Median (`+2.515` Portfolio Spend; `+3.617` Transactions) (Q16)."],
            ["Left / Negative Skew", "Long left tail pulls Mean < Median (e.g., on-time bill payment rates clustering near 95–100%)."],
            ["Pearson `r` Bounds", "Unitless linear strength strictly inside `[-1, +1]` (`Util% vs GoodBad = -0.559`) (Q17)."],
            ["Spearman `rho` & VIF", "Rank correlation (`rho`) resistant to `$30K` fliers; `VIF` measures predictor redundancy (`14.17` at `r=.999`)."],
        ],
        left=6.78, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_callout(s, "VOCABULARY ALIGNMENT CHECK",
                  "Ensure Risk, Finance, and Data Science stakeholders all agree on these exact 10 definitions before starting Module 4.",
                  style="gold")
    T.add_footer(s, 48, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 48 | Module 3 Executive Glossary",
                "Use Slide 48 as a crisp reference card uniting center, spread, Bessel's `ddof=1`, skewness, Pearson bounds, and VIF vocabulary.",
                "Highlight IQR vs Range and Left vs Right Skew pairings.",
                "Quick recall: Which dispersion term swaps into Q15 (`Range`) vs which center pairs with it (`Mean`)?")

    # =========================================================================
    # SLIDE 49: Bonus Lightning Statistical Flashcards A–F
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 49/50 • LIGHTNING FLASHCARDS", "Six 15-Second Intuition Checks (No Calculators, No Laptops!)", "DRILL 49/50", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    cards = [
        ("FLASHCARD A", "Portfolio spend Mean = `$3,851`, Median = `$2,964`.\nPositive/Right skew OR Negative/Left skew?", T.NAVY),
        ("FLASHCARD B", "Classic `Range` drops `$30,255 → $13,754` removing 10 accounts.\nWhich resists more: Range, SD, or IQR?", T.RED),
        ("FLASHCARD C", "Can a sample correlation `r` ever equal `+1.25` or `-1.08`?\nState exact valid interval!", T.TEAL),
        ("FLASHCARD D", "Between `Pandas df['s'].std()` and `NumPy np.std(arr)`, which divides by `N - 1` (`ddof=1`) automatically?", T.NAVY_MID),
        ("FLASHCARD E", "Compare `r_1 = -0.559` vs `r_2 = +0.440`.\nWhich pair exhibits STRONGER linear correlation strength?", T.GOLD),
        ("FLASHCARD F", "Why can't raw `prev_quarter_spend` and `avg_monthly_spend` (`r = +0.999`) sit safely side by side in standard OLS?", T.RED),
    ]
    for i, (fh, fb, acc) in enumerate(cards):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 3) * 4.18, 1.25 + (i // 3) * 2.38, 3.98, 2.20,
                         fh, [fb], accent=acc, title_color=tc, body_size=10.1)
    T.add_callout(s, "SPEED DRILL RULE",
                  "Challenge learners to answer Cards A–F orally within 90 seconds total before displaying Slide 50's Answer Key!",
                  style="navy")
    T.add_footer(s, 49, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 49 | Statistical Flashcard Speed Drills",
                "Run Cards A–F rapidly right before closing Module 3. Pay special attention to Card E (`|-0.559| > |+0.440|`)—learners frequently mistake negative sign for weak magnitude!",
                "Pause for verbal responses on each card.",
                "Watch Card E closely—is `-0.559` stronger or weaker than `+0.440`?")

    # =========================================================================
    # SLIDE 50: Flashcard Answer Key & Launch Gate to Module 4
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 50/50 • FLASHCARD KEY & LAUNCH GATE", "Module 3 Solutions A–F & Ready-to-Advance Gate to Module 4", "DONE 50/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Card", "Exact Verified Answer", "Canonical Visa × Apex Evidence"],
        [
            ["A", "Positive / Right-Skewed (`Mean > Median`)", "`prev_quarter_spend` Skew = `+2.515` (10 outliers pull Mean `+$887` right) (Q16)"],
            ["B", "IQR (`Q3 - Q1`) resists outliers best!", "Range jumps +120.0%, SD +23.1%, while IQR moves only +3.5% (Q15)"],
            ["C", "NO! Strictly `-1` to `+1` (`[-1.0, +1.0]`)", "Cauchy–Schwarz theorem bounds Pearson `r` (and Spearman `rho`) within `[-1, +1]` (Q17)"],
            ["D", "Pandas `df['s'].std()` uses `ddof=1` (`N - 1`) automatically", "NumPy defaults to `ddof=0`—pass `np.std(arr, ddof=1)` to match Pandas & Excel `STDEV.S`"],
            ["E", "`r_1 = -0.559` is STRONGER (`|-0.559| > |+0.440|`)", "Minus sign indicates inverse direction (`Util%`↑ → `GoodBad`↓), NOT weak strength!"],
            ["F", "Severe Multicollinearity (`VIF = 14.17`)", "Redundant linear twins (`avg_monthly` ≈ `prev_spend/3`) destabilize OLS weights → Fixed in Mod 4/5!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.65, 5.20, 6.483], font_size=9.4,
        cell_fills={(r, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for r in range(6)}
    )
    T.add_callout(s, "MODULE 3 COMPLETE — PROCEED TO MODULE 4 (DIAGNOSTIC EDA & FEATURE ENGINEERING)",
                  "All 50 slides (35 Core + 15 Reserve), canonical Master chart + 6 Mod 3 seed=42 plots, Q15–Q17 cert drills, and Q3.1–Q3.5 quiz verified. Next: 04_Diagnostic_EDA_FeatureEng.ipynb!",
                  style="gold")
    T.add_footer(s, 50, 50, FOOTER_TAG)
    T.set_notes(s, "CLOSEOUT 50/50 | Flashcard Key & Module 4 Launch",
                "Confirm 100% alignment across Flashcards A–F (`Right-Skewed`, `IQR most resistant / Range most distorted`, `-1 to +1`, `Pandas ddof=1`, `|-0.559|` stronger magnitude, and `VIF=14.17` collinearity). Launch Module 4 (`04_Diagnostic_EDA_FeatureEng.ipynb`) cleanly!",
                "Confirm learners have Notebook 04 ready before breaking or moving straight into Hour 7.",
                "Ready to cure all 3 audited hazards (`9 NaNs`, `10 Outliers`, `A34 Chi-Square`, and zero-leakage pipelines) inside Module 4?")
