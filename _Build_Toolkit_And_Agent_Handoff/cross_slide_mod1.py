# -*- coding: utf-8 -*-
"""Module 1 cross-slide 'Why This Choice vs. Rejected Alternatives' upgrades."""

# Exact substring replacements inside Mod1_50Slides (page_num -> [(old_exact, new_exact), ...])
MOD1_BODY_PATCHES = {
    1: [
        (
            "Zero toy iris/housing datasets: all 16 hours solve CFO Spend Growth, CRO Default Loss ($5,000 FP vs. $150 FN), and CMO Persona Discovery on ONE unified NovaPay × Apex National Bank portfolio.",
            "Unlike disconnected toy iris/housing demos, all 16 hours solve CFO Spend Growth, CRO Default Loss ($5,000 FP vs. $150 FN), and CMO Personas on ONE unified NovaPay × Apex portfolio.",
        )
    ],
    2: [
        (
            "Scenario & Mandates (S2) → 4-Table Schema (S6–S7) → Four-Party P&L & Tiers (S8–S14) → Live Lab 01 (S29–S32) → Boardroom Debates (S37–S43).",
            "Scenario & Metric Choices (S2) → Schema (S6–S7) → P&L & Tiers (S8–S14) → Framing Matrix (S26–S28) → Lab 01 (S29–S32) → Debates (S37–S43).",
        )
    ],
    3: [
        (
            "Module 1 directly anchors Competencies Q01 (Descriptive vs. Predictive Analytics) and Q02 (Probabilistic Uncertainty & Real-World Applications) in the 29-Question Certification Exam.",
            "Unlike classes that fit sklearn in Minute 5, locking economics, CRISP-DM, and framing first prevents wrong loss metrics and secures Certification Q01–Q02 immediately.",
        )
    ],
    4: [
        (
            "Every module shares ONE deterministic engine — load_novapay_apex_data(seed=42). You can launch any notebook standalone without broken CSV paths while tracking the exact same 1,000 Apex cardholders.",
            "Why 6 hours of Pandas & EDA before ML? Jumping straight to sklearn on uncleaned feeds fails—deterministic seed=42 reconciles all 7 modules cleanly without brittle CSV paths.",
        )
    ],
    5: [
        (
            "Zoom your browser to 125%–135% and collapse the Colab left file drawer so remote participants can read every table and matplotlib annotation cleanly on 13-inch laptops.",
            "Unlike fragile local Conda installs or external CSV links that stall cohorts, browser Colab/JupyterLite seed=42 guarantees exact dollar parity—zoom 125%–135% and collapse the sidebar.",
        )
    ],
    6: [
        (
            "Three columns (next_quarter_spend, GoodBad, true_persona) are NEVER predictors! Feeding next_quarter_spend into current risk models creates fatal look-ahead bias.",
            "Three target columns (next_quarter_spend, GoodBad, true_persona) are NEVER predictors—including them yields fake 99% validation accuracy that collapses on live Day-0 applicants.",
        )
    ],
    8: [
        (
            "NovaPay provides the global network rails and advisory intelligence, while Apex National Bank owns the credit underwriting balance sheet. Models must serve BOTH revenue growth and loss containment.",
            "Unlike closed-loop issuers, NovaPay runs network rails while Apex absorbs balance-sheet defaults—so optimizing raw swipe volume without loss containment bleeds issuer capital.",
        )
    ],
    9: [
        (
            "Growth at the portfolio top line often masks concentrated segment credit stress underneath. Never present a rising revenue line chart without pairing it with default-rate diagnostics.",
            "Mean spend ($3,850.91) sits $887 above Median ($2,963.57)—relying on portfolio averages or top-line growth alone hides the 30.80% cohort default risk underneath.",
        )
    ],
    11: [
        (
            "Treating all 1,000 cards identically destroys value: blunt spend caps alienate NovaPay Infinite VIPs, while unchecked Platinum limits bleed principal.",
            "A single portfolio average fails both extremes: blunt spend caps alienate NovaPay Infinite VIPs (6.87% def), while unchecked Platinum limits (41.57% def) bleed principal.",
        )
    ],
    12: [
        (
            "This dual-axis bar + line graphic is generated automatically by Cell 4 of 01_Intro_NovaPay_Apex_Blueprint.ipynb—confirming exact visual parity on every learner laptop.",
            "Card_tier alone misses 58.4% healthy Platinum payers vs 41.6% defaulters—that within-tier gap explains why Module 6 scores account-level utilization instead of banning tiers.",
        )
    ],
    13: [
        (
            "High-level portfolio averages hide Pareto skew: solving just Platinum + Classic underwriting risk addresses over four-fifths of Apex National Bank's total credit losses.",
            "Portfolio averages obscure Pareto skew: Platinum + Classic represent 61% of cards yet drive 81.2% of defaults (250/308), making targeted CRO triage superior to blanket cuts.",
        )
    ],
    14: [
        (
            "Groceries leads quarterly transaction volume at $131,573.26 (1,511 txns), followed by Dining ($117,365.86), E-Commerce ($111,008.96), Travel & Airlines ($75,098.47), Fuel ($60,991.42), and Luxury Retail ($30,367.79).",
            "Groceries leads ($131.6K), yet 4 dormant cards log zero Q1 swipes—default inner joins silently shrink 1,000 accounts to 996 instead of preserving all cards via how='left'.",
        )
    ],
    16: [
        (
            "Every modeling engagement starts with Descriptive ground truth—if Finance and Risk disagree on the baseline, the model fails in committee.",
            "Descriptive KPIs align Finance and Risk on closed ledgers, yet unlike Predictive models, averages ($3,850.91) mislead Marketing when +2.515 skew lifts them $887 above Median.",
        )
    ],
    17: [
        (
            "Diagnostic EDA prevents garbage-in/garbage-out: 40%–50% of real banking data science happens right here in CRISP-DM Phases 2–3.",
            "Diagnostic EDA uncovers drivers like utilization (r = -0.559) and CreditHistory (χ² = 38.53), yet association is not standalone causation and cannot replace holdout modeling.",
        )
    ],
    19: [
        (
            "Two non-negotiable truths: (1) Predictive analytics forecasts future outcomes/trends (NOT describing past data), and (2) It NEVER tells you what will surely happen in the future.",
            "Predictive models forecast uncertain future outcomes (never past ledgers) and output probabilities rather than guarantees—making RMSE and ROC-AUC essential over raw certainty.",
        )
    ],
    20: [
        (
            "Never present a single point forecast ($4,250) to a CFO without an error margin (RMSE $447 / MAPE 10.76%), and never present a credit decision without probability calibration.",
            "Why reject naked point promises like $4,250? Even at r=0.9718, real cards swing ±$900—CFOs require RMSE ($447) + WAPE (7.31%) error bounds instead of false precision.",
        )
    ],
    21: [
        (
            "Weather forecasts, investment portfolio development, AND translating voice-to-text for mobile messaging are ALL recognized applications of Predictive Analytics ('All of the mentioned applications').",
            "Unlike BI summaries of closed ledgers, weather, portfolios, and voice-to-text all estimate uncertain outcomes from features—confirming Bank Q6 Option D over narrow ML myths.",
        )
    ],
    22: [
        (
            "Prescriptive Analytics closes the last mile of P&L impact—turning Python predictions into automated credit policies and Champion–Challenger A/B campaigns.",
            "Sklearn's blind 0.50 cutoff ignores $5,000 vs $150 asymmetry; Prescriptive policy lifts the gate to P(Good)>=0.80, slashing loss 53.0% rather than treating errors equally.",
        )
    ],
    24: [
        (
            "Federal Reserve SR 11-7 model risk management maps directly onto CRISP-DM Phases 1, 5, and 6—requiring conceptual soundness, holdout testing, and ongoing PSI drift monitoring.",
            "Unlike ad-hoc Kaggle scripts that fit on full data and celebrate train scores, CRISP-DM enforces Phases 1, 5, and 6—delivering SR 11-7 soundness, holdout checks, and PSI gates.",
        )
    ],
    26: [
        (
            "Target Type decides Algorithm Family: Continuous USD -> Regression | Discrete Class (0/1) -> Classification | No Target Label -> Clustering.",
            "Target scale picks BOTH paradigm AND metric—Regression uses RMSE/WAPE (not Accuracy), Classification uses ROC-AUC/Loss (not R²), and Clustering uses Silhouette+ARI (not Inertia alone).",
        )
    ],
    27: [
        ("R², RMSE, MAE, MAPE", "R², RMSE, WAPE (beats raw R² bloat & $0 MAPE)"),
        ("Confusion Matrix, Recall, AUC", "ROC-AUC, Bad Recall, Loss (beats blind Accuracy)"),
        ("Elbow SSE, Silhouette, ARI", "Elbow+CH, Sil, ARI (beats raw Inertia & K=2)"),
        ("MODULE 5 DATA HYGIENE PREVIEW:", "METRIC SELECTION CONTRACT:"),
        (
            "Notice Pillar 1 specifies next_quarter_spend > $0 (min = $570.39). Why? Because MAPE divides by actual y—meaning $0 dormant accounts break MAPE with division-by-zero infinity (switch to WAPE)!",
            "Pair RMSE+WAPE (beats $0-card MAPE crashes & raw R²), ROC-AUC+$5K/$150 Loss (beats blind Accuracy), and Elbow+CH+Silhouette+ARI (beats raw Inertia & K=2 merges)!",
        ),
    ],
    28: [
        (
            "Watch for prompts grouping Age, Income, Petroleum Price, and 'Is this document about science?'—ONLY the science document is Classification because Yes/No is discrete rather than continuous!",
            "Age/Income/Fuel are continuous (Regression + RMSE, rather than Accuracy), whereas 'Is doc science?' is binary (Classification + AUC/F1)—never pick models by topic keyword alone!",
        )
    ],
    29: [
        (
            "Every learner MUST verify '(Missing: 9)' and '1,000 rows x 16 columns' in Cell 1 before moving to Cell 3—this guarantees zero environment drift across the entire cohort.",
            "Why lock default_rng(42) instead of unseeded draws? Unseeded splits drift across laptops, whereas seed=42 guarantees Missing: 9 and $3,850,911.53 parity for SR 11-7 replay.",
        )
    ],
    30: [
        (
            "Notice .reindex(tier_order): Pandas groupby() sorts alphabetically (Classic → Infinite → Platinum → Signature) unless you explicitly enforce business hierarchy!",
            "Default groupby() sorts alphabetically (Classic → Infinite → Platinum → Signature) instead of credit order—chaining .reindex(tier_order) and 1 - mean(GoodBad) keeps reporting exact.",
        )
    ],
    32: [
        (
            "Give learners 3 minutes to compute Requests 1–3 independently before scrolling down to the reference solution. Verify everyone hits exactly 14.22% and Groceries ($131,573.26).",
            "Request A (Dining $117,365.86) sums past ledgers with zero ML, unlike Requests B (continuous Regression) and C (binary Classification)—verify 14.22% cross-border after 3 minutes.",
        )
    ],
    33: [
        (
            "A model that achieves 92% accuracy via target leakage or violates fair-lending explainability rules is WORSE than useless—it exposes Apex National Bank to regulatory enforcement.",
            "A 92% accuracy score achieved via target leakage or opaque proxies fails SR 11-7 and ECOA—defensible economics (LogReg AUC 0.8478) always beats fragile accuracy.",
        )
    ],
    34: [
        (
            "Passing requires >= 80% (24 / 29 correct) in 35 minutes at the end of Module 7. Mastering Module 1 locks in 2 foundational points immediately.",
            "Eliminate MCQ traps cleanly: Q01 Option B describes past data (Descriptive, rather than Predictive), while Q02 Option D covers all three uncertain domains (>=80% passing bar).",
        )
    ],
    35: [
        (
            "Module 1 established WHAT happened ($3.85M spend, 30.80% default). In Module 2, you take direct control of Python, NumPy, and Pandas to wrangle, merge, and visualize the raw ledgers!",
            "Hour 1 proved why P&L asymmetry ($5K vs $150) sets metrics before coding; Module 2 now builds vectorized NumPy & Pandas pipelines instead of brittle manual spreadsheets.",
        )
    ],
    36: [
        (
            "Slides 1–35 deliver the complete 60-minute Module 1 curriculum. Treat Slides 36–50 as modular plug-and-play expansions tailored to your cohort's technical or executive profile.",
            "Core Slides 1–35 deliver the 60-minute baseline; Slides 36–50 plug in targeted boardroom debates, join/NaN clinics, and SR 11-7 proofs rather than skipping executive objections.",
        )
    ],
    39: [
        (
            "Under US Equal Credit Opportunity Act (Reg B), declining credit requires specific principal reasons ('High credit utilization', 'Recent 30+ DPD late payments')—impossible with raw unexplained ensembles.",
            "ECOA Reg B forbids 'the Random Forest said No' without SHAP reasons; LogReg beats RF on ROC-AUC (0.8478 vs 0.8180), ties 82.0% Accuracy, and emits exact log-odds natively.",
        )
    ],
    40: [
        (
            "When a banking stakeholder asks 'Why is default 30.8% when our real card book runs 3%?', explain balanced risk sampling + Module 6 prior-odds recalibration!",
            "Training on 97/3 prime data lets a dummy 'All Good' rule score 97% Accuracy while catching 0% defaults—balanced 70/30 training plus Module 6 prior-odds recalibration fixes both.",
        )
    ],
    43: [
        (
            "In production banking, if your holdout AUC jumps to 0.99 overnight, stop celebrating—nine times out of ten, a post-event field like charge_off_date or next_quarter_spend leaked into X!",
            "A sudden 0.99 AUC signals look-ahead leakage rather than modeling genius—exclude post-T0 fields from X before train_test_split instead of shipping a broken scorer.",
        )
    ],
    44: [
        (
            "If regulatory fee compression drops net issuer yield from 1.85% to 1.50%, a single $5,000 default wipes out $333K of healthy spend (+23% more volume needed just to break even!).",
            "Flat 1.85% assumptions hide margin squeeze: if fees drop to 1.50%, one $5K default erases $333K spend (+23% more volume), proving why recall-weighted cutoffs beat raw accuracy.",
        )
    ],
    45: [
        (
            "Full troubleshooting scripts, sponsor T−3 day email templates, and local Python 3.10+ requirements live inside Onboarding_Troubleshooting_Kit.docx in the root repository.",
            "Instead of burning 30 minutes on IT firewall tickets, switch Colab timeouts straight to JupyterLite WebAssembly or re-run Cell 1 seed=42—full steps live in Onboarding_Troubleshooting_Kit.docx.",
        )
    ],
    46: [
        (
            "Documentation is NOT a post-hoc slide deck created after deployment—every decision from seed=42 data hygiene in Mod 1–4 to SHAP and PSI in Mod 6–7 forms your audit trail.",
            "SR 11-7 rejects post-hoc paperwork written after launch—median imputation (26.83%), Tier P99 ($13,899) over global IQR, and unpruned-tree rejection build audit defense from Hour 1.",
        )
    ],
    48: [
        (
            "Notice how Module 1's CRISP-DM Phase 6 vision connects directly to Module 7's final deployment blueprint: saved pipelines, PSI governance, and 10% randomized holdouts.",
            "Naive Jan-vs-Dec comparisons confound seasonality with offer lift—monthly PSI drift thresholds (<0.10 / >0.25) plus 10% randomized holdouts prove true Phase 6 causality.",
        )
    ],
    49: [
        (
            "Speaking both Risk/Finance language (EAD, Interchange, Charge-Off, ECOA) and ML language (Target Leakage, PSI, False Positive) separates senior advisors from code-only analysts.",
            "Analysts who only memorize sklearn syntax miss P&L traps; fluency across EAD/Interchange/ECOA and Leakage/PSI/FP prevents costly misalignment with Risk and Finance.",
        )
    ],
}

# Special structured append operations for Mod1 Slide 2 three Mandate cards (preserve exact bold label + regular body)
MOD1_S02_APPEND_CARDS = [
    (
        "p2_i20",
        "Why Not Alternatives: ",
        "Lasso cures VIF=15.19 collinearity vs OLS, RMSE penalizes VIP misses vs MAE, and WAPE avoids $0 MAPE crash.",
    ),
    (
        "p2_i23",
        "Why Not Alternatives: ",
        "Blind Accuracy ignores 33.3× FP losses, while LogReg beats unpruned trees on AUC and black boxes on ECOA.",
    ),
    (
        "p2_i26",
        "Why Not Alternatives: ",
        "Raw Inertia favors K=N, unscaled clustering drops ARI to 0.54, and K=2 (0.6398) merges Revolvers with Dormants.",
    ),
]

MOD1_NOTES_UPDATES = {
    2: (
        "Three Urgent C-Suite Mandates",
        "Picture walking into Apex National Bank's Monday morning executive steering committee. On the surface, the card franchise appears healthy because monthly volume expanded by +34.63% over 24 months, climbing from $3.16M to $4.25M and delivering $3,850,911.53 in trailing quarterly spend across 1,000 accounts. Yet sitting directly beneath that top-line expansion are two structural headaches: a 30.80% historical default rate led by NovaPay Platinum at 41.57%, and roughly 19.5% to 20% low-engagement accounts spending under $400 per quarter.\n\n"
        "Each executive pain point requires not only a distinct ML family, but also disciplined metric selection over misleading textbook defaults. For our CFO, forecasting continuous next_quarter_spend uses Supervised Regression via scaled L1 LassoCV (R^2 = 0.9811, RMSE = $447, WAPE = 7.31%) rather than unregularized Collinear OLS (which destabilizes under VIF = 15.19) or unweighted MAPE alone (which explodes on $0 dormant cards and underweights big VIP errors that RMSE penalizes quadratically).\n\n"
        "For our CRO, one $5,000 charge-off wipes out interchange from $270,270 of healthy volume, making default prevention a Supervised Classification task where Logistic Regression achieves 0.8478 ROC-AUC and ECOA explainability—beating blind Accuracy (which ignores our 33.3x FP-to-FN cost asymmetry) and avoiding unpruned Decision Trees that collapse out of sample. For our CMO, discovering natural tribes without target labels uses scaled K=4 K-Means (Silhouette = 0.5672, ARI = 0.9946, PSI drift) instead of raw Inertia (which trivially picks K=N), unscaled inputs (ARI 0.5404), or blindly maximizing Silhouette at K=2 (which merges 74.42% default Revolvers with Dormants).\n\n"
        "Great data scientists never open scikit-learn in Minute 5. Across all seven modules, we lock why each chosen model and metric beats rejected alternatives before fitting a single weight."
    ),
    5: (
        "Zero-Install Browser Architecture",
        "Corporate analytics teams often lose half their first session fighting laptop permissions, Conda dependency conflicts, or broken external CSV downloads. Rather than letting local environment drift derail cohort execution, we eliminate setup friction completely by running all seven notebooks across four tracks—Pre-Read, Main, Practice, and Solutions—inside any modern browser with zero local packages.\n\n"
        "Option A is Google Colab, our primary environment: opening colab.research.google.com, uploading 01_Intro_NovaPay_Apex_Blueprint.ipynb, and running Cell 1 executes in roughly 1.2 seconds on Python 3.10+ with scikit-learn, statsmodels, and seaborn ready. When strict bank firewalls block cloud Colab kernels, Option B provides JupyterLite at jupyter.org/try-jupyter/lab/, running Python 100% client-side in browser WebAssembly with zero Google sign-in.\n\n"
        "Behind Cell 1 sits load_novapay_apex_data(seed=42), powered by NumPy's PCG64 generator default_rng(42). Unlike unseeded random draws or static external CSV paths that fracture across workstations, seed=42 guarantees deterministic draws across all four tables so every laptop reproduces $3,850,911.53 spend, the 26.83% utilization median, and identical 80/20 and 75/25 holdouts.\n\n"
        "That bit-for-bit reproducibility reflects real banking Model Risk Management under Federal Reserve SR 11-7 Pillar 1, where independent validators must replay every transformation identically. Zooming the browser to 125% or 135% and collapsing the left file drawer keeps every table and annotation crisp."
    ),
    6: (
        "Features, Financials & Targets",
        "Before we run summary statistics or fit models on Apex National Bank's master portfolio, we audit all 16 columns of cardholders_df covering accounts APEX-10001 through APEX-11000. Dividing these 16 columns cleanly into legitimate pre-decision predictors versus strictly quarantined targets prevents the most destructive mistake in applied credit analytics.\n\n"
        "Three predictor groups capture what Apex knows at underwriting or scoring time T0. Identity and Tier covers customer_id, age spanning 21 to 75, annual_income_k from $28K to $260K, and the four NovaPay tiers. Credit and Bureau captures credit_limit from $2K to $50K, credit_utilization_pct spanning 0.5% to 99.0% with a 35.48% average, tenure_months, late_payments_12m from 0 to 4, and CreditHistory codes A30 through A34.\n\n"
        "Spend and Velocity adds prev_quarter_spend ranging from $80 to $30.3K due to 10 injected outliers, avg_monthly_spend from $25 to $5.1K which triggers VIF = 15.19 collinearity in Module 5, total_txn_count_qtr from 2 to 260 swipes, and cross_border_pct up to 65%. Quarantined behind a strict firewall are three non-predictor fields: next_quarter_spend (Module 5 Regression target), GoodBad (Module 6 Classification target), and true_persona (post-hoc Module 7 ARI validation only).\n\n"
        "Unlike careless feature matrices that dump every column into X, isolating those three targets prevents fatal look-ahead target leakage—where feeding future spend into a default classifier generates fake 99% validation accuracy that fails completely on new Day-0 applicants."
    ),
    8: (
        "Four-Party Payment Economics",
        "To connect Python models to real banking P&L at Apex National Bank, we ground our analysis in NovaPay's open-loop Four-Party Payment Network rather than treating payment data like an abstract retail table. Whenever a consumer buys groceries or books travel, four parties interact in milliseconds: Cardholder, Merchant across six categories led by Groceries at $131.6K, Acquirer settling funds, and the NovaPay Network routing authorizations—while Apex National Bank acts as Issuer underwriting the credit line.\n\n"
        "Unlike closed-loop issuers that operate as their own merchant acquirer and network, this open-loop split defines exactly how Apex earns revenue and absorbs losses. On the revenue side, Apex collects an illustrative 1.85% interchange fee pool totaling $71,241.86 across $3,850,911.53 quarterly spend, boosted by 14.22% cross-border transactions. On the risk side, whenever a borrower defaults with GoodBad = 0, Apex's own balance sheet absorbs 100% of the unpaid principal write-off—308 times across our 30.80% cohort default book, led by NovaPay Platinum at 41.57%.\n\n"
        "Every analytical lever in our curriculum aligns straight to that income statement instead of chasing vanity accuracy scores. Lever 1 forecasts next_quarter_spend for the CFO in Module 5; Lever 2 maximizes Bad-Class Recall in Module 6 to block $5,000 charge-offs; and Lever 3 targets our 19.5% to 20% dormant accounts spending under $400 per quarter in Module 7.\n\n"
        "Because NovaPay runs global network rails while Apex carries credit liability on its balance sheet, our models must always optimize risk-adjusted P&L rather than raw transaction volume alone."
    ),
    11: (
        "Card-Tier Performance Audit",
        "Breaking Apex National Bank's 1,000 accounts down across the four NovaPay card tiers immediately proves why portfolio-wide averages mislead executives—two completely different businesses operate inside the same ledger. Relying on a single blended 30.80% default rate or $3,850.91 spend average hides extreme divergence across product tiers.\n\n"
        "At the entry end, NovaPay Classic represents 278 accounts (27.8%), averaging $1,563.82 quarterly spend for a $434,742.52 pool and $8,042.74 in fees, while running 40.31% utilization and a 40.29% default rate with 112 defaults. NovaPay Platinum is our largest segment at 332 cards (33.2%), producing $2,893.51 average spend and $960,645.44 total volume for $17,771.94 in fees—yet it suffers peak 44.77% utilization and a portfolio-worst 41.57% default rate with 138 defaults, representing 44.8% of all losses.\n\n"
        "Moving upmarket, risk drops sharply as spend accelerates. NovaPay Signature covers 230 accounts (23.0%), averaging $4,735.38 spend for $1,089,137.84 volume and $20,149.05 in fees with 27.41% utilization and 20.43% defaults. Meanwhile, NovaPay Infinite holds just 160 accounts (16.0%) yet generates $8,539.91 average spend—$1,366,385.73 total, or 35.5% of portfolio volume and $25,278.14 in fees—at just 19.41% utilization and a 6.87% default rate with only 11 defaults.\n\n"
        "Treating all 1,000 cards identically through one global threshold fails on both ends: blunt spend caps alienate NovaPay Infinite VIPs, whereas unchecked Platinum limits bleed Apex's principal."
    ),
    12: (
        "Spend Power vs. Default Risk",
        "Plotted directly by Cell 4 of 01_Intro_NovaPay_Apex_Blueprint.ipynb, this dual-axis chart turns our tier performance table into three concrete modeling hypotheses for Apex National Bank's CFO and CRO. As quarterly spend climbs 5.5x from $1,563.82 on NovaPay Classic up to $8,539.91 on NovaPay Infinite, default risk moves non-linearly—rising onto Platinum at 41.57% before plummeting roughly sixfold to 6.87% on Infinite.\n\n"
        "Hypothesis 1 centers on Affluent Retention: those 160 NovaPay Infinite VIPs produce $1.37M, or 35.5% of all quarterly spend, at a 6.87% default rate, meaning protecting them from naive global IQR outlier caps ($7,763) funds the bank. Hypothesis 2 diagnoses Platinum Stress: mid-tier credit limits averaging $8,782.53 lag borrower appetite, pushing utilization up to 44.77% across 332 cards.\n\n"
        "Hypothesis 3 proves why static plastic card_tier labels alone fail as an automated underwriting rule compared with account-level predictive modeling. Even inside our worst-performing Platinum tier, roughly 58.4% of cardholders—194 accounts—repay cleanly while 41.6% default, meaning two Platinum borrowers with identical plastic behave completely differently depending on utilization and delinquency history.\n\n"
        "Rather than banning Platinum outright by card label, Module 4 introduces credit utilization, trailing 12-month late payments, and CreditHistory codes A30 through A34 so Module 6 Logistic Regression separates healthy Platinum spenders from stressed revolvers."
    ),
    20: (
        "Why Predictive Models Estimate",
        "In Cell 6 of Notebook 01, filtering away the 10 extreme spenders under $16,000 produces a clean linear scatter plot linking trailing spend to next_quarter_spend across 990 core Apex accounts. Fitting ordinary least squares gives y_hat = $948 + 1.15x with an impressively tight Pearson correlation of r = 0.9718, meaning R^2 = 0.944 explains 94.4% of core spend variation.\n\n"
        "Yet even with r = 0.9718, 5.6% of spend variance remains irreducible real-world dispersion caused by unmeasured bonuses, travel, or emergencies. Taking two real Apex customers who both spent right around $4,000 in Q1, one drops to $3,611 in Q2 while the other jumps to $5,968—spanning a $2,357 spread inside our +/- $900 uncertainty band.\n\n"
        "That dispersion exposes why Principal Data Scientists reject naked point forecasts—such as quoting $4,250 with zero error margin—and distinguish a confidence interval on the average slope from an individual Prediction Interval, y_hat +/- 1.96 * RMSE. Even when 990 accounts pin down the average line cleanly, single cards fluctuate across roughly +/- $876 around Module 5 Lasso's $447 RMSE.\n\n"
        "Furthermore, pairing RMSE with dollar-weighted WAPE (7.31%) instead of relying only on unweighted MAPE protects Finance from distorted percentage spikes on low-spend accounts while never mistaking regression uncertainty for deterministic guarantees."
    ),
    22: (
        "Prescriptive Analytics",
        "Prescriptive Analytics represents the commercial last mile at Tier 4, pairing predictive scores like y_hat and P(Good) with financial cost matrices, policy guardrails, and optimization rules to answer 'What action should the bank take?' A raw score of 0.68 earns zero revenue on its own until Operations connects it to a concrete decision: approve, cap the line, or intervene.\n\n"
        "Mathematically, we minimize Expected Loss = P(Bad) * $5,000 versus Opportunity Cost = P(Good) * $150 to select an economics-driven cutoff rather than trusting Scikit-Learn's blind 0.50 default threshold. A naive 0.50 cutoff implicitly treats approving a $5,000 defaulter and declining a $150 fee payer as equally costly, leaving 26 False Positives and $132,850 in expected test loss on Apex's holdout batch.\n\n"
        "That clean separation between Predictive modeling and Prescriptive policy is decisive in Module 6. Our Logistic Regression model keeps its exact weights and threshold-free ROC-AUC = 0.8478 fixed, while lifting the operational approval gate from 0.50 to P(Good) >= 0.80 boosts Bad-Class Recall from 66.2% up to 85.7% (catching 66 of 77 defaulters) and slashes expected loss by 53.0% down to $62,500—even though raw unweighted Accuracy dips from 82.0% to 75.6%.\n\n"
        "Simultaneously, Module 7 pairs those risk gates with K=4 persona playbooks—awarding 5x travel points to Affluent VIPs without risking capital and running 10% randomized Champion–Challenger holdouts instead of naive before-versus-after revenue claims."
    ),
    23: (
        "6-Phase Iterative Banking",
        "CRISP-DM—the Cross-Industry Standard Process for Data Mining—organizes enterprise banking analytics into six linked phases: Business Understanding in Module 1, Data Understanding in Modules 2 and 3, Data Preparation in Module 4, Modeling and Evaluation across Modules 5 through 7, and Deployment and Monitoring in Module 7.\n\n"
        "Crucially, CRISP-DM is chosen over a rigid linear waterfall precisely because real banking data always forces backward loops. When Phase 2 audits uncover 9 bureau NaNs (0.9%) or the 1,000-to-996 join mismatch, teams loop back to clarify Phase 1 definitions; when Phase 4 modeling uncovers VIF = 15.19 collinearity or an unpruned Decision Tree overfitting from 100.0% Train down to 68.8% Test, engineering cycles back to Phase 3 feature selection or max_depth=4 pruning.\n\n"
        "Equally important, rejecting ad-hoc notebook scripts protects Phases 3 through 6 with strict validation gates. We fit every imputer, P99 Winsorizer, One-Hot Encoder, and StandardScaler inside X_train so test statistics never leak backward; we benchmark holdouts of n=200 and n=250 against true dollar ROI rather than training accuracy; and in Phase 6 we monitor monthly PSI triggering retraining above 0.25.\n\n"
        "Across all 16 hours, every module builds out Phases 1 through 6 on Apex National Bank, leaving behind an unbroken audit trail aligned to Federal Reserve SR 11-7 and ECOA standards."
    ),
    27: (
        "Executive Questions into ML",
        "Walking through Apex National Bank's Problem Framing Workshop gives us a crisp three-question litmus test—and an equally crisp Metric Selection Contract—for any business request. Test 1 ('How much or how many?') maps continuous numeric targets like spend, income, age, or fuel price to Supervised Regression; Test 2 ('Which category or Yes/No?') maps discrete classes like Good/Bad default or science-document classification to Supervised Classification; and Test 3 ('What hidden groups?') maps unlabeled data to Unsupervised Clustering.\n\n"
        "For Pillar 1 (CFO spend), continuous next_quarter_spend (> $570.39) selects Regression scored by R^2, RMSE ($447), and WAPE (7.31%). Notice why we reject relying on raw R^2 alone (it inflates on irrelevant columns), reject MAE alone (it misses quadratic VIP tail spikes that RMSE catches), and reject relying only on MAPE in production (since $0 dormant cards cause division-by-zero infinity where WAPE stays stable).\n\n"
        "For Pillar 2 (CRO default), discrete binary GoodBad selects Classification scored by ROC-AUC (0.8478), Bad Recall (85.7%), and Expected Loss ($62,500) rather than blind Accuracy, which treats $5,000 defaults and $150 missed fees equally. For Pillar 3 (CMO personas), stripping all targets selects Unsupervised Clustering scored by Elbow WCSS + Calinski-Harabasz + Silhouette (0.5672) + post-hoc ARI (0.9946) instead of minimizing raw Inertia (K=N) or blindly picking argmax Silhouette at K=2.\n\n"
        "Locking both the right algorithm family and the right metric against rejected traps prevents costly modeling mistakes from Day 1."
    ),
    28: (
        "Rapid-Fire Task Classification",
        "Testing our three-question framing reflex across seven realistic banking and exam scenarios cements the boundary between historical analytics, ML families, and their proper evaluation metrics before we open Notebook 01 code. Half the mistakes on certification exams happen when a candidate mistakes past summarization for regression, misses a continuous-versus-discrete switch, or pairs the wrong metric with a target.\n\n"
        "Prompts 1 and 2 sit firmly in historical analytics with zero ML models fitted. Calculating NovaPay Infinite's total Q4 interchange fee pool ($25,278.14) via Pandas groupby().sum() is pure Descriptive Analytics rather than predictive forecasting, while explaining why Platinum defaults twice as often as Signature (44.77% versus 27.41% utilization, r = -0.559) is Diagnostic EDA.\n\n"
        "Prompts 3 and 4 highlight a classic certification distractor. Predicting a person's age, annual income, or future petroleum price spans three different domains, yet all three output continuous numeric quantities—making every one Supervised Regression scored by RMSE, MAE, R^2, and WAPE rather than Classification Accuracy. By contrast, predicting whether a document relates to science outputs a discrete Yes/No binary label, making it Supervised Classification scored by Confusion Matrix, F1, and ROC-AUC.\n\n"
        "Prompts 5 through 7 tie directly to Apex National Bank: predicting next_quarter_spend belongs to Regression (Lasso R^2 = 0.9811, RMSE $447), flagging default belongs to Classification (85.7% Bad Recall), and grouping four holiday personas belongs to Unsupervised Clustering (Silhouette = 0.5672)."
    ),
    29: (
        "Initializing seed=42",
        "Now we switch into live technical execution inside Cell 1 of 01_Intro_NovaPay_Apex_Blueprint.ipynb. Calling load_novapay_apex_data(seed=42) constructs our entire four-table Apex National Bank warehouse directly in browser RAM with zero local packages and zero brittle external CSV file paths.\n\n"
        "Those four in-memory tables mirror the core data feeds an issuing bank queries every morning: cardholders_df captures the master customer roster, bureau_snapshot_df holds external credit-bureau pulls, transactions_df stores point-of-sale authorizations, and monthly_portfolio_df tracks treasury spend volume. Behind that single call, rng = default_rng(42) locks deterministic correlated sampling across all 1,000 accounts so credit_utilization_pct correlates with GoodBad at r = -0.559, core spend aligns with next_quarter_spend at r = +0.97, 10 extreme spend anomalies enter between $20.4K and $30.3K, and 9 values—0.9%—enter as NaN.\n\n"
        "Unlike unseeded random splits that produce different means, slopes, and holdout accuracy across every laptop in the room, fixing seed=42 guarantees exact stdout parity: cardholders_df at 1,000 x 16, bureau_snapshot_df at 1,000 x 6 with Missing: 9, transactions_df at 6,000 x 7, and monthly_portfolio_df at 24 x 5.\n\n"
        "Locking exact row parity and confirming Missing: 9 right in Cell 1 satisfies SR 11-7 reproducibility—ensuring every KPI, chart, and model benchmark through Hour 16 reconciles to the exact penny."
    ),
    30: (
        "Portfolio KPIs",
        "Moving into Cells 3 and 4 of Notebook 01, we run our first Pandas aggregations on cardholders_df and render Apex National Bank's macro and card-tier figures. For Apex's CFO and CRO, getting these baseline aggregations right prevents silent reporting discrepancies before modeling even begins.\n\n"
        "Inside Cell 3, summing prev_quarter_spend totals $3,850,911.53 ($3,850.91 average per card), multiplying by 0.0185 yields our $71,241.86 interchange fee pool, and average utilization stands at 35.48%. Here we apply a clean indicator formula for default_rate: because GoodBad encodes healthy repayment as 1 and default as 0, cardholders_df['GoodBad'].mean() equals 692 / 1,000 = 69.20% Good, so (1 - s.mean()) * 100 returns the exact 30.80% Bad default rate—avoiding the common sign-inversion error of reporting Good survival as default!\n\n"
        "Next comes a vital Pandas ordering discipline: calling groupby('card_tier') without reindexing sorts labels alphabetically by default—scrambling the credit ladder into Classic, Infinite, Platinum, and Signature! Chaining .reindex(tier_order) forces true business hierarchy: NovaPay Classic ($1,563.82, 40.29% default), Platinum ($2,893.51, 41.57% default), Signature ($4,735.38, 20.43% default), and Infinite ($8,539.91, 6.87% default).\n\n"
        "Once Cell 3 outputs $3,850,911.53 and $71,241.86 cleanly, Cell 4 renders our 24-month +34.63% trajectory alongside the tier spend-versus-default chart, anchoring Modules 2 through 7."
    ),
    34: (
        "Competency Audit",
        "Here we reconcile three validated exam items straight out of our 29-Question Certification Bank, where passing requires at least 24 out of 29 correct—80%—within 35 minutes at the end of Module 7. Locking down why the wrong distractors fail secures two foundational exam points immediately.\n\n"
        "Starting with Q01 (Bank Q13), 'Which statement is NOT true about predictive analytics?' eliminates cleanly through taxonomy logic. Options A (uses regression and decision trees), C (predicts future outcomes and trends), and D (does not tell you what will surely happen in the future) are all true; Option B ('Used in describing the past data that is available') defines Descriptive Analytics rather than Predictive Analytics, making B the false statement and correct answer.\n\n"
        "Moving to Q02 (Bank Q6), 'Which of the following is an application of predictive analytics?' tests cross-domain recognition. Instead of assuming speech or finance apps lie outside ML, translating voice-to-text for mobile messaging (Option A), investment portfolio development (Option B), and weather forecasts (Option C) all estimate probable outcomes from feature vectors under uncertainty—confirming Option D ('All of the mentioned applications').\n\n"
        "Finally, Q1.3 locks in supervised task framing on NovaPay and Apex National Bank: continuous next-quarter dollar spend maps to Regression in Module 5 rather than Classification, while binary Yes/No default maps to Classification in Module 6—confirming Option B."
    ),
    35: (
        "Hour 1 Complete",
        "With Hour 1 complete, every commercial, mathematical, and architectural foundation for the remaining 15 hours of our NovaPay and Apex National Bank program is locked in place. Rather than jumping blindly into models with inappropriate metrics, we connected NovaPay's Four-Party rails to Apex's P&L, separated closed-ledger Descriptive KPIs from probabilistic Predictive bands (r = 0.9718), mapped our CFO, CRO, and CMO metric contracts, and executed Notebook 01 cleanly.\n\n"
        "Our seed=42 baseline anchors everything ahead: $3,850,911.53 trailing spend ($71,241.86 at illustrative 1.85% interchange), 35.48% utilization, 30.80% cohort defaults (NovaPay Platinum 41.57% vs Infinite 6.87%), $270,270.27 break-even spend per $5,000 default (33.3x FP/FN asymmetry explaining why blind Accuracy fails), CRISP-DM Phase 3 requiring 40% to 50% of project effort, and four synchronized tables with 9 bureau NaNs and 4 dormant IDs.\n\n"
        "Module 1 established WHAT happened and WHY our target metrics beat naive alternatives; now in Module 2 (02_Python_NumPy_Pandas_Viz.ipynb), we spend four intensive engineering hours replacing fragile manual spreadsheets with vectorized NumPy and Pandas pipelines—mastering 12 of the 29 exam competencies (Q03 through Q14).\n\n"
        "Inside Module 2, we defeat .size() TypeErrors, reshape() vs resize(), .astype() vs .dtype, and df.isnull().sum(), quantify +18.48% YoY vectorized growth, rescue the 1,000-to-996 inner-join trap, and expose 10 Boxplot spend fliers above $18,000."
    ),
    37: (
        "Restrict NovaPay Platinum",
        "Boardroom Debate 1 puts us squarely inside a real Apex National Bank steering-committee standoff between the CFO and the CRO: should Apex restrict credit limits across NovaPay Platinum? Both executives bring compelling arithmetic pulled straight from the exact same seed=42 portfolio.\n\n"
        "On the growth side, our CFO defends Platinum's revenue engine: Platinum is Apex's largest tier with 332 accounts (33.2% of cards), generating $960,645.44 in quarterly spend—24.9% of total book volume—and $17,771.94 in interchange fees. Freezing credit limits across all 332 cards punishes 194 healthy payers (58.4%) who simply move top-of-wallet spend to rival issuers, costing $150 False Negative churn per account.\n\n"
        "Sitting across the table, our CRO counters with harsh balance-sheet reality: those 332 Platinum cards run a portfolio-high 44.77% utilization against an $8,782.53 average credit limit and suffer 138 defaults—a 41.57% cohort default rate representing 44.8% of ALL 308 write-offs! Roughly 138 defaults multiplied by $5,000 means ~$690K in gross exposure towering over $17.8K in quarterly fees.\n\n"
        "Neither blunt tier-wide freeze nor passive inaction wins. Instead of cutting blindly by card_tier label, Module 6 Logistic Regression lifts the approval cutoff from 0.50 to P(Good) >= 0.80, isolating high-utilization Platinum revolvers while keeping healthy payers intact and cutting expected loss 53.0% from $132.8K down to $62.5K."
    ),
    39: (
        "Explainability vs. Ensemble Power",
        "Boardroom Debate 3 brings Legal, Compliance, and Risk Validation together around Module 6's n=250 stratified holdout leaderboard. Under Federal Reserve SR 11-7 and US Equal Credit Opportunity Act Regulation B, chasing headline Test Accuracy alone never gets a credit model into production—every decline requires specific principal reasons such as high credit utilization or recent 30+ DPD late payments.\n\n"
        "Across our four candidate classifiers on Apex's 250 test applications, Scaled Logistic Regression wins threshold-free ranking with ROC-AUC = 0.8478 and ties for top base Test Accuracy at 82.0%, delivering exact monotonic log-odds and odds ratios. Meanwhile, an unpruned depth-15 Decision Tree with 129 leaves memorizes training noise to hit 100.0% Train yet collapses 31.2 points down to 68.8% Test and 0.6593 AUC—earning an automatic SR 11-7 rejection.\n\n"
        "GridSearchCV pruning back to max_depth=4 recovers Test Accuracy to 76.0% and AUC to 0.7859 as a transparent four-level policy flowchart. Random Forest (200 trees, depth=6) ties Logistic Regression at 82.0% Test Accuracy with 0.8180 AUC, yet as a black-box ensemble it cannot explain individual declines without TreeSHAP Top-4 reason codes and quarterly PSI audits—and its 0.80 cutoff leaves higher expected loss ($84,900 vs $62,500).\n\n"
        "Because Logistic Regression beats Random Forest on ROC-AUC (0.8478 versus 0.8180), ties on 82.0% accuracy, and emits exact additive beta_i * z_i attributions natively instead of opaque ensemble voting, committees deploy Logistic Regression as Champion with Random Forest in shadow mode."
    ),
    43: (
        "Temporal Cutoff Audit",
        "Code Clinic 3 addresses target leakage—also known as temporal or look-ahead bias—which ruins more banking machine learning pilots between development notebooks and live scoring than almost any algorithmic mistake. Rather than letting any available table column enter matrix X, every predictor must exist and be logged strictly at or prior to decision timestamp T0.\n\n"
        "Auditing Apex's schema against decision time T0 draws an unambiguous boundary between valid predictors and forbidden targets. Historical trailing variables like prev_quarter_spend (recorded at T-1) and bureau credit_utilization_pct (available at T0) are completely valid predictors across Spend Regression in Module 5, Default Classification in Module 6, and Behavioral Clustering in Module 7.\n\n"
        "By contrast, next_quarter_spend (realized at T+1) and GoodBad (future repayment status) are strict outcomes that must never leak into X: when a borrower defaults in T+1 they stop transacting, so passing next_quarter_spend into default classification produces deceptive 0.99 AUC in testing that plunges toward coin-flip performance on Day 1 when new applicants have zero T+1 spend! Likewise, latent true_persona stays excluded during fit() and reserved solely for post-hoc ARI = 0.9946 validation.\n\n"
        "Every Module 4 through 7 pipeline enforces LEAK_COLS = ['customer_id', 'next_quarter_spend', 'GoodBad', 'true_persona'] followed by explicit assertions instead of trusting unverified feature lists."
    ),
    46: (
        "Three Pillars Applied",
        "Under US Federal Reserve Supervision and Regulation Letter SR 11-7—alongside PRA SS1/23, EBA, and MAS—banking model validation is never a post-hoc slide deck drafted after deployment. Unlike ad-hoc analytics scripts that justify modeling shortcuts after the fact, every engineering choice from seed=42 data hygiene in Modules 1 through 4 to SHAP and PSI in Modules 6 and 7 builds Apex National Bank's regulatory defense across three explicit pillars.\n\n"
        "Pillar 1 is Conceptual Soundness, proving mathematical architecture and feature rationale match real banking economics. On Apex's tables, we establish soundness by choosing 26.83% training-only median imputation over destructive zero-fill, Tier-Aware P99 Winsorization ($13,899) over global IQR ($7,763) that clips 73.8% of Infinite VIPs, drop='first' One-Hot Encoding on CreditHistory A30–A34 over fake ordinal integers, and VIF = 15.19 regularization over unstable Collinear OLS.\n\n"
        "Pillar 2 mandates Ongoing Monitoring as inflation, spending habits, and credit stress evolve. We enforce monthly Population Stability Index thresholds (<0.10 Green, 0.10–0.25 Amber, >0.25 Red retrain), Characteristic Stability Index audits, and 10% randomized Champion–Challenger A/B holdouts instead of naive seasonal comparisons.\n\n"
        "Pillar 3 demands Independent Outcomes and Challenge via strict holdout backtesting (n=200 and n=250), rejecting high-variance unpruned Decision Trees collapsing 100.0% to 68.8%, and cross-validating K-Means (ARI = 0.9946) against Ward hierarchical linkage (ARI = 0.9854)."
    ),
    48: (
        "PSI Drift Thresholds",
        "Credit and spend models trained on historical snapshots inevitably lose calibration as macro inflation, unemployment, or rewards promotions shift customer behavior, making CRISP-DM Phase 6 production governance essential. Population Stability Index—a symmetric Kullback–Leibler divergence across binned quantiles defined as sum((Actual%_b - Expected%_b) * ln(Actual%_b / Expected%_b))—quantifies distribution shift on utilization, spend, and cross-border mix long before delayed default outcomes settle.\n\n"
        "Because every bucket's difference and log-ratio carry matching signs, both shrinking healthy bins and surging high-risk bins contribute positively into a single monthly drift gauge. Three standardized threshold bands trigger automated MLOps workflows across Apex National Bank rather than waiting blindly for annual model reviews.\n\n"
        "When monthly PSI stays strictly below 0.10, status remains Green and automated scoring continues while logging KPI telemetry. Between 0.10 and 0.25 inclusive, status enters the Amber watchlist, triggering attribute-level Characteristic Stability Index audits across credit utilization, spend velocity, and cross-border share. Once PSI exceeds 0.25, a Red drift alert halts blind automation and triggers immediate CRISP-DM Phase 3 through 5 retraining.\n\n"
        "Persisting exact X_train StandardScaler artifacts prevents training skew, while our 10% randomized Champion–Challenger holdout isolates genuine causal lift instead of naive January-versus-December comparisons confounded by holiday seasonality."
    ),
    49: (
        "Ten Essential NovaPay",
        "Senior banking data scientists stand apart from code-only analysts by speaking Risk and Finance fluently alongside exact machine learning metrics—knowing both what each metric measures and why the wrong metric misleads committees. Bringing together ten core terms across NovaPay and Apex National Bank locks in shared cross-functional language across Modules 2 through 7.\n\n"
        "On the commercial P&L side, our Interchange Fee Pool measures transaction revenue at 1.85% ($71,241.86 on $3.85M Q1 spend), Charge-Off / EAD captures unpaid default principal (~$5,000 wiping out $270,270 spend at a 33.3x asymmetry versus $150 FN), Credit Utilization measures statement balance over credit limit (35.48% mean, 9 bureau NaNs, r = -0.559), and the Four-Party Model maps open-loop flows across Cardholder, Merchant, Acquirer, NovaPay Network, and Apex Issuer.\n\n"
        "On the analytics methodology side, CRISP-DM anchors our six-phase iterative loop instead of a linear waterfall; Descriptive versus Predictive separates closed-ledger summaries from probabilistic forecasts; Target Leakage bars future columns like next_quarter_spend and GoodBad from X; and False Positive (Good=1) captures approving an actual defaulter at $5,000 loss—proving why Expected Loss beats blind Classification Accuracy.\n\n"
        "Finally, SR 11-7 and ECOA Regulation B mandate conceptual soundness, denial reason codes, and ongoing oversight—enforced in production through monthly PSI monitoring whenever distribution drift crosses 0.25."
    ),
}
