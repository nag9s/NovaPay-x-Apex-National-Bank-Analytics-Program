from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

FOOTER_TAG = "Module 4: Buffer & Deep-Dive Reserve"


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
    r.text = "FACILITATOR BUFFER & DEEP-DIVE RESERVE  •  SLIDES 36–50 (PIPELINE CLINICS, COMPLIANCE & DRILLS)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.65), Inches(1.40), Inches(12.0), Inches(1.15))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Module 4 Feature Clinics,\nECOA Compliance & Pipeline Edge Cases"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(30); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tracks = [
        ("TRACK A • THEORY & COMPLIANCE (37–41)", "MCAR/MAR/MNAR indicators, custom train-only P99 Transformer, ECOA Reg B proxy checks, χ² math, Dummy Trap algebra.", T.TEAL),
        ("TRACK B • PRODUCTION CODE (42–46)", "OneHot unknown handling, RobustScaler IQRs, outlier-flag underwriting debate, nonlinear interactions, target-leak audit.", T.GOLD),
        ("TRACK C • MODERN SKLEARN & DRILLS (47–50)", "Pandas set_output('pandas'), 10-term Glossary, 6 Rapid Flashcards & Complete Answer Keys.", T.RED),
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
                  "Deploy Slides 37–50 when data engineering cohorts want custom sklearn transformers, ECOA regulatory nuance, or Q18–Q20 reinforcement drills.",
                  style="gold", left=0.65, top=5.85, width=12.04, height=0.82)
    tb_f = s.shapes.add_textbox(Inches(0.65), Inches(6.95), Inches(12.0), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = f"Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  {FOOTER_TAG}  •  Slide 36 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "BUFFER SLIDE 36 | Module 4 Deep-Dive Directory",
                "Slides 36–50 provide 15 engineering, compliance, and mathematical reserve clinics when teams complete Cell 11 ahead of schedule.",
                "Pick the clinic track relevant to your cohort's roles.",
                "Which reserve deep-dive interests the room most: custom P99 transformers, ECOA proxy audits, or Chi-Square algebra?")

    # =========================================================================
    # SLIDE 37: Deep-Dive — MCAR vs MAR vs MNAR Diagnostics
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 37/50 • MISSING DATA TAXONOMY", "Diagnosing MCAR vs. MAR vs. MNAR Before Imputing Credit Feeds", "BUFFER 37/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Mechanism", "Statistical Meaning", "Banking Verification Test", "Required Pipeline Strategy"],
        [
            ["MCAR (Random)", "Missingness independent of ALL variables (`9 random bureau NaNs`)", "T-test / Chi² default rates: NaN rows (~33%) ≈ Non-NaN (~31%)", "SimpleImputer(strategy='median') fit on X_train cleanly"],
            ["MAR (At Random)", "Missingness depends on OBSERVED features (e.g., young `age < 25`)", "Cross-tab `is_missing` vs `card_tier` / `tenure_months` shows shift", "Group-wise median (e.g., Median per `card_tier`) or IterativeImputer"],
            ["MNAR (Not Random)", "Missingness depends on the UNOBSERVED value itself (high debt hidden!)", "Borrowers with NaNs default at 65% vs 30% overall!", "MUST set `add_indicator=True` (`util_was_missing=1`) + Median Impute!"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.15, col_widths=[1.85, 3.65, 3.55, 3.283], font_size=9.2
    )
    T.add_code_panel(s, "1-LINE DIAGNOSTIC TEST FOR MNAR IN ANY BANK TABLE",
"""# Compare Default Rate when credit_utilization_pct is Missing vs Present:
bureau_chk = cardholders_df[["GoodBad"]].assign(util_missing=bureau_df["credit_utilization_pct"].isna())
print(bureau_chk.groupby("util_missing")["GoodBad"].agg(["count", "mean"]))  # Checks MNAR signal!""",
        0.50, 4.52, 12.333, 1.40, code_size=9.0)
    T.add_callout(s, "PRODUCTION DEFENSIVE RULE",
                  "In regulated retail banking, ALWAYS run the missingness default-rate check before throwing away rows—if missingness correlates with bad outcomes, dropping rows biases underwriting!",
                  style="gold")
    T.add_footer(s, 37, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 37 | MCAR vs MAR vs MNAR Triage",
                "Teach analysts how to verify statistically whether missing bureau fields are benign timeouts (MCAR) or adverse risk signals (MNAR) with a 2-line `.groupby('util_missing')['GoodBad'].mean()` check.",
                "Highlight `add_indicator=True` for MNAR scenarios.",
                "If missing `credit_utilization_pct` users defaulted at 75% instead of 31%, what happens if we only impute Median 26.83% WITHOUT an indicator flag? (We disguise high-risk missing borrowers as safe median payers!)")

    # =========================================================================
    # SLIDE 38: Code Clinic — Custom Train-Only P99 Winsorizer Transformer
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 38/50 • CUSTOM SKLEARN TRANSFORMER", "Building a Zero-Leakage Winsorizer(quantile=0.99) Inside sklearn Pipeline", "BUFFER 38/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "PRODUCTION TRANSFORMER CLASS (FITS P99 EXCLUSIVELY INSIDE X_train / CV FOLDS)",
"""from sklearn.base import BaseEstimator, TransformerMixin
import numpy as np

class P99Winsorizer(BaseEstimator, TransformerMixin):
    def __init__(self, q=0.99):
        self.q = q
    def fit(self, X, y=None):
        self.cap_ = np.quantile(X, self.q, axis=0)   # Learns $13,899 ONLY on X_train!
        return self
    def transform(self, X):
        X_arr = np.asarray(X, dtype=float)
        flag = (X_arr > self.cap_).astype(float)      # Appends binary outlier_flag!
        capped = np.clip(X_arr, None, self.cap_)
        return np.hstack([capped, flag])""",
        0.50, 1.22, 8.20, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 4.72, "WHY CUSTOM TRANSFORMERS WIN", [
        ("1. Zero CV Leakage:", "Inside `GridSearchCV(cv=5)`, each validation fold receives its own strictly training-fold P99 cap!"),
        ("2. Automatic Audit Flag:", "Returns BOTH `[spend_capped, spend_outlier_flag]` cleanly in a single step."),
        ("3. Serializable:", "Drop directly into `ColumnTransformer` beside `SimpleImputer` and `StandardScaler`."),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "MLOPS ENGINEERING BEST PRACTICE",
                  "Sub-classing `BaseEstimator` + `TransformerMixin` takes 12 lines and turns any manual notebook outlier cap into an enterprise-grade, GridSearchCV-safe component!",
                  style="teal")
    T.add_footer(s, 38, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 38 | Custom P99Winsorizer Transformer",
                "Show Python developers how easy it is to prevent even CV-fold leakage on `P99 = $13,899` by wrapping quantile clipping + binary flagging into a 12-line `BaseEstimator, TransformerMixin` class.",
                "Point to `self.cap_` being estimated exclusively inside `.fit(X)`.",
                "Why does inheriting `BaseEstimator` and `TransformerMixin` automatically give us `.fit_transform()` for free?")

    # =========================================================================
    # SLIDE 39: Compliance Clinic — ECOA / Reg B Disparate Impact Audit
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 39/50 • REGULATORY COMPLIANCE (ECOA)", "Fair Lending Feature Audit: Protected Classes & Geographic Proxy Risks", "BUFFER 39/50", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "DIRECT VS. PROXY DISCRIMINATION UNDER ECOA / REG B", [
        ("Prohibited Attributes:", "Banks CANNOT score credit approvals using race, gender, national origin, religion, marital status, or age (except strict narrow elderly protections)."),
        ("Notice in Apex Data (`age`):", "Watch `age` in Module 4–6! Verify whether `age` drops out under compliance review or shows near-zero correlation (`r ≈ +0.036`) cleanly!"),
        ("Proxy Leakage Hazard:", "ZIP code, merchant luxury tags, or device OS can act as illegal demographic proxies if unchecked during EDA!"),
    ], accent=T.RED, body_size=9.9)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "WHY FEATURE TRANSPARENCY PROTECTS APEX BANK", [
        ("Adverse Action Reasons:", "ECOA mandates giving declined cardholders exact specific denial drivers ('High credit utilization', 'Recent 2+ late payments')."),
        ("A34 Documentation:", "Our `CreditHistory χ²` audit proves why `A34` receives positive rather than punitive weight—preventing inexplicable black-box denials!"),
        ("Traceable Engineering:", "Clean, named ratios (`utilization_income_stress`) map cleanly to human-readable SHAP reason codes in Module 6."),
    ], accent=T.TEAL, body_size=9.9)
    T.add_callout(s, "REGULATORY HANDOFF RULE",
                  "Feature engineering is where fair-lending compliance starts: never engineer opaque hashes or unchecked demographic proxies that your Risk Officer cannot defend under audit!",
                  style="navy")
    T.add_footer(s, 39, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 39 | ECOA & Reg B Feature Governance",
                "Connect Diagnostic EDA directly to US Fair Lending (ECOA / Reg B) compliance: every feature engineered in Module 4 must eventually justify adverse-action denial notices in Module 6. Keep names legible and test for unintended demographic proxy correlations.",
                "Highlight how interpretable `utilization_income_stress` produces crystal-clear adverse action text vs opaque black-box features.",
                "Under ECOA rules, can an automated classifier turn down an applicant with the vague statement 'Our neural feature score failed threshold'? (Illegal—must provide specific principal reasons!)")

    # =========================================================================
    # SLIDE 40: Math Clinic — Chi-Square (χ² = 38.53) & Cramér's V Algebra
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 40/50 • MATHEMATICAL DERIVATION", "Under the Hood: Calculating χ² = 38.53 & Cramér's V = 0.196 Step by Step", "BUFFER 40/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "EXACT PEARSON CHI-SQUARE & DEGREES OF FREEDOM", [
        ("Null Hypothesis (H0):", "`CreditHistory` and `GoodBad` are independent—every tier equals the portfolio base rate (`69.2% Good / 30.8% Bad`)."),
        ("Expected Count (E_ij):", "For `A34` (`n=305`), expected Good under independence = `305 × 0.692 = 211.1` vs Observed `247` (+35.9 surplus!)."),
        ("Chi-Square Statistic:", "`χ² = Σ (O_ij - E_ij)² / E_ij = 38.5338` with `dof = (5 - 1)(2 - 1) = 4` → `p = 8.70 × 10^-8`!"),
    ], accent=T.NAVY, body_size=9.9)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "EFFECT SIZE NORMALIZATION: CRAMÉR'S V", [
        ("Why χ² Alone Misleads:", "Multiplying every count in our bank by 100× scales `χ²` by 100× (`38.53 → 3,853`) even with the exact same `81% vs 44%` percentages!"),
        ("Exact Formula:", "`V = sqrt( χ² / (N × (min(rows, cols) - 1)) )`"),
        ("Apex Calculation:", "`V = sqrt( 38.5338 / (1,000 × (2 - 1)) ) = sqrt(0.03853) = 0.1963` (`≈ 0.196`!)"),
    ], accent=T.TEAL, body_size=9.9)
    T.add_callout(s, "STATISTICAL RIGOR LOCKED",
                  "Notice why `min(5, 2) - 1 = 1` reduces Cramér's `V` on any binary (`GoodBad`) cross-tab nicely to `sqrt(χ² / N)`—fast mental math in live executive meetings!",
                  style="gold")
    T.add_footer(s, 40, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 40 | Chi-Square & Cramér's V Math Proof",
                "Show quantitative analysts the exact hand-verifiable numbers behind our `CreditHistory` discovery: `A34` (`305` cards) expects `211.1` Good accounts under independence, yet delivers `247`! Summing `(O-E)²/E` across all 10 cells gives `38.5338`, and `sqrt(38.5338 / 1000) = 0.1963`!",
                "Point to the mental shortcut `V = sqrt(chi2 / N)` whenever testing against binary `GoodBad`.",
                "If any single cell had Expected count `< 5` (rare niche code), which exact test replaces Pearson Chi-Square? (Fisher's Exact Test!)")

    # =========================================================================
    # SLIDE 41: Algebra Clinic — Dummy Variable Trap (drop='first')
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 41/50 • LINEAR ALGEBRA CLINIC", "The Dummy Variable Trap: Why Keeping All K Categories Breaks OLS Matrices", "BUFFER 41/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "RANK DEFICIENCY PROOF (WITH INTERCEPT β₀)", [
        ("Keep All 5 Dummies (`A30..A34`):", "Every cardholder belongs to EXACTLY one bureau history category."),
        ("Exact Linear Identity:", "`1·A30 + 1·A31 + 1·A32 + 1·A33 + 1·A34 = 1.0` (`= Intercept column`) for ALL 1,000 rows!"),
        ("Consequence:", "`(Xᵀ X)` becomes singular (`det = 0`, `VIF = ∞`)! Unpenalized OLS cannot invert `(Xᵀ X)` uniquely!"),
    ], accent=T.RED, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "SOLVING CLEANLY WITH drop='first'", [
        ("Drop 1 Reference (`A30`):", "Intercept `β₀` absorbs baseline `A30` (`44.1%` Good), while `β_A34` measures exact log-odds LIFT vs `A30`!"),
        ("Full Matrix Rank Restored:", "`(Xᵀ X)` is invertible, `p-values` & standard errors are well-defined!"),
        ("Nuance for Penalized/Tree Models:", "In regularized Ridge/Lasso or Decision Trees, keeping all `K` columns works numerically, yet `drop='first'` remains cleaner and lighter!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "UNIFIED RULE ACROSS STATS & SKLEARN",
                  "Passing `drop='first'` (`drop_first=True`) gives OLS, Statsmodels, and Logistic Regression exact identifiable baseline weights cleanly.",
                  style="navy")
    T.add_footer(s, 41, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 41 | Dummy Variable Trap Linear Algebra",
                "Explain visually WHY `drop='first'` matters in Module 4 and 5: keeping all 5 binary columns alongside an OLS constant column means `A30 + A31 + A32 + A33 + A34 == Intercept`, creating infinite multicollinearity (`VIF = infinity`)!",
                "Highlight how the dropped category (`A30` / `Visa Classic`) sits cleanly inside the model's baseline intercept.",
                "If someone drops `A30`, does the predicted probability `P(Good=1)` change vs dropping `A34`? (Zero change in predictions—only which baseline the coefficients compare against!)")

    # =========================================================================
    # SLIDE 42: Code Clinic — Production OneHotEncoder Rare Categories
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 42/50 • PRODUCTION ROBUSTNESS", "Handling Unseen Merchant / Bureau Categories in Live Scoring", "BUFFER 42/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "WHY pd.get_dummies() BREAKS ON LIVE TEST PAYLOADS VS. OneHotEncoder",
"""# DANGEROUS IN PRODUCTION: pd.get_dummies(single_new_applicant_df)
# If new applicant is 'Visa Infinite', get_dummies creates ONLY 1 column instead of 17!
# Worse, new bureau code 'A39' crashes column alignment with ValueError!

# ENTERPRISE SKLEARN STANDARD:
from sklearn.preprocessing import OneHotEncoder
ohe = OneHotEncoder(
    categories=[["Visa Classic", "Visa Platinum", "Visa Signature", "Visa Infinite"],
                ["A30", "A31", "A32", "A33", "A34"]],
    drop=None,                     # Or drop='first' with infrequent handling in sklearn >=1.3:
    handle_unknown="infrequent_if_exist",  # Routes brand-new codes gracefully without crashing!
    sparse_output=False
)""",
        0.50, 1.22, 8.30, 4.72, code_size=8.6)
    T.add_panel_card(s, 9.00, 1.22, 3.83, 4.72, "DEPLOYMENT PROTECTION", [
        ("1. Schema Lock:", "`pd.get_dummies()` relies on whatever unique values sit inside the batch—single-row API payloads break immediately!"),
        ("2. Saved Categories:", "`OneHotEncoder` freezes exact training column order inside the `.joblib` object."),
        ("3. Unseen Safety:", "`handle_unknown='ignore'` (with `drop=None`) prevents 500 API crashes if a new bureau code launches next year."),
    ], accent=T.RED, body_size=9.5)
    T.add_callout(s, "GET_DUMMIES FOR NOTEBOOKS; OHE FOR PRODUCTION",
                  "Rule of thumb: use `pd.get_dummies(..., drop_first=True)` for fast static DataFrame exploration, and `OneHotEncoder` inside `ColumnTransformer` for any live deployed model!",
                  style="gold")
    T.add_footer(s, 42, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 42 | Production OneHotEncoder Robustness",
                "Point out a notorious rookie deployment crash: training with `pd.get_dummies()`, saving the model, then calling `pd.get_dummies()` on ONE live API applicant row—which shrinks 17 columns down to 1 and fails! `OneHotEncoder` freezes training categories permanently.",
                "Highlight `handle_unknown` protecting API uptime if a new tier or bureau code appears.",
                "Why did older Scikit-Learn reject combining `drop='first'` AND `handle_unknown='ignore'` simultaneously? (An unknown category produces `[0,0,0,0]`, colliding with the dropped `A30` baseline!)")

    # =========================================================================
    # SLIDE 43: Scaling Edge Case — RobustScaler for Uncapped Outliers
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 43/50 • SCALER DEPTH CLINIC", "When to Deploy RobustScaler (Median & IQR) Over StandardScaler", "BUFFER 43/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Scaler", "Formula", "Center / Scale", "Outlier Immunity", "Ideal Banking Scenario"],
        [
            ["`StandardScaler()`", "`(x - μ) / σ`", "Mean = 0 / SD = 1", "Moderate (after P99 cap)", "Default after Winsorization (`Mod 5, 6, 7` — Exam Q20)."],
            ["`MinMaxScaler()`", "`(x - min) / (max - min)`", "Range `[0, 1]`", "VERY POOR (`+120%` Range!)", "Bounded percentages `[0–100%]` or neural image inputs."],
            ["`RobustScaler()`", "`(x - Q2) / (Q3 - Q1)`", "Median = 0 / IQR = 1", "EXCELLENT (ignores tails!)", "Uncapped skewed telemetry (`raw spend` before P99 cap!)."],
        ],
        left=0.50, top=1.22, width=12.333, height=2.95, col_widths=[2.00, 2.35, 2.00, 2.40, 3.583], font_size=9.2,
        cell_fills={(1, 3): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (2, 3): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_panel_card(s, 0.50, 4.35, 12.333, 1.58, "EXPERT INSIGHT: PAIRING P99 WINSORIZATION + STANDARDSCALER", [
        ("Best Practice:", "At Apex Bank, capping raw spend at `P99 ($13,899)` FIRST stabilizes `μ` and `σ`, allowing standard `StandardScaler` (`z-score`) to deliver textbook `0 / 1` Gaussian variance cleanly!"),
    ], accent=T.NAVY, body_size=9.9)
    T.add_callout(s, "EXAM VS PRODUCTION CLARITY",
                  "Keep `StandardScaler` (`Mean=0, SD=1`) vs `MinMaxScaler` (`[0,1]`) sharp for Q20, and keep `RobustScaler` ready in your toolkit whenever raw outlier caps aren't permitted.",
                  style="teal")
    T.add_footer(s, 43, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 43 | Comparing Standard, MinMax & RobustScaler",
                "Compare all three scikit-learn scalers on one compact grid. Notice how `RobustScaler` mirrors Module 3's Median + IQR directly (`(x - Median) / IQR`), while `StandardScaler` mirrors Mean + SD (`(x - Mean) / SD`) once P99 caps extreme tails.",
                "Contrast Row 2 (MinMax POOR outlier immunity) vs Row 3 (Robust EXCELLENT).",
                "Remember Module 3: why did `10` outliers inflate `IQR` by only `+3.5%` vs `Range` `+120.0%`? That's literally why `RobustScaler` resists outliers while `MinMaxScaler` collapses!")

    # =========================================================================
    # SLIDE 44: Socratic Boardroom Debate — Outlier Flag in Forecasting vs Underwriting
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 44/50 • SOCRATIC ARCHITECTURE DEBATE", "Debate: Should spend_outlier_flag Feed CFO Forecasting, CRO Risk, or Fraud?", "DEBATE 44/50", badge_bg=T.RED, badge_fg=T.WHITE)
    stances = [
        ("CFO TEAM: 'USE IT IN SPEND MODELS!'", [
            ("Position:", "'Keep `spend_capped ($13,899)` so OLS slopes stay stable, AND include `spend_outlier_flag` to capture systematic mean-reversion next quarter!'"),
            ("Outcome:", "Clean test accuracy—yet inspect sign (`negative` reversion weight if trailing spike was one-time!)."),
        ], T.NAVY),
        ("CRO & FRAUD: 'WAIT—TEST STABILITY!'", [
            ("Position:", "'In credit underwriting (`GoodBad`), a one-time holiday surge (`APEX-10642`) might signal account compromise or business-on-personal card misuse!'"),
            ("Risk:", "If flag relies on 10 tiny points (`n=10`), small-sample weights fluctuate across splits!"),
        ], T.RED),
        ("GOVERNANCE RESOLUTION (FEATURE AUDIT)", [
            ("Rule:", "1. Keep `spend_outlier_flag` ALWAYS in Fraud/Compliance Audit Queues (`> $13,899`)."),
            ("2. In Credit Scorecards (SR 11-7):", "Test permutation stability across 5 CV folds before keeping rare `1%` flags in production underwriting!"),
        ], T.TEAL),
    ]
    for i, (sh, sitems, acc) in enumerate(stances):
        T.add_panel_card(s, 0.50 + i * 4.18, 1.25, 3.98, 4.65, sh, sitems, accent=acc, body_size=9.8)
    T.add_callout(s, "SMALL-CELL STABILITY PRINCIPLE",
                  "Any binary feature active on <= 1% of accounts (`n=10`, only `~2–3` in a 25% test split!) must pass k-fold cross-validation stability checks before underwriting approval.",
                  style="gold")
    T.add_footer(s, 44, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 44 | Debate on 1%-Sparsity Outlier Flag Features",
                "Facilitate a sharp ML-governance discussion: with 1,000 total accounts, `P99` sets `spend_outlier_flag = 1` on only 10 accounts (~7 in Train, ~3 in Test). Should rare 1% anomaly flags go into credit approval models without cross-validation variance checks?",
                "Highlight how small `n=2–3` in holdout can create noisy coefficient estimates.",
                "If a flag only turns on for 7 customers in `X_train`, can a Single Unpruned Decision Tree overfit directly on those 7 rows? (YES — sets up Module 6 Pruning!)")

    # =========================================================================
    # SLIDE 45: Interaction Features Clinic — Nonlinear Signal Extraction
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 45/50 • SIGNAL EXTRACTION CLINIC", "Why Domain Interactions Help Linear Models Compete With Random Forests", "BUFFER 45/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "BUILDING MULTIPLICATIVE & RATIO BANKING INTERACTIONS SAFELY",
"""# Additive Linear Model thinks:  risk = w1 * Util + w2 * Late  (treats effects separately)
# Reality (Module 4):  0 lates & 80% util vs 2 lates & 80% util compounds risk!

df["util_x_late"] = df["util_imp"] * (df["late_payments_12m"] + 1)
df["credit_cushion_usd"] = np.maximum(df["credit_limit"] - df["spend_capped"], 0.0)
df["is_high_util_hotspot"] = ((df["card_tier"] == "Visa Platinum") & (df["util_imp"] > 75)).astype(int)""",
        0.50, 1.22, 8.20, 4.72, code_size=8.7)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 4.72, "LINEAR + SR 11-7 SYNERGY", [
        ("Logistic Boost:", "Passing domain interactions like `util_x_late` gives interpretable Logistic Regression nonlinear power while keeping full SR 11-7 auditability!"),
        ("Watch VIF:", "Adding interactions raises correlation with parent variables—pair with L1 Lasso / Ridge C (`LogisticRegression`) so weights stay stable!"),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "REGULATED BANKING SECRET WEAPON",
                  "Notice why Module 6 Logistic Regression (`AUC = 0.8463`) actually OUTPERFORMS Random Forest (`AUC = 0.8161`) in ROC discrimination—clean domain engineering on linear odds beats noisy greedy trees!",
                  style="teal")
    T.add_footer(s, 45, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 45 | Domain Interactions for Interpretable Models",
                "Show why regulated banks love combining thoughtful interaction features with Logistic Regression rather than blindly throwing raw tables at deep ensembles: clean ratios + interactions push Logistic Regression to `0.8463 ROC-AUC`—higher than Random Forest (`0.8161`)—while preserving smooth ECOA compliance!",
                "Highlight `credit_cushion_usd` and `is_high_util_hotspot` (Platinum >75% from Mod 2).",
                "Remember our VIF lesson: if you add `A * B` alongside `A` and `B`, why does L2/L1 regularization (`Ridge` / `Lasso` / `LogReg C`) matter?")

    # =========================================================================
    # SLIDE 46: Target Leakage Trap Audit (Cross-Mandate Guardrails)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 46/50 • TARGET LEAKAGE AUDIT", "Three Sneaky Future-Leakage Mistakes Across CFO, CRO & CMO Mandates", "BUFFER 46/50", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Mandate / Module", "Valid Predictive Inputs (Day 0)", "FORBIDDEN Future / Hidden Leaks", "Consequence if Leaked"],
        [
            ["Mod 5: Spend (`next_quarter_spend`)", "`prev_quarter_spend`, `limit`, `income`, `txn_count`", "`GoodBad` / future Q2 default outcome", "Cannot know next quarter's charge-off when forecasting Q2 spend on Day 1!"],
            ["Mod 6: Risk (`GoodBad` Default)", "`util%`, `late_12m`, `CreditHistory`, `stress` ratios", "`next_quarter_spend` or late collections fees", "Cardholder who stops spending AFTER defaulting leaks target retrospectively!"],
            ["Mod 7: Personas (Unsupervised)", "5 behavioral metrics (`spend, util, xb, inc, txns`)", "`true_persona`, `GoodBad`, `next_quarter_spend`", "Destroys Unsupervised discovery—turns clustering into circular label lookup!"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[2.35, 3.30, 3.05, 3.633], font_size=9.2,
        cell_fills={(r, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True) for r in range(3)}
    )
    T.add_callout(s, "TIME-TRAVEL AUDIT QUESTION",
                  "Before keeping ANY feature in `X`: verify the exact timestamp when that column is recorded—any post-event behavior (`next_quarter_spend` when predicting `GoodBad`) is illegal Target Leakage!",
                  style="red")
    T.add_footer(s, 46, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 46 | Target Leakage Time-Travel Check",
                "Distinguish Data Leakage (`scaling X_test before split` — Q19) from Target Leakage (`feeding future columns into past predictions`). Walk all three Apex mandates cleanly so learners never pass `next_quarter_spend` into `GoodBad` classification or `true_persona` into `K-Means`!",
                "Highlight column 3 (`FORBIDDEN Future / Hidden Leaks`) across all three modules.",
                "If a model uses 'Total Collections Calls Received After Default' to predict defaults and hits `99.8% AUC`—why does it hit `50%` on brand-new applicants? (Target leakage—0 calls happened before default!)")

    # =========================================================================
    # SLIDE 47: Modern Scikit-Learn Code Clinic — set_output(transform="pandas")
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 47/50 • MODERN SKLEARN ERGONOMICS", "Keeping Feature Names Alive: preprocessor.set_output(transform='pandas')", "BUFFER 47/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "SOLVING THE 'ANONYMOUS NUMPY ARRAY' HEADACHE IN SKLEARN >= 1.2",
"""# Classic headache: preprocessor.fit_transform(X_train) returns a nameless NumPy ndarray!
# Fixing SHAP & Coefficient Inspection in 1 Modern Line:
preprocessor.set_output(transform="pandas")

X_train_df = preprocessor.fit_transform(X_train)
X_test_df  = preprocessor.transform(X_test)
print(X_train_df.columns.tolist()[:5])
# -> ['num__age', 'num__annual_income_k', 'num__credit_limit', ...]  # CLEAN NAMED DATAFRAME!""",
        0.50, 1.22, 8.20, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 4.72, "SHAP & VIF AUDIT PAYOFF", [
        ("1. Instant Interpretability:", "No more guessing whether `Feature #3` is `credit_utilization_pct` or `late_payments_12m`!"),
        ("2. Seamless VIF Checks:", "Pass `X_train_df` straight into `statsmodels` VIF or Lasso coefficient bar charts cleanly."),
        ("3. Requirement:", "Pass `sparse_output=False` inside `OneHotEncoder` so `set_output('pandas')` outputs dense labeled columns."),
    ], accent=T.NAVY, body_size=9.5)
    T.add_callout(s, "ESSENTIAL SKLEARN PRO TIP",
                  "One single call—`preprocessor.set_output(transform='pandas')`—preserves every engineered column name all the way into Module 5 Lasso weights and Module 6 SHAP charts!",
                  style="gold")
    T.add_footer(s, 47, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 47 | Modern Sklearn Pandas Output Retention",
                "Share one massive quality-of-life tip from Scikit-Learn 1.2+: `preprocessor.set_output(transform='pandas')` forces `ColumnTransformer` to return a clean DataFrame with preserved column names instead of a bare nameless NumPy array!",
                "Point to `sparse_output=False` on `OneHotEncoder` as the companion requirement.",
                "How much easier does inspecting Lasso coefficients or SHAP bars become when every output column carries `num__credit_utilization_pct` instead of index `[3]`?")

    # =========================================================================
    # SLIDE 48: Module 4 Executive Glossary (10 Core Terms)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 48/50 • EXECUTIVE GLOSSARY", "Module 4 Reference Lexicon: 10 Feature Prep & Governance Terms", "BUFFER 48/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Term", "Crisp Banking & Pipeline Definition"],
        [
            ["Median Imputation", "Replacing missing numeric values with train-split P50 (`26.83%`); preserves center & keeps all `1,000` IDs."],
            ["Zero-Fill Fallacy", "Misusing `.fillna(0)` on unknown bureau risk data (`credit_utilization_pct`), falsely scoring risk as 0% debt."],
            ["P99 Winsorization", "Capping upper 1% extreme anomalies (`$13,899.10`) without hurting legitimate Infinite VIPs (`$7,763` IQR fix)."],
            ["Chi-Square (χ²) & V", "Categorical independence test (`CreditHistory × GoodBad`: `χ²=38.53, V=0.196`) before feature encoding."],
            ["Survivorship (A34)", "Why approved `A34` ('Critical/Other') borrowers post `81.0%` Good vs unproven thin-file `A30` (`44.1%`)."],
        ],
        left=0.50, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_styled_table(s,
        ["Term", "Crisp Banking & Pipeline Definition"],
        [
            ["One-Hot (drop='first')", "Expanding K categories into `K-1` binary flags (Q18); prevents fake `0–4` ranking and collinear Dummy Trap."],
            ["Data Leakage", "Fitting imputers, caps, or scalers BEFORE `train_test_split`, leaking holdout moments into training (Q19)."],
            ["StandardScaler (z)", "Standardizes numeric features to `Mean = 0, SD = 1`; resilient vs `MinMaxScaler [0, 1]` on tails (Q20)."],
            ["ColumnTransformer", "Sklearn router applying Numeric (`Imp+Scale`) vs Categorical (`OHE`) pipelines cleanly without leakage."],
            ["Scale-Invariant Model", "Tree algorithms (Decision Tree / Random Forest) whose split rules stay unchanged regardless of scaling."],
        ],
        left=6.78, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_callout(s, "TEAM VOCABULARY ALIGNMENT",
                  "Share Slide 48 across Risk Modeling, Data Engineering, and Model Validation partners so pipeline specs stay unambiguous.",
                  style="gold")
    T.add_footer(s, 48, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 48 | Module 4 Executive Glossary",
                "Use Slide 48 as a crisp one-page glossary uniting Imputation, P99 Winsorization, Chi-Square A34 survivorship, Data Leakage, and Scaling governance.",
                "Highlight `ColumnTransformer` and `Scale-Invariant Model` before running Flashcards.",
                "Quick check: Does `Random Forest` change accuracy if you pass unscaled dollars vs `StandardScaler`? (0% change!)")

    # =========================================================================
    # SLIDE 49: Bonus Lightning Flashcards A–F
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 49/50 • LIGHTNING FLASHCARDS", "Six 15-Second Preprocessing Drills (No Code Windows Open!)", "DRILL 49/50", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    cards = [
        ("FLASHCARD A", "Global Tukey IQR (`$7,763`) vs Tier-Aware P99 (`$13,899`): Which protects our `160` Visa Infinite VIPs?", T.NAVY),
        ("FLASHCARD B", "`A30=44.1%`, `A32=66.6%`, `A33=61.3%`, `A34=81.0%` Good. Can we map `0, 1, 2, 3, 4` or MUST we One-Hot Encode?", T.RED),
        ("FLASHCARD C", "Does `pipe.fit_transform(df_all_1000)` before `train_test_split` violate Data Leakage?", T.TEAL),
        ("FLASHCARD D", "`StandardScaler` sets `(Mean=0, SD=1)` OR `[0, 1]` bounds? Which gets crushed by one `$30K` outlier?", T.NAVY_MID),
        ("FLASHCARD E", "Of Lasso (Mod 5), LogReg (Mod 6), Random Forest (Mod 6), and K-Means (Mod 7), which ONE is scale-invariant?", T.GOLD),
        ("FLASHCARD F", "At `2+ late payments`, Apex default risk jumps from `19.10%` to what exact % (`4.17x` cliff)?", T.RED),
    ]
    for i, (fh, fb, acc) in enumerate(cards):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + (i % 3) * 4.18, 1.25 + (i // 3) * 2.38, 3.98, 2.20,
                         fh, [fb], accent=acc, title_color=tc, body_size=10.1)
    T.add_callout(s, "90-SECOND COHORT CHECK",
                  "Poll every card A–F before revealing Slide 50's Answer Key and launching Module 5 Regression!",
                  style="navy")
    T.add_footer(s, 49, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 49 | Rapid-Fire Feature Engineering Flashcards",
                "Walk rapidly across Flashcards A–F testing all six Module 4 pillars: P99 VIP rescue, One-Hot A34, Data Leakage order, Standard vs MinMax, Tree Invariance, and the 79.63% delinquency cliff.",
                "Pause 15 seconds per card for room consensus.",
                "Who caught ALL six flashcards cleanly?")

    # =========================================================================
    # SLIDE 50: Flashcard Answer Key & Launch Gate to Module 5
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 50/50 • FLASHCARD SOLUTIONS & LAUNCH GATE", "Flashcard Key A–F & Ready-to-Advance Gate to Module 5 Regression", "DONE 50/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Card", "Exact Verified Answer", "Why It Matters Downstream"],
        [
            ["A", "Tier-Aware P99 (`$13,899.10`) + `spend_outlier_flag`", "Global `$7,763` destroys `118/160 (73.8%)` of our `$1.37M` Visa Infinite VIP tier!"],
            ["B", "MUST One-Hot Encode (`drop='first'`); NEVER Ordinal `0–4`", "Non-monotonic `A34` (`81.0%` Good, `χ²=38.53, V=0.196`) breaks linear integer order (Exam Q18)"],
            ["C", "YES — Severe Data Leakage!", "ALWAYS split `X_train / X_test` FIRST, fit ONLY on `X_train`, and `.transform(X_test)` (Exam Q19)"],
            ["D", "`StandardScaler` sets `(Mean=0, SD=1)`; `MinMaxScaler` `[0,1]` gets crushed", "`MinMaxScaler` jams 99% of customers near zero under extreme outliers (Exam Q20)"],
            ["E", "Random Forest (`200 trees, d=8`) is Scale-Invariant!", "Tree threshold splits ignore monotonic rescaling; Lasso, LogReg & K-Means MUST scale!"],
            ["F", "`79.63%` Default Rate (`86 / 108` accounts = `4.17x` cliff!)", "Validates Module 2 risk rule and serves as top predictor across Module 6 scorecards"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68, col_widths=[0.65, 5.25, 6.433], font_size=9.3,
        cell_fills={(r, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for r in range(6)}
    )
    T.add_callout(s, "MODULE 4 COMPLETE — PROCEED TO MODULE 5 (SPEND FORECASTING REGRESSION)",
                  "All 50 slides (35 Core + 15 Reserve), 7 canonical EDA charts, Q18–Q20 exam checks, and leak-free 17-column pipeline verified. Next: 05_Spend_Forecasting_Regression.ipynb!",
                  style="gold")
    T.add_footer(s, 50, 50, FOOTER_TAG)
    T.set_notes(s, "CLOSEOUT 50/50 | Flashcard Key & Module 5 Launch",
                "Verify unanimous sign-off across Cards A–F and officially launch Module 5: Supervised Regression (`05_Spend_Forecasting_Regression.ipynb`) to solve the CFO's quarterly spend forecasting mandate!",
                "Confirm 100% readiness and transition directly into Module 5.",
                "Which model will conquer our `r = +0.999` collinear twin best—Standard OLS, Ridge (L2), or Lasso (L1, alpha=25)? Let's run the bake-off in Module 5!")
