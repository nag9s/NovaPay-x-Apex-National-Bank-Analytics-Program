import os
from docx import Document
from docx.shared import Inches
import docx_theme as T

M_IMGS = "/home/antigravity/work/extracted_master_imgs"
OUT_PATH = "/home/antigravity/work/docx_out/Master_Coursebook_Ch0_Ch7_Unified.docx"


def build():
    doc = Document()
    T.set_page_margins(doc, top=0.60, bottom=0.60, left=0.65, right=0.65)
    T.set_header_footer(
        doc,
        "VISA × APEX NATIONAL BANK  |  Applied Data Analytics Coursebook (Chapters 0–7)",
        "Visa × Apex National Bank — Field Reference Manual (seed=42 Verified)",
    )

    # Cover Banner
    T.add_chapter_banner(
        doc,
        "ENTERPRISE ANALYTICS COURSEBOOK  •  16-HOUR EDITION (CHAPTERS 0–7)",
        "Applied Data Analytics & Predictive Modeling for Card Issuing",
        "One live issuing portfolio (Visa × Apex National Bank) across all seven hands-on notebooks.",
        bg_hex=T.NAVY_HEX,
    )

    # Concise Program Snapshot Table
    T.add_styled_table(
        doc,
        ["Program Component", "Operational Detail"],
        [
            ["Course Scope", "7 Modules / 16 Hours across Chapters 0–7 (CRISP-DM end-to-end)"],
            ["Shared Portfolio Dataset", "load_visa_apex_data(seed=42) — 1,000 accounts, 6,000 txns, 24 monthly snapshots"],
            ["Classroom Slide Decks", "Mod1_50Slides through Mod7_50Slides (Google Slides, 50 slides each w/ speaker cues)"],
            ["Facilitator & Assessment Kit", "Master_Instructor_Binder_Mod1_Mod7.docx  |  Mod7_Capstone_Brief_Rubric.docx  |  29Q_Certification_Bank.docx"],
        ],
        col_widths=[2.20, 4.94],
        font_size=9.2,
    )

    T.add_section_heading(doc, "0. Program Map & Key Numbers at a Glance", space_before=4, space_after=3)
    T.add_styled_table(
        doc,
        ["Ch", "Module & Time", "Notebook", "Key Numbers You Will Verify in Code (seed=42)"],
        [
            ["Ch 0–1", "Economics & CRISP-DM (1h)", "01_Intro", "1,000 accts | $3,850,911.53 spend | 1.85% fee vs $5K default ($270K) | Platinum 41.57% def"],
            ["Ch 2", "Python, NumPy & Pandas (4h)", "02_Python", "Pandas on NumPy  |  .size vs .size()  |  inner join drops 4 dormant accts (1,000 → 996)"],
            ["Ch 3", "Descriptive Stats (1h)", "03_Stats", "Mean $3,850.91 vs Median $2,963.57 (skew 2.515)  |  r = -0.559 (util)  |  r = 0.999 collinear"],
            ["Ch 4", "Diagnostic EDA & Prep (2h)", "04_EDA", "9 NaNs (0.9%, med 26.83%)  |  IQR $7,763 hurts VIPs vs P99 $13,899  |  A34 81.0% Good"],
            ["Ch 5", "Regression: CFO (2h)", "05_Reg", "Simple R²=0.7643 → Multi Clean R²=0.9452 ($761) → Lasso R²=0.9811 ($447 RMSE, VIF=14.17)"],
            ["Ch 6", "Classification: CRO (4h)", "06_Class", "LogReg AUC 0.8463 (p≥0.80 cuts loss 49% to $67,650)  |  DT 100%→70.8%  |  RF 82.0%"],
            ["Ch 7", "Clustering: CMO (2h)", "07_Seg", "K=4 Elbow 1,828→673  |  Sil=0.5794, ARI=0.9915  |  Ward ARI=0.9794  |  PSI >0.25 trigger"],
        ],
        col_widths=[0.60, 1.50, 0.85, 4.19],
        font_size=8.2,
    )

    # -------------------------------------------------------------------------
    # CHAPTERS 0 & 1
    # -------------------------------------------------------------------------
    T.add_section_heading(doc, "Chapters 0 & 1 — Four-Party Economics, CRISP-DM & Problem Framing (Hour 1)")
    T.add_body_para(
        doc,
        "Most analytics workshops stumble because they teach algorithms on toy datasets that nobody in banking recognizes. Here we anchor every model on one issuing portfolio: Apex National Bank on Visa's open-loop Four-Party rails. At an illustrative 1.85% interchange pool ($71,241.86 across $3.85M trailing spend), profit margins are slim. One $5,000 charge-off erases the interchange earned on roughly $270,270 of clean purchases—which explains immediately why underwriting accuracy and cost thresholds matter far more than chasing raw accuracy scores.",
    )
    T.add_styled_table(
        doc,
        ["Visa Card Tier", "Accounts", "Avg Qtr Spend", "Total Qtr Spend", "Avg Util (%)", "Default Rate (%)"],
        [
            ["Visa Classic", "278 (27.8%)", "$1,563.82", "$434,742.52", "40.31%", "40.29%"],
            ["Visa Platinum", "332 (33.2%)", "$2,893.51", "$960,645.44", "44.77%", "41.57% (Hotspot)"],
            ["Visa Signature", "230 (23.0%)", "$4,735.38", "$1,089,137.84", "27.41%", "20.43%"],
            ["Visa Infinite", "160 (16.0%)", "$8,539.91", "$1,366,385.73", "19.41%", "6.87% (Margin Engine)"],
            ["PORTFOLIO TOTAL", "1,000 (100%)", "$3,850.91", "$3,850,911.53", "35.48%", "30.80% (692 Good / 308 Bad)"],
        ],
        col_widths=[1.40, 1.10, 1.00, 1.25, 0.90, 1.49],
        highlights={
            (1, 4): ("FDEDEC", T.RGB_RED, True),
            (1, 5): ("FDEDEC", T.RGB_RED, True),
            (3, 3): ("ECFDF5", T.RGB_TEAL, True),
            (3, 5): ("ECFDF5", T.RGB_TEAL, True),
            (4, 0): ("EEF2FF", T.RGB_NAVY_DARK, True),
            (4, 3): ("EEF2FF", T.RGB_NAVY_DARK, True),
        },
        font_size=8.8,
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod1/m1_chart_asymmetric_pnl.png",
        "Figure 1.1: The asymmetric banking P&L reality — a single $5,000 False Positive approval offsets $270,270 of healthy volume.",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod1/m1_chart_tier_dual.png",
        "Figure 1.2: Spend concentration vs. default exposure across Apex's four Visa product tiers (Platinum is the risk hotspot; Infinite drives 35.5% of volume).",
    )
    T.add_callout_box(
        doc,
        "ARCHITECT'S FIELD RULE  •  PROBABILITY OVER CERTAINTY",
        "Dashboards report what already cleared yesterday; predictive models assign probabilities to what happens next quarter. Never pitch a single point forecast or risk score as a 100% guarantee—pair every number with expected-value bounds.",
        style="gold",
    )

    # -------------------------------------------------------------------------
    # CHAPTER 2
    # -------------------------------------------------------------------------
    T.add_section_heading(doc, "Chapter 2 — Python, NumPy, Pandas & Executive Charts (Hours 2–5)")
    T.add_body_para(
        doc,
        "Spreadsheets break down the moment you join 6,000 raw merchant transactions onto 1,000 cardholder profiles and 24 monthly snapshots. Pandas handles that relational glue cleanly because it runs directly on top of NumPy C-arrays—provided you avoid four classic syntax traps that trip up analysts during live reviews.",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod2/mod2_5lib_stack.png",
        "Figure 2.1: Core 5-library architecture powering Modules 2–7 (NumPy beneath Pandas, Matplotlib/Seaborn for visuals, Scikit-Learn for ML).",
    )
    T.add_styled_table(
        doc,
        ["Practical Focus", "Core Habit & Why It Matters in Production", "Apex Verification Example"],
        [
            ["What It Solves", "Reproducible 4-table ingestion without silent Excel copy-paste drift", "6,000 txns rolled up cleanly per customer_id"],
            ["Attributes vs. Methods", "arr.size and arr.shape have NO parentheses (calling arr.size() raises TypeError)", "12-mo spend array: shape (12,), size = 12"],
            ["reshape() vs. resize()", "reshape() returns a safe view leaving source intact; resize() mutates arrays in place", "spend_2025.reshape(4, 3) → 4 Qtrs × 3 Mos"],
            ["Join Hygiene", "pd.merge(..., how='left') preserves inactive cards; inner join silently deletes dormants", "1,000 cardholders preserved vs 996 inner-join drop"],
            ["Chart Selection", "Line (time series), Scatter (2 numeric vars), Boxplot (fastest outlier detector)", "Boxplot spots 10 extreme anomalies ($19.5k–$30.3k)"],
        ],
        col_widths=[1.45, 3.45, 2.24],
        font_size=8.8,
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod2/mod2_null_audit.png",
        "Figure 2.2: Bureau NaN audit (9 NaNs = 0.9% in credit_utilization_pct) & spend anomaly check (10 accounts past $19.5K).",
    )
    T.add_callout_box(
        doc,
        "WATCH OUT IN NOTEBOOK 02  •  WHY LEFT MERGE TURNS INT COUNTS INTO FLOATS",
        "Four dormant cardholders had zero Q1 transactions. When you left-join transaction counts onto cardholders_df, those four rows become NaN, forcing Pandas to upcast integer counts (5 → 5.0). Cast safely with .fillna(0).astype(int) after auditing nulls.",
        style="red",
    )

    # -------------------------------------------------------------------------
    # CHAPTER 3
    # -------------------------------------------------------------------------
    T.add_section_heading(doc, "Chapter 3 — Descriptive Statistics & Portfolio Shape (Hour 6)")
    T.add_body_para(
        doc,
        "Before fitting a single model, step back and read the portfolio's geometry. In card portfolios, averages lie quietly: trailing spend posts a Mean of $3,850.91 against a Median of $2,963.57 (skew = 2.515) simply because 10 high-dollar outliers inflate Range by +120% while IQR moves only +3.5%. Meanwhile, correlation surfaces both our strongest default signal (utilization vs. GoodBad r = −0.559) and an almost-exact collinearity hazard (prev_quarter_spend vs. avg_monthly_spend r = 0.999).",
    )
    T.add_figure(
        doc,
        f"{M_IMGS}/mslide05_img4.png",
        "Figure 3.1: Right-skewed spend distribution (Mean $3,851 vs. Median $2,964) alongside core Pearson correlations inside [-1, +1].",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod3/mod3_tier_mean_vs_median.png",
        "Figure 3.2: Tier-by-tier Mean vs. Median spend gap — why Classic looks skewed when global anomalies sit in the tail.",
    )
    T.add_callout_box(
        doc,
        "EXAM & REPORTING RULE  •  RANGE IS SPREAD, NOT CENTER",
        "Only Mean, Median, and Mode measure central tendency; Range (Max − Min), IQR, and Std Dev measure dispersion. On clean symmetric features Mean ≈ Median; on skewed spend volumes quote Median + IQR.",
        style="gold",
    )

    # -------------------------------------------------------------------------
    # CHAPTER 4
    # -------------------------------------------------------------------------
    T.add_section_heading(doc, "Chapter 4 — Diagnostic EDA, Imputation & Feature Engineering (Hours 7–8)")
    T.add_body_para(
        doc,
        "Here is where production rigor separates disciplined architects from notebook hobbyists. In bureau_snapshot_df (1,000 × 6), filling the 9 missing utilization rows (0.9%) with zero would falsely classify unknown borrowers as risk-free. Median imputation preserves all 1,000 IDs at an unchanged 26.83% median (27.39% SD). On spend outliers, a naive global 1.5 × IQR fence ($7,763) chops straight through legitimate Visa Infinite VIPs—whereas Tier-Aware 99th-percentile Winsorization ($13,899) paired with spend_outlier_flag tames the 10 true anomalies without hurting VIP revenue.",
    )
    T.add_figure(
        doc,
        f"{M_IMGS}/mslide06_img4.png",
        "Figure 4.1: Missingness audit (9 NaNs = 0.9%) confirming median imputation preserves the exact 26.83% portfolio center.",
    )
    T.add_figure(
        doc,
        f"{M_IMGS}/mslide07_img4.png",
        "Figure 4.2: Global IQR fence ($7,763) cutting VIP tiers vs. P99 Winsorization ($13,899) and CreditHistory A34 survivorship (81.0% Good, χ² = 38.53, Cramér's V = 0.196).",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod4/mod4_pipeline_leakage.png",
        "Figure 4.3: Leak-free Scikit-Learn Pipeline boundary — scalers and medians fit strictly on X_train before transforming holdout X_test.",
    )
    T.add_callout_box(
        doc,
        "SURPRISE IN BUREAU DATA  •  CHECK NUMBERS BEFORE INVENTING ORDINALS",
        "CreditHistory category A34 ('critical / other credits elsewhere') posts 81.0% Good vs. A30 at 44.1% Good (χ² = 38.53). External bureau labels reflect lender survivorship quirks—always One-Hot Encode (drop='first') instead of forcing fake 0..4 rank integers.",
        style="navy",
    )

    # -------------------------------------------------------------------------
    # CHAPTER 5
    # -------------------------------------------------------------------------
    T.add_section_heading(doc, "Chapter 5 — Regression: Forecasting Spend for the CFO (Hours 9–10)")
    T.add_body_para(
        doc,
        "Because every account's realized next_quarter_spend stays strictly positive (min = $570.39), MAPE works cleanly without zero-division blowups. Moving from 1-feature Simple OLS (R² = 0.7643, RMSE = $1,578) to Clean Multiple OLS (R² = 0.9452, Adj R² = 0.9423, RMSE = $761) slashes forecast error in half. Auditing multicollinearity flags avg_monthly_spend at VIF = 14.17 (>10), and fitting scaled Lasso (L1, α=25) delivers our top holdout model at R² = 0.9811, RMSE = $447, MAE = $358, and MAPE = 10.81% by zeroing redundant weights cleanly.",
    )
    T.add_styled_table(
        doc,
        ["Regression Model (80/20 Split, n=200)", "Holdout R²", "RMSE ($)", "MAPE (%)", "Architectural Verdict"],
        [
            ["1. Simple OLS (prev_quarter_spend only)", "0.7643", "$1,578", "24.18%", "misses income, tier & FX signals"],
            ["2. Clean Multiple OLS (VIF-audited)", "0.9452", "$761", "15.88%", "Adj R² 0.9423; strong transparent baseline"],
            ["3. Lasso (L1, α=25, StandardScaler) ★", "0.9811", "$447", "10.81%", "CHAMPION: MAE $358, Max Error $1,178; sparse weights"],
        ],
        col_widths=[2.45, 0.90, 0.90, 0.90, 1.99],
        highlights={
            (2, 0): ("ECFDF5", T.RGB_TEAL, True),
            (2, 1): ("ECFDF5", T.RGB_TEAL, True),
            (2, 2): ("ECFDF5", T.RGB_TEAL, True),
            (2, 3): ("ECFDF5", T.RGB_TEAL, True),
            (2, 4): ("ECFDF5", T.RGB_TEAL, True),
        },
        font_size=8.8,
    )
    T.add_figure(
        doc,
        f"{M_IMGS}/mslide09_img4.png",
        "Figure 5.1: Clean OLS holdout parity plot and regularization accuracy comparison on n=200 test accounts.",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod5/mod5_vif_and_weights.png",
        "Figure 5.2: VIF diagnostic catching avg_monthly_spend collinearity (VIF = 14.17) and Lasso L1 shrinking redundant betas to exact zero.",
    )
    T.add_callout_box(
        doc,
        "DORMANT PORTFOLIOS  •  SWITCH FROM MAPE TO WAPE IF ZEROES EXIST",
        "Whenever real accounts include $0 spend quarters, MAPE divides by zero and explodes to infinity. Report volume-weighted WAPE (Σ|y − ŷ| / Σy) alongside RMSE and MAE in production treasury packs.",
        style="gold",
    )

    # -------------------------------------------------------------------------
    # CHAPTER 6
    # -------------------------------------------------------------------------
    T.add_section_heading(doc, "Chapter 6 — Classification: Default Risk & SR 11-7 Governance (Hours 11–14)")
    T.add_body_para(
        doc,
        "Now we predict binary GoodBad (1 = Good, 0 = Bad/Default) on a stratified 75/25 holdout (n=250). Never stop at default 50% accuracy: an unpruned depth-15 tree memorizes training quirks (100.0% Train → 70.8% Test, AUC 0.6773). Pruning with GridSearchCV (max_depth=4) restores AUC to 0.7908, and a 200-tree Random Forest pushes top Test Accuracy to 82.0% (AUC 0.8161). Yet Logistic Regression posts top ROC-AUC (0.8463, Test Acc 81.2%)—and moving its approval cutoff from p ≥ 0.50 to p ≥ 0.80 lifts Bad Recall from 66.2% to 84.4%, slashing expected holdout credit loss by 49% ($133,150 → $67,650).",
    )
    T.add_styled_table(
        doc,
        ["Classifier (75/25 Holdout, n=250)", "Train Acc", "Test Acc", "ROC-AUC", "Bad Approved (FP) / Key Notes"],
        [
            ["Logistic Regression (p ≥ 0.50)", "83.5%", "81.2%", "0.8463 ★", "26 FP (-$133,150 total loss); top ranking power"],
            ["Logistic CRO Optimal (p ≥ 0.80) ★", "—", "74.8%", "0.8463 ★", "12 FP (-$67,650 total loss — 49% saved, Bad Rec 84.4%!)"],
            ["Decision Tree (Unpruned d=15, 120 lvs)", "100.0%", "70.8%", "0.6773", "31 FP — classic high-variance overfitting failure"],
            ["Decision Tree (GridSearchCV d=4)", "83.9%", "76.4%", "0.7908", "27 FP — pruning fixes memorization"],
            ["Random Forest (200 trees, d=8)", "86.4%", "82.0% ★", "0.8161", "27 FP — highest raw Test Accuracy; requires TreeSHAP"],
        ],
        col_widths=[2.15, 0.75, 0.75, 0.90, 2.59],
        highlights={
            (1, 0): ("ECFDF5", T.RGB_TEAL, True),
            (1, 4): ("ECFDF5", T.RGB_TEAL, True),
            (2, 1): ("FDEDEC", T.RGB_RED, True),
            (2, 2): ("FDEDEC", T.RGB_RED, True),
            (2, 4): ("FDEDEC", T.RGB_RED, True),
            (4, 2): ("ECFDF5", T.RGB_TEAL, True),
        },
        font_size=8.6,
    )
    T.add_figure(
        doc,
        f"{M_IMGS}/mslide11_img4.png",
        "Figure 6.1: Holdout ROC comparison (LogReg AUC 0.8463) paired with asymmetric P&L loss optimization across cutoff probabilities.",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod6/mod6_sigmoid_and_pnl.png",
        "Figure 6.2: Sigmoid log-odds mapping and holdout loss reduction (-$65,500 saved on 250 test accounts at p ≥ 0.80).",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod6/mod6_overfitting_shock.png",
        "Figure 6.3: Visualizing the 29.2-point overfitting collapse on unpruned Decision Trees vs. pruning and Random Forest bagging.",
    )
    T.add_callout_box(
        doc,
        "SR 11-7 & ECOA COMPLIANCE RULE  •  BLACK BOXES DO NOT FLY ON DECLINES",
        "Whenever Apex declines credit below p ≥ 0.80, federal Regulation B requires explicit Adverse Action reason codes—never 'our AI score was low.' Map SHAP/log-odds drivers directly to customer text, and adjust the intercept via Bayes prior-odds when deploying a 70/30 enriched training model onto a ~95/5 prime portfolio.",
        style="red",
    )

    # -------------------------------------------------------------------------
    # CHAPTER 7
    # -------------------------------------------------------------------------
    T.add_section_heading(doc, "Chapter 7 — Unsupervised Personas, CMO Capstone & Phase 6 Governance (Hours 15–16)")
    T.add_body_para(
        doc,
        "For marketing segmentation, strip out GoodBad, next_quarter_spend, and true_persona before fitting anything. After StandardScaler equalizes dollar spend and percentage features, K-Means reveals a crisp K=4 knee (Inertia 1,828 → 673, Silhouette = 0.5794, post-hoc ARI = 0.9915), confirmed independently by Ward Hierarchical clustering (ARI = 0.9794). Only after segments stabilize do we join GoodBad post-hoc—uncovering one dangerous 74.7% default segment that must never receive credit-line promotions.",
    )
    T.add_styled_table(
        doc,
        ["Discovered Persona (K=4)", "Accts", "Avg Spend", "Util %", "Post-Hoc Def*", "Pool", "Commercial Action & CRO Guardrail"],
        [
            ["1. Affluent Global Travelers", "218", "$8,532", "19.4%", "7.3% ★", "$1.86M", "Zero-FX lounge & concierge; monitor net rewards margin"],
            ["2. Everyday Prime Transactors", "330", "$3,472", "30.3%", "23.3%", "$1.15M", "Autopay & grocery cashback; cap utilization creep (<45%)"],
            ["3. High-Utilization Revolvers", "257", "$2,590", "78.1%", "74.7% ⚠", "$0.67M", "FREEZE line hikes & spend promos! Route to hardship plans"],
            ["4. Dormant / Low-Engagement", "195", "$387", "6.1%", "11.8%", "$0.08M", "'Spend $500→$50' wallet activation (<$50 CAC); 90d sunset"],
        ],
        col_widths=[1.75, 0.48, 0.72, 0.58, 0.85, 0.62, 2.14],
        highlights={
            (0, 4): ("ECFDF5", T.RGB_TEAL, True),
            (0, 5): ("ECFDF5", T.RGB_TEAL, True),
            (2, 3): ("FDEDEC", T.RGB_RED, True),
            (2, 4): ("FDEDEC", T.RGB_RED, True),
            (2, 6): ("FDEDEC", T.RGB_RED, True),
        },
        font_size=8.4,
    )
    T.add_figure(
        doc,
        f"{M_IMGS}/mslide13_img4.png",
        "Figure 7.1: Canonical Elbow WCSS bend (1,828 → 673 at K=4) and Silhouette comparison (rejecting K=2 = 0.623 because it blends Revolvers & Dormants).",
    )
    T.add_figure(
        doc,
        f"{M_IMGS}/mslide14_img4.png",
        "Figure 7.2: Four-persona scorecard heatmap and quarterly spend pool vs. post-hoc default matrix.",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod7/mod7_pca_and_ward_dendrogram.png",
        "Figure 7.3: PCA 2D cluster projection (91.7% variance explained) and Ward dendrogram verifying K=4 branches (ARI = 0.9794).",
    )
    T.add_figure(
        doc,
        "/home/antigravity/work/charts_mod7/mod7_psi_and_ab_mlops.png",
        "Figure 7.4: CRISP-DM Phase 6 monitoring — Monthly PSI thresholds (<0.10 Green, 0.10–0.25 Amber, >0.25 Red Retrain) and 10% Champion–Challenger holdout.",
    )
    T.add_callout_box(
        doc,
        "CLOSING PRODUCTION CHECKLIST  •  KEEPING MODELS HONEST AFTER LAUNCH",
        "Freeze StandardScaler parameters before deployment, map personas via centroid means rather than brittle cluster integers 0..3, alert monthly whenever input PSI > 0.25, and keep a permanent 10% randomized holdout inside every persona so Marketing measures real incremental spend instead of holiday seasonality.",
        style="teal",
    )

    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    doc.save(OUT_PATH)
    print(f"Saved upgraded {OUT_PATH}: {os.path.getsize(OUT_PATH)/1024:.1f} KB")


if __name__ == "__main__":
    build()
