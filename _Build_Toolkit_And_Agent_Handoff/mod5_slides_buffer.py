from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

FOOTER_TAG = "Module 5: Buffer & Deep-Dive Reserve"


def build_buffer_slides(prs):
    # =========================================================================
    # SLIDE 36: Buffer Divider
    # =========================================================================
    s = T.add_blank_slide(prs)
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = T.NAVY_DARK
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    bar.fill.solid(); bar.fill.fore_color.rgb = T.GOLD; bar.line.fill.background()

    tb = s.shapes.add_textbox(Inches(0.65), Inches(0.85), Inches(12.0), Inches(0.42))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "FACILITATOR BUFFER & DEEP-DIVE RESERVE  •  SLIDES 36–50 (MATH PROOFS, TIME-SERIES & DEBATES)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.65), Inches(1.40), Inches(12.0), Inches(1.15))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Module 5 Econometric Clinics,\nAlpha Tuning & CFO Architecture Debates"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(30); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tracks = [
        ("TRACK A • ALGEBRA & SOLVERS (37–40)", "Normal Equations (X'X)^-1 blowup, Coordinate Descent max_iter, LassoCV leak-free tuning, HC3 Heteroscedasticity.", T.TEAL),
        ("TRACK B • VALIDATION & BANDS (41–44)", "Time-forward vs random split, Never clip y_test truth, ±$876 Prediction Intervals, Clean OLS vs Lasso Debate.", T.GOLD),
        ("TRACK C • AUDIT & DRILLS (45–50)", "Statsmodels decoder, Tree extrapolation limit, SR 11-7 Backtesting, 10-term Glossary & Flashcards.", T.RED),
    ]
    for i, (th, tb_txt, acc) in enumerate(tracks):
        T.add_panel_card(s, 0.65 + i * 4.08, 3.00, 3.88, 2.55, th, [tb_txt],
                         accent=acc, bg=T.RGBColor(0x22, 0x29, 0x7A), title_color=T.GOLD, body_size=10.2)
        for shp in list(s.shapes)[-1:]:
            if shp.has_text_frame:
                for p in shp.text_frame.paragraphs[1:]:
                    for run in p.runs:
                        run.font.color.rgb = T.WHITE

    T.add_callout(s, "RESERVE DEPLOYMENT GUIDE",
                  "Deploy Slides 37–50 when quantitative finance teams request Normal Equations algebra, time-series split critique, or L1/L2 hyperparameter cross-validation.",
                  style="gold", left=0.65, top=5.85, width=12.04, height=0.82)
    tb_f = s.shapes.add_textbox(Inches(0.65), Inches(6.95), Inches(12.0), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = f"Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  {FOOTER_TAG}  •  Slide 36 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "BUFFER SLIDE 36 | Module 5 Deep-Dive Reserve Directory",
                "Slides 36–50 equip you with 15 deep econometric proofs, time-series split cautions, Prediction Interval confidence bands, CFO debates, and flashcards.",
                "Select tracks dynamically based on cohort background (Quantitative Finance vs Engineering).",
                "Should we dive into Track A (Normal Equations / LassoCV tuning) or Track B (Prediction Intervals & Clean vs Lasso debate) first?")

    # =========================================================================
    # SLIDE 37: Math Clinic — Normal Equations (X'X)^-1 & Determinant Collapse
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 37/50 • LINEAR ALGEBRA CLINIC", "Why Multicollinearity Breaks Exact OLS: Inside β = (XᵀX)⁻¹ Xᵀy", "BUFFER 37/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "EXACT CLOSED-FORM NORMAL EQUATION", [
        ("OLS Analytic Solution:", "`β̂ = (XᵀX)⁻¹ Xᵀy` solves directly without loops!"),
        ("Variance Covariance Matrix:", "`Cov(β̂) = σ² · (XᵀX)⁻¹`."),
        ("The Collinear Breakdown:", "When `avg_monthly_spend ≈ prev_quarter_spend / 3`, two columns become near-parallel → smallest eigenvalue `λ_min → 0` → `(XᵀX)⁻¹` explodes (`VIF = 14.17`)!"),
    ], accent=T.RED, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "HOW RIDGE (L2) STABILIZES MATRIX INVERSION", [
        ("Ridge Closed Form:", "`β̂_Ridge = (XᵀX + α · I)⁻¹ Xᵀy`!"),
        ("Mathematical Magic:", "Adding `α = 10` strictly along the diagonal shifts EVERY eigenvalue from `0` up to `λ + 10`—making `(XᵀX + αI)` strictly invertible & numerically rock-solid!"),
        ("Result:", "Ridge stabilizes weights (`R² = 0.9799`) even if columns are 100% identical!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "ORIGIN OF THE WORD 'RIDGE' REGRESSION",
                  "Hoerl & Kennard (1970) named it 'Ridge' specifically because adding `+ α·I` elevates a flat unstable ridge cleanly along the diagonal of `(XᵀX)`!",
                  style="gold")
    T.add_footer(s, 37, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 37 | Normal Equations & Ridge Matrix Stabilization",
                "For mathematicians in the room: show literally why Ridge `(X'X + αI)^-1 X'y` cures VIF=14.17 instantly by adding `α` down the main diagonal so eigenvalues never approach zero.",
                "Highlight `(X'X + α*I)^-1` on the right card.",
                "Notice OLS and Ridge BOTH have exact closed-form matrix formulas—why doesn't Lasso (L1) have a closed-form inverse? (`|β|` absolute value has a sharp kink at `0`, requiring Coordinate Descent!)")

    # =========================================================================
    # SLIDE 38: Code Clinic — Coordinate Descent & Solver Convergence
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 38/50 • NUMERICAL OPTIMIZATION", "Solver Tuning: Closed-Form OLS vs. Coordinate Descent in Lasso(max_iter=10000)", "BUFFER 38/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "PREVENTING ConvergenceWarning WHEN FITTING PENALIZED REGRESSIONS",
"""# Default Lasso(alpha=25) uses max_iter=1000 coordinate descent sweeps:
# On collinear features (VIF=14.17), 1,000 sweeps can stop before true corner convergence!

from sklearn.linear_model import Lasso, ElasticNet
pipe_lasso = Pipeline([
    ("scaler", StandardScaler()),
    ("lasso", Lasso(alpha=25, max_iter=10000, tol=1e-4, random_state=42))
])
# Also inspect n_iter_ after fit:
print("Coordinate Descent sweeps used:", pipe_lasso.fit(X_tr, y_tr).named_steps["lasso"].n_iter_)""",
        0.50, 1.22, 8.15, 4.72, code_size=8.7)
    T.add_panel_card(s, 8.85, 1.22, 3.98, 4.72, "THREE CONVERGENCE CHECKS", [
        ("1. Never Ignore Warnings:", "`ConvergenceWarning: Objective did not converge` means suboptimal coefficients—fix via `StandardScaler` + `max_iter=10000`!"),
        ("2. Inspect `n_iter_`:", "Verify actual iterations `< max_iter` cleanly."),
        ("3. ElasticNet `l1_ratio`:", "Setting `l1_ratio` close to `0` (`0.01`) approaches Ridge; remember `ElasticNet` requires Coordinate Descent cleanly with scaling too."),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "PRODUCTION QUALITY GATE",
                  "In CI/CD test suites for banking models, elevate `ConvergenceWarning` to an exception or assert `model.n_iter_ < model.max_iter`!",
                  style="navy")
    T.add_footer(s, 38, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 38 | Lasso Coordinate Descent Convergence",
                "Remind developers never to ignore Scikit-Learn `ConvergenceWarning` in notebooks: it fires specifically when Coordinate Descent didn't converge cleanly around high-VIF pairs (`14.17`)—fixed permanently by combining `StandardScaler` + `max_iter=10000`.",
                "Show `n_iter_` inspection check on line 10.",
                "Why did scaling FIRST dramatically cut the number of iterations Lasso needed to converge? (Equalizes gradient curvature across all axes!)")

    # =========================================================================
    # SLIDE 39: Cross-Validation Clinic — Tuning Alpha Safely via LassoCV
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 39/50 • HYPERPARAMETER TUNING", "How Did We Pick α=25? Leak-Free K-Fold Tuning With LassoCV & RidgeCV", "BUFFER 39/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "AUTOMATED ALPHA GRID SEARCH INSIDE TRAINING SPLIT (ZERO X_test PEEKING!)",
"""from sklearn.linear_model import LassoCV, RidgeCV
import numpy as np

alphas_grid = np.logspace(-1, 3, 50)   # Tests 0.1 up to 1,000 cleanly on log scale!
pipe_cv = Pipeline([
    ("scaler", StandardScaler()),        # Re-fitted separately inside EVERY CV fold!
    ("lasso", LassoCV(alphas=alphas_grid, cv=5, max_iter=10000, random_state=42))
])
pipe_cv.fit(X_train, y_train)
print("Best alpha selected solely from 5-fold X_train CV:", pipe_cv.named_steps["lasso"].alpha_)""",
        0.50, 1.22, 8.20, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 4.72, "CV LEAKAGE RULE", [
        ("Never Tune Alpha on X_test!", "Trying 50 alphas directly on `y_test (n=200)` and picking the winner silently leaks `X_test`!"),
        ("5-Fold CV inside Train (n=800):", "Splits 800 rows into `640` fit / `160` val 5 times, picks `α`, refits on all `800`, and scores untouched `200` ONCE!"),
        ("Bonus `Pipeline` Win:", "`StandardScaler` stays INSIDE each CV fold!"),
    ], accent=T.RED, body_size=9.5)
    T.add_callout(s, "ONE GOLDEN HOLDOUT TEST RULE",
                  "Your 20% Test Holdout (`n=200`) should act like an encrypted vault opened EXACTLY ONCE at the end after `LassoCV` finishes hyperparameter selection!",
                  style="red")
    T.add_footer(s, 39, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 39 | Tuning Penalty alpha Without Test Leakage",
                "Show why Notebook 05 uses `LassoCV(cv=5)` wrapped inside `Pipeline([('scaler', ...)])`: tuning `alpha` repeatedly against `X_test` leaks holdout information, whereas 5-fold CV inside `X_train (n=800)` selects optimal regularization cleanly while keeping `n=200` untouched.",
                "Highlight `np.logspace(-1, 3, 50)` for logarithmic penalty scanning.",
                "Why use `np.logspace` (`0.1, 1, 10, 100, 1000`) instead of linear steps when tuning Lasso/Ridge `alpha`? (Shrinkage sensitivity varies logarithmically across orders of magnitude!)")

    # =========================================================================
    # SLIDE 40: Diagnostic Clinic — Heteroscedasticity & HC3 Standard Errors
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 40/50 • RESIDUAL CLINIC", "Spotting Fan-Shaped Variance (Heteroscedasticity) & The HC3 Robust Fix", "BUFFER 40/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "WHAT HAPPENS WHEN VARIANCE EXPANDS WITH SPEND?", [
        ("Symptom:", "Residuals vs Fitted fans outward cleanly like a megaphone (`±$150` error on `$1K` accounts vs `±$1,500` on `$12K` accounts)."),
        ("Impact on Slopes `β̂`:", "OLS coefficients remain UNBIASED!"),
        ("Impact on Inference:", "Standard Errors (`SE`) become BIASED—making OLS `p-values` & `95% CI` untrustworthy under SR 11-7!"),
    ], accent=T.GOLD, title_color=T.RGBColor(0x9A, 0x6B, 0x00), body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "TWO PRODUCTION ECONOMETRIC FIXES", [
        ("1. Huber-White Robust SEs (`cov_type='HC3'`):", "1-word parameter in Statsmodels: `sm.OLS(y, X).fit(cov_type='HC3')` recomputes heteroscedasticity-consistent `p-values`!"),
        ("2. Log Target or Weighted Least Squares (WLS):", "Modeling `log1p(next_quarter_spend)` stabilizes proportional variance across tiers cleanly!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "INSTANT 1-ARGUMENT STATSMODELS UPGRADE",
                  "Passing `.fit(cov_type='HC3')` in Statsmodels costs zero accuracy penalty and guarantees valid inference even if residual spreads vary subtly across Visa tiers!",
                  style="teal")
    T.add_footer(s, 40, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 40 | Heteroscedasticity & HC3 Robust SEs",
                "Address the 'E' (`Equal Variance`) in LINE diagnostics cleanly: if larger Visa Infinite spenders exhibit larger dollar variance than Classic spenders, OLS slopes remain unbiased—only `p-values` distort! Passing `.fit(cov_type='HC3')` fixes Standard Errors in one argument.",
                "Contrast 'Unbiased slopes' vs 'Biased Standard Errors' clearly.",
                "True or False: Does heteroscedasticity bias OLS point predictions `ŷ`? (False—it only biases Standard Errors and confidence intervals!)")

    # =========================================================================
    # SLIDE 41: Time-Series Warning — Random Split vs Chronological Walk-Forward
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 41/50 • TEMPORAL VALIDATION", "Random 80/20 Split vs. Out-of-Time Validation in Production Banking", "BUFFER 41/50", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "WHY CROSS-SECTIONAL RANDOM SPLIT WORKS HERE", [
        ("Portfolio Snapshot Design:", "All 1,000 cardholders share the identical Q1 trailing baseline → Q2 future outcome period."),
        ("Zero Macro Overlap:", "Cross-sectional generalization (`800` customers → `200` unseen customers) tests new-account & unseen-cohort generalization cleanly."),
    ], accent=T.TEAL, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "WHEN RANDOM SPLIT BECOMES ILLEGAL IN PRODUCTION", [
        ("Multi-Quarter Panel Data:", "If training spans Q1–Q4 across 24 months, a random split lets Q4 holiday trends leak backward to help predict Q3!"),
        ("Mandatory Out-of-Time (OOT) Test:", "Train strictly on `Jan–Sep 2025`, tune on `Oct–Dec 2025`, and validate OOT on unseen `Q1–Q4 2026` (`TimeSeriesSplit`)!"),
    ], accent=T.RED, body_size=10.1)
    T.add_callout(s, "SR 11-7 OUT-OF-TIME (OOT) MANDATE",
                  "Regulators distinguish Out-of-Sample (`n=200` random customers same quarter) from Out-of-Time (`future macro quarter`)—ALWAYS ship OOT backtests before multi-year deployment!",
                  style="red")
    T.add_footer(s, 41, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 41 | Out-of-Sample vs Out-of-Time Validation",
                "Draw the vital distinction between Out-of-Sample (our `n=200` random cardholders in one snapshot) vs Out-of-Time (`future macro quarters`). When training across multiple historical quarters, random splits leak macroeconomic trends backward—always use chronological `TimeSeriesSplit`!",
                "Highlight why Q4 macroeconomic spikes must never leak backward into Q3 validation.",
                "In Module 1's `monthly_portfolio_df` (24 months `2025–2026`), why couldn't you forecast Dec 2026 using a random 80/20 shuffle of months? (You'd use Nov & Dec 2026 trend neighbors illegally!)")

    # =========================================================================
    # SLIDE 42: Outlier Ground-Truth Discipline (Never Clip y_test!)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 42/50 • EVALUATION INTEGRITY", "Feature Clipping (X) vs. Target Clipping (y_test): Never Alter Holdout Truth!", "BUFFER 42/50", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "ALLOWED: CAPPING INPUT X (spend_capped)", [
        ("How It Works:", "At inference time, you KNOW `prev_quarter_spend = $30,335` cleanly—capping input `X` at `$13,899` stabilizes model weights while preserving real VIP headroom!"),
        ("Effect:", "Holdout predictions still face genuine unclipped actuals in `y_test`."),
    ], accent=T.TEAL, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "FORBIDDEN: CAPPING HOLDOUT TARGET y_test!", [
        ("Cheating Trap:", "Clipping actual ground-truth `y_test` (`next_quarter_spend`) deletes legitimate `$15.9K` VIP spend so artificial RMSE shrinks on paper while real CFO revenue diverges!"),
        ("Rule:", "Always score `rmse(y_test_UNALTERED, y_pred)` — keep test targets 100% raw!"),
    ], accent=T.RED, body_size=10.1)
    T.add_callout(s, "REALITY CHECK ON EVALUATION METRICS",
                  "Transforming `X` is smart feature engineering; altering `y_test` to flatter your RMSE is evaluation fraud!",
                  style="red")
    T.add_footer(s, 42, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 42 | Evaluation Integrity: Never Clip y_test",
                "Clarify an essential distinction: Winsorizing `prev_quarter_spend` (`X`) at `$13,899` is valid feature hygiene because `X` is observed before forecasting; altering `next_quarter_spend` (`y_test`) cheats the benchmark!",
                "Highlight that every RMSE (`$447`) and Max Error (`$1,178`) in Module 5 scores raw unaltered `y_test`.",
                "What if you train a model on `np.log1p(y_train)`—when scoring RMSE on `y_test`, do you score in log units or `np.expm1(y_pred)` back in real dollars? (Always score back in real dollars!)")

    # =========================================================================
    # SLIDE 43: Per-Card Prediction Intervals (±$876 Band)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 43/50 • RISK-ADJUSTED FORECASTING", "From Point Forecasts ($ŷ) to 95% Prediction Intervals (±$876/card)", "BUFFER 43/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CONSTRUCTING EMPIRICAL PREDICTION BANDS", [
        ("Point Forecast Alone:", "Predicting `$8,500` gives CFO zero sense of downside/upside variance."),
        ("95% Empirical Interval:", "Because Lasso residuals passed Normality & Equal Variance (`SD ≈ RMSE = $447`), `ŷ ± 1.96 × $447 = ŷ ± $876` spans ~95% of actual future card outcomes!"),
        ("Conformal Alternative:", "Grab exact 2.5th & 97.5th percentiles of calibration residuals (`np.quantile`)—zero Gaussian assumption required!"),
    ], accent=T.NAVY, body_size=9.9)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "HOW APEX USES FORECAST BANDS OPERATIONALY", [
        ("Credit Line Sizing:", "Compare a customer's `credit_limit` against upper `ŷ + $876` bound—proactively flag affluent Signature accounts approaching overlimit friction!"),
        ("Liquidity Stress Buffer:", "Treasury models downside Q2 spend using lower bound `ŷ - $876` for stressed fee-revenue stress tests."),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "CONFIDENCE VS PREDICTION INTERVAL DISTINCTION",
                  "A Confidence Interval bounds the *average* expected spend (`±$62`); a Prediction Interval (`±$876`) bounds ONE *individual* customer's next-quarter swipe!",
                  style="gold")
    T.add_footer(s, 43, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 43 | 95% Prediction Intervals Using RMSE $447",
                "Show how Finance turns `RMSE = $447` directly into a 95% cardholder forecast corridor (`ŷ ± $876`): Signature customers predicted at `$7,500` (`upper $8,376`) on an `$8,000` credit limit earn proactive line-increase offers before hitting decline friction!",
                "Note Conformal Quantiles as a distribution-free alternative.",
                "Why is an individual customer Prediction Interval (`±$876`) so much wider than the portfolio mean Confidence Interval (`±$62`)? (Individual spend carries per-account idiosyncratic variance `σ²` on top of parameter uncertainty!)")

    # =========================================================================
    # SLIDE 44: Socratic Debate — Clean OLS ($761) vs Lasso ($447) With Twin
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 44/50 • SOCRATIC ARCHITECTURE DEBATE", "Boardroom Debate: Deploy Clean OLS ($761 RMSE) or Lasso ($447 RMSE)?", "DEBATE 44/50", badge_bg=T.RED, badge_fg=T.WHITE)
    stances = [
        ("AUDIT TEAM: 'SHIP CLEAN OLS ($761 RMSE)!'", [
            ("Claim:", "'Zero collinear features (`VIF < 6.5`), exact causal OLS `p-values`, zero hidden twin entanglement—even if RMSE sits at `$761` vs `$447`!'"),
            ("Cost:", "Worse single-card miss jumps from `$1,178` up to `$5,180`!"),
        ], T.NAVY),
        ("FINANCE QUANT: 'SHIP LASSO α=25 ($447 RMSE)!'", [
            ("Claim:", "'Shrinks forecast RMSE `-41%` vs Clean OLS (`$761 → $447`) and cuts worst miss `-77%` (`$5,180 → $1,178`)—AND L1 zeros noisy clutter cleanly!'"),
            ("Watchout:", "Requires `StandardScaler` + strict monitoring of `avg_monthly_spend` upstream feed!"),
        ], T.TEAL),
        ("PRINCIPAL DESIGNER VERDICT", [
            ("Dual-Champion Policy:", "Ship Lasso (`α=25`, `R²=0.9811`) as the automated CFO Budgeting Engine; run Clean OLS (`0.9452`) quarterly in parallel for Policy Elasticity `p-value` reporting!"),
        ], T.GOLD),
    ]
    for i, (sh, sitems, acc) in enumerate(stances):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + i * 4.18, 1.25, 3.98, 4.65, sh, sitems, accent=acc, title_color=tc, body_size=9.8)
    T.add_callout(s, "ENTERPRISE DUAL-USE GOVERNANCE",
                  "Separating forecasting precision (`Lasso`) from causal inference (`Clean OLS`) prevents compromising either accuracy or policy transparency!",
                  style="gold")
    T.add_footer(s, 44, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 44 | Clean OLS vs Lasso Boardroom Debate",
                "Facilitate a 3-minute architecture debate comparing Clean OLS (`$761`) vs Lasso (`$447`). Reveal the enterprise pattern: run Lasso for forecast precision and Clean OLS quarterly for un-shrunk elasticity interpretation!",
                "Contrast the `$5,180` vs `$1,178` worst-miss gap.",
                "What if upstream data engineering warns that `avg_monthly_spend` feed might go offline next month—which model survives best (`Clean OLS` or `Lasso`)? (`Clean OLS` doesn't depend on `avg_monthly_spend` at all!)")

    # =========================================================================
    # SLIDE 45: Code Clinic — Decoding Statsmodels .summary() Table
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 45/50 • ECONOMETRICS DECODER", "Reading Every Field of Statsmodels OLS().summary() Without Guessing", "BUFFER 45/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Statsmodels Output Field", "Formula / Meaning", "Healthy Benchmark at Apex Bank"],
        [
            ["`R-squared` / `Adj. R-squared`", "Variance explained (Raw vs Complexity-penalized)", "`0.9452` / `0.9423` (narrow gap = clean fit!)"],
            ["`Prob (F-statistic)`", "Joint null test `H0: ALL slopes = 0`", "`< 1e-100` (overwhelmingly beats intercept-only Mean!)"],
            ["`coef` & `std err`", "Point slope (`$ per unit`) & uncertainty", "Small `std err` vs `coef`; huge `std err` signals high VIF!"],
            ["`P>|t|` & `[0.025, 0.975]`", "2-sided significance test & 95% Conf Interval", "`P>|t| < 0.05` and CI excludes `0.0` for true drivers"],
            ["`Durbin-Watson`", "Autocorrelation check in residual ordering (~`2.0`)", "`~1.8 – 2.2` confirms LINE Independence (`I`)!"],
            ["`Cond. No.` (Condition Number)", "Square root of max/min eigenvalue of `X'X`", "`< 30` safe; `> 30` warns of multicollinearity / unscaled features!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[3.05, 4.75, 4.533], font_size=9.2
    )
    T.add_callout(s, "DURBIN-WATSON & CONDITION NUMBER CHEAT",
                  "Two underrated stats in `ols.summary()`: `Durbin-Watson ≈ 2.0` automates LINE Independence (`I`), and `Cond. No. > 30` warns about unscaled dollars or VIF before you even call `vif()`!",
                  style="navy")
    T.add_footer(s, 45, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 45 | Statsmodels OLS Summary Decoder",
                "Give learners a fast translation sheet for the six key fields in `statsmodels.OLS().summary()` so nobody freezes during model validation reviews.",
                "Highlight `Durbin-Watson ≈ 2.0` and `Cond. No.` at the bottom of every summary printout.",
                "If `Cond. No.` prints `4.8e+05` in Statsmodels, what two checks should you run immediately? (`VIF` for collinearity, OR scale continuous features with `StandardScaler`!)")

    # =========================================================================
    # SLIDE 46: Tree Regression Preview — Why Trees Can't Extrapolate!
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 46/50 • ARCHITECTURE BOUNDARY", "Why Regression Trees Cannot Extrapolate Beyond Max Historical Spend", "BUFFER 46/50", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "RANDOM FOREST / TREE REGRESSOR LIMITATION", [
        ("How Trees Predict Dollars:", "Every leaf returns the average `y_train` inside that terminal box (`<= max(y_train)`!)."),
        ("Inflation / VIP Growth Failure:", "If a new Visa Infinite VIP spends `$18,000` when historical `max(y_train)` capped at `$15,954`, a Random Forest Regressor plateaus flat forever at `<= $15,954`!"),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "WHY LINEAR / LASSO EXTRAPOLATES CLEANLY", [
        ("Smooth Linear Slope (`β · X`):", "Every additional `$1,000` in credit limit or spend trend adds `+$β` smoothly even above historical ranges!"),
        ("Program Design Takeaway:", "Use Linear/Lasso Regression for unbounded spend extrapolation (Mod 5 CFO); save Trees/Forests for `[0, 1]` default probability boundaries (Mod 6 CRO)!"),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "CHOOSE MODEL FAMILY BY TARGET GEOMETRY",
                  "Random Forests dominate bounded `[0, 1]` classification (`82.0%` Mod 6) yet freeze on upward-trending dollar growth—Lasso Regression shines cleanly here!",
                  style="gold")
    T.add_footer(s, 46, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 46 | Why Linear/Lasso Beats Tree Regression on Growth",
                "Answer a sharp question learners often raise in Module 5: 'We use Random Forests in Module 6—why didn't we use Random Forest Regressor for CFO spend forecasting?' Because tree leaves average historical `y_train` values and CANNOT extrapolate upward trends beyond historical maximums!",
                "Contrast flat plateau tree prediction against smooth linear upward slope.",
                "If Apex launches a brand-new 'Ultra-Private Black Card' with `$100K` credit limits next year, which extrapolates spend better—Random Forest Regressor or Lasso Regression? (Lasso!)")

    # =========================================================================
    # SLIDE 47: SR 11-7 Backtesting Protocol (Predicted vs Realized Quarter)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 47/50 • PRODUCTION BACKTESTING", "Post-Deployment Monitoring: Quarterly CFO Spend Backtest Protocol", "BUFFER 47/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Monitoring Cadence", "Metric Tracked Against Holdout Baseline", "Green SLA", "Red Escalation Trigger"],
        [
            ["Monthly Input Check", "Feature `PSI` on `spend_capped`, `credit_limit`, `income`", "`PSI < 0.10`", "`PSI > 0.25` → Freeze auto budgets!"],
            ["Quarterly Accuracy", "Realized vs Predicted `RMSE` & `MAE`", "`RMSE <= $500`", "`RMSE > $750` (approaching Simple OLS!)"],
            ["Quarterly Bias Check", "Mean Portfolio Bias `mean(y_actual - y_pred)`", "Within `±$50/card`", "Systematic bias `> ±$150/card` → Recalibrate!"],
            ["Worst-Tail SLA", "Share of holdout misses exceeding `$1,500`", "`< 1.0%` accounts", "`> 3.0%` → Re-audit P99 & `avg_monthly`!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[2.25, 4.35, 2.35, 3.383], font_size=9.2
    )
    T.add_callout(s, "BRIDGING MOD 5 REGRESSION TO MOD 7 MLOps",
                  "Setting explicit quarterly RMSE (`$500`), Mean Bias (`±$50`), and PSI (`0.10/0.25`) alerts completes SR 11-7 lifecycle governance.",
                  style="teal")
    T.add_footer(s, 47, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 47 | Production Backtesting & Bias SLA",
                "Walk finance & validation leads through the 4 ongoing monitoring metrics once Lasso goes live: PSI input stability plus realized quarterly RMSE (`<=$500`) and zero directional bias (`±$50/card`).",
                "Point to Row 3 (`Mean Portfolio Bias`)—why zero systematic drift matters even more to CFOs than tiny variance!",
                "If a model gets `±$447 RMSE` overall yet under-predicts EVERY account by `-$200/card`, how big is the portfolio budget error across 10,000 cards? (`-$2,000,000` shortfall!)")

    # =========================================================================
    # SLIDE 48: Module 5 Executive Glossary (10 Core Regression Terms)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 48/50 • EXECUTIVE GLOSSARY", "Module 5 Reference Lexicon: 10 Core Supervised Regression Terms", "BUFFER 48/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Term", "Crisp Statistical & Financial Definition"],
        [
            ["OLS Regression", "Minimizes Sum of Squared Residuals `Σ(y - ŷ)²`; Simple (`0.7643 R²`) vs Clean Multiple (`0.9452`)."],
            ["R² (Determ. Coeff.)", "Fraction of target spend variance explained (`0..1`); ALWAYS stays flat or rises when noise columns enter."],
            ["Adjusted R²", "Penalizes model complexity `(n-1)/(n-p-1)` so junk features LOWER score cleanly (Q21)."],
            ["RMSE vs MAE", "Root Mean Squared (`$447`, penalizes large errors 4×) vs Mean Absolute (`$358`, linear miss) in dollars."],
            ["MAPE vs WAPE", "Equal-weighted `%` error (`10.81%`, skewed by small `$387` cards) vs dollar-weighted `WAPE` (~`7%`)."],
        ],
        left=0.50, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_styled_table(s,
        ["Term", "Crisp Statistical & Financial Definition"],
        [
            ["VIF (Variance Infl.)", "`1/(1 - R²_j)` checking predictor redundancy; `avg_monthly_spend` hits `14.17` (`>10` alarm!)."],
            ["Ridge (L2 Penalty)", "Adds `α·Σβⱼ²` shrinkage; stabilizes correlated weights smoothly (`0.9799 R²`) without setting to zero."],
            ["Lasso (L1 Penalty)", "Adds `α·Σ|βⱼ|`; sharp diamond corners force redundant/weak weights cleanly to exact `0` (`0.9811 R²`!)."],
            ["ElasticNet", "Hybrid penalty combining L1 (`l1_ratio`) + L2 shrinkage (`0.9765 R²` at `α=0.1, l1=0.5`)."],
            ["LINE Assumptions", "OLS error validity rules: Linearity, Independence, Normality (`Q-Q`), Equal Variance (`no funnel`)."],
        ],
        left=6.78, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_callout(s, "UNIFIED REGRESSION LEXICON",
                  "Bookmark Slide 48 alongside Module 5 Code Walkthroughs—connects math notation straight to CFO forecasting terminology.",
                  style="gold")
    T.add_footer(s, 48, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 48 | Module 5 Executive Glossary",
                "Use Slide 48 as a comprehensive 1-page review sheet across OLS, R² vs Adj R², RMSE vs MAE, WAPE vs MAPE, VIF, Ridge/Lasso/ElasticNet, and LINE diagnostics.",
                "Contrast Ridge (L2 smooth shrink) vs Lasso (L1 exact zero) cleanly.",
                "Any term here whose mathematical intuition or Python role feels unclear before our flashcards?")

    # =========================================================================
    # SLIDE 49: Bonus Lightning Flashcards A–F
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 49/50 • LIGHTNING FLASHCARDS", "Six 15-Second Regression Drills (No Laptops Open!)", "DRILL 49/50", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    cards = [
        ("FLASHCARD A", "I add 10 random coin-flip columns to OLS. Does training `R²` drop or rise—and which metric catches it?", T.NAVY),
        ("FLASHCARD B", "What does Ordinary Least Squares (OLS) minimize mathematically (`MAE` OR `SSR/MSE`)?", T.RED),
        ("FLASHCARD C", "Ridge (L2) vs Lasso (L1): Which shrinks collinear coefficients all the way to exact ZERO (`0.0`)?", T.TEAL),
        ("FLASHCARD D", "`Simple OLS RMSE=$1,578`, `Clean OLS=$761`, `Lasso α=25=$?` Give exact Champion R² & RMSE!", T.NAVY_MID),
        ("FLASHCARD E", "Why does `VIF = 14.17` on `avg_monthly_spend` require action despite `R² = 0.9807`?", T.GOLD),
        ("FLASHCARD F", "Wait—does `Lasso(alpha=25)` still work properly if we skip `StandardScaler` on `$40K` credit limits vs `0–3` lates?", T.RED),
    ]
    for i, (fh, fb, acc) in enumerate(cards):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 3) * 4.18, 1.25 + (i // 3) * 2.38, 3.98, 2.20,
                         fh, [fb], accent=acc, title_color=tc, body_size=10.1)
    T.add_callout(s, "RAPID AUDIT CHECK",
                  "Challenge everyone to lock all 6 answers mentally in 90 seconds before revealing Slide 50!",
                  style="navy")
    T.add_footer(s, 49, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 49 | Rapid-Fire Regression Flashcards",
                "Run Cards A–F cleanly right before launching Module 6. Every flashcard reinforces one certification anchor (`Q21–Q23`) or champion metric.",
                "Pause 15 seconds per card.",
                "Quick check on Card D—what was Lasso's worst-case single error (`Max Error`) across the 200 holdout accounts? (`$1,178` vs Simple OLS `$13,901`!)")

    # =========================================================================
    # SLIDE 50: Flashcard Answer Key & Launch Gate to Module 6
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 50/50 • FLASHCARD SOLUTIONS & LAUNCH GATE", "Flashcard Key A–F & Ready-to-Advance Gate to Module 6 Classification", "DONE 50/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Card", "Exact Verified Answer", "Canonical Proof & Exam Tie"],
        [
            ["A", "Raw `R²` NEVER drops (ticks up slightly); Adjusted R² drops & catches noise!", "Enforces `(n-1)/(n-p-1)` penalty cleanly (`Q21`)"],
            ["B", "Minimizes Sum of Squared Residuals (`SSR` / `MSE`)!", "Penalizes severe misses quadratically (`Q22`; convert via `RMSE`)"],
            ["C", "Lasso (L1 penalty) snaps weights to exact `0.0`!", "Sharp L1 diamond corners drop redundant twins vs L2 smooth shrink (`Q23`)"],
            ["D", "`R² = 0.9811`, `RMSE = $447`, `MAE = $358`, `MAPE = 10.81%`, `Max = $1,178`", "Beats Simple OLS (`$1,578`), Clean OLS (`$761`), Ridge (`$460`), & ElasticNet (`$499`)"],
            ["E", "Destabilizes OLS weights (`+$2,150 / -$1,420`) & ruins `p-value` inference", "Clean drop restores interpretability; Lasso (`α=25`) zeroes twin cleanly!"],
            ["F", "NO — Unscaled L1 crushes tiny-unit variables (`late_12m`) unfairly!", "MUST wrap `StandardScaler()` inside `Pipeline` BEFORE `Lasso(alpha=25)`!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.65, 5.45, 6.233], font_size=9.3,
        cell_fills={(r, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for r in range(6)}
    )
    T.add_callout(s, "MODULE 5 COMPLETE — PROCEED TO MODULE 6 (DEFAULT RISK CLASSIFICATION)",
                  "All 50 slides (35 Core + 15 Reserve), 6 canonical regression charts, 6-Model Leaderboard, LINE checks, and Q21–Q23 verified! Next: 06_Default_Risk_Classification.ipynb!",
                  style="gold")
    T.add_footer(s, 50, 50, FOOTER_TAG)
    T.set_notes(s, "CLOSEOUT 50/50 | Flashcard Key & Module 6 Launch",
                "Verify full clarity across Cards A–F and transition cleanly into our 4-hour Module 6 centerpiece (`06_Default_Risk_Classification.ipynb`): solving the CRO Default Mandate (`GoodBad`), lifting Cutoff `p >= 0.50 -> 0.80` to slash expected charge-offs 49% (`$133,150 -> $67,650`), defeating Decision Tree overfitting, and satisfying SR 11-7 / ECOA SHAP governance!",
                "Confirm learners have Notebook 06 loaded cleanly.",
                "Ready to protect Apex National Bank against `$5,000` charge-off losses in Module 6?")
