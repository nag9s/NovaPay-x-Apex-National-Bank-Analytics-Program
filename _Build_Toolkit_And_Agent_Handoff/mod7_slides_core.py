from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

CH = "/home/antigravity/work/charts_mod7"
MASTER_IMG13 = "/home/antigravity/work/extracted_master_imgs/mslide13_img4.png"
MASTER_IMG14 = "/home/antigravity/work/extracted_master_imgs/mslide14_img4.png"
FOOTER_TAG = "Module 7: Unsupervised Clustering, Personas & Production MLOps"


def build_core_slides(prs):
    # =========================================================================
    # SLIDE 1: Hero Cover
    # =========================================================================
    s = T.add_blank_slide(prs)
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = T.NAVY_DARK
    bar_t = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    bar_t.fill.solid(); bar_t.fill.fore_color.rgb = T.GOLD; bar_t.line.fill.background()
    bar_l = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.14), Inches(0.18), Inches(7.36))
    bar_l.fill.solid(); bar_l.fill.fore_color.rgb = T.TEAL; bar_l.line.fill.background()

    tb = s.shapes.add_textbox(Inches(0.75), Inches(0.70), Inches(11.8), Inches(0.40))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "ENTERPRISE DATA ANALYTICS & PREDICTIVE MODELING  •  MODULE 7 OF 7 (HOURS 15–16 • CAPSTONE)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.75), Inches(1.22), Inches(11.9), Inches(1.75))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Unsupervised Clustering, CMO Personas\n& CRISP-DM Phase 6 Production Governance"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(33); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tb3 = s.shapes.add_textbox(Inches(0.75), Inches(3.05), Inches(11.8), Inches(0.55))
    r3 = tb3.text_frame.paragraphs[0].add_run()
    r3.text = "2-Hour CMO Strategy & MLOps Capstone  |  07_Cardholder_Segmentation.ipynb (seed=42)  |  Q28–Q29"
    r3.font.name = T.FONT_MAIN; r3.font.size = T.Pt(14.5); r3.font.color.rgb = T.RGBColor(0xE2, 0xE8, 0xF0)

    kpis = [
        ("ELBOW KNEE (K=4)", "1,828 → 673", "-63.2% inertia drop", T.GOLD),
        ("SILHOUETTE SCORE", "0.5794", "Zero labels used! (ARI=0.9915)", T.TEAL),
        ("WARD CROSS-CHECK", "ARI = 0.9794", "Independent linkage agrees", T.TEAL),
        ("REVOLVER WARNING", "74.7% Default", "257 accts — block spend promos!", T.RED),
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

    T.add_callout(s, "CMO MANDATE SOLVED: DISCOVERING FOUR PERSONAS WITHOUT A SINGLE LABEL",
                  "Passing ZERO targets into scaled K-Means (K=4) recovers 4 actionable Visa × Apex personas at ARI = 0.9915—unlocking $1.86M VIP growth while shielding $0.67M Revolvers!",
                  style="gold", left=0.75, top=5.88, width=11.82, height=0.86)

    tb_f = s.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(11.8), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = "Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  Module 7 of 7  •  Slide 1 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "00:00–05:00 | Module 7 Cover & CMO Mandate",
                "Welcome to Hours 15–16—our final Module 7 and Executive Capstone! In Modules 5 and 6 we solved supervised CFO (`next_quarter_spend`) and CRO (`GoodBad`) mandates using labeled outcomes. Now the CMO asks: without ANY outcome label, what natural cardholder tribes live inside Apex's 1,000 Visa accounts? We discover K=4 behavioral personas (`Sil = 0.5794`, `ARI = 0.9915`), run a 25-minute executive CMO pitch simulation, and install Monthly PSI + 10% Champion–Challenger governance!",
                "Have cohorts open `07_Cardholder_Segmentation.ipynb` and run Cell 1.",
                "What single behavioral mistake would happen if Marketing blindly fired a '2% spend bonus' email to ALL 1,000 cardholders without clustering first?")

    # =========================================================================
    # SLIDE 2: 2-Hour Run of Show (120 Minutes)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 7 • 120-MINUTE RUN OF SHOW", "2-Hour Clustering, Executive Simulation & MLOps Blueprint", "CORE 02/35")
    T.add_chevron_flow(s, [
        ("BLOCK 1 (0–35m)", "Unsupervised Framing\n& StandardScaler", "Drop y targets; prove\nunscaled trap vs K=4\n1,828→673 knee", T.NAVY, T.WHITE),
        ("BLOCK 2 (35–70m)", "K=4 Personas &\nWard Cross-Check", "Sil 0.5794, ARI 0.9915,\nWard 0.9794; reveal\n4 CMO cardholder tiers", T.TEAL, T.WHITE),
        ("BLOCK 3 (70–95m)", "25-Min CMO × CRO\nCapstone Pitch", "10m prep + 60s pitches\n+ 90s CRO challenge on\n20-point rubric", T.GOLD, T.NAVY_DARK),
        ("BLOCK 4 (95–120m)", "Phase 6 MLOps\n& Exam 29/29", "Monthly PSI <0.10/>0.25,\n10% Holdout Control,\nQ28–Q29 & Cert Prep", T.RED, T.WHITE),
    ], top=1.22, height=1.75)
    T.add_styled_table(s,
        ["Block", "Timing", "Hands-On Lab & Workshop Deliverables", "Certification / Deliverable Tie"],
        [
            ["Block 1", "00–35m", "Quarantine targets; standardize 5 features; compute K=2..8 Elbow & Silhouette", "Q28: Unsupervised zero-label rule"],
            ["Block 2", "35–70m", "Verify Ward linkage (ARI=0.9794); post-hoc join GoodBad to unlock 4 personas", "Q29: Silhouette 0.5794 vs K=2 trap"],
            ["Block 3", "70–95m", "4 Breakout Teams build & pitch persona playbooks under CRO challenge", "Mod7 Capstone Brief & 20-pt Rubric"],
            ["Block 4", "95–120m", "Monthly PSI triggers, 10% Champion-Challenger test & 16-Hr Certification review", "100% Exam Readiness (29/29 Qs!)"],
        ],
        left=0.50, top=3.20, width=12.333, height=2.68, col_widths=[1.2, 1.3, 5.9, 3.933], font_size=9.4
    )
    T.add_callout(s, "CAPSTONE PACING DISCIPLINE",
                  "Keep lab coding tight through minute 70 so all 4 breakout teams deliver full 60-second pitches and endure live 90-second CRO risk interrogation!",
                  style="navy")
    T.add_footer(s, 2, 50, FOOTER_TAG)
    T.set_notes(s, "05:00–08:00 | 2-Hour Module 7 Pacing Plan",
                "Walk learners through the tight 120-minute finale. Notice the first 70 minutes build the mathematical K=4 clustering model and persona profiles; minutes 70–95 flip into boardroom roleplay; and the final 25 minutes lock down CRISP-DM Phase 6 deployment monitoring plus Exam Checkpoints Q28–Q29.",
                "Highlight Block 3 (`25-Minute Executive Simulation`) where learners defend real dollar offers.",
                "Has every participant already joined one of the 4 breakout persona teams for the minute-70 pitch simulation?")

    # =========================================================================
    # SLIDE 3: Three Executive Mandates United Across Modules 5, 6 & 7
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "ENTERPRISE ARCHITECTURE • PHASE 4–6", "Uniting All Three C-Suite Engines Across Apex National Bank", "CORE 03/35")
    cards = [
        ("CFO MANDATE (MOD 5)", "Predict Spend Volume", "Lasso Regression (α=25) predicts next_quarter_spend with R² = 0.9811 & RMSE = $447—securing treasury interchange forecasts.", T.NAVY),
        ("CRO MANDATE (MOD 6)", "Contain Charge-Off Loss", "Logistic Regression (ROC-AUC 0.8463) at p >= 0.80 slashes expected loss 49% ($133,150 → $67,650) with ECOA codes.", T.RED),
        ("CMO MANDATE (MOD 7)", "Personalize Card Growth", "Unsupervised K-Means (K=4, Sil 0.5794, ARI 0.9915) segments 1,000 accounts into 4 personas with zero target leakage!", T.TEAL),
    ]
    for i, (tag, title, desc, acc) in enumerate(cards):
        T.add_panel_card(s, 0.50 + i * 4.18, 1.28, 3.97, 3.30, tag, [(title + ":", desc)], accent=acc, body_size=10.5)
    T.add_panel_card(s, 0.50, 4.78, 12.333, 1.15, "THE POWER OF COUPLING MOD 6 + MOD 7 IN PRODUCTION", [
        ("Joint Action Rule:", "CMO Segmentation (Mod 7) tells Marketing WHICH offer fits a customer's lifestyle—while CRO Risk Scoring (Mod 6) acts as an instant circuit-breaker blocking promos to High-Utilization Revolvers (74.7% default)!")
    ], accent=T.GOLD, body_size=10.2)
    T.add_callout(s, "NO SILOED MODELS AT APEX",
                  "Marketing models MUST obey Credit Risk guardrails: a $500 activation offer without a CRO cutoff guardrail triggers $5,000 defaults in seconds!",
                  style="red")
    T.add_footer(s, 3, 50, FOOTER_TAG)
    T.set_notes(s, "08:00–13:00 | Uniting CFO, CRO & CMO Engines",
                "Zoom out to show how Module 7 completes Apex National Bank's analytics platform: Treasury gets spend forecasts from Lasso, Risk gets cutoff defense from Logistic Regression, and Product Marketing gets behavioral segmentation from K-Means—with Risk acting as a hard guardrail on Marketing campaigns.",
                "Point to the lower golden box coupling Mod 6 (`p >= 0.80`) with Mod 7 (`74.7%` default block).",
                "In a real card-issuing bank, which department usually wins if CMO wants to send a credit-limit increase to a 78% utilized revolver and CRO blocks it? (CRO risk appetite always holds veto power!)")

    # =========================================================================
    # SLIDE 4: Supervised vs. Unsupervised Learning (Strict Boundary)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 1 • PARADIGM SHIFT (MOD 5–6 → MOD 7)", "Supervised Prediction vs. Unsupervised Behavioral Discovery", "CORE 04/35")
    T.add_styled_table(s,
        ["Dimension", "Supervised Learning (Modules 5 & 6)", "Unsupervised Clustering (Module 7)"],
        [
            ["Target Vector y?", "YES — Explicit label (`next_quarter_spend`, `GoodBad`)", "ZERO TARGET y — `model.fit(X_scaled)` takes X ONLY!"],
            ["Primary Objective", "Minimize prediction error (RMSE / Log-Loss)", "Minimize within-cluster geometric distance (Inertia / WCSS)"],
            ["Validation Metric", "Holdout Test R², MAPE, ROC-AUC, Cost Sweep", "Internal Elbow WCSS, Silhouette (`0.5794`), Cross-Algo ARI"],
            ["Label Leakage Risk", "Target leakage inside train/test pipeline (`Pipeline` cure)", "Passing `GoodBad` or `next_quarter_spend` into `.fit(X)` = INVALID!"],
            ["Output Artifact", "Point dollar forecast or calibrated `P(Good)` probability", "Natural behavioral personas + Post-Hoc Risk/Spend Audit"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.65, col_widths=[2.3, 4.95, 5.083], font_size=9.5,
        cell_fills={(0, 2): (T.RGBColor(0xE0, 0xF2, 0xFE), T.NAVY_DARK, True), (3, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_callout(s, "EXAM & ARCHITECTURAL RULE (Q28)",
                  "Default risk (`GoodBad`) and future spend (`next_quarter_spend`) MUST stay quarantined until AFTER `.fit(X_scaled)` finishes—join them post-hoc only to audit personas!",
                  style="gold")
    T.add_footer(s, 4, 50, FOOTER_TAG)
    T.set_notes(s, "13:00–18:00 | Supervised vs. Unsupervised Boundary",
                "Contrast Modules 5–6 directly against Module 7. In Python, notice `.fit(X_train, y_train)` becomes strictly `.fit(X_scaled)` with zero `y` argument! Only AFTER clusters crystallize do we re-attach `GoodBad` post-hoc to inspect each segment's hidden default rate.",
                "Emphasize row 4 (`Target Leakage Risk`) highlighted in red.",
                "Why shouldn't we feed `GoodBad` directly into K-Means if we eventually want to check each segment's default rate? (Circular reasoning—plus true production prospects don't have known future outcomes yet!)")

    # =========================================================================
    # SLIDE 5: 5-Part Concept Breakdown #1 — K-Means Clustering (Q28)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CONCEPT 1 OF 3 • UNSUPERVISED PARTITIONING", "5-Part Breakdown: K-Means Unsupervised Clustering (EXAM Q28)", "EXAM Q28", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_five_part_grid(s, "K-MEANS CLUSTERING",
        [("Definition:", "Unsupervised centroid partitioning that groups N unlabeled cards into K spherical tribes by minimizing Inertia J = sum ||x_i - mu_k||²."),
         ("Zero Labels:", "Trains strictly on X_scaled behavioral inputs—GoodBad and true_persona remain completely quarantined.")],
        [("Banking Need:", "Static tiers blur habits—Platinum mixes surging travelers with 78%-util revolvers headed for charge-offs."),
         ("Scaling Guard:", "Unscaled spend ($9.25M var) swamps cross-border share (160 var) by 57,900x unless StandardScaler runs first.")],
        [("E-M Steps:", "Seed K distant centroids (k-means++), assign nearest Euclidean card, update tribe means, repeat until Inertia (1,828 -> 673) settles."),
         ("Python Call:", "Run KMeans(n_clusters=4, init='k-means++', n_init=10).fit_predict(X_scaled).")],
        [("Best Fit:", "Discovering actionable CRM/risk tribes across N=1,000–10M+ scaled accounts cleanly in linear O(N) time."),
         ("Watch Out:", "Assumes compact round clusters—always P99-cap outliers ($13,899) first so spikes don't pull fake singletons!")],
        [("Business Problem:", "CMO wants organic customer tribes across 1,000 accounts without leaking future credit labels into feature inputs."),
         ("Worked Walkthrough:", "Scaling spend_cap, util%, XB%, income & txns yields 4 crisp tribes; omitting StandardScaler slashes ARI 0.9915 -> 0.5482!"),
         ("Action & Result:", "Discovers Affluent ($8.5K), Everyday ($3.5K), High-Util (78.1%), and Dormant ($387) tribes (Sil = 0.5794, ARI = 0.9915).")])
    T.add_callout(s, "CERTIFICATION TRAP ALERT (Q28)",
                  "K-Means receives ZERO labels (`y=None`) and minimizes Euclidean Within-Cluster Sum of Squares (WCSS / Inertia)—NEVER accuracy or regression MSE!",
                  style="red")
    T.add_footer(s, 5, 50, FOOTER_TAG)
    T.set_notes(s, "18:00–23:00 | 5-Part Breakdown: K-Means Clustering",
                "Deliver the structured 5-Part Breakdown for K-Means Clustering, highlighting Exam Question Q28: K-Means is strictly Unsupervised, minimizes Within-Cluster Sum of Squares (Inertia), requires `StandardScaler` because it computes Euclidean distance, and recovers Apex's 4 true personas (`ARI = 0.9915`).",
                "Walk top-left to bottom-right across What → Why → How → When → Visa × Apex.",
                "What geometric assumption does Euclidean K-Means make about cluster shapes? (Roughly convex/spherical blobs of comparable radius in standardized space!)")

    # =========================================================================
    # SLIDE 6: Canonical 5-Feature Clustering Matrix & Target Quarantine
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "DATA ENGINEERING • ZERO-LEAKAGE DESIGN", "The 5 Canonical Behavioral Features vs. Quarantined Columns", "CORE 06/35")
    T.add_styled_table(s,
        ["Column in X_scaled (n=1,000)", "Min → Max Range", "Mean ± Raw SD", "Behavioral Role Captured"],
        [
            ["1. spend_cap (P99 @ $13,899)", "$80 → $13,899", "$3,747 ± $3,041", "Quarterly wallet scale (VIP winsorized safely)"],
            ["2. credit_utilization_pct", "0.5% → 99.0%", "35.5% ± 27.4%", "Revolving liquidity stress indicator"],
            ["3. cross_border_pct", "0.0% → 50.8%", "10.4% ± 12.6%", "International travel & FX fee appetite"],
            ["4. annual_income_k", "$28K → $210.6K", "$84.7K ± $38.4K", "Customer financial capacity ceiling"],
            ["5. total_txn_count_qtr", "2 → 260 txns", "46.2 ± 38.8", "Habitual card-swipe frequency / top-of-wallet"],
        ],
        left=0.50, top=1.22, width=8.25, height=4.68, col_widths=[2.65, 1.50, 1.65, 2.45], font_size=8.8
    )
    T.add_panel_card(s, 8.92, 1.22, 3.91, 4.68, "STRICTLY QUARANTINED COLUMNS", [
        ("GoodBad (Excluded!):", "Target label held out strictly for post-hoc risk audit (`7.3%–74.7%` default check)!"),
        ("next_quarter_spend:", "Future CFO outcome excluded completely from X."),
        ("true_persona:", "Latent benchmark label used ONLY to validate recovery (`ARI = 0.9915`)!"),
        ("customer_id / card_tier:", "Identifiers & static tiers dropped so behavior drives tribes!"),
    ], accent=T.RED, body_size=9.5)
    T.add_callout(s, "FEATURE HYGIENE CHECKPOINT",
                  "Notice why `spend_cap` keeps P99 (`$13,899`) winsorization from Module 4: preventing a `$30,348` outlier from pulling an entire fake singleton cluster!",
                  style="teal")
    T.add_footer(s, 6, 50, FOOTER_TAG)
    T.set_notes(s, "23:00–27:00 | Canonical 5-Feature Matrix & Target Quarantine",
                "Inspect the exact 5 behavioral inputs (`1,000 × 5`) fed into K-Means alongside the strictly quarantined columns. Point out why we kept Module 4's P99 winsorization (`$13,899`): extreme `$30K` single points distort K-Means means massively because centroids are sample averages!",
                "Point to the right red card listing the 4 excluded columns (`GoodBad`, `next_quarter_spend`, `true_persona`, `customer_id`).",
                "Why did we drop `card_tier` (Classic/Platinum/Signature/Infinite) from clustering? (Because we want to discover CURRENT behavior—for instance catching high-spend Classic users ready for Signature upgrade!)")

    # =========================================================================
    # SLIDE 7: The StandardScaler Mandate (ARI 0.5482 -> 0.9915 Proof)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "SCALE SENSITIVITY PROOF • MODULE 4 PAYOFF", "Why Unscaled K-Means Collapses Into a 1D Dollar Sorter (ARI 0.548 → 0.992)", "CORE 07/35")
    T.add_fitted_picture(s, f"{CH}/mod7_unscaled_explosion_trap.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "EUCLIDEAN VARIANCE EXPLOSION PROVEN EMPIRICALLY",
                  "`prev_qtr_spend` carries Variance = 9,246,468 (`SD = $3,040.8`) while `cross_border_pct` has Variance = 160 (`SD = 12.6`)—without `StandardScaler`, Spend swamps travel/utilization 57,900× and slashes `ARI` from `0.9915` to `0.5482`!",
                  style="red")
    T.add_footer(s, 7, 50, FOOTER_TAG)
    T.set_notes(s, "27:00–31:00 | StandardScaler Mandate Visual Proof",
                "Prove empirically why distance-based algorithms ALWAYS demand `StandardScaler`! Squared Euclidean distance sums `(Δx)²` across dimensions: Spend's raw variance (`9.25 million`) is nearly `58,000` times larger than Cross-Border%'s variance (`160`), turning unscaled K-Means into a blind 1D Spend Bucketer (`ARI = 0.5482`). One line of `StandardScaler()` restores true multi-dimensional discovery (`ARI = 0.9915`)!",
                "Point to the dramatic jump on the right panel (`0.5482 -> 0.9915` = `+80.9%` recovery).",
                "Remember Module 6—which algorithms NEVER needed `StandardScaler`, vs which ALWAYS break without it? (Trees/Random Forests are scale-invariant; K-Means, Lasso, Ridge, Logistic, PCA all require scaling!)")

    # =========================================================================
    # SLIDE 8: Python Clinic — Preprocessing & Zero-Label Model Fit
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HANDS-ON PYTHON • CELL 1–2", "Scaling & Fitting Unsupervised K-Means Without Any Target Argument", "CORE 08/35")
    T.add_code_panel(s, "Module 7 Unsupervised Clustering Setup (Canonical seed=42)",
"""from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans, AgglomerativeClustering
from sklearn.metrics import silhouette_score, adjusted_rand_score

d = df.copy()
p99 = d["prev_quarter_spend"].quantile(0.99)          # $13,899.10 winsor cap (Mod 4)
d["spend_cap"] = d["prev_quarter_spend"].clip(upper=p99)

# STRICTLY ZERO OUTCOME LABELS (GoodBad, next_quarter_spend, true_persona omitted!)
features = ["spend_cap", "credit_utilization_pct", "cross_border_pct",
            "annual_income_k", "total_txn_count_qtr"]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(d[features])           # Shape: (1000, 5), mean=0, std=1

km4 = KMeans(n_clusters=4, init="k-means++", n_init=10, random_state=42)
d["cluster_id"] = km4.fit_predict(X_scaled)            # <--- Notice: ZERO y argument passed!

print(f"Inertia (WCSS): {km4.inertia_:.1f}  |  Silhouette: {silhouette_score(X_scaled, d['cluster_id']):.4f}")
# -> Inertia (WCSS): 673.2  |  Silhouette: 0.5794  |  Post-hoc ARI vs latent personas: 0.9915""",
        0.50, 1.24, 12.333, 4.68, code_size=9.1)
    T.add_callout(s, "SPOT THE ZERO-LABEL SIGNATURE",
                  "Notice `km4.fit_predict(X_scaled)` takes ONLY ONE array—unlike `reg.fit(X_train, y_train)` in Mod 5 or `clf.fit(X_train, y_train)` in Mod 6!",
                  style="gold")
    T.add_footer(s, 8, 50, FOOTER_TAG)
    T.set_notes(s, "31:00–35:00 | Code Clinic: StandardScaler + Zero-Label K-Means",
                "Walk line-by-line through Cell 1–2 code executing in Colab right now. Emphasize `n_init=10`, `init='k-means++'`, `random_state=42`, and the exact outputs learners see (`Inertia: 673.2 | Silhouette: 0.5794`).",
                "Point directly at `km4.fit_predict(X_scaled)`—no `y` anywhere!",
                "Why isn't there a `train_test_split` step before `.fit_transform` in exploratory segmentation, OR when DO we freeze `scaler` before production? (During initial discovery we segment the full cohort; before live monthly scoring in Phase 6 we freeze `scaler.mean_` & `scaler.scale_` to avoid monthly PSI baseline drift!)")

    # =========================================================================
    # SLIDE 9: Under the Hood — Lloyd's Expectation-Maximization Loop
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • ALGORITHMIC MECHANICS", "How K-Means Converges: Four-Step Centroid Optimization", "CORE 09/35")
    T.add_chevron_flow(s, [
        ("STEP 1: K-MEANS++", "Smart Distant\nSeed Selection", "Places 4 centroids far\napart probabilistically\n(avoids bad seed trap!)", T.NAVY, T.WHITE),
        ("STEP 2: E-STEP", "Assign Each Card\nto Nearest μ_k", "Computes Euclidean distance\nin 5D Z-score space across\nall 1,000 accounts", T.TEAL, T.WHITE),
        ("STEP 3: M-STEP", "Recompute True\nCluster Means", "Moves each centroid μ_k\nto average coordinates of\nits assigned accounts", T.GOLD, T.NAVY_DARK),
        ("STEP 4: CONVERGE", "Inertia Stops\nDropping (673.2)", "Loops Steps 2–3 until\nzero account swaps or\ndelta < tol across n_init=10", T.NAVY_DARK, T.WHITE),
    ], top=1.24, height=1.80)
    T.add_panel_card(s, 0.50, 3.30, 6.00, 2.60, "MATHEMATICAL OBJECTIVE: MINIMIZE WCSS / INERTIA", [
        ("Formula:", "J = Σ_{k=1..K} Σ_{x_i ∈ C_k} || x_i - μ_k ||²"),
        ("Guaranteed Descent:", "Every E-step and M-step strictly reduces or preserves J, guaranteeing finite termination (`K=4 -> 673.2`)."),
        ("Gotcha:", "Since J is non-convex, single bad seeds can trap in local minima—hence `init='k-means++'` + `n_init=10` takes best run!"),
    ], accent=T.NAVY, body_size=9.8)
    T.add_panel_card(s, 6.83, 3.30, 6.00, 2.60, "TIME COMPLEXITY & BANKING SCALABILITY", [
        ("Speed Advantage:", "K-Means runs in `O(N · K · D · iters)`—linear in N! Scoring 10M Visa cardholders runs in seconds!"),
        ("Contrast vs Ward Hierarchical:", "Ward computes an `N × N` pairwise distance matrix (`O(N²)` memory)—impractical above `~30K` rows without subsampling!"),
    ], accent=T.TEAL, body_size=9.8)
    T.add_callout(s, "PRODUCTION ARCHITECTURE TAKEAWAY",
                  "Run Ward Hierarchical on a sample (`N=1,000–5,000`) to cross-verify topology—then run `K-Means` / `MiniBatchKMeans` in production at 10M-cardholder scale!",
                  style="teal")
    T.add_footer(s, 9, 50, FOOTER_TAG)
    T.set_notes(s, "35:00–40:00 | Inside K-Means Convergence & Scalability",
                "Walk the 4-step iterative loop visually: smart seeding (`k-means++`), nearest centroid assignment (E-step), centroid recentering (M-step), convergence. Contrast K-Means' linear `O(N)` speed with Ward Linkage's quadratic `O(N²)` memory footprint.",
                "Contrast Left Panel (`WCSS formula`) vs Right Panel (`10M account scalability`).",
                "Why does `KMeans.inertia_` ALWAYS go down monotonically if you keep increasing `K = 1, 2, ... 1000`? (At `K=N`, every single customer sits in their own centroid with zero error = `0.0`—which gives zero insight!)")

    # =========================================================================
    # SLIDE 10: 5-Part Breakdown #2 — Elbow Method (WCSS Knee)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CONCEPT 2 OF 3 • CHOOSING K (WCSS KNEE)", "5-Part Breakdown: Elbow Method (Inertia Drop 1,828 → 673)", "CORE 10/35")
    T.add_five_part_grid(s, "ELBOW METHOD (WCSS)",
        [("Definition:", "Plots Total Within-Cluster Sum of Squares (Inertia) across candidate counts K = 2..8 to pinpoint the 'knee' of diminishing return."),
         ("Inertia Trend:", "Inertia drops strictly toward 0 at K=N—so analysts seek the bend right before marginal gains flatten.")],
        [("Banking Need:", "Too few clusters (K=2) mash high-risk and dormant holders together, while K=10 creates unsustainable promo complexity!"),
         ("Ops Balance:", "Finds the minimum cohort count capturing major behavioral differences without overwhelming CRM capacity.")],
        [("Marginal Math:", "Sweep K=2..8, log km.inertia_, and inspect % drops: 1,828 -> 1,024 (-44%) -> 673 (-34%) -> 566 (-16%)."),
         ("Triangulation:", "Confirm the elbow bend against Calinski-Harabasz peak (2,133.9) and Silhouette score.")],
        [("Best Fit:", "First structural check in every K-Means workflow alongside a realistic CRM cap of 3–6 actionable tribes."),
         ("Watch Out:", "Smooth curves can look ambiguous—NEVER rely on a naked Elbow plot without Silhouette/CH confirmation.")],
        [("Business Problem:", "CMO wants clean behavioral segments across 1,000 cards without guessing arbitrary cluster counts."),
         ("Worked Walkthrough:", "WCSS falls steeply -63.2% from 1,828 (K=2) down to 673 at K=4, then slows cleanly (-16% -> -7% across K=5..8)."),
         ("Action & Result:", "Proves K=4 hits the clear knee alongside CH Index peak (2,133.9), isolating 4 distinct personas.")])
    T.add_callout(s, "DIMINISHING RETURNS THRESHOLD",
                  "Notice marginal inertia drop slows from `-44% (K=2→3)` and `-34% (K=3→4)` down to only `-16%` (`K=4→5`) and `-7%` (`K=6→7`)!",
                  style="gold")
    T.add_footer(s, 10, 50, FOOTER_TAG)
    T.set_notes(s, "40:00–44:00 | 5-Part Breakdown: Elbow Method",
                "Teach the Elbow Method as a marginal-utility curve: going from K=2 to K=3 to K=4 buys massive cluster compactness (`1,828 → 673`), whereas adding a 5th–8th cluster barely shaves inertia further (`566 → 416`) while multiplying campaign complexity.",
                "Walk the drop percentages cleanly across K=2→4 vs K=4→8.",
                "If a marketing VP asks for 12 micro-personas instead of 4, what operational nightmare hits the CRM execution team? (Building 12 distinct creative offers, legal disclosures, and statistically powered 10% holdouts!)")

    # =========================================================================
    # SLIDE 11: 5-Part Breakdown #3 — Silhouette Score & ARI (EXAM Q29)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CONCEPT 3 OF 3 • COHESION VS. SEPARATION (EXAM Q29)", "5-Part Breakdown: Silhouette Score (0.5794) & Post-Hoc ARI (0.9915)", "EXAM Q29", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_five_part_grid(s, "SILHOUETTE & ARI",
        [("Silhouette Formula:", "s_i = (b_i - a_i) / max(a_i, b_i) in [-1, +1], weighing teammate cohesion (a_i) vs distance to nearest rival cluster (b_i)."),
         ("Worked Number:", "With teammate dist a_i = 0.42 and nearest rival b_i = 1.00, s_i = (1.00 - 0.42) / 1.00 = +0.58 (crisp fit!).")],
        [("Banking Need:", "WCSS inertia falls blindly forever—Silhouette detects weak separation and borderline points (s_i < 0)."),
         ("Math-Trap Guard:", "Never pick K=2 (0.623) blindly over K=4 (0.5794)—K=2 mixes 74.7% Revolvers with 11.8% Dormants!")],
        [("Internal Score:", "Evaluate silhouette_score(X_scaled, labels) across K=2..8 (+1 crisp islands, 0 edge overlap, <0 wrong tribe)."),
         ("Post-Hoc Audit:", "Check partition consensus vs Ward linkage (0.9819) or latent personas via adjusted_rand_score (0.9915).")],
        [("Best Fit:", "Pair Silhouette + Calinski-Harabasz + Elbow WCSS whenever true labels are absent during training."),
         ("Watch Out:", "Silhouette needs NO labels; ARI compares two partitions externally only for validation.")],
        [("Business Problem:", "A junior analyst advocates K=2 solely because its 0.623 Silhouette edges out K=4's 0.5794."),
         ("Worked Walkthrough:", "K=2 mashing 782 accounts mixes 74.7% default Revolvers with 11.8% Dormants, whereas K=4 peaks Calinski-Harabasz (2,133.9) and wins Sil = 0.5794!"),
         ("Action & Result:", "Locks K=4 as CMO standard and achieves post-hoc persona fidelity ARI = 0.9915 (Ward ARI = 0.9794).")])
    T.add_callout(s, "EXAM QUESTION Q29 CHECKPOINT",
                  "Memorize: Silhouette Score (`[-1, +1]`, higher = better) evaluates cluster cohesion vs separation WITHOUT labels; Elbow finds the inertia knee; ARI compares two labelings!",
                  style="red")
    T.add_footer(s, 11, 50, FOOTER_TAG)
    T.set_notes(s, "44:00–48:00 | 5-Part Breakdown: Silhouette Score & ARI",
                "Explain Silhouette Score intuitively: `a_i` is average distance to teammates; `b_i` is average distance to closest rival neighbor cluster. Positive `+0.58` means accounts are well over 2× closer to teammates than rivals. Distinguish internal Silhouette (no labels needed) from external ARI (`0.9915`, used post-hoc to prove our model recovered the synthetic ground truth).",
                "Spot the exact formula `s_i = (b_i - a_i) / max(a_i, b_i)` and Q29 badge.",
                "What does a negative Silhouette score (`s_i < 0`, e.g., `-0.12`) tell you about an individual cardholder? (`a_i > b_i`—that account sits closer to a neighboring cluster than its assigned cluster!)")

    # =========================================================================
    # SLIDE 12: Master Deck Canonical Diagnostic Visual (mslide13_img4.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CANONICAL MASTER BENCHMARK • SEED=42", "Canonical Master Visual: Elbow Knee (673) & Silhouette Sweep (0.5794)", "CORE 12/35")
    T.add_fitted_picture(s, MASTER_IMG13, 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "CANONICAL REPLAY SUMMARY",
                  "Exact canonical diagnostics verified on `load_visa_apex_data(seed=42)`: K=2 (`1,828 / 0.623`) → K=3 (`1,024 / 0.541`) → K=4 Selected Knee (`673 / 0.5794`, `ARI = 0.9915`)!",
                  style="navy")
    T.add_footer(s, 12, 50, FOOTER_TAG)
    T.set_notes(s, "48:00–51:00 | Canonical Elbow & Silhouette Benchmark Visual",
                "Display our canonical reference chart side-by-side so learners verify their Colab outputs align tightly with the program standard (`1,828 → 1,024 → 673` knee at K=4 and `0.5794` Silhouette highlighted in Visa Gold).",
                "Point to the gold bar at K=4 (`0.579`) right beside K=2 (`0.623`) and K=5 (`0.593`).",
                "Wait—look closely at the right panel! Both `K=2 (0.623)` and `K=5 (0.593)` show slightly higher Silhouette numbers than `K=4 (0.579)`—why do we STILL choose `K=4`?! (Set up Slide 13!)")

    # =========================================================================
    # SLIDE 13: Resolving the K=2 (0.623) Math Trap vs Business Strategy
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "EXECUTIVE JUDGMENT • BEYOND BLIND ARGMAX", "Why Blindly Picking Max Silhouette (K=2 = 0.623) Fails the CMO & CRO", "CORE 13/35")
    T.add_panel_card(s, 0.50, 1.25, 5.95, 4.65, "THE K=2 BLIND MATH TRAP (SIL = 0.623)", [
        ("What K=2 Actually Splits:", "Cluster 0 (`n=218`): Affluent Travelers (`$8,532`, `7.3%` default). Cluster 1 (`n=782`): Literally EVERYONE ELSE mashed into one bucket!"),
        ("Fatal P&L Collision:", "Cluster 1 forces `74.7%`-default High-Util Revolvers AND `11.8%`-default Dormants into the exact same marketing campaign!"),
        ("Result:", "Send promo to Cluster 1 → ignite mass Revolver defaults! Freeze Cluster 1 → kill Dormant activation!"),
    ], accent=T.RED, body_size=9.8)
    T.add_styled_table(s,
        ["Candidate K", "WCSS Inertia", "Silhouette", "CH Index ★", "Executive & Operational Verdict"],
        [
            ["K = 2", "1,828.3", "0.6230", "1,731.3", "MATH TRAP: Mixes 74.7% Revolvers & Dormants!"],
            ["K = 3", "1,024.2", "0.5412", "1,935.1", "Merges Prime Everyday with Dormant accounts"],
            ["K = 4 ★", "673.2", "0.5794", "2,133.9 ★", "OPTIMAL ELBOW + CH PEAK + 4 PURE PERSONAS!"],
            ["K = 5", "566.2", "0.5933", "1,947.9", "Over-splits homogeneous Everyday/Affluent band"],
        ],
        left=6.68, top=1.25, width=6.15, height=4.65, col_widths=[0.95, 1.05, 0.95, 1.05, 2.15], font_size=8.8,
        cell_fills={(0, 4): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True), (2, 0): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True), (2, 3): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True), (2, 4): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True)}
    )
    T.add_callout(s, "PRINCIPAL DATA SCIENTIST RULE",
                  "Algorithms suggest candidates (`K=2, 4, 5`); business utility + multi-metric convergence (Elbow bend + Calinski-Harabasz peak `2,133.9` + zero risk-blending) pick `K=4`!",
                  style="gold")
    T.add_footer(s, 13, 50, FOOTER_TAG)
    T.set_notes(s, "51:00–56:00 | Defeating the K=2 Math Trap",
                "This is one of the highest-value consulting lessons in the 16-hour program: never take a single unsupervised metric's argmax blindly! `K=2` wins `0.623` merely because the 218 Affluent cardholders sit far off in Spend/Cross-Border space—leaving 782 accounts merged together (`74.7%` Revolvers mixed with `11.8%` Dormants!). Notice Calinski-Harabasz (between-to-within variance ratio) actually PEAKS cleanly at `K=4 (2,133.9)`!",
                "Highlight `CH Index = 2,133.9` green row alongside the red K=2 warning.",
                "If a junior analyst insisted on `K=2` solely because `0.623 > 0.5794`, how would you refute them in 20 seconds to the CMO? ('Cluster 1 blends 75% default risk with 12% sleepy savers—impossible to price or market cleanly!')")

    # =========================================================================
    # SLIDE 14: Annotated Elbow & Silhouette Visual (mod7_elbow_and_silhouette.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CONVERGENCE EVIDENCE • K=2..8 SWEEP", "Multi-Metric K Selection: Sharp Elbow (-63.2%) Rejects K=2 Trap", "CORE 14/35")
    T.add_fitted_picture(s, f"{CH}/mod7_elbow_and_silhouette.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "THREE INDEPENDENT SIGNALS LOCK K=4",
                  "1) WCSS plunges `-63.2%` (`1,828 → 673`) before flattening; 2) Calinski-Harabasz peaks (`2,133.9`); 3) Silhouette stays robust (`0.5794`) cleanly separating all 4 cohorts!",
                  style="teal")
    T.add_footer(s, 14, 50, FOOTER_TAG)
    T.set_notes(s, "56:00–59:00 | Detailed Elbow & Silhouette Decision Visual",
                "Use this annotated dual chart to summarize K selection before checking cross-algorithm consensus with Hierarchical Ward linkage on Slide 16.",
                "Walk both red callout annotations (`1,828 -> 673` knee & `K=2 Math Trap`).",
                "Why did Calinski-Harabasz confirm K=4 so clearly? (`CH` explicitly penalizes bloated within-cluster variance in Cluster 1 at K=2!)")

    # =========================================================================
    # SLIDE 15: Complete K=2..8 Diagnostic Leaderboard Table
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "INTERNAL VALIDATION SCORECARD", "Complete K = 2 to 8 Internal Clustering Leaderboard (Zero Labels)", "CORE 15/35")
    T.add_styled_table(s,
        ["K", "WCSS Inertia", "Marginal ΔWCSS", "Silhouette (↑)", "Davies-Bouldin (↓)", "Calinski-Harabasz (↑)", "Business Separation Quality"],
        [
            ["K = 2", "1,828.3", "Baseline", "0.6230", "0.5610", "1,731.3", "Fails: Revolvers & Dormants merged"],
            ["K = 3", "1,024.2", "-44.0%", "0.5412", "0.6423", "1,935.1", "Fails: Prime & Dormant mixed"],
            ["K = 4 ★", "673.2", "-34.3% Knee", "0.5794", "0.5940", "2,133.9 ★", "CHAMPION: Exact 4 Apex personas!"],
            ["K = 5", "566.2", "-15.9%", "0.5933", "0.5658", "1,947.9", "Splits coherent segment awkwardly"],
            ["K = 6", "481.9", "-14.9%", "0.5180", "0.8580", "1,863.7", "Noise fragmentation begins (DB ↑)"],
            ["K = 7", "447.3", "-7.2%", "0.5060", "0.9739", "1,684.4", "Micro-clusters, poor separation"],
            ["K = 8", "415.9", "-7.0%", "0.4084", "1.2251", "1,561.9", "Over-segmented unusable shards"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.68, col_widths=[0.95, 1.35, 1.45, 1.45, 1.65, 1.90, 3.583], font_size=9.2,
        cell_fills={(2, c): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True) for c in range(7)}
    )
    T.add_callout(s, "CONVERGENCE CHECKLIST PASSED",
                  "When Calinski-Harabasz peaks (`2,133.9`), WCSS bends (`-34.3% → -15.9%`), and Davies-Bouldin stays compact (`0.594 < 0.60`), K=4 is airtight without seeing labels!",
                  style="navy")
    T.add_footer(s, 15, 50, FOOTER_TAG)
    T.set_notes(s, "59:00–62:00 | Complete K=2..8 Diagnostic Leaderboard",
                "Give advanced risk-analytics learners the complete triad of unsupervised metrics (`Silhouette ↑`, `Davies-Bouldin ↓`, `Calinski-Harabasz ↑`). Notice how above `K=5`, Davies-Bouldin deteriorates sharply (`0.57 → 0.86 → 1.23`), confirming we never want `K >= 6`!",
                "Scan down the `CH (↑)` and `DB (↓)` columns across K=2 to 8.",
                "In Davies-Bouldin Index, does a LOWER or HIGHER score indicate tighter, better-separated clusters? (LOWER—average ratio of intra-cluster spread to inter-centroid spacing!)")

    # =========================================================================
    # SLIDE 16: PCA 2D Projection & Ward Agglomerative Cross-Validation
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 2 • TOPOLOGY CROSS-CHECK", "PCA 2D Projection (91.7% Var) & Ward Dendrogram Confirm K=4 (ARI 0.9794)", "CORE 16/35")
    T.add_fitted_picture(s, f"{CH}/mod7_pca_and_ward_dendrogram.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "INDEPENDENT ALGORITHM CONFIRMATION (ZERO CHERRY-PICKING)",
                  "Hierarchical Agglomerative Clustering (`linkage='ward'`) independently slices 4 major dendrogram branches and recovers true personas at `ARI = 0.9794` (`0.9819` vs K-Means)!",
                  style="gold")
    T.add_footer(s, 16, 50, FOOTER_TAG)
    T.set_notes(s, "62:00–66:00 | PCA 2D Visualization & Ward Dendrogram Confirmation",
                "Show learners two independent proofs that these 4 personas aren't K-Means hallucinations: first, projecting 5D features onto `PC1 + PC2` captures `91.7%` of total behavioral variance and reveals 4 crisp separated islands (`ARI = 0.9915`). Second, completely different bottom-up `AgglomerativeClustering(linkage='ward')` draws a red dendrogram cut at distance ~22 yielding the exact same 4 segments (`Ward ARI = 0.9794`)!",
                "Point to the 4 white-bordered star centroids in PCA space and the red horizontal cut line on the Ward tree.",
                "Look at the PCA axes: why do High-Utilization Revolvers sit way up at the top-left (`PC2 > +1`) while Dormant sits bottom-left (`PC2 < -1`)? (`PC1` captures spend/activity volume; `PC2` captures revolving credit utilization stress!)")

    # =========================================================================
    # SLIDE 17: Canonical Persona Matrix & Spend Pool Reveal (mslide14_img4.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "POST-HOC AUDIT • TARGETS REATTACHED", "Canonical Persona Scorecard & Spend-Pool Bubble Matrix (seed=42)", "CORE 17/35")
    T.add_fitted_picture(s, MASTER_IMG14, 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "THE MILLION-DOLLAR POST-HOC REVELATION",
                  "Reattaching `GoodBad` strictly AFTER clustering reveals stark separation: Affluent (`$1.86M` pool, `7.3%` def) vs High-Util Revolvers (`$0.67M` pool, `74.7%` def!).",
                  style="red")
    T.add_footer(s, 17, 50, FOOTER_TAG)
    T.set_notes(s, "66:00–69:00 | Canonical Persona Heatmap & Strategic Bubble Matrix",
                "Reveal the centerpiece executive chart from Master Slide 14! Without seeing a single default flag during clustering, K-Means cleanly partitioned `7.3%`, `11.8%`, `23.3%`, and an explosive `74.7%` default segment! Notice also the Spend Pool sizes: `Affluent = $1.86M`, `Everyday = $1.15M`, `High-Util = $0.67M`, `Dormant = $0.08M`.",
                "Trace the bubble heights (Default %) vs X-positions (Avg Spend) on the right.",
                "Why shouldn't CMO run a blanket 'credit-line increase' across the portfolio before looking at this chart? (Because 257 High-Util Revolvers sit at 78% utilization and 74.7% default!)")

    # =========================================================================
    # SLIDE 18: Quad-Panel Quantitative Profiles (mod7_persona_profiles.png)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "PERSONA ANATOMY • 4 METRICS SIDE-BY-SIDE", "Comparing Spend, Utilization, Post-Hoc Default Risk & Pool Share", "CORE 18/35")
    T.add_fitted_picture(s, f"{CH}/mod7_persona_profiles.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "CONCENTRATED MARGIN & CONCENTRATED RISK",
                  "`21.8%` of accounts (`Affluent n=218`) generate `$1.86M` (~`50%` of persona spend pool) at just `7.3%` default—while `25.7%` (`High-Util n=257`) carry `62%+` of all defaults!",
                  style="teal")
    T.add_footer(s, 18, 50, FOOTER_TAG)
    T.set_notes(s, "69:00–71:00 | Quad-Panel Persona Metric Comparison",
                "Reinforce the 4 quantitative disparities visually before diving into individual persona cards and the 25-minute breakout workshop: Affluent wins `$8,532` average spend & `$1.86M` pool; Everyday holds the largest headcount (`330`); High-Util spikes `78.1%` utilization & `74.7%` default; Dormant sits quietly at `$387` & `6.1%` utilization.",
                "Compare top-right (`78.1%` util) with bottom-left (`74.7%` default).",
                "Look at Dormants (`n=195`): low spend (`$387`), yet ONLY `11.8%` default and `$67.6K` income! Are they broke, or merely using a rival bank's card? (Top-of-wallet opportunity!)")

    # =========================================================================
    # SLIDE 19: Complete Canonical Persona Data Table & Z-Score Signatures
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "SINGLE SOURCE OF TRUTH • DATA PACKET", "Complete Canonical K=4 Persona Scorecard Table (seed=42)", "CORE 19/35")
    T.add_styled_table(s,
        ["Discovered Persona (K=4)", "Accts", "Income", "Avg Spend", "Util %", "Txns/Qtr", "XB %", "Post-Hoc Def*", "Spend Pool", "Dominant Z-Signature"],
        [
            ["1. Affluent Global Travelers", "218", "$148.6K", "$8,532", "19.4%", "108.8", "32.8%", "7.3% ★", "$1.86M ★", "+1.78 XB, +1.66 Inc, +1.57 Spd"],
            ["2. Everyday Prime Transactors", "330", "$77.9K", "$3,472", "30.3%", "41.3", "6.7%", "23.3%", "$1.15M", "Balanced Near-Zero Core (-0.1 to -0.3)"],
            ["3. High-Utilization Revolvers", "257", "$52.3K", "$2,590", "78.1% ⚠", "30.9", "3.1%", "74.7% ⚠", "$0.67M", "+1.56 Util, -0.84 Inc"],
            ["4. Dormant / Low-Engagement", "195", "$67.6K", "$387", "6.1%", "4.8", "1.2%", "11.8%", "$0.08M", "-1.11 Spd, -1.07 Txns, -1.06 Util"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.65, col_widths=[2.45, 0.65, 0.85, 0.95, 0.78, 0.85, 0.68, 1.00, 0.95, 3.173], font_size=8.6,
        cell_fills={
            (0, 7): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True), (0, 8): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True),
            (2, 4): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True), (2, 7): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
        }
    )
    T.add_callout(s, "CAPSTONE TEAMS: PIN THIS SLIDE AS YOUR QUANTITATIVE BASELINE",
                  "*Note: Every Persona Spend Pool sums cleanly (`$1.86M + $1.15M + $0.67M + $0.08M` ≈ `$3.76M` capped / `$3.85M` uncapped portfolio total across `1,000` accounts)!",
                  style="gold")
    T.add_footer(s, 19, 50, FOOTER_TAG)
    T.set_notes(s, "71:00–74:00 | Canonical Persona Scorecard Reference Table",
                "Give learners one crisp single-view table containing every exact number (`n`, `Income`, `Spend`, `Util%`, `Txns`, `XB%`, `Default%`, `Spend Pool`, and `Z-Score Anchors`) needed during their breakout simulation.",
                "Walk row 1 through row 4 horizontally so every breakout team sees their exact packet.",
                "Check row 2 vs row 3: Everyday spends `$3,472` while High-Util spends `$2,590`—almost similar dollar spend! What separates them so cleanly? (`30.3%` vs `78.1%` utilization -> `23.3%` vs `74.7%` default!)")

    # =========================================================================
    # SLIDE 20: Persona #1 Deep Dive — Affluent Global Travelers (n=218)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "PERSONA PLAYBOOK 1/4 • MARGIN ENGINE", "Team 1: Affluent Global Travelers (n=218 | $1.86M Spend | 7.3% Default)", "CORE 20/35")
    kpis1 = [
        ("HEADCOUNT & POOL", "218 | $1.86M", "$8,532 avg spend (49% pool)", T.NAVY),
        ("INCOME & LIMIT", "$148.6K / High", "108.8 quarterly swipes", T.TEAL),
        ("CROSS-BORDER %", "32.8% FX Share", "3× portfolio FX fee density", T.GOLD),
        ("POST-HOC DEFAULT", "7.3% (Lowest)", "Safe prime retention priority", T.TEAL),
    ]
    for i, (l, v, su, ac) in enumerate(kpis1):
        T.add_kpi_card(s, 0.50 + i * 3.12, 1.24, 2.97, 1.55, l, v, su, accent=ac)
    T.add_panel_card(s, 0.50, 3.00, 6.00, 2.90, "VISA × APEX COMMERCIAL STRATEGY", [
        ("Core Product Positioning:", "Visa Infinite concierge, zero-FX international spend fees, priority airport lounge access & 5× airline/hotel travel points."),
        ("Retention Mandate:", "Proactive credit-line expansion for qualifying prime travel spenders so top-of-wallet never shifts to competing Amex/Sapphire cards."),
    ], accent=T.NAVY, body_size=10.1)
    T.add_panel_card(s, 6.83, 3.00, 6.00, 2.90, "PRIMARY KPI & MARGIN GUARDRAIL", [
        ("Primary Commercial KPI:", "Incremental cross-border spend lift (`$`) vs. randomized `10%` Champion–Challenger holdout group."),
        ("CFO Margin Guardrail:", "Protect net interchange-minus-reward margin! Track break-even points liability so 5× travel earn doesn't erode gross `1.85%` + FX yield."),
    ], accent=T.GOLD, body_size=10.1)
    T.add_callout(s, "TEAM 1 STRATEGIC LENS",
                  "Here the risk isn't credit default (`7.3%`)—the risk is silent attrition to a competitor's premium travel metal card or over-subsidizing rewards!",
                  style="navy")
    T.add_footer(s, 20, 50, FOOTER_TAG)
    T.set_notes(s, "74:00–76:00 | Persona Playbook 1: Affluent Global Travelers",
                "Frame Team 1's persona economics: `218` accounts commanding `$1.86M` spend, `32.8%` cross-border share (highest FX fee revenue), and `7.3%` default. Remind Team 1 that CMO growth still has a CFO margin guardrail: don't give away points faster than FX + interchange earn!",
                "Highlight `32.8% FX Share` KPI card and zero-FX travel offer.",
                "How would you test if lounge perks truly create incremental FX spend rather than rewarding trips Affluent cardholders would take anyway? (`10%` holdout control!)")

    # =========================================================================
    # SLIDE 21: Persona #2 Deep Dive — Everyday Prime Transactors (n=330)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "PERSONA PLAYBOOK 2/4 • CORE PORTFOLIO ENGINE", "Team 2: Everyday Prime Transactors (n=330 | $1.15M Spend | 23.3% Default)", "CORE 21/35")
    kpis2 = [
        ("HEADCOUNT & POOL", "330 | $1.15M", "Largest segment (33% accts)", T.TEAL),
        ("INCOME & SPEND", "$77.9K | $3,472", "41.3 quarterly txns", T.NAVY),
        ("UTILIZATION & XB", "30.3% | 6.7%", "Balanced domestic habits", T.GOLD),
        ("POST-HOC DEFAULT", "23.3% Mod", "Requires active Mod 6 screen", T.RED),
    ]
    for i, (l, v, su, ac) in enumerate(kpis2):
        T.add_kpi_card(s, 0.50 + i * 3.12, 1.24, 2.97, 1.55, l, v, su, accent=ac)
    T.add_panel_card(s, 0.50, 3.00, 6.00, 2.90, "VISA × APEX COMMERCIAL STRATEGY", [
        ("Top-of-Wallet Habit Builders:", "Targeted recurring-bill autopay bonuses + contactless grocery/dining cashback boosters."),
        ("Tier Migration Path:", "Migrate top-quartile low-risk (`p(Good) >= 0.80`) Everyday Transactors upward into Visa Signature rewards tier!"),
    ], accent=T.TEAL, body_size=10.1)
    T.add_panel_card(s, 6.83, 3.00, 6.00, 2.90, "PRIMARY KPI & CREDIT-RISK GUARDRAIL", [
        ("Primary Commercial KPI:", "Quarterly transaction frequency lift (`41.3 → 55+ txns/qtr`) & domestic wallet share vs `10%` holdout."),
        ("CRO Guardrail:", "Track utilization creep (`stay strictly <45%`) & gate any limit increase through Module 6 Logistic cutoff `p >= 0.80`!"),
    ], accent=T.RED, body_size=10.1)
    T.add_callout(s, "TEAM 2 STRATEGIC LENS",
                  "With `330` accounts, small frequency gains (`+14 txns/qtr`) compound hugely across domestic interchange—ONLY if risk-gated away from rising utilization!",
                  style="teal")
    T.add_footer(s, 21, 50, FOOTER_TAG)
    T.set_notes(s, "76:00–78:00 | Persona Playbook 2: Everyday Prime Transactors",
                "Profile Team 2's core franchise base: `330` accounts (`33%` of bank), `$3,472` avg spend (`$1.15M` total), `41.3` swipes, `23.3%` default. Winning recurring utility bills and groceries makes Apex their default everyday card without taking unpriced risk.",
                "Spotlight `41 -> 55+ txns/qtr` KPI and `<45%` utilization creep guardrail.",
                "Why is an autopay utility/streaming bonus smarter than a one-time electronics rebate for this segment? (Recurring tokenized credentials stick on file for years!)")

    # =========================================================================
    # SLIDE 22: Persona #3 Deep Dive — High-Utilization Revolvers (n=257)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "PERSONA PLAYBOOK 3/4 • CRO FIREWALL MANDATE", "Team 3: High-Utilization Revolvers (n=257 | 78.1% Util | 74.7% Default!)", "RISK ALERT", badge_bg=T.RED, badge_fg=T.WHITE)
    kpis3 = [
        ("HEADCOUNT & POOL", "257 | $0.67M", "25.7% of cardholders", T.RED),
        ("INCOME & SPEND", "$52.3K | $2,590", "Lowest income, stretched!", T.NAVY),
        ("CREDIT UTILIZATION", "78.1% Util ⚠", "Near maxed-out limits!", T.RED),
        ("POST-HOC DEFAULT", "74.7% Def ⚠", "~192 expected charge-offs!", T.RED),
    ]
    for i, (l, v, su, ac) in enumerate(kpis3):
        T.add_kpi_card(s, 0.50 + i * 3.12, 1.24, 2.97, 1.55, l, v, su, accent=ac)
    T.add_panel_card(s, 0.50, 3.00, 6.00, 2.90, "VISA × APEX DEFENSE & INTERVENTION STRATEGY", [
        ("IMMEDIATE PROMO FREEZE:", "HARD HOLD on all credit-line increases & spend stimulation offers (never incentivize extra spending here!)."),
        ("Supportive Workout Action:", "Route accounts via Module 6 Risk Score to early intervention, structured hardship payment plans & digital balance counseling."),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.83, 3.00, 6.00, 2.90, "PRIMARY KPI & STRICT CRO GUARDRAIL", [
        ("Primary Loss-Defense KPI:", "90-day delinquency roll-rate reduction & `$5,000` charge-off avoidance vs `10%` standard collections control."),
        ("CRITICAL P&L RULE:", "Stimulating even `$500` extra spend earns just `$9.25` gross interchange while exposing Apex to a `$5,000` (`540×` larger!) default loss!"),
    ], accent=T.NAVY, body_size=10.1)
    T.add_callout(s, "TEAM 3 STRATEGIC LENS (THE #1 CAPSTONE TRAP)",
                  "Any Team 3 pitch proposing rewards, line hikes, or spend promos on a `74.7%` default segment scores ZERO on the Risk & SR 11-7 Rubric criterion!",
                  style="red")
    T.add_footer(s, 22, 50, FOOTER_TAG)
    T.set_notes(s, "78:00–80:00 | Persona Playbook 3: High-Utilization Revolvers",
                "Hit this loud and clear: `257` High-Util Revolvers average `78.1%` utilization and a terrifying `74.7%` default rate! Team 3's job is NOT growing spend—it is stopping P&L hemorrhage through promo suppression, cap freezes, and proactive payment plans.",
                "Highlight `$9.25 interchange vs $5,000 default (540x exposure)`!",
                "Even though High-Util accounts spent `$2,590` last quarter (`$0.67M` pool), why is cutting off their promos profitable for Apex? (Preventing incremental charge-offs saves orders of magnitude more than `1.85%` fee income!)")

    # =========================================================================
    # SLIDE 23: Persona #4 Deep Dive — Dormant / Low-Engagement (n=195)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "PERSONA PLAYBOOK 4/4 • SURGICAL REACTIVATION", "Team 4: Dormant / Low-Engagement (n=195 | $387 Spend | 11.8% Default)", "CORE 23/35")
    kpis4 = [
        ("HEADCOUNT & POOL", "195 | $0.08M", "19.5% accts, only ~2% spend", T.GOLD),
        ("INCOME & SPEND", "$67.6K | $387", "Under-monetized income!", T.NAVY),
        ("UTILIZATION & TXNS", "6.1% | 4.8/qtr", "Dusty wallet / sock-drawer card", T.TEAL),
        ("POST-HOC DEFAULT", "11.8% Low Risk", "Clean credit — safe to wake!", T.TEAL),
    ]
    for i, (l, v, su, ac) in enumerate(kpis4):
        T.add_kpi_card(s, 0.50 + i * 3.12, 1.24, 2.97, 1.55, l, v, su, accent=ac)
    T.add_panel_card(s, 0.50, 3.00, 6.00, 2.90, "VISA × APEX ACTIVATION STRATEGY", [
        ("Surgical Threshold Offer:", "'Spend $500 within 60 days → earn $50 statement credit' + 1-tap Apple Pay / Google Wallet provisioning."),
        ("Sunset Hygiene Rule:", "Cards remaining silent at Day 90 post-campaign get automated physical plastic sunsetting to trim servicing cost & fraud surface!"),
    ], accent=T.GOLD, body_size=10.1)
    T.add_panel_card(s, 6.83, 3.00, 6.00, 2.90, "PRIMARY KPI & UNIT-ECONOMICS GUARDRAIL", [
        ("Primary Activation KPI:", "Active-card reactivation % (`>$500` spend hurdle) & net-of-promo ROI vs `10%` randomized control."),
        ("Acquisition Budget Guardrail:", "Cap all promo + comms cost strictly `< $50` per reactivated account—never subsidize small `4.8-txn` habitual non-responders!"),
    ], accent=T.TEAL, body_size=10.1)
    T.add_callout(s, "TEAM 4 STRATEGIC LENS",
                  "Notice `$67.6K` income + `11.8%` default proves Dormants aren't risky—they simply parked Apex's plastic in a drawer while swiping a competitor's card!",
                  style="gold")
    T.add_footer(s, 23, 50, FOOTER_TAG)
    T.set_notes(s, "80:00–82:00 | Persona Playbook 4: Dormant / Low-Engagement",
                "Highlight why Dormants (`n=195`, `6.1%` util, `11.8%` default) represent safe sleeper upside: high credit headroom (`$67.6K` income), zero stress, and responsive to surgical `$500 -> $50` mobile-wallet triggers plus Day-90 non-responder cleanup.",
                "Point to the `$50` acquisition guardrail vs servicing cost savings.",
                "Why include mobile wallet provisioning (`Apple Pay / Google Pay`) right inside the reactivation message? (Winning mobile wallet default status locks in daily tap-to-pay velocity!)")

    # =========================================================================
    # SLIDE 24: Canonical Notebook 07 Post-Hoc Profiling & Ward Code
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HANDS-ON PYTHON • CELL 5–7", "Cross-Validating Ward Linkage & Post-Hoc Joining Target Outcomes", "CORE 24/35")
    T.add_code_panel(s, "Canonical Ward Agreement & Post-Hoc GoodBad Audit (Never Passed to Fit!)",
"""# 1. Cross-validate K-Means (K=4) against completely different Hierarchical Ward algorithm
agg4 = AgglomerativeClustering(n_clusters=4, linkage="ward")
d["ward_cluster"] = agg4.fit_predict(X_scaled)

print("K-Means ARI vs latent:", round(adjusted_rand_score(d["true_persona"], d["cluster_id"]), 4))  # 0.9915
print("Ward    ARI vs latent:", round(adjusted_rand_score(d["true_persona"], d["ward_cluster"]), 4))# 0.9794
print("Cross-Algorithm   ARI:", round(adjusted_rand_score(d["cluster_id"], d["ward_cluster"]), 4))# 0.9819

# 2. POST-HOC ONLY: Join hidden outcome GoodBad & Spend Pool AFTER clustering completes
summary = d.groupby("cluster_id").agg(
    n=("customer_id", "count"),
    inc_k=("annual_income_k", "mean"),
    spend=("spend_cap", "mean"),
    util=("credit_utilization_pct", "mean"),
    xb=("cross_border_pct", "mean"),
    default_pct=("GoodBad", lambda s: (1 - s.mean()) * 100),   # <-- Risk revealed post-hoc!
    spend_pool_M=("prev_quarter_spend", lambda s: s.sum() / 1e6),
).round(2)""",
        0.50, 1.24, 12.333, 4.68, code_size=9.1)
    T.add_callout(s, "LOOK AT THAT AUDIT SEPARATION",
                  "By inspecting `default_pct` strictly via `.groupby('cluster_id')` AFTER `.fit_predict`, we preserve pure unsupervised discovery AND quantify CRO risk instantly!",
                  style="teal")
    T.add_footer(s, 24, 50, FOOTER_TAG)
    T.set_notes(s, "82:00–85:00 | Code Clinic: Ward Validation & Post-Hoc Audit",
                "Confirm every student's Colab notebook displays `ARI 0.9915`, `Ward ARI 0.9794`, and the 4 clean post-hoc group averages before kicking off the 25-minute boardroom simulation.",
                "Point to the `lambda s: (1 - s.mean()) * 100` Default % calculation.",
                "Quick audit: why did `(1 - GoodBad.mean()) * 100` produce `74.7%` Default for High-Util? (Because `GoodBad = 1` means Good account and `0` means Bad/Default!)")

    # =========================================================================
    # SLIDE 25: 25-Min CMO × CRO Capstone Breakout Brief
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 3 • 25-MIN EXECUTIVE SIMULATION", "CMO & CRO Breakout Pitch Brief: 4 Required Pitch Pillars", "CAPSTONE", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_chevron_flow(s, [
        ("PHASE 1 (10 MIN)", "Breakout Squad\nDesign Sprint", "Teams 1–4 lock offer,\nKPI, CRO guardrail & A/B\ndrift trigger cleanly", T.NAVY, T.WHITE),
        ("PHASE 2 (60 SEC/TEAM)", "60-Second C-Suite\nBoardroom Pitch", "Concise quantitative brief:\nno generic fluff—every stat\nverified on seed=42", T.TEAL, T.WHITE),
        ("PHASE 3 (90 SEC/TEAM)", "90-Second CRO\nStress Challenge", "Facilitator acts as CRO\nauditing charge-off math\n& SR 11-7 fairness", T.RED, T.WHITE),
    ], top=1.24, height=1.65)
    T.add_panel_card(s, 0.50, 3.12, 6.00, 2.78, "FOUR MANDATORY PITCH DELIVERABLES", [
        ("1. Target Offer & Channel:", "Specific offer, reward economics, and digital/email/push channel matched to persona."),
        ("2. Primary Commercial KPI:", "Exact north-star lift metric (FX $, txn count, roll-rate $, reactivation %)."),
        ("3. Credit-Risk Guardrail:", "Concrete Mod 6 threshold (`p>=0.80`), cap freeze, or unit budget limit."),
        ("4. Experimental & MLOps Control:", "Explicit `10%` Champion–Challenger holdout + monthly `PSI > 0.25` retrain rule!"),
    ], accent=T.NAVY, body_size=9.5)
    T.add_panel_card(s, 6.83, 3.12, 6.00, 2.78, "BREAKOUT TEAM PERSONA ROSTER", [
        ("Team 1 — Affluent Travelers:", "`n=218 | $1.86M | $8,532 | 19.4% util | 32.8% XB | 7.3% def`"),
        ("Team 2 — Everyday Prime:", "`n=330 | $1.15M | $3,472 | 30.3% util | 6.7% XB | 23.3% def`"),
        ("Team 3 — High-Util Revolvers:", "`n=257 | $0.67M | $2,590 | 78.1% util | 3.1% XB | 74.7% def`"),
        ("Team 4 — Dormant / Low:", "`n=195 | $0.08M | $387 | 6.1% util | 1.2% XB | 11.8% def`"),
    ], accent=T.GOLD, body_size=9.5)
    T.add_callout(s, "CAPSTONE START CUE (START 10:00 TIMER)",
                  "Facilitator: launch a visible 10-minute prep timer now, visit Team 3 briefly to ensure they don't pitch rewards, then gavel promptly into 4 crisp pitches!",
                  style="gold")
    T.add_footer(s, 25, 50, FOOTER_TAG)
    T.set_notes(s, "85:00–95:00 | Capstone Breakout Simulation Kickoff",
                "Read the rules crisply: 10 minutes preparation in breakout rooms, strictly timed 60-second pitches per team, followed by 90 seconds of tough CRO Q&A. Emphasize that Teams 1–4 MUST cover all 4 numbered pillars on the left card!",
                "Keep Slides 19–23 open in participant workbooks while timer runs.",
                "CRO Stress-Test Prompt during Q&A: 'If holiday inflation pushes utilization up 12 points next quarter, how fast does your campaign shut off?' (`Monthly PSI > 0.25 + Mod 6 score check!`)")

    # =========================================================================
    # SLIDE 26: Facilitator 20-Point Pitch Scoring Rubric
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CAPSTONE EVALUATION • 20-POINT MATRIX", "Facilitator 20-Point Executive Pitch Scoring Rubric (4 × 5 Pts)", "RUBRIC", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Evaluation Criterion", "Exemplary (5 Points)", "Proficient (3–4 Points)", "Needs Coaching (1–2 Points)"],
        [
            ["1. Data Grounding\n(5 pts)", "Cites exact spend pool, utilization, XB%, and post-hoc default rate accurately.", "References general persona traits with minor rounding omissions.", "Ignores quantitative centroid metrics or misreads default risk."],
            ["2. Commercial Offer Fit\n(5 pts)", "Offer, digital channel, and reward budget fit segment economics crisply.", "Reasonable offer idea but generic copy or unclear unit budget.", "Generic one-size-fits-all blast (e.g., 2% cashback to everyone!)."],
            ["3. Risk & SR 11-7\nGuardrail (5 pts)", "Integrates Mod 6 cutoff (`p>=0.80`), adverse-action fairness, stops P&L self-sabotage.", "Mentions credit risk qualitatively without operational gate.", "Stimulates spend on `74.7%`-default Revolvers or omits risk guard!"],
            ["4. Measurement &\nDrift Control (5 pts)", "Specifies primary KPI, `10%` randomized control & monthly `PSI > 0.25` trigger.", "Mentions KPI and A/B test but omits PSI drift governance.", "Relies on naive 'before vs after' spend with zero holdout group."],
        ],
        left=0.50, top=1.24, width=12.333, height=4.68, col_widths=[2.15, 3.60, 3.25, 3.333], font_size=9.1,
        cell_fills={(r, 1): (T.RGBColor(0xEC, 0xFD, 0xF5), T.NAVY_DARK, False) for r in range(4)} | {(2, 3): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_callout(s, "EXECUTIVE BENCHMARK BAR (>= 16/20 PASS)",
                  "High-performing analytics squads score 17–20/20 by integrating exact Mod 6 risk gates AND Mod 7 monthly PSI drift triggers directly inside Marketing proposals!",
                  style="teal")
    T.add_footer(s, 26, 50, FOOTER_TAG)
    T.set_notes(s, "95:00–98:00 | Capstone Scoring Rubric & Debrief",
                "Score all 4 breakout pitches live using this transparent 20-point rubric (`Mod7_Capstone_Brief_Rubric.docx`). Praise teams that bring numeric unit economics (`<$50 CAC`, `$5K charge-off defense`) and flag naive 'before vs after' comparisons immediately.",
                "Highlight Criterion 3 & 4—the two places even senior analysts slip without MLOps discipline.",
                "What made the top-scoring pitch today executive-ready for Apex's Board? (Tight data grounding + built-in downside risk guardrail!)")

    # =========================================================================
    # SLIDE 27: Block 4 — CRISP-DM Phase 6: Monthly PSI Feature Drift
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BLOCK 4 • CRISP-DM PHASE 6 DEPLOYMENT", "Production Governance: Monthly Population Stability Index (PSI)", "CORE 27/35")
    psi_cards = [
        ("PSI < 0.10", "GREEN: STABLE BASELINE", "Production distributions align closely with training cohort (`seed=42`).\nAction: Keep champion K=4 centroids & Logistic scorecard live.", T.TEAL),
        ("0.10 ≤ PSI ≤ 0.25", "AMBER: MODERATE DRIFT", "Macro shifts (holiday spend spikes, gentle rate changes) nudging inputs.\nAction: Increase review cadence, investigate feature driver deciles.", T.GOLD),
        ("PSI > 0.25", "RED: SEVERE DRIFT ALERT!", "Structural shock (recession, credit crunch, major underwriting policy change)!\nAction: Freeze automated decisions & trigger immediate model retraining!", T.RED),
    ]
    for i, (rng, title, body, acc) in enumerate(psi_cards):
        T.add_kpi_card(s, 0.50 + i * 4.18, 1.24, 3.97, 1.55, rng, title.split(":")[0], title.split(":")[1].strip(), accent=acc)
        T.add_panel_card(s, 0.50 + i * 4.18, 2.98, 3.97, 2.90, "OPERATIONAL RUNBOOK", [body], accent=acc, body_size=10.2)
    T.add_callout(s, "BANKING AUDIT RULE (OCC SR 11-7 MANDATE)",
                  "Models decay quietly when unemployment rises or card pricing shifts! Monthly automated PSI checks turn silent drift into audible `> 0.25` retrain alarms!",
                  style="red")
    T.add_footer(s, 27, 50, FOOTER_TAG)
    T.set_notes(s, "98:00–102:00 | Monthly PSI Feature Drift Governance",
                "Transition into CRISP-DM Phase 6 (Deployment & Monitoring). In regulated banking under SR 11-7, deploying a great `0.8463 AUC` or `0.5794 Silhouette` model is only half the job. Every month we monitor Population Stability Index across key inputs (`credit_utilization_pct`, `prev_quarter_spend`, `annual_income_k`): `< 0.10` = Green, `0.10–0.25` = Amber Watch, `> 0.25` = Red Mandatory Retrain!",
                "Point sequentially across Green (`<0.10`), Amber (`0.10–0.25`), and Red (`>0.25`).",
                "Notice: does computing PSI require waiting 90 days for charge-off labels `y` to mature? (NO—feature PSI catches distribution shifts on Day 30 BEFORE defaults even happen!)")

    # =========================================================================
    # SLIDE 28: Monthly PSI Trajectory & 10% Champion-Challenger Visual
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MLOPS IN PRACTICE • VISUAL EVIDENCE", "Tracking Monthly PSI Creep (0.03 → 0.31!) & Measuring 10% Holdout Lift", "CORE 28/35")
    T.add_fitted_picture(s, f"{CH}/mod7_psi_and_ab_mlops.png", 0.50, 1.22, 12.333, 4.72)
    T.add_callout(s, "WHY PSI + HOLDOUTS MUST RUN TOGETHER",
                  "PSI flags when macro shift breaks model assumptions (`0.31 Red Trigger` in Month 4), while `90% vs 10%` randomized holdouts measure true causal campaign dollars!",
                  style="navy")
    T.add_footer(s, 28, 50, FOOTER_TAG)
    T.set_notes(s, "102:00–105:00 | PSI Monitoring & Champion–Challenger Lift Visual",
                "Show both MLOps halves together: on the left, watching PSI escalate cleanly from `0.03` baseline through `0.16` Amber Watch up to `0.31` Red Alert; on the right, measuring exact incremental spend lift (`+$535/acct` vs matched `10%` control arm).",
                "Compare Month 3 Amber (`0.16`) vs Month 4 Red (`0.31 > 0.25`).",
                "Why did Month 4 (`0.31`) mandate pausing old campaigns and refitting K-Means? (Cardholder income/utilization shifts rewrote cluster boundaries!)")

    # =========================================================================
    # SLIDE 29: Why 10% Champion-Challenger Beats Naive Before/After
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CAUSAL MEASUREMENT • ZERO ILLUSIONS", "10% Champion–Challenger Control vs. Naive 'Before vs. After' Trap", "CORE 29/35")
    T.add_styled_table(s,
        ["Measurement Method", "How Campaign Success Is Claimed", "Hidden Statistical Flaw / Governance Grade"],
        [
            ["Naive Before vs. After\n(REJECTED!)", "Compare treated Q4 spend (`$5,245`) vs same customers' Q3 (`$4,710`).", "FATAL FLAW: Confounds Black Friday seasonality & inflation with promo ROI!"],
            ["Cherry-Picked Responders\n(REJECTED!)", "Report spend only among accounts who clicked the email.", "SELECTION BIAS: Best spenders naturally open travel emails even unprompted!"],
            ["10% Randomized Holdout\n(APEX GOLD STANDARD)", "Randomly freeze `10%` inside each Persona (`~22 Affluent, ~33 Everyday, ~20 Dormant`) to receive ZERO campaign; route `90%` to challenger.", "UNBIASED CAUSAL PROOF: Holdout absorbs macro weather, holidays & organic spend!"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.68, col_widths=[2.65, 4.75, 4.933], font_size=9.5,
        cell_fills={(0, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True), (1, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True), (2, 2): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True)}
    )
    T.add_callout(s, "STRATIFIED RANDOMIZATION MANDATE",
                  "Randomize the `10%` control strictly INSIDE each `K=4` cluster stratum so Control retains exact `21.8% / 33.0% / 25.7% / 19.5%` persona balance!",
                  style="gold")
    T.add_footer(s, 29, 50, FOOTER_TAG)
    T.set_notes(s, "105:00–108:00 | Champion–Challenger Experimental Discipline",
                "Hammer home Criterion 4 of the Capstone Rubric: why a naive 'before vs after' Q3-to-Q4 spend boost makes executives laugh in Q4 holiday season! Only keeping a clean `10%` randomized Champion–Challenger holdout (`90%` treatment vs `10%` baseline) proves incremental lift causally.",
                "Contrast Row 1 red flaw against Row 3 green Champion–Challenger design.",
                "What if your `10%` holdout cohort spent `$4,710` while your `90%` treatment spent `$4,740` (`+$30`), yet promos cost `$50` per card? (Kill the campaign—negative net ROI of `-$20`/acct even though raw spend rose!)")

    # =========================================================================
    # SLIDE 30: End-to-End 16-Hour Program Synthesis (Modules 1 to 7)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "FULL-PROGRAM SYNTHESIS • CRISP-DM END-TO-END", "16 Hours From Four-Party Economics to Production Analytics Platform", "CORE 30/35")
    T.add_styled_table(s,
        ["Module", "Hours", "CRISP-DM Focus & Technical Milestone", "Canonical Verified Single-Source Metric"],
        [
            ["Mod 1", "1–2", "Business Understanding: Visa 4-Party Economics & Tier Map", "$3,850,911.53 spend | $71.2K fee | $270,270/default"],
            ["Mod 2", "3–4", "Data Understanding: Pandas Merges, 9 NaNs, Seaborn Charts", "1,000 → 996 inner-join drop | Platinum 41.57% def"],
            ["Mod 3", "5–6", "Descriptive Stats: Right Skew, Correlations & Collinearity", "Mean $3,851 vs Med $2,964 | r = -0.559 / +0.999"],
            ["Mod 4", "7–8", "Data Prep: Median Imp, P99 Winsor, χ² & Scaling Pipelines", "26.83% preserved | $13,899 P99 | A34 χ²=38.53, V=0.196"],
            ["Mod 5", "9–10", "Regression (CFO Spend Forecast, 80/20 n=200)", "Lasso (α=25) R²=0.9811, RMSE=$447 (VIF=14.17 cured!)"],
            ["Mod 6", "11–14", "Classification & Governance (CRO Default Risk, 75/25 n=250)", "LogReg AUC 0.8463 | p≥0.80 -49% Loss | RF 82.0%"],
            ["Mod 7", "15–16", "Unsupervised Clustering, Capstone & Phase 6 Monitoring", "K=4 Sil=0.5794 | ARI=0.9915 | PSI & 10% Holdout"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.70, col_widths=[1.00, 0.85, 5.45, 5.033], font_size=9.0,
        cell_fills={(6, c): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True) for c in range(4)}
    )
    T.add_callout(s, "EVERY SINGLE MODULE CONNECTS ON ONE SHARED DATASET",
                  "`load_visa_apex_data(seed=42)` carried every learner from raw CSV inspection to CFO forecasting, CRO regulated thresholds, CMO personas & MLOps controls!",
                  style="navy")
    T.add_footer(s, 30, 50, FOOTER_TAG)
    T.set_notes(s, "108:00–111:00 | End-to-End 16-Hour Program Synthesis",
                "Step back and celebrate the entire 16-hour journey! Every number across Modules 1–7 ties mathematically back to the exact `1,000` Visa × Apex accounts.",
                "Scan bottom-to-top showing how Module 4's `$13,899` winsorization fed Module 5 Lasso (`$447` RMSE), Module 6 Risk (`0.8463` AUC), and Module 7 Personas (`ARI = 0.9915`).",
                "Looking back over all 16 hours, which single business lesson surprised you most—P99 vs IQR deleting Infinite VIPs, threshold `0.80` cutting loss 49%, or K=4 unearthing 74.7% Revolvers without labels?")

    # =========================================================================
    # SLIDE 31: Exam Checkpoint Q28 — Unsupervised Zero-Label Framing
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION PREP • EXAM QUESTION Q28", "Exam Checkpoint Q28: Identifying True Unsupervised Clustering & Objective", "EXAM Q28", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 12.333, 2.25, "QUESTION Q28 STEM (29Q CERTIFICATION BANK)", [
        ("Scenario:", "Apex's CMO team runs K-Means on `X_scaled` (`spend_cap, credit_utilization_pct, cross_border_pct, annual_income_k, total_txn_count_qtr`) dropping `GoodBad` and `next_quarter_spend` completely during training. Which learning type & loss function apply?")
    ], accent=T.NAVY, body_size=11.0)
    T.add_panel_card(s, 0.50, 3.68, 6.00, 2.20, "CANONICAL VERIFIED ANSWER (Q28)", [
        ("Correct Choice:", "Unsupervised Learning (`ZERO` target labels `y` passed to `.fit()`) minimizing Within-Cluster Sum of Squares / Inertia (`1,828 → 673` at `K=4`) after mandatory `StandardScaler`!"),
    ], accent=T.TEAL, body_size=10.3)
    T.add_panel_card(s, 6.83, 3.68, 6.00, 2.20, "COMMON EXAM DISTRACTORS TO REJECT", [
        ("Trap 1:", "'Supervised because `true_persona` exists in CSV' → FALSE (`true_persona` is quarantined strictly post-hoc!)."),
        ("Trap 2:", "'Minimizes R² / Log-Loss' → FALSE (those require labeled `y` targets!)."),
    ], accent=T.RED, body_size=10.0)
    T.add_callout(s, "28 / 29 EXAM QUESTIONS MASTERED",
                  "Whenever you spot `.fit(X_scaled)` with zero `y`, no train/test target split, and Euclidean distance → immediately lock Unsupervised Inertia minimization!",
                  style="gold")
    T.add_footer(s, 31, 50, FOOTER_TAG)
    T.set_notes(s, "111:00–113:00 | Certification Checkpoint Q28",
                "Walk cohorts cleanly through Exam Question Q28: confirm why excluding `GoodBad`, `next_quarter_spend`, and `true_persona` during `.fit()` defines strict Unsupervised Learning minimizing Within-Cluster Inertia (`1,828 → 673`).",
                "Contrast the green teal answer box against the two red distractors.",
                "Pause and poll: if you accidentally included `GoodBad` inside `X_scaled`, why would Q28 immediately invalidate your production deployment? (New applicants don't have known 12-month default labels yet!)")

    # =========================================================================
    # SLIDE 32: Exam Checkpoint Q29 — Silhouette Score & Multi-Metric Choice
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "CERTIFICATION PREP • EXAM QUESTION Q29", "Exam Checkpoint Q29: Evaluating Unsupervised Clusters Without Labels", "EXAM Q29", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 12.333, 2.25, "QUESTION Q29 STEM (FINAL CERTIFICATION QUESTION!)", [
        ("Scenario:", "Without consulting any held-out ground-truth segment labels, which metric directly quantifies cluster cohesion vs separation across `K=2..8` (`0.5794` at `K=4`), and why shouldn't we pick `K=2` even at `0.623`?")
    ], accent=T.NAVY, body_size=11.0)
    T.add_panel_card(s, 0.50, 3.68, 6.00, 2.20, "CANONICAL VERIFIED ANSWER (Q29)", [
        ("Correct Metric:", "Silhouette Score (`[-1, +1]`, `0.5794` at `K=4`) paired with Elbow WCSS (`1,828 → 673`)! Reject `K=2 (0.623)` because it merges `74.7%` default Revolvers with `11.8%` Dormants!"),
    ], accent=T.TEAL, body_size=10.1)
    T.add_panel_card(s, 6.83, 3.68, 6.00, 2.20, "EXAM DISTRACTOR CHECK", [
        ("Trap 1:", "'Use Test ROC-AUC (`0.8463`)' → FALSE (Classification metric, impossible without binary `y` labels!)."),
        ("Trap 2:", "'Use Adjusted Rand Index (`0.9915`) to choose K in unlabeled production' → FALSE (`ARI` requires known ground-truth labels!)."),
    ], accent=T.RED, body_size=10.0)
    T.add_callout(s, "29 / 29 = 100% CERTIFICATION BANK COVERED!",
                  "Distinguish crisp roles: Silhouette & Elbow pick `K` without labels; ARI (`0.9915` / `Ward 0.9794`) only checks post-hoc agreement against reference labels!",
                  style="teal")
    T.add_footer(s, 32, 50, FOOTER_TAG)
    T.set_notes(s, "113:00–115:00 | Certification Checkpoint Q29 (29/29 Complete!)",
                "Close out Q29 cleanly—making every single question Q1 through Q29 100% verified! Point out Trap 2 especially: students sometimes confuse internal Silhouette (no labels) with external ARI (needs ground-truth reference labels or comparing two clusterings!).",
                "Highlight both green Silhouette/Elbow roles and Trap 2's red warning.",
                "Which metric CAN compare K-Means vs Ward Agglomerative WITHOUT needing ground-truth `true_persona`? (ARI between `km_labels` and `ward_labels` = `0.9819`—cross-algorithm consensus!)")

    # =========================================================================
    # SLIDE 33: Complete 29/29 Exam Readiness Audit Matrix
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "FINAL EXAM READINESS • 29Q BANK COVERAGE", "Complete Certification Readiness Matrix: All 29 Questions Mapped", "CORE 33/35")
    T.add_styled_table(s,
        ["Module", "Exam Questions", "High-Yield Canonical Concept & Numeric Anchor Verified"],
        [
            ["Mod 1", "Q1 – Q4 (4 Qs)", "4-Party fees ($3.85M / 1.85% = $71.2K), Asymmetric FP $5,000 vs FN $150 ($270,270 break-even), Platinum 41.57% hotspot"],
            ["Mod 2", "Q5 – Q8 (4 Qs)", "df.shape (1000,16), 9 NaNs (0.9% float upcast), Left vs Inner join (1000 → 996 preserving 4 dormants)"],
            ["Mod 3", "Q9 – Q12 (4 Qs)", "Right skew 2.515 (Mean $3,851 > Med $2,964), Util vs GoodBad r=-0.559, Collinearity r=0.999"],
            ["Mod 4", "Q13 – Q17 (5 Qs)", "Median imputation (26.83% preserved), P99 $13,899 saves Infinite VIPs vs IQR $7,763, χ²=38.53 (V=0.196), Pipeline zero leakage"],
            ["Mod 5", "Q18 – Q23 (6 Qs)", "R² 0.7643 → 0.9452 → Lasso 0.9811 (RMSE $447), VIF 14.17 redundancy, L1 α=25 sparsity, MAE/WAPE vs MAPE"],
            ["Mod 6", "Q24 – Q27 (4 Qs)", "LogReg Sigmoid (AUC 0.8463), p≥0.80 cuts loss 49% ($133K→$67.6K), Unpruned DT d=15 shock (100%→70.8%), RF 200 trees 82.0%"],
            ["Mod 7", "Q28 – Q29 (2 Qs)", "Unsupervised zero-label WCSS (1,828→673), Sil=0.5794, ARI=0.9915, Ward=0.9794, PSI & 10% Holdout Control"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.68, col_widths=[1.05, 1.85, 9.433], font_size=9.1,
        cell_fills={(6, c): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True) for c in range(3)}
    )
    T.add_callout(s, "29 OF 29 QUESTIONS VERIFIED ON SEED=42 SINGLE SOURCE OF TRUTH",
                  "Learners reviewing `29Q_Certification_Bank.docx` alongside all 7 Colab notebooks & slide decks have zero ambiguity on any numeric or governance rule!",
                  style="gold")
    T.add_footer(s, 33, 50, FOOTER_TAG)
    T.set_notes(s, "115:00–117:00 | 29/29 Certification Readiness Audit",
                "Display this single master revision cheat-sheet covering every question Q1–Q29 across all 7 modules before closing out live troubleshooting and exam logistics.",
                "Pause 20 seconds so participants can bookmark this summary table before the exam.",
                "Does anyone want a 30-second recap on any row from Mod 1 through Mod 7 before we review Lab 07 pitfalls?")

    # =========================================================================
    # SLIDE 34: Common Module 7 Troubleshooting & Pitfall Checklist
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "LAB TROUBLESHOOTING • ONBOARDING KIT", "Three Module 7 Clustering Bugs That Break Cohort Outputs", "CORE 34/35")
    traps = [
        ("BUG 1: FORGETTING StandardScaler", "Symptom: ARI drops to ~0.548; Dormant & Revolver merge arbitrarily.", "Fix: Always `X_sc = StandardScaler().fit_transform(d[features])` BEFORE passing into KMeans/PCA/Ward!"),
        ("BUG 2: LEAKING `GoodBad` INTO FIT", "Symptom: Clusters align with outcomes artificially—production scoring breaks because prospects lack outcome labels!", "Fix: Quarantine `GoodBad`, `next_quarter_spend`, and `true_persona` strictly for `.groupby` post-hoc audits!"),
        ("BUG 3: HARDCODING CLUSTER IDs `0..3`", "Symptom: On Q4 data or different seeds, Cluster 0 suddenly flips from Affluent to Dormant—firing VIP rewards at low-spend cards!", "Fix: NEVER label `0=Affluent` statically! Assign names dynamically via Centroid Rule Mapping (Slide 41 code)!"),
    ]
    for i, (t_title, sym, fix) in enumerate(traps):
        T.add_panel_card(s, 0.50 + i * 4.18, 1.25, 3.97, 4.65, t_title, [("Failure Symptom:", sym), ("Production Fix:", fix)], accent=[T.RED, T.GOLD, T.NAVY][i], body_size=10.1)
    T.add_callout(s, "NUMBERING ARBITRARINESS WARNING (EXCELLENT INTERVIEW CHECK)",
                  "Cluster IDs `0, 1, 2, 3` are arbitrary seed-dependent integers! Always map IDs to business Personas by inspecting centroid averages (`Spend, Util, XB`)!",
                  style="red")
    T.add_footer(s, 34, 50, FOOTER_TAG)
    T.set_notes(s, "117:00–119:00 | Three Critical Module 7 Lab & Production Bugs",
                "Leave cohorts with the 3 most common unsupervised production failures—especially Bug 3! If a production MLOps retrain swaps Cluster 0 and Cluster 2 integer IDs, hardcoding `if cluster == 0: send_vip_lounge()` would mail VIP lounges to High-Util Revolvers! Always map via centroid rules.",
                "Highlight Bug 3 (`Hardcoding IDs 0..3`).",
                "If a teammate re-runs KMeans with `random_state=99` and sees their High-Util cluster labeled `#1` instead of `#2`, did the clusters change mathematically? (No—Permutation invariance! Only arbitrary integer labels flipped!)")

    # =========================================================================
    # SLIDE 35: Final Program Graduation & Certification Next Steps
    # =========================================================================
    s = T.add_blank_slide(prs)
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = T.NAVY_DARK
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    bar.fill.solid(); bar.fill.fore_color.rgb = T.GOLD; bar.line.fill.background()

    tb = s.shapes.add_textbox(Inches(0.75), Inches(0.72), Inches(11.8), Inches(0.42))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "VISA × APEX NATIONAL BANK  •  16-HOUR PROGRAM COMPLETION & CERTIFICATION"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.75), Inches(1.26), Inches(11.8), Inches(1.30))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Graduation: From Analytics Concepts\nto Regulated Enterprise Banking Impact"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(32); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    steps = [
        ("1. CERTIFICATION EXAM", "Complete the 29-Question Enterprise Certification Exam (`29Q_Certification_Bank` / LMS; recommended pass bar `>= 80%` = `24/29`).", T.TEAL),
        ("2. MONDAY PRODUCTION HABITS", "Enforce `Pipeline` fit isolation, P99 tier-aware winsorization, P&L threshold sweeps (`0.80`), ECOA SHAP notices & SR 11-7 conceptual docs.", T.GOLD),
        ("3. PHASE 6 CONTINUOUS LOOP", "Automate Monthly PSI (`<0.10 / 0.10–0.25 / >0.25`) + randomized `10%` Champion–Challenger holdouts across all future CMO & CRO campaigns.", T.RED),
    ]
    for i, (st, sd, ac) in enumerate(steps):
        T.add_panel_card(s, 0.75 + i * 4.02, 3.00, 3.80, 2.55, st, [sd],
                         accent=ac, bg=T.RGBColor(0x22, 0x29, 0x7A), title_color=T.GOLD, body_size=10.2)
        for shp in list(s.shapes)[-1:]:
            if shp.has_text_frame:
                for p in shp.text_frame.paragraphs[1:]:
                    for run in p.runs:
                        run.font.color.rgb = T.WHITE

    T.add_callout(s, "CONGRATULATIONS, APEX ANALYTICS COHORT!",
                  "All 7 interactive Colab notebooks, textbooks, 350 slides, and MLOps runbooks remain yours inside the shared Visa × Apex Google Drive portal!",
                  style="gold", left=0.75, top=5.85, width=11.82, height=0.82)
    tb_f = s.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(11.8), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = f"Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  {FOOTER_TAG}  •  Slide 35 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "119:00–120:00 | Program Graduation & Certification Instructions",
                "Congratulate the entire cohort on finishing 16 intensive hours covering every link in CRISP-DM—from Visa Four-Party economics through Lasso forecasting, CRO cost-sensitive classification, and CMO behavioral segmentation! Share LMS login details for the 29-Question Certification Exam and remind facilitators that Slides 36–50 hold 15 additional buffer deep dives.",
                "Display LMS Exam link & passing bar clearly.",
                "What is the #1 technique from these 16 hours you are taking back to your live desk tomorrow morning?")
