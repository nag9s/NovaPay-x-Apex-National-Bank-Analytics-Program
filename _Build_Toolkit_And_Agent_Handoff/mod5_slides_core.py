from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

CH = "/home/antigravity/work/charts_mod5"
MASTER_IMG9 = "/home/antigravity/work/extracted_master_imgs/mslide09_img4.png"
FOOTER_TAG = "Module 5: Spend Forecasting & Regression"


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
    r.text = "ENTERPRISE DATA ANALYTICS & PREDICTIVE MODELING  •  MODULE 5 OF 7 (HOURS 9–10)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.75), Inches(1.22), Inches(11.9), Inches(1.75))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Supervised Regression:\nCFO Next-Quarter Spend Forecasting & Regularization"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(33); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tb3 = s.shapes.add_textbox(Inches(0.75), Inches(3.05), Inches(11.8), Inches(0.55))
    r3 = tb3.text_frame.paragraphs[0].add_run()
    r3.text = "2-Hour CFO Forecasting Engine  |  05_Spend_Forecasting_Regression.ipynb (80/20 n=200)  |  Q21–Q23"
    r3.font.name = T.FONT_MAIN; r3.font.size = T.Pt(14.5); r3.font.color.rgb = T.RGBColor(0xE2, 0xE8, 0xF0)

    kpis = [
        ("SIMPLE OLS BASELINE", "R² = 0.7643", "RMSE $1,578 | MAPE 24.18%", T.RED),
        ("CLEAN MULTIPLE OLS", "R² = 0.9452", "Adj R² 0.9423 | RMSE $761", T.GOLD),
        ("COLLINEARITY AUDIT", "VIF = 14.17", "avg_monthly_spend trigger", T.GOLD),
        ("LASSO CHAMPION (α=25)", "R² = 0.9811", "RMSE $447 | MAE $358 | 10.81%", T.TEAL),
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

    T.add_callout(s, "CFO MANDATE SOLVED: FORECASTING NEXT_QUARTER_SPEND",
                  "Benchmark Simple OLS → Clean Multiple OLS → Collinear OLS (VIF=14.17) → Ridge/ElasticNet/Lasso (L1, α=25), slashing forecast error 72% ($1,578 → $447)!",
                  style="gold", left=0.75, top=5.88, width=11.82, height=0.86)

    tb_f = s.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(11.8), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = "Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  Module 5 of 7  •  Slide 1 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "00:00–05:00 | Module 5 Cover & CFO Spend Forecasting Launch",
                "Welcome to Day 2 / Hours 9–10 (Module 5: Supervised Regression)! Over the next 2 hours we deliver on the CFO's primary mandate: forecasting `next_quarter_spend` across an 80/20 holdout split (`n=200`). Watch our models evolve from Simple OLS (`R² = 0.7643, RMSE = $1,578`) to Clean Multiple OLS (`0.9452`) to our L1 Lasso Champion (`α=25, R² = 0.9811, RMSE = $447`)!",
                "Have learners load `05_Spend_Forecasting_Regression.ipynb` and run Cell 1.",
                "Remember Module 3 Hazard #3 (`r = +0.999` collinearity)? Notice our 3rd KPI card shows `VIF = 14.17`—ready to see how Lasso solves it cleanly?")

    # =========================================================================
    # SLIDE 2: 2-Hour Pacing Architecture
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • 120-MINUTE RUN OF SHOW", "2-Hour Regression Blueprint: OLS Baseline to Regularized Champion", "CORE 02/35")
    T.add_chevron_flow(s, [
        ("00–30 MIN", "Simple vs.\nMultiple OLS", "0.7643 → 0.9452 R²;\nRMSE $1,578 → $761\non n=200 test", T.NAVY, T.WHITE),
        ("30–60 MIN", "Loss Metrics\n& Adj R²", "MAE vs RMSE vs\nMAPE/WAPE; Adj R²\npenalizes noise (Q21)", T.TEAL, T.WHITE),
        ("60–90 MIN", "VIF Audit &\nRegularization", "VIF 14.17 shock;\nRidge L2 vs Lasso L1\nα=25 -> R² 0.9811", T.GOLD, T.NAVY_DARK),
        ("90–120 MIN", "LINE Audits &\nExam Q21–23", "Residuals, Q-Q plot,\nStatsmodels p-vals,\nCFO P&L Calibration", T.RED, T.WHITE),
    ], top=1.22, height=1.75)
    T.add_styled_table(s,
        ["Block", "Window", "Core Technical Deliverables", "Certification Competency Ties"],
        [
            ["Block 1", "00–30 min", "80/20 split (n=200); Simple OLS (R²=0.7643) vs Clean Multiple OLS (0.9452)", "SSR / Residual minimization (Q22)"],
            ["Block 2", "30–60 min", "Adj R² (0.9423) vs R²; RMSE ($447) vs MAE ($358) vs MAPE (10.81%)/WAPE", "Q21: Adjusted R² penalizes noisy predictors"],
            ["Block 3", "60–90 min", "VIF=14.17 audit; Ridge α=10 (0.9799) vs ElasticNet vs Lasso α=25 (0.9811)", "Q23: L1 Lasso shrinks collinear twins to 0"],
            ["Block 4", "90–120 min", "4-Panel LINE Residual Diagnostics; Statsmodels p-values; Guided Lab", "End-to-end CFO forecast ±1.85% interchange"],
        ],
        left=0.50, top=3.20, width=12.333, height=2.68, col_widths=[1.2, 1.5, 5.5, 4.133], font_size=9.5
    )
    T.add_callout(s, "SINGLE-PARTNER FORECASTING MANDATE",
                  "Remember Module 4: P99 Winsorization ($13,899) and Median Imputation (26.83%) sit directly underneath these R² = 0.9811 spend forecasts!",
                  style="teal")
    T.add_footer(s, 2, 50, FOOTER_TAG)
    T.set_notes(s, "05:00–08:00 | 2-Hour Curriculum Pacing",
                "Here is our 120-minute regression roadmap. Each 30-minute block walks chronologically from basic 1-feature OLS up through Clean Multiple OLS, VIF multicollinearity auditing, Regularization bake-off, and LINE statistical verification.",
                "Highlight how Q21, Q22, and Q23 map onto Blocks 1–3 cleanly.",
                "Why is an 80/20 split (n=800 train / n=200 test) standard here for predicting continuous `next_quarter_spend`, whereas Module 6 classification uses 75/25 stratified split?")

    # =========================================================================
    # SLIDE 3: Canonical Master Overview (mslide09_img4.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • CANONICAL CHAMPION SNAPSHOT", "Master Benchmark: Lasso (L1, α=25) Holdout Fit (R²=0.9811) & Residuals", "CORE 03/35")
    T.add_fitted_picture(s, MASTER_IMG9, 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "MASTER REGRESSION VISUAL (MASTER SLIDE 9)",
                  "Left: Predicted vs Actual Next-Quarter Spend hugs the 45° diagonal tightly (`R²=0.9811, RMSE=$447`). Right: Residuals center tightly around `$0` with zero funnel bias!",
                  style="navy")
    T.add_footer(s, 3, 50, FOOTER_TAG)
    T.set_notes(s, "08:00–12:00 | Master Lasso Actual vs Predicted & Residuals",
                "Project the canonical Master Deck regression graphic (`mslide09_img4.png`): on the left, our n=200 holdout accounts hug the 45-degree Actual=Predicted diagonal from $500 Dormant cards all the way to $15,000+ Visa Infinite VIPs (`R² = 0.9811, RMSE = $447`)! On the right, residual errors sit symmetrically around $0.",
                "Point to both panels explaining what ideal zero-bias regression looks like before we derive how we got here.",
                "Look at the right residual panel: what would a funnel expanding wider at $12K–$15K spend indicate? (Heteroscedasticity — thankfully clean and tightly bounded here!)")

    # =========================================================================
    # SLIDE 4: 5-Part Concept Breakdown — Simple vs Multiple OLS
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • 5-PART CONCEPT BREAKDOWN", "Ordinary Least Squares (OLS): Minimizing Squared Forecast Residuals", "CORE 04/35")
    T.add_five_part_grid(
        s, "SIMPLE VS. MULTIPLE LINEAR REGRESSION (OLS)",
        what_txt=[("Definition:", "Models continuous numeric outcomes via y_hat = b0 + b1*X1 + ... + bp*Xp by minimizing Sum of Squared Residuals sum((y - y_hat)²)."),
                  ("Simple vs Multiple:", "Simple OLS fits one line; Multiple OLS balances spend history, credit capacity, and risk together.")],
        why_txt=[("Banking Need:", "Using spend_capped alone misses unused credit runway and income—leaving 23.6% of next-quarter spend variance unexplained."),
                 ("Executive Slopes:", "Produces clean ceteris-paribus weights ($ lift per +$1K limit) for Finance planning.")],
        how_txt=[("Workflow:", "Hold out 80/20 (n=800 / 200), one-hot encode tiers (drop='first'), prune VIF twins, and fit LinearRegression()."),
                 ("Squared Pull:", "Because OLS squares residuals, uncapped $30K spikes exert massive quadratic leverage unless P99-capped.")],
        when_txt=[("Best Fit:", "Forecasting continuous USD targets (next_quarter_spend, interchange revenue) when direct elasticities matter."),
                  ("Watch Out:", "Never leave near-duplicate columns (r = +0.999) inside OLS—weights flip signs unpredictably.")],
        visa_txt=[("Business Problem:", "CFO wants next_quarter_spend budgets for 200 test accounts without $13,901 surprise single-card errors."),
                  ("Worked Walkthrough:", "Simple OLS stalls at R² = 0.7643 (RMSE $1,578); Clean Multiple OLS adds limit, income & tiers to reach R² = 0.9452 (Adj 0.9423)!"),
                  ("Action & Result:", "Cuts RMSE in half ($1,578 -> $761) and drops worst miss 63% ($13,901 -> $5,180) as baseline before Lasso.")]
    )
    T.add_callout(s, "ORDINARY LEAST SQUARES OBJECTIVE (Q22 ANCHOR)",
                  "OLS does NOT minimize absolute dollar error (`Σ|e|`); it minimizes Sum of Squared Errors (`Σ(y - ŷ)²`)—making it highly sensitive to un-winsorized `$30K` spend outliers!",
                  style="gold")
    T.add_footer(s, 4, 50, FOOTER_TAG)
    T.set_notes(s, "12:00–17:00 | 5-Part Breakdown: OLS Regression Mechanics",
                "Walk learners through Simple OLS (`1` predictor) vs Multiple OLS (`p` predictors). Emphasize WHY Module 4's `P99 = $13,899` Winsorization mattered so much right here: because OLS minimizes SQUARED errors `Σ(y - ŷ)²`, a single uncapped `$30,335` account wields disproportionate leverage (`($30K)^2`) over every regression weight!",
                "Trace the 5-Part Grid tying `0.7643 → 0.9452` directly to adding clean behavioral features.",
                "If Simple OLS fits only `spend_capped`, why is `R² = 0.7643` much lower than Clean core correlation `r = 0.97` (`r² = 0.94`)? (Wait: anomalies / dormant mean reversion + tier caps create nonlinear steps resolved when `credit_limit`, `income`, and `card_tier` enter!)")

    # =========================================================================
    # SLIDE 5: Complete 6-Model Regression Leaderboard (Canonical Master Slide 10)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • COMPLETE BENCHMARK LEADERBOARD", "Six-Model Evaluation Table on 20% Holdout Split (n=200, seed=42)", "CORE 05/35")
    T.add_styled_table(s,
        ["Regression Model (80/20 Split, n=200)", "Test R²", "Adj R²", "RMSE ($)", "MAE ($)", "MAPE (%)", "Max Err ($)"],
        [
            ["1. Simple OLS (spend_capped only)", "0.7643", "0.7631", "$1,578", "$817", "24.18%", "$13,901"],
            ["2. Clean Multiple OLS (no avg_monthly)", "0.9452", "0.9423", "$761", "$534", "15.88%", "$5,180"],
            ["3. Collinear OLS (incl. avg_mo, VIF=14.17)", "0.9807", "0.9796", "$451", "$360", "10.76%", "$1,281"],
            ["4. Ridge Regression (L2, alpha=10, scaled)", "0.9799", "0.9788", "$460", "$360", "10.96%", "$1,524"],
            ["5. Lasso Regression (L1, alpha=25, scaled) ★", "0.9811", "0.9799", "$447", "$358", "10.81%", "$1,178"],
            ["6. ElasticNet (L1+L2, alpha=0.1, l1=0.5)", "0.9765", "0.9751", "$499", "$382", "11.81%", "$2,476"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.45,
        col_widths=[4.45, 1.15, 1.15, 1.35, 1.25, 1.35, 1.633], font_size=9.3,
        cell_fills={(4, c): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for c in range(7)} |
                   {(0, 3): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (0, 6): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (2, 0): (T.RGBColor(0xFE, 0xF9, 0xE7), T.NAVY_DARK, True)}
    )
    T.add_callout(s, "CRITICAL GOVERNANCE READOUT OF THIS LEADERBOARD",
                  "Collinear OLS (`0.9807`) looks great UNTIL you inspect its unstable `VIF=14.17` weights! Lasso (L1, α=25) wins EVERY primary metric (`R² 0.9811, RMSE $447, MAE $358, Max $1,178`) cleanly!",
                  style="teal")
    T.add_footer(s, 5, 50, FOOTER_TAG)
    T.set_notes(s, "17:00–22:00 | Six-Model Canonical Leaderboard (Master Slide 10)",
                "Project this exact canonical 6-model table (`Master Slide 10`). Walk row 1 through row 6 carefully: Simple OLS drops a $13,901 worst-case error; Clean Multiple OLS cuts RMSE in half (`$1,578 -> $761`); Collinear OLS boosts R² to 0.9807 at the hidden price of `VIF = 14.17`; and Lasso (`α=25`, scaled) sweeps R² (`0.9811`), Adj R² (`0.9799`), RMSE (`$447`), MAE (`$358`), and Max Error (`$1,178`) cleanly!",
                "Highlight Row 5 in Teal as our undisputed CFO Forecast Champion.",
                "Pause and ask: why did Row 3 (`Collinear OLS`) jump all the way from `R² 0.9452` up to `0.9807` just by adding `avg_monthly_spend`? Hold onto that mystery for Slide 15!")

    # =========================================================================
    # SLIDE 6: Visual Benchmark Progression
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • ERROR COLLAPSE PROOF", "Visualizing 72% Forecast Error Reduction Across Regression Models", "CORE 06/35")
    T.add_fitted_picture(s, f"{CH}/mod5_model_leaderboard.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "CFO BUDGETING SIGNIFICANCE",
                  "Cutting worst-case single-card miss from `$13,901` (Simple OLS) → `$5,180` (Clean OLS) → `$1,178` (Lasso L1) protects Apex quarterly reserve forecasts against VIP surprise swings.",
                  style="gold")
    T.add_footer(s, 6, 50, FOOTER_TAG)
    T.set_notes(s, "22:00–25:00 | Model Progression Visuals",
                "Show visually how moving up the model ladder compresses errors monotonically: on the left, R² climbs cleanly to 0.9811; on the right, RMSE plunges 72% (`$1,578 -> $447`) and worst single error shrinks >91% (`$13,901 -> $1,178`)!",
                "Point to the dramatic collapse in the red Max Error bars on the right chart.",
                "If a CFO forecasts interchange revenue across 1,000 cards at 1.85%, how much calmer is reserve variance with `$447 RMSE` vs `$1,578`?")

    # =========================================================================
    # SLIDE 7: Simple OLS Deep-Dive (spend_capped Baseline)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • BASELINE BENCHMARK", "Simple OLS (spend_capped Only): Why 1 Feature Leaves $1,578 RMSE", "CORE 07/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "SIMPLE OLS EQUATION & METRICS", [
        ("Formula:", "`next_quarter_spend = β₀ + β₁ · spend_capped`"),
        ("Holdout Performance (`n=200`):", "`R² = 0.7643` | `Adj R² = 0.7631` | `RMSE = $1,578` | `MAE = $817` | `MAPE = 24.18%`."),
        ("Worst Tail Miss:", "`$13,901` single-account forecast miss!"),
    ], accent=T.RED, body_size=10.2)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "WHY 1 FEATURE FAILS ON ANOMALIES & VIPs", [
        ("Cap Distortion on 10 Spikes:", "Once `spend_capped` hits `$13,899`, Simple OLS predicts flat spend (`~$13K`)—missing true credit capacity (`credit_limit`), income, or mean reversion!"),
        ("Missing Capacity Signals:", "A rising Signature spender (`$4K spend, $25K limit, $160K income`) spends VERY differently next quarter than a maxed-out `$4K` Classic spender (`$4.5K limit`)!"),
    ], accent=T.NAVY, body_size=10.1)
    T.add_callout(s, "ALWAYS BENCHMARK A SIMPLE BASELINE FIRST",
                  "Never deploy complex ML before proving you significantly beat Simple 1-feature OLS (`$1,578 RMSE` / `24.18% MAPE`). Clean baseline gaps justify engineering cost!",
                  style="navy")
    T.add_footer(s, 7, 50, FOOTER_TAG)
    T.set_notes(s, "25:00–27:30 | Simple OLS Baseline Analysis",
                "Diagnose WHY Simple OLS (`spend_capped` only) misses by `$13,901` worst-case and `$1,578` RMSE: a trailing spend snapshot alone cannot distinguish an affluent Signature card with $21K of unused credit runway from a tapped-out Platinum card at 90% utilization!",
                "Contrast the red baseline metrics vs credit-capacity drivers.",
                "Which specific attributes from `cardholders_df` instantly separate future spend growth between two accounts who both spent `$4,000` last quarter?")

    # =========================================================================
    # SLIDE 8: Clean Multiple OLS Breakthrough (R² = 0.9452)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • MULTIPLE OLS BREAKTHROUGH", "Clean Multiple OLS: Adding Capacity, Income & History Hits R² = 0.9452", "CORE 08/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "MULTIPLE OLS PERFORMANCE (NO COLLINEAR TWIN)", [
        ("Clean Feature Suite:", "`spend_capped`, `credit_limit`, `annual_income_k`, `util%`, `late_12m`, `cross_border_pct`, `tenure_months`, `card_tier` & `CreditHistory` dummies (`avg_monthly_spend` excluded!)."),
        ("Metrics Jump (`n=200`):", "`R² = 0.9452` (`+0.1809` lift!), `Adj R² = 0.9423`, `RMSE = $761` (-51.8%), `MAE = $534`, `MAPE = 15.88%`, `Max Error = $5,180`."),
    ], accent=T.TEAL, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "CETERIS PARIBUS INTERPRETATION", [
        ("'Holding All Else Constant':", "Multiple OLS isolates the partial dollar effect of `+$1,000 credit_limit` OR `+1 late_payment` holding `spend_capped` and `income` fixed!"),
        ("Zero Collinear Instability:", "Because redundant `avg_monthly_spend` (`VIF=14.17`) stays OUT, every slope carries clear economic sign & trustworthy `p-values`!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "WHY 'CLEAN' MULTIPLE OLS IS CFO GOLD FOR CAUSAL EXPLANATION",
                  "Even though Lasso (`0.9811`) wins pure accuracy, Clean Multiple OLS (`0.9452, Adj R² 0.9423`) delivers clean, un-shrunk ceteris-paribus elasticity slopes cleanly!",
                  style="teal")
    T.add_footer(s, 8, 50, FOOTER_TAG)
    T.set_notes(s, "27:30–30:00 | Clean Multiple OLS (0.9452) Breakthrough",
                "Highlight how Clean Multiple OLS jumps R² from `0.7643` to `0.9452` (`Adj R² = 0.9423`) and slashes RMSE more than in half (`$1,578 -> $761`)—without any VIF collinearity corruption! Explain ceteris paribus ('all else equal'): Finance learns the exact marginal spend lift per dollar of credit limit.",
                "Walk both panels connecting Clean Multiple OLS to clean economic interpretability.",
                "Look at `R² = 0.9452` vs `Adj R² = 0.9423`: why is `Adjusted R²` ALWAYS slightly lower (`-0.0029`) than plain `R²`?")

    # =========================================================================
    # SLIDE 9: 5-Part Concept Breakdown — Regression Loss Metrics
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • 5-PART CONCEPT BREAKDOWN", "Evaluating Regression: MAE vs. RMSE vs. MAPE vs. R² & Adjusted R²", "CORE 09/35")
    T.add_five_part_grid(
        s, "REGRESSION METRIC SUITE (R², ADJ R², RMSE, MAE, MAPE/WAPE)",
        what_txt=[("Definition:", "Error scorecards comparing y_hat vs y: R² & Adj R² (variance captured), MAE & RMSE (dollar error), and MAPE / WAPE (relative % error)."),
                  ("Cauchy-Schwarz Law:", "RMSE >= MAE always holds; a high RMSE/MAE ratio flags extreme single-card misses.")],
        why_txt=[("Banking Need:", "High R² hides a $5,180 tail bust, while unweighted MAPE exaggerates $150 misses on $387 Dormant accounts (38.8%)."),
                 ("Treasury Lens:", "Revenue-weighted WAPE evaluates dollar pool error accurately for quarterly interchange planning.")],
        how_txt=[("Core Formulas:", "MAE = sum|e|/n | RMSE = sqrt(sum(e²)/n) | WAPE = sum|e|/sum(y) | Adj R² = 1 - (1-R²)(n-1)/(n-p-1)."),
                 ("Tail Check:", "Simple OLS RMSE/MAE = 1,578 / 817 = 1.93x (outliers!), whereas Lasso drops to 447 / 358 = 1.25x.")],
        when_txt=[("Best Fit:", "Standard scorecard on every holdout split (n=200) prior to quarterly budget approval."),
                  ("Watch Out:", "Zero-spend test rows crash standard MAPE (division by zero)—pair with WAPE cleanly.")],
        visa_txt=[("Business Problem:", "Treasury demands accuracy both per cardholder AND across total portfolio fee pools before approving Lasso."),
                  ("Worked Walkthrough:", "Scaled Lasso (alpha=25) delivers R² = 0.9811, Adj R² = 0.9799, RMSE = $447, MAE = $358, MAPE = 10.81% (~7.0% WAPE)."),
                  ("Action & Result:", "Proves worst-case miss across 200 holdout cards sits at $1,178—slashing Simple OLS tail bust ($13,901) by 91.5%.")]
    )
    T.add_callout(s, "RMSE >= MAE MATHEMATICAL INEQUALITY",
                  "By Cauchy–Schwarz, `RMSE` is ALWAYS `>= MAE` (`$447 >= $358` in Lasso; `$1,578 vs $817` in Simple OLS!). A huge `RMSE / MAE` gap (`1.93×` in Simple OLS) proves big tail misses exist!",
                  style="gold")
    T.add_footer(s, 9, 50, FOOTER_TAG)
    T.set_notes(s, "30:00–36:00 | Block 2: Regression Evaluation Metrics",
                "Open Block 2 by teaching a sneaky expert trick: compare `RMSE / MAE`! In Simple OLS, RMSE (`$1,578`) is nearly DOUBLE MAE (`$817` — `1.93×`), alerting you immediately to extreme tail misses (`$13,901`). In Lasso (`α=25`), RMSE (`$447`) and MAE (`$358`) converge closely (`1.25×`), proving consistent accuracy across all cardholders!",
                "Point to the `RMSE >= MAE` ratio test inside the callout box.",
                "What exact distribution shape of errors gives `RMSE ≈ 1.25 × MAE`? (A clean symmetric Gaussian bell curve—just like our Lasso residuals!)")

    # =========================================================================
    # SLIDE 10: R² vs. Adjusted R² Trap (Exam Q21)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • GOODNESS-OF-FIT PENALTY (EXAM Q21)", "R² vs. Adjusted R²: Why Adding Random Noise Always Helps Raw R²", "EXAM Q21", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "THE RAW R² TRAP (NEVER USE ALONE IN MULT. REG!)", [
        ("Definition:", "`R² = 1 - (SSR / SST)` ∈ `[0, 1]` = fraction of target variance explained."),
        ("Algebraic Flaw:", "Adding ANY new column—even pure random coin flips or 'Customer Shoe Size'—can ONLY decrease or tie training `SSR`, so raw `R²` NEVER goes down!"),
        ("Consequence:", "Rewarding raw `R²` encourages bloated 50-feature models that memorize noise and overfit holdout `n=200`!"),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "ADJUSTED R² PENALTY MECHANISM (EXAM Q21)", [
        ("Exact Formula:", "`Adj R² = 1 - [ (1 - R²) · (n - 1) / (n - p - 1) ]`"),
        ("Penalty Logic:", "As feature count `p` increases, denominator `(n - p - 1)` shrinks—inflating penalty UNLESS the new variable improves `R²` more than chance!"),
        ("Apex Check:", "Clean OLS (`0.9452 → 0.9423` Adj) & Lasso (`0.9811 → 0.9799` Adj) keep narrow gaps, proving zero bloated junk features!"),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q21)",
                  "Exact exam rule: Which metric explicitly penalizes adding irrelevant features (`p`) to a regression model rather than inflating automatically? Adjusted R²!",
                  style="gold")
    T.add_footer(s, 10, 50, FOOTER_TAG)
    T.set_notes(s, "36:00–44:00 | R² vs Adjusted R² Formula & Q21 Lock",
                "Hammer Q21 home visually: raw `R²` NEVER falls when you throw junk columns (`customer_shoe_size`) into OLS. Only `Adjusted R²` penalizes degrees of freedom (`n - p - 1`), dropping whenever a new column adds less signal than random chance!",
                "Point to `(n - p - 1)` in the denominator of Adjusted R².",
                "If a classmate adds 5 random noise columns to Clean OLS and training `R²` ticks up from `0.9452` to `0.9456`, what happens to `Adjusted R²`? (It DROPS!)")

    # =========================================================================
    # SLIDE 11: RMSE ($447) vs MAE ($358) vs Max Error ($1,178)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • DOLLAR ERROR METRICS", "Choosing Between MAE, RMSE & Max Error for Executive Spend Forecasts", "CORE 11/35")
    T.add_styled_table(s,
        ["Error Metric", "Formula", "Simple OLS", "Lasso ★", "When Finance / Risk Picks This Metric"],
        [
            ["MAE (Mean Abs Error)", "`(1/n) Σ |yᵢ - ŷᵢ|`", "$817", "$358", "Typical average per-card dollar miss (every `$1` miss penalized equally)."],
            ["RMSE (Root Mean Sq)", "`sqrt( (1/n) Σ (yᵢ - ŷᵢ)² )`", "$1,578", "$447", "Severe miss protection—squares `$1,000+` blowups (`4×` worse than `$500`)."],
            ["Max Error (Worst)", "`max(|yᵢ - ŷᵢ|)`", "$13,901", "$1,178", "Audit SLA ceiling—proves NO single VIP cardholder breaks budget expectations!"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.10, col_widths=[2.25, 2.75, 1.15, 1.05, 5.133], font_size=9.3,
        cell_fills={(r, 3): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for r in range(3)}
    )
    T.add_panel_card(s, 0.50, 4.48, 12.333, 1.44, "INTERPRETING LASSO'S '$358 MAE vs $447 RMSE' GAP", [
        ("Translation for CFO:", "On an average cardholder (`$3,851–$5,122` spend), Lasso misses by typically ~$358/quarter, RMSE stays crisp at $447, and NOT ONE card among 200 misses by more than `$1,178`!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "DOLLAR UNITS ADVANTAGE",
                  "Notice MSE sits in awkward squared dollars (`$199,809 $²`). Always take the square root (`RMSE = $447`) before presenting results to banking committees!",
                  style="navy")
    T.add_footer(s, 11, 50, FOOTER_TAG)
    T.set_notes(s, "44:00–52:00 | Comparing MAE, RMSE & Max Error",
                "Remind analysts never to present MSE (`dollars squared!`) in board meetings—always quote `RMSE ($447)` and `MAE ($358)` in plain dollars alongside `Max Error ($1,178)` as a worst-case sanity guarantee.",
                "Highlight how Simple OLS suffered a $13,901 worst-case miss while Lasso capped the worst account out of 200 at $1,178.",
                "Why does a single `$13,901` error blow up `RMSE` (`$1,578`) far more dramatically than `MAE` (`$817`)? (Squaring `$13,901` adds `193 million` before averaging!)")

    # =========================================================================
    # SLIDE 12: MAPE (10.81%) vs WAPE (~7.0%) Revenue Illusion
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • CFO ERROR PERCENTAGE CLINIC", "Why Portfolio WAPE (~7.0%) Tells a Better Revenue Story Than MAPE (10.81%)", "CORE 12/35")
    T.add_fitted_picture(s, f"{CH}/mod5_mape_vs_wape.png", 0.50, 1.22, 8.20, 4.72)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 2.35, "THE SMALL-DENOMINATOR MAPE TRAP", [
        ("Equal Weighting:", "`MAPE` averages `|err| / actual_spend` equally across all 200 accounts!"),
        ("Dormant Distortion:", "Missing a `$387` Dormant account by `$150` counts as `38.8%` MAPE—weighing equal to an Infinite VIP!"),
    ], accent=T.RED, body_size=9.3)
    T.add_panel_card(s, 8.90, 3.72, 3.93, 2.22, "CFO SOLUTION: WAPE", [
        ("Formula:", "`WAPE = Σ|y - ŷ| / Σ y` weights every dollar equally by revenue pool!"),
        ("Apex Reality:", "Lasso's `10.81%` MAPE translates to `~7.0%` WAPE on total CFO revenue!"),
    ], accent=T.TEAL, body_size=9.3)
    T.add_callout(s, "EXACT ZERO-DIVISION WARNING",
                  "If any future test cardholder has `$0.00` spend, standard `MAPE` blows up to `∞`! Always compute `WAPE = np.sum(np.abs(res)) / np.sum(y_test)` alongside `MAPE`!",
                  style="gold")
    T.add_footer(s, 12, 50, FOOTER_TAG)
    T.set_notes(s, "52:00–60:00 | MAPE vs WAPE CFO Forecasting Clinic",
                "Share an insider executive insight before our midpoint break: `MAPE = 10.81%` treats a $150 miss on a $387 dormant customer as a ~39% catastrophic mistake, weighing equally against an $8,500 Visa Infinite VIP! Show the CFO dollar-weighted `WAPE` (~7%), where misses on huge VIP pools are weighted cleanly by dollar volume.",
                "Highlight how the left bars drop from `38.8%` (Dormant) down to `5.3%` (Affluent VIP).",
                "Before our 5-minute break: if one test customer has `actual_spend = $0`, what does `mean_absolute_percentage_error()` output? (An extreme `1e16` epsilon blowup—use WAPE instead!)")

    # =========================================================================
    # SLIDE 13: 5-Part Concept Breakdown — Variance Inflation Factor (VIF)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • 5-PART CONCEPT BREAKDOWN", "Multicollinearity & VIF: Catching Redundant Predictors (VIF = 14.17)", "CORE 13/35")
    T.add_five_part_grid(
        s, "VARIANCE INFLATION FACTOR (VIF = 1 / (1 - R²_j))",
        what_txt=[("Definition:", "Quantifies how tightly predictor X_j can be predicted by all OTHER inputs X via auxiliary R²_j: VIF = 1 / (1 - R²_j)."),
                  ("Thresholds:", "VIF = 1.0 (orthogonal), 1–5 (safe), 5–10 (moderate watch), > 10.0 (severe redundancy alarm).")],
        why_txt=[("Banking Need:", "Collinear twins rarely destroy overall R²—instead they blow up weight variance, flipping coefficients blindly (+$2,150 vs -$1,420)!"),
                 ("Inference Harm:", "Wide standard errors disguise genuine features behind false p > 0.05 readouts.")],
        how_txt=[("Worked Math:", "For avg_monthly_spend (auxiliary R²_j = 0.9294), VIF = 1 / (1 - 0.9294) = 14.17 (> 10 cutoff!)."),
                 ("Code Gotcha:", "Always pass sm.add_constant(X_train) into variance_inflation_factor() or VIF inflates artificially.")],
        when_txt=[("Best Fit:", "Mandatory whenever Module 3 correlations spot |r| > 0.85 between inputs (PrevSpend vs AvgMoSpend)."),
                  ("Watch Out:", "Run VIF across predictors X ONLY—never include target y inside the feature matrix.")],
        visa_txt=[("Business Problem:", "Collinear OLS boasts R² = 0.9807 yet assigns a nonsensical -$1,420 slope to avg_monthly_spend in committee."),
                  ("Worked Walkthrough:", "VIF flags avg_monthly_spend = 14.17 (> 10); Clean OLS drops it cleanly (R² = 0.9452) and Lasso L1 zeros redundant weights."),
                  ("Action & Result:", "Eliminates paradoxical weight flips while elevating final forecast performance to R² = 0.9811 (RMSE $447).")]
    )
    T.add_callout(s, "STATSMODELS GOTCHA: NEVER FORGET add_constant()",
                  "Running `statsmodels` `variance_inflation_factor()` WITHOUT `sm.add_constant(X)` inflates VIF falsely toward infinity! Always prepend the constant column cleanly first.",
                  style="red")
    T.add_footer(s, 13, 50, FOOTER_TAG)
    T.set_notes(s, "60:00–66:00 | Block 3: VIF Multicollinearity Diagnostics",
                "Welcome back for Hour 10! Now we confront Hazard #3 (`r = +0.999`) head-on using Variance Inflation Factor (`VIF`). Remind analysts: VIF checks predictor redundancy ONLY among `X` columns—you never include target `y` inside VIF!",
                "Highlight the statsmodels `sm.add_constant(X)` trap inside the red callout box.",
                "If feature `X_j` has zero correlation (`R²_j = 0`) with all other predictors, what exact numerical value does `VIF = 1 / (1 - 0)` equal? (`1.0`—the theoretical minimum!)")

    # =========================================================================
    # SLIDE 14: Visualizing VIF = 14.17 & Coefficient Instability
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • MULTICOLLINEARITY SHOCK", "VIF = 14.17 Audit & Why Collinear OLS Flips Coefficient Signs", "CORE 14/35")
    T.add_fitted_picture(s, f"{CH}/mod5_vif_and_weights.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.30, "LEFT: VIF AUDIT THRESHOLDS", [
        ("Safe (< 5):", "Tenure (1.05), Late (1.18), XB (1.34), Income (4.12)."),
        ("Watch (5–10):", "Credit Limit (6.20, tied to income)."),
        ("CRITICAL (> 10):", "`avg_monthly_spend` = `14.17`!"),
    ], accent=T.RED, body_size=9.3)
    T.add_panel_card(s, 9.05, 3.68, 3.78, 2.26, "RIGHT: WEIGHT INSTABILITY", [
        ("Collinear OLS:", "Assigns huge `+2,150` to Spend & paradoxical `-1,420` to Avg Monthly!"),
        ("Lasso L1 Cure:", "Zeros `avg_monthly_spend` (`0`) cleanly & stabilizes weight cleanly!"),
    ], accent=T.TEAL, body_size=9.3)
    T.add_callout(s, "BOARDROOM TRUST CHECK",
                  "Try explaining to Apex's CFO why a model assigns a HUGE NEGATIVE weight (`-$1,420`) to `avg_monthly_spend` when forecasting next-quarter spend! Lasso eliminates that embarrassment!",
                  style="red")
    T.add_footer(s, 14, 50, FOOTER_TAG)
    T.set_notes(s, "66:00–73:00 | VIF = 14.17 & Wild Weight Sign Flips",
                "Look at those side-by-side panels: on the left, `avg_monthly_spend` crosses the red VIF = 10 cutoff right at `14.17`. On the right, witness the bizarre consequence inside unregularized Collinear OLS—it gives `spend_capped` a huge positive weight and `avg_monthly_spend` a huge NEGATIVE weight that cancel each other out! Lasso zeros the twin completely!",
                "Point directly at the negative red bar (`-1,420`) on Collinear OLS vs the zeroed teal bar on Lasso.",
                "Why did Collinear OLS (`R² = 0.9807`) predict accurately yet still fail executive governance? (Opposite canceling weights flip wildly under minor data drift!)")

    # =========================================================================
    # SLIDE 15: Upstream Data Hygiene Twist (Why 0.9807 Jumped Over 0.9452)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • CRITICAL THINKING TWIST", "Wait—Why Did Adding avg_monthly_spend Jump R² From 0.9452 to 0.9807?", "CORE 15/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "INVESTIGATING THE P99 CAPPING CLUE", [
        ("Clue from Module 4:", "We capped ONLY `spend_capped` at `$13,899`, leaving `avg_monthly_spend` uncapped or carrying residual continuous velocity across the upper tail!"),
        ("Effect in 80/20 Holdout:", "`avg_monthly_spend` restores linear signal where `spend_capped` hit the flat `$13,899` ceiling (`> $13.9K`), lifting R² from `0.9452` → `0.9807`!"),
    ], accent=T.NAVY, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "WHY REGULARIZATION RESOLVES BOTH SIMULTANEOUSLY", [
        ("Manual Clean Drop:", "Dropping `avg_monthly_spend` fixes VIF cleanly (`Clean OLS`), yet sacrifices `+3.6 pts` R² (`0.9811 → 0.9452`)."),
        ("Penalized Lasso (L1, α=25):", "Keeps access to ALL engineered & monthly signals while suppressing noisy redundant variance—capturing `R² = 0.9811` WITHOUT chaotic weights!"),
        ("Takeaway:", "Always inspect WHICH variance regularization keeps vs zeros!"),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "MASTER DATA SCIENTIST DIAGNOSTIC HABIT",
                  "Whenever adding an allegedly redundant variable spikes R² by +3.5 pts (`0.9452 → 0.9807`), DON'T just shrug—inspect where capping/missingness broke strict redundancy!",
                  style="gold")
    T.add_footer(s, 15, 50, FOOTER_TAG)
    T.set_notes(s, "73:00–77:00 | Explaining the 0.9452 → 0.9807 Signal Twist",
                "Reward sharp analysts who noticed earlier: 'If `avg_monthly_spend` and `spend_capped` are collinear, why did Clean OLS (`no avg_monthly_spend`) get `0.9452` while Collinear OLS & Lasso hit `0.981`?' Because capping `spend_capped` at `$13,899` flattened out true velocity variance above P99 where `avg_monthly_spend` still varied! Lasso keeps optimal signal without overfitting.",
                "Highlight how Lasso balances both competing goals: accuracy (`0.9811`) AND stability.",
                "What upstream check proves whether `avg_monthly_spend` contains slight independent timing info beyond `spend_capped`? (Checking `corr` among `prev_spend >= $13,899`!)")

    # =========================================================================
    # SLIDE 16: 5-Part Concept Breakdown — Ridge (L2) vs Lasso (L1) vs ElasticNet
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • 5-PART CONCEPT BREAKDOWN", "Regularization Bake-Off: Ridge (L2) vs. Lasso (L1) vs. ElasticNet", "EXAM Q23", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_five_part_grid(
        s, "PENALIZED REGRESSION (RIDGE L2 • LASSO L1 • ELASTICNET)",
        what_txt=[("Definition:", "Adds penalty alpha to OLS Squared Error: Ridge adds alpha*sum(b²) (L2), Lasso adds alpha*sum(|b|) (L1), and ElasticNet blends both."),
                  ("Geometry Contrast:", "L2's smooth sphere shrinks weights smoothly; L1's pointed diamond snaps noisy weights to exact 0.0.")],
        why_txt=[("Banking Need:", "Tames multicollinearity (VIF = 14.17) and prevents small-sample spend spikes from bloating forecast error."),
                 ("Sparse Scorecard:", "Zeroing irrelevant features yields lean, auditable drivers without arbitrary noise slopes.")],
        how_txt=[("Pipeline Rule:", "Always chain Pipeline([('sc', StandardScaler()), ('m', Lasso(alpha=25, max_iter=10000))])."),
                 ("Scaling Trap:", "Unscaled penalties crush small-unit behavioral counts 3,000x harder than $40K credit limits!")],
        when_txt=[("Best Fit:", "Pick Ridge when all signals contribute roughly equally; pick Lasso (alpha=25) for embedded feature selection."),
                  ("Watch Out:", "Setting alpha too large underfits every cardholder back toward the flat portfolio average.")],
        visa_txt=[("Business Problem:", "Treasury wants R² > 0.98 precision without Collinear OLS's unstable -$1,420 weight flip."),
                  ("Worked Walkthrough:", "Scaled Lasso (alpha=25) zeros redundant clutter cleanly, beating Ridge (0.9799) & ElasticNet (0.9765) at R² = 0.9811 (Adj 0.9799)!"),
                  ("Action & Result:", "Achieves lowest RMSE ($447), MAE ($358), MAPE (10.81%), and Max Error ($1,178)—named Mod 5 CFO Champion.")]
    )
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q23)",
                  "Exact distinction: Both Ridge & Lasso shrink weights, ONLY Lasso (L1 penalty) drives irrelevant/redundant feature coefficients cleanly to exact `0.0`!",
                  style="gold")
    T.add_footer(s, 16, 50, FOOTER_TAG)
    T.set_notes(s, "77:00–83:00 | 5-Part Breakdown: Ridge vs Lasso vs ElasticNet (Q23)",
                "Drive home the core exam insight for Q23: Ridge (L2, squared penalty) shrinks correlated weights toward zero WITHOUT erasing them; Lasso (L1, absolute penalty) shrinks useless or redundant coefficients cleanly to EXACT zero (`β = 0`), performing automatic embedded feature selection!",
                "Stress why `StandardScaler` MUST precede Ridge/Lasso (`Q20 + Q23` linkage).",
                "What single argument does `ElasticNet(alpha=0.1, l1_ratio=0.5)` tune between pure Ridge (`l1_ratio=0`) and pure Lasso (`l1_ratio=1`)?")

    # =========================================================================
    # SLIDE 17: Geometric Secret — Why L1 Diamond Snaps to Zero vs L2 Circle
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • GEOMETRIC PROOF (EXAM Q23)", "Why Lasso Zeroes Features: Sharp L1 Diamond Corners vs. Round L2 Sphere", "CORE 17/35")
    T.add_fitted_picture(s, f"{CH}/mod5_l1_vs_l2_geometry.png", 0.50, 1.22, 8.20, 4.72)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 2.35, "LASSO L1 DIAMOND (`|w1| + |w2| <= t`)", [
        ("Sharp Axis Corners:", "Elliptical OLS loss contours hit the sharp vertex RIGHT ON THE Y-AXIS (`w1 = 0`)!"),
        ("Result:", "Automatic feature elimination—drops clutter cleanly!"),
    ], accent=T.TEAL, body_size=9.4)
    T.add_panel_card(s, 8.90, 3.72, 3.93, 2.22, "RIDGE L2 BALL (`w1² + w2² <= t`)", [
        ("Smooth Boundary:", "Round circle has NO corners—contours touch tangent inside quadrants (`w1 != 0, w2 != 0`)!"),
        ("Result:", "Retains all features shrunk harmoniously."),
    ], accent=T.NAVY, body_size=9.4)
    T.add_callout(s, "UNFORGETTABLE VISUAL INTUITION",
                  "One glance at Slide 17 explains why Lasso (L1) sets weights to `0.0` while Ridge (L2) shares weight equally across collinear pairs (`0.9799` R²)!",
                  style="teal")
    T.add_footer(s, 17, 50, FOOTER_TAG)
    T.set_notes(s, "83:00–88:00 | L1 Diamond vs L2 Circle Geometry",
                "Show learners why L1 snaps weights to exact zero mathematically without needing calculus proofs: look at the left L1 diamond vs right L2 circle! As OLS loss ellipses expand outward from the unpenalized estimate, they almost always strike the sharp pointed corners of the L1 diamond right on an axis—setting the other coordinate to exact `0`!",
                "Point to the red corner intersection (`w1=0, w2=1`) vs gold tangent point (`0.45, 0.89`).",
                "Which penalty shape (Diamond or Circle) performs embedded feature selection cleanly when 15 out of 50 predictors are pure noise? (L1 Diamond = Lasso!)")

    # =========================================================================
    # SLIDE 18: Scaling Mandate Before Ridge, Lasso & ElasticNet
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • SCALING GOVERNANCE REMINDER", "Why Unscaled $40K Credit Limits Break Ridge (α=10) & Lasso (α=25)", "CORE 18/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "WITHOUT STANDARDSCALER (UNIT BIAS BUG!)", [
        ("Scale Gap:", "`credit_limit` varies in `~$10,000s` (tiny slope `β ≈ +0.15`), while `late_payments_12m` varies by `1 unit` (huge dollar slope `β ≈ -$450`)!"),
        ("What Lasso Sees Unscaled:", "Penalty `α · |β|` punishes `-450` 3,000× MORE HARSHLY than `0.15`—zeroing critical behavioral signals strictly because of measurement units!"),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "WITH STANDARDSCALER PIPELINE (FAIRNESS!)", [
        ("Level Playing Field:", "Every numeric predictor has `Mean = 0, SD = 1` on `X_train`."),
        ("True Signal Selection:", "`β_j` now measures dollar swing per `+1 SD` shift! Penalty `α=25` judges predictors purely on predictive merit—NOT pennies vs dollars vs counts!"),
        ("Code Pattern:", "`Pipeline([('sc', StandardScaler()), ('las', Lasso(alpha=25))])`."),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "CERTIFICATION LINK: Q20 + Q23 TOGETHER",
                  "Unlike unpenalized OLS (where predictions are scale-invariant), Penalized Regressions (Ridge, Lasso, ElasticNet) ALWAYS require `StandardScaler`!",
                  style="red")
    T.add_footer(s, 18, 50, FOOTER_TAG)
    T.set_notes(s, "88:00–91:00 | Why Scaling Is Mandatory for Ridge/Lasso",
                "Connect Module 4's Scaling Matrix directly to Module 5's `Lasso(alpha=25)`: unpenalized OLS predictions stay identical if you convert dollars to cents, but Ridge/Lasso penalties penalize `|β|` directly—so unscaled variables measured in tiny units (like `late_payments_12m`) get crushed unfairly unless `StandardScaler` runs first!",
                "Highlight `-450` vs `0.15` slope scale distortion.",
                "Does unpenalized `LinearRegression()` change its test `R²` if we scale `X` with `StandardScaler`? (No—identical R² & RMSE, though scaling STILL helps condition numbers and interpretability!)")

    # =========================================================================
    # SLIDE 19: Champion Spotlight — Lasso (L1, α=25, Scaled)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • CHAMPION SPOTLIGHT", "Champion Architecture: Lasso (L1, α=25) Achieves R²=0.9811 & $447 RMSE", "CHAMPION", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_kpi_card(s, 0.50, 1.25, 2.35, 1.50, "TEST R²", "0.9811", "#1 across all 6 models", accent=T.TEAL)
    T.add_kpi_card(s, 3.00, 1.25, 2.35, 1.50, "ADJUSTED R²", "0.9799", "Minimal p complexity gap", accent=T.NAVY)
    T.add_kpi_card(s, 5.50, 1.25, 2.35, 1.50, "TEST RMSE", "$447", "-71.7% vs Simple OLS", accent=T.TEAL)
    T.add_kpi_card(s, 8.00, 1.25, 2.35, 1.50, "TEST MAE", "$358", "Tight median/mean miss", accent=T.GOLD)
    T.add_kpi_card(s, 10.50, 1.25, 2.33, 1.50, "WORST MAX ERR", "$1,178", "Down 91.5% vs $13,901!", accent=T.RED)
    T.add_panel_card(s, 0.50, 3.02, 12.333, 2.86, "WHY LASSO (α=25) EARNED DEPLOYMENT OVER ALL 5 CONTENDERS", [
        ("1. Beats Clean & Collinear OLS:", "Achieves higher test `R²` (`0.9811 > 0.9807 > 0.9452`) and lower `Max Error` (`$1,178 < $1,281 < $5,180`) on unseen `n=200` customers."),
        ("2. Beats Ridge (0.9799) & ElasticNet (0.9765):", "Sparse L1 shrinkage removes noisy nuisance features outright instead of dragging small nonzero clutter along (`$447` vs `$460`/`$499`)."),
        ("3. MAPE 10.81% & Full Production Safety:", "Wrapped cleanly inside `Pipeline(SimpleImputer + StandardScaler + OneHot + Lasso(alpha=25))` — zero leakage, fast microsecond scoring!"),
    ], accent=T.NAVY, body_size=10.1)
    T.add_callout(s, "CFO BUDGETING SIGN-OFF",
                  "Approved for Q3/Q4 Portfolio Spend Forecasting & Interchange Reserve Planning (`±$358 MAE` across 1,000 cardholders).",
                  style="gold")
    T.add_footer(s, 19, 50, FOOTER_TAG)
    T.set_notes(s, "91:00–94:00 | Lasso Champion KPI Review",
                "Celebrate every verified metric of our Module 5 Champion: `Lasso(alpha=25, scaled)` sweeping `R² = 0.9811`, `Adj R² = 0.9799`, `RMSE = $447`, `MAE = $358`, `MAPE = 10.81%`, and `Max Error = $1,178`!",
                "Read all 5 gold/teal KPI cards across the top row cleanly.",
                "Notice how shrinking noisy dimensions actually improved OUT-OF-SAMPLE Test R² above unregularized Collinear OLS (`0.9811` vs `0.9807`)—why does adding penalty reduce test error? (Eliminates overfitting variance!)")

    # =========================================================================
    # SLIDE 20: 5-Part Concept Breakdown — LINE Assumptions
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • 5-PART CONCEPT BREAKDOWN", "OLS Assumptions Checklist: The LINE Residual Diagnostic Audit", "CORE 20/35")
    T.add_five_part_grid(
        s, "L.I.N.E. DIAGNOSTIC ASSUMPTIONS (RESIDUAL HEALTH CHECK)",
        what_txt=[("Four Residual Rules:", "Linearity (flat scatter near $0), Independence (zero serial lag), Normality (straight Q-Q plot), Equal Variance (constant band width)."),
                  ("Key Distinction:", "L.I.N.E. tests apply ONLY to residual errors e = (y - y_hat)—NOT raw predictor columns X!")],
        why_txt=[("Banking Need:", "High R² alone hides curved systematic miss (L) or megaphone error spread across wealthy tiers (E)."),
                 ("Reserve Accuracy:", "Violating Equal Variance breaks +/- 1.96*RMSE confidence bands—understating VIP forecast risk.")],
        how_txt=[("4-Panel Plot:", "Inspect (1) Residuals vs Fitted y_hat, (2) Sequence Plot, (3) Normal Q-Q probplot, (4) Error Histogram."),
                 ("Quick Fix:", "Fix curves with nonlinear features, funnel variance with logs/P99 caps; CLT cushions Normality at large n=800.")],
        when_txt=[("Best Fit:", "Mandatory SR 11-7 model-risk sign-off AFTER tuning Lasso and BEFORE publishing reserve confidence intervals."),
                  ("Watch Out:", "Never reject OLS purely because raw income X is skewed—check residuals e instead.")],
        visa_txt=[("Business Problem:", "Model Validation checks whether Lasso's $447 RMSE holds fairly from $500 Dormants up to $15K Infinite cards."),
                  ("Worked Walkthrough:", "Holdout checks (n=200) confirm balanced scatter near $0, flat residual sequence noise, and tight Q-Q diagonal alignment."),
                  ("Action & Result:", "Earns SR 11-7 conceptual soundness approval so Treasury deploys +/- $876 prediction intervals reliably.")]
    )
    T.add_callout(s, "HOW L-I-N-E BREAKS IN REAL BANKING",
                  "Notice `N` (Normality) isn't strictly required for point predictions when `n=800` is large (CLT), whereas `L` (Linearity bias) & `E` (Heteroscedasticity) distort prediction bands directly!",
                  style="navy")
    T.add_footer(s, 20, 50, FOOTER_TAG)
    T.set_notes(s, "94:00–99:00 | Block 4: LINE Residual Diagnostics",
                "Introduce Block 4's formal diagnostic framework: L-I-N-E (`Linearity`, `Independence`, `Normality`, `Equal Variance`). Point out that all four apply to the RESIDUAL errors `e = y - ŷ`—NOT the raw feature `X`!",
                "Clarify this classic myth right now: do predictors `X` need to follow a normal distribution for OLS? (NO! Only residuals `e` are checked for Normality when computing small-sample inference!)",
                "Quick myth-buster: must `X` (`annual_income_k` or `credit_limit`) be Normally distributed for OLS to work? (False—LINE applies to residuals!)")

    # =========================================================================
    # SLIDE 21: Full 4-Panel LINE Residual Diagnostics
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • VISUAL RESIDUAL VERIFICATION", "4-Panel LINE Audit on Holdout Split (n=200): Clean Symmetry Near $0", "CORE 21/35")
    T.add_fitted_picture(s, f"{CH}/mod5_line_diagnostics.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.30, "L & E: RESIDUALS VS FITTED", [
        ("Zero Curve:", "Scatter sits evenly above & below red `$0` line from `$1K` to `$15K`."),
        ("Equal Spread:", "No widening megaphone funnel across affluent tiers!"),
    ], accent=T.TEAL, body_size=9.3)
    T.add_panel_card(s, 9.05, 3.68, 3.78, 2.26, "I & N: INDEPENDENCE & Q-Q", [
        ("Independence:", "Flat random white noise across holdout IDs `0–199`."),
        ("Normal Q-Q:", "Ordered quantiles trace the red diagonal cleanly!"),
    ], accent=T.NAVY, body_size=9.3)
    T.add_callout(s, "SR 11-7 VALIDATION PASS",
                  "All four residual diagnostics confirm our Lasso spend model captures systematic linearity cleanly—only pure idiosyncratic quarterly noise (`±$447`) remains!",
                  style="teal")
    T.add_footer(s, 21, 50, FOOTER_TAG)
    T.set_notes(s, "99:00–103:00 | Inspecting the 4-Panel LINE Plots",
                "Walk clockwise through all 4 LINE diagnostic plots generated on our holdout split: Top-left shows random balanced scatter around $0; Top-right confirms zero sequential drift; Bottom-left Q-Q points track the theoretical diagonal tightly; Bottom-right reveals a clean bell curve centered at $0!",
                "Contrast bottom-left Q-Q plot against what S-shaped heavy tails look like.",
                "If Top-left (`Residuals vs Fitted`) curved strongly U-shaped like a parabola, which fix would restore Linearity? (Adding polynomial / quadratic terms or interaction features!)")

    # =========================================================================
    # SLIDE 22: Interpreting Statsmodels OLS Summary & p-Values
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • STATISTICAL INFERENCE", "Decoding Statsmodels OLS Summary: p-Values, t-Stats & Confidence Bands", "CORE 22/35")
    T.add_code_panel(s, "CELL 5 STATSMODELS OLS INFERENCE PATTERN (WHY SKLEARN HAS NO P-VALUES)",
"""import statsmodels.api as sm
X_sm = sm.add_constant(X_train[clean_features])
ols_report = sm.OLS(y_train, X_sm).fit()
print(ols_report.summary())  # Outputs R2, Adj R2, F-stat, coef, std err, t, P>|t|, [0.025, 0.975]

# Decision Rule on Clean OLS Drivers:
# prev_quarter_spend / spend_capped : p < 0.0001  (Highly Significant Core Driver!)
# credit_limit                      : p < 0.0001  (Capacity Lift!)
# annual_income_k                   : p < 0.001   (Spending Power!)
# tenure_months                     : inspect p > 0.05 -> candidate pruned cleanly by Lasso alpha=25!""",
        0.50, 1.22, 8.25, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.95, 1.22, 3.88, 4.72, "HOW TO READ ANY OLS REPORT", [
        ("1. Omnibus F-test Prob:", "Tests if model beats a flat Mean baseline (`Prob(F) << 0.001`)."),
        ("2. Feature p-value (`P>|t|`):", "If `p < 0.05`, reject `β_j = 0`—true signal! Beware: high VIF inflates Std Error and makes real drivers look falsely insignificant (`p > 0.05`)!"),
        ("3. 95% Conf Interval:", "If `[0.025, 0.975]` excludes `0.0`, effect direction is statistically locked!"),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "SKLEARN VS STATSMODELS COMPLEMENTARITY",
                  "Use `Statsmodels` (`sm.OLS`) for Clean explanatory inference (`p-values`, `VIF`, confidence intervals); use `Scikit-Learn` (`Pipeline + Lasso`) for scalable holdout accuracy!",
                  style="gold")
    T.add_footer(s, 22, 50, FOOTER_TAG)
    T.set_notes(s, "103:00–106:00 | Reading Statsmodels OLS Inference Tables",
                "Highlight why enterprise modelers pair `statsmodels` alongside `scikit-learn`: `sklearn.LinearRegression` focuses purely on fast prediction and never outputs `p-values` or `95% CI`, whereas `sm.OLS` exposes exact coefficient uncertainty—AND remind everyone why VIF=14.17 inflates Std Error and hides true p-values unless you inspect Clean OLS!",
                "Point to `[0.025, 0.975]` confidence interval check on line 4.",
                "If feature `X_j` has a `95% Confidence Interval` of `[-$12.40, +$18.90]`, is it statistically significant at `α=0.05`? (No—interval spans 0!)")

    # =========================================================================
    # SLIDE 23: Notebook 05 Production Code Blueprint
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • PRODUCTION CODE WALKTHROUGH", "Complete Notebook 05 Pipeline: Clean OLS, VIF Audit & Lasso (α=25)", "CORE 23/35")
    T.add_code_panel(s, "CANONICAL NOTEBOOK 05 BENCHMARK WORKFLOW (80/20 SPLIT)",
"""from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LinearRegression, Ridge, Lasso, ElasticNet
from sklearn.metrics import r2_score, root_mean_squared_error, mean_absolute_error, max_error

models = {
    "Clean Multiple OLS": Pipeline([("sc", StandardScaler()), ("m", LinearRegression())]),
    "Ridge (L2, a=10)":   Pipeline([("sc", StandardScaler()), ("m", Ridge(alpha=10))]),
    "Lasso (L1, a=25)":   Pipeline([("sc", StandardScaler()), ("m", Lasso(alpha=25, max_iter=10000))]),
    "ElasticNet":         Pipeline([("sc", StandardScaler()), ("m", ElasticNet(alpha=0.1, l1_ratio=0.5))]),
}
for name, pipe in models.items():
    pipe.fit(X_tr_dict[name], y_train)
    pred = pipe.predict(X_te_dict[name])
    # Evaluate: R2, Adj R2 = 1-(1-R2)*(n-1)/(n-p-1), RMSE, MAE, MAPE, Max Error""",
        0.50, 1.22, 12.333, 4.65, code_size=8.8)
    T.add_callout(s, "CONVERGENCE HYGIENE (`max_iter=10000`)",
                  "Always raise `max_iter=10000` inside Coordinate-Descent `Lasso()` / `ElasticNet()` when collinear twins (`VIF = 14.17`) exist so solver convergence finishes cleanly without warnings!",
                  style="teal")
    T.add_footer(s, 23, 50, FOOTER_TAG)
    T.set_notes(s, "106:00–108:00 | Notebook 05 Pipeline Blueprint",
                "Walk smoothly through the 4-model dictionary loop mirroring Notebook 05 Cell 7. Notice `max_iter=10000` on Lasso/ElasticNet—default 1,000 iterations can emit `ConvergenceWarning` around strongly correlated pairs.",
                "Point to how every model shares the identical `y_train` / `y_test (n=200)` split for apples-to-apples leaderboard accuracy.",
                "Why did we pass `StandardScaler()` inside EVERY Pipeline even before `LinearRegression`? (Unified code pattern + essential for Ridge, Lasso, and ElasticNet!)")

    # =========================================================================
    # SLIDE 24: Module 5 Practice Lab Prompt
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • HANDS-ON REGRESSION LAB", "7-Minute Regression Challenge: Verify OLS, VIF & L1 Feature Selection", "LAB 24/35", badge_bg=T.TEAL, badge_fg=T.WHITE)
    labs = [
        ("TASK 1 • ADJ R² CALCULATION", "Compute `Adjusted R²` manually for Clean OLS (`R²=0.9452`, `n=200`, `p=10` features) and confirm exact match to `0.9423`.", T.NAVY),
        ("TASK 2 • VIF COLLINEARITY CHECK", "Verify why removing `avg_monthly_spend` collapses every remaining predictor's `VIF` below `10.0` (eliminating `VIF=14.17`).", T.RED),
        ("TASK 3 • LASSO ZEROED WEIGHTS", "Extract `pipe_lasso.named_steps['m'].coef_` from `Lasso(alpha=25)` and count how many predictors shrink to exact `0.00`!", T.TEAL),
        ("TASK 4 • WORST-CASE ERROR CHECK", "Compare Simple OLS `max_error` (`$13,901`) vs Lasso (`$1,178`) on `y_test`—identify which card tier caused Simple OLS's worst miss.", T.GOLD),
    ]
    for i, (lh, lb, acc) in enumerate(labs):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 2) * 6.26, 1.22 + (i // 2) * 2.44, 6.06, 2.26, lh, [lb], accent=acc, title_color=tc, body_size=10.1)
    T.add_callout(s, "INSTRUCTOR TIMER: 7 MINUTES (DEBIEF ON SLIDE 25)",
                  "Ensure every team verifies Task 1 (`Adj R² = 0.9423`) and inspects Lasso's zeroed coefficients in Task 3.",
                  style="gold")
    T.add_footer(s, 24, 50, FOOTER_TAG)
    T.set_notes(s, "LAB SLIDE 24 | Hands-On Regression Audit Sprint",
                "Give learners 5–7 minutes to verify these 4 concrete computations directly inside Notebook 05 before advancing to Slide 25 verified answers.",
                "Walk around checking `Adj R²` formula signs `(n - 1) / (n - p - 1)`.",
                "In Task 1, plug `R² = 0.9452`, `n = 200`, `p = 10` into `1 - (1 - R²)*(n - 1)/(n - p - 1)` mentally—does `(1 - 0.9452) * 199 / 189` equal `0.0577 → Adj R² = 0.9423`?")

    # =========================================================================
    # SLIDE 25: Guided Lab Reference Outputs
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • VERIFIED LAB OUTPUTS", "Module 5 Lab Solutions: Reconciled seed=42 Verification Summary", "CORE 25/35")
    T.add_styled_table(s,
        ["Lab Task", "Exact Code / Formula Check", "Verified Canonical Output (n=200 Holdout)"],
        [
            ["1. Adj R² Formula", "`1 - (1 - 0.9452)*(200 - 1)/(200 - 10 - 1)`", "`0.9423` exact match (`0.0029` complexity adjustment vs `0.9452` R²)"],
            ["2. VIF Drop Verification", "Drop `avg_monthly_spend` (`VIF=14.17`)", "Max remaining VIF plunges well below `10.0` (`Clean Multiple OLS` stable!)"],
            ["3. Lasso L1 Zeroing", "`Lasso(alpha=25, scaled).coef_`", "Drives zero-signal/noisy features strictly to `$0.00` while saving `RMSE=$447`!"],
            ["4. Worst-Case Collapse", "`max_error(y_test, pred)` Simple vs Lasso", "Plunges `-91.5%`: from `$13,901` (Simple OLS) down to `$1,178` (Lasso L1)!"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.10, col_widths=[2.15, 4.35, 5.833], font_size=9.3,
        cell_fills={(0, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (3, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_kpi_card(s, 0.50, 4.48, 3.00, 1.48, "CLEAN ADJ R²", "0.9423", "Verified exact match (p=10)", accent=T.NAVY)
    T.add_kpi_card(s, 3.61, 4.48, 3.00, 1.48, "LASSO RMSE", "$447", "MAE $358 | MAPE 10.81%", accent=T.TEAL)
    T.add_kpi_card(s, 6.72, 4.48, 3.00, 1.48, "VIF PEAK ALARM", "14.17", "avg_monthly_spend resolved", accent=T.RED, val_color=T.RED)
    T.add_kpi_card(s, 9.83, 4.48, 3.00, 1.48, "MAX MISS DROP", "-91.5%", "$13,901 → $1,178 ceiling", accent=T.GOLD)
    T.add_callout(s, "LAB SIGN-OFF VERIFIED",
                  "All four mathematical checks reconcile 100% cleanly across manual algebra and `scikit-learn` output.",
                  style="teal")
    T.add_footer(s, 25, 50, FOOTER_TAG)
    T.set_notes(s, "LAB SOLUTIONS 25 | Verified Notebook 05 Results",
                "Confirm every metric cleanly across the room: `0.9423` Adjusted R², resolved `14.17` VIF, sparse Lasso zeroing, and `-91.5%` worst-error collapse (`$13,901 -> $1,178`).",
                "Highlight the 4 KPI verification cards.",
                "All clear on Adjusted R² math before we audit Regression pitfalls and Certification Q21–Q23?")

    # =========================================================================
    # SLIDE 26: Top 6 Production Regression Pitfalls
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • DEFENSIVE MODELING", "Six Regression Mistakes That Break Enterprise Spend Forecasts", "CORE 26/35")
    T.add_styled_table(s,
        ["#", "Regression Pitfall", "Concrete Forecast Failure", "Exact Prevention Standard"],
        [
            ["1", "Judging Feature Count by Raw R²", "Adding irrelevant variables always raises raw `R²` (`Q21` trap).", "Optimize Holdout RMSE & Adjusted R² (`0.9799`)!"],
            ["2", "Unscaled Ridge / Lasso / ElasticNet", "`α` crushes small-scale predictors (`late_12m`) unfairly vs `$40K` limit.", "ALWAYS fit `StandardScaler` inside Pipeline BEFORE L1/L2!"],
            ["3", "Ignoring `VIF > 10` (`14.17`)", "Collinear twins yield inverted negative weights (`-$1,420`) on drivers!", "Run VIF audit + drop twin OR deploy `Lasso(alpha=25)`!"],
            ["4", "Reporting Train R² as Accuracy", "Bloated OLS memorizes noise; fails on unseen Q3 cardholders.", "Strictly score `n=200` (20%) unseen Test Holdout!"],
            ["5", "Using Raw MAPE on `$0` Accounts", "Dividing by `actual = $0` blows up MAPE toward infinity.", "Report `WAPE = Σ|err|/Σy` (~7.0%) beside MAPE (`10.81%`)."],
            ["6", "Skipping LINE Residual Plots", "Curved bias or megaphone variance breaks CI/prediction intervals.", "Inspect 4-panel LINE + Q-Q plots before CFO sign-off."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.45, 2.95, 4.45, 4.483], font_size=9.2,
        cell_fills={(r, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True) for r in range(6)}
    )
    T.add_callout(s, "PRE-DEPLOYMENT SIGN-OFF",
                  "Every regression scorecard submitted to Apex Treasury & Finance passes all 6 checks above.",
                  style="red")
    T.add_footer(s, 26, 50, FOOTER_TAG)
    T.set_notes(s, "PITFALLS 26 | Six Regression Production Pitfalls",
                "Walk rapidly down all 6 pitfalls connecting directly to Q21–Q23 and real finance governance.",
                "Spotlight Pitfall #2 (`Unscaled Lasso`), Pitfall #3 (`VIF > 10` inverted weights), and Pitfall #5 (`MAPE on $0`).",
                "If a model uses `Lasso(alpha=25)` without `StandardScaler`, which variables keep large coefficients purely by accident of units? (Those measured in HUGE units like `credit_limit` or `spend`, which have tiny raw slopes!)")

    # =========================================================================
    # SLIDE 27: Certification Checkpoint Q21 (R² vs Adjusted R²)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q21", "Exam Checkpoint Q21: Which Metric Penalizes Adding Irrelevant Features?", "EXAM Q21", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #21):", "In Multiple Linear Regression, why do analysts check Adjusted R² alongside standard R² when adding candidate predictors?"),
        ("Correct Answer:", "Adjusted R² explicitly penalizes adding unnecessary/noisy variables (`p`) that don't improve fit beyond random chance—whereas standard R² NEVER decreases!"),
    ], accent=T.GOLD, title_color=T.RGBColor(0x9A, 0x6B, 0x00), body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "APEX BENCHMARK VERIFICATION (seed=42)", [
        ("Simple OLS (`p=1`):", "`R² = 0.7643` | `Adj R² = 0.7631` (`-0.0012` diff)."),
        ("Clean Multiple OLS (`p=10`):", "`R² = 0.9452` | `Adj R² = 0.9423` (`-0.0029` diff)."),
        ("Lasso Champion (`α=25`):", "`R² = 0.9811` | `Adj R² = 0.9799` (Top parsimonious fit!)."),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "EXAM MEMORY HOOK (Q21)",
                  "`R²` = Blindly goes up (`1 - SSR/SST`); `Adjusted R²` = Enforces `(n - 1) / (n - p - 1)` Complexity Tax!",
                  style="gold")
    T.add_footer(s, 27, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q21 SLIDE 27 | Adjusted R² Complexity Penalty",
                "Lock in Certification Question 21 cleanly: Adjusted R² penalizes feature count `p` whenever a new variable adds less explanatory power than noise.",
                "Highlight both Clean OLS (`0.9452 -> 0.9423`) and Lasso (`0.9811 -> 0.9799`).",
                "Can Adjusted R² ever be HIGHER than standard R²? (Never when `p >= 1` and `R² < 1`! Wait: Adjusted R² can even go NEGATIVE on terrible garbage models where `R² ≈ 0` and `p` is large!)")

    # =========================================================================
    # SLIDE 28: Certification Checkpoint Q22 (OLS Optimization & Error Metrics)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q22", "Exam Checkpoint Q22: What OLS Minimizes & Primary Error Metrics (RMSE/R²)", "EXAM Q22", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #22):", "What mathematical objective does Ordinary Least Squares (OLS) minimize, and which primary metrics evaluate continuous spend regression?"),
        ("Correct Answer:", "OLS minimizes the Sum of Squared Residuals `SSR = Σ(yᵢ - ŷᵢ)²` (MSE); evaluated via R² / Adjusted R² (`0..1` fit) and RMSE / MAE / MAPE (`$ / %` error)!"),
    ], accent=T.NAVY, body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "APEX BANK NUMERICAL CHECK", [
        ("Metric Hierarchy on Lasso:", "`R² = 0.9811` (explains 98.11% spend variance), `RMSE = $447` (penalizes big misses), `MAE = $358` (typical error), `MAPE = 10.81%`."),
        ("Why Root MSE (`RMSE`):", "Converts squared dollars (`$^2`) back to executive spend dollars (`$447`)."),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "REGRESSION VS CLASSIFICATION DISTINCTION",
                  "Continuous target (`next_quarter_spend` dollars) → Regression (`R², RMSE, MAE`). Binary target (`GoodBad` 0/1) → Classification in Mod 6 (`ROC-AUC, Recall, Precision`)!",
                  style="navy")
    T.add_footer(s, 28, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q22 SLIDE 28 | OLS Objective & Evaluation Metrics",
                "Lock in Certification Question 22 cleanly: OLS minimizes Sum of Squared Residuals (`SSR` / `MSE`), and regression performance is judged by `R² / Adj R²` alongside dollar errors `RMSE` (`$447`) and `MAE` (`$358`). NEVER apply classification Accuracy or ROC-AUC to continuous dollar predictions!",
                "Contrast Regression metrics (`R², RMSE, MAE`) against upcoming Classification metrics (`ROC-AUC, Recall`).",
                "If a model predicts `$4,500` when actual spend is `$4,000`, what is the squared error `(y - ŷ)²` vs absolute error `|y - ŷ|`? (`$250,000` vs `$500`!)")

    # =========================================================================
    # SLIDE 29: Certification Checkpoint Q23 (Lasso L1 vs Ridge L2)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q23", "Exam Checkpoint Q23: How Lasso (L1) Differs From Ridge (L2) Regularization", "EXAM Q23", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #23):", "Between Ridge (L2) and Lasso (L1) regularization, which penalty performs feature selection by shrinking coefficients to exact ZERO?"),
        ("Correct Answer:", "Lasso Regression (L1 penalty `α·Σ|βⱼ|`)! Sharp L1 diamond vertices snap weak or redundant features to exact `0.0`, while Ridge (L2 `α·Σβⱼ²`) shrinks weights close to zero without setting them to exact zero."),
    ], accent=T.RED, body_size=10.2)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "APEX BENCHMARK VERIFICATION (VIF = 14.17)", [
        ("Ridge (`α=10, scaled`):", "`R² = 0.9799, RMSE = $460` — keeps redundant `avg_monthly_spend` & `prev_spend` blended cleanly (~half weight each)."),
        ("Lasso (`α=25, scaled`) ★:", "`R² = 0.9811, RMSE = $447, Max = $1,178` — eliminates noisy redundancy outright for #1 performance!"),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "3-WORD EXAM MNEMONIC",
                  "L1 Lasso = Zeroes!  |  L2 Ridge = Smooth Shrink!  |  ElasticNet = Blend (`l1_ratio`)!",
                  style="gold")
    T.add_footer(s, 29, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q23 SLIDE 29 | L1 Lasso Sparsity vs L2 Ridge",
                "Lock in Certification Question 23 cleanly: L1 = Lasso = exact Zero feature selection! L2 = Ridge = smooth shrinkage retaining every predictor!",
                "Repeat the 3-word mnemonic out loud cleanly.",
                "With Module 5's Q21–Q23 mastered, what share of the 29-Question Certification Bank is now complete? (`23 / 29 = 79.3%`!)")

    # =========================================================================
    # SLIDE 30: Phase 5 Mastery Check (Q5.1–Q5.5)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • MASTERY SYNTHESIS QUIZ", "Five-Point Regression Mastery Verification (Q5.1–Q5.5)", "CORE 30/35")
    T.add_styled_table(s,
        ["Item", "Regression & CFO Forecasting Question", "Verified Canonical Solution"],
        [
            ["Q5.1", "Which model swept Top R² (`0.9811`), RMSE (`$447`), MAE (`$358`), Max (`$1,178`)?", "Lasso Regression (L1, alpha=25, scaled) (`Adj R² = 0.9799, MAPE = 10.81%`)."],
            ["Q5.2", "Why does Adjusted R² drop (`0.9452 → 0.9423`) when adding noise?", "Explicit `(n-1)/(n-p-1)` penalty punishes bloated `p` that fails to justify fit gain (`Q21`)."],
            ["Q5.3", "Which variable triggered the `VIF = 14.17` (>10) multicollinearity alarm?", "`avg_monthly_spend` (`r = +0.999` collinear twin of `prev_quarter_spend`)."],
            ["Q5.4", "Why does Lasso require `StandardScaler` while OLS predictions don't?", "L1/L2 penalties sum `|β|` directly—unscaled dollars vs counts distort penalties wildly."],
            ["Q5.5", "What do the 4 LINE residual checks verify on our n=200 holdout?", "Linearity (`$0` center), Independence (no trend), Normality (`Q-Q`), Equal Variance (`no funnel`)."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.75, 5.05, 6.533], font_size=9.1
    )
    T.add_callout(s, "23 / 29 CERTIFICATION COMPETENCIES LOCKED IN (79%)",
                  "Only Module 6 Classification (`Q24–Q27`) and Module 7 Clustering (`Q28–Q29`) remain before sitting for the Final Certification!",
                  style="teal")
    T.add_footer(s, 30, 50, FOOTER_TAG)
    T.set_notes(s, "MASTERY QUIZ 30 | Full 5-Question Module 5 Review",
                "Walk crisply through Q5.1–Q5.5 verifying full recall of the champion numbers, Adjusted R², VIF=14.17, mandatory scaling, and LINE checks.",
                "Highlight reaching 23/29 (79%) of final exam mastery!",
                "Ready to translate Lasso's `$447` spend predictions straight into CFO interchange revenue pools?")

    # =========================================================================
    # SLIDE 31: Model Selection Playbook — Simple vs Clean OLS vs Lasso
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • ARCHITECTURAL DECISION MATRIX", "Selecting the Right Regression Model by Executive Use Case", "CORE 31/35")
    T.add_styled_table(s,
        ["Executive Scenario", "Recommended Model", "Why This Model Fits Best"],
        [
            ["Quick sanity benchmark ('Does last Qtr spend predict next?')", "Simple OLS (`R² = 0.7643`)", "Zero complexity; sets clear `$1,578` RMSE baseline to beat."],
            ["Econometric policy elasticity ('Value of +$1K credit limit?')", "Clean Multiple OLS (`0.9452`)", "No VIF twins (`avg_mo` excluded); clean `p-values` & 95% CIs!"],
            ["Production quarterly CFO spend forecast & budgets ★", "Lasso L1 (`α=25, R²=0.9811`)", "Highest holdout R², lowest RMSE (`$447`), tightest Max Miss (`$1,178`)!"],
            ["All features known equally vital without sparsity", "Ridge L2 (`α=10, R²=0.9799`)", "Smoothly stabilizes correlated coefficients without dropping variables."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[4.15, 3.05, 5.133], font_size=9.5,
        cell_fills={(2, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_callout(s, "NO 'ONE-SIZE-FITS-ALL' MODEL RULE",
                  "Notice how `Clean OLS` owns statistical inference while `Lasso (α=25)` owns production forecast precision—mature analytics teams know BOTH roles!",
                  style="gold")
    T.add_footer(s, 31, 50, FOOTER_TAG)
    T.set_notes(s, "PLAYBOOK 31 | Choosing Between OLS, Ridge & Lasso",
                "Compare when Clean Multiple OLS beats Lasso (econometric causal inference needing pure un-shrunk `p-values`) vs when Lasso wins (production budget forecasting accuracy at `$447 RMSE`).",
                "Spotlight Row 2 vs Row 3 cleanly.",
                "Remember: why don't Lasso (`α=25`) coefficients come with standard `statsmodels p-values`? (Penalized shrinkage introduces deliberate finite-sample bias, invalidating classical unpenalized t-test formulas!)")

    # =========================================================================
    # SLIDE 32: CFO Mandate Solved — Quarterly Interchange Pool Projection
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • CFO BUSINESS PAYOFF", "Converting $447-RMSE Spend Forecasts Into 1.85% Interchange Planning", "CORE 32/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "NEXT QTR PORTFOLIO MEAN", "$5,121.74", "Up from $3,850.91 (+33% YoY)", accent=T.NAVY)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "PROJ. TOTAL Q2 SPEND", "$5.12M", "Across 1,000 sampled accounts", accent=T.TEAL)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "PROJ. INTERCHANGE (1.85%)", "$94,752", "Up +$23.5K vs trailing $71.2K", accent=T.GOLD)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "PER-CARD FEE PRECISION", "±$8.27/card", "$447 RMSE × 1.85% interchange!", accent=T.TEAL)
    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.82, "EXECUTIVE CFO BOARD BRIEFING SUMMARY", [
        ("Forecast Accuracy Translated to Revenue:", "Multiplying Lasso's `$447` quarterly spend RMSE by Apex's `1.85%` blended interchange rate yields just `±$8.27` interchange uncertainty per cardholder!"),
        ("Portfolio Aggregation Law:", "Independent per-card errors cancel partially when summed (`±$8.27 × sqrt(1,000) ≈ ±$262` portfolio fee noise on a `$94.8K` quarterly pool — <0.3% macro variance!)."),
        ("CFO Mandate Status:", "COMPLETE! Spend forecasting moves to automated quarterly batch runs while the room pivots to CRO Default Risk next!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "CFO MANDATE CLOSED WITH 98.1% VARIANCE EXPLAINED",
                  "From Module 1's `$71,241.86` baseline fee pool, our ML pipeline forecasts next-quarter interchange (`~$94.8K`) within <0.3% portfolio uncertainty!",
                  style="gold")
    T.add_footer(s, 32, 50, FOOTER_TAG)
    T.set_notes(s, "BUSINESS PAYOFF 32 | Closing the CFO Mandate",
                "Translate RMSE `$447` directly into Executive P&L: at `1.85%` interchange, `$447` spend error equals just `±$8.27` of fee uncertainty per account! Even better, by Central Limit variance aggregation across 1,000 independent accounts, portfolio-level interchange forecast accuracy tightens within `±$262` (<0.3%)!",
                "Read all 4 top KPI cards showing CFO growth from `$3.85M → $5.12M` (`$71.2K → $94.8K` fee pool).",
                "Why can Finance earn 98% spend precision yet STILL lose money if Module 6 fails? (One $5,000 default wipes out $270,270 of card spend!)")

    # =========================================================================
    # SLIDE 33: Interpretable Lasso Coefficient Drivers
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • DRIVER INSIGHTS", "What Drives Future Card Spend? Auditing Standardized Lasso Weights", "CORE 33/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "TOP POSITIVE FORECAST DRIVERS (SCALED +1 SD)", [
        ("1. Trailing Spend / Velocity:", "Largest standardized lever (`spend_capped` & monthly spend run-rate)—past spending habit drives Q2 inertia (`r = +0.97`)."),
        ("2. Credit Limit (`credit_limit`):", "Expanding credit headroom directly unlocks upward wallet utilization (`r = +0.92`)."),
        ("3. Annual Income & Visa Infinite:", "Affluent capacity (`annual_income_k` + VIP tier) sustains high recurring luxury/travel spend."),
    ], accent=T.TEAL, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "NEGATIVE / ZEROED DRIVERS UNDER L1 α=25", [
        ("Negative Restraints:", "Elevated `credit_utilization_pct` (`r = -0.27` vs NextSpend) & `late_payments_12m` (`-0.29`) choke off available open-to-buy capacity!"),
        ("Zeroed by L1 (`β = $0`):", "Noisy demographic artifacts (`age`, weak cross-terms) shrink cleanly to zero—keeping the model slim, auditable, and drift-resistant!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "CRO-CFO SYNERGY DISCOVERY",
                  "Notice high utilization (`>75%`) hurts BOTH mandates simultaneously: it shrinks `next_quarter_spend` (`CFO losses`) AND predicts defaults (`CRO losses`)!",
                  style="teal")
    T.add_footer(s, 33, 50, FOOTER_TAG)
    T.set_notes(s, "INSIGHTS 33 | Business Logic Behind Lasso's Weights",
                "Check physical intuition on Lasso's weights: trailing spend momentum and available credit limit drive future spend UP; high utilization (`maxed-out ceiling`) and late payments squeeze open-to-buy capacity DOWN; and L1 zeroing strips noisy low-signal variables cleanly.",
                "Connect how maxed-out utilization throttles future spend before causing default.",
                "Wait—why can't we use these exact same regression weights (`0..∞` predicted dollars) directly as default probabilities (`0..1`)? (Module 6 needs probability classification!)")

    # =========================================================================
    # SLIDE 34: Program Synthesis — Hours 1–10 Continuity
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • PROGRAM THREAD (HOUR 10 OF 16)", "How Clean Feature Engineering Unlocked Our R² = 0.9811 Spend Model", "CORE 34/35")
    T.add_chevron_flow(s, [
        ("MODS 1–2", "P&L + Python\n& Viz", "$3.85M baseline,\nBoxplot fliers,\nleft vs inner", T.NAVY, T.WHITE),
        ("MOD 3", "Stats &\nHazards", "+2.515 Skew,\n+120% Range,\n+0.999 VIF warn", T.NAVY_MID, T.WHITE),
        ("MOD 4", "EDA &\nPipelines", "Med 26.83%,\nP99 $13,899,\nStandardScaler", T.TEAL, T.WHITE),
        ("MOD 5 ★", "CFO Spend\nLasso α=25", "R² 0.9811,\nRMSE $447,\nMax Err $1,178", T.GOLD, T.NAVY_DARK),
        ("MODS 6–7", "CRO Risk &\nCMO Clusters", "LogReg .8463\nCutoff $67.6K,\nK=4 Sil .579", T.RED, T.WHITE),
    ], top=1.28, height=1.78)
    T.add_panel_card(s, 0.50, 3.30, 12.333, 2.60, "END-TO-END PROOF OF METHODOLOGY", [
        ("Without Module 4:", "Uncapped `$30K` spend anomalies and `9 NaNs` crash OLS/Lasso or trigger `$13,901` max forecast misses."),
        ("With Module 4 + Module 5:", "P99 Winsorization, Median Imputation, `StandardScaler`, and L1 `Lasso(α=25)` collaborate seamlessly to slash forecast error 72% (`$1,578 → $447`)."),
        ("Mandate Scorecard:", "CFO Spend Growth = SOLVED (1/3 Mandates Complete). Next Up: CRO Default Risk Classification (4 Hours)!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "10 OF 16 PROGRAM HOURS COMPLETE",
                  "One C-suite mandate solved (`CFO`); two critical mandates remain (`CRO Default Risk` in Module 6 and `CMO Personas + PSI` in Module 7)!",
                  style="navy")
    T.add_footer(s, 34, 50, FOOTER_TAG)
    T.set_notes(s, "SYNTHESIS 34 | Hour 10 Continuity Milestone",
                "Step back and show the continuous pipeline from Hour 1 to Hour 10: every Module 2 boxplot outlier, Module 3 skew/collinearity finding, and Module 4 pipeline fix fed directly into Module 5's `R² = 0.9811` forecast!",
                "Check off Mandate 1 of 3 (`CFO Spend Growth`).",
                "Ready to shift from continuous dollar forecasting (`y ∈ ℝ`) to binary default probability scoring (`y ∈ {0, 1}`)?")

    # =========================================================================
    # SLIDE 35: Core Close & Bridge to Module 6
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 5 • CLOSEOUT & MODULE 6 LAUNCH", "Bridge to Module 6: CRO Default Risk, Thresholds ($67.6K) & Trees", "CORE 35/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "LOGREG ROC-AUC ★", "0.8463", "81.2% Acc | Top classifier!", accent=T.TEAL)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "CUTOFF LOSS SLASH", "-49% Loss!", "$133,150 → $67,650 (p≥0.80)", accent=T.GOLD)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "UNPRUNED DT SHOCK", "100% → 70.8%", "d=15, 120 leaves Overfit!", accent=T.RED, val_color=T.RED)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "RANDOM FOREST ★", "82.0% Acc", "200 trees, d=8 (AUC 0.8161)", accent=T.NAVY)

    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.82, "WHAT HAPPENS NEXT IN MODULE 6 (06_Default_Risk_Classification.ipynb — 4 HOURS)", [
        ("1. Asymmetric Risk Engine (`75/25` split `n=250` GoodBad):", "Why Logistic Regression achieves top `0.8463 ROC-AUC`, and how lifting cutoff `p ≥ 0.50 → 0.80` jumps Bad Recall `66.2% → 84.4%` & saves `$65,500`!"),
        ("2. Decision Tree Overfitting Shock & GridSearchCV Rescue:", "Unpruned `d=15 (120 leaves)` hits `100.0%` Train → crashes to `70.8%` Test (`AUC 0.6773`); pruning (`d=4`) rescues `AUC → 0.7908`!"),
        ("3. Random Forest Ensembles (200 trees, d=8):", "Wins highest Test Accuracy (`82.0%`), demonstrating bagging variance reduction (`200` trees) without deep overfitting."),
        ("4. SR 11-7 / ECOA Governance + Exam Q24–Q27:", "SHAP adverse-action reason codes, `70/30` prior-odds recalibration, and `4` critical certification checkpoints!"),
    ], accent=T.RED, body_size=9.9)
    T.add_callout(s, "CRITICAL MODULE 6 PREVIEW QUESTION",
                  "Quick warm-up: At Apex Bank, approving a Bad account costs `$5,000` (FP) while blocking a Good payer loses `$150` (FN)—can accuracy (`0.50` default cutoff) optimize P&L? NO!",
                  style="gold")
    T.add_footer(s, 35, 50, FOOTER_TAG)
    T.set_notes(s, "CLOSEOUT 35/50 | Bridge to Module 6 Classification",
                "Close Module 5 cleanly and tease our powerhouse 4-hour Module 6 Default Risk Classification lab: Logistic Regression (`0.8463 ROC-AUC`), threshold optimization slashing expected charge-off loss 49% (`$133,150 -> $67,650`), Decision Tree overfitting rescue (`100% -> 70.8%` vs `d=4`), Random Forest (`82.0%` top accuracy), and SR 11-7 SHAP governance!",
                "Point to the 4 dramatic KPI teaser cards heading into `06_Default_Risk_Classification.ipynb`.",
                "Ready to tackle the CRO's $5,000 charge-off mandate in Module 6?")
