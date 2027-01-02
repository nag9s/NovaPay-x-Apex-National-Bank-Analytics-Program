from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

CH = "/home/antigravity/work/charts_mod6"
MASTER_IMG11 = "/home/antigravity/work/extracted_master_imgs/mslide11_img4.png"
FOOTER_TAG = "Module 6: Default Risk Classification & Ensembles"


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
    r.text = "ENTERPRISE DATA ANALYTICS & PREDICTIVE MODELING  •  MODULE 6 OF 7 (HOURS 11–14)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.75), Inches(1.22), Inches(11.9), Inches(1.75))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Supervised Classification & Ensembles:\nCRO Default Risk, Cutoffs & SR 11-7 Governance"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(33); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tb3 = s.shapes.add_textbox(Inches(0.75), Inches(3.05), Inches(11.8), Inches(0.55))
    r3 = tb3.text_frame.paragraphs[0].add_run()
    r3.text = "4-Hour CRO Risk Centerpiece  |  06_Default_Risk_Classification.ipynb (75/25 n=250)  |  Q24–Q27"
    r3.font.name = T.FONT_MAIN; r3.font.size = T.Pt(14.5); r3.font.color.rgb = T.RGBColor(0xE2, 0xE8, 0xF0)

    kpis = [
        ("LOGREG ROC-AUC ★", "0.8463", "81.2% Test Acc (Top ranking!)", T.TEAL),
        ("CUTOFF LOSS SLASH", "-49% Saved!", "$133,150 → $67,650 (p≥0.80)", T.GOLD),
        ("UNPRUNED DT SHOCK", "100% → 70.8%", "d=15, 120 leaves overfits!", T.RED),
        ("RANDOM FOREST ★", "82.0% Test Acc", "200 trees, d=8 (AUC 0.8161)", T.GOLD),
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

    T.add_callout(s, "CRO MANDATE SOLVED: PROTECTING AGAINST $5,000 CHARGE-OFFS",
                  "One $5,000 FP default wipes out $270,270 of spend! Raising Logistic threshold p>=0.50 → 0.80 lifts Bad Recall 66.2% → 84.4% and cuts expected holdout loss 49% ($65,500 saved)!",
                  style="gold", left=0.75, top=5.88, width=11.82, height=0.86)

    tb_f = s.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(11.8), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = "Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  Module 6 of 7  •  Slide 1 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "00:00–05:00 | Module 6 Cover & CRO Default Mandate",
                "Welcome to Hours 11–14 (Module 6: Supervised Classification & Ensembles)—the 4-hour Chief Risk Officer centerpiece! Remember Module 1's stark asymmetric math: approving ONE Bad default costs $5,000 while turning away a Good customer loses $150. Over the next 4 hours, we build regulated classifiers on our stratified 75/25 holdout (`n=250`), optimize decision thresholds (`p >= 0.80` cutting loss 49%!), defeat Decision Tree overfitting (`100% -> 70.8%`), and unlock Random Forests (`82.0%`) + SHAP / ECOA compliance!",
                "Have learners load `06_Default_Risk_Classification.ipynb` and execute Cell 1.",
                "If approving a bad applicant costs 33.3× more than blocking a good applicant, should our classifier accept default `p >= 0.50` probability cutoffs?")

    # =========================================================================
    # SLIDE 2: 4-Hour Session Pacing Architecture
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • 240-MINUTE RUN OF SHOW", "4-Hour CRO Classification Blueprint: Sigmoid to Random Forest & SHAP", "CORE 02/35")
    T.add_chevron_flow(s, [
        ("HOUR 1 (0–60m)", "Logistic Reg\n& Odds Ratios", "Sigmoid [0,1], 0.8463\nROC-AUC, 81.2% Acc,\nlog-odds interpretation", T.NAVY, T.WHITE),
        ("HOUR 2 (60–120m)", "Thresholds &\nP&L Cutoff 0.80", "Confusion Matrix,\nBad Rec 66%→84.4%,\nLoss -49% ($67.6K)", T.TEAL, T.WHITE),
        ("HOUR 3 (120–180m)", "Decision Trees\n& Overfit Shock", "Gini/Entropy splits;\nd=15 100%→70.8%\nvs GridSearch d=4", T.RED, T.WHITE),
        ("HOUR 4 (180–240m)", "Random Forest\n& SR 11-7 Gov", "200 trees d=8 (82.0%),\nSHAP/ECOA, 70/30\nPrior & Q24–Q27", T.GOLD, T.NAVY_DARK),
    ], top=1.22, height=1.75)
    T.add_styled_table(s,
        ["Hour Block", "Window", "Core Risk Models & Artifacts", "Certification Tie"],
        [
            ["Hour 1", "000–060m", "75/25 stratified split (n=250); Scaled Logistic Regression (AUC 0.8463)", "Q24: Sigmoid maps log-odds to [0, 1]"],
            ["Hour 2", "060–120m", "Confusion Matrices, ROC curves, Asymmetric cutoff sweep (0.50 → 0.80)", "Q25: ROC-AUC & Recall/Precision metrics"],
            ["Hour 3", "120–180m", "Gini vs Entropy; Unpruned DT (d=15, 120 lvs) vs GridSearchCV (d=4)", "Q26: Overfitting & max_depth pruning cure"],
            ["Hour 4", "180–240m", "Random Forest (200 trees, d=8 → 82.0%); SHAP ECOA & 70/30 recal", "Q27: Bagging & random subspaces variance drop"],
        ],
        left=0.50, top=3.20, width=12.333, height=2.68, col_widths=[1.2, 1.4, 5.7, 4.033], font_size=9.4
    )
    T.add_callout(s, "HIGH-STAKES EXAM & CRO MILESTONE",
                  "Module 6 closes out both the highest-ROI business savings ($65,500 on 250 holdout apps!) AND 4 core certification exam checkpoints (Q24–Q27).",
                  style="teal")
    T.add_footer(s, 2, 50, FOOTER_TAG)
    T.set_notes(s, "05:00–08:00 | 4-Hour Curriculum Pacing",
                "Here is our 4-hour plan across Hours 11–14. Hour 1 builds Logistic Regression (`0.8463 AUC`). Hour 2 turns probability scores into exact dollar P&L cutoffs (`0.80` saving 49% of charge-offs!). Hour 3 unleashes an unpruned Decision Tree (`100% -> 70.8%` shock) and cures it cleanly via `GridSearchCV`. Hour 4 ensembles 200 trees (`82.0%` Test Acc) and meets Federal Reserve SR 11-7 & ECOA compliance.",
                "Highlight each hour's tie to Exam Q24, Q25, Q26, and Q27.",
                "Notice our convention before running Cell 1: does `GoodBad == 1` mean Good Payer or Default? (`GoodBad == 1` is Good; `0` is Default!)")

    # =========================================================================
    # SLIDE 3: Canonical Master Overview (mslide11_img4.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • MASTER BENCHMARK SNAPSHOT", "Canonical ROC-AUC Discrimination & Asymmetric Loss Optimization Curve", "CORE 03/35")
    T.add_fitted_picture(s, MASTER_IMG11, 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "MASTER CLASSIFICATION BREAKTHROUGH (MASTER SLIDE 11)",
                  "Left: Logistic Regression wins highest ROC-AUC (0.8463) vs Random Forest (0.8161) vs Unpruned DT collapse (0.6773). Right: Raising cutoff p>=0.50→0.80 slashes expected loss $133K→$68K!",
                  style="navy")
    T.add_footer(s, 3, 50, FOOTER_TAG)
    T.set_notes(s, "08:00–13:00 | Master ROC Curves & Asymmetric Loss Curve",
                "Show the centerpiece graphic (`mslide11_img4.png`): on the left, all four ROC curves confirm Logistic Regression ranks risk best overall (`AUC = 0.8463`), while the unpruned Decision Tree (`0.6773`) droops dramatically! On the right, witness pure financial alchemy: sliding cutoff `p(Good)` from naive `0.50` (`$133K`) up to `0.80` plunges expected charge-off loss monotonically down to `$68K` (`$67,650`)!",
                "Point to the steep downward cost curve from `0.50 ($133K)` through `0.70 ($100K)` down to `0.80 ($68K)`.",
                "If Logistic Regression stays identical (`0.8463 ROC-AUC`) at BOTH cutoffs `0.50` and `0.80`, how can moving the threshold save `$65,500`? (Threshold moves trade minor `$150` FNs to prevent devastating `$5,000` FPs!)")

    # =========================================================================
    # SLIDE 4: 5-Part Concept Breakdown — Binary Classification & Sigmoid (Q24)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • 5-PART CONCEPT BREAKDOWN (EXAM Q24)", "Logistic Regression: Mapping Linear Log-Odds Into [0, 1] Via Sigmoid", "EXAM Q24", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_five_part_grid(
        s, "LOGISTIC REGRESSION & THE SIGMOID FUNCTION σ(z)",
        what_txt=[("Definition:", "Supervised binary classification converting linear log-odds z = b0 + b*X into calibrated probabilities P(Good) in [0, 1] via 1 / (1 + e^-z)."),
                  ("Worked Sigmoid:", "At z = +1.39, Odds = e^1.39 = 4:1 and P(Good) = 4 / (1 + 4) = 0.80 (80.0% predicted repayment probability!).")],
        why_txt=[("Banking Need:", "Linear OLS generates impossible values (-0.25 or +1.42) that break credit risk cutoffs and pricing models."),
                 ("Odds Transparency:", "Each weight exp(b_j) turns straight into an auditable odds multiplier for Risk Committee sign-off.")],
        how_txt=[("Pipeline Rule:", "Standardize numerics (StandardScaler), OHE categories (drop='first'), and fit LogisticRegression() on binary GoodBad."),
                 ("Probability API:", "Always call predict_proba(X_test)[:, 1] for scores and ROC-AUC—never pass hard 0/1 predict() classes.")],
        when_txt=[("Best Fit:", "Primary regulated credit scorecards (SR 11-7 / ECOA) demanding smooth probabilities and additive reason codes."),
                  ("Watch Out:", "Despite its name it is Classification, NOT Regression—and unscaled features distort L2 weights.")],
        visa_txt=[("Business Problem:", "CRO needs calibrated default probabilities across 250 test accounts rather than rigid binary guesses."),
                  ("Worked Walkthrough:", "Logistic Regression leads all 4 models at ROC-AUC = 0.8463 (81.2% Acc @ 0.50); shifting cutoff to P(Good) >= 0.80 trims FP 26 -> 12."),
                  ("Action & Result:", "Slashes test-batch expected charge-off loss 49% ($133,150 -> $67,650) with plain ECOA log-odds explanations.")]
    )
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q24)",
                  "Classic exam trap: Despite its name, Logistic Regression solves Classification (NOT continuous regression!) using the Sigmoid / Logistic curve to bound output strictly in `(0, 1)`!",
                  style="gold")
    T.add_footer(s, 4, 50, FOOTER_TAG)
    T.set_notes(s, "13:00–22:00 | 5-Part Breakdown: Logistic Regression & Sigmoid (Q24)",
                "Address the famous naming irony right away for Certification Q24: Logistic Regression is a Classification algorithm, NOT Regression! It runs a linear combination `z` through the S-shaped Sigmoid function `1 / (1 + e^-z)` so predictions always land strictly inside `[0, 1]`.",
                "Walk clockwise through the 5-Part Grid focusing on why OLS fails probability bounds (`<0` or `>1`).",
                "If linear score `z = 0`, what exact probability does Sigmoid `1 / (1 + e^0)` output? (`1 / (1 + 1) = 0.50`!)")

    # =========================================================================
    # SLIDE 5: Complete 4-Model Classification Leaderboard (Canonical Master Slide 12)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • CANONICAL CLASSIFIER LEADERBOARD", "Four-Model Benchmark on Stratified 75/25 Holdout (n=250, seed=42)", "CORE 05/35")
    T.add_styled_table(s,
        ["Classification Model (p >= 0.50 Base)", "Train Acc", "Test Acc", "Good Recall", "Bad Recall", "ROC-AUC", "Bad Approved (FP)"],
        [
            ["1. Logistic Regression (Scaled Baseline) ★", "83.5%", "81.2%", "87.9%", "66.2%", "0.8463 ★", "26  (-$130K FP)"],
            ["2. Decision Tree (Unpruned, d=15, 120 lvs)", "100.0% ⚠", "70.8%", "75.7%", "59.7%", "0.6773", "31  (-$155K FP)"],
            ["3. Decision Tree (GridSearchCV, d=4)", "83.9%", "76.4%", "81.5%", "64.9%", "0.7908", "27  (-$135K FP)"],
            ["4. Random Forest (200 trees, d=8) ★", "86.4%", "82.0% ★", "89.6%", "64.9%", "0.8161", "27  (-$135K FP)"],
        ],
        left=0.50, top=1.25, width=12.333, height=3.35,
        col_widths=[4.25, 1.15, 1.25, 1.30, 1.30, 1.35, 1.733], font_size=9.3,
        cell_fills={(0, 5): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (3, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (1, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (1, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (1, 6): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_panel_card(s, 0.50, 4.78, 12.333, 1.18, "STRATEGIC LEADERBOARD READING", [
        ("Two Champions — Two Roles:", "Random Forest wins raw Accuracy (`82.0%`) at cutoff `0.50`; Logistic Regression wins ranking power (`ROC-AUC = 0.8463`) + fewest False Approvals (`26`) + ECOA simplicity!"),
    ], accent=T.NAVY, body_size=9.9)
    T.add_callout(s, "WAIT UNTIL HOUR 2 THRESHOLD OPTIMIZATION",
                  "Even Champion Logistic Regression (`0.50` default) still approves `26` Bad accounts (`$130K` charge-offs)! Hour 2 raises cutoff to `0.80` to slash those `26` down to `12`!",
                  style="gold")
    T.add_footer(s, 5, 50, FOOTER_TAG)
    T.set_notes(s, "22:00–35:00 | Four-Model Canonical Benchmark Table (Master Slide 12)",
                "Project the exact `Master Slide 12` 4-model classifier table (`n=250` test: 173 Good / 77 Bad). Walk every row: (1) Logistic Regression tops ranking (`ROC-AUC = 0.8463`), (2) Unpruned Decision Tree memorizes 100.0% Train across 120 leaves then crashes 29.2 points to 70.8% Test, (3) GridSearchCV `d=4` heals Test AUC to `0.7908`, and (4) 200-tree Random Forest captures top `82.0%` accuracy!",
                "Highlight how `Good=1` means `FP` = approving a Bad borrower (`26` bad approvals at $5K each).",
                "At `p >= 0.50`, Logistic Regression lets `26` out of `77` Bad borrowers through (`66.2%` Bad Recall)—why is `26` still far too expensive?")

    # =========================================================================
    # SLIDE 6: Interpreting Logistic Regression Odds Ratios
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • EXECUTIVE EXPLAINABILITY", "Interpreting Logistic Odds Ratios exp(β): Exact Credit Risk Multipliers", "CORE 06/35")
    T.add_code_panel(s, "CELL 3 ODDS RATIO EXTRACTION ON SCALED LOGISTIC REGRESSION",
"""# Positive log-odds β_j > 0 -> raises odds of GOOD (1) standing (reduces default risk)
# Negative log-odds β_j < 0 -> reduces odds of GOOD (1) standing (raises default risk!)
odds_df = pd.DataFrame({
    "Feature": X_train.columns,
    "Log_Odds_Beta": lr_model.coef_[0],
    "Odds_Ratio_expB": np.exp(lr_model.coef_[0])   # Multiplicative odds per +1 SD shift!
}).sort_values("Log_Odds_Beta")""",
        0.50, 1.22, 12.333, 1.95, code_size=8.8)
    T.add_styled_table(s,
        ["Key Standardized Predictor", "Log-Odds Direction", "Odds Ratio Interpretation on Good=1 Standing"],
        [
            ["`credit_utilization_pct` (+1 SD)", "Strong Negative (`β < 0`)", "Odds ratio `< 0.35`: slashes odds of Good standing sharply (~`3x` default pressure)!"],
            ["`late_payments_12m` (+1 SD)", "Strong Negative (`β < 0`)", "Confirms Module 4's `4.17x` default jump—#1 delinquency trigger in adverse notices!"],
            ["`CreditHistory_A34` (vs A30)", "Positive (`β > 0`)", "Odds ratio `> 2.0`: captures A34 survivorship resilience (`81.0% vs 44.1%`) cleanly!"],
            ["`annual_income_k` & `credit_limit`", "Positive (`β > 0`)", "Higher capacity lifts repayment survival odds consistently."],
        ],
        left=0.50, top=3.35, width=12.333, height=2.58, col_widths=[3.00, 2.35, 6.983], font_size=9.2
    )
    T.add_callout(s, "REGULATORY SUPERPOWER OF LOGISTIC REGRESSION",
                  "Unlike neural nets, every coefficient converts directly via `exp(β)` into concrete odds multipliers approved seamlessly by Fair Lending & Risk Governance auditors!",
                  style="teal")
    T.add_footer(s, 6, 50, FOOTER_TAG)
    T.set_notes(s, "35:00–48:00 | Logistic Odds Ratios exp(β)",
                "Show risk modelers why CROs adore Logistic Regression: transforming slopes via `exp(β)` turns standardized features into direct Odds Ratios. Negative `β` lowers Good odds (drives default), positive `β` (`CreditHistory_A34`, income) raises Good odds.",
                "Highlight how `exp(0) = 1.0` marks a neutral predictor (`>1.0` protective, `<1.0` risky).",
                "If a predictor has standardized `Log-Odds β = +0.693`, what is its exact Odds Ratio `exp(0.693)`? (`2.0x`—doubles the odds of Good repayment per +1 SD!)")

    # =========================================================================
    # SLIDE 7: Sigmoid & Asymmetric Payoff Economics
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • COST-SENSITIVE DECISION THEORY", "Sigmoid Probability Curve Meets Asymmetric $5,000 Charge-Off Math", "CORE 07/35")
    T.add_fitted_picture(s, f"{CH}/mod6_sigmoid_and_pnl.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "33.3x COST ASYMMETRY RULE",
                  "Left: Sigmoid maps `z` continuously into `[0,1]`. Right: Approving Bad costs $5,000 vs declining Good loses $150 → Optimal threshold shifts `0.50 → 0.80`, slashing holdout loss `-49%` (`$133,150 → $67,650`)!",
                  style="red")
    T.add_footer(s, 7, 50, FOOTER_TAG)
    T.set_notes(s, "48:00–60:00 | Sigmoid & Asymmetric P&L Loss Economics",
                "Bridge Hour 1 directly into Hour 2 with this unforgettable visual (`mod6_sigmoid_and_pnl.png`). Look at the stacked bars on the right: at default `p=0.50`, red FP charge-off blocks (`26 × $5,000 = $130K`) crush gold FN fee losses (`21 × $150 = $3,150`) totaling `$133,150`! Moving threshold to `0.80` prevents 14 of those 26 bad approvals (`12 × $5,000 = $60K + 51 × $150 = $7,650`), netting `$67,650` (`$65,500` saved on 250 cards!).",
                "Point directly at the red-vs-gold bar components before the 10-minute Hour 1 break.",
                "Even though False Negatives rose from `21` to `51` (`+$4,500` missed fees), why was raising cutoff to `0.80` a massive win? (`-$70,000` charge-offs saved minus `$4,500` = `+$65,500` net P&L gain!)")

    # =========================================================================
    # SLIDE 8: 5-Part Concept Breakdown — Confusion Matrix, Recall & ROC-AUC (Q25)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • 5-PART CONCEPT BREAKDOWN (EXAM Q25)", "Classification Evaluation: Precision, Recall, Confusion Matrix & ROC-AUC", "EXAM Q25", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_five_part_grid(
        s, "CONFUSION MATRIX, BAD RECALL & ROC-AUC",
        what_txt=[("Definition:", "2x2 error grid separating TN, FP ($5K Bad approved), FN ($150 Good declined), TP, plus Recall and threshold-free ROC-AUC [0.5–1.0]."),
                  ("AUC Intuition:", "ROC-AUC equals the odds a random Good account receives a higher predicted P(Good) than a random Bad defaulter.")],
        why_txt=[("Banking Need:", "On a 69.2% Good book, blindly approving EVERYONE scores 69.2% Accuracy while swallowing 100% of principal write-offs!"),
                 ("Asymmetric P&L:", "Loss = (FP x $5,000) + (FN x $150)—catching defaulters outweighs marginal fee loss by 33.3x.")],
        how_txt=[("Worked Math:", "Cutoff 0.50: 26 FP ($130K) + 21 FN ($3,150) = $133,150 | Cutoff 0.80: 12 FP ($60K) + 51 FN ($7,650) = $67,650!"),
                 ("Python API:", "Run confusion_matrix(y_test, y_pred) and roc_auc_score(y_test, pipe.predict_proba(X_test)[:, 1]).")],
        when_txt=[("Best Fit:", "Evaluating all binary credit, fraud, and churn engines wherever FP and FN financial penalties diverge."),
                  ("Watch Out:", "NEVER pass binary predict() into roc_auc_score()—only continuous predict_proba()[:, 1] ranks full curves.")],
        visa_txt=[("Business Problem:", "At default p >= 0.50, Logistic Regression approves 26 of 77 holdout defaulters ($130K loss) while touting 81.2% Accuracy."),
                  ("Worked Walkthrough:", "Raising cutoff to p >= 0.80 lifts Bad Recall 66.2% -> 84.4% (65/77 caught), preventing 14 write-offs (-$70K) for only +$4.5K FN cost."),
                  ("Action & Result:", "Slashes test-batch net loss 49% ($133,150 -> $67,650), proving Expected Loss + ROC-AUC (0.8463) beat raw Accuracy.")]
    )
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q25)",
                  "Exam Rule: What primary metric evaluates a binary classifier's overall ranking power across ALL probability thresholds (paired with Confusion Matrix / Recall)? ROC-AUC!",
                  style="gold")
    T.add_footer(s, 8, 50, FOOTER_TAG)
    T.set_notes(s, "60:00–70:00 | 5-Part Breakdown: ROC-AUC & Confusion Matrix (Q25)",
                "Welcome back for Hour 2! Tear down the naive Accuracy myth immediately: if 69.2% of Apex customers are Good, a dumb hardcoded script `return 'Approve Everyone'` gets 69.2% Accuracy while approving 100% of defaults! Use Confusion Matrices + Default Recall + threshold-free ROC-AUC (`Exam Q25`) instead!",
                "Highlight how `ROC-AUC = 0.8463` reflects ranking quality BEFORE picking a threshold.",
                "What does `ROC-AUC = 0.50` represent mathematically? (Pure random coin flip—50/50 chance a random Good outscores a random Bad!)")

    # =========================================================================
    # SLIDE 9: Confusion Matrix Showdown — Cutoff 0.50 vs 0.80
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • CONFUSION MATRIX TRANSFORMATION", "Side-by-Side Confusion Matrices: Cutting False Approvals 26 → 12", "CORE 09/35")
    T.add_fitted_picture(s, f"{CH}/mod6_confusion_matrices.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "EXACT 250-ACCOUNT MATH VERIFIED",
                  "p>=0.50: 51 TN + 152 TP = 81.2% Acc, 26 FP (-$130K) + 21 FN (-$3,150) = $133,150  |  p>=0.80: 65 TN + 122 TP = 74.8% Acc, 12 FP (-$60K) + 51 FN (-$7,650) = $67,650!",
                  style="teal")
    T.add_footer(s, 9, 50, FOOTER_TAG)
    T.set_notes(s, "70:00–85:00 | Side-by-Side Confusion Matrix Walkthrough",
                "Walk every single quadrant of these two exact Confusion Matrices (`n=250`: `77` Actual Bad top row / `173` Actual Good bottom row). Watch what happens when we move cutoff from `0.50` (left) to `0.80` (right): caught defaults jump `51 -> 65` (`84.4%` Bad Recall!), False Approvals collapse `26 -> 12`, and total dollar loss plunges `$133,150 -> $67,650` EVEN THOUGH raw Accuracy dipped from `81.2%` to `74.8%`!",
                "Trace top-right quadrant (`FP = 26 -> FP = 12`) explicitly.",
                "Spot the exact Accuracy paradox: if your boss only graded Accuracy (`81.2%` vs `74.8%`), they'd fire you for choosing the `0.80` cutoff that just saved `$65,500`! How do we prevent that?")

    # =========================================================================
    # SLIDE 10: Threshold Optimization Sweep (0.50 → 0.80 Curve)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • PROFIT-CURVE CALIBRATION", "Sweeping Approval Cutoffs (0.50 → 0.80): Dollar P&L Table & Intuition", "CORE 10/35")
    T.add_styled_table(s,
        ["Approval Cutoff P(Good >= τ)", "Bad Approved (FP)", "Bad Recall (% Caught)", "Good Declined (FN)", "Expected Loss ($)", "Savings vs 0.50"],
        [
            ["τ = 0.50 (Sklearn Default)", "26  (-$130,000)", "66.2% (51/77)", "21  (-$3,150)", "$133,150", "Baseline"],
            ["τ = 0.60", "~24", "~68.8%", "~27", "~$124,000", "+$9,150"],
            ["τ = 0.65", "~22", "~71.4%", "~31", "~$114,000", "+$19,150"],
            ["τ = 0.70", "~19", "~75.3%", "~37", "~$100,000", "+$33,150"],
            ["τ = 0.75", "~16", "~79.2%", "~43", "~$90,000", "+$43,150"],
            ["τ = 0.80 (CRO Optimal ★)", "12  (-$60,000)", "84.4% (65/77)", "51  (-$7,650)", "$67,650 ★", "+$65,500 (-49%!)"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.80, col_widths=[2.65, 1.85, 2.05, 1.85, 1.95, 1.983], font_size=9.2,
        cell_fills={(5, c): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for c in range(6)} |
                   {(0, 4): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_panel_card(s, 0.50, 5.15, 12.333, 0.82, "BAYESIAN OPTIMAL THRESHOLD FORMULA", [
        ("Economics Cutoff:", "In general theory, `P(Good) >= Cost_FP / (Cost_FP + Cost_FN) = 5,000 / 5,150 = 97%` for unconditional deny—constrained in practice near `0.75–0.85` to preserve growth!"),
    ], accent=T.NAVY, body_size=9.4)
    T.add_callout(s, "PRODUCTION POLICY RECOMMENDATION",
                  "Approve cleanly at `p >= 0.80` (`$67,650` loss); route borderline `[0.50, 0.80)` applicants into reduced starter credit lines or human underwriting review!",
                  style="gold")
    T.add_footer(s, 10, 50, FOOTER_TAG)
    T.set_notes(s, "85:00–102:00 | Sweeping Probability Cutoffs for Expected Loss",
                "Walk every step along the cutoff curve from `mslide11_img4.png`: `0.50 ($133,150) → 0.60 (~$124K) → 0.65 (~$114K) → 0.70 (~$100K) → 0.75 (~$90K) → 0.80 ($67,650)`. Notice the real-world banking playbook: don't blindly reject `[0.50, 0.80)` customers—approve `>= 0.80` instantly and steer `0.50–0.80` into lower Classic credit limits!",
                "Trace Row 1 down to Row 6 in Teal showing `-49%` net loss reduction.",
                "What happens if you push cutoff all the way to `τ = 0.99`? (Default loss drops near $0, yet Apex approves almost zero cards and forfeits growth revenue!)")

    # =========================================================================
    # SLIDE 11: ROC-AUC Meaning & Class Imbalance Immunity
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • PROBABILITY RANKING POWER", "What ROC-AUC = 0.8463 Actually Means: Pairwise Discrimination Intuition", "CORE 11/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "PAIRWISE PROBABILITY DEFINITION OF ROC-AUC", [
        ("Intuitive Meaning:", "Pick ONE random Good payer and ONE random Bad defaulter from Apex's holdout: `84.63%` of the time, Logistic Regression assigns a HIGHER `P(Good)` score to the Good payer!"),
        ("Why Threshold-Free:", "AUC integrates True Positive Rate vs False Positive Rate across EVERY possible threshold from `0.0` to `1.0` cleanly."),
        ("Ranking Scale:", "`0.50` = random guess; `0.68` (`Unpruned DT`) = weak; `0.8463` = strong prime underwriting grade!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "WHY .predict() VS .predict_proba() MATTERS", [
        ("Sklearn Bug Risk:", "`roc_auc_score(y_test, model.predict(X_test))` passes HARD 0/1 classes instead of continuous probabilities—collapsing score falsely!"),
        ("Mandatory Exact Call:", "ALWAYS pass `model.predict_proba(X_test)[:, 1]` into `roc_auc_score` AND cutoff sweeps (`>= 0.80`)!"),
        ("Class Order Check:", "Check `model.classes_` (`[0, 1]`): `[:, 1]` gets `P(Good=1)` cleanly."),
    ], accent=T.RED, body_size=10.0)
    T.add_callout(s, "CODING BUG TRAP IN SKLEARN",
                  "Passing binary `.predict(X_test)` into `roc_auc_score()` instead of `.predict_proba(X_test)[:, 1]` drops our `0.8463` AUC artificially down to `~0.77`!",
                  style="red")
    T.add_footer(s, 11, 50, FOOTER_TAG)
    T.set_notes(s, "102:00–120:00 | ROC-AUC Interpretation & .predict_proba() Trap",
                "Give learners both the plain-English interpretation of `ROC-AUC = 0.8463` (84.6% chance any random Good account ranks above any random Bad account) AND catch a common Sklearn coding mistake: NEVER pass `.predict()` into `roc_auc_score()`—ALWAYS pass `.predict_proba()[:, 1]`!",
                "Confirm learners break cleanly at 02:00 before returning for Decision Trees & Overfitting.",
                "In `model.predict_proba(X_test)[:, 1]`, what does column index `[:, 0]` hold? (`P(Bad = 0)` = probability of default!)")

    # =========================================================================
    # SLIDE 12: 5-Part Concept Breakdown — Decision Trees & Impurity (Q26)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • 5-PART CONCEPT BREAKDOWN", "Decision Trees: Recursive Gini/Entropy Splitting & Nonlinear Rules", "CORE 12/35")
    T.add_five_part_grid(
        s, "CLASSIFICATION DECISION TREE (CART / GINI IMPURITY)",
        what_txt=[("Definition:", "Non-parametric flowchart splitting cardholders recursively via threshold rules (util <= 49.5%) into purer default vs healthy buckets."),
                  ("Worked Gini:", "Gini = 2*p*(1 - p) = 0.50 at an even 50/50 node, dropping to 0.0 when every leaf holds one pure class.")],
        why_txt=[("Banking Need:", "Captures nonlinear policy cliffs natively (Util > 75% AND Late >= 2 -> 79.6% risk) without manual interaction engineering."),
                 ("Zero Scaling:", "Evaluates raw thresholds in dollars and percentages—needs ZERO StandardScaler preprocessing.")],
        how_txt=[("CART Loop:", "Tests candidate cutpoints, picks the steepest weighted Gini drop, and splits children until hitting stopping constraints."),
                 ("Pruning Cure:", "Use GridSearchCV(scoring='roc_auc') to cap max_depth=4 (<= 16 clean leaves) and enforce min_samples_leaf.")],
        when_txt=[("Best Fit:", "Discovering interpretable credit rules (d=3–4) and serving as base trees inside 200-tree Random Forests."),
                  ("Watch Out:", "Unpruned trees grow d=15 (120 tiny leaves), memorizing training quirks unless depth/leaf limits are locked!")],
        visa_txt=[("Business Problem:", "Unpruned Decision Tree grows 15 levels deep (120 leaves), boasting 100.0% Train Acc while failing live underwriting."),
                  ("Worked Walkthrough:", "On n=250 holdout cards, d=15 collapses -29.2 pts to 70.8% Test (AUC 0.6773); GridSearchCV pruning (max_depth=4) limits train fit to 83.9%."),
                  ("Action & Result:", "Rescues holdout Test Acc (+5.6 pts -> 76.4%) and AUC (+0.1135 -> 0.7908) with a readable 1-page credit policy tree.")]
    )
    T.add_callout(s, "SCALE-INVARIANCE REMINDER (FROM MODULE 4)",
                  "Decision Trees evaluate inequalities (`spend <= $3,400`) in raw dollars—multiplying all incomes by `1,000` leaves every single tree split identical!",
                  style="teal")
    T.add_footer(s, 12, 50, FOOTER_TAG)
    T.set_notes(s, "120:00–130:00 | Hour 3: Decision Trees & Recursive Splits",
                "Welcome to Hour 3! Switch from smooth linear Sigmoid scores to greedy recursive Decision Trees (`CART`). Highlight two major perks: zero `StandardScaler` needed and effortless capture of nonlinear `AND` cliffs—followed right away by Decision Trees' fatal flaw (overfitting!).",
                "Walk clockwise through the 5-Part Grid.",
                "At a completely mixed 50/50 node (`p=0.5`), what is the maximum Gini Impurity `2 × 0.5 × 0.5`? (`0.50` — vs `0.0` at a 100% pure leaf!)")

    # =========================================================================
    # SLIDE 13: Gini vs Entropy Impurity & Top RF Feature Drivers
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • SPLIT PURITY & DRIVERS", "Gini vs. Entropy Curves & Top Nonlinear Risk Drivers in Apex Bank", "CORE 13/35")
    T.add_fitted_picture(s, f"{CH}/mod6_gini_and_rf_importance.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "GINI VS ENTROPY PRACTICAL RULE",
                  "Left: Gini `2p(1-p)` peaks at `0.5` and Entropy peaks at `1.0`—producing 98%+ identical trees, with Gini (`default`) faster without logarithms! Right: Utilization & Late12m dominate splits.",
                  style="navy")
    T.add_footer(s, 13, 50, FOOTER_TAG)
    T.set_notes(s, "130:00–142:00 | Gini vs Entropy & Feature Importances",
                "Compare Gini (`0..0.5`) vs Entropy (`0..1.0`) visually on the left: both share the exact same bell-like concavity, hitting `0` at pure leaves (`p=0` or `p=1`). Gini avoids computing `log2()` at every node split, making it Sklearn's fast default. On the right, observe how `credit_utilization_pct` and `late_payments_12m` lead all tree split gain.",
                "Point to the red Risk drivers (`utilization`, `late12m`) at the top of the importance chart.",
                "Look at the right importance bars: remember that `Feature Importance` tells you HOW MUCH a variable splits defaults, NOT whether it's positive or negative—what tool adds sign direction? (SHAP & Odds Ratios!)")

    # =========================================================================
    # SLIDE 14: The Unpruned Overfitting Shock (100.0% Train → 70.8% Test)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • OVERFITTING DISASTER (EXAM Q26)", "The Overfitting Shock: Unpruned d=15 Tree (120 Leaves) Drops 29.2 Pts!", "EXAM Q26", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_fitted_picture(s, f"{CH}/mod6_overfitting_shock.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "DIAGNOSIS OF HIGH VARIANCE / MEMORIZATION",
                  "Unpruned Tree grows `depth=15` with `120` tiny leaves (some holding 1–2 training quirks!), scoring `100.0%` Train yet collapsing to `70.8%` Test (`AUC 0.6773`)—worse than naive heuristics!",
                  style="red")
    T.add_footer(s, 14, 50, FOOTER_TAG)
    T.set_notes(s, "142:00–156:00 | The Unpruned Decision Tree Overfitting Shock (Q26)",
                "STOP AND PROJECT THIS DRAMATIC FAILURE (`mod6_overfitting_shock.png`)! An unconstrained `DecisionTreeClassifier()` grows 15 levels deep across 120 hyper-specific leaves until it memorizes every single quirk of our 750 training accounts (`100.0% Train Accuracy!`). On the unseen 250 holdout accounts, Test Accuracy plunges 29.2 percentage points to `70.8%` (`AUC 0.6773`)!",
                "Point straight at the giant red disparity on bar pair #2 (`100.0%` vs `70.8%`).",
                "If a vendor pitches a credit risk model touting '100.0% training accuracy' without showing holdout AUC or depth limits, what single diagnostic word pops into your head? (Overfitting!)")

    # =========================================================================
    # SLIDE 15: Rescuing the Tree with GridSearchCV (max_depth=4)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • HYPERPARAMETER PRUNING (EXAM Q26)", "GridSearchCV Rescue: Pruning max_depth=15 → d=4 Recovers AUC 0.6773 → 0.7908", "CORE 15/35")
    T.add_code_panel(s, "CELL 5 GRIDSEARCHCV HYPERPARAMETER PRUNING PATTERN",
"""from sklearn.model_selection import GridSearchCV
from sklearn.tree import DecisionTreeClassifier

param_grid = {
    "max_depth": [2, 3, 4, 5, 6, 8],
    "min_samples_leaf": [5, 10, 20, 30],
    "criterion": ["gini", "entropy"]
}
grid_dt = GridSearchCV(DecisionTreeClassifier(random_state=42), param_grid, cv=5, scoring="roc_auc")
grid_dt.fit(X_train, y_train)
# Optimal Pruned Winner: max_depth=4 -> Train 83.9% | Test 76.4% (+5.6 pts!) | AUC 0.7908 (+0.1135!)""",
        0.50, 1.22, 8.25, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.95, 1.22, 3.88, 4.72, "PRUNING COMPARISON", [
        ("Before (`Unpruned d=15`):", "Train `100.0%` | Test `70.8%` | Gap `29.2 pts` | Leaves `120` | AUC `0.6773`."),
        ("After (`Pruned d=4`):", "Train `83.9%` | Test `76.4%` | Gap `7.5 pts` | Max `<=16` leaves | AUC `0.7908`!"),
        ("Bonus Policy Clarity:", "A depth-4 tree prints on 1 page cleanly for credit underwriters!"),
    ], accent=T.TEAL, body_size=9.5)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q26)",
                  "Key regularization controls curing Decision Tree overfitting: cap `max_depth` (`d=4`), raise `min_samples_leaf` (`>= 10–20`), or tune `ccp_alpha` cost-complexity pruning!",
                  style="gold")
    T.add_footer(s, 15, 50, FOOTER_TAG)
    T.set_notes(s, "156:00–180:00 | Rescuing Trees via GridSearchCV Pruning",
                "Demonstrate how 5-fold cross-validation (`GridSearchCV(..., scoring='roc_auc')`) tunes `max_depth=4` cleanly: training accuracy drops healthily (`100% -> 83.9%`) as memorization stops, while unseen Test Accuracy climbs +5.6 points (`70.8% -> 76.4%`) and ROC-AUC surges +0.1135 (`0.6773 -> 0.7908`)!",
                "Highlight `scoring='roc_auc'` inside GridSearchCV so CV picks depth by ranking power, not raw 0.50 accuracy.",
                "Before taking a break at 03:00: at `max_depth=4`, what is the maximum possible number of terminal leaves in a binary Decision Tree? (`2^4 = 16` leaves vs 120 bloated leaves!)")

    # =========================================================================
    # SLIDE 16: 5-Part Concept Breakdown — Random Forest Bagging (Exam Q27)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • 5-PART CONCEPT BREAKDOWN (EXAM Q27)", "Random Forest Ensembles: Cutting Variance With 200 Decorrelated Trees", "EXAM Q27", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_five_part_grid(
        s, "RANDOM FOREST CLASSIFIER (BAGGING + FEATURE SUBSAMPLING)",
        what_txt=[("Definition:", "An ensemble of 200 trees where each tree fits a bootstrap draw (~63.2% rows) and splits over random sqrt(p) feature subsets."),
                  ("Variance Law:", "Averaging 200 decorrelated tree probability votes cuts variance smoothly without flattening nonlinear rules.")],
        why_txt=[("Banking Need:", "Single unpruned trees collapse (100% -> 70.8% Test); 200 decorrelated voters shrink the Train-Test gap to just 4.4 pts (86.4% -> 82.0%)."),
                 ("Free Validation:", "Setting oob_score=True scores every tree on its held-out ~36.8% Out-of-Bag accounts.")],
        how_txt=[("Tuning Call:", "Fit RandomForestClassifier(n_estimators=200, max_depth=8, max_features='sqrt') cleanly on unscaled inputs."),
                 ("ECOA Clarity:", "Extract individual adverse-action reason codes across all 200 trees using TreeSHAP explanations.")],
        when_txt=[("Best Fit:", "Challenger risk & fraud engines capturing complex nonlinear interactions alongside Logistic scorecards."),
                  ("Watch Out:", "Without max_features='sqrt', top feature utilization dominates all 200 trees identically!")],
        visa_txt=[("Business Problem:", "CRO needs to capture compound Util x Late12m default cliffs without single-tree d=15 overfitting instability."),
                  ("Worked Walkthrough:", "200 depth-8 trees deliver top Test Accuracy (82.0%), top Good Recall (89.6% = 155/173), and ROC-AUC = 0.8161."),
                  ("Action & Result:", "Runs as SR 11-7 Challenger risk engine paired with ECOA TreeSHAP reason codes and 70/30 prior-odds monitoring.")]
    )
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q27)",
                  "Exam Rule: Why does a Random Forest generalize vastly better than a single Decision Tree? Two innovations working together: Bootstrap Sampling (Bagging) + Random Feature Subsets (`max_features`)!",
                  style="gold")
    T.add_footer(s, 16, 50, FOOTER_TAG)
    T.set_notes(s, "180:00–192:00 | Hour 4: Random Forest Bagging & Feature Randomness (Q27)",
                "Welcome to Hour 4! Teach the TWO twin engines behind Random Forests (tested directly in Q27): (1) Bootstrap Aggregating ('Bagging') trains each tree on a slightly different resampled dataset; (2) Random Feature Subspacing (`max_features='sqrt'`) blocks greedy `credit_utilization_pct` from hogging the root of all 200 trees, forcing trees to explore secondary signals like `late_payments_12m`, `A34`, and `spend_to_limit`!",
                "Trace the 5-Part Grid focusing on how decorrelation beats single-tree variance.",
                "If you grew 200 trees WITHOUT `max_features='sqrt'` (`max_features=all`), why would all 200 trees look nearly identical? (`credit_utilization_pct` dominates every root split, keeping tree errors correlated!)")

    # =========================================================================
    # SLIDE 17: Why 200 Trees (max_depth=8) Wins 82.0% Accuracy
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • ENSEMBLE MECHANICS", "How 200 Trees (d=8) Achieve 82.0% Accuracy & 89.6% Good Recall", "CORE 17/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "WISDOM OF 200 DECORRELATED CROWD VOTERS", [
        ("Variance Reduction (`Var / B`):", "Any single depth-8 tree can misclassify 4–5 borderline customers due to one noisy bootstrap draw."),
        ("Majority / Mean Probability Vote:", "Averaging `200` votes pushes accuracy to `82.0%` (highest across all 4 models!) and `89.6%` Good Recall (`155/173` healthy cards approved!)."),
        ("Train-Test Gap Controlled:", "`86.4%` Train vs `82.0%` Test = tight `4.4 pt` generalization margin (vs `29.2 pt` unpruned crash!)."),
    ], accent=T.TEAL, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "OOB (OUT-OF-BAG) BONUS AUDIT", [
        ("Free Validation Built In:", "Each bootstrap sample (~63.2% unique rows) leaves ~`36.8%` of accounts untouched ('Out-of-Bag')."),
        ("`oob_score=True`:", "Scores every tree strictly on its own unseen ~37% OOB customers—giving an instant cross-validation check without burning extra compute!"),
        ("Still Cap `max_depth=8`:", "Bounding depth keeps memory fast and avoids individual tree over-complexity."),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "RANDOM FOREST SWEET SPOT",
                  "Setting `n_estimators=200, max_depth=8` gives enough depth to learn `CreditHistory × Utilization × Late12m` interactions while ensemble averaging suppresses noise.",
                  style="navy")
    T.add_footer(s, 17, 50, FOOTER_TAG)
    T.set_notes(s, "192:00–200:00 | Deep Dive Into 200-Tree Random Forest Performance",
                "Highlight that Random Forest (`d=8`, `200 trees`) keeps Train-to-Test generalization tight (`86.4% -> 82.0%`, only 4.4 pts gap!) while beating every competitor on raw accuracy and Good Recall (`89.6%`). Also introduce `oob_score=True` as a free built-in bootstrap cross-validator.",
                "Point to the `4.4 pt` Train-Test gap vs `29.2 pt` on Unpruned DT.",
                "Does adding MORE trees (`200 -> 2,000`) inside a Random Forest cause overfitting? (Generally NO—adding trees monotonically stabilizes variance until plateauing!)")

    # =========================================================================
    # SLIDE 18: Logistic Regression (0.8463 AUC) vs Random Forest (82.0% Acc)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • MODEL ARCHITECTURE TRADEOFF", "Why Logistic Regression Leads ROC-AUC (0.8463) While RF Leads Accuracy (82.0%)", "CORE 18/35")
    T.add_styled_table(s,
        ["Decision Criterion", "Logistic Regression ★ (0.8463 AUC)", "Random Forest ★ (82.0% Acc)"],
        [
            ["Threshold-Free Ranking (ROC-AUC)", "0.8463 (#1) — cleanest monotonic tail rank!", "0.8161 (#2) — step-wise tree bins can clump ties"],
            ["Base Cutoff Accuracy (`0.50`)", "81.2% (`26` Bad Approved FP)", "82.0% (#1) (`27` Bad Approved FP)"],
            ["Cutoff Optimization (`p >= 0.80`)", "Smooth Sigmoid unlocks `-49%` loss (`$67,650`) cleanly!", "Tree vote fractions near `0.80` require isotonic recalibration"],
            ["Regulatory Explainability (ECOA / SR 11-7)", "Exact `exp(β)` weights & additive log-odds!", "Requires `TreeSHAP` wrapper across 200 trees"],
            ["Recommended Banking Role", "PRIMARY Production Underwriting Scorecard!", "CHALLENGER / Fraud Non-Linear Monitor!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[3.25, 4.55, 4.533], font_size=9.3,
        cell_fills={(4, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (0, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (1, 2): (T.RGBColor(0xFE, 0xF9, 0xE7), T.NAVY_DARK, True)}
    )
    T.add_callout(s, "MATURE BANKING INSIGHT",
                  "Higher complexity doesn't automatically win banking scorecards! Logistic Regression on well-engineered Module 4 ratios wins BOTH top ROC-AUC (`0.8463`) AND SR 11-7 simplicity!",
                  style="teal")
    T.add_footer(s, 18, 50, FOOTER_TAG)
    T.set_notes(s, "200:00–208:00 | LogReg vs Random Forest Champion Selection",
                "Address a classic boardroom moment: Random Forest won Accuracy (`82.0%` vs `81.2%`), yet Logistic Regression won `ROC-AUC` (`0.8463` vs `0.8161`) AND beat FP defaults (`26` vs `27`). Teach why banks deploy Logistic Regression as the Primary Production Scorecard and keep Random Forest running in Champion-Challenger monitoring to spot emerging nonlinear interactions!",
                "Highlight Row 5 assigning Primary vs Challenger roles cleanly.",
                "Why can't raw Random Forest probability votes (`fraction of 200 trees`) always be treated as perfectly calibrated probabilities without Platt or Isotonic scaling? (Bagging averages push predictions slightly away from extreme `0.0 / 1.0` edges!)")

    # =========================================================================
    # SLIDE 19: Complete Sklearn Classifier Pipeline Code
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • PRODUCTION CLASSIFICATION CODE", "Complete Notebook 06 Pipeline: Stratified Split, LogReg & Random Forest", "CORE 19/35")
    T.add_code_panel(s, "CANONICAL NOTEBOOK 06 BENCHMARK CODE (stratify=y, random_state=42)",
"""from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import roc_auc_score, accuracy_score, recall_score

X_tr, X_te, y_tr, y_te = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)

pipe_lr = Pipeline([("sc", StandardScaler()), ("clf", LogisticRegression(max_iter=1000, random_state=42))])
pipe_rf = RandomForestClassifier(n_estimators=200, max_depth=8, random_state=42)  # Scale-invariant!

pipe_lr.fit(X_tr, y_tr); pipe_rf.fit(X_tr, y_tr)
p_lr = pipe_lr.predict_proba(X_te)[:, 1]   # P(Good = 1)
print("LogReg AUC:", round(roc_auc_score(y_te, p_lr), 4))  # -> 0.8463""",
        0.50, 1.22, 12.333, 4.65, code_size=8.7)
    T.add_callout(s, "WHY stratify=y IS NON-NEGOTIABLE IN CLASSIFICATION",
                  "Setting `stratify=y` guarantees exact `69.2% Good / 30.8% Bad` (`173 Good / 77 Bad`) class balance inside `n=250` holdout so benchmark comparisons stay invariant!",
                  style="gold")
    T.add_footer(s, 19, 50, FOOTER_TAG)
    T.set_notes(s, "208:00–213:00 | Canonical Notebook 06 Code Walkthrough",
                "Walk line by line through the compact, leak-free Notebook 06 benchmark implementation: notice `StandardScaler` wraps inside `Pipeline` exclusively on Logistic Regression while `RandomForestClassifier(n_estimators=200, max_depth=8)` ingests features directly, and `stratify=y` locks exact `173 / 77` holdout proportions.",
                "Spotlight `[:, 1]` extracting `P(Good=1)` cleanly.",
                "If a classmate forgets `random_state=42` on `RandomForestClassifier`, why do Accuracy and Feature Importance change slightly every time they click Run? (Random bootstrap sampling + random feature subsampling!)")

    # =========================================================================
    # SLIDE 20: SR 11-7 & ECOA Adverse Action SHAP Governance
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • REGULATORY COMPLIANCE (SR 11-7 & ECOA)", "Black-Box Prohibition: Translating SHAP & Log-Odds Into Adverse Action Codes", "CORE 20/35")
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "ECOA / REGULATION B LEGAL REQUIREMENTS", [
        ("Federal Mandate:", "Whenever Apex declines a card application (`p(Good) < 0.80`), federal law requires providing the applicant specific Principal Adverse Action Reasons within 30 days."),
        ("SR 11-7 Model Governance:", "Banks must prove every predictor acts conceptually sensibly (monotonic utilization risk ↑ = approval odds ↓) and log full conceptual soundness documentation."),
        ("Prohibited vs Compliant:", "'Our AI score was 0.42' → ILLEGAL! | 'High revolving utilization (`82%`) & `2` delinquencies' → COMPLIANT!"),
    ], accent=T.RED, body_size=9.8)
    T.add_styled_table(s,
        ["Declined Card Feature Driver", "SHAP / Log-Odds Effect", "Approved ECOA Adverse-Action Reason Text"],
        [
            ["`credit_utilization_pct` = 84%", "-1.42 log-odds", "'Proportion of balances to credit limits is too high.'"],
            ["`late_payments_12m` = 2", "-1.15 log-odds", "'Number of recent delinquent credit obligations.'"],
            ["`utilization_income_stress` = 1.9", "-0.68 log-odds", "'High debt-to-income utilization burden.'"],
            ["`CreditHistory_A30` (vs A34)", "-0.55 log-odds", "'Insufficient established seasoned credit history.'"],
        ],
        left=6.72, top=1.25, width=6.11, height=4.65, col_widths=[2.05, 1.30, 2.76], font_size=8.6,
        cell_fills={(r, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True) for r in range(4)}
    )
    T.add_callout(s, "SHAP ADDITIVE EXPLAINABILITY BRIDGE",
                  "Whether using exact Logistic `βᵢ · (xᵢ - μᵢ)` contributions OR `TreeSHAP` on Random Forests, rank the top 3 negative drivers per declined applicant to populate automated ECOA letters!",
                  style="navy")
    T.add_footer(s, 20, 50, FOOTER_TAG)
    T.set_notes(s, "213:00–220:00 | SR 11-7 & ECOA Adverse Action Governance",
                "Bring US Banking compliance directly into the lab: turning down an applicant below `p >= 0.80` triggers mandatory ECOA adverse action notice generation. Show how negative SHAP or LogReg contributions (`βᵢ(xᵢ - μᵢ)`) rank each declined applicant's exact top reasons in plain consumer English.",
                "Walk the 4 Adverse Action translations in the right table.",
                "Can an institution skip ECOA reason codes just because its Random Forest uses 200 trees instead of linear weights? (NEVER—TreeSHAP / LIME or Logistic scorecards are legally required!)")

    # =========================================================================
    # SLIDE 21: Production Prior-Odds Recalibration (70/30 Sample → 95/5 Portfolio)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • DEPLOYMENT CALIBRATION (SR 11-7)", "70/30 Prior-Odds Recalibration: Fixing Training Base-Rate Shift", "CORE 21/35")
    T.add_fitted_picture(s, f"{CH}/mod6_prior_recalibration.png", 0.50, 1.22, 7.95, 4.72)
    T.add_panel_card(s, 8.65, 1.22, 4.18, 2.35, "THE CASE-CONTROL SAMPLING PROBLEM", [
        ("Training Cohort:", "`69.2% Good / 30.8% Bad` (~`70/30` enriched defaults so models learn patterns!)."),
        ("Real Portfolio:", "Typical prime national bank portfolios run `~95% Good / 5% Bad` (`2%–5%` charge-off rate)!"),
        ("Bug Without Fix:", "Raw model understates `P(Good)` dramatically!"),
    ], accent=T.RED, body_size=9.2)
    T.add_panel_card(s, 8.65, 3.72, 4.18, 2.22, "EXACT BAYES INTERCEPT SHIFT", [
        ("Formula:", "`z_cal = z_raw + ln(P_prod/(1-P_prod)) - ln(P_tr/(1-P_tr))`"),
        ("Result:", "Notice ROC-AUC (`0.8463`) stays unchanged while probability estimates align cleanly to true `5%` base rate!"),
    ], accent=T.TEAL, body_size=9.2)
    T.add_callout(s, "ENTERPRISE CALIBRATION RULE",
                  "Any time risk models train on oversampled/70-30 defaults, apply Bayes prior-odds offset before setting dollar cutoff thresholds in live portfolios!",
                  style="gold")
    T.add_footer(s, 21, 50, FOOTER_TAG)
    T.set_notes(s, "220:00–225:00 | Prior-Odds Recalibration (70/30 → 95/5)",
                "Solve one of the biggest subtle bugs in retail credit risk modeling: Apex's training sample has ~`70/30` Good/Bad (`30.8%` bad) so classifiers see plenty of defaults. Yet if national production portfolios run only `5%` Bad (`95/5`), raw scores look too pessimistic until shifted by exact Bayesian log-odds (`+2.13` offset) shown on Slide 21!",
                "Point to the red annotation (`p=0.50 sample -> 0.89 true production P(Good)`).",
                "Does Bayesian prior-odds shifting change `ROC-AUC = 0.8463` at all? (Zero change—strictly monotonic shift preserves rank order 100%!)")

    # =========================================================================
    # SLIDE 22: Coding P&L Cost Sweeps & Prior Recalibration
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • CUSTOM LOSS ENGINEERING", "Writing Cost-Sensitive Cutoff Sweeps & Prior Odds Adjustments in Python", "CORE 22/35")
    T.add_code_panel(s, "PRODUCTION COST OPTIMIZER + BAYES PRIOR SHIFT FUNCTIONS",
"""def eval_cutoff_pnl(y_true, p_good, cutoff, cost_fp=5000, cost_fn=150):
    pred_good = (p_good >= cutoff).astype(int)
    fp = int(((pred_good == 1) & (y_true == 0)).sum())   # Bad approved -> $5,000 loss!
    fn = int(((pred_good == 0) & (y_true == 1)).sum())   # Good declined -> $150 loss!
    loss = fp * cost_fp + fn * cost_fn
    bad_recall = ((pred_good == 0) & (y_true == 0)).sum() / (y_true == 0).sum()
    return {"cutoff": cutoff, "FP": fp, "FN": fn, "bad_recall": round(bad_recall, 3), "loss_usd": loss}

def recalibrate_prior(p_raw, p_train=0.692, p_prod=0.95):
    odds = np.clip(p_raw, 1e-6, 1-1e-6) / (1 - np.clip(p_raw, 1e-6, 1-1e-6))
    adj_odds = odds * ((p_prod / (1 - p_prod)) / (p_train / (1 - p_train)))
    return adj_odds / (1.0 + adj_odds)""",
        0.50, 1.22, 12.333, 4.65, code_size=8.6)
    T.add_callout(s, "CLIPPING NUMERICAL GUARD (`1e-6`)",
                  "Always `np.clip(p_raw, 1e-6, 1 - 1e-6)` inside log-odds / odds transformations so exact `0.0` or `1.0` leaf scores never trigger division by zero!",
                  style="teal")
    T.add_footer(s, 22, 50, FOOTER_TAG)
    T.set_notes(s, "225:00–228:00 | Cost Sweep & Prior Odds Python Functions",
                "Give engineering teams clean, tested Python functions implementing both P&L loss sweeps (`FP*$5000 + FN*$150`) and Bayesian prior adjustment cleanly.",
                "Highlight `np.clip` safety on line 10.",
                "In `eval_cutoff_pnl`, verify which matrix cell is `((pred_good == 1) & (y_true == 0))`—False Positive (bad borrower approved) costing `$5,000`!")

    # =========================================================================
    # SLIDE 23: Positive-Class Convention Alert (Good=1 vs Default=1)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • CRITICAL LABEL CONVENTION AUDIT", "Avoid Inverted Policies: Good=1 / Bad=0 vs. Default=1 Scorecards", "CORE 23/35")
    T.add_styled_table(s,
        ["Convention Choice", "Higher Score `[:, 1]` Means...", "Approve Threshold Direction", "What FP ($5,000) Represents Here"],
        [
            ["Apex Canonical (`GoodBad`: 1=Good, 0=Bad)", "Higher `p` = SAFER customer (`Good=1`)", "Approve when `P(Good) >= 0.80`", "Pred=1 (Approve) when Actual=0 (Bad) = `26→12` FP!"],
            ["Industry Alternate (`DefaultFlag`: 1=Bad)", "Higher `p` = RISKIER default (`PD`)", "Approve when `PD <= 0.20` (`1 - 0.80`)", "Missed Default (`FN` under `PD=1`): `Pred=0 (Approve) when Actual=1`!"],
        ],
        left=0.50, top=1.25, width=12.333, height=2.55, col_widths=[3.10, 3.00, 2.85, 3.383], font_size=9.2,
        cell_fills={(0, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_panel_card(s, 0.50, 4.02, 12.333, 1.88, "MANDATORY DAY-1 CHECK IN EVERY CLASSIFICATION PROJECT", [
        ("Always Print `df['target'].value_counts()` + Business Definition First:", "In German Credit / Apex `GoodBad`, `1` = Good (69.2%) and `0` = Bad (30.8%), so `model.predict_proba(X)[:, 1]` predicts probability of GOOD! Raising cutoff from `0.50 → 0.80` tightens approval safety (`equiv. PD <= 20%`)."),
    ], accent=T.RED, body_size=9.9)
    T.add_callout(s, "MILLION-DOLLAR SIGN-FLIP GUARD",
                  "If a tired analyst confuses `P(Good)` with `P(Default)` and approves `p <= 0.20`, the bank approves ONLY worst defaulters—ALWAYS assert label direction via `Bad Recall`!",
                  style="red")
    T.add_footer(s, 23, 50, FOOTER_TAG)
    T.set_notes(s, "228:00–230:00 | Target Label Convention Verification",
                "Prevent a devastating rookie mistake: half of banking datasets code `Default = 1`, while classic credit scoring & Apex code `GoodBad: 1 = Good, 0 = Bad`! Show cleanly why `P(Good) >= 0.80` is 100% mathematically equivalent to `PD <= 0.20`, and teach learners to verify `clf.classes_` explicitly.",
                "Contrast Row 1 vs Row 2 side-by-side.",
                "Wait—under `Good=1`, why did raising the approval cutoff `0.50 -> 0.80` LOWER False Approvals (`FP`) from `26` to `12`? (Fewer borderline accounts cross the stricter `>= 0.80` bar!)")

    # =========================================================================
    # SLIDE 24: Module 6 Guided Practice Lab Brief
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • HANDS-ON CRO PRACTICE LAB", "10-Minute Default Risk Challenge: Cutoff Economics & Tree Rescue", "LAB 24/35", badge_bg=T.TEAL, badge_fg=T.WHITE)
    labs6 = [
        ("TASK 1 • P&L LOSS RECONCILIATION", "Recompute `26×$5,000 + 21×$150` (`p=0.50`) vs `12×$5,000 + 51×$150` (`p=0.80`) and verify exact `49%` (`$65,500`) savings.", T.TEAL),
        ("TASK 2 • VERIFY 29.2-PT OVERFIT", "Extract `.get_depth()` & `.get_n_leaves()` on the unpruned Decision Tree vs GridSearchCV pruned tree (`d=4`).", T.RED),
        ("TASK 3 • EXTRACT TOP-3 ECOA REASONS", "Select one declined holdout customer (`p(Good) < 0.80`) and output top 3 negative log-odds contributions `βᵢ·zᵢ`.", T.NAVY),
        ("TASK 4 • BAYES PRIOR RECALIBRATION", "Transform a raw `0.50` LogReg score trained on `69.2/30.8` to a `95/5` national portfolio base rate via `recalibrate_prior()`.", T.GOLD),
    ]
    for i, (lh, lb, acc) in enumerate(labs6):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 2) * 6.26, 1.22 + (i // 2) * 2.44, 6.06, 2.26, lh, [lb], accent=acc, title_color=tc, body_size=10.1)
    T.add_callout(s, "LAB SPRINT: 8–10 MINUTES (VERIFIED SOLUTIONS ON SLIDE 25)",
                  "Check both numerical reconciliation AND adverse-action text generation before starting the Certification Exam checkpoints!",
                  style="gold")
    T.add_footer(s, 24, 50, FOOTER_TAG)
    T.set_notes(s, "LAB SLIDE 24 | CRO Default Classification Lab",
                "Run an 8-minute lab verifying the 4 practical skills from Notebook 06 before debriefing Slide 25 and tackling Certification Q24–Q27.",
                "Encourage teams to pick a declined `p < 0.80` account in Task 3 and read its English ECOA denial reason aloud.",
                "In Task 1, what is the exact dollar value of `26*5000 + 21*150 - (12*5000 + 51*150)`?")

    # =========================================================================
    # SLIDE 25: Guided Lab Verified Outputs
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • VERIFIED LAB OUTPUTS", "Module 6 Lab Solutions: Exact CRO P&L & Model Governance Check", "CORE 25/35")
    T.add_styled_table(s,
        ["Task", "Canonical Verification", "Verified seed=42 Result"],
        [
            ["1. P&L Cutoff Gain", "`$133,150` vs `$67,650` (`n=250`)", "Exact `$65,500` saved (`-49.2%` loss reduction); Bad Recall jumps `66.2% → 84.4%`!"],
            ["2. Tree Size Shock", "`dt.get_depth()` / `dt.get_n_leaves()`", "Unpruned: `depth=15, leaves=120` (`100%→70.8%`) | GridSearch: `depth=4, <=16 leaves` (`AUC 0.7908`)"],
            ["3. Top ECOA Reason", "Rank `coef * X_scaled_i` ascending", "E.g., High `credit_utilization_pct` (`>75%`) + `late_payments_12m` (`>=2`) drive `P(Good) < 0.80`"],
            ["4. Prior Calibration", "`recalibrate_prior(0.50, 0.692, 0.95)`", "Raw `0.50` sample score recalibrates cleanly to `0.894` true production Good probability!"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.10, col_widths=[2.15, 3.85, 6.333], font_size=9.2,
        cell_fills={(0, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True),
                    (1, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_kpi_card(s, 0.50, 4.48, 3.00, 1.48, "NET HOLDOUT SAVINGS", "$65,500", "-49% loss on 250 test apps", accent=T.TEAL)
    T.add_kpi_card(s, 3.61, 4.48, 3.00, 1.48, "BAD RECALL JUMP", "66.2% → 84.4%", "Catches 65 / 77 defaulters", accent=T.GOLD)
    T.add_kpi_card(s, 6.72, 4.48, 3.00, 1.48, "PRUNING LIFT", "AUC +0.1135", "0.6773 (d=15) → 0.7908 (d=4)", accent=T.NAVY)
    T.add_kpi_card(s, 9.83, 4.48, 3.00, 1.48, "CALIBRATED 0.50", "0.894 Prod", "95/5 portfolio base shift", accent=T.RED)
    T.add_callout(s, "LAB VERIFICATION COMPLETE",
                  "100% mathematical consistency across Asymmetric P&L, Tree Pruning, ECOA Explanations, and Bayesian Prior Recalibration.",
                  style="teal")
    T.add_footer(s, 25, 50, FOOTER_TAG)
    T.set_notes(s, "LAB SOLUTIONS 25 | Verified Notebook 06 Results",
                "Confirm all 4 solution rows and KPI cards across the room: `$65,500` saved (`-49%`), `84.4%` Bad Recall, `depth=15/120 leaves` vs `depth=4`, and `0.894` recalibrated score.",
                "Highlight how clean `GridSearchCV` pruning cuts 120 noisy leaves down to <= 16 clear business branches.",
                "Ready for the 6 Classification Pitfalls and Certification Exam Checkpoints Q24–Q27?")

    # =========================================================================
    # SLIDE 26: Top 6 Production Classification Pitfalls
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • DEFENSIVE RISK MODELING", "Six Classification Pitfalls That Cause Charge-Off Surges & Audit Failures", "CORE 26/35")
    T.add_styled_table(s,
        ["#", "Classification Pitfall", "Concrete Bank Failure", "Exact Governance Fix"],
        [
            ["1", "Optimizing Raw Accuracy on Imbalanced Risk", "Approving everyone scores `69.2%`; hides `77` defaults!", "Optimize ROC-AUC + Cost-Weighted P&L Cutoffs!"],
            ["2", "Using Default `0.50` Cutoff Blindly", "Causes `26` False Approvals (`$133,150` expected loss).", "Sweep thresholds (`p>=0.80`) weighted by `$5,000 vs $150`!"],
            ["3", "Deploying Unpruned Trees (`d=15`)", "`100.0%` Train memorization crashes to `70.8%` Test (`Q26`).", "Tune `max_depth=4`, `min_samples_leaf`, OR `RandomForest`!"],
            ["4", "Passing `.predict()` Into `roc_auc_score()`", "Destroys continuous ranking AUC (`0.8463` drops falsely!).", "ALWAYS pass `.predict_proba(X_test)[:, 1]`!"],
            ["5", "Confusing `Good=1` vs `Default=1` Label", "Inverted cutoff approves worst defaulters exclusively!", "Explicitly inspect `.classes_` + verify Bad Recall direction."],
            ["6", "Skipping ECOA SHAP & Prior Shift (`70/30`)", "Illegal unexplainable denials & pessimistic 30% prob bias!", "Emit top-3 SHAP/LogReg codes & apply Bayes base-rate offset!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.45, 3.15, 4.35, 4.383], font_size=9.1,
        cell_fills={(r, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True) for r in range(6)}
    )
    T.add_callout(s, "SR 11-7 CLASSIFICATION SIGN-OFF CHECK",
                  "Any Model Validation reviewer rejects a credit scorecard immediately if Pitfall #2 (`$5K/$150` cutoff), #3 (`overfit`), or #6 (`ECOA`) fails!",
                  style="red")
    T.add_footer(s, 26, 50, FOOTER_TAG)
    T.set_notes(s, "PITFALLS 26 | Six Classification Pitfalls",
                "Walk rapidly down all 6 classification pitfalls tying Pitfalls #1–#3 cleanly to Certification Q25–Q26.",
                "Spotlight Pitfall #4 (`.predict()` vs `.predict_proba()[:, 1]`) and Pitfall #5 (`Good=1` label flip).",
                "Which pitfall turns `$133,150` loss into `$67,650` as soon as fixed? (Pitfall #2—replacing `0.50` default cutoff with cost-optimal `0.80`!)")

    # =========================================================================
    # SLIDE 27: Certification Checkpoint Q24 (Logistic Regression & Sigmoid)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q24", "Exam Checkpoint Q24: Logistic Regression Task Type & Probability Bounding", "EXAM Q24", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #24):", "What machine learning problem does Logistic Regression solve, and which mathematical function maps its outputs cleanly into `[0, 1]`?"),
        ("Correct Answer:", "Binary Classification (`Good=1 / Bad=0`), using the Sigmoid (Logistic) Function `σ(z) = 1 / (1 + e^-z)`!"),
    ], accent=T.GOLD, title_color=T.RGBColor(0x9A, 0x6B, 0x00), body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA × APEX PORTFOLIO PROOF (seed=42)", [
        ("Champion Ranking Power:", "Achieves `ROC-AUC = 0.8463` (highest across all 4 classifiers!) and `81.2%` Test Accuracy at `0.50`."),
        ("Asymmetric Loss Optimization:", "Smooth Sigmoid probabilities cleanly support threshold calibration (`p >= 0.80` → `-49%` loss)."),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "DO NOT GET TRICKED BY THE NAME 'REGRESSION'!",
                  "Linear Regression outputs continuous dollars (`$3,851`, `$5,122`). Logistic Regression outputs binary probabilities `(0..1)` via Sigmoid!",
                  style="gold")
    T.add_footer(s, 27, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q24 SLIDE 27 | Logistic Regression Classification Lock",
                "Lock in Certification Question 24 cleanly: Logistic Regression performs Binary Classification (`y ∈ {0, 1}`), bounding outputs in `(0, 1)` via Sigmoid.",
                "Highlight `ROC-AUC = 0.8463` on the right card.",
                "What happens if you try optimizing Logistic Regression weights with Mean Squared Error (`OLS`) instead of Log-Loss? (Non-convex gradient plateaus—Log-Loss cross-entropy stays strictly convex!)")

    # =========================================================================
    # SLIDE 28: Certification Checkpoint Q25 (ROC-AUC & Confusion Matrix Metrics)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q25", "Exam Checkpoint Q25: Primary Metrics When Evaluating Binary Classifiers", "EXAM Q25", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #25):", "Which metrics best evaluate classification performance across imbalanced classes & asymmetric costs (`$5,000` vs `$150`)?"),
        ("Correct Answer:", "ROC-AUC (threshold-free ranking power), paired with Confusion Matrix, Recall (Default catch rate), Precision, & F1-Score — NOT Accuracy alone!"),
    ], accent=T.NAVY, body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA × APEX PORTFOLIO PROOF (n=250)", [
        ("Accuracy Trap:", "Raising cutoff `0.50 → 0.80` drops Accuracy `81.2% → 74.8%`!"),
        ("True CRO Metrics:", "Bad Recall surges `66.2% → 84.4%` (`26 → 12` FP) and saves `$65,500` (`$133,150 → $67,650`)!"),
        ("Ranking Anchor:", "LogReg `ROC-AUC = 0.8463` outranks RF (`0.8161`) & DT (`0.7908`)."),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "EXAM CONTRAST LOCKED",
                  "`R² / RMSE / MAE` belong ONLY to Regression (Q22); `ROC-AUC / Recall / Precision / Confusion Matrix` belong strictly to Classification (Q25)!",
                  style="navy")
    T.add_footer(s, 28, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q25 SLIDE 28 | ROC-AUC & Recall Classification Metrics",
                "Lock in Certification Question 25 cleanly: ROC-AUC + Confusion Matrix / Recall / Precision evaluate binary classifiers cleanly across imbalanced/asymmetric banking risk.",
                "Spotlight the `81.2% → 74.8%` Accuracy Paradox vs `$65,500` real savings.",
                "Which metric measures `Defaults Caught / Actual Total Defaults (77)`? (Bad Class Recall / Sensitivity!)")

    # =========================================================================
    # SLIDE 29: Certification Checkpoint Q26 (Decision Tree Overfitting & Pruning)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q26", "Exam Checkpoint Q26: Decision Tree Overfitting & Max-Depth Pruning Cure", "EXAM Q26", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #26):", "What happens when a Decision Tree grows unconstrained (`100.0%` Train → `70.8%` Test), and how do you fix it?"),
        ("Correct Answer:", "Overfitting (High Variance) — memorizing noise across `120` tiny leaves! Fix via Pruning / Hyperparameter Constraints (`max_depth=4`, `min_samples_leaf`, `GridSearchCV`)."),
    ], accent=T.RED, body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA × APEX PORTFOLIO PROOF (seed=42)", [
        ("Unpruned (`d=15, 120 leaves`):", "`100.0%` Train → `70.8%` Test (`-29.2 pt` crash, `AUC = 0.6773`, `31` Bad approved!)."),
        ("GridSearchCV Pruned (`d=4`):", "`83.9%` Train → `76.4%` Test (`+5.6 pt` gain, `AUC = 0.7908` — rescues `+0.1135` AUC!)."),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "INSTANT OVERFIT RECOGNITION RULE",
                  "`100.0% Train` paired with `70.8% Test` (`29-pt chasm`) = textbook High-Variance Overfitting cured by `max_depth` pruning OR Random Forest bagging!",
                  style="red")
    T.add_footer(s, 29, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q26 SLIDE 29 | Overfitting & Pruning Cure Lock",
                "Lock in Certification Question 26 cleanly: unconstrained trees memorize training noise (`100%` Train -> `70.8%` Test = Overfitting), cured directly by limiting `max_depth=4` / `min_samples_leaf` via `GridSearchCV` (`AUC 0.6773 -> 0.7908`).",
                "Highlight `120 leaves -> <=16 leaves` simplification.",
                "What is the OPPOSITE failure if we restrict `max_depth=1` (single stump)? (Underfitting / High Bias—both Train & Test scores stay too low!)")

    # =========================================================================
    # SLIDE 30: Certification Checkpoint Q27 (Random Forest Bagging Advantage)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION DRILL • EXAM Q27", "Exam Checkpoint Q27: Why Random Forests Outperform Single Decision Trees", "EXAM Q27", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "CERTIFICATION PROMPT & VERIFIED ANSWER", [
        ("Question (29Q Bank #27):", "How does a Random Forest overcome single Decision Tree overfitting and instability?"),
        ("Correct Answer:", "Ensemble Bagging (Bootstrap Aggregation) across `200` trees + Random Feature Subsampling (`max_features`) at each split—averaging out individual tree variance!"),
    ], accent=T.GOLD, title_color=T.RGBColor(0x9A, 0x6B, 0x00), body_size=10.3)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "VISA × APEX PORTFOLIO PROOF (seed=42)", [
        ("Single Pruned Tree (`d=4`):", "`76.4%` Test Accuracy | `AUC = 0.7908`."),
        ("Random Forest (`200 trees, d=8`):", "`82.0%` Test Accuracy (`#1` overall!), `Good Recall = 89.6%`, `AUC = 0.8161`, tight `4.4 pt` Train-Test gap (`86.4%→82.0%`)!"),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "27 / 29 CERTIFICATION ITEMS COMPLETE (93% OF EXAM!)",
                  "With Q24–Q27 conquered, 27 of 29 Certification topics are locked in—only 2 unsupervised clustering questions (`Q28–Q29`) remain in Module 7!",
                  style="teal")
    T.add_footer(s, 30, 50, FOOTER_TAG)
    T.set_notes(s, "EXAM Q27 SLIDE 30 | Random Forest Variance Reduction Lock",
                "Lock in Certification Question 27 cleanly: Random Forests combine Bootstrap Sampling (Bagging) + Random Feature Subsets across `200` trees (`max_depth=8`) to cancel individual tree variance and hit `82.0%` top accuracy! Celebrate reaching `27 / 29` (93%) exam mastery!",
                "Contrast single tree `76.4%` vs 200-tree ensemble `82.0%`.",
                "Remember BOTH pillars of Random Forest variance reduction: (1) Random rows (Bootstrap) AND (2) Random columns (`max_features`)!")

    # =========================================================================
    # SLIDE 31: Phase 6 Mastery Check Quiz (Q6.1–Q6.5)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • MASTERY SYNTHESIS QUIZ", "Five-Point Classification & Risk Governance Mastery Check (Q6.1–Q6.5)", "CORE 31/35")
    T.add_styled_table(s,
        ["Item", "CRO Default & Governance Question", "Verified Canonical Solution"],
        [
            ["Q6.1", "Which model won top ROC-AUC (`0.8463`) vs top Accuracy (`82.0%`)?", "LogReg (`AUC 0.8463`, `81.2%` Acc) vs Random Forest (`82.0%` Acc, `AUC 0.8161`)."],
            ["Q6.2", "What exact dollar loss drops 49% when threshold lifts `0.50 → 0.80`?", "`$133,150` (`26 FP`) plunges to `$67,650` (`12 FP`), Bad Recall `66.2% → 84.4%`!"],
            ["Q6.3", "How did `GridSearchCV` cure Unpruned DT (`100.0% → 70.8%`) shock?", "Capped `max_depth=4` (`120 → <=16` leaves), boosting Test AUC `0.6773 → 0.7908`!"],
            ["Q6.4", "Why must rejected credit applicants receive SHAP / log-odds codes?", "ECOA / Reg B legality & SR 11-7 require exact applicant-level denial drivers."],
            ["Q6.5", "What fixes `70/30` training default bias before `95/5` production launch?", "Bayesian Prior-Odds Recalibration (intercept log-odds shift preserving `0.8463 AUC`)."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.75, 4.95, 6.633], font_size=9.1
    )
    T.add_callout(s, "COMPLETE CRO TOOLKIT CHECK",
                  "Q6.1–Q6.5 reconcile exact empirical numbers, ensemble mechanics, and Federal Reserve SR 11-7 regulatory architecture.",
                  style="gold")
    T.add_footer(s, 31, 50, FOOTER_TAG)
    T.set_notes(s, "MASTERY QUIZ 31 | Five-Point Module 6 Review",
                "Walk crisply across Q6.1–Q6.5 confirming mastery of both model metrics and regulatory implementation.",
                "Pause on Q6.4 & Q6.5 reinforcing that math without ECOA & Prior Calibration cannot ship in production.",
                "Any questions across Q6.1–Q6.5 before wrapping up CRO financial ROI?")

    # =========================================================================
    # SLIDE 32: Regulated Deployment Architecture (Primary vs Challenger)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • PRODUCTION CREDIT ARCHITECTURE", "Dual-Engine Underwriting: Primary Logistic Scorecard + RF Challenger", "CORE 32/35")
    T.add_chevron_flow(s, [
        ("1. APPLICANTS", "Clean Pipeline\n(Med 26.83% + OHE)", "17 leak-free inputs;\nstandardized via\nX_train Pipeline", T.NAVY, T.WHITE),
        ("2. PRIMARY ENGINE", "LogReg Scorecard\n(AUC 0.8463)", "Bayes 95/5 shifted;\np>=0.80 Auto-Approve;\nSHAP/Beta ECOA Codes", T.TEAL, T.WHITE),
        ("3. CHALLENGER", "Random Forest\n(200 Trees, d=8)", "Runs silently in shadow\ncatching non-linear\nrisk shifts (82.0%)", T.GOLD, T.NAVY_DARK),
        ("4. MONTHLY PSI", "SR 11-7 Control\n& Human Review", "[0.50, 0.80) routed\nto starter caps / manual\nreview; PSI tracked!", T.RED, T.WHITE),
    ], top=1.28, height=1.80)
    T.add_panel_card(s, 0.50, 3.32, 12.333, 2.58, "WHY REGULATED BANKS RUN SHADOW CHALLENGERS", [
        ("Compliance Clearance First:", "Primary Logistic Regression earns immediate ECOA / Model Risk Committee sign-off thanks to smooth odds ratios (`exp(β)`) and top `0.8463` probability ranking."),
        ("Early Warning Shadow System:", "Running `RandomForest(200 trees, d=8)` in shadow compares weekly disagreement flags (`p_RF << p_LR`)—alerting quants if new nonlinear fraud/revolver combinations emerge!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "CHAMPION–CHALLENGER ARCHITECTURE PREVIEW",
                  "Setting up a clean `Champion (LogReg)` vs `Challenger (RF)` pipeline directly anticipates Module 7's 10% production Champion–Challenger control framework!",
                  style="teal")
    T.add_footer(s, 32, 50, FOOTER_TAG)
    T.set_notes(s, "ARCHITECTURE 32 | Champion Scorecard + Shadow RF",
                "Demonstrate how modern risk teams actually deploy models in banks: LogReg (`0.8463`) approves applicants & generates instant ECOA letters; Random Forest (`82.0%`) runs silently as a Challenger watching for emerging nonlinear pockets!",
                "Trace all 4 chevrons cleanly into Module 7 PSI monitoring.",
                "How does flagging rows where `LogReg` says `Approve` (`0.82`) yet `RandomForest` says `High Risk` (`0.35`) save money? (Routes unexpected nonlinear risk pockets cleanly to manual review!)")

    # =========================================================================
    # SLIDE 33: CRO Financial ROI Briefing ($262K Saved Per 1,000 Apps)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • CRO BOARDROOM BRIEFING", "Annualized Financial ROI: Cutting Charge-Off Loss 49% ($262K / 1K Apps)", "CORE 33/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "BASELINE LOSS (p=0.50)", "$133,150", "26 FP Bad on 250 holdout apps", accent=T.RED, val_color=T.RED)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "OPTIMAL LOSS (p=0.80)", "$67,650", "Only 12 FP Bad approved!", accent=T.TEAL)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "HOLDOUT SAVINGS (n=250)", "$65,500 (-49%)", "49.2% charge-off drop!", accent=T.GOLD)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "PER 1,000 APPS IMPACT", "$262,000 Saved", "$2.62M / 10K new card apps!", accent=T.NAVY)
    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.82, "CRO MANDATE EXECUTIVE SIGN-OFF", [
        ("Asymmetric P&L Proof:", "By aligning model probability cutoff (`0.80`) directly with Apex's `$5,000 vs $150` payoff ratio rather than blindly trusting Sklearn's `0.50` default, we save `$65,500` on every `250` decisions (`$262,000` per `1,000` cards)!"),
        ("Protection vs. Revenue Synergy:", "Recall Module 1: saving `$262,000` in default losses equals generating `$14.16 Million` in incremental healthy cardholder volume (`1.85%` interchange)!"),
        ("Mandate Scorecard:", "CFO Spend Growth = SOLVED (Mod 5). CRO Default Risk = SOLVED (Mod 6). Final Mandate Next: CMO Behavioral Segmentation (Mod 7)!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "TWO OF THREE C-SUITE MANDATES COMPLETE",
                  "Saving `$262K` per 1,000 applications protects bank capital equivalent to `$14.16M` in fresh card spend—without writing a single extra line of complex deep learning!",
                  style="gold")
    T.add_footer(s, 33, 50, FOOTER_TAG)
    T.set_notes(s, "ROI BRIEFING 33 | CRO Executive Sign-Off ($262K Saved/1K)",
                "Close the CRO Mandate with boardroom impact: scaling `$65,500` saved on 250 test accounts up to 1,000 cardholders saves `$262,000`—which at 1.85% interchange is equivalent to acquiring `$14.16 Million` in incremental healthy spend volume!",
                "Connect directly back to Module 1's '$5,000 FP = $270,270 spend wiped out' insight.",
                "With CFO Spending (Mod 5) and CRO Default Risk (Mod 6) solved, what single question remains for our CMO in Module 7?")

    # =========================================================================
    # SLIDE 34: Program Thread Synthesis (Hours 1–14 Complete)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • PROGRAM CONTINUITY (HOUR 14 OF 16)", "Supervised ML Complete: Pivoting From Labels (y) to Discovery (Mod 7)", "CORE 34/35")
    T.add_chevron_flow(s, [
        ("MODS 1–4", "Economics, Data\n& Pipelines", "$3.85M, Med 26.83%,\nP99 $13,899,\nA34 OHE", T.NAVY, T.WHITE),
        ("MOD 5 ★", "CFO Spend\nRegression", "Lasso α=25,\nR² 0.9811,\nRMSE $447", T.TEAL, T.WHITE),
        ("MOD 6 ★", "CRO Default\nClassification", "LogReg .8463,\nCutoff $67.6K,\nRF 82.0%", T.GOLD, T.NAVY_DARK),
        ("MOD 7 (NEXT)", "CMO Unsupervised\n& Governance", "K=4 Sil .5794,\nARI .9915,\nPSI + 29Q Exam", T.RED, T.WHITE),
    ], top=1.28, height=1.78)
    T.add_panel_card(s, 0.50, 3.30, 6.00, 2.60, "SUPERVISED ML (MODULES 5 & 6) RECAP", [
        ("Target `y` Present During Training:", "Module 5 trained on `y = next_quarter_spend` (dollars); Module 6 trained on `y = GoodBad` (`0 / 1` default standing)."),
        ("Evaluation:", "Verified on unseen holdout splits (`20% / 25%`) using `RMSE/R²` and `ROC-AUC/Loss`."),
    ], accent=T.NAVY, body_size=9.9)
    T.add_panel_card(s, 6.83, 3.30, 6.00, 2.60, "UNSUPERVISED SHIFT (MODULE 7)", [
        ("ZERO Target Labels (`y`) Allowed:", "Drop `GoodBad`, `next_quarter_spend`, AND `true_persona` strictly before clustering!"),
        ("Goal:", "Let K-Means (`K=4`) & Ward discover natural behavioral cardholder personas (`Affluent, Everyday, High-Util, Dormant`) completely from geometry!"),
    ], accent=T.RED, body_size=9.9)
    T.add_callout(s, "CRITICAL PARADIGM SHIFT",
                  "In Modules 5–6, algorithms learned from known historical labels (`y`). In Module 7, NO label `y` enters `.fit(X)`—discovering structure blindly!",
                  style="navy")
    T.add_footer(s, 34, 50, FOOTER_TAG)
    T.set_notes(s, "SYNTHESIS 34 | Hour 14 Pivot: Supervised → Unsupervised",
                "Draw the razor-sharp conceptual line between Hours 9–14 (Supervised ML with known `y` targets) and Hours 15–16 (Unsupervised Clustering with ZERO target labels!).",
                "Highlight dropping `true_persona`, `GoodBad`, and `next_quarter_spend` strictly before Module 7 clustering.",
                "Why MUST `K-Means` scale all 5 clustering inputs with `StandardScaler` first? (Euclidean distance explodes on `$8,500` Spend vs `30%` Cross-Border!)")

    # =========================================================================
    # SLIDE 35: Core Close & Bridge to Module 7 Capstone
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 6 • CLOSEOUT & MODULE 7 LAUNCH", "Bridge to Module 7: Unsupervised K=4 Personas, PSI & Final Certification", "CORE 35/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "ELBOW KNEE (K=4)", "1,828 → 673", "Silhouette = 0.5794", accent=T.TEAL)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "POST-HOC ARI", "0.9915 KMeans", "Ward Hierarchical ARI 0.9794", accent=T.NAVY)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "4 PERSONAS BUILT", "218 / 330 / 257 / 195", "Affluent to Dormant tiers", accent=T.GOLD)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "PHASE 6 MLOPS", "PSI + 10% Control", "<0.10 / 0.10-0.25 / >0.25", accent=T.RED)

    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.82, "WHAT HAPPENS NEXT IN MODULE 7 (07_Cardholder_Segmentation.ipynb — FINAL 2 HOURS)", [
        ("1. Unsupervised Clustering (`K=4` Elbow + Silhouette `0.5794`):", "Discover 4 actionable CMO personas without target labels (`Affluent n=218`, `Everyday n=330`, `High-Util n=257 @ 74.7% def!`, `Dormant n=195`), validating `ARI = 0.9915` cleanly post-hoc!"),
        ("2. CRISP-DM Phase 6 Production Deployment & Drift Monitoring:", "Monitor feature drift via Monthly PSI (`<0.10 / 0.10–0.25 / >0.25`) + enforce `10%` Champion–Challenger A/B holdout controls."),
        ("3. Final Exam (`Q28–Q29` + 29Q Certification) & CMO Capstone Breakout:", "25-minute persona marketing strategy presentation graded on our 20-pt Facilitator Rubric!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_callout(s, "FINAL STRETCH TEASER (HOURS 15–16)",
                  "Warning ahead in Module 7: `K=2` scores a higher Silhouette (`0.623`) than `K=4` (`0.5794`)—why would picking `K=2` fail Apex's Chief Marketing Officer? Find out next!",
                  style="gold")
    T.add_footer(s, 35, 50, FOOTER_TAG)
    T.set_notes(s, "CLOSEOUT 35/50 | Bridge to Module 7 Capstone",
                "Close Hour 14 cleanly and build curiosity for the grand finale (`07_Cardholder_Segmentation.ipynb`): K=4 Clustering (`1,828 -> 673, Sil 0.5794, ARI 0.9915`), discovering High-Util (`74.7%` default!) and Dormant (`$387` spend!), Monthly PSI monitoring, Champion–Challenger controls, our CMO Capstone, and final 29Q Certification Exam!",
                "Drop the `K=2 (0.623)` vs `K=4 (0.5794)` Silhouette trap teaser!",
                "Ready for the final 2-hour sprint uniting all 16 hours in Module 7?")
