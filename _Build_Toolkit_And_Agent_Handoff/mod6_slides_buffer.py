from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

FOOTER_TAG = "Module 6: Buffer & Deep-Dive Reserve"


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
    r.text = "FACILITATOR BUFFER & DEEP-DIVE RESERVE  •  SLIDES 36–50 (MATH, SHAP, ENSEMBLES & DEBATES)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.65), Inches(1.40), Inches(12.0), Inches(1.15))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Module 6 Classification Clinics,\nEnsemble Theory & Fair Lending Debates"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(30); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tracks = [
        ("TRACK A • THEORY & TREES (37–41)", "Log-odds & cross-entropy loss, PR-AUC vs ROC-AUC on rare fraud, Gini split step math, Logistic C tuning, Bagging vs Boosting.", T.TEAL),
        ("TRACK B • EXPLAIN & DEBATE (42–45)", "TreeSHAP ECOA pipeline, Reliability Brier calibration, LogReg vs RF CRO Audit Debate, Cutoff loop code.", T.GOLD),
        ("TRACK C • FAIR LENDING & DRILLS (46–50)", "Reject inference bias, class_weight vs cutoff tuning, 10-term Glossary, 6 Rapid Flashcards & Keys.", T.RED),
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
                  "Deploy Slides 37–50 across this 4-hour session whenever learners finish GridSearchCV labs early or request deep SR 11-7 / ensemble coaching.",
                  style="gold", left=0.65, top=5.85, width=12.04, height=0.82)
    tb_f = s.shapes.add_textbox(Inches(0.65), Inches(6.95), Inches(12.0), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = f"Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  {FOOTER_TAG}  •  Slide 36 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "BUFFER SLIDE 36 | Module 6 Reserve Directory",
                "Slides 36–50 support your 4-hour core delivery with 15 deep classification, calibration, compliance, and ensemble clinics.",
                "Pick tracks matched to your risk team's current maturity.",
                "Would the team like to explore TreeSHAP & Reliability Calibration (Track B) or Bagging vs XGBoost Boosting (Slide 41) next?")

    # =========================================================================
    # SLIDE 37: Math Clinic — Log-Odds & Binary Cross-Entropy Log-Loss
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 37/50 • MATHEMATICAL INTUITION", "Why Logistic Regression Optimizes Binary Cross-Entropy Instead of MSE", "BUFFER 37/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "ODDS → LOG-ODDS (LOGIT) LINK", [
        ("Probability → Odds:", "`Odds = p / (1 - p)` spans `[0, +∞)` (`p=0.80 -> Odds = 4:1` in favor of Good!)."),
        ("Log-Odds (Logit):", "`z = ln(p / (1 - p)) = β₀ + β·X` spans `(-∞, +∞)`—symmetric around `z = 0` (`p = 0.50`)!"),
        ("Sigmoid Inverse:", "Solving for `p` yields `p = 1 / (1 + e^-z)` smoothly!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "BINARY CROSS-ENTROPY (LOG-LOSS)", [
        ("Loss Formula:", "`L = -(1/n) Σ [ yᵢ·ln(pᵢ) + (1 - yᵢ)·ln(1 - pᵢ) ]`"),
        ("Why Log-Loss Beats MSE Here:", "1. Strictly convex (guaranteed single global optimum!). 2. Confident wrong predictions (`p=0.99` on Bad=0!) suffer exponential penalty `-ln(0.01) = 4.61` instead of capped `1.0²`!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "CONFIDENCE PUNISHMENT RULE",
                  "Log-Loss teaches credit models extreme humility: predicting `99%` certainty on an actual defaulter hits loss far harder than predicting an honest `60%`!",
                  style="gold")
    T.add_footer(s, 37, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 37 | Log-Odds & Binary Cross-Entropy",
                "Demystify how Logistic Regression works algebraically: probabilities `[0,1]` become Odds `[0,∞)` become smooth additive Log-Odds `(-∞, +∞)`, and optimizing convex Cross-Entropy Log-Loss punishes overconfident defaults heavily.",
                "Trace `p=0.80 -> Odds 4:1 -> ln(4)=+1.386` threshold correspondence cleanly.",
                "If a model predicts `P(Good) = 0.999` on an account that actually defaults (`y=0`), what happens to `-ln(1 - 0.999)`? (`6.91` massive penalty—forcing extreme humility!)")

    # =========================================================================
    # SLIDE 38: Threshold Analytics — PR-AUC vs ROC-AUC on 99:1 Rare Fraud
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 38/50 • RARE-EVENT ANALYTICS", "When ROC-AUC Can Mislead: PR-AUC Under 0.5% Extreme Fraud Imbalance", "BUFFER 38/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "APEX CREDIT DEFAULT (30.8% BAD → ROC-AUC IDEAL)", [
        ("Class Balance:", "Apex has `30.8%` Bad (`308 / 1,000`)—moderately balanced!"),
        ("Result:", "`ROC-AUC (0.8463)` & Confusion Matrix cleanly measure both FP (`$5K`) and TN without distortion."),
    ], accent=T.TEAL, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "EXTREME RARE FRAUD (0.2% FRAUD → USE PR-AUC!)", [
        ("ROC Mirage:", "With `998,000` legit swipes and `2,000` frauds, approving `10,000` false alarms gives `FPR = 10k/998k = 1.0%` (`ROC-AUC = 0.99`!)—yet Precision is just 16% (84% customer friction!)!"),
        ("Cure (`average_precision_score`):", "Precision–Recall AUC (PR-AUC) ignores massive True Negatives and exposes false fraud alert bursts immediately!"),
    ], accent=T.RED, body_size=10.0)
    T.add_callout(s, "BALANCED VS RARE EVENT METRIC PICKER",
                  "Keep `ROC-AUC` (`0.8463`) for standard underwriting (`5%–40%` defaults); add `PR-AUC` whenever fraud/AML base rates fall below `1%`!",
                  style="navy")
    T.add_footer(s, 38, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 38 | PR-AUC vs ROC-AUC Under Rare Fraud",
                "Prevent a huge blind spot when graduates transition from underwriting (`30.8%` defaults) to payments fraud (`0.2%` fraud): `ROC-AUC` looks falsely rosy (`0.99`) when True Negatives number in the millions, so always monitor `Precision-Recall AUC` on `<1%` minority events!",
                "Contrast 1.0% FPR looking tiny yet generating 84% wasted fraud calls!",
                "Why isn't `PR-AUC` affected by adding 10 million extra obvious legitimate transactions? (Neither Precision nor Recall uses True Negatives `TN`!)")

    # =========================================================================
    # SLIDE 39: Tree Algebra Clinic — Exact Gini Calculation Step by Step
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 39/50 • CART MATH CLINIC", "Manual CART Split Calculation: Computing Gini Gain on Late Payments", "BUFFER 39/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "STEP 1: PARENT NODE IMPURITY (N = 1,000)", [
        ("Class Counts:", "`692` Good (`p = 0.692`) | `308` Bad (`1 - p = 0.308`)."),
        ("Parent Gini:", "`G_parent = 1 - (0.692² + 0.308²) = 2 × 0.692 × 0.308 = 0.4263`!"),
    ], accent=T.NAVY, body_size=10.2)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "STEP 2: SPLIT AT late_payments_12m == 0 VS >= 1", [
        ("Left (`late == 0`, n=712):", "`19.1%` Bad (`80.9%` Good) → `G_L = 2(0.809)(0.191) = 0.3090`."),
        ("Right (`late >= 1`, n=288):", "`59.7%` Bad (`40.3%` Good) → `G_R = 2(0.403)(0.597) = 0.4812`."),
        ("Weighted Child Gini:", "`0.712(0.3090) + 0.288(0.4812) = 0.3586` → Gain = `0.0677`!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "GREEDY SEARCH ACROSS EVERY THRESHOLD",
                  "CART loops every numeric threshold (`util <= 49.5%`, `late <= 0.5`, ...) and selects the split maximizing `G_parent - Weighted_G_child`!",
                  style="gold")
    T.add_footer(s, 39, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 39 | Hand-Computed Gini Split Gain",
                "Walk step-by-step through how Sklearn chooses tree splits mathematically: parent impurity `0.4263` drops cleanly to `0.3586` (`Gain = 0.0677`) when splitting zero late payments (`712` accounts) from 1+ late payments (`288` accounts)!",
                "Check `0.712 + 0.288 = 1.000` sample weighting.",
                "What would weighted child Gini equal if a completely useless split divided `Good/Bad` identically `69.2% / 30.8%` on both sides? (`0.4263` → Gain = `0.0000`!)")

    # =========================================================================
    # SLIDE 40: Logistic Regularization Clinic — Tuning Penalty C = 1/α
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 40/50 • SKLEARN REGULARIZATION CLINIC", "Wait—Why Does LogisticRegression(C=1.0) Invert Ridge Alpha?", "BUFFER 40/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CRITICAL PARAMETER INVERSION TRAP: C = 1 / α", [
        ("Module 5 (Ridge / Lasso):", "LARGER `alpha` (`α=25`) = STRONGER penalty (more shrinkage)!"),
        ("Module 6 (LogisticRegression):", "`C = 1 / λ` = INVERSE regularization strength! SMALLER `C` (`C=0.01`) = STRONGER penalty! Larger `C` (`C=100`) = weak penalty!"),
        ("Default Penalty:", "Sklearn applies `L2` shrinkage with `C=1.0` automatically—requiring `StandardScaler`!"),
    ], accent=T.RED, body_size=10.0)
    T.add_code_panel(s, "L1 SPARSE LOGISTIC SCORECARD TUNING WITH LOGISTICREGRESSIONCV",
"""from sklearn.linear_model import LogisticRegression
pipe_sparse_lr = Pipeline([
    ("scaler", StandardScaler()),
    ("clf", LogisticRegression(penalty="l1", solver="liblinear", C=0.5, random_state=42))
])
# Uses L1 sparsity cleanly to prune noisy dummies while keeping high ROC-AUC!""",
        6.72, 1.25, 6.11, 4.65, code_size=8.6)
    T.add_callout(s, "SOLVER GOTCHA IN SKLEARN",
                  "Default `lbfgs` solver ONLY supports L2 (`penalty='l2'`)—switch to `solver='liblinear'` or `'saga'` whenever testing L1 sparse Logistic Regression!",
                  style="gold")
    T.add_footer(s, 40, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 40 | Logistic Regression C = 1/alpha Tuning",
                "Prevent a notorious parameter-direction confusion between Module 5 and Module 6: in Ridge/Lasso, big `alpha` means heavy regularization; in `LogisticRegression(C=...)`, `C` is INVERSE regularization (`small C = strong shrinkage`, `C=1000` approaches unpenalized)! Also show why `StandardScaler` is ALWAYS needed even on default `C=1.0` Logistic Regression.",
                "Highlight `solver='liblinear'` requirement when passing `penalty='l1'`.",
                "Between `C=0.01` and `C=100.0`, which Logistic Regression model allows larger feature weights (`less shrinkage`)? (`C=100.0`!)")

    # =========================================================================
    # SLIDE 41: Ensemble Depth — Bagging (Random Forest) vs Boosting (XGBoost)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 41/50 • ENSEMBLE LANDSCAPE", "Bagging (Random Forest) vs. Gradient Boosting (XGBoost / LightGBM)", "BUFFER 41/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Dimension", "Random Forest (Bagging — Mod 6)", "Gradient Boosting (XGBoost / LightGBM)"],
        [
            ["Tree Construction", "Parallel / Independent: 200 deep trees (`d=8`) built simultaneously", "Sequential: Each shallow tree (`d=3–5`) predicts residual errors of prior trees"],
            ["Primary Error Target", "Cuts Variance / Overfitting via bootstrap averaging", "Cuts Bias & Underfitting via iterative residual correction"],
            ["Overfitting Risk", "Very forgiving; adding more trees rarely overfits", "Can overfit noisy labels if `learning_rate` / `n_estimators` aren't early-stopped!"],
            ["Hyperparameters Key", "`n_estimators=200, max_depth=8, max_features='sqrt'`", "`learning_rate=0.05, max_depth=4, early_stopping_rounds`"],
            ["Banking Governance", "Top tabular baseline (`82.0%` Acc cleanly); low tuning friction", "Squeezes extra 1–2% AUC on huge 1M+ behavioral logs; demands TreeSHAP"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[2.25, 4.95, 5.133], font_size=9.2
    )
    T.add_callout(s, "TWO ENSEMBLE SUPERPOWERS",
                  "Random Forest averages deep independent trees to cut Variance (`Q27`); Gradient Boosting adds shallow sequential trees to eliminate Bias!",
                  style="teal")
    T.add_footer(s, 41, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 41 | Bagging vs Gradient Boosting",
                "Frame Random Forests cleanly inside the broader tabular ML ecosystem: Random Forest uses parallel Bootstrap Bagging to reduce high Variance, while Gradient Boosting (XGBoost/LightGBM) uses sequential error-correction trees to crush Bias!",
                "Highlight `max_depth=8` parallel vs `max_depth=3–5` sequential.",
                "If a dataset has heavy label noise where 10% of `GoodBad` labels were flipped accidentally, which ensemble resists overfitting noisy outliers better—Random Forest or un-tuned Boosting? (Random Forest!)")

    # =========================================================================
    # SLIDE 42: Explainability Clinic — Automated ECOA Adverse Action Generator
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 42/50 • PRODUCTION COMPLIANCE CODE", "Automating ECOA Adverse Action Reason Letters From Log-Odds & SHAP", "BUFFER 42/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "CONCRETE PYTHON ECOA ADVERSE ACTION GENERATOR (ZERO BLACK BOX!)",
"""ECOA_MAP = {
    "credit_utilization_pct": "Proportion of revolving credit balances to limits is too high",
    "late_payments_12m":      "Recent delinquent credit obligations reported within 12 months",
    "CreditHistory_A31":      "Limited seasoned external revolving trade lines",
    "annual_income_k":        "Insufficient verified household income relative to requested line",
}
def explain_denial(x_scaled_row, beta_vec, feat_names, top_k=3):
    contrib = pd.Series(x_scaled_row * beta_vec, index=feat_names)
    worst = contrib[contrib < 0].nsmallest(top_k)   # Top negative shifts reducing P(Good)!
    return [ECOA_MAP.get(k, f"Risk profile driver: {k}") for k in worst.index]""",
        0.50, 1.22, 8.35, 4.72, code_size=8.5)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 4.72, "AUDIT TRAIL LOGGING", [
        ("Exact Mathematical Attribution:", "`x_scaled_i * beta_i` equals exact Shapley contribution in linear Logistic Regression (`Log-Odds = β₀ + Σ φᵢ`)!"),
        ("Deterministic Top-3 List:", "Stores exact top 3 denial drivers cleanly inside database audit tables alongside timestamp and cutoff `0.80`."),
    ], accent=T.NAVY, body_size=9.4)
    T.add_callout(s, "DIRECT PRODUCTION INTEGRATION",
                  "Notice for standardized linear models, exact SHAP values reduce cleanly to `βᵢ · x_scaled_i`—zero approximation noise!",
                  style="navy")
    T.add_footer(s, 42, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 42 | Coding Automated ECOA Denial Letters",
                "Show risk engineers how easy it is to wire exact applicant-level ECOA notices cleanly in 8 lines of Python: multiply each applicant's scaled features by `lr.coef_[0]`, pick the 3 most negative drivers dragging `P(Good)` under `0.80`, and map to Compliance-approved consumer phrasing.",
                "Highlight that `x_scaled * beta` equals exact linear Shapley attribution.",
                "Why shouldn't a protective positive factor (`CreditHistory_A34`, contributing `+0.65`) ever appear on an applicant's Adverse Action Denial list? (Filter `contrib < 0` first!)")

    # =========================================================================
    # SLIDE 43: Calibration Clinic — Reliability Diagrams & Brier Score
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 43/50 • PROBABILITY CALIBRATION CLINIC", "Beyond ROC-AUC: Checking Brier Score & Calibration Curves Before Cutoffs", "BUFFER 43/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "RANKING (`ROC-AUC`) != PROBABILITY CALIBRATION", [
        ("ROC-AUC Limitation:", "Multiplying every predicted probability by `0.5` keeps `ROC-AUC = 0.8463` unchanged—yet breaks cutoff `p >= 0.80` completely!"),
        ("True Calibration Test:", "Among 100 applicants scored at `P(Good) ≈ 0.80`, roughly `80` out of `100` MUST actually repay cleanly (`y = 1`)!"),
        ("Brier Score:", "`mean((y - p)²)` measures BOTH discrimination AND calibration error cleanly (lower = better!)."),
    ], accent=T.NAVY, body_size=9.9)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "CALIBRATING TREES & RANDOM FORESTS", [
        ("Why LogReg Calibrates Naturally:", "Minimizing Cross-Entropy Log-Loss optimizes well-calibrated odds directly!"),
        ("Why RF Needs Calibration:", "Random Forest bag averages pull extreme scores inward (`0.15..0.85`)."),
        ("Fix:", "Wrap `CalibratedClassifierCV(rf, method='isotonic', cv=5)` on `X_train` before deploying RF cutoffs!"),
    ], accent=T.TEAL, body_size=9.9)
    T.add_callout(s, "CALIBRATION BEFORE EXPECTED-LOSS DECISIONS",
                  "Never compute Expected Loss `P(Default) × $5,000` using uncalibrated scores—verify `calibration_curve` & Brier Score alongside `ROC-AUC`!",
                  style="gold")
    T.add_footer(s, 43, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 43 | Reliability Curves & Brier Score",
                "Teach a vital nuance separating `ROC-AUC` (pure ranking) from Calibration (honest probability values): when CROs multiply `(1 - P(Good)) × $5,000`, probabilities MUST match empirical frequencies (`80%` score = `80%` repayment)! Logistic Regression calibrates natively via Log-Loss, whereas Random Forests benefit from `CalibratedClassifierCV`.",
                "Highlight `Brier Score = mean((y - p)^2)` as probability MSE.",
                "If a model puts all Good customers at `0.55` and all Bad customers at `0.45`, what is its `ROC-AUC` vs its Calibration? (`ROC-AUC = 1.00`, yet Calibration is terrible at the `0.80` cutoff!)")

    # =========================================================================
    # SLIDE 44: Socratic CRO Debate — Interpretable LogReg vs RF Black Box
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 44/50 • SOCRATIC BOARDROOM DEBATE", "Credit Committee Clash: Ship Logistic Regression (0.8463) or Random Forest (82.0%)?", "DEBATE 44/50", badge_bg=T.RED, badge_fg=T.WHITE)
    stances = [
        ("MODEL RISK / LEGAL: 'SHIP LOGISTIC REGRESSION!'", [
            ("Position:", "'Top `ROC-AUC = 0.8463`, fewer baseline defaults (`26 vs 27`), smooth cutoff `0.80` saving `-49%`, and zero-overhead ECOA compliance!'"),
            ("Risk:", "Could slightly miss subtle non-linear interactions (`Platinum × Late × Util`) if macro mix shifts."),
        ], T.TEAL),
        ("ML LAB LEAD: 'SHIP RANDOM FOREST (82.0%)!'", [
            ("Position:", "'Highest overall Test Accuracy (`82.0%`), `89.6%` Good approval rate (`+$450` revenue on `n=250`), handles non-linear cliffs naturally!'"),
            ("Risk:", "Lower ranking `AUC (0.8161 < 0.8463)`, requires TreeSHAP & Isotonic calibration for audit defense."),
        ], T.GOLD),
        ("CHIEF RISK OFFICER RULING", [
            ("Resolution:", "Deploy Logistic Regression (`AUC 0.8463`, `p >= 0.80`) as Primary Automated Decisioning Engine; deploy RF in parallel shadow challenger monitoring!"),
        ], T.NAVY),
    ]
    for i, (sh, sitems, acc) in enumerate(stances):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + i * 4.18, 1.25, 3.98, 4.65, sh, sitems, accent=acc, title_color=tc, body_size=9.8)
    T.add_callout(s, "CLASSROOM VOTE BEFORE REVEALING CRO RULING",
                  "Have half the room argue Legal/LogReg and half argue ML/RF for 3 minutes—emphasize that ROC-AUC + Asymmetric P&L + Regulatory Speed favors LogReg here!",
                  style="navy")
    T.add_footer(s, 44, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 44 | Boardroom Debate: LogReg vs Random Forest",
                "Run a high-energy 3-minute Credit Committee debate pitting Legal/Audit (`LogReg 0.8463 AUC`) against ML Lab (`RF 82.0% Accuracy`). Reveal why Logistic Regression wins underwriting deployment AND RF adds high value as a shadow challenger.",
                "Highlight `26` FP vs `27` FP alongside `0.8463` vs `0.8161` AUC.",
                "Remember `$5,000` FP vs `$150` FN: notice why 1 single extra False Positive (`27` vs `26`) costs `$5,000`, wiping out the margin of 33 extra Good accounts!")

    # =========================================================================
    # SLIDE 45: Code Clinic — Vectorized Threshold Loss Sweep Plot Script
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 45/50 • AUTOMATED PROFIT CURVE CODE", "10-Line Profit Sweep Finding Global Minimum Expected Loss Cutoff", "BUFFER 45/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "DYNAMIC THRESHOLD SCANNING (COVERS τ = 0.20 TO 0.90 IN MILLISECONDS)",
"""cutoffs = np.arange(0.20, 0.91, 0.05)
sweep = pd.DataFrame([eval_cutoff_pnl(y_te, p_lr, round(c, 2)) for c in cutoffs])
best_row = sweep.loc[sweep["loss_usd"].idxmin()]

print(sweep.loc[sweep["cutoff"].isin([0.50, 0.65, 0.70, 0.75, 0.80])])
# Verified Holdout (n=250):
# cutoff=0.50 -> FP=26, FN=21, bad_recall=0.662, loss_usd=$133,150
# cutoff=0.80 -> FP=12, FN=51, bad_recall=0.844, loss_usd=$67,650  (-49.2%!)""",
        0.50, 1.22, 12.333, 4.65, code_size=8.8)
    T.add_callout(s, "NEVER HARDCODE CUTOFFS WITHOUT RE-SWEEPING QUARTERLY",
                  "If charge-off severity rises from `$5,000` to `$7,500` during a recession, changing ONE argument `cost_fp=7500` re-optimizes bank credit cutoffs automatically!",
                  style="teal")
    T.add_footer(s, 45, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 45 | Dynamic Profit-Curve Sweep Code",
                "Show engineers how clean automated cost-optimization is: a 3-line sweep dynamically adjusts approval cutoffs whenever macroeconomic charge-off losses (`cost_fp`) or card margins (`cost_fn`) shift.",
                "Highlight exact `idxmin()` retrieval finding `$67,650` automatically.",
                "During an economic downturn where average default loss rises from `$5,000` to `$8,000`, which way will `sweep['loss_usd'].idxmin()` push the optimal approval threshold—up or down? (Higher/stricter!)")

    # =========================================================================
    # SLIDE 46: Fair Lending Reject-Inference Challenge
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 46/50 • ADVANCED CREDIT RISK BIAS", "Reject Inference: Why Training Only on Past Approved Cards Biases New Models", "BUFFER 46/50", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "SELECTION BIAS IN RETRAINING CYCLES", [
        ("The Blind Spot:", "If Apex starts rejecting every applicant with `p(Good) < 0.80` today, two years from now we ONLY observe `GoodBad` repayment labels on people who passed `>= 0.80`!"),
        ("Consequence:", "Future datasets lack low-score examples (`Sample Selection Bias`), warping retrained Logistic weights on thin-file `A30` applicants!"),
    ], accent=T.RED, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "INDUSTRY REJECT-INFERENCE SOLUTIONS", [
        ("1. Champion–Challenger Controlled Exploration (`10%`):", "Approve a carefully capped `$500` low-limit exploration sliver (`Mod 7 Champion-Challenger`) or external credit-bureau swap-set data!"),
        ("2. Reweighting / Parceling:", "Weight rare low-score approvals cleanly by inverse approval probability (`Propensity Weighting`) during SR 11-7 recalibration."),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "BRIDGING TO MODULE 7 EXPERIMENTAL CONTROLS",
                  "Module 7's `10%` Champion–Challenger holdout control protects banks against BOTH marketing echo chambers AND credit reject-inference blind spots!",
                  style="navy")
    T.add_footer(s, 46, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 46 | Reject Inference & Controlled Exploration",
                "Give senior risk analysts a strategic lens on Model Generation #2: once a strict `0.80` cutoff rejects high-risk groups, future internal datasets suffer missing repayment labels on declined populations ('Reject Inference')—solved via external bureau benchmarks or controlled low-limit Champion-Challenger pilots.",
                "Connect directly to Module 7's 10% experimental control.",
                "Why can't you evaluate future default risk on declined applicants using only internal ledger logs? (They never received a card to default on!)")

    # =========================================================================
    # SLIDE 47: class_weight='balanced' vs Threshold Tuning (0.50 → 0.80)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 47/50 • COST-SENSITIVE TUNING CLINIC", "Why Post-Fit Cutoff Tuning (0.80) Beats class_weight='balanced'", "BUFFER 47/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "WHAT class_weight='balanced' DOES", [
        ("Behavior:", "Reweights training loss equally (`50/50`) by magnifying Bad `30.8%` errors `1.6x` during `.fit()`."),
        ("Hidden Drawback:", "DISTORTS predicted probabilities away from true empirical `69.2/30.8` base odds—breaking expected dollar loss math `P(Bad) × $5,000`!"),
    ], accent=T.GOLD, title_color=T.RGBColor(0x9A, 0x6B, 0x00), body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "WHY CUTOFF SWEEPING (p >= 0.80) WINS", [
        ("Preserves True Probabilities:", "Fits clean, un-warped Logistic probabilities (`ROC-AUC 0.8463`) matching real risk odds."),
        ("Flexible Business Lever:", "Allows Finance & CROs to dial cutoff (`0.70 → 0.80`) anytime charge-off costs fluctuate—WITHOUT retraining a single weight!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "DECISION SCIENCE BEST PRACTICE",
                  "Keep predicted probabilities HONEST during `.fit()`; apply `$5,000 vs $150` business asymmetry strictly at the decision threshold (`p >= 0.80`)!",
                  style="teal")
    T.add_footer(s, 47, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 47 | class_weight='balanced' vs Threshold Tuning",
                "Clarify an essential Sklearn modeling choice: novices reach immediately for `class_weight='balanced'`, which distorts predicted probabilities! Keeping unweighted Log-Loss keeps true probability calibration intact (`0.8463 AUC`), while shifting the approval cutoff `p >= 0.80` optimizes P&L transparently without touching weights.",
                "Highlight that CFO cost shifts require NO model retraining under threshold tuning.",
                "If a model uses `class_weight='balanced'`, can you plug its output probability `p` directly into `p * $5,000` expected loss? (NO—probabilities are artificially inflated toward 50/50!)")

    # =========================================================================
    # SLIDE 48: Module 6 Executive Glossary (10 Key Classification Terms)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 48/50 • EXECUTIVE GLOSSARY", "Module 6 Reference Lexicon: 10 Default Risk & Ensemble Terms", "BUFFER 48/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Term", "Crisp Banking & Classification Definition"],
        [
            ["Logistic Regression", "Linear log-odds binary classifier (`Good=1/Bad=0`) using Sigmoid `[0,1]` (`ROC-AUC = 0.8463`, Q24)."],
            ["Sigmoid Function", "`σ(z) = 1/(1 + e^-z)` compressing `(-∞, +∞)` scores smoothly inside `[0.0, 1.0]` probability bounds."],
            ["ROC-AUC", "Threshold-free ranking probability (`0.8463`) that a random Good outranks a random Bad (Q25)."],
            ["Bad Recall", "Share of actual defaulters caught cleanly (`66.2% @ 0.50` → `84.4% @ 0.80`, cutting FP `26→12`)."],
            ["Asymmetric Cutoff", "Setting `p(Good) >= 0.80` due to `$5,000 FP vs $150 FN` ratio, slashing holdout loss `-49%` (`$67,650`)."],
        ],
        left=0.50, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_styled_table(s,
        ["Term", "Crisp Banking & Classification Definition"],
        [
            ["Gini / Entropy", "CART split impurity criteria (`0 = pure leaf`); minimizes child disorder across raw thresholds cleanly."],
            ["Overfitting (d=15)", "Unconstrained `120-leaf` tree memorizing `100.0%` Train yet dropping to `70.8%` Test (Q26)."],
            ["GridSearchCV Pruning", "Cross-validated depth cap (`max_depth=4`), healing tree generalization `0.6773 → 0.7908` AUC."],
            ["Random Forest", "200 bagged + feature-randomized trees (`d=8`), winning top `82.0%` Test Acc via variance cut (Q27)."],
            ["SHAP & Prior Odds", "ECOA applicant denial drivers (`β·z`) + Bayes intercept shift adjusting `70/30` sample to `95/5` prod."],
        ],
        left=6.78, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_callout(s, "RISK & COMPLIANCE LEXICON",
                  "Bookmark Slide 48 alongside Module 6 notebooks—connects statistical classification terms cleanly to SR 11-7 & ECOA banking governance.",
                  style="gold")
    T.add_footer(s, 48, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 48 | Module 6 Executive Glossary",
                "Review all 10 high-frequency classification and credit governance definitions cleanly.",
                "Highlight how Sigmoid, ROC-AUC, Pruning, and Bagging connect cleanly to Q24–Q27.",
                "Ready for our 6-card Classification Speed Drill?")

    # =========================================================================
    # SLIDE 49: Bonus Lightning Flashcards A–F
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 49/50 • LIGHTNING FLASHCARDS", "Six 15-Second Classification & Risk Drills (No Laptops!)", "DRILL 49/50", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    cards = [
        ("FLASHCARD A", "Logistic Regression has 'Regression' in its name—does it predict continuous dollars or binary classes via Sigmoid?", T.NAVY),
        ("FLASHCARD B", "Which model swept Top `ROC-AUC = 0.8463` vs Top Test Accuracy = `82.0%`?", T.TEAL),
        ("FLASHCARD C", "Raising Logistic cutoff `0.50 → 0.80` lifts Bad Recall to `84.4%`. What exact dollar loss does it slash from `$133,150`?", T.GOLD),
        ("FLASHCARD D", "Unpruned Tree (`d=15, 120 lvs`): `100.0% Train → 70.8% Test`. Name BOTH diagnosis and GridSearchCV depth fix!", T.RED),
        ("FLASHCARD E", "Name BOTH randomization techniques that let Random Forest (`200 trees`) beat a single tree!", T.NAVY_MID),
        ("FLASHCARD F", "What federal rule requires exact SHAP / Log-Odds reason codes whenever an applicant scores `< 0.80`?", T.RED),
    ]
    for i, (fh, fb, acc) in enumerate(cards):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 3) * 4.18, 1.25 + (i // 3) * 2.38, 3.98, 2.20,
                         fh, [fb], accent=acc, title_color=tc, body_size=10.1)
    T.add_callout(s, "90-SECOND COHORT RAPID POLL",
                  "Lock answers A–F across the room before displaying Slide 50's Answer Key & launching Module 7!",
                  style="navy")
    T.add_footer(s, 49, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 49 | Rapid-Fire Classification Flashcards",
                "Run Flashcards A–F right before launching our final 2-hour sprint in Module 7!",
                "Pause 15 seconds per card.",
                "Watch Flashcard E carefully—make sure learners name BOTH Bootstrap sampling (rows) AND random feature subsets (columns)!")

    # =========================================================================
    # SLIDE 50: Flashcard Answer Key & Launch Gate to Module 7 Capstone
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 50/50 • FLASHCARD SOLUTIONS & FINAL LAUNCH", "Flashcard Key A–F & Ready-to-Advance Gate to Module 7 Capstone", "DONE 50/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Card", "Exact Verified Answer", "Canonical Evidence & Exam Tie"],
        [
            ["A", "Binary Classification via Sigmoid `1/(1+e^-z)` in `[0, 1]`", "Maps unbounded log-odds cleanly to probabilities (`Q24`)"],
            ["B", "Top `ROC-AUC`: LogReg (`0.8463`) | Top Acc: RF (`82.0%`)", "LogReg (`81.2%` Acc) ranks risk best; RF (`200 trees, d=8`) wins base Acc (`Q25`)"],
            ["C", "`$67,650` (`-49%` loss cut — `$65,500` saved on `n=250`!)", "False Approvals cut `26 → 12`, Bad Recall jumps `66.2% → 84.4%`"],
            ["D", "Diagnosis: Overfitting (High Variance) | Fix: Pruning `max_depth=4`", "GridSearchCV `d=4` rescues Test Acc `70.8%→76.4%` & AUC `0.6773→0.7908` (`Q26`)"],
            ["E", "Bootstrap Sampling (Bagging) + Random Feature Subsets (`max_features`)", "Decorrelates 200 trees cleanly, slashing ensemble variance (`Q27`)"],
            ["F", "ECOA / Regulation B (backed by Federal Reserve SR 11-7)", "Requires applicant-specific negative SHAP/Log-Odds denial codes + `70/30` calibration!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.65, 5.45, 6.233], font_size=9.3,
        cell_fills={(r, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for r in range(6)}
    )
    T.add_callout(s, "MODULE 6 COMPLETE — PROCEED TO MODULE 7 (SEGMENTATION, MLOps & CAPSTONE)",
                  "All 50 slides (35 Core + 15 Reserve), 6 canonical classification visuals, `-49%` P&L proof, SR 11-7 SHAP governance, and Q24–Q27 verified! Next: 07_Cardholder_Segmentation.ipynb!",
                  style="gold")
    T.add_footer(s, 50, 50, FOOTER_TAG)
    T.set_notes(s, "CLOSEOUT 50/50 | Flashcard Key & Module 7 Capstone Launch",
                "Confirm 100% agreement across Cards A–F and officially launch the final 2-hour Module 7 finale (`07_Cardholder_Segmentation.ipynb`): K=4 Unsupervised Clustering (`Elbow 1,828 -> 673`, `Silhouette 0.5794`, `ARI 0.9915`), our 4 Behavioral Personas (`Affluent, Everyday, High-Util, Dormant`), Monthly PSI & 10% Champion–Challenger governance, CMO Capstone Breakouts, and the 29-Question Certification Exam!",
                "Confirm learners have Notebook 07 ready and launch cleanly!",
                "Ready to tackle the CMO's behavioral persona discovery without touching a single target label?")
