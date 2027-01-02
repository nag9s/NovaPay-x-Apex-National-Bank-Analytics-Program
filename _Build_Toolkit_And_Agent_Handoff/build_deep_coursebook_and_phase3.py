import os, sys, re
sys.path.insert(0, "/home/antigravity/work")
from docx import Document
import docx_theme as T

_strip_ticks = lambda s: re.sub(r"`([^`\n]+)`", r"\1", s) if isinstance(s, str) else s
_orig_bp, _orig_bl, _orig_cb, _orig_tbl = T.add_body_para, T.add_bullet, T.add_callout_box, T.add_styled_table
T.add_body_para = lambda doc, text, **kw: _orig_bp(doc, _strip_ticks(text), **kw)
T.add_bullet = lambda doc, bold_prefix, text, **kw: _orig_bl(doc, _strip_ticks(bold_prefix), _strip_ticks(text), **kw)
T.add_callout_box = lambda doc, label, body_text, **kw: _orig_cb(doc, _strip_ticks(label), _strip_ticks(body_text), **kw)
T.add_styled_table = lambda doc, headers, rows, **kw: _orig_tbl(
    doc, [_strip_ticks(h) for h in headers], [[_strip_ticks(c) for c in r] for r in rows], **kw
)

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
C1 = "/home/antigravity/work/charts_mod1"
C2 = "/home/antigravity/work/charts_mod2"
C3 = "/home/antigravity/work/charts_mod3"
C4 = "/home/antigravity/work/charts_mod4"
C5 = "/home/antigravity/work/charts_mod5"
C6 = "/home/antigravity/work/charts_mod6"
C7 = "/home/antigravity/work/charts_mod7"
CM = "/home/antigravity/work/charts_master_fixed"


def build_coursebook():
    doc = Document()
    T.set_page_margins(doc, top=0.60, bottom=0.60, left=0.65, right=0.65)
    T.set_header_footer(
        doc,
        "NOVAPAY × APEX NATIONAL BANK  |  Unified Master Coursebook (Chapters 0–7)",
        "NovaPay × Apex National Bank — Canonical Reference Manual (seed=42 Verified)",
    )

    T.add_chapter_banner(
        doc,
        "ENTERPRISE ANALYTICS COURSEBOOK  •  16-HOUR UNIFIED EDITION (CHAPTERS 0–7)",
        "Applied Data Analytics & Predictive Modeling for Card Issuing",
        "NovaPay × Apex National Bank — End-to-End CRISP-DM Reference on One Single Source of Truth (seed=42).",
        bg_hex=T.NAVY_HEX,
    )

    T.add_styled_table(
        doc,
        ["Program Component", "Canonical Specification"],
        [
            ["Program Architecture", "7 Modules / 16 Hours across Chapters 0–7 covering Business Understanding through MLOps Deployment"],
            ["Canonical Telemetry", "load_novapay_apex_data(seed=42) — 1,000 cardholders (16 cols), 1,000 bureau rows (9 NaNs), 6,000 txns, 24 monthly points"],
            ["Executive Slide Decks", "Mod1_50Slides through Mod7_50Slides (50 slides each = 350 slides with 4-paragraph spoken architect notes)"],
            ["Cloud Practice & Assessments", "01–07 Core + PreRead + CrestPay Practice/Solutions Notebooks | 29Q_Certification_Bank | Mod7_Capstone_Brief_Rubric"],
        ],
        col_widths=[2.15, 4.99],
        font_size=9.0,
    )

    T.add_section_heading(doc, "0. Canonical Single Source of Truth (seed=42 Program Map)", space_before=6, space_after=4)
    T.add_body_para(
        doc,
        "Every table, equation, chart, and governance control inside this Unified Coursebook traces directly to executed outputs across Notebooks 01 through 07 using fixed deterministic seed=42. Holding one unified quantitative baseline guarantees complete parity between learner code cells, executive slides, facilitator rubrics, and your final 29-question certification examination.",
    )
    T.add_styled_table(
        doc,
        ["Ch", "Module & Hours", "Notebook", "Verified Canonical Metrics (Single Source of Truth)"],
        [
            ["Ch 0–1", "Economics & CRISP-DM (1h)", "01_Intro", "$3,850,911.53 Q1 spend | 1.85% interchange ($71,241.86) | $5K default wipes $270,270 | Platinum 41.57% def"],
            ["Ch 2", "Python, NumPy & Pandas (4h)", "02_Python", "Pandas on NumPy ndarray | .size attr vs .size() | inner join drops 4 dormants (1,000 → 996) | 79 Plat >75%"],
            ["Ch 3", "Descriptive Stats (1h)", "03_Stats", "Mean $3,850.91 vs Med $2,963.57 (skew +2.515) | Util r=-0.559 vs GoodBad | Twin Spend r=+0.999"],
            ["Ch 4", "Diagnostic EDA & Prep (2h)", "04_EDA", "9 NaNs (0.9%, Med 26.83%) | IQR $7,763 breaks 73.8% VIPs vs P99 $13,899 | A34 81.0% Good (χ²=38.53, V=0.196)"],
            ["Ch 5", "CFO Regression (2h)", "05_Reg", "Simple R²=0.7643 → Clean 6f OLS R²=0.9380 ($809) → LassoCV (α=11.94) R²=0.9811 ($447 RMSE, WAPE 7.31%, VIF 15.19)"],
            ["Ch 6", "CRO Classification (4h)", "06_Class", "LogReg ROC-AUC=0.8478 (82.0% Acc, Brier 0.1367); p≥0.80 cuts loss 53.0% ($132,850 → $62,500) | DT d=15 100%→68.8% | RF 82.0%"],
            ["Ch 7", "CMO Clustering (2h)", "07_Seg", "K=4 Elbow 1,718→602 (-65.0%) | Sil=0.5672 | CH=2,424.8 | ARI=0.9946 (Ward 0.9909) | Revolvers 74.4% def | PSI M1 0.0072→M6 1.7190"],
        ],
        col_widths=[0.55, 1.50, 0.80, 4.29],
        font_size=8.0,
    )

    # =========================================================================
    # CHAPTERS 0 & 1
    # =========================================================================
    T.add_chapter_banner(
        doc,
        "CHAPTERS 0 & 1  •  HOUR 1  •  01_Intro_NovaPay_Apex_Blueprint.ipynb",
        "Four-Party Payment Economics, CRISP-DM & Analytics Maturity",
        "Connecting payment rails and unit economics directly to Apex National Bank's C-suite mandates.",
        bg_hex=T.NAVY_DARK_HEX,
    )

    T.add_section_heading(doc, "1.1 Open-Loop Four-Party Rails & Issuing P&L Asymmetry")
    T.add_body_para(
        doc,
        "Enterprise analytics initiatives succeed only when quantitative metrics reflect real balance-sheet cashflows. In the NovaPay × Apex National Bank open-loop four-party model, four entities interact on every authorization swipe: (1) the Cardholder (borrowing on revolving credit lines), (2) the Issuing Bank (Apex National Bank, funding settlement and bearing 100% of credit principal default risk), (3) the Card Network (NovaPay, routing ISO-8583 authorizations, cross-border FX clearing, and network tokenization rules), and (4) the Merchant + Acquirer.",
    )
    T.add_body_para(
        doc,
        "Because Apex earns an illustrative net interchange yield of 1.85% on gross purchase volume while absorbing 100% of Exposure at Default (EAD ≈ $5,000 per charged-off card), issuer unit economics are profoundly asymmetric. Specifically, recovering a single $5,000 default requires $5,000 / 0.0185 = $270,270.27 in healthy cumulative card spend—roughly the entire quarterly spending of 70.2 average Apex accounts! Conversely, declining a healthy Good applicant forfeits roughly $150 in net annual fee and interchange contribution, establishing a 33.3-to-1 ($5,000 vs. $150) cost asymmetry.",
    )
    T.add_styled_table(
        doc,
        ["NovaPay Card Tier", "Accounts (%)", "Avg Qtr Spend", "Total Qtr Spend (%)", "Avg Util (%)", "Default Rate (%)"],
        [
            ["NovaPay Classic", "278 (27.8%)", "$1,563.82", "$434,742.52 (11.3%)", "40.31%", "40.29% (112 Bad)"],
            ["NovaPay Platinum", "332 (33.2%)", "$2,893.51", "$960,645.44 (24.9%)", "44.77%", "41.57% (Hotspot)"],
            ["NovaPay Signature", "230 (23.0%)", "$4,735.38", "$1,089,137.84 (28.3%)", "27.41%", "20.43% (47 Bad)"],
            ["NovaPay Infinite", "160 (16.0%)", "$8,539.91", "$1,366,385.73 (35.5%)", "19.41%", "6.87% (Margin Engine)"],
            ["PORTFOLIO TOTAL", "1,000 (100%)", "$3,850.91", "$3,850,911.53 (100%)", "35.48%", "30.80% (692 Good / 308 Bad)"],
        ],
        col_widths=[1.38, 1.05, 0.95, 1.38, 0.85, 1.53],
        highlights={
            (1, 4): ("FDEDEC", T.RGB_RED, True),
            (1, 5): ("FDEDEC", T.RGB_RED, True),
            (3, 3): ("ECFDF5", T.RGB_TEAL, True),
            (3, 5): ("ECFDF5", T.RGB_TEAL, True),
            (4, 0): ("EEF2FF", T.RGB_NAVY_DARK, True),
            (4, 3): ("EEF2FF", T.RGB_NAVY_DARK, True),
        },
        font_size=8.6,
    )
    T.add_figure(doc, f"{C1}/m1_chart_asymmetric_pnl.png", "Figure 1.1: Asymmetric P&L Reality — one $5,000 False Positive default wipes out $270,270 of healthy volume.")
    T.add_figure(doc, f"{C1}/m1_chart_tier_dual.png", "Figure 1.2: Spend Power vs. Default Risk Divergence across all four NovaPay card tiers (seed=42).")

    T.add_section_heading(doc, "1.2 Analytics Maturity Ladder, CRISP-DM & Predictive Uncertainty")
    T.add_body_para(
        doc,
        "Data science maturity moves sequentially across four tiers: (1) Descriptive Analytics ('What happened?'—historical KPIs showing 24-month portfolio spend grew +34.63% from $3.16M to $4.25M while trailing Q1 spend sits at $3,850,911.53), (2) Diagnostic Analytics ('Why did it happen?'—root-cause slicing showing Classic and Platinum generate 81.2% of defaults or 250/308), (3) Predictive Analytics ('What will likely happen?'—probabilistic modeling of next_quarter_spend and GoodBad default probability), and (4) Prescriptive Analytics ('What optimal action should we execute?'—setting cutoff thresholds at p >= 0.80 to cut expected credit losses 53.0%). Crucially, summarizing past data in charts or pivot tables remains purely Descriptive Analytics regardless of visual complexity.",
    )
    T.add_body_para(
        doc,
        "All modeling projects execute recursively along CRISP-DM's six phases: Business Understanding, Data Understanding, Data Preparation (40%–50% of project effort), Modeling, Evaluation (against holdout test P&L, never just train R²), and Deployment (monthly PSI monitoring + Federal Reserve SR 11-7 documentation). Crucially, Predictive Analytics quantifies expected conditional trajectories plus residual noise bounds—never 100% deterministic certainty.",
    )
    T.add_callout_box(
        doc,
        "CERTIFICATION & BOARDROOM ANCHOR  •  TARGET LEAKAGE FIREWALL",
        "Never pass future outcomes (next_quarter_spend, GoodBad) or latent labels (true_persona) into upstream preprocessing or unsupervised clustering. Meanwhile, understand that our 69.2% Good / 30.8% Bad training dataset reflects intentional class-balanced risk modeling—requiring Bayes prior-odds recalibration in Module 6 before live 95/5 or 96.8/3.2 prime deployment.",
        style="gold",
    )

    # =========================================================================
    # CHAPTER 2
    # =========================================================================
    T.add_chapter_banner(
        doc,
        "CHAPTER 2  •  HOURS 2–5  •  02_Python_NumPy_Pandas_Viz.ipynb",
        "Python Data Structures, Vectorized NumPy, Pandas Joins & Visual Diagnostics",
        "Building clean C-speed data pipelines that prevent silent dtype corruption and survivorship bias.",
        bg_hex=T.NAVY_DARK_HEX,
    )
    T.add_section_heading(doc, "2.1 Core Python Architecture & The Five-Library Stack")
    T.add_body_para(
        doc,
        "Every enterprise analytics pipeline on Apex's workstation stands on Python's five foundational libraries: Python 3.12 Core handles single-record authorization dictionaries (O(1) hash lookups) and reusable def pricing functions; NumPy provides homogeneous C-memory n-dimensional arrays; Pandas wraps labeled indices, NaN handling, groupby(), and SQL merges directly ON TOP of NumPy arrays (type(df['credit_limit'].values) == numpy.ndarray); Matplotlib/Seaborn construct executive figures; and Scikit-Learn ingests NumPy matrices for supervised and unsupervised modeling.",
    )
    T.add_figure(doc, f"{C2}/mod2_5lib_stack.png", "Figure 2.1: Architectural stack — Pandas builds directly on top of NumPy C-arrays at NovaPay × Apex Bank.")

    T.add_section_heading(doc, "2.2 NumPy Array Traps, Pandas Joins & Exploratory Plotting")
    T.add_bullet(doc, "Attribute vs. Method Trap (.size vs .size()):", "Calling arr.size() raises a TypeError because .size is an integer property counting total array elements, whereas arr.reshape(r, c) returns a non-destructive view leaving shapes untouched and arr.resize(r, c) mutates in-place.")
    T.add_bullet(doc, "Pandas Upcasting & Missingness:", "When bureau_snapshot_df (1,000 × 6) arrives with exactly 9 NaNs (0.9%) in credit_utilization_pct, integer counts upcast automatically to float64—detectable immediately via df.isna().sum().")
    T.add_bullet(doc, "Join Integrity Trap (1,000 → 996):", "Executing an INNER join between cardholders_df (1,000) and transactions_df (6,000 authorizations across 996 active accounts) silently deletes 4 dormant cardholders! Always use how='left' from the master customer table.")
    T.add_bullet(doc, "Cohort Masking & Visual Taxonomy:", "Boolean filtering isolates 79 high-risk NovaPay Platinum accounts (>75% utilization). Visually, Line Charts track time-ordered series, Scatter Plots pair two continuous variables, Boxplots isolate Q1/Median/Q3/IQR anomalies (catching 10 extreme spenders >$18K led by APEX-10642 at $30,335), and Histograms/KDE plots expose bimodal Good (~20%) vs Bad (~78%) utilization peaks.")
    T.add_figure(doc, f"{C2}/mod2_merge_join_concat.png", "Figure 2.2: Left Outer Join preserves all 1,000 cardholders while Inner Join silently loses 4 dormant accounts.")
    T.add_figure(doc, f"{C2}/mod2_boxplot_and_hist.png", "Figure 2.3: Tukey Boxplot exposes 10 anomalies (>$18K) while KDE Histogram proves bimodal credit risk separation.")

    # =========================================================================
    # CHAPTER 3
    # =========================================================================
    T.add_chapter_banner(
        doc,
        "CHAPTER 3  •  HOUR 6  •  03_Descriptive_Stats_Portfolio.ipynb",
        "Descriptive Statistics, Outlier Sensitivity & Correlation Bounds",
        "Turning boxplot anomalies into mathematical proof for data prep and regression selection.",
        bg_hex=T.NAVY_DARK_HEX,
    )
    T.add_section_heading(doc, "3.1 Central Tendency, Bessel Correction & Dispersion Resistance")
    T.add_body_para(
        doc,
        "Across Apex's 1,000 accounts, arithmetic Mean quarterly spend equals $3,850.91 while the Median sits at $2,963.57—a +$887.34 (+29.9%) right-skew wedge caused by positive skewness (+2.515) and 10 extreme outliers ($19.5K–$30.3K). Only the Mean scales cleanly across N to recover total portfolio spend ($3,850,911.53), whereas the Median tracks the typical household experience (protecting marketing promotions from unreachable thresholds like $1,563.82 vs Classic's $655.56 median).",
    )
    T.add_body_para(
        doc,
        "Spread diagnostics further separate brittle extremes from robust dispersion: sample Standard Deviation uses Bessel's ddof=1 denominator (N - 1 = 999) in Pandas to avoid downward variance bias (`np.std(arr, ddof=1)`). Removing the 10 spend outliers drops Range a staggering 54.5% ($30,255.30 down to $13,754.27—an equivalent +120.0% outlier explosion!) and cuts SD 18.8% ($3,545 → $2,879, +23.1% explosion), yet moves Interquartile Range (IQR = Q3 - Q1) only +3.5% ($2,237 → $2,316). To compare dispersion across different units ($8,883 Credit Limit SD vs. 27.50% Util SD), compute dimensionless Coefficient of Variation: CV% = (SD / Mean) × 100.",
    )
    T.add_figure(doc, f"{C3}/mod3_tier_mean_vs_median.png", "Figure 3.1: Skewness collapses cleanly across card tiers (+8.48 Classic vs. +0.30 Infinite near-symmetry).")
    T.add_figure(doc, f"{C3}/mod3_range_vs_iqr_resistance.png", "Figure 3.2: Range explodes +120% under 10 spend anomalies while IQR shifts only +3.5%.")

    T.add_section_heading(doc, "3.2 Correlation Bounds, Spearman Immunity & Collinearity Alarm")
    T.add_body_para(
        doc,
        "By the Cauchy–Schwarz inequality, Pearson linear correlation r = Cov(X,Y) / (SD_X · SD_Y) is strictly bounded inside [-1.0, +1.0]. Negative signs signal inverse direction, NOT weakness: credit_utilization_pct vs. GoodBad records r = -0.559—stronger in magnitude than positive income r = +0.36 or limit r = +0.36! Meanwhile, Spearman rank correlation (rho = +0.971 vs Pearson r = +0.766 on full PrevSpend vs. NextSpend) resists extreme $30K leverage spikes, while prev_quarter_spend and avg_monthly_spend exhibit r = +0.999 linear redundancy—triggering Module 5's VIF = 15.19 multicollinearity alarm.",
    )
    T.add_figure(doc, f"{C3}/mod3_pearson_vs_spearman.png", "Figure 3.3: Outlier corruption pulls Pearson correlation down (+0.972 → +0.766) while Spearman rank stays invariant (+0.971).")

    # =========================================================================
    # CHAPTER 4
    # =========================================================================
    T.add_chapter_banner(
        doc,
        "CHAPTER 4  •  HOURS 7–8  •  04_Diagnostic_EDA_FeatureEng.ipynb",
        "Diagnostic EDA, Winsorization & Leak-Free Feature Pipelines",
        "Resolving bureau missingness, sparing VIP spenders, and engineering domain risk ratios.",
        bg_hex=T.NAVY_DARK_HEX,
    )
    T.add_section_heading(doc, "4.1 Median Imputation, Tier-Aware Winsorization & Statistical Chi-Square")
    T.add_body_para(
        doc,
        "Data preparation remedies the exact three hazards audited in Module 3. First, replacing the 9 missing bureau records (0.9% MCAR) with the training Median utilization preserves the exact empirical median (26.83%) and dispersion (27.39% SD) across all 1,000 rows without listwise truncation. Second, applying a naive global Tukey IQR upper fence ($7,763.49) falsely brands 73.8% (118 of 160) of Apex's premier NovaPay Infinite accounts as defects! Switching to Tier-Aware 99th-Percentile (P99) Winsorization ($13,899.10) paired with a binary spend_outlier_flag preserves 99% of VIP spending intact while slashing skewness from +2.515 down to +1.07.",
    )
    T.add_body_para(
        doc,
        "Categorical chi-square analysis proves CreditHistory strongly tracks credit survival (χ² = 38.53, Cramér's V = 0.196): code A34 achieves 81.0% Good accounts vs. A30's 44.1% Good (and accounts with 2+ trailing late payments suffer a 4.17× default cliff: 79.63% vs 19.10%). Crucially, categorical strings A30–A34 must undergo OneHotEncoder transformation—never fake ordinal integers 0..4 which impose arbitrary equal spacing. Engineering ratio features (`utilization_income_stress` and `spend_to_limit_ratio`) and locking StandardScaler solely inside sklearn Pipeline(`.fit_transform(X_train)` -> `.transform(X_test)`) prevents train-to-test statistical leakage.",
    )
    T.add_figure(doc, f"{CM}/mslide07_img4.png", "Figure 4.1: Global IQR ($7,763) vs P99 Cap ($13,899) across NovaPay tiers (Left) & CreditHistory χ² = 38.53 (Right).")
    T.add_figure(doc, f"{C4}/mod4_pipeline_leakage.png", "Figure 4.2: Train-Only Imputation and Scaling Pipeline architecture preventing holdout leakage.")

    # =========================================================================
    # CHAPTER 5
    # =========================================================================
    T.add_chapter_banner(
        doc,
        "CHAPTER 5  •  HOURS 9–10  •  05_Spend_Forecasting_Regression.ipynb",
        "CFO Mandate: Spend Forecasting Regression & Regularization",
        "Resolving VIF=15.19 collinearity with scaled L1 Lasso to forecast quarterly spend within $447 RMSE.",
        bg_hex=T.NAVY_DARK_HEX,
    )
    T.add_section_heading(doc, "5.1 Ordinary Least Squares, Adjusted R² & WAPE vs. MAPE Economics")
    T.add_body_para(
        doc,
        "Predicting continuous positive next_quarter_spend across an 80/20 holdout split (n=200 test accounts) begins with Ordinary Least Squares minimizing Sum of Squared Residuals SSR = Σ(yᵢ - ŷᵢ)². While Simple OLS on prior spend alone stalls at R² = 0.7643 (RMSE = $1,578, Max Error = $13,901), Clean Multiple OLS (6 uncollinear drivers: prior spend, income, credit limit, cross-border share, late payments, tenure) jumps to Test R² = 0.9380, Adjusted R² = 0.9361, and RMSE = $809.",
    )
    T.add_body_para(
        doc,
        "To evaluate regression fairness rigorously, distinguish Raw R² (which never drops when noisy variables are added) from Adjusted R² = 1 - [(1 - R²)(n - 1)/(n - p - 1)], which explicitly penalizes unnecessary parameters p. Furthermore, treasury reporting must pair account-level MAPE (10.76% under Lasso—distorted heavily by 46.92% percentage misses on small <$1.5K accounts) with Dollar-Weighted WAPE = Σ|y - ŷ| / Σy = 7.31% (just 4.28% on >$5K high spenders!). Across the entire 200-card test pool ($978,685.22 actual vs. $979,417.53 predicted), random positive and negative residuals cancel out to just 0.07% aggregate pool error ($18,105.68 vs. $18,119.22 at 1.85% interchange)—143.8× tighter than single-account MAPE!",
    )
    T.add_styled_table(
        doc,
        ["Regression Model (80/20 Split, n=200)", "Test R²", "Adj R²", "RMSE ($)", "MAE ($)", "MAPE (%)", "WAPE (%)", "Max Err ($)"],
        [
            ["1. Simple LR (1 feature)", "0.7643", "0.7631", "$1,578", "$817", "24.18%", "16.70%", "$13,901"],
            ["2. Clean Multiple OLS (6 features)", "0.9380", "0.9361", "$809", "$532", "16.92%", "10.88%", "$6,566"],
            ["3. Collinear OLS (9 features, VIF=15.19)", "0.9809", "0.9799", "$450", "$359", "10.78%", "7.34%", "$1,192"],
            ["4. RidgeCV (L2, α=0.01, scaled)", "0.9809", "0.9799", "$450", "$359", "10.78%", "7.34%", "$1,192"],
            ["5. LassoCV (L1, α=11.94, scaled) ★", "0.9811", "0.9802", "$447", "$358", "10.76%", "7.31%", "$1,195"],
            ["6. ElasticNetCV (α=0.01, l1=0.95)", "0.9808", "0.9799", "$450", "$359", "10.79%", "7.34%", "$1,197"],
        ],
        col_widths=[1.88, 0.65, 0.65, 0.72, 0.68, 0.72, 0.72, 1.12],
        highlights={
            (4, 0): ("F0FDFA", T.RGB_TEAL, True),
            (4, 1): ("F0FDFA", T.RGB_TEAL, True),
            (4, 3): ("F0FDFA", T.RGB_TEAL, True),
            (0, 7): ("FDEDEC", T.RGB_RED, True),
        },
        font_size=8.2,
    )

    T.add_section_heading(doc, "5.2 Multicollinearity VIF Audit, L1 vs L2 Geometry & L.I.N.E. Diagnostics")
    T.add_body_para(
        doc,
        "Inspecting all 9 predictors reveals severe multicollinearity on avg_monthly_spend (VIF = 1 / (1 - R²_j) = 15.19 > 10 critical threshold), inflating coefficient standard errors sqrt(15.19) = 3.90× and forcing OLS to split collinear twin weight unpredictably (+12.39 on prev_quarter_spend_clean vs +2,146.95 on avg_monthly_spend). Why did including avg_monthly_spend improve R² from 0.9380 to 0.9809? Because avg_monthly_spend preserved continuous upper-tail spend velocity beyond the $13,899 P99 ceiling!",
    )
    T.add_body_para(
        doc,
        "Wrapping penalized regression inside StandardScaler solves both collinearity and tail prediction simultaneously. Whereas L2 Ridge's smooth circular budget constraint shrinks weights harmoniously without hitting exact zero, L1 Lasso's diamond vertices strike directly along coordinate axes—crushing redundant prev_quarter_spend_clean (+12.39 → +7.74) and strictly zeroing out non-contributing tenure_months, age, and credit_utilization_pct at α=11.94 while retaining avg_monthly_spend (+2,148.10). Holdout L.I.N.E. verification confirms clean zero-mean residual symmetry (mean -$3.66, skew -0.017, Hi/Lo SD ratio 0.90×, 67.5% inside ±1 RMSE and 95.5% inside ±2 RMSE).",
    )
    T.add_figure(doc, f"{C5}/mod5_model_leaderboard.png", "Figure 5.1: Regression Leaderboard & 72% RMSE Collapse ($1,578 → $447) across Module 5 models.")
    T.add_figure(doc, f"{C5}/mod5_mape_vs_wape.png", "Figure 5.2: Low-spend MAPE distortion vs. Dollar-Weighted WAPE (7.31%) & 0.07% aggregate pool cancellation.")
    T.add_figure(doc, f"{C5}/mod5_vif_and_weights.png", "Figure 5.3: 9-Feature VIF Audit (avg_monthly_spend=15.19) & LassoCV (α=11.94) automatic zeroing of clutter.")
    T.add_figure(doc, f"{C5}/mod5_line_diagnostics.png", "Figure 5.4: Four-Panel L.I.N.E. residual audit passing SR 11-7 homoscedasticity and normality standards.")

    # =========================================================================
    # CHAPTER 6
    # =========================================================================
    T.add_chapter_banner(
        doc,
        "CHAPTER 6  •  HOURS 11–14  •  06_Default_Risk_Classification.ipynb",
        "CRO Mandate: Default Risk Classification, Cost Tuning & SR 11-7",
        "Translating Sigmoid probabilities, Tree pruning, and Brier/Prior-Odds calibration into 53% risk savings.",
        bg_hex=T.NAVY_DARK_HEX,
    )
    T.add_section_heading(doc, "6.1 Logistic Regression, Odds Ratios & Asymmetric Threshold Economics")
    T.add_body_para(
        doc,
        "Binary classification predicts discrete Good (1, 69.2%) vs Bad Default (0, 30.8%) across a stratified 75/25 split (n=250 test accounts: 173 Good, 77 Bad). Logistic Regression maps linear log-odds z = β₀ + βᵀX strictly inside (0, 1) via the Sigmoid σ(z) = 1 / (1 + e⁻ᶻ), where exponentiated standardized coefficients exp(βⱼ) express exact Odds Ratios (CreditHistory_A34 boosts odds 2.89×, whereas +1 SD credit_utilization_pct cuts survival odds to 0.35× and late_payments_12m to 0.62×).",
    )
    T.add_body_para(
        doc,
        "At Scikit-Learn's blind 0.50 cutoff, Logistic Regression advertises 82.0% Test Accuracy (51 TN, 26 FP, 19 FN, 154 TP)—yet approving 26 defaults costs 26×$5,000 + 19×$150 = $132,850! Raising the P(Good) cutoff to 0.80 drops raw accuracy slightly to 75.6%, but lifts Bad Recall from 66.2% (51/77) to 85.7% (66/77), slashes false approvals from 26 down to 11, and cuts expected holdout loss by 53.0% down to $62,500—saving $70,350 across 250 applicants ($281,400 per 1,000 decisions, equal to $15.21M in protected interchange spend!). Theoretical Bayes cost-matrix equilibrium triggers positive approval strictly above P(Bad) <= $150/($5,000+$150) = 2.91% (i.e., P(Good) >= 97.09% under base-rate priors).",
    )
    T.add_styled_table(
        doc,
        ["Classifier (n=250 Test)", "Train Acc", "Test Acc", "Overfit Gap", "Bad Recall @ Cut", "ROC-AUC", "Brier Score", "FP (0.50)"],
        [
            ["1. Logistic Regression (Scaled) ★", "83.1%", "82.0%", "1.1 pts", "66.2% → 85.7% (@0.80)", "0.8478 ★", "0.1367 ★", "26 (-$130K)"],
            ["2. Unpruned Decision Tree (d=15, 129 lvs)", "100.0%", "68.8%", "31.2 pts ⚠", "58.4%", "0.6593", "0.3120", "32 (-$160K)"],
            ["3. Tuned Decision Tree (d=4, 12 lvs)", "83.9%", "76.0%", "7.9 pts", "61.0%", "0.7859", "0.1741", "30 (-$150K)"],
            ["4. Random Forest (200 trees, d=6)", "84.4%", "82.0%", "2.4 pts", "64.9% → 80.5% (@0.80)", "0.8180", "0.1476", "27 (-$135K)"],
        ],
        col_widths=[1.88, 0.68, 0.68, 0.78, 1.25, 0.68, 0.68, 0.71],
        highlights={
            (0, 0): ("ECFDF5", T.RGB_TEAL, True),
            (0, 5): ("ECFDF5", T.RGB_TEAL, True),
            (0, 6): ("ECFDF5", T.RGB_TEAL, True),
            (1, 2): ("FDEDEC", T.RGB_RED, True),
            (1, 3): ("FDEDEC", T.RGB_RED, True),
        },
        font_size=8.0,
    )

    T.add_section_heading(doc, "6.2 Tree Overfitting Shock, PR-AUC, ECOA Notices & Prior-Odds Calibration")
    T.add_body_para(
        doc,
        "Unconstrained Decision Trees memorize training noise across depth=15 and 129 terminal leaves (100.0% Train → 68.8% Test, ROC-AUC = 0.6593). Applying 5-fold GridSearchCV (`criterion='entropy', max_depth=4, min_samples_leaf=20`) trims leaves to 12 and rescues Test AUC +0.1266 to 0.7859. Averaging 200 decorrelated bootstrap trees in Random Forest (depth=6) ties Logistic Regression on 82.0% Test Accuracy (PR-AUC = 0.9064), yet Logistic Regression remains Primary Production Champion thanks to #1 ROC-AUC (0.8478), #1 PR-AUC (0.9123), lowest probability calibration error (Brier = 0.1367), and instant Reg B / ECOA adverse-action log-odds traceability (e.g., applicant index 769 at P(Good)=0.0149 driven by 4 late payments `-2.03` and 83.3% util `-1.87`). Before shipping a 69.2/30.8 sample model into a prime 95/5 or 96.8/3.2 portfolio, apply Bayesian prior-odds intercept adjustment Δ = ln([p_prod/(1-p_prod)] / [0.692/0.308]) (+2.1350 for 95/5 shifting median P(Good) 0.8297 → 0.9763 without changing ROC-AUC).",
    )
    T.add_figure(doc, f"{C6}/mod6_sigmoid_and_pnl.png", "Figure 6.1: Three-Lane Underwriting Sigmoid (Left) & 53.0% Expected Loss Drop from p=0.50 → 0.80 (Right).")
    T.add_figure(doc, f"{C6}/mod6_confusion_matrices.png", "Figure 6.2: Confusion Matrices ($132,850 at 26 FP vs $62,500 at 11 FP across 250 test accounts).")
    T.add_figure(doc, f"{C6}/mod6_overfitting_shock.png", "Figure 6.3: Overfitting Diagnosis (-31.2 pt Unpruned Tree collapse) & GridSearchCV / Random Forest cure.")
    T.add_figure(doc, f"{C6}/mod6_prior_recalibration.png", "Figure 6.4: Bayesian Prior-Odds Shift (69.2/30.8 → 95/5) & Model Brier Calibration Audit (LogReg=0.1367).")

    # =========================================================================
    # CHAPTER 7
    # =========================================================================
    T.add_chapter_banner(
        doc,
        "CHAPTER 7  •  HOURS 15–16  •  07_Cardholder_Segmentation.ipynb",
        "CMO Mandate: Unsupervised Clustering, Personas & Phase 6 MLOps",
        "Recovering four behavioral cardholder personas label-free at ARI=0.9946 and guarding live models via PSI.",
        bg_hex=T.NAVY_DARK_HEX,
    )
    T.add_section_heading(doc, "7.1 StandardScaler Equalization, Multi-Metric K=4 Selection & Ward Verification")
    T.add_body_para(
        doc,
        "In unsupervised learning, zero target labels (`GoodBad`, `next_quarter_spend`, `true_persona`) enter `.fit(X_scaled)`. Clustering spans five standardized behavioral axes: `annual_income_k`, `credit_limit`, `credit_utilization_pct`, `prev_quarter_spend_clean`, and `cross_border_pct`. Passing unscaled dollars creates a 57,938× variance explosion (`prev_qtr_spend` variance 9,246,468 vs. `cross_border_pct` 159.6), collapsing post-hoc segment recovery ARI from 0.9946 down to 0.5404!",
    )
    T.add_body_para(
        doc,
        "Evaluating k=2..8 across `KMeans(n_init=25, random_state=42)` triangulates K=4 through three independent metrics: Elbow WCSS drops decisively -65.0% from 1,718.4 (K=2) to 602.1 (K=4, before tapering -17.6% at K=5); Calinski-Harabasz peaks strictly at K=4 (`2,424.8`); and Silhouette holds robust cohesion at `0.5672` (rejecting K=2's deceptive `0.6398` peak because K=2 mashes High-Util Revolvers and Dormants together). Bottom-up Hierarchical Ward Linkage independently confirms 4 branches (`ARI = 0.9909` vs K-Means, `0.9854` vs latent personas), while 2D PCA retains `92.08%` cumulative variance (`PC1=73.31%`, `PC2=18.77%`).",
    )
    T.add_styled_table(
        doc,
        ["Discovered Persona (K=4, Zero Labels)", "Accts", "Avg Inc", "Avg Spend", "Util (%)", "Post-Hoc Def*", "Pool ($M)", "Approved CMO Strategy + CRO Firewall"],
        [
            ["Affluent Global Travelers", "218", "$148.6K", "$8,532", "19.4%", "7.34% ★", "$1.86M (49.6%)", "Infinite concierge, FX-waived lounge perks & limit lift"],
            ["Everyday Prime Transactors", "329", "$78.0K", "$3,473", "30.2%", "23.40%", "$1.14M (30.5%)", "Dining/grocery cashback boosters & Signature upgrades"],
            ["High-Utilization Revolvers", "258", "$52.3K", "$2,592", "78.0% ⚠", "74.42% ⚠", "$0.67M (17.9%)", "PROMO FIREWALL: Block promos; route to Mod 6 caps & payment plans"],
            ["Dormant / Low-Engagement", "195", "$67.6K", "$387", "6.1%", "11.79%", "$0.08M (2.0%)", "Zero-fee mobile wallet tokenization & 90-day wake-up offer"],
        ],
        col_widths=[1.48, 0.45, 0.65, 0.68, 0.62, 0.78, 0.90, 1.58],
        highlights={
            (0, 5): ("ECFDF5", T.RGB_TEAL, True),
            (2, 4): ("FDEDEC", T.RGB_RED, True),
            (2, 5): ("FDEDEC", T.RGB_RED, True),
            (2, 7): ("FDEDEC", T.RGB_RED, True),
        },
        font_size=7.9,
    )

    T.add_section_heading(doc, "7.2 Production Phase 6 MLOps: PSI Drift Gates & Champion–Challenger Holdouts")
    T.add_body_para(
        doc,
        "Reattaching GoodBad strictly after fitting reveals that just 25.8% of cards (High-Utilization Revolvers, n=258) concentrate 62.3% of all defaults (192/308), demanding a strict CRO promotional firewall while 218 Affluent VIPs generate nearly half of capped spending ($1.86M). In production, never identify clusters by volatile integer IDs (0..3) — bind action rules dynamically via centroid feature statistics. Finally, monitor feature distribution shift monthly via Population Stability Index PSI = Σ(A% - E%)·ln(A%/E%): NB07 confirms Month 1 Green stability (`0.0072 < 0.10`), whereas Month 6 macro utilization stress hits `1.7190` (`>= 0.25 Red Retrain Trigger`). Simultaneously isolate true causal offer ROI across randomized 90/10 Champion–Challenger holdouts (`920 Treated / 80 Control`).",
    )
    T.add_figure(doc, f"{C7}/mod7_unscaled_explosion_trap.png", "Figure 7.1: StandardScaler prevents 57,938× spend variance from collapsing ARI to 0.5404 (rescuing 0.9946).")
    T.add_figure(doc, f"{C7}/mod7_elbow_and_silhouette.png", "Figure 7.2: Multi-Metric Selection — WCSS knee (602.1), Silhouette (0.5672), and Calinski-Harabasz peak (2,424.8) lock K=4.")
    T.add_figure(doc, f"{C7}/mod7_pca_and_ward_dendrogram.png", "Figure 7.3: PCA 2D Projection (92.08% Variance) & Ward Hierarchical Dendrogram confirming K=4 (ARI=0.9909).")
    T.add_figure(doc, f"{CM}/mslide14_img4.png", "Figure 7.4: Canonical K=4 Persona Scorecard & Spend-Pool Strategic Bubble Matrix (seed=42).")
    T.add_figure(doc, f"{C7}/mod7_psi_and_ab_mlops.png", "Figure 7.5: NB07 Production MLOps — Live PSI Drift Monitor (0.0072 Green → 1.7190 RED) & 90/10 Holdouts.")

    T.add_section_heading(doc, "7.3 Cross-Module Method & Metric Selection Contract (Chosen vs. Rejected Alternatives)")
    T.add_body_para(
        doc,
        "Across all 16 hours and 7 modules, enterprise analytics mastery rests not merely on coding algorithms correctly, but on proving quantitatively why every chosen estimator, validation protocol, and governance threshold defeats naive alternatives under audit.",
    )
    T.add_styled_table(
        doc,
        ["Module & Mandate", "Selected Program Standard", "Rejected Alternative", "Why Alternative Fails on Reconciled Apex Data (seed=42)"],
        [
            [
                "Ch 0–1 • Economics & CRISP-DM",
                "33.3x Cost Matrix ($5,000 FP vs $150 FN) + Left Join (1,000)",
                "Unweighted 30.80% Portfolio Rate / Inner Join (996)",
                "One $5K Bad charge-off wipes out $270,270 of spend; inner join erases 4 dormant accounts; blanket policy ignores Platinum 41.57% default risk.",
            ],
            [
                "Ch 2 • Python & Pandas",
                "NumPy Vectorized Ops + .isna().sum() + Boxplot Pair",
                "Python Row Loops / .count() Assumptions / Mean Bars",
                "Row loops crawl at scale; .count() hides 9 NaNs silently; bar charts hide +2.515 spend skew and extreme upper outliers (Q08).",
            ],
            [
                "Ch 3 • Descriptive Stats",
                "Median ($2,963.57) + IQR ($3,190 -> $3,083) + VIF Check",
                "Mean ($3,850.91) Alone / Range / Correlation as Cause",
                "Ten outliers spike Range +120% while IQR moves +3.5%; r=-0.559 shows association only; twin spend (r=+0.999) triggers VIF=15.19.",
            ],
            [
                "Ch 4 • Diagnostic EDA & Prep",
                "Split-First + Median 26.83% + Tier-Aware P99 ($13,899) + OHE",
                "Full-Set Fit Leakage / Global IQR ($7,763) / Ordinal A30–A34",
                "Global IQR mislabels 73.8% of Infinite VIPs; ordinal integer codes fabricate spacing; fitting pre-split leaks holdout statistics.",
            ],
            [
                "Ch 5 • CFO Regression",
                "LassoCV (α=11.94, R²=0.9811, $447) + Adj R² + WAPE (7.31%)",
                "Simple OLS ($1,578) / Collinear OLS (VIF=15.19) / MAPE",
                "Raw R² grows on noise (vs Adj R² 0.9802); MAPE crashes to infinity on $0 cards (10.76% vs 7.31% WAPE); only L1 zeroes noisy clutter.",
            ],
            [
                "Ch 6 • CRO Classification",
                "LogReg (0.8478 AUC) + p>=0.80 Cutoff (-53.0% Loss) + ECOA",
                "Blind 0.50 Accuracy ($132.8K) / Depth-15 Tree (100%->68.8%)",
                "0.80 cutoff lowers Accuracy (82.0%->75.6%) yet cuts expected loss $132,850->$62,500 (+25 pp Bad Recall) with native beta_j * z_j ECOA clarity.",
            ],
            [
                "Ch 7 • CMO Clustering & MLOps",
                "StandardScaler + K=4 (Sil=0.5672, CH=2,424.8, ARI=0.9946) + PSI",
                "Unscaled K-Means (ARI 0.5404) / Argmax Sil K=2 / Pre-Post ROI",
                "K=2 maxes Silhouette (0.6398) only by merging 74.4% Revolvers with 11.8% Dormants; monthly PSI (0.0072->1.7190) + 10% holdouts protect causal lift.",
            ],
        ],
        col_widths=[1.35, 1.85, 1.75, 2.19],
    )
    T.add_callout_box(
        doc,
        "CANONICAL CROSS-MODULE SYNTHESIS RULE",
        "Whenever defending any technical decision to Finance, Credit Risk, Marketing, or Federal Reserve SR 11-7 reviewers, lead with both the reconciled winner metric and the quantified failure mode of the rejected alternative.",
        style="gold",
    )

    out_cb = f"{REPO}/00_Masters_And_Onboarding/Master_Coursebook_Ch0_Ch7_Unified.docx"
    doc.save(out_cb)
    print(f"Saved deep Master Coursebook -> {out_cb}")


def build_phase3_textbook():
    doc = Document()
    T.set_page_margins(doc, top=0.60, bottom=0.60, left=0.65, right=0.65)
    T.set_header_footer(
        doc,
        "NOVAPAY × APEX NATIONAL BANK  |  Phase 3 Textbook — Descriptive Statistics & Telemetry",
        "Chapter 3: Descriptive Statistics & Multivariate Relationships (seed=42 Verified)",
    )

    T.add_chapter_banner(
        doc,
        "PHASE 3 TEXTBOOK  •  MODULE 3 (HOUR 6)  •  03_Descriptive_Stats_Portfolio.ipynb",
        "Chapter 3: Descriptive Statistics, Skewness & Correlation Bounds",
        "Quantifying center, spread resistance, distribution asymmetry, and collinearity across Apex National Bank.",
        bg_hex=T.NAVY_HEX,
    )

    T.add_body_para(
        doc,
        "When analytics practitioners move from raw data visual inspection in Module 2 into formal statistical summarization in Module 3, every descriptive metric answers one operational banking mandate: translating 1,000 noisy cardholder accounts into rigorous, reproducible proofs prior to pipeline transformation and predictive modeling. Across 03_Descriptive_Stats_Portfolio.ipynb (load_novapay_apex_data(seed=42)), this textbook establishes the exact algebraic foundations, Python implementations, and executive reporting rules governing Central Tendency, Dispersion, Distribution Shape, and Bivariate Association.",
    )

    T.add_section_heading(doc, "3.1 Central Tendency: Mean vs. Median vs. Mode (The $887 Skew Wedge)")
    T.add_body_para(
        doc,
        "Every summary distribution sits around three distinct notions of center. The sample arithmetic Mean x̄ = (1/n) Σ xᵢ weights every dollar proportionally across N accounts. Because n · x̄ identically equals total portfolio dollar volume Σ xᵢ, ONLY the arithmetic Mean accurately scales up to reconcile Finance ledgers ($3,850.91 × 1,000 = $3,850,911.53 gross trailing spend and $71,241.86 interchange fee pool at 1.85%).",
    )
    T.add_body_para(
        doc,
        "By contrast, the Median (50th percentile Q2) depends purely on sorted rank position (n+1)/2—the exact midpoint between accounts #500 and #501. Across Apex's full portfolio, Median quarterly spend equals $2,963.57, sitting $887.34 (-23.0%) below the Mean! Because 10 extreme spending anomalies ($19,500 to $30,335.30, led by Classic APEX-10642) pull the center of mass strongly right, quoting Mean alone creates catastrophic marketing threshold failures. Setting a Classic retention bonus trigger at Classic's $1,563.82 Mean fails immediately because more than half of Classic users spend below the $655.56 Median (+138% skew gap!).",
    )
    T.add_styled_table(
        doc,
        ["NovaPay Card Tier", "Count (n)", "Mean Spend ($)", "Median Spend ($)", "Mean–Median Gap", "Pearson Skewness"],
        [
            ["NovaPay Classic", "278", "$1,563.82", "$655.56", "+138.5%", "+8.482 (Extreme Right)"],
            ["NovaPay Platinum", "332", "$2,893.51", "$2,750.33", "+5.2%", "+5.983 (Heavy Tail)"],
            ["NovaPay Signature", "230", "$4,735.38", "$3,519.65", "+34.5%", "+3.140 (Moderate Right)"],
            ["NovaPay Infinite", "160", "$8,539.91", "$8,542.94", "-0.03%", "+0.296 (Near Symmetric)"],
            ["PORTFOLIO TOTAL", "1,000", "$3,850.91", "$2,963.57", "+29.9%", "+2.515 (Positive Right)"],
        ],
        col_widths=[1.45, 0.72, 1.05, 1.12, 1.12, 1.68],
        highlights={
            (0, 4): ("FDEDEC", T.RGB_RED, True),
            (0, 5): ("FDEDEC", T.RGB_RED, True),
            (3, 4): ("ECFDF5", T.RGB_TEAL, True),
            (3, 5): ("ECFDF5", T.RGB_TEAL, True),
        },
        font_size=8.6,
    )
    T.add_figure(doc, f"{C3}/mod3_tier_mean_vs_median.png", "Figure 3.1: Disaggregated tier Mean vs Median gap — skewness collapses cleanly from Classic (+8.48) to Infinite (+0.30).")
    T.add_callout_box(
        doc,
        "BANKING REPORTING STANDARD  •  DUAL CENTRAL METRICS",
        "Never publish an arithmetic Mean without placing the Median directly beside it. Whenever |(Mean - Median)/Median| exceeds 15%, right-skewed VIP volume or uncleaned extreme anomalies are pulling the average upward away from typical cardholder behavior.",
        style="navy",
    )

    T.add_section_heading(doc, "3.2 Dispersion, Bessel Correction (ddof=1) & Outlier Resistance (Exam Q15)")
    T.add_body_para(
        doc,
        "Measuring spread tells risk teams how violently accounts diverge from portfolio averages. Sample variance s² = Σ(xᵢ - x̄)² / (n - 1) and Sample Standard Deviation s = sqrt(s²) apply Bessel's correction (n - 1 degrees of freedom, `ddof=1`) because computing deviations around an estimated sample mean consumes one degree of freedom. Beware a silent engineering discrepancy: Pandas `.std()` defaults to `ddof=1` (matching Excel STDEV.S and unbiased banking stats), whereas NumPy `np.std()` defaults to `ddof=0` (population N denominator)! Always specify `ddof=1` in NumPy when reconciling risk limits.",
    )
    T.add_body_para(
        doc,
        "To test metric fragility under dirty feeds (Certification Competency Q15), Apex analysts compare full portfolio spread (`N=1,000`, containing all 10 spend outliers up to $30,335) against the clean core portfolio (`N=990`, excluding spend >$18,000). Notice the devastating ordering of metric sensitivity below: Range explodes +120.0%, Variance surges +51.6%, Standard Deviation jumps +23.1%, while Interquartile Range (IQR = Q3 - Q1, measuring solely the middle 50% span between ranks 250 and 750) shifts by a negligible +3.5%!",
    )
    T.add_styled_table(
        doc,
        ["Spread Metric", "Core Portfolio (n=990 <$18K)", "Full Portfolio (n=1,000)", "Outlier Jump (%)", "Robustness Verdict"],
        [
            ["Range (Max − Min)", "$13,754.27", "$30,255.30", "+120.0% ⚠", "Brittle — governed purely by 2 extreme values"],
            ["Sample SD (ddof=1)", "$2,879.05", "$3,545.12", "+23.1%", "Sensitive — squared deviations amplify tail spikes"],
            ["IQR (Q3 − Q1)", "$2,237.39", "$2,315.75", "+3.5% ★", "Highly Resistant — immune to top/bottom 25% tails"],
        ],
        col_widths=[1.35, 1.55, 1.45, 1.05, 1.74],
        highlights={
            (0, 3): ("FDEDEC", T.RGB_RED, True),
            (2, 3): ("ECFDF5", T.RGB_TEAL, True),
            (2, 4): ("ECFDF5", T.RGB_TEAL, True),
        },
        font_size=8.6,
    )
    T.add_figure(doc, f"{C3}/mod3_range_vs_iqr_resistance.png", "Figure 3.2: Empirical dispersion stress test proving Range (+120%) breaks under outliers while IQR (+3.5%) stays stable.")

    T.add_section_heading(doc, "3.3 Dimensionless Volatility: Coefficient of Variation (CV%)")
    T.add_body_para(
        doc,
        "Can you ask whether Apex Credit Limits (SD = $8,882.70) fluctuate more than Credit Utilization (SD = 27.50%)? Comparing raw standard deviations across incompatible units (dollars vs percentage points) is mathematically meaningless. Computing the scale-free Coefficient of Variation CV% = (SD / Mean) × 100 normalizes volatility relative to scale: Credit Limit CV% sits at 68.2% ($8,883 / $13,023), whereas Utilization CV% hits 77.4% (27.50% / 35.53%)—proving relative utilization behavior spreads slightly wider! Across plastic tiers, relative spend volatility explodes among NovaPay Classic (CV% = 152.6%) yet stabilizes tightly in NovaPay Infinite (CV% = 15.4%).",
    )
    T.add_figure(doc, f"{C3}/mod3_cv_and_bounds.png", "Figure 3.3: Coefficient of Variation across tiers (Left) & Pearson Cauchy–Schwarz correlation bounds [-1, +1] (Right).")

    T.add_section_heading(doc, "3.4 Distribution Shape: Skewness (+2.515), Kurtosis & Exam Rule Q16")
    T.add_body_para(
        doc,
        "Distribution shape governs parametric model assumptions and threshold stability. Fisher-Pearson third-moment skewness evaluates standardized cubed deviations `(1/n) Σ ((xᵢ - x̄)/s)³`: right/positive tails yield positive skewness pulling Mean > Median (Q16 Exam Rule: `prev_quarter_spend = +2.515`, `transactions_df amount = +3.617`), left/negative tails yield negative skewness pulling Mean < Median (e.g., on-time bill payment rates clustering near 95%–100%), and balanced symmetric clouds sit near zero (`NovaPay Infinite spend = +0.296`). Excess Kurtosis measures fourth-moment tail thickness above the Gaussian baseline of 0 (leptokurtic > 0 warns Treasury that extreme tail events occur far more often than Normal confidence intervals assume).",
    )
    T.add_figure(doc, f"{C3}/mod3_three_shapes_skewness.png", "Figure 3.4: Visual taxonomy of Left Skew (Mean < Median), Near-Symmetric Infinite VIPs, and Right Skew (Mean > Median).")

    T.add_section_heading(doc, "3.5 Bivariate Correlation, Spearman Rank, Anscombe's Quartet & VIF=15.19 Bridge")
    T.add_body_para(
        doc,
        "Measuring joint co-movement transitions from raw unit-dependent Covariance Cov(X,Y) = Σ(xᵢ - x̄)(yᵢ - ȳ)/(n - 1) to dimensionless Pearson correlation r = Cov(X,Y)/(s_X · s_Y). Guaranteed by the Cauchy–Schwarz inequality |Cov(X,Y)| <= s_X · s_Y, Pearson r NEVER leaves [-1.0, +1.0] (Exam Q17). Crucially, remember that magnitude |r| dictates strength while sign denotes direction: Credit Utilization vs. GoodBad records r = -0.559—far stronger than +0.440—establishing Utilization as Apex's premier single-variable default warning signal.",
    )
    T.add_body_para(
        doc,
        "Three critical analytical lessons complete Chapter 3 before Module 4 Feature Preparation: (1) Extreme Leverage & Spearman Immunity: 10 spend outliers drag PrevSpend-vs-NextSpend Pearson r down from +0.972 (core) to +0.766, whereas rank-based Spearman rho stays rock-solid at +0.971; (2) Always Plot Anscombe's Quartet: identical means, variances, and Pearson r = +0.816 mask completely different linear, parabolic, and single-outlier realities; and (3) Severe Collinearity Hazard: across core accounts, avg_monthly_spend ≈ prev_quarter_spend / 3 reaches r = +0.9990—exploding Variance Inflation Factor VIF = 15.19 inside Module 5 OLS unless corrected via clean feature pruning or L1 Lasso regularization (α=11.94, R² = 0.9811, RMSE = $447)!",
    )
    T.add_figure(doc, f"{C3}/mod3_util_and_collinearity.png", "Figure 3.5: Apex's #1 default risk correlate (Util r = -0.559, Left) paired with r = +0.999 spend collinearity (Right).")
    T.add_figure(doc, f"{C3}/mod3_pearson_vs_spearman.png", "Figure 3.6: Outlier leverage crushes Pearson r (+0.972 → +0.766) while Spearman rank holds steady at +0.971.")
    T.add_callout_box(
        doc,
        "FORMAL THREE-HAZARD MANIFEST HANDED TO MODULE 4 & 5",
        "1. Right-Tail Outlier Hazard: 10 extreme spenders (+2.515 skew, +120% Range jump) → Resolved via Tier-Aware P99 Winsorization ($13,899.10) + flag.\n2. Missing Bureau Utilization Hazard: 9 NaNs (0.9%) sitting inside our top r=-0.559 predictor → Resolved via Train-Only Median Imputation (26.83%).\n3. Collinear Twin Hazard: prev_quarter_spend & avg_monthly_spend correlate at r = +0.999 (VIF=15.19) → Resolved via Clean OLS (R²=0.9380) & LassoCV (R²=0.9811).",
        style="teal",
    )

    T.add_section_heading(doc, "3.6 Module 3 Method & Metric Selection Contract (Chosen vs. Rejected Alternatives)")
    T.add_body_para(
        doc,
        "Statistical discipline in banking requires defending both the selected estimator and why obvious alternatives break under skewed, collinear, or zero-inflated cardholder distributions.",
    )
    T.add_styled_table(
        doc,
        ["Analytical Decision", "Selected Method / Metric", "Rejected Alternative", "Why Alternative Fails on Apex Data (seed=42)"],
        [
            [
                "Central Tendency (Customer Spend)",
                "Median ($2,963.57) + Mean ($3,850.91) paired",
                "Arithmetic Mean ($3,850.91) alone",
                "Skewness +2.515 pulls Mean +30.0% ($887) above Median; P50 sits inside Gold ($2,980), mis-targeting mass campaigns.",
            ],
            [
                "Dispersion & Outlier Tracking",
                "IQR ($3,190 -> $3,083, +3.5%) + P99 flag",
                "Range / Max-Min or Mean +/- 3 SD",
                "Extreme +30K anomalies inflate Range +120% and SD +46.4%, distorting Gaussian bounds under +3.617 txn skew (kurtosis 11.6).",
            ],
            [
                "Correlation vs. Causality",
                "Pearson r inside [-1, +1] + Multivariate Models",
                "Bivariate r = -0.559 treated as causal lever",
                "Strong association between utilization and repayment never proves direct causation until Mod 5/6 controls and holdouts verify lift.",
            ],
            [
                "Collinear Predictor Pairs",
                "Clean 6f OLS (R²=0.9380) + LassoCV (α=11.94)",
                "Keeping avg_monthly_spend (r=+0.999) in OLS",
                "VIF spikes to 15.19 and splits slopes arbitrarily (+12.39 vs +2,146.95), wrecking p-value stability until L1 Lasso regularizes.",
            ],
        ],
        col_widths=[1.35, 1.85, 1.85, 2.09],
    )
    T.add_callout_box(
        doc,
        "CHAPTER 3 EXAM & HANDOFF TAKEAWAY",
        "Whenever distributions carry heavy right tails (+2.515 skew) or collinear twins (r=+0.999), never default to unguarded Means, Range, or unregularized OLS weights—report robust rank metrics alongside mean dollars and hand explicit hazard flags downstream to Module 4.",
        style="navy",
    )

    out_p3 = f"{REPO}/03_Mod3_Descriptive_Stats_Portfolio/Phase3_Ch3_NovaPay_Apex_Textbook_v2.docx"
    doc.save(out_p3)
    print(f"Saved deep Phase 3 Textbook -> {out_p3}")


if __name__ == "__main__":
    build_coursebook()
    build_phase3_textbook()
