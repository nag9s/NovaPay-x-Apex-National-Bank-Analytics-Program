# -*- coding: utf-8 -*-
"""Modules 5, 6 & 7 cross-slide 'Why This Choice vs. Rejected Alternatives' upgrades + Set-B parity fixes."""

MOD5_BODY_PATCHES = {
    1: [
        (
            "Benchmark Simple OLS → Clean Multiple OLS → Collinear OLS (VIF=15.19) → Ridge/ElasticNet/Lasso (L1, α=11.94), slashing forecast error 72% ($1,578 → $447)!",
            "Why LassoCV (α=11.94, R²=0.9811, $447 RMSE) beats Simple OLS ($1,578), Collinear OLS (VIF=15.19 instability), Ridge/ElasticNet ($450), and $0-fragile MAPE via WAPE (7.31%)!",
        )
    ],
    2: [
        (
            "Benchmark Leaderboard (S3–S8) → WAPE 7.31% (S12) → VIF=15.19 Collinearity (S14–S19) → NB05 Pipeline & Lab (S21–S25) → CFO ROI (S32).",
            "OLS vs Lasso Bake-Off (S3–S8) → Why RMSE/Adj-R²/WAPE Beat MAE/R²/MAPE (S9–S12) → VIF=15.19 L1 Cure (S13–S19) → NB05 Lab (S21–S25) → CFO ROI (S32).",
        )
    ],
    3: [
        (
            "Left: Predicted vs Actual Next-Quarter Spend hugs the 45° diagonal tightly (R²=0.9811, RMSE=$447). Right: Residuals center tightly around $0 with zero funnel bias!",
            "Unlike Simple OLS ($13,901 max miss) and unstable Collinear OLS (VIF=15.19), Champion LassoCV (α=11.94) hits R²=0.9811, $447 RMSE, and unbiased zero-mean errors ($1,195 max).",
        )
    ],
    4: [
        ("$6,496", "$6,566"),
        (
            "OLS does NOT minimize absolute dollar error (Σ|e|); it minimizes Sum of Squared Errors (Σ(y - ŷ)²)—making it highly sensitive to un-winsorized $30K spend outliers!",
            "Unlike MAE's linear error penalty, OLS minimizes squared residuals Σ(y - ŷ)²—flagging huge VIP misses yet collapsing without Module 4 P99 Winsorization ($13,899).",
        ),
    ],
    6: [
        ("$6,496", "$6,566"),
        (
            "Cutting worst-case single-card miss from $13,901 (Simple OLS) → $6,566 (Clean OLS) → $1,195 (Lasso L1) protects Apex quarterly reserve forecasts against VIP surprise swings.",
            "Simple OLS misses up to $13,901 and Clean OLS up to $6,566—only scaled LassoCV (L1, α=11.94) cuts RMSE 72% ($1,578 → $447) and caps worst surprises at $1,195.",
        ),
    ],
    8: [
        ("$6,496", "$6,566"),
        (
            "Even though Lasso (0.9811) wins pure accuracy, Clean Multiple OLS (0.9380, Adj R² 0.9361) delivers clean, un-shrunk ceteris-paribus elasticity slopes cleanly!",
            "Unlike Collinear OLS (VIF=15.19) or Lasso shrinkage, Clean 6-feature OLS (R²=0.9380, RMSE=$809) delivers unbiased partial slopes—though dropping avg_monthly costs $6,566 max miss.",
        ),
    ],
    9: [("$6,496", "$6,566")],
    10: [
        (
            "Exact exam rule: Which metric explicitly penalizes adding irrelevant features (p) to a regression model rather than inflating automatically? Adjusted R²!",
            "Raw R² never drops when random coin-flip columns enter OLS—reject raw R² bloat and verify Adjusted R² (0.9802 vs 0.9811) to prove every predictor earns its keep (Q21).",
        )
    ],
    11: [
        (
            "Notice MSE sits in awkward squared dollars ($199,809 $²). Always take the square root (RMSE = $447) before presenting results to banking committees!",
            "Reject raw MSE ($200K squared dollars) for board memos, and pair RMSE ($447, punishes VIP spikes quadratically) over MAE ($358) alone—note Simple OLS RMSE/MAE = 1.93×!",
        )
    ],
    12: [
        (
            "If any future test cardholder has $0.00 spend, standard MAPE blows up to ∞! Always compute WAPE = np.sum(np.abs(res)) / np.sum(y_test) alongside MAPE!",
            "Unweighted MAPE (10.76%) weights tiny <$1.5K cards (46.92% error) equally with VIPs and crashes to ∞ on $0 accounts—dollar-weighted WAPE (7.31%) solves both.",
        )
    ],
    14: [
        (
            "Try explaining to Apex's CFO why a model splits nearly identical weights arbitrarily across collinear twins when forecasting next-quarter spend! Lasso eliminates that embarrassment!",
            "Collinear OLS scores R²=0.9809 yet splits twin slopes wildly (+12.39 vs +2,146.95, 3.90× inflated SEs)—only L1 Lasso (α=11.94) stabilizes drivers cleanly.",
        )
    ],
    15: [
        (
            "Whenever adding an allegedly redundant variable spikes R² by +4.3 pts (0.9380 → 0.9809), DON'T just shrug—inspect where capping/missingness broke strict redundancy!",
            "Dropping avg_monthly_spend cures VIF=15.19 yet throws away unclipped VIP tail signal (-4.3 pts R²)—LassoCV retains that VIP lift (R²=0.9811) while zeroing noisy clutter!",
        )
    ],
    16: [
        (
            "unstable -$1,420 weight flip.\nWorked Walkthrough: Scaled Lasso (alpha=11.94) zeros redundant clutter cleanly, beating Ridge (0.9809) & ElasticNet (0.9808) at R² = 0.9811 (Adj 0.9799)!",
            "unstable VIF=15.19 twin split (+12.39 vs +2,146.95).\nWorked Walkthrough: Scaled Lasso (α=11.94) zeros noisy clutter, beating Ridge (0.9809) & ElasticNet (0.9808) at R²=0.9811 (Adj 0.9802)!",
        ),
        (
            "Exact distinction: Both Ridge & Lasso shrink weights, ONLY Lasso (L1 penalty) drives irrelevant/redundant feature coefficients cleanly to exact 0.0!",
            "Unlike Ridge L2 (keeps all weights nonzero at $450 RMSE) and ElasticNet ($450), only L1 Lasso snaps noisy tenure/age/util to exact 0.0 and wins at R²=0.9811 ($447 RMSE, Q23).",
        ),
    ],
    17: [
        (
            "One glance at Slide 17 explains why Lasso (L1) sets weights to 0.0 while Ridge (L2) shares weight equally across collinear pairs (0.9809 R²)!",
            "Smooth circular L2 Ridge tangencies almost never land on coordinate axes (keeping all columns), whereas sharp L1 diamond corners snap redundant slopes to exact 0.0.",
        )
    ],
    19: [
        ("0.9799", "0.9802"),
        (
            "Approved for Q3/Q4 Portfolio Spend Forecasting & Interchange Reserve Planning (±$358 MAE across 1,000 cardholders).",
            "LassoCV (α=11.94) beats Ridge/ElasticNet ($450), Collinear OLS (VIF=15.19), Clean OLS ($809), and Simple OLS ($1,578)—winning R²=0.9811, RMSE=$447, WAPE=7.31%, and $1,195 max.",
        ),
    ],
    21: [
        (
            "All four residual diagnostics confirm our Lasso spend model captures systematic linearity cleanly—only pure idiosyncratic quarterly noise (±$447) remains!",
            "Unlike naive R² checks that miss curved bias or funneling variance, all 4 L.I.N.E. plots prove zero-mean residuals (-$3.66, 0.90× spread) clearing SR 11-7 validation.",
        )
    ],
    23: [
        (
            "Always raise max_iter=10000 inside Coordinate-Descent Lasso() / ElasticNet() when collinear twins (VIF = 15.19) exist so solver convergence finishes cleanly without warnings!",
            "Leaving max_iter=1000 triggers ConvergenceWarnings under VIF=15.19 collinearity, while unscaled Lasso breaks alpha fairness—StandardScaler + max_iter=10000 resolves both.",
        )
    ],
    24: [
        (
            "Ensure every team verifies Task 1 (Adj R² = 0.9361) and inspects Lasso's zeroed predictors (tenure, age, util) in Task 3.",
            "Prove in 7 minutes why Adjusted R² beats raw R², why dropping avg_monthly cures VIF=15.19 (at $809 vs $447 RMSE cost), and why Lasso zeroes 3 noisy columns—solutions on Slide 25.",
        )
    ],
    25: [
        (
            "All four mathematical checks reconcile 100% cleanly across manual algebra and scikit-learn output.",
            "Reconciled checks confirm Adj R² (0.9361), VIF drop below 10 without avg_monthly, Lasso's 3 zeroed columns (vs Ridge keeping all 9), and 91.4% max-error drop ($13,901 → $1,195).",
        )
    ],
    26: [
        (
            "Every regression scorecard submitted to Apex Treasury & Finance passes all 6 checks above.",
            "Reject raw R² bloat, MSE squared units, MAPE on $0 accounts, collinear OLS weights, and y_test clipping—pass all 6 regression governance gates before Finance sign-off.",
        )
    ],
    28: [
        (
            "Continuous target (next_quarter_spend dollars) → Regression (R², RMSE, MAE). Binary target (GoodBad 0/1) → Classification in Mod 6 (ROC-AUC, Recall, Precision)!",
            "Continuous spend targets minimize SSR/MSE (graded by R², Adjusted R², RMSE, MAE, WAPE)—never Accuracy or ROC-AUC, which apply strictly to binary Classification (Q22).",
        )
    ],
    29: [
        (
            "L1 Lasso = Zeroes!  |  L2 Ridge = Smooth Shrink!  |  ElasticNet = Blend (l1_ratio)!",
            "Unlike L2 Ridge (shrinks without zeroing) or unscaled penalties, L1 Lasso diamond geometry snaps redundant weights to 0.0 and wins Apex at α=11.94 (Q23).",
        )
    ],
    31: [
        (
            "Notice how Clean OLS owns statistical inference while Lasso (α=11.94) owns production forecast precision—mature analytics teams know BOTH roles!",
            "Never force one regression model to do both jobs: reject Collinear OLS completely, use Clean OLS ($809) for causal elasticities, and deploy LassoCV ($447) for CFO forecasting.",
        )
    ],
    32: [
        (
            "From Module 1's $71,241.86 baseline fee pool, our ML pipeline forecasts next-quarter interchange (~$94.8K) within <0.3% portfolio uncertainty!",
            "Unlike individual card MAPE (10.76%), unbiased Lasso errors cancel across 200 test cards to 0.07% interchange error ($18,119.22 vs $18,105.68)—143.8× tighter than MAPE!",
        )
    ],
    33: [
        (
            "Notice high utilization (>75%) hurts BOTH mandates simultaneously: it shrinks next_quarter_spend (CFO losses) AND predicts defaults (CRO losses)!",
            "Unlike unstandardized OLS coefficients warped by dollar scale, standardized Lasso slopes compare drivers directly—exposing utilization (>75%) as a dual CFO-CRO drag.",
        )
    ],
    34: [
        (
            "One C-suite mandate solved (CFO); two critical mandates remain (CRO Default Risk in Module 6 and CMO Personas + PSI in Module 7)!",
            "Module 5 proved why LassoCV + RMSE + WAPE beats Simple/Collinear OLS and raw MAPE; next Module 6 swaps squared dollar loss for 33.3× asymmetric default costs.",
        )
    ],
    35: [
        (
            "Quick warm-up: At Apex Bank, approving a Bad account costs $5,000 (FP) while blocking a Good payer loses $150 (FN)—can accuracy (0.50 default cutoff) optimize P&L? NO!",
            "Module 6 leaves continuous RMSE/R² behind—under $5,000 FP vs $150 FN asymmetry, blind Classification Accuracy fails catastrophically vs ROC-AUC + 0.80 cost cutoffs.",
        )
    ],
    38: [
        (
            "In CI/CD test suites for banking models, elevate ConvergenceWarning to an exception or assert model.n_iter_ < model.max_iter!",
            "Closed-form Normal Equations O(p³) break when p is huge or XᵀX is nearly singular; Coordinate Descent scales cleanly once StandardScaler and max_iter=10000 prevent stalls.",
        )
    ],
    40: [
        (
            "Passing .fit(cov_type='HC3') in Statsmodels costs zero accuracy penalty and guarantees valid inference even if residual spreads vary subtly across NovaPay tiers!",
            "Naive OLS standard errors assume constant homoscedastic variance and shrink p-values falsely under heteroscedasticity—use HC3 robust SEs instead for valid inference.",
        )
    ],
    41: [
        (
            "Regulators distinguish Out-of-Sample (n=200 random customers same quarter) from Out-of-Time (future macro quarter)—ALWAYS ship OOT backtests before multi-year deployment!",
            "Random 80/20 splits leak holiday seasonality across longitudinal multi-year series—enforce chronological TimeSeriesSplit Out-of-Time backtesting under SR 11-7 instead.",
        )
    ],
    44: [
        (
            "$6,496",
            "$6,566",
        ),
        (
            "Separating forecasting precision (Lasso) from causal inference (Clean OLS) prevents compromising either accuracy or policy transparency!",
            "Reject Collinear OLS ($450, broken p-values) outright—pair Clean OLS ($809) for causal elasticities with LassoCV ($447) for CFO forecasting rather than compromising either goal.",
        ),
    ],
    47: [
        (
            "Setting explicit quarterly RMSE ($500), Mean Bias (±$50), and PSI (0.10/0.25) alerts completes SR 11-7 lifecycle governance.",
            "Relying solely on training R² hides post-launch macro drift—quarterly holdout RMSE (<$500), Mean Bias (±$50), and PSI (>0.25) triggers catch degradation early.",
        )
    ],
    48: [
        (
            "Bookmark Slide 48 alongside Module 5 Code Walkthroughs—connects math notation straight to CFO forecasting terminology.",
            "Distinguish WAPE vs MAPE, Adjusted R² vs raw R², L1 vs L2 shrinkage, and VIF vs target correlation so Finance and Data Science stay aligned.",
        )
    ],
    49: [
        (
            "Challenge everyone to lock all 6 answers mentally in 90 seconds before revealing Slide 50!",
            "Drill every regression contrast cold—Adjusted R² vs R², RMSE vs MAE, L1 vs L2, VIF=15.19 vs R²=0.9809, and scaling before Lasso—before checking Slide 50.",
        )
    ],
    5: [
        (
            "Collinear OLS (0.9809) looks great UNTIL you inspect its unstable VIF=15.19 weights! Lasso (L1, α=11.94) wins EVERY primary metric (R² 0.9811, RMSE $447, MAE $358, Max $1,195) cleanly!",
            "Reject Collinear OLS despite 0.9809 R² (VIF=15.19 breaks weights) and Simple OLS ($13,901 max miss)—LassoCV (L1, α=11.94) beats Ridge/ElasticNet ($450) across R² (0.9811), RMSE ($447), and WAPE (7.31%)!",
        ),
    ],
}

MOD5_S05_TABLE_CELL_FIXES = [
    (2, 6, "$6,496", "$6,566"),
    (3, 4, "$360", "$359"),
    (3, 5, "10.76%", "10.78%"),
    (4, 0, "4. Ridge Regression (L2, alpha=0.01, scaled)", "4. RidgeCV (L2, α=0.01, scaled)"),
    (4, 1, "0.9799", "0.9809"),
    (4, 2, "0.9788", "0.9799"),
    (4, 4, "$360", "$359"),
    (5, 0, "5. Lasso Regression (L1, alpha=11.94, scaled) ★", "5. LassoCV (L1, α=11.94, scaled) ★"),
    (5, 2, "0.9799", "0.9802"),
    (6, 0, "6. ElasticNet (L1+L2, alpha=0.1, l1=0.5)", "6. ElasticNetCV (α=0.01, l1=0.95)"),
    (6, 2, "0.9751", "0.9799"),
    (6, 4, "$382", "$359"),
]

MOD5_NOTES_UPDATES = {
    1: (
        "Supervised Regression",
        "Welcome to Day 2, Hours 9 and 10, where we launch Module 5 of our NovaPay and Apex National Bank analytics program: Supervised Regression and Regularization in the 05_Spend_Forecasting_Regression notebook. Rather than running discrete classification or throwing unscaled trees at continuous Q2 spend, we build an auditable penalized linear pipeline over Module 4's leak-free 17-column feature matrix.\n\n"
        "Everything we build stands directly on Module 4's preprocessing discipline, where 9 bureau missing values were imputed at 26.83% and 10 spend outliers were capped via Tier-Aware P99 Winsorization at $13,899. Instead of accepting single-variable Simple OLS at R² = 0.7643 ($1,578 RMSE and $13,901 worst miss), we quantify each architectural upgrade across our 200-cardholder holdout vault.\n\n"
        "Adding six clean drivers jumps Clean Multiple OLS to R² = 0.9380 ($809 RMSE and $6,566 Max Error), yet still discards unclipped signal carried by avg_monthly_spend. Conversely, dumping all nine predictors into unregularized Collinear OLS explodes VIF to 15.19 and breaks slope interpretability.\n\n"
        "Scaled L1 LassoCV at alpha = 11.94 resolves both failure modes, beating Ridge and ElasticNet ($450 RMSE) to win at R² = 0.9811, Adjusted R² = 0.9802, $447 RMSE, $358 MAE, 7.31% WAPE instead of fragile MAPE, and a $1,195 Max Error ceiling across Q21 through Q23."
    ),
    2: (
        "Regression Blueprint",
        "Our two-hour Module 5 roadmap moves methodically through four 30-minute engineering blocks, connecting econometric theory directly to Certification Competencies Q21, Q22, and Q23. Rather than choosing a regression pipeline by raw R² alone, every block pairs our selected mathematical instrument against the exact shortcut or trap it defeats.\n\n"
        "In Block 1, during the first 30 minutes, we seal our untouched 200-cardholder holdout vault at seed=42 and contrast single-feature Simple OLS (R² = 0.7643, $1,578 RMSE, $13,901 max miss) against Clean Multiple OLS (R² = 0.9380, $809 RMSE, $6,566 max miss) and unstable Collinear OLS at VIF = 15.19.\n\n"
        "In Block 2, from minutes 30 to 60, we demonstrate why Finance pairs RMSE ($447) with MAE ($358) rather than unreadable MSE, why dollar-weighted WAPE (7.31%) eliminates small-denominator MAPE traps (10.76%), and why Adjusted R² beats raw R² to stop deadweight column bloat for Q21 and Q22.\n\n"
        "In Block 3 and Block 4, we contrast L1 Lasso's diamond feature selection against L2 Ridge shrinkage and ElasticNet blending for Q23, verify Federal Reserve SR 11-7 L.I.N.E. residual diagnostics, and convert Champion LassoCV's $447 RMSE into plus or minus $8.27 per-card interchange certainty."
    ),
    3: (
        "Master Benchmark",
        "Before we unpack closed-form OLS equations and regularization penalties, our Module 5 CFO Champion diagnostic shows why scaled L1 LassoCV at alpha = 11.94 earns production deployment over both unregularized baselines and alternative penalties across 200 unseen test accounts. On the left scatter plot, predicted next-quarter spend hugs the ideal 45-degree Actual equals Predicted diagonal from $500 Dormant cards past $15,000 Infinite VIPs at R² = 0.9811, Adjusted R² = 0.9802, and $447 RMSE.\n\n"
        "On the right diagnostic panel, residuals—actual minus predicted spend—stay centered cleanly around zero without funneling megaphone spread (maintaining a 0.90x upper-to-lower standard deviation ratio) or extreme quadratic bursts. Unlike Simple OLS ($13,901 maximum miss) and Clean Multiple OLS ($6,566 worst miss), LassoCV caps worst single-card error at just $1,195.\n\n"
        "Unlike unregularized Collinear OLS, which scores 0.9809 R² while suffering unstable VIF = 15.19 weight splits between spend twins, L1 regularization delivers stability without losing VIP tail accuracy. And unlike RidgeCV or ElasticNetCV ($450 RMSE), Lasso zeros noisy demographic columns cleanly.\n\n"
        "Backed by Module 4's P99 Winsorization ($13,899) and train-only StandardScaler, this balanced residual cloud builds immediate executive trust before we inspect the full six-model table."
    ),
    6: (
        "72% Forecast Error",
        "Graphing our six-model progression visually demonstrates why combining domain feature engineering with scaled L1 regularization defeats simpler regression baselines on Treasury reserve risk. Expanding from one trailing spend column to six clean drivers lifts holdout R² from 0.7643 to 0.9380, and regularizing all nine predictors with LassoCV pushes explained variance to 0.9811.\n\n"
        "Even more decisive for balance-sheet safety is how error tails collapse across the right panel compared with unregularized alternatives. Test RMSE drops 71.7% overall, plunging from $1,578 in Simple OLS to $809 in Clean Multiple OLS and down to $447 in Champion LassoCV—beating both RidgeCV and ElasticNetCV at $450.\n\n"
        "Typical per-card MAE simultaneously shrinks from $817 to $532 and $358, while worst-case single-card error plummets 91.4% from Simple OLS's $13,901 miss through Clean Multiple OLS's $6,566 miss all the way down to $1,195 under Champion LassoCV.\n\n"
        "Relying on Simple OLS leaves Treasury exposed to five-figure per-account surprises, whereas Clean Multiple OLS drops unclipped VIP signal ($6,566 max miss); only scaled LassoCV seals both R² leadership and tight tail protection simultaneously."
    ),
    8: (
        "Clean Multiple OLS",
        "Advancing from single-predictor Simple OLS to six clean predictors—prior clean spend, annual income, credit limit, cross-border spend share, trailing late payments, and tenure months—lifts holdout R² to 0.9380, Adjusted R² to 0.9361, and slashes RMSE by 48.7% from $1,578 down to $809.\n\n"
        "Building Clean Multiple OLS requires explicitly rejecting the collinear nine-feature kitchen-sink design right away. Deliberately withholding avg_monthly_spend—our r = +0.999 collinear twin flagged in Module 3—keeps every Variance Inflation Factor well below 10.0 so matrix inversion remains well-conditioned.\n\n"
        "Why maintain Clean Multiple OLS alongside Champion LassoCV rather than deploying just one equation? Unlike shrunk L1 weights or unstable Collinear OLS splits (VIF = 15.19), Clean Multiple OLS yields unbiased ceteris paribus partial elasticities where every feature stays significant at p <= 0.0463: +$0.41 per dollar of clean prior spend, +$18.61 per $1,000 income, nearly +$0.10 per limit dollar, and +$57.68 per cross-border percent.\n\n"
        "Conversely, Clean Multiple OLS still misses up to $6,566 because excluding avg_monthly_spend omits unclipped VIP velocity—explaining cleanly why Treasury deploys LassoCV for forecasting ($447 RMSE) while Credit Policy cites Clean OLS for marginal causal policy elasticities."
    ),
    10: (
        "Adjusted R²",
        "Certification Question Q21 tests a critical econometric guardrail: between raw R² and Adjusted R², which metric explicitly penalizes adding irrelevant predictors to a regression model? Adjusted R² is always the right choice over raw R².\n\n"
        "Raw R², defined as one minus Sum of Squared Residuals divided by Total Sum of Squares, suffers a mathematical flaw that tricks careless analysts. Appending random coin-flip noise or customer eye color columns to OLS can never reduce raw training R², because ordinary least squares can zero useless slopes or exploit chance noise to nudge SSR slightly downward.\n\n"
        "Adjusted R² rejects raw R² bloat by scaling unexplained variance through degrees of freedom: one minus [(1 - R²) times (n - 1) divided by (n - p - 1)]. Adding an uninformative predictor shrinks denominator n - p - 1, forcing Adjusted R² downward unless the variable reduces error faster than random noise.\n\n"
        "Across Apex's 200-card holdout, Simple OLS edges from 0.7643 to 0.7631 Adjusted R², Clean Multiple OLS tightens from 0.9380 to 0.9361 across six predictors, and Champion LassoCV holds a razor-thin gap from 0.9811 down to 0.9802—proving unlike bloated baselines that every retained feature earns its statistical seat."
    ),
    11: (
        "MAE, RMSE",
        "Choosing how to express dollar forecast errors in Treasury memos requires understanding why MSE is rejected for executive reporting and why RMSE plus MAE outperform single-metric summaries. While OLS optimizes Sum of Squared Residuals mathematically for smooth convexity, raw MSE on Champion LassoCV prints near 200,000 squared dollars—an unreadable unit unsuitable for board decks.\n\n"
        "Taking the square root restores executive currency at $447 RMSE alongside $358 MAE and $1,195 Max Error. Critically, MAE treats ten $100 errors identically to one $1,000 error, whereas RMSE squares residuals before averaging—penalizing a $1,000 miss four times as heavily as a $500 miss so catastrophic VIP deviations never hide behind median-like typical error.\n\n"
        "Tracking the RMSE-to-MAE ratio acts as an instant outlier radar compared against MAE alone: Simple OLS widens that ratio to 1.93x ($1,578 versus $817) because extreme spenders trigger a $13,901 max miss, whereas Champion LassoCV compresses the ratio down to 1.25x ($447 versus $358).\n\n"
        "Reporting RMSE ($447), MAE ($358), and Max Error ($1,195) together gives Finance both typical accuracy and tail safety—outperforming un-winsorized MSE and naive MAE-only scorecards."
    ),
    16: (
        "Regularization Bake-Off",
        "Certification Question Q23 pits Scikit-Learn's three penalized linear models—Ridge (L2), Lasso (L1), and ElasticNet—against unregularized OLS when collinear inputs collide. Rather than dropping informative variables manually like Clean Multiple OLS (costing 4.3 R² points), all three add an alpha penalty inside a StandardScaler Pipeline so unit differences never distort shrinkage.\n\n"
        "Ridge Regression applies an L2 squared penalty—alpha times the sum of squared weights—shrinking collinear spend twins harmoniously while retaining every noisy column at slightly nonzero slopes. On Apex, RidgeCV (alpha = 0.01) steadies weights cleanly at R² = 0.9809, Adjusted R² = 0.9799, and RMSE = $450, tying Collinear OLS accuracy with stable coefficients.\n\n"
        "ElasticNetCV blends L1 and L2 penalties via l1_ratio, yet at alpha = 0.01 and l1_ratio = 0.95 still retains redundant clutter and finishes at R² = 0.9808, Adjusted R² = 0.9799, and $450 RMSE.\n\n"
        "Lasso Regression alone imposes an L1 absolute penalty whose sharp geometry snaps tenure_months, age, and credit_utilization_pct to exact $0.00—eliminating noise instead of keeping deadweight, winning at alpha = 11.94 with R² = 0.9811, Adjusted R² = 0.9802, $447 RMSE, $358 MAE, 7.31% WAPE, and $1,195 Max Error."
    ),
    17: (
        "Zeroes Features",
        "Convincing Model Validation teams why L1 Lasso performs automatic variable selection while L2 Ridge leaves every noisy variable alive comes directly from convex constraint geometry rather than complex calculus. Both estimators wrap elliptical OLS Sum of Squared Residuals contours around a constrained weight budget centered at the origin.\n\n"
        "Under Ridge's L2 budget, w1 squared plus w2 squared less than or equal to t traces a completely smooth Euclidean circle with zero corners. As expanding loss ellipses expand until touching that round perimeter, tangency almost never lands squarely on a coordinate axis, explaining why RidgeCV (0.9809 R², $450 RMSE) blends collinear twins without ever eliminating weak variables.\n\n"
        "Flipping to Lasso's L1 constraint, sum of absolute weights less than or equal to t forms a rotated diamond whose sharp vertices stab directly along each axis where one coefficient equals exact zero. Expanding OLS ellipses routinely strike a diamond corner sitting right on the axis, snapping weak slopes strictly to 0.0.\n\n"
        "Unlike greedy stepwise loops or dense L2 Ridge vectors that dilute governance clarity, L1 diamond geometry hands Apex an auditable six-driver champion automatically."
    ),
    19: (
        "Champion Architecture",
        "Putting every holdout benchmark side by side proves why scaled L1 LassoCV at alpha = 11.94 outperforms all five alternatives as Apex National Bank's CFO Spend Forecasting Champion. Across 200 completely isolated test cardholders, Champion Lasso delivers number-one Test R² at 0.9811 alongside number-one Adjusted R² at 0.9802—proving strong predictive power with compact feature discipline.\n\n"
        "Compared against naive baselines, Lasso slashes RMSE by 71.7% versus Simple OLS ($1,578 down to $447) and by 44.7% versus Clean Multiple OLS ($809 down to $447). Compared against Collinear OLS (VIF = 15.19), RidgeCV ($450 RMSE), and ElasticNetCV ($450 RMSE), Lasso achieves both lowest prediction error and automatic zeroing of tenure_months, age, and credit_utilization_pct.\n\n"
        "Tail and portfolio dollar safety also lead cleanly: typical MAE drops to $358, dollar-weighted WAPE beats equal-weighted MAPE cleanly at 7.31% versus 10.76%, and worst-case single-account miss drops by over 91% from $13,901 down to $1,195.\n\n"
        "Bundled inside a zero-leakage Pipeline combining SimpleImputer, StandardScaler, OneHotEncoder, and Lasso(alpha=11.94), our champion clears Federal Reserve SR 11-7 L.I.N.E. residual verification."
    ),
    24: (
        "Regression Challenge",
        "Our seven-minute hands-on Regression Challenge in Cell 9 verifies by hand algebra and in Python why our diagnostic formulas reject shortcut metrics across four concrete engineering checks. Instead of treating Scikit-Learn outputs as black-box scores, you reconstruct every complexity penalty, inflation factor, L1 constraint, and holdout tail ceiling directly.\n\n"
        "In Task 1, compute Adjusted R² manually on Clean Multiple OLS using holdout R² = 0.9380, n = 200 unseen test accounts, and p = 6 active predictors—confirming how one minus [(1 - 0.9380) times 199 divided by 193] yields 0.9361 rather than unpenalized R² inflation.\n\n"
        "In Task 2, drop collinear avg_monthly_spend and recompute Statsmodels variance_inflation_factor values to prove every remaining input drops below 10.0 unlike VIF = 15.19 Collinear OLS. In Task 3, extract pipe_lasso.named_steps['m'].coef_ to verify why L1 Lasso snaps tenure_months, age, and credit_utilization_pct to exact 0.00 whereas L2 Ridge keeps all coefficients nonzero.\n\n"
        "Finally, Task 4 compares holdout max_error between Simple OLS ($13,901) and Champion Lasso ($1,195)—isolating exactly which high-limit VIP profiles triggered Simple OLS's worst five-figure miss."
    ),
    25: (
        "Lab Solutions",
        "All four hands-on calculations from Cell 9 reconcile cleanly at seed=42, proving across hand algebra and Python why Champion LassoCV outperforms simpler or denser regression alternatives. In Task 1, Clean Multiple OLS steps down from 0.9380 raw R² to exact 0.9361 Adjusted R², reflecting a -0.0019 degrees-of-freedom check that penalizes deadweight column bloat.\n\n"
        "In Task 2, removing avg_monthly_spend resolves the VIF = 15.19 collinearity alarm immediately—capping remaining inflation at credit_limit (8.90) versus age (1.20)—giving Credit Policy reliable ceteris paribus elasticities even though holdout RMSE relaxes from $447 to $809 ($6,566 max miss).\n\n"
        "In Task 3, inspecting scaled LassoCV at alpha = 11.94 shows why L1 beats RidgeCV ($450 RMSE): three noisy columns shrink to exact $0.00 while six genuine spend drivers survive, led by avg_monthly_spend (+$2,148.10), annual_income_k (+$620.32), and credit_limit (+$544.76), sweeping R² = 0.9811, Adjusted R² = 0.9802, $447 RMSE, $358 MAE, 7.31% WAPE, and 10.76% MAPE.\n\n"
        "In Task 4, worst holdout miss drops 91.4% from $13,901 (Simple OLS) and $6,566 (Clean OLS) down to just $1,195 under Champion LassoCV—safeguarding quarterly reserve forecasts."
    ),
    28: (
        "Q22",
        "Certification Question Q22 connects what Ordinary Least Squares minimizes algebraically during fitting with why continuous dollar regression demands a distinct metric toolkit instead of classification Accuracy or bare single-number error scores. OLS fits beta slopes by minimizing Sum of Squared Residuals SSR—mathematically identical to minimizing Mean Squared Error—giving severe misses quadratic sensitivity over linear MAE.\n\n"
        "When reporting continuous spend accuracy to Finance committees, we reject raw MSE (nearly 200,000 squared dollars) and track four complementary dimensions: R² (0.9811) and Adjusted R² (0.9802) for explained variance, RMSE ($447) in executive dollars to catch VIP outliers, MAE ($358) for typical error, and dollar-weighted WAPE (7.31%) rather than $0-fragile MAPE (10.76%).\n\n"
        "Equally critical for Q22 is rejecting Module 6 classification metrics—Accuracy, Confusion Matrix, Precision, Recall, or ROC-AUC—whenever predicting continuous dollar targets like next_quarter_spend, keeping classification metrics strictly reserved for discrete GoodBad default modeling.\n\n"
        "Distinguishing SSR minimization from executive RMSE/MAE and WAPE versus classification thresholds secures Certification Question Q22 completely."
    ),
    29: (
        "Q23",
        "Certification Question Q23 contrasts Ridge (L2) and Lasso (L1) regularization head-to-head, clarifying structurally why L1 delivers embedded feature selection instead of leaving correlated predictors intact like L2. Both penalties tame multicollinearity and variance bloat by adding an alpha complexity penalty onto OLS Sum of Squared Residuals inside a mandatory StandardScaler Pipeline.\n\n"
        "Ridge adds an L2 squared Euclidean penalty—alpha times the sum of squared weights—creating a completely smooth circular budget with zero axis corners. Consequently, RidgeCV at alpha = 0.01 shrinks collinear spend twins smoothly without setting any coefficient to exact zero, scoring R² = 0.9809, Adjusted R² = 0.9799, and RMSE = $450.\n\n"
        "ElasticNetCV blends both penalties via l1_ratio, yet at alpha = 0.01 and l1_ratio = 0.95 still scores $450 RMSE and retains noisy columns. Unlike Ridge and ElasticNet, Lasso's L1 Manhattan penalty—alpha times the sum of absolute weights—forms pointed diamond corners sitting directly along coordinate axes.\n\n"
        "Striking an axis vertex snaps tenure_months, age, and credit_utilization_pct cleanly to exact $0.00, letting LassoCV at alpha = 11.94 beat alternatives at R² = 0.9811, Adjusted R² = 0.9802, $447 RMSE, $358 MAE, and $1,195 Max Error."
    ),
    32: (
        "$447-RMSE",
        "Every modeling choice in Module 5 culminates in direct CFO P&L certainty, proving why unbiased error cancellation in Champion Lasso beats both Simple OLS ($1,578 RMSE) and fragile individual-account MAPE (10.76%). Across Apex's 1,000-account portfolio, average spend climbs from $3,850.91 trailing actuals ($3,850,911.53 gross volume) to $5,121.74 next quarter—pushing 1.85% interchange revenue from $71,241.86 to roughly $94,752.\n\n"
        "Multiplying Champion Lasso's per-card RMSE of $447 by 1.85% narrows single-card fee uncertainty to just plus or minus $8.27—compared against nearly $29.19 per-card uncertainty under Simple OLS. Across 1,000 independent accounts, symmetric zero-mean residuals cancel by root-N (31.6x), compressing aggregate interchange uncertainty down to plus or minus $262 (under 0.3% of $94,752).\n\n"
        "Live Cell 9 holdout reconciliation confirms why WAPE (7.31%) reflects Treasury reality far better than unweighted MAPE (10.76%): across 200 unseen cards, actual Q2 spend ($978,685.22; $18,105.68 interchange) versus Lasso predictions ($979,417.53; $18,119.22) yields a microscopic 0.07% aggregate error.\n\n"
        "Achieving 143.8x tighter macro accuracy than 10.76% per-card MAPE marks the CFO forecasting mandate solved."
    ),
    41: (
        "Out-of-Time",
        "Under Federal Reserve SR 11-7 validation standards, choosing between a cross-sectional random split and a chronological Out-of-Time backtest depends completely on panel structure rather than convenience. On Apex's 1,000-card modeling file, every row shares the exact same Q1 trailing snapshot predicting Q2 spend with zero future macro overlap—making an 80/20 random customer split (n = 200 unseen accounts) valid for cross-sectional generalization.\n\n"
        "Applying that exact same random 80/20 split to a longitudinal multi-quarter warehouse such as our 24-month monthly_portfolio_df causes severe temporal leakage. Shuffling calendar rows lets Q4 holiday shopping surges and interest-rate shifts leak backward into Q3 training folds, creating falsely optimistic R² scores that collapse in production.\n\n"
        "For longitudinal banking panels, banks must reject random shuffles in favor of chronological Out-of-Time walk-forward validation via TimeSeriesSplit: fitting strictly on earlier windows like January through September 2025, tuning alpha on October through December 2025, freezing StandardScaler statistics, and scoring strictly on unseen 2026 quarters.\n\n"
        "Pairing cross-sectional customer generalization with Out-of-Time regime stress tests keeps quarterly reserve models resilient against inflation and credit shifts."
    ),
    49: (
        "Regression Drills",
        "Before revealing Slide 50's answer key, test your mastery across six 15-second comparative drills—verifying not only each right metric or penalty, but why tempting shortcuts fail under Model Risk audit. Question A challenges Q21: if ten random coin-flip columns enter OLS, raw training R² never drops, so which degrees-of-freedom metric exposes the deadweight bloat?\n\n"
        "Question B contrasts Q22 loss objectives against reporting metrics: OLS minimizes Sum of Squared Residuals (SSR / MSE), so why reject unreadable MSE in executive memos and pair RMSE ($447) with MAE ($358) and dollar-weighted WAPE (7.31%) instead of small-denominator MAPE?\n\n"
        "Question C targets Q23 geometry: why do sharp L1 diamond corners in Lasso zero redundant features automatically while Ridge's smooth L2 circle shrinks correlated slopes smoothly without ever hitting 0.0?\n\n"
        "Question D checks Champion LassoCV's exact holdout proof (R² = 0.9811, Adjusted R² = 0.9802, $447 RMSE, alpha = 11.94) over Ridge and ElasticNet ($450); Question E contrasts R² = 0.9809 weight instability at VIF = 15.19 versus Clean OLS ($809); and Question F probes why unscaled Lasso fails without StandardScaler across $40,600 limits and 0-to-3 late payments."
    ),
}

MOD6_BODY_PATCHES = {
    1: [
        (
            "One $5,000 FP default wipes out $270,270 of spend! Raising Logistic threshold p>=0.50 → 0.80 lifts Bad Recall 66.2% → 85.7% and cuts expected holdout loss 53.0% ($70,350 saved)!",
            "Under $5,000 FP vs $150 FN asymmetry, blind Accuracy fails—LogReg (0.8478 AUC) + 0.80 cutoff beats unpruned trees (68.8%) and slashes loss 53.0% ($132,850 → $62,500) with ECOA clarity!",
        )
    ],
    2: [
        (
            "Classifier Bake-Off (S3–S7) → Cutoff Loss Cut −53.0% (S9–S11) → Depth-15 Overfit Rescue (S14–S15) → SR 11-7/ECOA & NB06 Lab (S20–S25, S33).",
            "LogReg vs Trees Bake-Off (S3–S7) → Why ROC-AUC + Loss Cut Beats Accuracy (S8–S11) → Depth-15 Overfit Rescue (S12–S17) → ECOA, Bayes Prior & Lab (S18–S25).",
        )
    ],
    3: [
        (
            "Left: Logistic Regression wins highest ROC-AUC (0.8478) vs Random Forest (0.8180) vs Unpruned DT collapse (0.6593). Right: Raising cutoff p>=0.50→0.80 slashes expected loss $132.8K→$62.5K!",
            "Logistic Regression beats Random Forest (0.8478 vs 0.8180 AUC) and Unpruned DT (0.6593), while shifting cutoff 0.50 → 0.80 beats naive 0.50 by cutting loss 53.0% ($132.8K → $62.5K)!",
        )
    ],
    5: [
        (
            "Even Champion Logistic Regression (0.50 default) still approves 26 Bad accounts ($130K charge-offs)! Hour 2 raises cutoff to 0.80 to slash those 26 down to 11!",
            "Reject Unpruned DT (100%→68.8% overfit) and never stop at sklearn's 0.50 cutoff (still 26 FPs = $130K loss)—LogReg wins ROC-AUC (0.8478) and cuts FPs to 11 at p>=0.80!",
        )
    ],
    7: [
        (
            "Left: Sigmoid maps z continuously into [0,1]. Right: Approving Bad costs $5,000 vs declining Good loses $150 → Optimal threshold shifts 0.50 → 0.80, slashing holdout loss -53.0% ($132,850 → $62,500)!",
            "Blind 0.50 cutoffs treat $5,000 FP and $150 FN equally ($132,850 loss); Sigmoid probability ranking lets cutoff 0.80 slash loss 53.0% ($62,500) without retraining weights!",
        )
    ],
    8: [
        (
            "Exam Rule: What primary metric evaluates a binary classifier's overall ranking power across ALL probability thresholds (paired with Confusion Matrix / Recall)? ROC-AUC!",
            "Reject bare Accuracy under 33.3× asymmetry (an 'All Good' rule hits 69.2% Accuracy & catches 0 defaults!)—pair threshold-free ROC-AUC (0.8478) with Confusion Matrix Bad Recall (Q25).",
        )
    ],
    9: [
        (
            "p>=0.50: 51 TN + 154 TP = 82.0% Acc, 26 FP (-$130K) + 19 FN (-$2,850) = $132,850  |  p>=0.80: 66 TN + 123 TP = 75.6% Acc, 11 FP (-$55K) + 50 FN (-$7,500) = $62,500!",
            "Accuracy Paradox: p>=0.80 drops raw Accuracy (82.0% → 75.6%) yet cuts FPs 26→11 (-$75K) vs +31 FNs ($4,650), slashing net loss 53.0% ($132,850 → $62,500)!",
        )
    ],
    10: [
        (
            "Approve cleanly at p >= 0.80 ($62,500 loss); route borderline [0.50, 0.80) applicants into reduced starter credit lines or human underwriting review!",
            "Pure Bayes break-even (97.1%) starves bank growth, while naive 0.50 loses $132,850—tri-lane gating (>=0.80 auto-approve, 0.50–0.80 starter/review, <0.50 decline) saves $70,350!",
        )
    ],
    12: [
        (
            "Decision Trees evaluate inequalities (spend <= $3,400) in raw dollars—multiplying all incomes by 1,000 leaves every single tree split identical!",
            "Unlike Logistic Regression (needs StandardScaler), Decision Trees are scale-invariant and capture nonlinear cliffs—yet fail catastrophically unless depth/leaf pruning stops d=15 overfitting!",
        )
    ],
    13: [
        (
            "Left: Gini 2p(1-p) peaks at 0.5 and Entropy peaks at 1.0—producing 98%+ identical trees, with Gini (default) faster without logarithms! Right: Utilization & Late12m dominate splits.",
            "Gini and Entropy agree on 98%+ of splits; sklearn defaults to Gini because skipping logarithms speeds search—though GridSearchCV lets CV pick Entropy at depth=4 on Apex.",
        )
    ],
    14: [
        (
            "Unpruned Tree grows depth=15 with 129 tiny leaves (some holding 1–2 training quirks!), scoring 100.0% Train yet collapsing to 68.8% Test (AUC 0.6593)—worse than naive heuristics!",
            "Never ship a model based on 100.0% Train Accuracy: unpruned depth=15 (129 leaves) memorizes noise and collapses 31.2 pts to 68.8% Test (0.6593 AUC, 32 FPs = $160K loss)!",
        )
    ],
    15: [
        (
            "Key regularization controls curing Decision Tree overfitting: cap max_depth (d=4), raise min_samples_leaf (>= 10–20), or tune ccp_alpha cost-complexity pruning!",
            "Instead of hand-picking max_depth on X_test (leakage!), 5-fold GridSearchCV (scoring='roc_auc') cuts leaves 129 → 12 at d=4, lifting Test Acc +7.2 pts (76.0%) and AUC +0.1266 (0.7859, Q26).",
        )
    ],
    17: [
        (
            "Setting n_estimators=200, max_depth=6 gives enough depth to learn CreditHistory × Utilization × Late12m interactions while ensemble averaging suppresses noise.",
            "A single tree swings with bootstrap samples, whereas Bagging + max_features='sqrt' across 200 depth-6 trees breaks correlation and slashes the train-test gap from 31.2 pts down to 2.4 pts!",
        )
    ],
    18: [
        (
            "Higher complexity doesn't automatically win banking scorecards! Logistic Regression on well-engineered Module 4 ratios wins BOTH top ROC-AUC (0.8478) AND SR 11-7 simplicity!",
            "Despite Random Forest's 200 trees, Logistic Regression wins ROC-AUC (0.8478 vs 0.8180), PR-AUC (0.9123 vs 0.9064), Brier (0.1367 vs 0.1476), and 0.80 P&L ($62.5K vs $84.9K)!",
        )
    ],
    19: [
        (
            "Setting stratify=y guarantees exact 69.2% Good / 30.8% Bad (173 Good / 77 Bad) class balance inside n=250 holdout so benchmark comparisons stay invariant!",
            "Unstratified splits distort default counts across folds, and scaling before splitting leaks X_test—stratify=y plus train-only Pipeline scaling preserves exact 69.2/30.8 parity.",
        )
    ],
    20: [
        (
            "Whether using exact Logistic βᵢ · (xᵢ - μᵢ) contributions OR TreeSHAP on Random Forests, rank the top 3 negative drivers per declined applicant to populate automated ECOA letters!",
            "Opaque 'AI score = 0.42' denials violate ECOA Reg B; standardized LogReg delivers exact βᵢ·zᵢ reasons natively without sampling noise (unlike black-box ensembles needing TreeSHAP).",
        )
    ],
    21: [
        (
            "Any time risk models train on oversampled/70-30 defaults, apply Bayes prior-odds offset before setting dollar cutoff thresholds in live portfolios!",
            "Training on 97/3 prime data makes naive classifiers miss 100% of defaults, while shipping raw 70/30 odds over-reserves capital—Bayes prior-odds shift (+2.1350) fixes reserves while keeping 0.8478 AUC!",
        )
    ],
    22: [
        (
            "Always np.clip(p_raw, 1e-6, 1 - 1e-6) inside log-odds / odds transformations so exact 0.0 or 1.0 leaf scores never trigger division by zero!",
            "Uncapped 0.0 or 1.0 tree leaf probabilities crash log-odds formulas with ZeroDivisionError—np.clip(..., 1e-6, 1-1e-6) protects prior-odds shifts cleanly.",
        )
    ],
    23: [
        (
            "If a tired analyst confuses P(Good) with P(Default) and approves p <= 0.20, the bank approves ONLY worst defaulters—ALWAYS assert label direction via Bad Recall!",
            "Approving p <= 0.20 instead of p >= 0.80 inverts polarity and funds worst defaulters—assert clf.classes_ ordering and rising Bad Recall (66.2% → 85.7%) rather than assuming PD=1!",
        )
    ],
    24: [
        (
            "Check both numerical reconciliation AND adverse-action text generation before starting the Certification Exam checkpoints!",
            "Prove why 0.80 beats 0.50 (-53.0% loss despite lower Acc), why d=4 beats d=15 (12 vs 129 leaves), and how Bayes odds shift 0.50 → 0.894 in 10 minutes—solutions on Slide 25.",
        )
    ],
    25: [
        (
            "100% mathematical consistency across Asymmetric P&L, Tree Pruning, ECOA Explanations, and Bayesian Prior Recalibration.",
            "Verified NB06 outputs confirm 0.80 beats 0.50 ($62.5K vs $132.85K), d=4 beats d=15 (0.7859 vs 0.6593 AUC), and Bayes Δ=+2.1350 recalibrates 70/30 scores onto 95/5 books.",
        )
    ],
    27: [
        (
            "Linear Regression outputs continuous dollars ($3,851, $5,122). Logistic Regression outputs binary probabilities (0..1) via Sigmoid!",
            "Reject OLS for binary GoodBad (predicts <0 or >1); Logistic Regression maps log-odds via Sigmoid into [0,1] for binary Classification—despite the word 'Regression' (Q24)!",
        )
    ],
    28: [
        (
            "R² / RMSE / MAE belong ONLY to Regression (Q22); ROC-AUC / Recall / Precision / Confusion Matrix belong strictly to Classification (Q25)!",
            "Reject bare Accuracy under asymmetric default costs and never use R²/RMSE on 0/1 targets—pair ROC-AUC (0.8478) with Bad Recall and Confusion Matrices (Q25).",
        )
    ],
    29: [
        (
            "100.0% Train paired with 68.8% Test (31.2-pt chasm) = textbook High-Variance Overfitting cured by max_depth pruning OR Random Forest bagging!",
            "100% Train → 68.8% Test is High-Variance Overfitting (not Underfitting!)—adding more noisy depth worsens it; cure via GridSearchCV depth=4 pruning or RF bagging (Q26).",
        )
    ],
    30: [
        (
            "With Q24–Q27 conquered, 27 of 29 Certification topics are locked in—only 2 unsupervised clustering questions (Q28–Q29) remain in Module 7!",
            "Single trees collapse under variance unless pruned (d=4), whereas Bagging + max_features='sqrt' across 200 depth-6 trees breaks tree correlation to lock 82.0% Test Acc (Q27).",
        )
    ],
    31: [
        (
            "Q6.1–Q6.5 reconcile exact empirical numbers, ensemble mechanics, and Federal Reserve SR 11-7 regulatory architecture.",
            "Every bank validation drill proves why ROC-AUC + 0.80 cost gating, d=4 pruning, and ECOA log-odds beat naive accuracy and unpruned black boxes.",
        )
    ],
    32: [
        (
            "Setting up a clean Champion (LogReg) vs Challenger (RF) pipeline directly anticipates Module 7's 10% production Champion–Challenger control framework!",
            "Rather than picking an opaque Challenger over an interpretable Champion, deploy LogReg (0.8478 AUC, native ECOA) as Primary and monitor Random Forest (0.8180) in shadow mode.",
        )
    ],
    33: [
        (
            "Saving $281K per 1,000 applications protects bank capital equivalent to $14.16M in fresh card spend—without writing a single extra line of complex deep learning!",
            "Threshold tuning (0.50 → 0.80) on transparent Logistic Regression outperforms deploying uncalibrated deep ensembles—saving $281.4K per 1,000 decisions (~$15.2M equivalent spend)!",
        )
    ],
    34: [
        (
            "In Modules 5–6, algorithms learned from known historical labels (y). In Module 7, NO label y enters .fit(X)—discovering structure blindly!",
            "Modules 5–6 supervised targets (next_quarter_spend, GoodBad) yield to Module 7 Unsupervised K-Means—where passing y labels into .fit() would be fatal target cheating.",
        )
    ],
    36: [
        (
            "Deploy Slides 37–50 across this 4-hour session whenever learners finish GridSearchCV labs early or request deep SR 11-7 / ensemble coaching.",
            "Reserve Slides 37–50 explain deeper model choices: PR-AUC vs ROC-AUC on <1% fraud, Brier calibration vs raw scores, LogReg vs RF committee debates, and Reject Inference.",
        )
    ],
    37: [
        (
            "Log-Loss teaches credit models extreme humility: predicting 99% certainty on an actual defaulter hits loss far harder than predicting an honest 60%!",
            "Unlike discrete 0/1 error counts, Binary Cross-Entropy penalizes overconfident mistakes logarithmically—forcing calibrated probabilities rather than brittle hard cutoffs.",
        )
    ],
    38: [
        (
            "Keep ROC-AUC (0.8478) for standard underwriting (5%–40% defaults); add PR-AUC whenever fraud/AML base rates fall below 1%!",
            "Under 0.2% fraud rarity, 998K legitimate swipes inflate ROC-AUC to 0.99 even at 16% Precision—reject ROC-AUC alone on rare events and require PR-AUC!",
        )
    ],
    39: [
        (
            "CART loops every numeric threshold (util <= 49.5%, late <= 0.5, ...) and selects the split maximizing G_parent - Weighted_G_child!",
            "Unlike manual guesswork, CART tests every threshold greedily to maximize weighted Gini gain (0.0677 on late_payments=0 vs >=1)—requiring depth pruning to stop 129-leaf overfit.",
        )
    ],
    40: [
        (
            "Default lbfgs solver ONLY supports L2 (penalty='l2')—switch to solver='liblinear' or 'saga' whenever testing L1 sparse Logistic Regression!",
            "Default lbfgs fails with ValueError on L1 regularization—use L2 C=1.0 for stable correlated weights or switch solver='liblinear'/'saga' when sparse feature zeroing is needed.",
        )
    ],
    41: [
        (
            "Random Forest averages deep independent trees to cut Variance (Q27); Gradient Boosting adds shallow sequential trees to eliminate Bias!",
            "Unlike Random Forest bagging (cuts variance in parallel), Gradient Boosting fixes sequential errors (cuts bias) yet requires careful learning-rate/depth tuning to avoid overfitting.",
        )
    ],
    42: [
        (
            "Notice for standardized linear models, exact SHAP values reduce cleanly to βᵢ · x_scaled_i—zero approximation noise!",
            "Rather than sampling expensive KernelSHAP approximations or printing positive buffers, exact LogReg βᵢ·zᵢ filtering (<0 only) guarantees accurate, deterministic ECOA letters.",
        )
    ],
    43: [
        (
            "Never compute Expected Loss P(Default) × $5,000 using uncalibrated scores—verify calibration_curve & Brier Score alongside ROC-AUC!",
            "Ranking AUC alone cannot verify dollar Expected Loss: LogReg's top Brier (0.1367) beats RF (0.1476), pruned DT (0.1741), and unpruned DT (0.3120) for honest cutoff math.",
        )
    ],
    44: [
        (
            "Have half the room argue Legal/LogReg and half argue ML/RF for 3 minutes—emphasize that ROC-AUC + Asymmetric P&L + Regulatory Speed favors LogReg here!",
            "Why reject RF as Primary Champion despite tying 82.0% Acc? LogReg leads ROC-AUC (0.8478 vs 0.8180), cuts 0.80 loss deeper ($62.5K vs $84.9K), and gives native ECOA codes!",
        )
    ],
    45: [
        (
            "If charge-off severity rises from $5,000 to $7,500 during a recession, changing ONE argument cost_fp=7500 re-optimizes bank credit cutoffs automatically!",
            "Static hardcoded thresholds fail when charge-off severity shifts from $5K to $7.5K—automated Expected Loss sweeps re-optimize approval gates dynamically without retraining.",
        )
    ],
    46: [
        (
            "Module 7's 10% Champion–Challenger holdout control protects banks against BOTH marketing echo chambers AND credit reject-inference blind spots!",
            "Training solely on historically approved cards introduces selection bias (Reject Inference)—controlled exploratory underwriting / holdouts beat blind historical extrapolation.",
        )
    ],
    47: [
        (
            "Keep predicted probabilities HONEST during .fit(); apply $5,000 vs $150 business asymmetry strictly at the decision threshold (p >= 0.80)!",
            "Unlike class_weight='balanced' (warps calibrated probabilities and distorts Expected Loss math), keeping .fit() honest and tuning the threshold preserves exact Brier calibration.",
        )
    ],
    48: [
        (
            "Bookmark Slide 48 alongside Module 6 notebooks—connects statistical classification terms cleanly to SR 11-7 & ECOA banking governance.",
            "Distinguish ROC-AUC vs Accuracy, PR-AUC vs ROC-AUC, Brier Score vs Log-Loss, and Gini vs Entropy so Risk and ML teams share exact governance definitions.",
        )
    ],
    49: [
        (
            "Lock answers A–F across the room before displaying Slide 50's Answer Key & launching Module 7!",
            "Test every classification contrast cold—Logistic vs Linear, ROC-AUC vs Accuracy, d=15 overfit vs d=4 prune, Bagging vs Boosting, and Bayes calibration—before Slide 50.",
        )
    ],
    50: [
        (
            "All 50 slides (35 Core + 15 Reserve), 6 canonical classification visuals, -53.0% P&L proof, SR 11-7 SHAP governance, and Q24–Q27 verified! Next: 07_Cardholder_Segmentation.ipynb!",
            "Module 6 locked in why LogReg AUC + 0.80 cost gating beats blind Accuracy and unpruned trees; next in Module 7 we strip ALL labels for K=4 CMO Segmentation!",
        )
    ],
}

MOD6_NOTES_UPDATES = {
    1: (
        "Supervised Classification",
        "Welcome to Hours 11 through 14, our four-hour Chief Risk Officer centerpiece on Supervised Classification, Asymmetric Cost Thresholds, Ensemble Stabilization, and SR 11-7 Governance inside 06_Default_Risk_Classification.ipynb. Earlier in Module 5, we forecast continuous spend dollars for the CFO. Now we switch to binary probability estimation, predicting Good standing (coded 1, 69.2%) versus Bad default (coded 0, 30.8%) across a stratified 75/25 holdout split of 250 unseen test applicants.\n\n"
        "Everything in this module rests on why raw Classification Accuracy fails under our 33.3-to-1 cost asymmetry from Module 1. Approving one $5,000 default erases the 1.85% interchange earned on $270,270 of healthy card spend, whereas declining one Good borrower forfeits only $150 in net fee margin.\n\n"
        "Instead of trusting Scikit-Learn's default 0.50 cutoff or complex black boxes, scaled Logistic Regression leads threshold-free ranking at 0.8478 ROC-AUC, 0.9123 PR-AUC, and a top 0.1367 Brier calibration score. Lifting our approval cutoff from 0.50 to 0.80 boosts Bad Recall from 66.2% to 85.7%, slashes false approvals from 26 down to 11, and cuts expected holdout loss 53.0% from $132,850 down to $62,500—saving $70,350.\n\n"
        "In the back half of the module, we watch an unconstrained depth-15 Decision Tree overfit from 100.0% Train down to 68.8% Test, cure it via 5-fold GridSearchCV depth-4 pruning (0.7859 AUC), stabilize variance with a 200-tree Random Forest (82.0% Test Acc, 0.8180 AUC), and enforce ECOA codes and Bayesian calibration."
    ),
    2: (
        "CRO Classification Blueprint",
        "Over the next four hours, we work through four sixty-minute blocks that connect probability theory and banking regulation straight to Certification Checkpoints Q24 through Q27—and clarify why every modeling choice outperforms naive textbook defaults.\n\n"
        "In Hour 1, we build our 75/25 stratified holdout split of 250 test accounts, reject Linear Regression on bounded 0/1 outcomes, fit scaled Logistic Regression to achieve 0.8478 ROC-AUC and 82.0% baseline Accuracy, and convert standardized log-odds weights into multiplicative Odds Ratios for Competency Q24. In Hour 2, we prove why blind unweighted Accuracy fails under $5,000-versus-$150 asymmetry: lifting our approval cutoff from 0.50 to 0.80 raises Bad Recall from 66.2% to 85.7% and cuts expected loss $70,350 down to $62,500 for Q25—even as raw accuracy dips to 75.6%.\n\n"
        "In Hour 3, we move from linear log-odds to recursive CART tree splitting, watching an unpruned depth-15 tree with 129 leaves collapse from 100.0% Train down to 68.8% Test before rescuing it cleanly via GridSearchCV depth-4 pruning for Q26.\n\n"
        "In Hour 4, we aggregate 200 decorrelated depth-6 trees inside Random Forest for Q27 (82.0% Test Acc, 0.8180 AUC), prove why Logistic Regression stays Primary Champion under ECOA and SR 11-7, and recalibrate 70/30 odds for 95/5 prime books."
    ),
    3: (
        "ROC-AUC Discrimination",
        "Before we unpack the equations behind each algorithm, let's take in the full executive comparison across our 250 unseen test accounts—173 Good payers and 77 actual defaults at random seed 42. On the left ROC curve plotting True Positive Rate against False Positive Rate across all cutoffs, scaled Logistic Regression bows closest to the ideal upper-left corner to beat every challenger at 0.8478 ROC-AUC, 0.9123 PR-AUC, and a 0.1367 Brier calibration score.\n\n"
        "Ranking behind Logistic Regression, our 200-tree depth-6 Random Forest ensemble achieves 0.8180 ROC-AUC, followed by our GridSearchCV depth-4 pruned Decision Tree at 0.7859 ROC-AUC. Meanwhile, the unconstrained depth-15 tree collapses to 0.6593 ROC-AUC—proving why rejecting unpruned memorization is non-negotiable despite its 100% training score.\n\n"
        "On the right expected-loss curve built from those exact 0.8478 Logistic Regression probabilities, showing clearly how threshold optimization decouples from model ranking: ROC-AUC stays invariant at 0.8478 regardless of where Risk sets the cutoff.\n\n"
        "Rejecting Scikit-Learn's naive 0.50 cutoff in favor of our cost-tuned 0.80 gate cuts expected charge-offs and foregone fees smoothly by 53.0%, dropping from $132,850 down to $62,500 across 250 underwriting decisions."
    ),
    6: (
        "Odds Ratios",
        "Chief Risk Officers and bank model validation committees trust standardized Logistic Regression far faster than black-box ensembles, and the mathematical reason comes straight down to exact multiplicative interpretability. Unlike opaque neural nets or un-SHAPed tree ensembles, exponentiating each standardized Logistic slope beta_j via exp(beta_j) converts every predictor directly into an exact Odds Ratio.\n\n"
        "Raising a single standardized predictor by one standard deviation adds beta_j to the account's log-odds, multiplying survival odds—P(Good) divided by P(Bad)—by exp(beta_j). Against the neutral baseline exp(0) equal to 1.0, odds ratios below 1.0 push default risk higher while ratios above 1.0 signal protective credit strength.\n\n"
        "On Apex's holdout scorecard, credit_utilization_pct carries a steep negative slope of negative 1.0493, producing an odds ratio of 0.3502 that slashes repayment odds by nearly two-thirds per standard-deviation jump. Beside it, late_payments_12m posts negative 0.4851 and an odds ratio of 0.6156, validating Module 4's delinquency cliff.\n\n"
        "On the protective side, seasoned CreditHistory_A34 relative to A30 posts 1.0620 and an odds ratio of 2.8920—nearly tripling survival odds—while income and credit limit score 1.21 and 1.19, giving SR 11-7 and ECOA auditors transparent decision rules."
    ),
    10: (
        "Approval Cutoffs",
        "Evaluating approval cutoffs from 0.50 through 0.80 bridges pure Bayesian decision theory into practical retail-credit underwriting policy—showing why both naive 0.50 defaults and extreme theoretical cutoffs fail in commercial banking. Solving where expected default cost (1 - p*) times $5,000 equals foregone margin p* times $150 gives p* = 5,000 / 5,150, or 0.9709.\n\n"
        "In live retail banking, nobody enforces a rigid 97.1% survival floor across an entire card book: rejecting virtually everyone outside ultra-affluent NovaPay Infinite tiers would starve account acquisition, interchange volume, and household cross-sell.\n\n"
        "Conversely, leaving Scikit-Learn's blind 0.50 cutoff untouched hemorrhages $132,850 across 26 approved defaults. Our empirical sweep across 250 test accounts shows sharp capital savings across practical cutoffs: expected loss falls from $132,850 at 0.50, to $123,450 at 0.60, down to $89,800 at 0.70, and reaches $62,500 at 0.80—delivering 53.0% loss savings ($70,350) while keeping 134 healthy accounts approved.\n\n"
        "That curve translates cleanly into Apex's three-lane policy: P(Good) >= 0.80 earns instant approval (8.21% segment default across 134 cards), [0.50, 0.80) routes 46 cards to starter limits or manual review (32.61% risk), and < 0.50 declines cleanly (72.86% risk)."
    ),
    12: (
        "Decision Trees",
        "Hour 3 shifts from smooth Sigmoid curves to Classification Decision Trees using CART, which partitions cardholders into axis-aligned if-then decision boxes without assuming linear log-odds. Starting at the root holding all 750 training accounts, CART tests candidate cuts—like credit_utilization_pct <= 49.5% or late_payments_12m <= 1.5—and picks whichever rule drops weighted Gini Impurity most.\n\n"
        "Why do underwriters inspect shallow Decision Trees alongside Logistic Regression? Nested branches automatically capture nonlinear interactions—such as utilization above 75% combined with two late payments—without manual cross-terms, and threshold inequalities remain scale-invariant so dollar limits stay in native units without StandardScaler.\n\n"
        "However, failing to constrain CART's greedy recursion destroys generalization completely: leaf capacity grows exponentially as two to the power of depth, reaching 129 narrow terminal leaves across 15 layers. That unpruned tree memorizes 100.0% of training quirks before plunging 31.2 points down to 68.8% Test Accuracy and 0.6593 ROC-AUC, approving 32 defaults.\n\n"
        "Instead of trusting unpruned splits or hand-picking depth on X_test, 5-fold GridSearchCV pruning to max_depth=4 recovers Test Accuracy to 76.0%, lifts ROC-AUC +0.1266 to 0.7859, and fits on one policy page."
    ),
    13: (
        "Gini vs. Entropy",
        "Choosing between Gini Impurity and Shannon Information Entropy sparks endless textbook debates, even though both impurity functions trace nearly identical curves and produce the exact same splits over 98% of the time. Given a node's Good share p and Bad share 1 - p, binary Gini Impurity measures expected misclassification rate under proportional random labeling: 2 * p * (1 - p).\n\n"
        "Shannon Information Entropy measures uncertainty in bits via negative p * log2(p) minus (1 - p) * log2(1 - p). At pure nodes (p = 0 or 1), both drop to zero impurity; at an even 50/50 split, both reach symmetric peaks: 0.50 for Gini and 1.00 for Entropy.\n\n"
        "Why does Scikit-Learn ship with criterion='gini' rather than 'entropy' as its default? Because evaluating thousands of candidate thresholds with Gini avoids computing floating-point logarithms inside tight inner loops while matching rescaled Entropy almost identically. Rather than guessing blindly between them, passing both inside our 5-fold GridSearchCV grid lets cross-validation pick whichever edges ahead—selecting Entropy at max_depth=4 on Apex's 750 training cards.\n\n"
        "Ranking the resulting Gini feature reductions confirms Modules 3 and 4: credit_utilization_pct and late_payments_12m drive the steepest root impurity drops."
    ),
    19: (
        "Notebook 06 Pipeline",
        "Auditing the canonical benchmark code in 06_Default_Risk_Classification.ipynb reinforces strict experimental hygiene so all four classifiers train and compete fairly without a shred of data leakage or class distortion. First, train_test_split partitions our 15-feature matrix X and binary GoodBad target y with test_size=0.25, random_state=42, and stratify=y—locking 750 training cards and 250 unseen test cards.\n\n"
        "Why is stratify=y non-negotiable compared with unstratified random splits? Without stratification, random holdout draws drift away from the portfolio's exact 69.2% Good / 30.8% Bad balance, distorting expected charge-off dollars and Bad Recall benchmarks across runs. With stratify=y, our 250-card test vault holds exact 173 Good and 77 Bad accounts.\n\n"
        "Next, we tailor preprocessing cleanly by model family rather than forcing one pipeline blindly everywhere: LogisticRegression sits behind StandardScaler inside a Scikit-Learn Pipeline so test statistics never leak backward, whereas scale-invariant Decision Trees and 200-tree Random Forests fit cleanly in unscaled dollars.\n\n"
        "Finally, instead of calling hard 0/1 .predict()—which destroys threshold flexibility and drops AUC from 0.8478 down near 0.77—slicing predict_proba column one captures exact P(Good=1) rankings."
    ),
    20: (
        "Black-Box Prohibition",
        "Strong ROC-AUC and impressive Test Accuracy alone never grant legal permission to decline consumer credit in United States banking. Under the Equal Credit Opportunity Act—Regulation B—alongside Federal Reserve SR 11-7 guidance, opaque black-box denials without specific reasons are strictly unlawful.\n\n"
        "Whenever Apex rejects an applicant scoring below our 0.80 approval gate, Regulation B requires delivering concrete Principal Adverse Action Reasons within 30 days tied accurately to the borrower's profile. Telling a consumer that an AI score read 0.42 violates federal law; stating that revolving utilization is too high alongside recent delinquencies is compliant and actionable.\n\n"
        "Why does standardized Logistic Regression hold an enormous compliance edge over complex black boxes? Because StandardScaler centers every training predictor at zero, exact Shapley attribution for applicant i on feature j collapses without Monte Carlo noise to beta_j * z_ij, summing with intercept beta_0 directly to the exact log-odds score.\n\n"
        "On our lowest-scoring test applicant, four delinquencies add negative 2.0319 and 83.32% utilization adds negative 1.8671. For nonlinear Random Forests, deterministic TreeSHAP propagates exact conditional expectations across all 200 trees instead of trusting approximate black-box heuristics."
    ),
    22: (
        "Cost-Sensitive Cutoff",
        "Turning Bayesian underwriting economics and prior-odds calibration into reliable production utilities takes just two concise Python helpers—preventing both naive 0.50 losses and fatal numerical edge-case crashes. First, eval_cutoff_pnl takes true labels y_true, continuous probabilities p_good, a candidate threshold cutoff, and asymmetric penalties cost_fp=5000 alongside cost_fn=150.\n\n"
        "Inside eval_cutoff_pnl, converting continuous scores via p_good >= cutoff lets vectorized boolean masking measure real P&L instead of unweighted Accuracy: False Positives count defaulted approvals costing $5,000 each, while False Negatives count declined Good accounts costing $150 each. At 0.50, it exposes 26 False Positives and $132,850 loss; at 0.80, it proves 11 False Positives, 85.7% Bad Recall, and $62,500 loss.\n\n"
        "Second, recalibrate_prior converts enriched 69.2/30.8 probabilities into 95/5 production probabilities by mapping p_raw to odds, multiplying by production-to-training odds ratios, and transforming back cleanly.\n\n"
        "Crucially, rather than feeding raw tree leaf probabilities straight into log(p / (1 - p))—where exact 0.0 or 1.0 leaf scores trigger ZeroDivisionError—wrapping p_raw inside np.clip(p_raw, 1e-6, 1 - 1e-6) keeps live scoring crash-proof."
    ),
    23: (
        "Avoid Inverted",
        "Before activating automated decision thresholds in any banking API, every team must verify class label polarity—because mixing up Good equals one versus Default equals one causes catastrophic losses faster than any hyperparameter bug. Across credit textbooks, roughly half encode y = 1 as Probability of Default (PD), where tightening policy means lowering max PD to <= 0.20.\n\n"
        "By contrast, the canonical German Credit schema and Apex's GoodBad column encode 1 as a Good healthy account (69.2%) and 0 as a Bad default (30.8%). In Scikit-Learn, calling predict_proba(X)[:, 1] always returns the probability of the second sorted class inside clf.classes_, which here is P(Good = 1).\n\n"
        "Therefore, tightening Apex's underwriting gate requires raising the approval cutoff upward from 0.50 to 0.80—approving applicants with P(Good) >= 0.80, identical to requiring PD <= 0.20. If a tired engineer blindly copies textbook PD <= 0.20 syntax onto P(Good) without checking clf.classes_, the bank rejects its safest borrowers and approves ONLY its worst defaulters!\n\n"
        "Printing target value_counts, asserting clf.classes_, and verifying Bad Recall climbs from 66.2% to 85.7% at 0.80 eliminates polarity inversion permanently."
    ),
    24: (
        "Default Risk Challenge",
        "Let's spend the next eight to ten minutes inside Cell 9 working through four concrete hands-on tasks that tie together P&L threshold math, tree pruning diagnostics, ECOA explainability, and Bayesian prior calibration—and prove empirically why every chosen approach outperforms tempting shortcuts.\n\n"
        "In Task 1, reconcile exact Confusion Matrix costs at both cutoffs by hand and in code: compare 26 False Positives at $5,000 plus 19 False Negatives at $150 under Scikit-Learn's blind 0.50 default ($132,850) against 11 False Positives plus 50 False Negatives under our 0.80 gate ($62,500), verifying why lower raw accuracy (75.6% vs 82.0%) actually saves $70,350.\n\n"
        "In Task 2, query .get_depth() and .get_n_leaves() on both your unpruned Decision Tree (depth 15, 129 leaves) and your 5-fold GridSearchCV pruned tree to see how capping depth at 4 heals the 31.2-point overfitting collapse.\n\n"
        "In Task 3, extract the top three negative beta_j * z_j log-odds drivers on a declined test account to generate compliant ECOA letters instead of bare opaque scores, and in Task 4 run recalibrate_prior (+2.1350 log-odds) to shift a raw 0.50 score from our 69.2/30.8 sample onto a 95/5 prime portfolio."
    ),
    25: (
        "Lab Solutions",
        "Let's reconcile all four Cell 9 lab solutions against our seed=42 outputs so every number locks in cleanly and proves why each Module 6 technique outperforms rejected alternatives. For Task 1, baseline cost at 0.50 equals 26 times $5,000 plus 19 times $150, or $132,850. At 0.80, cost drops to 11 times $5,000 plus 50 times $150, or $62,500—saving $70,350 (-53.0%) as Bad Recall surges from 66.2% to 85.7%, decisively beating unweighted accuracy optimization.\n\n"
        "For Task 2, .get_depth() and .get_n_leaves() confirm our unpruned CART tree expanded across 15 levels and 129 leaves to memorize 100.0% Train before collapsing to 68.8% Test and 0.6593 AUC. GridSearchCV pruning selects max_depth=4 with 12 leaves—lifting Test Accuracy +7.2 points to 76.0% and boosting ROC-AUC +0.1266 to 0.7859.\n\n"
        "For Task 3, multiplying standardized scores by Logistic slopes surfaces clear negative log-odds drivers—utilization above 75%, trailing delinquencies, and lack of A34 seasoning—delivering instant ECOA compliance without approximate post-hoc surrogates.\n\n"
        "For Task 4, recalibrate_prior adds +2.1350 log-odds moving from 69.2/30.8 to 95/5 prime portfolios, mapping a raw 0.50 score cleanly to 0.894 without changing ROC-AUC."
    ),
    34: (
        "Supervised ML Complete",
        "Reaching Hour 14 of 16 marks the completion of all Supervised Predictive Modeling across our program—and sets up a fundamental mathematical pivot as we step into Module 7. Across Modules 1 through 4, we anchored $3.85M in quarterly spend, froze zero-leakage 26.83% medians, applied $13,899 P99 caps instead of Global IQR ($7,763), and encoded CreditHistory_A34 cleanly.\n\n"
        "Throughout Hours 9 through 14, every model relied explicitly on ground-truth outcome arrays y passed into .fit(X, y): Module 5 forecast next_quarter_spend using LassoCV (R^2 = 0.9811, $447 RMSE, WAPE = 7.31%) over unstable Collinear OLS, and Module 6 classified binary GoodBad outcomes using Logistic Regression (0.8478 ROC-AUC, 53.0% loss drop at 0.80) over blind 0.50 accuracy and unpruned trees.\n\n"
        "As we pivot to the Chief Marketing Officer's Cardholder Segmentation Mandate in Module 7, passing target labels into .fit() becomes fatal target leakage. GoodBad, next_quarter_spend, and true_persona must stay strictly quarantined outside X_scaled.\n\n"
        "Instead, Unsupervised K-Means (K=4) and Hierarchical Ward Linkage discover behavioral geometry purely via Euclidean distances—where omitting StandardScaler destroys ARI (0.5404 vs 0.9946)—before labels rejoin post-hoc."
    ),
    38: (
        "Mislead",
        "Across Apex's moderately balanced underwriting book of 69.2% Good and 30.8% Bad accounts, ROC-AUC and Precision-Recall AUC work together seamlessly—with scaled Logistic Regression posting 0.8478 ROC-AUC and 0.9123 PR-AUC ahead of Random Forest (0.8180 / 0.9064). Yet the moment analysts move into real-time card fraud or anti-money-laundering engines where true positives fall below 1%, relying on ROC-AUC alone sets a dangerous mathematical trap.\n\n"
        "The culprit sits inside the False Positive Rate denominator: False Positives divided by False Positives plus True Negatives. Imagine scoring one million live authorizations containing just 2,000 fraud attacks—a 0.2% base rate—alongside 998,000 legitimate swipes.\n\n"
        "Suppose an aggressive filter blocks 10,000 innocent shoppers while catching 1,900 frauds. Dividing 10,000 false alarms by 998,000 legitimate swipes yields a False Positive Rate of only 1.0% and a glittering ROC-AUC near 0.99!\n\n"
        "Calculate Precision—1,900 caught frauds divided by 11,900 alerts—and the illusion shatters: Precision is just 16.0%, meaning 84% of card freezes punish innocent shoppers! Because PR-AUC omits that 998,000 True Negative pool, always pair PR-AUC over ROC-AUC alone whenever base rates dip below 1%."
    ),
    39: (
        "CART Split",
        "Working through a single manual CART binary split step by step using exact seed=42 Apex numbers removes every mystery from recursive Gini minimization—and clarifies why greedy tree splits need depth pruning to beat overfitting. At the parent root holding all N = 1,000 cardholders, 692 sit in Good standing (p = 0.692) and 308 in Bad default (0.308). Plugging into 2 * p * (1 - p) yields parent Gini 2 * 0.692 * 0.308 = 0.4263.\n\n"
        "Now test splitting on trailing delinquency: late_payments_12m == 0 on the left versus 1 or more on the right. The left child captures 712 zero-delinquency accounts running 80.9% Good and 19.1% Bad, giving left Gini 2 * 0.809 * 0.191 = 0.3090.\n\n"
        "Meanwhile, the right child isolates 288 delinquent accounts dropping to 40.3% Good and 59.7% Bad, giving right Gini 2 * 0.403 * 0.597 = 0.4812. Weighting both child impurities by sample share produces 0.712 * 0.3090 + 0.288 * 0.4812 = 0.3586 weighted child impurity—yielding an exact Gini Impurity Gain of 0.0677.\n\n"
        "Because CART greedily hunts maximum purity gain all the way down to 1-sample noise leaves (129 leaves at depth 15), structural pruning via GridSearchCV (depth=4) is essential to stop overfitting."
    ),
    42: (
        "Reason Letters",
        "Turning mathematical log-odds attributions into federally compliant ECOA Regulation B adverse-action letters takes fewer than fifteen lines of deterministic Python—demonstrating why exact linear attribution beats slow approximate surrogate explainers on opaque black boxes. First, we maintain a legal-approved ECOA_MAP dictionary pairing raw model columns with plain consumer language, mapping credit_utilization_pct to excessive revolving balance-to-limit ratio and late_payments_12m to recent 12-month delinquencies.\n\n"
        "For any standardized Logistic Regression applicant scoring below our 0.80 approval gate, exact linear Shapley additivity makes attribution effortless: multiplying the applicant's standardized vector x_scaled_row elementwise by beta_vec isolates every feature's exact log-odds impact around zero with zero Monte Carlo sampling noise.\n\n"
        "One critical compliance safeguard separates compliant code from naive sorting scripts: filtering strictly to negative contributions (contrib < 0) before calling nsmallest(3) rather than taking the smallest overall contributions. Filtering negative drivers first guarantees favorable buffers like seasoned CreditHistory_A34 never slip onto a consumer denial letter.\n\n"
        "Mapping those three steepest negative contributions through ECOA_MAP logs auditable denial notices alongside timestamps and our 0.80 cutoff inside SR 11-7 compliance tables."
    ),
    44: (
        "Credit Committee Clash",
        "Let's step straight into Apex National Bank's Credit Committee room, where Model Risk and Machine Learning Engineering debate a genuine production deadlock: should Apex deploy scaled Logistic Regression or our 200-tree Random Forest? Engineering makes a fair pitch for Random Forest: it ties for first place at 82.0% Test Accuracy, posts top Good Recall at 89.6% (155 of 173 healthy cards), and handles nonlinear interactions automatically.\n\n"
        "Model Risk Governance and Legal Compliance counter with three decisive quantitative facts. First, Logistic Regression beats Random Forest on threshold-free discrimination (0.8478 ROC-AUC vs 0.8180), PR-AUC (0.9123 vs 0.9064), and Brier calibration (0.1367 vs 0.1476)—and under the 0.80 cost gate slashes expected loss to $62,500 versus $84,900 on Random Forest! Second, exact additive beta_j * z_j log-odds deliver zero-approximation ECOA compliance.\n\n"
        "The tiebreaker comes straight from Module 1 economics even at 0.50: Random Forest approves 27 defaults versus 26 for Logistic Regression. Under our 33.3-to-1 asymmetry, approving just one extra $5,000 charge-off wipes out the $150 net margin on 33 healthy accounts!\n\n"
        "Therefore, the Chief Risk Officer rejects Random Forest as Primary Champion and deploys Logistic Regression at p >= 0.80 while running Random Forest in Shadow Challenger mode."
    ),
}

MOD7_BODY_PATCHES = {
    1: [
        (
            "Passing ZERO targets into scaled K-Means (K=4) recovers 4 actionable NovaPay × Apex personas at ARI = 0.9946—unlocking $1.86M VIP growth while shielding $0.67M Revolvers!",
            "Why scaled K=4 K-Means (Sil=0.5672, CH=2,424.8, ARI=0.9946) beats unscaled clustering (0.5404), raw Inertia (picks K=N), and max-Silhouette K=2 (merges 74.4% Revolvers with Dormants)!",
        )
    ],
    2: [
        (
            "3 C-Suite Models (S3) → Scaling Trap (S6–S7) → K=4 Elbow/PCA/Ward (S12–S19) → 4 Personas (S20–S23) → Capstone Pitch & PSI MLOps (S25–S29).",
            "No-Label Boundary (S3–S5) → Scaling Trap 0.5404 vs 0.9946 (S6–S7) → Why K=4 Beats K=2/Inertia (S10–S15) → Ward Proof & 4 Personas (S16–S24) → PSI & A/B (S25–S29).",
        )
    ],
    3: [
        (
            "Marketing models MUST obey Credit Risk guardrails: a $500 activation offer without a CRO cutoff guardrail triggers $5,000 defaults in seconds!",
            "Unlike isolated silo models, CMO K=4 personas obey CRO 0.80 risk gates and CFO Lasso budgets—blocking $500 promos from triggering $5,000 defaults on 74.4% Revolvers!",
        )
    ],
    4: [
        (
            "Default risk (GoodBad) and future spend (next_quarter_spend) MUST stay quarantined until AFTER .fit(X_scaled) finishes—join them post-hoc only to audit personas!",
            "Unlike Supervised Regression/Classification (fit on y), Unsupervised K-Means forbids GoodBad, next_quarter_spend, and true_persona during .fit()—joining targets solely post-hoc!",
        )
    ],
    6: [
        (
            "Notice why spend_cap keeps P99 ($13,899) winsorization from Module 4: preventing a $30,348 outlier from pulling an entire fake singleton cluster!",
            "Reject raw unclipped spend ($30.3K spikes pull fake 1-card clusters!) and drop static card_tier labels—5 P99-capped behavioral inputs + quarantined targets yield organic personas.",
        )
    ],
    7: [
        (
            "prev_qtr_spend carries Variance = 9,246,468 (SD = $3,040.8) while cross_border_pct has Variance = 160 (SD = 12.6)—without StandardScaler, Spend swamps travel/utilization 57,900× and slashes ARI from 0.9946 to 0.5404!",
            "Unscaled Euclidean distance lets dollar variance ($78.9M limit / $9.2M spend) swamp FX % (160) by 57,900×+, slashing ARI 0.9946 → 0.5404—StandardScaler equalizes all 5 axes cleanly!",
        )
    ],
    9: [
        (
            "Run Ward Hierarchical on a sample (N=1,000–5,000) to cross-verify topology—then run K-Means / MiniBatchKMeans in production at 10M-cardholder scale!",
            "Unlike Ward Hierarchical's O(N²) distance matrix (crashes RAM on 10M cards), K-Means scales linearly at O(N) while k-means++ + n_init=25 avoids random-seed traps (602.1 Inertia).",
        )
    ],
    10: [
        ("-44%", "-49.7%"),
        ("-16%", "-17.6%"),
        (
            "Notice marginal inertia drop slows from -49.7% (K=2→3) and -30.2% (K=3→4) down to only -17.6% (K=4→5) and -7% (K=6→7)!",
            "Minimize raw Inertia alone and you trivially pick K=N (0.0 WCSS at 1,000 singletons!)—look for the -65.0% K=4 Elbow knee (1,718.4 → 602.1) confirmed by CH=2,424.8 & Sil=0.5672.",
        ),
    ],
    12: [
        (
            "Exact canonical diagnostics verified on load_novapay_apex_data(seed=42): K=2 (1,718 / 0.6398) → K=3 (864 / 0.578) → K=4 Selected Knee (602 / 0.5672, ARI = 0.9946)!",
            "K=2 scores taller Silhouette (0.6398) ONLY by mashing 74.4% Revolvers with 11.8% Dormants—reject argmax(Sil) and select K=4 (602.1 knee, Sil=0.5672, CH=2,424.8, ARI=0.9946)!",
        )
    ],
    13: [
        (
            "Algorithms suggest candidates (K=2, 4, 5); business utility + multi-metric convergence (Elbow bend + Calinski-Harabasz peak 2,424.8 + zero risk-blending) pick K=4!",
            "Reject blindly picking argmax(Silhouette) at K=2 (merges 74.42% Revolvers with 11.79% Dormants!)—converging Elbow (-65.0%), peak CH (2,424.8), and Silhouette (0.5672) locks K=4!",
        )
    ],
    14: [
        (
            "1) WCSS plunges -65.0% (1,718 → 602) before flattening; 2) Calinski-Harabasz peaks (2,424.8); 3) Silhouette stays robust (0.5672) cleanly separating all 4 cohorts!",
            "Never stake K on one index: raw Inertia drops endlessly toward K=N and K=2 Sil merges risk—triangulating Elbow (-65.0%), global CH peak (2,424.8), and Sil (0.5672) locks K=4.",
        )
    ],
    15: [
        (
            "When Calinski-Harabasz peaks (2,133.9), WCSS bends (-34.3% → -17.6%), and Davies-Bouldin stays compact (0.594 < 0.60), K=4 is airtight without seeing labels!",
            "Reject K=2/3 (mixed tribes) and K>=6 (DB jumps >1.04 fragmentation)—at K=4, WCSS cuts -65.0% (-49.7% → -30.2% knee), CH peaks globally (2,424.8), and DB stays compact (0.6309)!",
        )
    ],
    16: [
        (
            "Hierarchical Agglomerative Clustering (linkage='ward') independently slices 4 major dendrogram branches and recovers true personas at ARI = 0.9854 (0.9909 vs K-Means)!",
            "Instead of trusting one stochastic K-Means run, PCA (92.08% 2D var) and deterministic Ward Linkage independently recover K=4 at ARI = 0.9854 (0.9909 agreement with K-Means)!",
        )
    ],
    17: [
        (
            "Reattaching GoodBad strictly AFTER clustering reveals stark separation: Affluent ($1.86M pool, 7.34% def) vs High-Util Revolvers ($0.67M pool, 74.4% def!)",
            "Unlike static card_tier labels (Platinum blurs safe & risky), label-free K=4 separates $1.86M Affluent (7.34% def) cleanly from 258 High-Util Revolvers (74.42% def) post-hoc!",
        )
    ],
    18: [
        (
            "21.8% of accounts (Affluent n=218) generate $1.86M (~50% of persona spend pool) at just 7.34% default—while 25.8% (High-Util n=258) carry 62%+ of all defaults!",
            "Blanket 2% cashback fails because 21.8% Affluent VIPs drive 49.6% of clean spend (7.34% def) while 25.8% Revolvers drive 62.3% of all losses (192/308 at 74.42% def)!",
        )
    ],
    19: [
        (
            "*Note: Every Persona Spend Pool sums cleanly ($1.86M + $1.14M + $0.67M + $0.08M ≈ $3.76M capped / $3.85M uncapped portfolio total across 1,000 accounts)!",
            "Unlike volatile arbitrary cluster IDs (0..3), binding persona strategies directly to centroid traits ($1.86M Affluent, $1.14M Everyday, $0.67M Revolvers, $0.08M Dormants) prevents misrouting!",
        )
    ],
    21: [
        (
            "With 329 accounts, small frequency gains (+14 txns/qtr) compound hugely across domestic interchange—ONLY if risk-gated away from rising utilization!",
            "Unlike Affluent zero-FX perks or Dormant reactivation, Team 2 (n=329 Everyday Prime, 23.40% def) targets domestic dining/grocery frequency while CRO utilization gates block revolver creep.",
        )
    ],
    24: [
        (
            "By inspecting default_pct strictly via .groupby('cluster_id') AFTER .fit_predict, we preserve pure unsupervised discovery AND quantify CRO risk instantly!",
            "Unlike supervised classification, Ward + K-Means run 100% blind to GoodBad—post-hoc .groupby() proves 7.34% vs 74.42% separation and maps dynamic centroid rules over brittle IDs 0..3.",
        )
    ],
    25: [
        (
            "Facilitator: launch a visible 10-minute prep timer now, visit Team 3 briefly to ensure they don't pitch rewards, then gavel promptly into 4 crisp pitches!",
            "Unlike blanket promo pitches, strong teams defend why K=4 beats K=2, why Team 3 requires a promo firewall (74.42% def), and how 10% holdouts + PSI validate ROI!",
        )
    ],
    26: [
        (
            "High-performing analytics squads score 17–20/20 by integrating exact Mod 6 risk gates AND Mod 7 monthly PSI drift triggers directly inside Marketing proposals!",
            "Pitches fail rubric gates when they ignore CRO default gates, treat K=2 as optimal, or pitch naive before-after lift instead of 10% randomized holdouts + PSI (<0.10 / >0.25)!",
        )
    ],
    28: [
        (
            "PSI flags when macro shift breaks model assumptions (1.7190 Red Trigger in Month 6), while 90% vs 10% randomized holdouts measure true causal campaign dollars!",
            "Unlike static annual reviews or naive before-after ROI claims, monthly PSI (0.0072 Green → 1.7190 Red) catches drift early while 90/10 holdouts isolate true causal lift!",
        )
    ],
    29: [
        (
            "Randomize the 10% control strictly INSIDE each K=4 cluster stratum so Control retains exact 21.8% / 33.0% / 25.8% / 19.5% persona balance!",
            "Unlike naive before-after comparisons (confounded by Q4 holidays) or clicker-vs-non-clicker bias, stratified 10% randomized holdouts inside K=4 isolate true causal lift!",
        )
    ],
    30: [
        (
            "load_novapay_apex_data(seed=42) carried every learner from raw CSV inspection to CFO forecasting, CRO regulated thresholds, CMO personas & MLOps controls!",
            "Unlike isolated toy tutorials, one seed=42 portfolio proves why Lasso ($447), LogReg (0.8478 AUC / 0.80 gate), and scaled K=4 (ARI=0.9946) beat naive defaults end-to-end!",
        )
    ],
    33: [
        (
            "Learners reviewing 29Q_Certification_Bank.docx alongside all 7 Colab notebooks & slide decks have zero ambiguity on any numeric or governance rule!",
            "Every competency Q01–Q29 pairs exact seed=42 proof with why rejected metrics fail (Accuracy under 33.3× FP, Range under spikes, raw R² bloat, unscaled K-Means, K=2 Silhouette).",
        )
    ],
    35: [
        (
            "All 7 interactive Colab notebooks, textbooks, 350 slides, and MLOps runbooks remain yours inside the shared NovaPay × Apex Google Drive portal!",
            "You leave with more than Python syntax—you leave knowing why each chosen model, cutoff, and metric outperforms naive shortcuts across Finance, Risk, Marketing, and SR 11-7!",
        )
    ],
    36: [
        (
            "Deploy Slides 37–50 as buffer deep dives whenever cohorts complete Notebook 07 early or ask deep production MLOps questions.",
            "Reserve Slides 37–50 prove why k-means++ beats random seeds, why K=4 beats K=2/GMM/DBSCAN here, why Ward avoids Single-Linkage chaining, and how CUPED shrinks A/B variance.",
        )
    ],
    38: [
        (
            "Unlike supervised accuracy—which picks one winner directly—always confirm cluster count K where Silhouette, Calinski-Harabasz, and Davies-Bouldin align cleanly with domain teams!",
            "Unlike chasing argmax(Silhouette) at K=2 or raw Inertia at K=N, triangulating Silhouette (0.5672), peak Calinski-Harabasz (2,424.8), and compact Davies-Bouldin (0.6309) locks K=4.",
        )
    ],
    40: [
        (
            "By capping extreme spend at $13,899 (Module 4) and scaling with StandardScaler, the 4 Apex behaviors sit cleanly as well-separated blobs (Sil = 0.5672)!",
            "Use K-Means over GMM or DBSCAN when standardized segments are spherical and equal-scale (Sil=0.5672); reserve GMM for tilted ellipses and DBSCAN for arbitrary non-globular rings.",
        )
    ],
    42: [
        (
            "Whether a bucket grows (+Δ × +ln > 0) OR shrinks (-Δ × -ln > 0), both signs cancel into positive divergence—adding 0.24–0.31 > 0.25 triggers immediate Retrain!",
            "Unlike simple mean-shift checks where +/- shifts cancel out, symmetric PSI divergence makes every shifted bucket positive—catching Month 6 stress (1.7190 > 0.25) instead of waiting for losses.",
        )
    ],
    43: [
        (
            "Because 4 of our 5 behavioral metrics co-move along Affluence/Activity while Utilization strikes independently, just (PC1, PC2) faithfully captures 92.08% of all geometry!",
            "Unlike dropping features blindly or plotting noisy 2D raw pairs, PCA orthogonalizes 5 standardized dims into PC1 (73.31%) + PC2 (18.77%)—preserving 92.08% variance cleanly!",
        )
    ],
    45: [
        (
            "That exact r = +0.97 persistence discovered in Module 3 makes CUPED / Diff-in-Diff supercharge your Module 7 10% holdout statistical power!",
            "Small 10% controls (n=16–26 per tribe) suffer noisy variance under raw two-sample t-tests—CUPED subtracts predictable Q3 spend (r=+0.97) to tighten A/B intervals ~3× without bias!",
        )
    ],
    47: [
        (
            "By storing all 3 model predictions plus the 10% holdout flag side-by-side per cardholder, CMO, CRO & CFO read one reconciled monthly source of truth!",
            "Unlike disconnected monthly spreadsheets, one unified DAG locks P99/Median preprocessing, Lasso forecasts, LogReg 0.80 gates, K=4 personas, PSI checks, and 10% holdouts together.",
        )
    ],
    50: [
        (
            "Thank you for completing the NovaPay × Apex National Bank 16-Hour Enterprise Data Analytics Program! Complete your 29-Question Certification Exam with confidence!",
            "All 350 slides, 28 notebooks, and 500 speaker notes now weave why every chosen metric and model beats rejected alternatives—ready for your 29Q Certification Exam!",
        )
    ],
}

MOD7_NOTES_UPDATES = {
    1: (
        "Unsupervised Clustering",
        "Welcome to Hours 15 and 16, our Module 7 grand finale inside 07_Cardholder_Segmentation.ipynb, covering Unsupervised Clustering, Chief Marketing Officer personas, and Phase 6 MLOps governance. Throughout Modules 5 and 6, models trained under supervised target guidance: Lasso forecasted spend for Finance (R-squared 0.9811, RMSE $447) over unstable Collinear OLS, while Logistic Regression scored default risk for Credit Risk (0.8478 ROC-AUC, -53.0% loss at p >= 0.80) over blind Accuracy.\n\n"
        "Today, the CMO gives us an unlabeled geometric mandate across all 1,000 cardholders. Rather than cheating with GoodBad or future spend labels—or relying on static card_tier labels that mix safe and distressed borrowers—we strip every outcome column outside model fitting.\n\n"
        "Why does our chosen setup—StandardScaler across five behavioral dimensions paired with K-Means at K=4—outperform naive clustering alternatives? Omitting StandardScaler drops Adjusted Rand Index to 0.5404; minimizing raw Inertia blindly favors K=N; and picking argmax Silhouette at K=2 (0.6398) merges 74.42% default Revolvers with 11.79% Dormants. Triangulating Elbow (-65.0% to 602.1), peak Calinski-Harabasz (2,424.8), and 0.5672 Silhouette achieves 0.9946 ARI, confirmed by Ward linkage at 0.9854.\n\n"
        "Reattaching GoodBad strictly post-hoc unlocks $1.86 million in Affluent VIP spend while placing a CRO firewall around 258 High-Utilization Revolvers, completing Exam Questions Q28 and Q29."
    ),
    5: (
        "K-Means Unsupervised",
        "Exam Question Q28 builds practical mastery of K-Means Unsupervised Clustering, which partitions N unlabeled cardholders into K compact spherical tribes driven strictly by geometric proximity. Retail banks cannot rely on static NovaPay plastic tiers alone because inside Platinum alone, healthy everyday transactors mingle invisibly alongside 78%-utilization revolvers teetering near default.\n\n"
        "Mathematically, K-Means assigns each cardholder to its closest centroid using Euclidean distance across five standardized behavioral features: annual_income_k, credit_limit, credit_utilization_pct, prev_quarter_spend_clean, and cross_border_pct. Rejecting StandardScaler causes high-variance credit limits and spend to swamp cross-border travel tens of thousands to one, reducing clustering to a crude dollar sort and collapsing post-hoc ARI to 0.5404.\n\n"
        "Equally vital is rejecting random single-seed starts and unclipped anomalies: invoking KMeans with n_clusters=4, init='k-means++', n_init=25, and random_state=42 on P99-capped, standardized X_scaled drops Inertia smoothly from 1,718.4 to 602.1 without ever touching GoodBad or true_persona.\n\n"
        "Unlike supervised classification that optimizes Accuracy or Log-Loss against labels y, linear-time K-Means uncovers all four tribes purely from geometry—achieving 0.5672 Silhouette and 0.9946 post-hoc ARI."
    ),
    6: (
        "5 Canonical Behavioral",
        "Disciplined unsupervised feature engineering starts before fitting any clustering model by deciding both which behavioral columns enter X_scaled and which tempting columns must be rejected. Across our 1,000 cardholders, the five canonical clustering features capture every core dimension of card activity without peeking at downstream outcomes.\n\n"
        "First, annual_income_k spans $28.0K to $210.6K ($84.7K mean). Second, credit_limit spans $2,000 to $40,600 ($13,030 mean). Third, median-imputed credit_utilization_pct runs from 0.5% to 99.0% (35.5% mean), tracking liquidity strain. Fourth, prev_quarter_spend_clean—using Module 4's $13,899.10 P99 cap instead of raw uncapped spend—prevents ten flash anomalies up to $30,335 from creating artificial singleton clusters. Fifth, cross_border_pct spans 0.0% to 50.8% to capture international travel.\n\n"
        "Equally important is rejecting five excluded fields: GoodBad stays held out strictly for post-hoc risk auditing, next_quarter_spend remains untouched as a future CFO target, true_persona is reserved solely for post-hoc ARI confirmation, customer_id is an arbitrary key, and static card_tier is omitted.\n\n"
        "Dropping static card_tier lets real income, capacity, utilization stress, capped spend, and cross-border habits define organic behavioral tribes rather than echoing legacy plastic assignments."
    ),
    9: (
        "K-Means Converges",
        "Understanding iterative centroid convergence alongside asymptotic runtime scaling explains why issuing banks deploy K-Means effortlessly across tens of millions of accounts—and why K-Means beats Ward Hierarchical Clustering at enterprise production scale. Lloyd's algorithm minimizes Within-Cluster Sum of Squares Inertia in four alternating steps until memberships stabilize.\n\n"
        "In Step 1, k-means++ initialization separates starting centroids probabilistically across behavioral space instead of fragile naive random picking, preventing dense groups from grabbing redundant seeds. In Step 2, the Expectation pass assigns each cardholder to its nearest centroid in five-dimensional Z-score space, and in Step 3, the Maximization pass updates each centroid to its cluster mean.\n\n"
        "Because every assignment and centroid mean update strictly reduces or preserves total Inertia, Step 4 guarantees finite convergence—settling reliably at 602.1 Inertia across 25 smart restarts.\n\n"
        "From a systems architecture view, K-Means scales linearly at O(N times K times D times iterations) CPU and O(N times D) RAM, scoring ten million NovaPay cardholders in seconds—whereas Ward Hierarchical Linkage builds an N-by-N pairwise matrix requiring O(N squared) memory that crashes RAM at bank scale, reserving Ward for 1,000-to-5,000-row structural validation."
    ),
    10: (
        "Elbow Method",
        "Choosing cluster count K without outcome labels starts with the Elbow Method, which plots Within-Cluster Sum of Squares Inertia across candidate counts K equals 2 through 8 to find optimal parsimony. Analysts must reject selecting K simply by minimizing raw Inertia, because every extra centroid shrinks cluster radii monotonically until K equals N—1,000 isolated single-card clusters—hits a useless Inertia of 0.0.\n\n"
        "Instead, we track marginal percentage reductions along the WCSS curve to pinpoint the structural knee where compactness gains flatten out. Moving from K=2 at 1,718.4 Inertia down to K=3 at 863.9 cuts WCSS by 49.7%, and stepping to K=4 at 602.1 slices another 30.2% off remaining scatter—delivering a decisive 65.0% cumulative reduction across four clusters.\n\n"
        "Immediately past K=4, diminishing returns flatten the slope sharply: adding a fifth cluster trims only 17.6% down to 495.9, while K=6 through 8 shrink by just 9.4%, 7.2%, and 7.5% as arbitrary cuts fracture cohesive tribes.\n\n"
        "Because smooth curves alone can look subjective rather than decisive, banking teams never rely on a naked Elbow plot—combining this K=4 bend with our global Calinski-Harabasz peak of 2,424.8 and 0.5672 Silhouette."
    ),
    14: (
        "Multi-Metric K Selection",
        "Combining multiple independent clustering diagnostics converts K=4 from subjective analyst intuition into an airtight Risk Committee recommendation—and proves why trusting any single scalar metric alone fails. Across our K=2 through 8 sweep, three quantitative signals converge simultaneously onto four behavioral cohorts.\n\n"
        "First, Elbow Inertia reduction tracks WCSS plunging 65.0% cumulatively from 1,718.4 at K=2 down to 602.1 at K=4 (-49.7% then -30.2%), before braking abruptly to -17.6% at K=5 and single-digit drops beyond. Relying on raw minimum Inertia fails because it monotonically favors K=N.\n\n"
        "Second, the Calinski-Harabasz Variance Ratio Criterion divides between-cluster dispersion SSB by within-cluster scatter SSW normalized for degrees of freedom—peaking globally at 2,424.8 strictly at K=4 before declining to 2,259.3 at K=5.\n\n"
        "Third, Silhouette remains solid at 0.5672 while delivering clean commercial separability—rejecting K=2's deceptive 0.6398 peak that merges 74.42% default Revolvers with 11.79% Dormants. Grounding cluster count in Elbow decay, global Calinski-Harabasz peak, and risk-coherent Silhouette ensures teams never stake marketing budgets on one fragile metric."
    ),
    15: (
        "Internal Clustering Leaderboard",
        "This seven-row unlabeled clustering leaderboard across K equals 2 through 8 brings together all three Scikit-Learn internal diagnostics on identical standardized inputs—showing both why K=4 wins and why K=2, K=3, and K=5 through 8 fail. Direction rules matter: higher Silhouette toward +1 wins margin cohesion, higher Calinski-Harabasz wins between-to-within density, and lower Davies-Bouldin near zero wins minimal overlap.\n\n"
        "Following the progression from K=2 through K=4 shows crisp statistical alignment. At K=2, Silhouette hits 0.6398 yet fails commercially by merging 74.4% Revolvers with 11.8% Dormants; at K=3, Everyday and Dormants remain mixed. At K=4, WCSS hits its -65.0% cumulative bend (602.1, -30.2% knee), Calinski-Harabasz reaches its global maximum of 2,424.8, Davies-Bouldin stays compact at 0.6309, and Silhouette holds strong at 0.5672.\n\n"
        "As soon as K pushes past four or five clusters, internal quality degrades across the board: marginal WCSS cuts drop to 9.4% at K=6, Calinski-Harabasz falls to 1,696.0 by K=8, and Davies-Bouldin climbs past 1.0498 to 1.2447 as arbitrary partitions chop continuous cohorts.\n\n"
        "Without peeking at a single GoodBad outcome or reference label, all three geometric indices converge cleanly onto K=4."
    ),
    17: (
        "Spend-Pool Bubble",
        "Only after K-Means and Ward Linkage finalize all four behavioral clusters completely label-free do we reattach GoodBad repayment outcomes post-hoc to uncover each cohort's commercial and capital-risk profile. Maintaining strict separation between unsupervised training and post-hoc auditing delivers an immediate strategic breakthrough over static plastic card_tier segmentation.\n\n"
        "Across our standardized profiles and risk-versus-spend bubble comparison, each discovered persona stands unmistakably apart. Affluent Global Travelers anchor $1.86 million in clean capped quarterly spend—49.6% of Apex's clean spend pool—while maintaining the portfolio's lowest default rate at 7.34%.\n\n"
        "Everyday Prime Transactors sustain $1.14 million in steady domestic card volume at a moderate 23.40% post-hoc default rate across 329 accounts, while 195 Dormant cardholders sit quietly at a low 11.79% default rate with just $0.08 million in current quarterly spend.\n\n"
        "Towering sharply above every peer cohort sit our 258 High-Utilization Revolvers—generating $0.67 million in spend while defaulting at an explosive 74.42% rate. Exposing three-quarters default risk purely from behavioral features proves why K=4 beats blanket portfolio rules and K=2 shortcuts."
    ),
    18: (
        "Persona Anatomy",
        "Comparing proportional shares across quarterly spend pool, account headcount, credit utilization, and default concentration proves mathematically why undifferentiated mass promotions destroy bank P&L compared with K=4 persona targeting. Roughly one-fifth of cardholders generates nearly half of clean spend volume, while a separate quarter drives the vast majority of credit losses.\n\n"
        "On the revenue side, our 218 Affluent Global Travelers represent just 21.8% of accounts yet generate $1.86 million in clean capped quarterly spend—49.6% of Apex's $3.75 million clean capped pool, averaging $8,532 per card at 7.34% default with only 16 defaults. Everyday Prime Transactors form our largest headcount at 329 cards (32.9%), driving $1.14 million at $3,473 average and 23.40% default.\n\n"
        "On the risk side, our 258 High-Utilization Revolvers (25.8% of cards) carry 78.0% utilization and default at 74.42%, accounting for 192 of the portfolio's 308 defaults—more than 62% of every credit loss at Apex! Sending a blanket 2% cashback blast across all cards wastes margin on Affluent travelers while pouring gasoline onto stressed Revolvers.\n\n"
        "Meanwhile, 195 Dormant accounts (19.5%) earn $67.6K with 6.1% utilization and safe 11.79% risk yet spend only $387—offering clean low-risk activation upside."
    ),
    19: (
        "K=4 Persona Scorecard",
        "This canonical seed=42 Persona Scorecard serves as the single quantitative baseline for every breakout squad during our CMO-versus-CRO simulation—and enforces a crucial production engineering rule: bind downstream marketing actions to centroid behavioral traits rather than brittle cluster IDs 0 through 3, which shift randomly across retraining seeds.\n\n"
        "Persona 1, Affluent Global Travelers (n=218), averages $148.6K annual income and a $28,442 limit, spending $8,532 per quarter across a $1.86 million pool—49.6% of clean capped spend—at relaxed 19.4% utilization, 108.8 swipes, 32.8% FX share, and our safest 7.34% default rate. Persona 2, Everyday Prime Transactors (n=329), posts $78.0K income and an $11,427 limit, averaging $3,473 spend across $1.14 million at 30.2% utilization and 23.40% default.\n\n"
        "Persona 3, High-Utilization Revolvers (n=258), carries strained $52.3K income and a $5,419 limit, spending $2,592 across $0.67 million at maxed-out 78.0% utilization and 74.42% default. Persona 4, Dormant / Low-Engagement (n=195), earns $67.6K with an $8,575 limit yet spends just $387 across 4.8 swipes at 6.1% utilization and clean 11.79% default.\n\n"
        "Separating those four pools beats both unsegmented blanket campaigns and K=2 shortcuts cleanly."
    ),
    24: (
        "Ward Linkage",
        "Cells 5 through 7 of 07_Cardholder_Segmentation.ipynb demonstrate deterministic hierarchical corroboration alongside zero-leakage post-hoc auditing—proving our K=4 topology is genuine portfolio geometry rather than a lucky K-Means centroid seed. Executing AgglomerativeClustering with n_clusters=4 and linkage='ward' partitions all 1,000 standardized vectors deterministically with zero random initialization, achieving 0.5671 Silhouette right beside K-Means at 0.5672.\n\n"
        "That independent Ward solution recovers Apex's underlying behavioral personas at 0.9854 Adjusted Rand Index while matching stochastic K-Means at 0.9909 cross-algorithm agreement—proving both algorithms converge on virtually identical customer groups despite completely different optimization mechanics.\n\n"
        "Inside Cell 7, topology validation flows into our strict post-clustering audit and centroid-trait mapping pipeline. Rather than hardcoding volatile cluster numbers 0 through 3, we inspect unscaled cluster means for Spend, Utilization, and Cross-Border share to map each cluster dynamically onto action_map.\n\n"
        "With Good=1 and Bad=0 from Module 6, computing (1 - mean) * 100 reveals exact post-hoc default rates—7.34% Affluent, 23.40% Everyday, 74.42% Revolvers, and 11.79% Dormants—satisfying SR 11-7 independent challenge."
    ),
    28: (
        "Monthly PSI Creep",
        "This paired MLOps telemetry figure straight from Notebook 07 Cell 7 demonstrates why monthly Population Stability Index monitoring and stratified randomized holdouts must operate together—replacing blind annual reviews and biased before-after campaign claims in live banking production.\n\n"
        "On the left PSI monitor, our Month 1 production batch measures 0.0072 against the training baseline, holding comfortably inside the Green stability zone below 0.10. Once Month 6 macro credit stress pushes cardholder utilization upward by roughly 16.5 percentage points, PSI surges past the 0.25 Red Trigger to 1.7190—catching distribution drift immediately instead of waiting months for charge-offs to settle, halting automated promos, and triggering StandardScaler and centroid refitting.\n\n"
        "On the right Champion-Challenger chart, Notebook 07's 90/10 randomized split partitions all 1,000 cardholders into 920 Treated accounts and 80 Control Holdout accounts stratified cleanly across all four personas: 202 versus 16 in Affluent, 303 versus 26 in Everyday, 237 versus 21 in Revolvers, and 178 versus 17 in Dormants.\n\n"
        "Pairing monthly PSI triggers with 90/10 holdouts keeps both model calibration and causal marketing attribution mathematically honest."
    ),
    29: (
        "Before vs. After",
        "Criterion 4 of our Executive Rubric strictly rejects naive Before-versus-After revenue comparisons because historical snapshots confuse calendar seasonality with true promotional impact. Isolating genuine incremental marketing lift requires a parallel randomized control group experiencing identical macroeconomic conditions over the exact same calendar window.\n\n"
        "In an illustrative Q4 holiday campaign example, claiming promotional ROI by comparing treated Q4 spend at $5,245 against the same cardholders' Q3 baseline at $4,710 falsely attributes the entire $535 lift to the email offer—ignoring Q4 Black Friday shopping, holiday travel, and seasonal retail surges that raise spending even with zero marketing.\n\n"
        "Equally flawed is comparing email clickers against non-openers, which introduces severe self-selection bias because active, high-spending loyalists naturally engage with bank promotions far more often than dormant accounts regardless of the reward.\n\n"
        "Instead of falling for seasonality or selection traps, locking a stratified 10% randomized holdout inside each K=4 stratum (920 treated versus 80 untouched controls preserving exact 21.8%, 32.9%, 25.8%, and 19.5% shares) exposes both arms identically to holiday seasonality—proving true causal incrementality."
    ),
    33: (
        "Readiness Matrix",
        "This full certification readiness matrix maps every competency from Question Q1 through Question Q29 back to audited seed=42 NovaPay and Apex data—paired with the exact rejected metric trap for every question so exam candidates spot wrong distractors instantly.\n\n"
        "Questions Q1 through Q8 anchor Modules 1 and 2: Four-Party economics ($3.85M spend, 1.85% fees), $5,000 FP versus $150 FN asymmetry (why blind Accuracy fails), Platinum's 41.57% default hotspot, (1000, 16) shape, 9 bureau NaNs, Boxplots over histograms (Q8), and the 1,000-to-996 left-vs-inner join trap.\n\n"
        "Questions Q9 through Q17 seal Modules 3 and 4: +2.515 right skew (Mean > Median, Q16), Range (+120%) versus IQR (+3.5%, Q15), Pearson r inside [-1, +1] (Q17), 26.83% median imputation over zero-fill, $13,899 P99 over $7,763 Global IQR, OHE over ordinal A30–A34 (Q18), and split-first zero-leakage pipelines (Q19–Q20).\n\n"
        "Questions Q18 through Q29 solidify Modules 5 through 7: Adjusted R² over raw R² (Q21), OLS SSR/MSE (Q22), L1 Lasso zeroing over L2 Ridge (Q23), LogReg Sigmoid (Q24), ROC-AUC over blind Accuracy (Q25), depth-4 pruning over d=15 memorization (Q26), 200-tree Random Forest (Q27), and label-free K-Means Inertia plus Silhouette over raw Inertia/K=2 (Q28–Q29)."
    ),
    35: (
        "Graduation",
        "Congratulations on completing all 16 hours of the NovaPay and Apex National Bank Enterprise Data Analytics and Predictive Modeling curriculum—uniting banking unit economics, statistical diagnostics, machine learning engineering, and Federal Reserve SR 11-7 governance inside one cohesive platform. Every module connected systematically onto one seed=42 portfolio.\n\n"
        "Rather than memorizing isolated API calls, across seven notebooks you mastered why each chosen technique outperforms naive shortcuts: CFO Lasso forecasting (R-squared = 0.9811, $447 RMSE, WAPE 7.31%) over unstable Collinear OLS and $0-fragile MAPE; CRO Logistic Regression (0.8478 ROC-AUC, -53.0% loss at p >= 0.80) over blind 0.50 Accuracy and overfit trees; and CMO scaled K=4 clustering (Silhouette = 0.5672, ARI = 0.9946) over unscaled distance and max-Silhouette K=2.\n\n"
        "Three concrete habits translate this training directly into Monday-morning enterprise impact. First, complete the 29-Question Certification Exam inside the LMS targeting the 80% (24 of 29) passing benchmark backed by all seven notebooks, textbooks, and slide decks.\n\n"
        "Second, enforce split-first Pipeline isolation, tier-aware P99 winsorization, cost-tuned approval gates at 0.80, and ECOA disclosures; third, automate monthly PSI drift alerts and stratified 10% Champion-Challenger holdouts across every launch."
    ),
    36: (
        "Clustering Mathematics",
        "Welcome to our 15-slide Buffer and Deep-Dive Reserve for Module 7, delivering algorithmic proofs, production cluster-ID safety patterns, explicit PSI math, variance-reduced experimentation, and executive clinics—and explaining why our production choices beat tempting alternatives.\n\n"
        "Track A illuminates unsupervised mathematics internally: proving why k-means++ distance-squared seeding beats naive random starts to lock the 602.1 Inertia floor, dissecting why triangulating Silhouette (0.5672), Calinski-Harabasz (2,424.8), and Davies-Bouldin (0.6309) beats any single scalar index, showing why Ward linkage avoids Single-Linkage chaining, and clarifying when GMM or DBSCAN beat spherical K-Means.\n\n"
        "Track B tackles production MLOps and executive judgment: coding permutation-safe centroid mapping rather than fragile integer IDs 0 through 3, proving why symmetric PSI catches drift (0.0072 to 1.7190) instead of canceling +/- bucket shifts, decomposing PCA loadings (92.08% variance), winning K=2 versus K=4 CMO debates, and cutting 10% holdout variance ~3x with CUPED over naive t-tests.\n\n"
        "Track C audits five capstone pitch mistakes, maps our joint monthly scoring DAG, aligns governance terms, and drills six certification flashcards."
    ),
    38: (
        "Inside the Triad",
        "When Model Validation teams challenge how K=4 was chosen without ground-truth labels, triangulating across all three canonical Scikit-Learn internal cluster metrics builds an indisputable quantitative defense—proving mathematically why relying on any single clustering index misleads commercial judgment.\n\n"
        "Metric 1, Silhouette Score—(b_i minus a_i) divided by max(a_i, b_i) inside [-1, +1], where higher wins—measures boundary margin cohesion relative to the nearest neighboring cluster, scoring +0.5672 at K=4. Crucially, relying solely on argmax Silhouette selects K=2 (0.6398) simply because Affluent travelers sit far apart in behavioral space—catastrophically merging 74.42% default Revolvers with 11.79% Dormants!\n\n"
        "Metric 2, Calinski-Harabasz Variance Ratio Criterion, divides between-cluster centroid variance SSB/(K-1) by within-cluster scatter SSW/(N-K). Higher scores win density separation, and peaking globally at 2,424.8 strictly at K=4 refutes collapsed K=2 (1,905.8) and fragmented K=5 (2,259.3) splits.\n\n"
        "Metric 3, Davies-Bouldin Index, averages worst-case ratios of internal spread over centroid spacing where lower near zero wins—holding compact at 0.6309 at K=4 instead of fragmenting past 1.04 at K=6 and 1.2447 at K=8 across 1,000 cardholders."
    ),
    45: (
        "CUPED",
        "Here is an enterprise experimentation upgrade addressing a subtle statistical power bottleneck inside our 10% Champion-Challenger holdout controls. Across our 1,000-account portfolio, a 90/10 split leaves 920 Treated accounts against 80 Control accounts, meaning Dormant (195 accounts) contains only 17 control cards versus 178 treated, and Affluent (218 accounts) contains just 16 control cards versus 202 treated.\n\n"
        "Because quarterly card spend fluctuates widely across customers with a standard deviation around $3,041, a naive two-sample t-test comparing post-campaign Q4 spend averages between treated and control arms suffers wide, noisy confidence intervals that easily mask genuine promotional ROI.\n\n"
        "Rejecting naive post-only t-tests in favor of CUPED—Controlled-experiment Using Pre-Experiment Data—anchors onto Module 3's strongest temporal law: prev_quarter_spend correlates with next_quarter_spend at r = +0.97, or ~94% R-squared. Subtracting each cardholder's predictable pre-campaign baseline removes cross-customer spend variance cleanly.\n\n"
        "Adjusting outcomes via Y_cuped = Q4_Spend minus theta * (Q3_Spend minus mean_Q3), where theta = Cov(Q4, Q3) / Var(Q3), shrinks residual variance by (1 - r^2) down toward 6%, tightening A/B confidence intervals nearly threefold without biasing randomized treatment effects."
    ),
}
