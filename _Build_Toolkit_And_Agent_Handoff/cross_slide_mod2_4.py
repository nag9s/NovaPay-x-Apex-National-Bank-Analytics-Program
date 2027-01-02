# -*- coding: utf-8 -*-
"""Modules 2, 3 & 4 cross-slide 'Why This Choice vs. Rejected Alternatives' upgrades."""

MOD2_BODY_PATCHES = {
    1: [
        (
            "In Module 1 we quantified the $3.85M portfolio and $5,000 charge-off asymmetry. In Module 2 we open the Python engine to manipulate all 1,000 accounts and 6,000 transactions at C-speed.",
            "Unlike manual spreadsheets that cap rows and hide broken links, Module 2 replaces fragile formulas with vectorized NumPy arrays, left-join Pandas tables, and diagnostic charts across all 1,000 accounts.",
        )
    ],
    3: [
        (
            "Two separate certification questions test this architecture: (1) Pandas is built directly ON TOP of NumPy; (2) NumPy is the core numerical companion library alongside Pandas.",
            "Unlike scattered Python lists that crawl in loops, Pandas sits directly ON TOP of C-allocated NumPy ndarrays (Q09 & Q14)—delivering relational labels without sacrificing vector speed.",
        )
    ],
    5: [
        (
            "Notice round(2450.00 * 0.0185, 2) yields 45.32 (banker's round-half-to-even in Python 3). Always test financial rounding rules before reconciling general ledger feeds!",
            "Dictionaries look up account keys in O(1) instead of O(n) list scans, comprehensions replace slow append loops, and round(2450.00 * 0.0185, 2) = 45.32 (banker's rounding).",
        )
    ],
    6: [
        (
            "Never copy-paste interchange rates across 12 scripts. Encapsulate card fee schedules and policy thresholds inside single documented def functions with default arguments.",
            "Copy-pasting fee rates across 12 scripts causes silent ledger drift when tiers change—encapsulating rates inside single documented def functions enforces DRY accuracy.",
        )
    ],
    7: [
        (
            "Use def for multi-line auditable business rules and lambda for quick throwaway callbacks—but whenever a formula is pure math across columns, vectorize in NumPy/Pandas!",
            "Unlike auditable def functions, .apply(lambda) loops row-by-row in Python and NaN comparisons return False silently—use vectorized NumPy math whenever scanning full columns.",
        )
    ],
    8: [
        (
            "In Modules 5, 6, and 7, .fit(X_train, y_train) converts your Pandas DataFrame into a pure NumPy ndarray before solving OLS, gradient descent, or K-Means centroids.",
            "Unlike .reshape() (returns a safe view) and .size (instant attribute), .resize() mutates in place and .size() crashes—mastering NumPy powers .fit() across Modules 5–7.",
        )
    ],
    9: [
        (
            "Portfolio volume accelerated into Q1 2026 (+24.75% YoY in Feb) and sustained double-digit expansion every single month—creating urgency for Module 5's spend forecasting model.",
            "Vectorized (s26 - s25)/s25 beats 12-step Python loops (plain lists concatenate or fail!)—exposing +18.48% YoY expansion (+24.75% Feb) that powers Module 5 spend forecasts.",
        )
    ],
    11: [
        (
            "Which two functions reshape NumPy arrays? reshape() AND resize()! Know both spellings and remember reshape() preserves element count cleanly while resize() mutates in-place.",
            "Prefer .reshape() over .resize() in pipelines: .reshape() raises a safe ValueError on slot mismatches instead of silently mutating or zero-padding arrays in place (Q04).",
        )
    ],
    13: [
        (
            "Debrief all 4 answers orally before breaking at 01:50. When we return at 02:00 for Hour 3, we move into Pandas DataFrames, NaNs, and relational joins.",
            "Lock in why .size beats .size() and .reshape() beats .resize() before 01:50 break—at 02:00 we tackle Pandas DataFrames, NaNs, and relational join traps.",
        )
    ],
    14: [
        (
            "Pandas does NOT reinvent math in pure Python—it adds SQL relational labels and datetime indexing directly ON TOP of NumPy C-arrays.",
            "Unlike raw NumPy matrices lacking column names or join keys, Pandas adds SQL-style joins, NaN tracking, and labels ON TOP of NumPy C-arrays (Q09 & Q14).",
        )
    ],
    15: [
        (
            "(1) Missing values appear as NaN (Not a Number); (2) In the Scores DataFrame with rows d & h empty, total missing = 2; (3) Count missing per column via df.isnull().sum().",
            "Unlike 0.0 (valid zero balance), missing numbers render as NaN (Q07)—audited via df.isnull().sum() (Q14), giving 2 in Scores (Q09) rather than Apex's 9 bureau NaNs.",
        )
    ],
    17: [
        (
            "Using groupby('id', as_index=False).agg(new_col=('src_col', 'func')) creates flat, clean columns ready for immediate SQL merging—no messy MultiIndex headers!",
            "Unlike multi-stat .agg(['sum','count']) tuples that trigger MergeError, named .agg(new_col=('src','func')) outputs flat columns and spots 79 Platinum (>75% util) cards cleanly.",
        )
    ],
    18: [
        (
            "Exam Rule: What are the three official Pandas methods for combining DataFrames? merge(), join(), and concat()! (Note: append() was deprecated & removed in Pandas 2.0).",
            "Choose the right combiner (Q06): pd.merge() for column keys (use how='left', not inner!), df.join() for index alignment, and pd.concat() for stacking—never removed .append().",
        )
    ],
    21: [
        (
            "Exact exam phrasing: A Line Chart displays data points connected by straight line segments—ideal for continuous revenue or spend trends across consecutive time periods.",
            "Unlike unordered bar charts or scatter clouds, a Line Chart (Q03) connects time-ordered spend ($58.5K → $78.7K) with straight segments to expose seasonality and growth.",
        )
    ],
    22: [
        (
            "Exact exam phrasing: Which visualization examines the relationship between two quantitative variables? Scatter Plot! Use hue= only to layer a 3rd categorical variable cleanly.",
            "Unlike single-variable histograms, a Scatter Plot (Q05) pairs two continuous axes (Income vs Spend) to expose joint slopes and leverage spikes before fitting regression.",
        )
    ],
    23: [
        (
            "Exact exam phrasing: What is the most useful visualization technique to detect outliers in a dataset? Boxplot! Look specifically for extreme dots beyond the 1.5×IQR whiskers.",
            "Unlike standard histograms where 10 outliers vanish into tiny 1-pixel bars, Boxplots (Q08) isolate every extreme flier (>$18K, APEX-10642 at $30,335) beyond 1.5×IQR whiskers.",
        )
    ],
    24: [
        (
            "That bimodal chasm directly drives r = -0.559 correlation (Module 3) and explains why Logistic Regression achieves 0.8478 ROC-AUC using utilization as its #1 risk predictor (Module 6).",
            "Single portfolio averages blur risk, whereas Histograms + KDE expose bimodal Good (~20% util) vs Bad (~78% util) peaks—driving r = -0.559 and 0.8478 LogReg AUC.",
        )
    ],
    26: [
        (
            "Every multi-chart figure in this entire 16-hour program (including your Module 7 CMO Capstone) uses fig, axes = plt.subplots(...) + Seaborn ax= injection + dpi=220.",
            "Unlike fragile global pyplot state (plt.plot) that collides in multi-panel grids, Matplotlib OOP (fig, axes = plt.subplots) + Seaborn ax= guarantees crisp 220-DPI executive layouts.",
        )
    ],
    27: [
        (
            "Attempt all 4 tasks in Cell 11 BEFORE scrolling to the reference solution. Remember: NO .size() parentheses, use how='left' so dormant accounts don't disappear!",
            "Avoid silent pipeline traps during the 12-min sprint: use .size (not .size() TypeError), .astype('int64') (not read-only .dtype), and how='left' (not inner 1,000→996 drop)!",
        )
    ],
    28: [
        (
            "Notice APEX-10899 earns $150.27K and spent $7,110.28 across very few high-value luxury/travel swipes ($344.84 avg ticket)—classic affluent travel profile!",
            "Left-join reconciliation kept all 1,000 IDs (upcasting dormant NaNs to 5.0 floats instead of dropping 4 cards!) and surfaced APEX-10899 ($344.84 ticket) atop Infinite VIPs.",
        )
    ],
    30: [
        (
            "All 12 Module 2 questions (Q03–Q14) in 29Q_Certification_Bank.docx are answered verbatim across Slides 30–32.",
            "Distinguish exact chart choices (Q03 Line vs Q05 Scatter) and combiners (Q06 merge/join/concat, rather than deprecated .append())—all 12 Mod 2 exam items match Slides 30–32.",
        )
    ],
    31: [
        (
            "Remember Q08 (Boxplot for outliers) and Q09 (2 missing values in Scores, NOT 9—9 is our Apex bureau_snapshot_df count!). Read the DataFrame name carefully!",
            "Pair Q08 Boxplot (beats histograms for outlier fliers) with Q09 (2 NaNs in Scores rather than 9 in Apex bureau_snapshot_df) and Q10 (Pandas sits on NumPy, not pure lists).",
        )
    ],
    32: [
        (
            "Congratulations! Mastering Q03–Q14 means you have conquered 12 of the 29 items on the final NovaPay × Apex National Bank Certification Exam.",
            "Lock in Q11–Q14 syntax contrasts (.astype() vs .dtype, .size vs .size() TypeError, df.isnull().sum())—conquering 12 of 29 items (41% of exam) before Module 3!",
        )
    ],
    33: [
        (
            "Print or bookmark Slide 33—every single syntax nuance (resize with Z, astype() vs .dtype, arr.size without parens) sits side by side.",
            "Bookmark Slide 33 to prevent silent syntax traps: resize (not resise), .astype() (not read-only .dtype), .size (not .size() TypeError), and Boxplot (not Pie) for outliers.",
        )
    ],
    34: [
        (
            "Notice how the exact same APEX-10642 anomaly ($30,335), 9 NaNs, and 4 dormant accounts evolve cleanly from visual detection in Mod 2 to statistical proof in Mod 3 and modeling in Mod 4–7!",
            "Unlike disjointed syntax drills, every Mod 2 guard—preserving 4 dormants via left join, isolating 9 NaNs, and flagging $30,335 fliers—feeds straight into Mod 3–7 models.",
        )
    ],
    35: [
        (
            "Reflection before Module 3: Which single Python/Pandas trap today (.size() vs .size, inner vs left join, or .dtype vs .astype()) saved your team the biggest future headache?",
            "Module 2 replaced manual spreadsheet hazards with vectorized checks; Module 3 now proves mathematically why Mean ($3,851) diverges from Median ($2,964) and Range explodes +120%.",
        )
    ],
    37: [
        (
            "Because NumPy arrays pack uniform bytes contiguously: (1) homogeneous dtype is mandatory, (2) .size/.shape are fast C-struct attributes, and (3) reshape() returns an instant view!",
            "Unlike scattered Python list pointers chasing 28-byte objects in RAM, contiguous NumPy ndarrays pack uniform bytes in L1/L2 cache for 50–100× SIMD speedups and O(1) views.",
        )
    ],
    38: [
        (
            "axis=0 ALWAYS walks DOWN index 0 (the rows), collapsing/stacking vertically. axis=1 ALWAYS walks ACROSS index 1 (the columns), collapsing/joining horizontally!",
            "Confusing axis=0 and axis=1 silently flips row totals into column averages—memorize axis=0 (down rows) vs axis=1 (across columns) for error-free aggregations and concats.",
        )
    ],
    45: [
        (
            "Cross-reference Onboarding_Troubleshooting_Kit.docx during live labs—90% of classroom slowdowns resolve cleanly from Cell 1 re-runs or parentheses hygiene.",
            "Rather than debugging stalled notebooks blindly, matching exact error symptoms (NameError → Cell 1, TypeError → drop .size() parens, KeyError → reset_index) fixes 90% in seconds.",
        )
    ],
    46: [
        (
            "Write domain logic in readable def functions first (Slide 6) to verify unit tests, then translate hot loops to np.where / np.select before scaling to millions of NovaPay records.",
            "Prototype rules in readable def functions first, then replace slow row-by-row .apply(axis=1) loops with vectorized np.select / np.where for 50–100× production speedups.",
        )
    ],
    48: [
        (
            "Share Slide 48 with mixed-background business & engineering cohorts so analysts and risk managers use identical vocabulary.",
            "Knowing both why NumPy/Pandas vectors beat Python loops and why Boxplots/Left Joins prevent survivorship bias keeps engineering and risk teams aligned.",
        )
    ],
    49: [
        (
            "Read A through F rapidly—give participants 15 seconds per card to lock their mental answers before flipping to Slide 50!",
            "Test each syntax contrast cold—.size vs .size(), .resize() vs .reshape(), left vs inner join, .astype() vs .dtype, Boxplot vs Histogram—before checking Slide 50's key.",
        )
    ],
}

MOD2_NOTES_UPDATES = {
    3: (
        "The 5-Library Python Data Stack",
        "Understanding Python's five-library analytics stack starts with a single architectural fact tested twice on the Certification Exam in Questions Q09 and Q14: Pandas is not an independent island written in pure Python—every Pandas Series and DataFrame sits directly on top of NumPy.\n\n"
        "Unlike pure Python lists that scatter boxed object pointers across heap memory and crawl during arithmetic loops, calling type(cardholders_df['credit_limit'].values) returns <class 'numpy.ndarray'>—exposing a contiguous, C-allocated memory block governed by uniform numeric dtypes, fixed byte strides, and compiled SIMD operations. Pandas wraps human-readable row index labels, column headers, NaN semantics, groupby aggregations, and SQL merges directly around those underlying NumPy vectors.\n\n"
        "Three specialized libraries complete the stack above Python 3.12 core primitives. Matplotlib serves as our foundational object-oriented plotting canvas rather than relying on fragile pyplot state calls; Seaborn layers cleanly on top of Pandas DataFrames to produce statistical boxplots, histograms, and annotated heatmaps; and Scikit-Learn takes over in Modules 5 through 7 for regression, classification, and clustering.\n\n"
        "Knowing why Pandas builds on NumPy rather than pure Python explains why Scikit-Learn strips column labels into NumPy arrays the moment .fit(X_train, y_train) runs across every banking pipeline downstream."
    ),
    15: (
        "Custom Index 'labels'",
        "Cell 5's missing-data audit brings together three Certification Questions—Q07, Q09, and Q14—while reconciling Apex National Bank's bureau snapshot and preventing silent placeholder errors.\n\n"
        "When Pandas loads incomplete numeric tables, missing entries display as the standard marker NaN, short for Not a Number under IEEE-754 floating-point rules (Q07)—never as 0.0, because zero represents an actual measured dollar or utilization rate rather than an absent reading. Calling df.isnull() generates a boolean matrix matching the DataFrame's shape; because Python subclasses booleans directly under integers where True equals 1, df.isnull().sum() totals missing cells down each column along axis=0 (Q14), and chaining a second .sum() returns the table-wide grand total.\n\n"
        "Reading the DataFrame name carefully prevents a classic exam trap between the practice table and the bank dataset. On the left side of Cell 5, our 10-row Scores lab indexed with custom row labels 'a' through 'j' holds empty scores on row 'd' (James) and row 'h' (Laura), giving Scores.isnull().sum()['score'] = 2 and grand total Scores.isnull().sum().sum() = 2 (Q09)—instead of mixing it up with Apex's 9 missing values.\n\n"
        "On the right side, running the exact same expression on Apex's 1,000-by-6 bureau_snapshot_df surfaces 9 missing NaNs (0.9%) strictly inside credit_utilization_pct while all five remaining columns show zero nulls."
    ),
    23: (
        "Boxplots: Isolating the 10",
        "When the question asks for the single most useful visualization technique to detect outliers—tested verbatim by Certification Question Q08—a Tukey Boxplot (sns.boxplot) beats histograms and bar charts by drawing rigorous non-parametric fences in one glance.\n\n"
        "Each box displays exact order statistics: the colored body spans from the 25th percentile Q1 to the 75th percentile Q3, enclosing the middle 50% Interquartile Range (IQR = Q3 minus Q1); the internal horizontal line marks the outlier-resistant Median (Q2); whiskers extend down to Q1 minus 1.5 times IQR and up to Q3 plus 1.5 times IQR; and individual dots outside those whiskers render explicitly as fliers.\n\n"
        "On the left panel from Cell 9, ten red flier points erupt above the $18,000 dashed threshold across Classic, Platinum, and Signature, topped by NovaPay Classic account APEX-10642 spending $30,335.30 in a single quarter—more than 19 times Classic's $1,564 mean! Unlike a standard histogram where scattered accounts between $20K and $30K vanish into invisible one-pixel bars along the horizontal axis, the boxplot exposes every single anomaly immediately.\n\n"
        "Meanwhile, the natural upward climb across tier boxes—from Classic's $656 median up to NovaPay Infinite near $8.5K—proves why a single global cutoff slices into normal Infinite VIP spending, motivating Tier-Aware Winsorization in Module 4."
    ),
    26: (
        "Matplotlib OOP",
        "Every clean visualization workflow in NovaPay and Apex reporting relies on knowing when to reach for Seaborn versus Matplotlib and why Matplotlib's Object-Oriented API beats legacy pyplot state-machine scripting.\n\n"
        "Calling plt.plot() and plt.title() directly mutates an implicit global active-axis pointer behind the scenes, creating silent axis overwrites and layout collisions as soon as executive dashboards expand into 1-by-2 or 2-by-2 reporting grids. Instead of guessing which panel is active, unpacking fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.0), dpi=220) binds each subplot to an explicit deterministic handle (axes[0] and axes[1]) so titles, policy lines like axes[0].axhline(18000, color='#C0392B', linestyle='--'), custom annotations, and print-sharp exports stay cleanly isolated.\n\n"
        "Seaborn drops right into that explicit Matplotlib canvas in one to three lines—producing boxplot, histplot, scatterplot, and heatmap charts straight from Pandas DataFrames—simply by passing ax=axes[0] or ax=axes[1] inside the Seaborn call. Finishing multi-panel figures with fig.tight_layout() prevents subplot titles and rotated datetime tick labels from overlapping on export.\n\n"
        "Every multi-panel figure across this entire 16-hour program—starting right here in Notebook 02 and continuing through the Module 7 CMO Segmentation Capstone—enforces this fig, axes = plt.subplots plus Seaborn ax= standard."
    ),
    27: (
        "12-Minute Engineering Sprint",
        "Now we put all of Module 2 together in Cell 11 with a twelve-minute independent engineering sprint, running from 03:32 to 03:44, solving four hands-on deliverables for Apex National Bank's Data Engineering Lead while avoiding three classic Python and Pandas traps.\n\n"
        "In Task 1, extract the first 24 active_cards counts from monthly_portfolio_df, reshape them into a (2, 12) array representing 2 years by 12 months using .reshape() rather than in-place .resize(), display .shape and .size without calling .size() parentheses that raise TypeError, and calculate each year's average active cards across axis=1. In Task 2, cast cardholders_df['credit_limit'] to whole-dollar int64 via .astype('int64') rather than trying to call read-only .dtype, and print the first three integer limits.\n\n"
        "In Task 3, join cardholders_df with transactions_df customer rollups via pd.merge(..., how='left') instead of the default inner join that silently deletes dormant cardholders, filter to NovaPay Infinite, and rank the top three cardholders by average Q1 ticket using .nlargest(3, 'q1_avg_ticket_usd').\n\n"
        "In Task 4, run bureau_snapshot_df.isnull().sum() alongside its chained grand total to document exact pre-imputation missingness inside credit_utilization_pct heading into Module 4—preserving every row before scrolling down to the reference solution."
    ),
    28: (
        "Module 2 Capstone Solutions",
        "Let's reconcile your Cell 11 outputs line by line against our canonical seed=42 results so every workstation matches identically and proves why each guarded Pandas idiom beats risky shortcuts before we leave Module 2.\n\n"
        "For Task 1, monthly_df['active_cards'].values.reshape(2, 12) returns shape (2, 12) and .size equal to 24 without mutating the source array, and cards_2y.mean(axis=1) confirms active monthly cards rose +5.2% (+41.9 active cards per month), climbing steadily from 800.4 in 2025 to 842.3 in 2026. For Task 2, cardholders_df['credit_limit'].astype('int64') switches column metadata to dtype('int64') cleanly and prints [5500, 8400, 9200].\n\n"
        "For Task 3, choosing how='left' instead of Pandas' default inner join retains all 1,000 cardholders rather than dropping 4 dormant accounts down to 996, and surfaces the exact NovaPay Infinite top-ticket leaderboard: APEX-10899 at $344.84 per swipe ($7,110.28 quarterly spend on $150.27K income), followed by APEX-10980 ($273.05) and APEX-10449 ($212.98). Because of those 4 unmatched dormant NaNs, Pandas automatically upcasts integer swipe counts into 5.0 floats.\n\n"
        "Finally, Task 4 confirms 9 missing values (0.9%) exclusively inside credit_utilization_pct with zero nulls across the other five bureau columns, passing a verified defect manifest straight into Module 4."
    ),
    31: (
        "Official Exam Drills: Q07",
        "Certification Benchmarks Q07 through Q10 test missing-value representation, outlier visualization, exact counts on the Scores dataset, and Python's layered numerical architecture—while separating the true answers from high-frequency exam distractors.\n\n"
        "In Q07, Pandas represents missing entries in numeric DataFrames as NaN, short for Not a Number under IEEE-754 floating-point rules, rather than 0.0 or empty strings, flagged cleanly via .isnull() or .isna(). In Q08, the most useful visualization technique to detect outliers in a dataset is a Boxplot (sns.boxplot) rather than a Pie Chart or Line Chart, exposing all 10 spend anomalies above $18K beyond 1.5xIQR whiskers where single-account bars practically vanish inside standard Histograms.\n\n"
        "Question Q09 exposes a classic exam trap where rushing candidates confuse the practice table with the bank dataset: inside the 10-row Scores table indexed 'a' through 'j', rows 'd' (James) and 'h' (Laura) contain empty scores, giving exact total missing count 2 via Scores.isnull().sum().sum()—completely distinct from Apex's 9 missing utilization rows in bureau_snapshot_df.\n\n"
        "Finally, Q10 confirms Pandas is built directly on top of NumPy rather than pure Python lists, storing Series columns inside contiguous NumPy ndarray blocks while adding row labels, mixed schemas, and SQL merges."
    ),
    32: (
        "Official Exam Drills: Q11",
        "Our final four Module 2 Certification Benchmarks—Questions Q11 through Q14—confirm data type conversion, companion library pairing, array element counting, and column-level null auditing while exposing the exact syntax traps that cause runtime failures.\n\n"
        "In Q11, the method that converts array or column elements to a target data type, such as float64 to int64, is .astype()—for example arr.astype(np.int64) or cardholders_df['credit_limit'].astype('int64'), producing whole integers and truncating cents cleanly—distinct from read-only metadata .dtype which fails if invoked as a function. In Q12, NumPy (import numpy as np) is the high-speed Python numerical library working alongside Pandas for vectorized array math (+18.48% YoY growth) and linear algebra.\n\n"
        "In Q13, the attribute that calculates total elements in a NumPy array without throwing an error is array_name.size with zero parentheses (or standalone np.size(arr)), returning 12 on our quarterly array—whereas calling array_name.size() with parentheses raises a TypeError because an integer cannot be called. In Q14, df.isnull().sum() counts missing NaN values column by column rather than returning a single scalar, exposing 9 missing entries in credit_utilization_pct.\n\n"
        "With Questions Q03 through Q14 mastered, you have locked in 12 of the 29 items—41% of the entire NovaPay and Apex Certification Exam—before Module 3."
    ),
    34: (
        "How Module 2 Engineering Connects",
        "Pulling back across our first five hours shows how Module 1 economics and Module 2 data engineering form one unbroken pipeline across CRISP-DM Phases 1 and 2 on Apex National Bank's 1,000-account universe—bringing us 31% through the 16-hour program.\n\n"
        "Unlike disjointed syntax courses that swap toy files every hour, Module 1 established our four-party economic baseline ($3.85M trailing spend, 1.85% interchange worth $71,241.86, and the $5,000 False Positive vs $150 False Negative asymmetry), and Module 2 built deterministic NumPy telemetry (+18.48% YoY), left outer joins, and executive charts over all 1,000 accounts.\n\n"
        "Crucially, Module 2 hands three quantitatively documented data artifacts directly to Modules 3 through 7. First, our 9 missing bureau utilization rows (0.9%) enter Module 4 for train-only Median Imputation (26.83%) rather than dangerous zero-fill. Second, our 10 extreme spend outliers ($20.4K to $30.3K, led by NovaPay Classic APEX-10642 at $30,335) enter Module 3 for Skewness measurement (+2.515) and Module 4 for Tier-Aware P99 Winsorization ($13,899.10) instead of destructive global IQR. Third, our 4 dormant zero-swipe IDs preserved by how='left' rather than dropped by inner join anchor Module 7's Dormant persona (n=195).\n\n"
        "Every downstream model proves this continuity: clean Module 2 engineering powers 0.9811 Lasso R-squared, 0.8478 Logistic ROC-AUC, and 0.9946 K=4 ARI."
    ),
    35: (
        "Bridge to Module 3",
        "Completing Module 2 brings us directly to Hour 6 and Module 3—03_Descriptive_Stats_Portfolio.ipynb—where visual intuition turns into formal descriptive statistics across one intensive hour, proving mathematically why robust metrics beat naive summary defaults.\n\n"
        "Waiting in Module 3 are the exact numerical proofs behind what our Module 2 boxplots and histograms revealed. We prove mathematically why those 10 extreme spend anomalies inflate trailing spend skewness to +2.515 and yank the arithmetic Mean ($3,850.91, or $3,851) $887 higher than the Median ($2,963.57, or $2,964), and why Range explodes +120.0% ($13,754 to $30,255) when outliers enter whereas resistant IQR barely shifts (+3.5%).\n\n"
        "We also calculate Bessel-corrected sample Variance and Standard Deviation (ddof=1 rather than NumPy's biased ddof=0 default), tier skewness across all four NovaPay cards, and bivariate correlations bounded inside [-1, +1] via Cauchy-Schwarz. Those correlation proofs confirm credit_utilization_pct as our top negative default predictor at r = -0.559 while exposing an extreme r = +0.999 collinearity trap between prev_quarter_spend and avg_monthly_spend that drives VIF = 15.19 in Module 5.\n\n"
        "Module 3 locks in Certification Questions Q15 through Q17, building straight on our Module 2 syntax safeguards—no .size() parentheses, left joins over inner drops, and explicit .astype() conversions."
    ),
    37: (
        "Why Python Lists Crawl",
        "Understanding how Python lists and NumPy arrays sit in physical RAM explains why homogeneous numeric dtypes are mandatory for ndarrays and why NumPy reaches 50x to 100x speedups over plain Python loops on 10 million daily NovaPay authorizations.\n\n"
        "Unlike a contiguous binary buffer, a standard Python list does not pack raw numbers side by side in memory. Instead, it holds an array of 8-byte pointers scattered across heap RAM pointing to separate 28-byte boxed PyObject structures carrying type headers and reference counts. Every addition or multiplication inside a Python loop chases pointers across memory, dereferences addresses, and executes runtime type checks inside interpreted bytecode—burning seconds per feature and stalling batch SLAs.\n\n"
        "A NumPy ndarray flips that layout completely: one compact header stores dtype=float64, shape=(1000,), and byte strides=(8,), pointing straight to a flat, contiguous C-allocated binary vector loaded cleanly into CPU L1 and L2 cache. Modern C and AVX2 SIMD instructions multiply four to eight balances per clock cycle, while .reshape(4, 3) updates only the shape and strides header with zero byte copying in RAM.\n\n"
        "Hardware layout explains all three Module 2 rules directly: uniform dtypes are mandatory, .size and .shape are instant O(1) attributes rather than callable methods, and .reshape() returns a non-destructive view."
    ),
    45: (
        "Rapid Room Rescue",
        "Across live Google Colab and browser-based JupyterLite workshops, roughly 90% of classroom coding stalls stem from the same five quick-fix runtime traps—solvable within ten seconds once we diagnose each symptom instead of restarting notebooks blindly.\n\n"
        "First, NameError saying cardholders_df is not defined triggers when jumping straight to Cell 5 without running Cell 1, or after an idle Colab runtime timeout clears memory; selecting Runtime -> Run before executes load_novapay_apex_data(seed=42) cleanly. Second, TypeError stating an int object is not callable means trailing parentheses landed on .size(), .shape(), or .ndim(); removing those parentheses or calling np.size(arr) fixes it immediately rather than rewriting formulas.\n\n"
        "Third, KeyError on customer_id during a merge or .loc slice occurs when an earlier .set_index('customer_id') moved the ID column into the row index; chaining .reset_index() or rebuilding a fresh working cohort via .copy() restores the column cleanly. Fourth, Seaborn 0.14+ FutureWarnings deprecating palette= without hue= vanish once hue='card_tier' and legend=False sit explicitly inside sns.boxplot().\n\n"
        "Fifth, clipped rotated datetime labels clear cleanly when every plotting cell finishes with fig.tight_layout(). Pairing these five rapid rescues with Onboarding_Troubleshooting_Kit.docx keeps delivery friction-free across Modules 2 through 7."
    ),
    46: (
        "Scaling Row-by-Row Functions",
        "Writing clean modular Python functions like calculate_novapay_interchange works wonderfully for clarifying revenue policy rules and passing unit tests, yet deploying row-by-row .apply(axis=1) across 10 million daily NovaPay card authorizations fails under production latency limits.\n\n"
        "Calling transactions_df.apply(lambda row: ..., axis=1) extracts and wraps every individual row into an isolated Python Series object inside interpreted bytecode loops, burning 60 to 250 milliseconds on just 6,000 transactions and stretching past 45 seconds per million authorizations. Instead of iterating row by row, rebuilding that exact logic in three vectorized NumPy steps eliminates Python loop overhead completely: define tier_conds across Classic, Platinum, Signature, and Infinite paired with tier_rates [0.0145, 0.0175, 0.0195, 0.02145] inside np.select(tier_conds, tier_rates, default=0.0185), compute fx_bonus via np.where(transactions_df['is_cross_border'] == 1, 0.00807, 0.0), and apply np.round(..., 2) in under half a millisecond—a 50x to 100x speedup.\n\n"
        "For direct one-to-one categorical dictionary lookups lacking numeric inequality rules, Pandas transactions_df['card_tier'].map(tier_dict) achieves comparable speed using vectorized hash mapping rather than slow lambda callbacks.\n\n"
        "Prototyping auditable banking rules in readable def functions first, then compiling hot loops into np.select, np.where, or .map(), gives enterprise teams both regulatory clarity and high-throughput scale."
    ),
    49: (
        "Six 15-Second Rapid Drills",
        "Before closing Module 2, let's test pure syntax and diagnostic recall with six 15-second mental flashcards—with laptops closed—covering our highest-frequency production traps and rejected alternatives without relying on documentation.\n\n"
        "Flashcard A asks how to retrieve total elements in NumPy array rev without crashing: is it rev.size()—which triggers a TypeError—or rev.size without parentheses (Question Q13)? Flashcard B asks what happens when you hold 12 monthly revenue figures and call rev.resize((4, 3)) instead of non-destructive .reshape((4, 3)): does it return a brand-new array or mutate rev in-place and return None (Question Q04)? Flashcard C tests relational retention when joining 1,000 cardholders with 996 transaction summary IDs: which join preserves all 1,000 accounts rather than dropping 4 dormant cards, how='left' or how='inner' (Question Q06)?\n\n"
        "Flashcard D tests converting float column credit_limit (5500.9) to whole integers: do we call read-only .dtype('int64') or .astype('int64') (Question Q11)? Flashcard E asks for two exact chart choices—detecting extreme $30,335 spend outliers where histograms fail (Question Q08), and plotting Annual Income against Quarterly Spend (Question Q05).\n\n"
        "Finally, Flashcard F contrasts exact NaN counts: how many NaNs sit in Scores ('a'..'j') versus Apex's bureau_snapshot_df (Questions Q09 and Q14)?"
    ),
}

MOD3_BODY_PATCHES = {
    1: [
        (
            "Translate Module 2 visual instincts into rigorous mathematical proof—proving why outliers yank Range +120% while Median/IQR remain calm, and handing 3 audited hazards to Module 4.",
            "Prove mathematically why Median ($2,964) and IQR (+3.5%) resist outliers whereas Mean ($3,851) and Range (+120%) distort—handing 3 audited hazards to Module 4.",
        )
    ],
    2: [
        (
            "Portfolio Stats (S3) → Tier Skew (S5) → Classic Cashback Case (S6) → Outlier Test (S9) → Risk Corr r=−0.559 (S17) → NB03 Lab (S20–S24) → Mod 4 Handoff.",
            "Mean vs Median (S3–S6) → Range vs IQR Trap (S7–S11) → Skew & Bounds (S12–S16) → Target vs Collinear Corr r=0.999 (S17–S18) → NB03 Lab (S20–S24).",
        )
    ],
    3: [
        (
            "(1) 10 spend anomalies ($20.4K–$30.3K / >$18K) pull Mean ($3,851) well above Median ($2,964) & inflate Range +120%; (2) 9 NaNs (0.9%) sit in Bureau Util%; (3) PrevSpend vs AvgMoSpend correlate at r = +0.999!",
            "(1) 10 anomalies ($20.4K–$30.3K) yank Mean $887 above Median & inflate Range +120% (unlike IQR +3.5%); (2) 9 NaNs sit in Util% (r=-0.559); (3) r=+0.999 spend twins trigger VIF=15.19!",
        )
    ],
    4: [
        (
            "Never quote Mean spend without Median right next to it! If Mean > Median, a minority of high-value or anomalous accounts is driving the headline average.",
            "Mean alone misleads Marketing under +2.515 skew (55%+ sit below $3,851), while Median alone breaks Finance total-dollar accruals—pair both by P&L vs customer role.",
        )
    ],
    5: [
        (
            "Setting Classic bonus spend thresholds at the $1,564 Mean misses >50% of Classic cardholders whose real median baseline sits at just $656 per quarter!",
            "Global rules fail across tiers: Classic skew (+8.48) pulls Mean ($1,564) +138% above Median ($656), whereas Infinite (+0.30) sits symmetric ($8,540 vs $8,543).",
        )
    ],
    7: [
        (
            "Memorize sensitivity hierarchy from most fragile to most robust: Range (depends ONLY on Max & Min!) → Variance / SD (squares deviations) → IQR (middle 50% only).",
            "Reject Range (0% breakdown point, +120% explosion) and watch SD (+23.1% squared inflation) on skewed spend—use IQR (+3.5%) to anchor outlier-resistant spreads (Q15).",
        )
    ],
    9: [
        (
            "Which measure of dispersion is MOST heavily influenced by extreme outliers? Range (and SD/Variance, which square extreme deviations)—never Median or IQR!",
            "Range explodes +120.0% ($13,754 → $30,255) and SD jumps +23.1% under 10 spikes, whereas IQR shifts just +3.5%—making Range the fragile loser and IQR the robust anchor (Q15).",
        )
    ],
    10: [
        (
            "Whenever calling np.std() or np.var() inside statistical audits or confidence intervals, explicitly pass ddof=1 so NumPy matches Pandas & R!",
            "Unlike Pandas .std() (ddof=1), default NumPy np.std() divides by N (ddof=0) and silently understates small-sample risk (-4.26% on n=12)—always pass ddof=1 explicitly!",
        )
    ],
    12: [
        (
            "Exact exam question: When Mean > Median ($3,851 > $2,964), which way is the distribution skewed? Positive / Right-skewed (tail stretches toward larger positive values)!",
            "When Mean > Median ($3,851 > $2,964), the right tail pulls the Mean upward (Positive/Right Skew = +2.515, Q16)—never confuse right skew with left skew or symmetry!",
        )
    ],
    13: [
        (
            "Left (Negative, -1.69): Mean (88.0) < Median (91.9)  |  Center (Infinite Near-Symmetric, +0.296): Mean ($8,540) ≈ Median ($8,543)  |  Right (Portfolio Right-Skew, +2.515): Mean ($3,851) > Median ($2,964).",
            "Mean < Median signals Left skew (-1.69, on-time pay), Mean ≈ Median signals Symmetry (Infinite +0.296), whereas Mean > Median signals Right skew (+2.515) where Mean misleads targeting.",
        )
    ],
    14: [
        (
            "Symmetric age (+0.286) and NovaPay Infinite (+0.296) obey Bell-curve intuition cleanly; transaction amounts (+3.617) demand percentile-based rules!",
            "Naive Mean ± 3 SD rules assume normal thin tails and flood fraud ops with false alerts under +3.617 txn skew (11.6 kurtosis)—use P99 ($13,899) instead of Gaussian rules.",
        )
    ],
    15: [
        (
            "r = +1.0 perfect upward line | r = 0.0 zero linear link (could still be U-shaped nonlinear!) | r = -1.0 perfect downward line.",
            "Reject raw Covariance for cross-feature ranking (unit changes like pennies vs dollars scale it arbitrarily)—Pearson r normalizes into [-1, +1] (though r=0 can still hide U-curves).",
        )
    ],
    16: [
        (
            "Exact exam question: What are the theoretical minimum and maximum values of Pearson's correlation coefficient r? -1 to +1 (-1.0 <= r <= +1.0, never outside!).",
            "Unlike unbounded Covariance, Cauchy–Schwarz locks Pearson r permanently inside [-1.0, +1.0] (Q17)—any output like +1.15 proves a code bug rather than strong correlation!",
        )
    ],
    17: [
        (
            "Love r = -0.559 or r = +0.97 between a feature X and target Y! Fear r = +0.999 between TWO input predictors X1 and X2!",
            "Don't mistake negative r = -0.559 for weak signal (sign is direction; |-0.559| beats +0.36!), whereas r = +0.999 between two inputs X1 & X2 breaks OLS via VIF = 15.19!",
        )
    ],
    18: [
        (
            "Whenever raw Pearson looks surprisingly low despite tight visual clustering, check Spearman rho AND isolate outliers—otherwise you might delete your strongest predictor!",
            "10 outliers drag Prev/Next Pearson r down from +0.972 to +0.766, whereas rank-based Spearman rho stays rock-solid at +0.971—never drop a predictor before checking Spearman!",
        )
    ],
    19: [
        (
            "Predictive models exploit correlation (r = -0.559, r = +0.36) to forecast WHO defaults; only controlled randomized experiments establish WHAT happens if you alter credit limits!",
            "Confounding variables like card tier make observational correlation fail as a causal policy lever—use correlation for prediction and Module 7 10% randomized holdouts for causality.",
        )
    ],
    20: [
        (
            "Ensure cardholders_df['prev_quarter_spend'] < 18000 yields exact n=990 clean rows—proving all 10 extreme boxplot dots sit >= $18,000 ($20,386–$30,335).",
            "Isolating n=990 clean core accounts (<$18K) proves quantitatively that 10 spikes drive the +120% Range jump while IQR shifts only +3.5%—confirming ddof=1 vs NumPy's ddof=0.",
        )
    ],
    21: [
        (
            "Always hardcode vmin=-1, vmax=1 inside sns.heatmap(corr) so color intensity reflects true mathematical correlation bounds -1 <= r <= +1!",
            "Auto-scaled heatmaps exaggerate weak r=0.20 noise as deep crimson—hardcoding vmin=-1, vmax=1 anchors true Cauchy–Schwarz intensity across every feature pair.",
        )
    ],
    22: [
        (
            "Notice how NOTHING in this course is disconnected theory: every single Module 4 transformation (Median Impute, P99 Winsorization, VIF Pruning) fixes an exact Module 3 statistical proof!",
            "Unlike ad-hoc cleaning guesses, every Module 4 transform fixes a quantified Module 3 proof: 9 NaNs → Median (not 0), 10 spikes → P99 (not IQR), and r=+0.999 → Lasso/pruning.",
        )
    ],
    23: [
        (
            "Use either live coding (3–5 mins) or oral cold-calling during fast 1-hour cohorts; reveal Slide 24 verified answers right after.",
            "Contrast Mean vs Median, Range vs IQR, and Pearson vs Spearman across Apex's tables in 5 minutes—verifying why naive metrics break before checking Slide 24 solutions.",
        )
    ],
    24: [
        (
            "Because prev_quarter_spend (+0.97), credit_limit (+0.92), and annual_income_k (+0.89) correlate strongly with next_quarter_spend, Module 5 Clean Multiple OLS achieves R² = 0.9380!",
            "Verified NB03 drill outputs expose Classic's +8.48 skew (Mean $1,564 vs Median $656) and confirm r=+0.97/+0.92/+0.89 spend drivers rather than flat tier averages.",
        )
    ],
    25: [
        (
            "Match the statistical lens strictly to the decision: Totals always need Arithmetic Mean; Typical customer behavior under positive skew ALWAYS needs Median + IQR!",
            "Never force one metric to serve two masters: Finance totals require Mean ($3,850.91 × 1,000), whereas skewed customer targeting requires Median ($2,963.57) + IQR ($2,316).",
        )
    ],
    26: [
        (
            "Any executive deck citing correlations, spreads, or averages must pass all 5 checks before going to Credit Committee.",
            "Reject naked Means on skewed tiers, raw Ranges under outliers, ddof=0 variance on small samples, and unplotted Pearson r—pass all 5 statistical checks before Risk Committee.",
        )
    ],
    28: [
        (
            "Right tail = High $30,335 outliers pulling the Mean right above the Median → Right-Skewed / Positive Skew!",
            "Remember the direction rule (Q16): Mean > Median ($3,851 > $2,964) always indicates Positive/Right skew stretched by high-dollar spikes—not Negative/Left skew!",
        )
    ],
    30: [
        (
            "Notice Q3.1–Q3.3 match Certification Q15–Q17 verbatim, while Q3.4–Q3.5 build deeper engineering rigor on CV% and Module 4 prep.",
            "Eliminate wrong choices cleanly: Range (not IQR/Median) fails under outliers (Q15), Mean > Median means Right skew (Q16), and Pearson stays inside [-1, +1] (Q17).",
        )
    ],
    32: [
        (
            "Whenever Standard Deviation > Mean (CV% > 100%, like Classic CV = 152.6%) on a non-negative dollar variable, the distribution CANNOT be symmetric Gaussian!",
            "Gaussian Mean ± SD bands yield impossible negative spend (-$823) on Classic (152.6% CV, +8.48 skew)—reserve Bell-curve bands for symmetric Infinite (+0.30) and use IQR elsewhere.",
        )
    ],
    33: [
        (
            "Keep Slide 33 beside 03_Descriptive_Stats_Portfolio.ipynb during open-book team workshops—every formula, Pandas syntax, and seed=42 anchor sits cleanly here.",
            "Pair every formula with its failure guard: pass ddof=1 in np.std (not ddof=0), pick IQR over Range for skewed spread, and use Spearman when 10 outliers depress Pearson.",
        )
    ],
    34: [
        (
            "Data Understanding (Hours 1–6) ends only after quantitative anomalies are measured and converted into concrete Data Preparation tickets!",
            "Instead of guessing cleaning thresholds in Module 4, Module 3 proves the exact failure modes—9 NaNs (r=-0.559), +120% Range inflation, and r=+0.999 collinearity.",
        )
    ],
    35: [
        (
            "Quick pulse check before launching Module 4: In CreditHistory, does A34 ('Critical / Other Credits') turn out BETTER or WORSE than A30 ('No Credits Taken')? Prepare to be shocked in Module 4!",
            "Module 3 replaced single-average illusions with robust stats; next in Module 4 we defeat naive Global IQR ($7,763) with Tier P99 ($13,899) and prove A34 beats A30 (81.0% vs 44.1%).",
        )
    ],
    36: [
        (
            "Deploy Tracks A–C whenever quantitative cohorts ask for mathematical derivations, executive budgeting nuance, or extra Q15–Q17 exam drills.",
            "Reserve Tracks A–C go beyond formulas to explain WHY Bessel ddof=1, MAD, Anscombe's Quartet, and quantile ladders beat naive shortcuts in production banking.",
        )
    ],
    38: [
        (
            "Whenever Excel =STDEV.S() disagrees with a Python script using np.std(), missing ddof=1 is the #1 culprit 99% of the time!",
            "NumPy's default ddof=0 understates 12-month 2025 spend volatility by -4.26% ($126.7K vs $132.4K)—pass ddof=1 explicitly instead of silently mis-sizing risk variance.",
        )
    ],
    40: [
        (
            "Notice that regardless of Pearson, Spearman, or Kendall correlation formulation, the strict mathematical bounds remain -1.0 to +1.0!",
            "Match correlation to data geometry: Pearson r for clean linear trends, Spearman rho over outliers (+0.971 vs +0.766), and Kendall tau-b when ties like 712 zero-late cards dominate.",
        )
    ],
    42: [
        (
            "Any time a colleague reports r = +0.77 or R² = 0.76 without showing the underlying scatter & residual plots, demand the visual first!",
            "Anscombe's Quartet proves identical r = +0.818 and OLS slopes mask parabolas and single-point leverage—never trust summary r without plotting scatter diagnostics.",
        )
    ],
    43: [
        (
            "Global correlations can hide subgroup reversals—always stratify correlations and medians separately across GoodBad (0 vs 1) and card_tier!",
            "Pooled correlations can invert subgroup behavior via Simpson's Paradox—stratifying across GoodBad and card_tier prevents flawed credit-policy conclusions.",
        )
    ],
    44: [
        (
            "Plotting percentiles reveals why $7,763 hurts Infinite VIPs while P99 = $13,899 hits a crystal-clear cliff right between $13,899 VIP ceiling and the 10 outliers ($20.4K–$30.3K)!",
            "Decile ladders expose the exact cliff between $13,899 (99th percentile VIP ceiling) and $20.4K–$30.3K anomalies—proving why P99 beats Global IQR ($7,763).",
        )
    ],
    45: [
        (
            "Spotting r = +0.999 during Descriptive Statistics saves modelers from publishing nonsensical negative dollar weights in CFO Spend Forecasts!",
            "Ignoring r = +0.999 twins causes VIF = 15.19 (3.90× SE inflation) and wild coefficient splits (+12.4 vs +2,147) in OLS—flagging it early drives Clean OLS & LassoCV.",
        )
    ],
    48: [
        (
            "Ensure Risk, Finance, and Data Science stakeholders all agree on these exact 10 definitions before starting Module 4.",
            "Shared statistical fluency stops Finance, Marketing, and Risk from misapplying Mean vs Median, Range vs IQR, or Covariance vs Pearson r across Modules 4–7.",
        )
    ],
    49: [
        (
            "Challenge learners to answer Cards A–F orally within 90 seconds total before displaying Slide 50's Answer Key!",
            "Drill every metric-vs-trap contrast orally—Range vs IQR, ddof=1 vs ddof=0, Pearson bounds, and why |-0.559| beats +0.440—before checking Slide 50.",
        )
    ],
    50: [
        (
            "All 50 slides (35 Core + 15 Reserve), canonical Master chart + 6 Mod 3 seed=42 plots, Q15–Q17 cert drills, and Q3.1–Q3.5 quiz verified. Next: 04_Diagnostic_EDA_FeatureEng.ipynb!",
            "Module 3 locked down why robust stats beat naive Mean/Range/ddof=0 defaults across all 50 slides; next in Module 4 we repair the 3 audited hazards leak-free!",
        )
    ],
}

MOD3_NOTES_UPDATES = {
    2: (
        "1-Hour Statistical",
        "Our one-hour Module 3 roadmap divides into four tightly structured blocks so we balance theoretical mathematical foundations with immediate reconciliation on our seed=42 dataset—and clarify why every chosen metric beats misleading alternatives. In the first fifteen minutes, Block 1 establishes central tendency, showing why the $3,851 arithmetic mean serves Finance totals whereas Marketing needs the $2,964 median across all four NovaPay tiers.\n\n"
        "From minute 15 to minute 32, Block 2 tackles dispersion and outlier resistance across all six continuous features. We prove why fragile Range surges +120.0% when ten extreme outliers stay in the sample while IQR barely moves (+3.5%, anchoring Question Q15), why Pandas defaults to unbiased ddof=1 rather than NumPy's ddof=0, and why dimensionless CV% beats comparing incompatible dollar and percentage standard deviations.\n\n"
        "Between minutes 32 and 46, Block 3 covers distribution symmetry, third-moment skewness, and fat-tail kurtosis, proving why Gaussian Mean plus or minus SD bands fail on skewed Classic cards while Percentile rules guard Q16.\n\n"
        "Finally, minutes 46 through 60 complete Block 4 on why normalized Pearson r inside [-1, +1] (Q17) beats unit-sensitive Covariance, when Spearman rank rho rescues outlier-distorted correlation, and how our three audited hazards feed Module 4."
    ),
    3: (
        "Canonical Descriptive",
        "Right here is our canonical Module 3 portfolio telemetry dashboard, establishing the benchmark numbers carried throughout the Master Coursebook and governance binders. On the left-hand distribution panel, quarterly spend appears as a histogram with a smooth density curve, and the asymmetry stands out immediately: the vertical dashed mean line at $3,851 sits $887 to the right of the solid gold median line at $2,964.\n\n"
        "That horizontal gap proves why relying on a single average misleads banking teams. Because the arithmetic mean acts like a physical center of mass summing all dollars across 1,000 cardholders, our ten extreme outliers between $20,386 and $30,335 yank the mean upward, whereas the median depends purely on sorted midpoint ranks 500 and 501—making Median superior for customer benchmarks while Mean remains essential for CFO P&L totals.\n\n"
        "Turning to the Pearson correlation heatmap on the right, three coefficients anchor downstream modeling. Credit utilization versus GoodBad posts r = -0.559 as Apex's strongest single-feature default signal, trailing spend versus next quarter spend reaches +0.97 in the healthy core, and trailing spend versus average monthly spend hits r = +0.999.\n\n"
        "Together, those findings expose three production hazards handed directly to Module 4: ten spend anomalies inflating Mean and Range (+120% vs IQR +3.5%), nine missing bureau utilization rows (0.9%), and +0.999 collinearity."
    ),
    6: (
        "Classic Retention",
        "Here is a concrete boardroom case study showing how reporting a mean without its companion median derails a NovaPay Classic retention campaign—and why rejecting a single universal average solves the clash cleanly. In Scenario A, a marketing lead pulls a summary table showing Classic average quarterly spend of $1,563.82 and launches a Q2 cashback bonus requiring $1,600 in quarterly spend.\n\n"
        "Within weeks, Scenario A fails mathematically. Because the true NovaPay Classic median sits at $655.56, half of all 278 Classic cardholders spend less than $656 per quarter, and over 70% sit far below $1,600. Asking an everyday customer spending $500 a quarter to triple volume overnight yields virtually zero lift and drives active accounts toward rival cards.\n\n"
        "Scenario B resolves the trap through our Dual-Statistic Reporting Contract rather than forcing one number to serve two opposing roles. Analytics delivers total Classic volume of $434.7K—278 accounts times $1,563.82 Mean—directly to Finance for interchange accruals (where replacing Mean with Median would erase $252K of real Classic spend!), while handing Marketing the $656 Median and $2,090 IQR.\n\n"
        "Grounded in that $656 baseline, Marketing launches an achievable $800 activation threshold that moves middle-mass spend while routing $21K–$30.3K outliers to fraud review."
    ),
    7: (
        "Measures of Dispersion",
        "Moving into Block 2, knowing a portfolio's center gives only half the picture, because two segments with identical $2,900 medians can differ tenfold in spend volatility and risk exposure. We compare four spread measures ordered strictly by outlier fragility: Range (max minus min), Sample Variance and Standard Deviation (ddof=1), and Interquartile Range (Q3 minus Q1).\n\n"
        "The algebra explains why choosing the wrong spread metric misleads under extreme spikes. Range ignores all 998 interior accounts and hinges 100% on the two endpoints; variance and standard deviation square every distance from the mean, giving an extreme anomaly one hundred times the quadratic weight; whereas IQR discards the top and bottom 25% tails altogether to measure the middle 50%.\n\n"
        "In Pandas, we call df.std(ddof=1) and quantile(0.75) minus quantile(0.25), pairing mean plus or minus SD only on symmetric tiers like Infinite (15.4% CV) instead of skewed Classic (152.6% CV), where Median plus IQR prevents absurd negative dollar bounds. We also pass ddof=1 explicitly inside NumPy because np.std() defaults to population ddof=0.\n\n"
        "On Apex's spend column, ten outliers push Range up +120.0% ($13,754 to $30,255) and lift SD +23.1% ($2,879 to $3,545), whereas IQR moves only +3.5% ($2,238 to $2,316)—proving why Range fails Q15 outlier resistance."
    ),
    11: (
        "Coefficient of Variation",
        "Risk teams regularly need to rank whether Apex cardholders fluctuate more in credit limits, quarterly spend, annual income, or utilization—yet comparing raw standard deviations across incompatible units is meaningless. A credit limit standard deviation of $8,883 cannot sit directly against a 27.5% utilization standard deviation or a 10.6-year age spread because dollars, percentages, and years live on completely different numeric scales.\n\n"
        "The Coefficient of Variation eliminates unit mismatch by dividing the sample standard deviation by the arithmetic mean and multiplying by 100. Because numerator and denominator share identical units, those units cancel cleanly, leaving a dimensionless percentage measuring volatility per unit of mean rather than raw scale magnitude.\n\n"
        "Ranking Apex's six continuous pillars by CV% immediately reveals relative portfolio instability: trailing quarterly spend leads at 92.1% CV due to extreme tier spread and right skew, credit utilization takes second place at 77.4% CV due to its bimodal 20%-versus-78% split, credit limit follows at 68.2%, next quarter spend sits at 66.3%, tenure sits at 52.6%, and annual income stands calmest at 45.4% CV.\n\n"
        "We also obey one strict boundary rule: CV% beats raw SD only on strictly positive ratio variables like spend or income, and fails whenever a metric's mean sits near zero (such as net P&L returns)."
    ),
    14: (
        "Kurtosis",
        "Even when analysts track skewness closely, credit capital and fraud teams also compute the fourth standardized moment—kurtosis—to detect extreme fat-tail exposure where textbook Gaussian assumptions break down. A true Gaussian normal curve carries a raw kurtosis of 3, and Pandas .kurt() reports Fisher excess kurtosis by subtracting 3 so a normal bell curve sits cleanly at zero.\n\n"
        "Fourth-power deviations shatter textbook bell-curve odds in consumer banking. Under a Gaussian curve, an observation exceeding four standard deviations above the mean occurs roughly once in 15,787 cases, or 0.0063%. Inside Apex's Q1 card telemetry, however, trailing spend carries +2.515 skewness and excess kurtosis of 11.594—placing ten entire accounts, or 1.0% of the portfolio, beyond four standard deviations between $20.4K and $30.3K.\n\n"
        "That is over 150 times more frequent than normal theory predicts, and individual authorization swipes across 6,000 Q1 transactions totaling $526.4K at an $87.73 average ticket climb steeper still to +3.617 skewness. Relying on naive Mean plus or minus 3 SD alert thresholds instead of non-parametric percentiles drowns fraud analysts in false positives.\n\n"
        "By contrast, age (+0.286) and NovaPay Infinite spend (+0.296) stay near-Gaussian, while skewed portfolio spend demands P99 Winsorization at $13,899 in Module 4."
    ),
    15: (
        "Covariance vs.",
        "Block 4 shifts from single-column shape to bivariate association—contrasting unit-sensitive raw Covariance against normalized Pearson correlation r and outlier-resistant Spearman rho. Sample covariance averages the products of centered deviations, turning positive when two variables rise together and negative when one rises while the other falls.\n\n"
        "Why do enterprise risk officers reject raw Covariance for ranking predictive drivers? Because Covariance multiplies raw measurement units together: converting annual income from thousands of dollars into pennies scales covariance with spend up to massive figures like +2.4e7 without changing real cardholder behavior by a single cent, making cross-feature comparison impossible.\n\n"
        "Pearson correlation r fixes that distortion cleanly by dividing covariance by both sample standard deviations, turning r into the average product of paired z-scores permanently bounded inside -1.0 to +1.0 by the Cauchy-Schwarz inequality. Still, linear Pearson r carries one known blind spot: a symmetric U-shaped curve can record r = 0.0 despite a crisp nonlinear relationship.\n\n"
        "In Apex telemetry, credit_utilization_pct versus GoodBad posts r = -0.559 as our strongest default predictor powering Module 6 to 0.8478 ROC-AUC, core spend twins hit r = +0.999 to trigger Module 5 Lasso (alpha=11.94), and ten outliers drag Prev/Next Pearson r from +0.97 down to +0.77—where Spearman rho stays invariant."
    ),
    17: (
        "CRO Risk Signal",
        "Putting our top negative correlation at r = -0.559 right next to our top positive correlation at r = +0.999 uncovers a critical modeling rule that separates seasoned credit scientists from beginners. Strong correlation is gold between an input feature X and a target outcome Y, whereas near-perfect correlation between two input predictors X1 and X2 destabilizes linear regression.\n\n"
        "First, avoid the negative-sign misconception: credit_utilization_pct correlates with GoodBad at r = -0.5590, which is far stronger in magnitude than positive income (+0.36) or credit limit (+0.36). Because healthy Good accounts (coded 1) average 24.6% utilization while Bad defaults (coded 0) surge to 59.8%, rising utilization drives default sharply higher—powering Module 6 Logistic Regression to 0.8478 ROC-AUC.\n\n"
        "Second, correlation between two predictors—prev_quarter_spend and avg_monthly_spend—hits r = +0.9990 across the 990 core accounts simply because monthly spend equals roughly quarterly spend divided by three. Leaving both redundant twins inside unregularized OLS causes near-singular matrix inversions.\n\n"
        "That exact r = +0.999 pair triggers VIF = 15.19 in Module 5, inflating coefficient standard errors 3.90 times and splitting slopes erratically—forcing us to reject raw Collinear OLS in favor of Clean OLS (R^2 = 0.9380) or scaled L1 LassoCV (alpha=11.94, R^2 = 0.9811)."
    ),
    20: (
        "Tier Means",
        "Cells 2 through 4 of Notebook 03 translate every descriptive formula into vectorized Pandas commands reconciling our portfolio down to the penny—while proving quantitatively why order-statistic metrics beat fragile extremes. Calling .agg(['mean', 'median']) prints the exact $3,850.91 mean versus $2,963.57 median, and grouping by card_tier with .agg(['count', 'mean', 'median', 'skew']) surfaces Classic's +8.48 skew versus Infinite's symmetric +0.30.\n\n"
        "In Cell 3's outlier stress test, boolean filtering for prev_quarter_spend below $18,000 isolates the exact 990 clean core accounts, proving that all ten red boxplot outliers sit strictly above $18,000 between $20,386 and $30,335. Calling .ptp() for Range returns $30,255.30 across all 1,000 accounts versus $13,753.57 across the clean core—confirming why Range fails under spikes with a +120.0% explosion.\n\n"
        "Meanwhile, Pandas s.std() applies unbiased ddof=1 by default to print $3,545.12 rather than NumPy's biased ddof=0 ($3,543.35 here, and -4.26% off on n=12 monthly slices), while s.quantile(0.75) minus s.quantile(0.25) outputs IQR of $2,315.75 full versus $2,238.22 core—only +3.5% movement.\n\n"
        "Dividing s.std(ddof=1) by s.mean() times 100 prints the scale-free CV% vector across all six continuous columns cleanly."
    ),
    27: (
        "Q15",
        "Certification Question Q15—matching Textbook Item Q3.1—tests outlier fragility across dispersion metrics cleanly: which measure of statistical spread is most heavily influenced by extreme outliers in a dataset? The exact answer is Range, defined as maximum minus minimum, whereas order-statistic measures like IQR and Median resist tail spikes.\n\n"
        "Our reconciled seed=42 portfolio math provides crystal-clear numerical proof on prev_quarter_spend. Without the ten anomalies above $18,000, the clean 990-account core records a Range of $13,754, a standard deviation of $2,879, and an IQR of $2,238. When those ten accounts between $20,386 and $30,335 enter across all 1,000 cardholders, Range explodes by +120.0% to $30,255 and standard deviation climbs +23.1% to $3,545.\n\n"
        "Why do Mean, Median, and IQR fail to match Range's distortion in Q15? Median shifts merely +0.7% ($2,943 to $2,964) and IQR nudges up only +3.5% ($2,238 to $2,316) because both discard the top and bottom quarters of the sample. By contrast, Range depends 100% on just the single highest and lowest records—giving it a zero percent breakdown point.\n\n"
        "Whenever a certification prompt asks which spread metric distorts most severely under extreme outliers, Range is always the unambiguous choice."
    ),
    31: (
        "Decision Tree",
        "Turning formulas and exam concepts into daily practice, this four-step Statistical Decision Tree ensures we pick the right metric for every banking distribution instead of forcing Gaussian shortcuts onto skewed ledgers. Step 1 always starts by plotting histograms and boxplots first to expose multimodality and isolated outlier dots.\n\n"
        "Step 2 checks symmetry using absolute skewness below 0.5. Only when near-symmetry holds does parametric mean plus or minus standard deviation describe typical customers cleanly; whenever skewness exceeds 0.5, Median and IQR replace Mean plus or minus SD alongside scale-free CV% on positive ratio variables. Step 3 plots X against Y to choose Pearson r for clean linear trends or Spearman rho instead when extreme outliers or curved monotonic trends appear.\n\n"
        "Applying that tree across Apex's two extreme tiers proves why one statistical rule fails across the bank. On skewed NovaPay Classic (+8.48 skewness, 152.6% CV), using Gaussian Mean +/- SD bands generates absurd negative spend bounds, so customer benchmarks rely on the $656 Median and $2,090 IQR while capping $21K–$30K spikes at Module 4 P99 ($13,899).\n\n"
        "On symmetric NovaPay Infinite (+0.30 skewness, 15.4% CV), Mean $8,540 +/- $1,316 aligns closely with the $8,543 Median—and global IQR fences ($7,763) must never clip VIPs."
    ),
    32: (
        "Gaussian",
        "Textbook 68-95-99.7% empirical bell-curve rules work gracefully on symmetric portfolios and fail absurdly on right-skewed credit cards, giving us a one-second diagnostic shortcut to catch wrong statistical assumptions. On near-symmetric NovaPay Infinite with +0.30 skewness, Mean $8,540 plus or minus one standard deviation of $1,316 yields $7,224 to $9,856—covering roughly 68% of VIPs—and two standard deviations span $5,908 to $11,172, tracking actual Infinite quartiles cleanly.\n\n"
        "Now apply that exact same Gaussian shortcut to skewed NovaPay Classic, where mean spend is $1,564, standard deviation is $2,387, and skewness reaches +8.48. Subtracting one standard deviation from the mean produces $1,564 minus $2,387, which equals minus $823! Claiming normal NovaPay Classic spend starts at minus $823 makes zero physical sense because quarterly card spend cannot fall below zero.\n\n"
        "When symmetry collapses, Chebyshev's inequality guarantees at least 75% within two standard deviations for any finite-variance dataset, yet empirical order-statistic percentiles [Q1, Median, Q3] outperform both Gaussian intervals and loose Chebyshev bounds cleanly.\n\n"
        "That delivers an instant audit check: whenever standard deviation exceeds the mean—pushing CV% above 100%, as in Classic's 152.6%—reject Gaussian intervals immediately in favor of Median, IQR, and percentile thresholds."
    ),
    33: (
        "Cheat Sheet",
        "Here is our complete Module 3 formula and Pandas one-liner cheat sheet, pinning every mathematical definition, seed=42 anchor, and failure guard onto one bookmark beside 03_Descriptive_Stats_Portfolio.ipynb. For central tendency on prev_quarter_spend, arithmetic mean via s.mean() reconciles CFO totals ($3,850.91 x 1,000 = $3.85M), whereas order-statistic median via s.median() anchors typical customer targeting ($2,963.57) without outlier bias.\n\n"
        "For dispersion, sample standard deviation via s.std(ddof=1) reads $3,545.12—reminding engineers never to call bare np.std() with its biased ddof=0 default in financial volatility audits. Resistant IQR subtracts s.quantile(0.25) from s.quantile(0.75) to yield $2,315.75 (shifting only +3.5% under spikes), whereas fragile Range via s.ptp() leaps +120.0% to $30,255.30.\n\n"
        "Scale-free coefficient of variation divides s.std(ddof=1) by s.mean() times 100—beating incompatible raw SDs at 92.1% portfolio-wide, 15.4% for Infinite, and 152.6% for Classic—while sample skewness via s.skew() reads +2.515.\n\n"
        "Finally, df.corr(numeric_only=True) computes normalized Pearson r inside [-1, +1] rather than unit-warped Covariance, exposing utilization risk at -0.559 and spend collinearity at +0.999."
    ),
    36: (
        "Statistical Clinics",
        "Welcome to the fifteen-part Buffer and Deep-Dive Reserve for Module 3, built for quantitative teams ready to unpack mathematical derivations, executive budgeting clashes, and extra fluency drills ahead of Module 4—and why each chosen statistical method outperforms naive alternatives.\n\n"
        "Track A covers mathematical foundations and Python precision: proving why sample variance squares deviations for smooth derivatives and variance additivity rather than linear MAD, introducing Median Absolute Deviation z-scores, quantifying the exact -4.26% Excel versus NumPy ddof=0 error on n=12 slices, compressing +2.515 and +3.617 skew via np.log1p(), and choosing among Pearson, Spearman, and Kendall tau-b.\n\n"
        "Track B tackles executive judgment and visual honesty: resolving the CFO Mean versus CMO Median boardroom debate, exposing why summary r = +0.818 without plots misleads via Anscombe's Quartet, stratifying conditional risk signals to catch Simpson's Paradox, and mapping quantile ladders straight to P99 = $13,899 instead of Global IQR ($7,763).\n\n"
        "Track C links r = +0.999 algebraically to VIF = 15.19, sets PSI baselines, removes Pandas FutureWarnings, aligns a ten-term lexicon, and drills six rapid flashcards."
    ),
    38: (
        "Volatility Trap",
        "Earlier we saw that Bessel's ddof=1 versus ddof=0 difference appeared tiny across 1,000 cardholders—just $3,545.12 versus $3,543.35, a $1.77 gap. Here is concrete proof from our actual 2025 monthly_portfolio_df slice showing exactly why omitting ddof=1 creates a material financial reporting error on small monthly series.\n\n"
        "When we slice the first twelve months of 2025 total_portfolio_spend—where sample size n equals 12—Pandas m25.std() divides squared deviations by n minus 1, or 11 degrees of freedom, returning $132,377.79 and matching Excel's =STDEV.S() identically. By contrast, calling bare NumPy np.std(m25) silently uses ddof=0 (dividing by 12 instead of 11) and returns $126,742.20—understating monthly revenue volatility by -4.26%, or $5,636 per month in missing risk sensitivity.\n\n"
        "Adding ddof=1 explicitly inside NumPy snaps the figure right back to $132,377.79. By contrast, Scikit-Learn's StandardScaler works cleanly despite using ddof=0 internally because StandardScaler scales training and test columns by the exact same constant ratio without altering model rankings or relative distances.\n\n"
        "In Treasury reports, VaR limits, and statistical t-tests, however, forgetting ddof=1 is almost always why Python disagrees with Excel's STDEV.S—making explicit ddof=1 mandatory."
    ),
    40: (
        "Three Correlation",
        "Experienced risk modelers choose among three distinct correlation lenses—Pearson r, Spearman rank rho, and Kendall's tau-b—depending on whether features are linear, skewed by outliers, or packed with discrete integer ties. Rather than running Pearson blindly on every column pair, matching correlation to underlying geometry prevents dropping strong nonlinear or rank signals.\n\n"
        "All three measures stay strictly bounded inside -1.0 to +1.0, yet each responds differently to anomalies. Pearson r measures standardized linear covariance and shines on clean continuous pairs like Credit Limit at +0.92 versus next quarter spend. Spearman rho runs Pearson over sorted rank integers from 1 to N, shielding the +0.97 Prev/Next relationship when ten outliers drag raw Pearson down to +0.77, and scoring +1.0 on any smooth nonlinear monotonic curve.\n\n"
        "Discrete ordinal features with heavy ties expose where Spearman's average-rank adjustment blurs slightly and Kendall's tau-b excels. In late_payments_12m, 712 of 1,000 cardholders sit tied at zero alongside discrete counts at 1 and 2+; Kendall's tau-b compares concordant versus discordant pairs directly while normalizing for ties.\n\n"
        "Running pearsonr, spearmanr, and kendalltau together avoids misdiagnosing skewed or tied credit predictors."
    ),
    41: (
        "Boardroom Clash",
        "This executive scenario captures one of the most frequent clashes in corporate data science: Finance insists on publishing the $3,850.91 quarterly spend mean, while Marketing insists on benchmarking the $2,963.57 median. Rather than picking a single winner and breaking the other department's P&L, the Principal Data Scientist shows why forcing one metric onto both mandates fails.\n\n"
        "Finance's math is airtight for revenue reconciliation: 1,000 cardholders multiplied by the $3,850.91 mean equals $3,850,911.53 in total quarterly spend, generating $71,241.86 in interchange fees at 1.85%. Replacing Mean with the $2,963.57 Median erases $887,341 of real spent volume from the income statement, and inside NovaPay Classic with 278 accounts, using the $656 median loses over $252,000 of real Classic volume.\n\n"
        "Conversely, Marketing's behavioral math fails if built on skewed Means: setting cashback quotas at $3,851 portfolio-wide or $1,564 inside Classic chases $30K tail accounts while discouraging 50% to 70% of everyday Classic cardholders whose baseline sits at $655.56.\n\n"
        "Our Dual-Statistic Reporting Contract resolves the clash permanently: pair Total Pool and Mean ($3.85M and $3,850.91) for Finance alongside Typical Cardholder Median and IQR ($2,963.57 and $2,316) for Marketing."
    ),
    42: (
        "Anscombe",
        "Statistician Francis Anscombe proved in 1973 why visual charting in Module 2 and descriptive statistics in Module 3 must always travel together—and why trusting summary numbers without scatter plots fails in production modeling. He constructed four 11-point datasets whose summary statistics match almost identically: Mean X = 9.0, Mean Y = 7.50, SD X = 3.32, SD Y = 2.03, Pearson r = +0.818, and identical OLS line Y = 3 + 0.5X.\n\n"
        "The moment those four point clouds hit a scatter plot, four completely incompatible structures appear. Dataset I is a healthy linear trend where OLS fits naturally; Dataset II is a smooth curved parabola where a straight line misses systematic curvature; Dataset III is a near-exact line hijacked by one vertical outlier; and Dataset IV sits stacked vertically at X = 8 except for one high-leverage point at X = 19.\n\n"
        "Apex National Bank's actual portfolio mirrors Anscombe Dataset III right inside Notebook 03. Across our 990 clean core accounts, annual_income_k and prev_quarter_spend align tightly at r = +0.81, yet injecting our ten extreme spend anomalies drags raw portfolio Pearson r down to +0.63.\n\n"
        "Summary tables confirm numeric precision, while scatterplots and residual plots stop analysts from shipping broken linear fits."
    ),
    45: (
        "Destabilizes",
        "Let us unpack the exact matrix algebra linking Module 3's correlation alert—r = +0.9990 between prev_quarter_spend and avg_monthly_spend—directly to Module 5's Variance Inflation Factor of 15.19, proving why unregularized Collinear OLS fails despite high R-squared. For any predictor X_j, regressing it on all remaining inputs produces an auxiliary R-squared_j, and VIF equals 1 divided by (1 minus R-squared_j).\n\n"
        "Across our portfolio, R-squared_j reaches 0.9342—driven by that +0.9990 twin link—meaning 1 minus 0.9342 shrinks to 0.0658, and 1 divided by 0.0658 equals an exact VIF of 15.19. That exceeds both the moderate amber warning at VIF > 5 and the serious SR 11-7 violation ceiling at VIF > 10, inflating coefficient standard errors by the square root of 15.19, or 3.90 times.\n\n"
        "That triggers the collinear coefficient paradox: because +12 times prev_quarter_spend plus 2,147 times avg_monthly_spend produces virtually identical predictions to +2,150 times prev_quarter_spend minus zero times avg_monthly_spend, weights whip erratically under tiny sample updates even when overall R-squared looks great at 0.9809.\n\n"
        "Modules 4 and 5 reject raw Collinear OLS: dropping redundant avg_monthly_spend yields Clean OLS (R^2 = 0.9380), while scaled L1 LassoCV (alpha=11.94) stabilizes twins to win at R^2 = 0.9811 and $447 RMSE."
    ),
    49: (
        "Intuition Checks",
        "Before revealing our answer key, let us put our statistical reflexes to a 90-second lightning test across six rapid-fire prompts—contrasting each chosen metric against its tempting exam distractor without calculators or laptops. Flashcard A tests direction ordering for Question Q16: with portfolio spend Mean sitting at $3,851 and Median at $2,964, is the distribution positive right-skewed rather than negative left-skewed?\n\n"
        "Flashcard B targets dispersion resistance for Question Q15: removing ten extreme accounts drops Range from $30,255 down to $13,754—among Range, Standard Deviation, and IQR, which metric resists outliers best and which distorts worst? Flashcard C challenges correlation bounds for Question Q17: why must sample Pearson r never equal +1.25 or -1.08, and what is the exact valid interval?\n\n"
        "Flashcard D tests Python default precision: between Pandas df['s'].std() and bare NumPy np.std(arr), which one divides by N minus 1 (ddof=1) rather than N out of the box? Flashcard E tackles the negative-sign trap: comparing r_1 = -0.559 against r_2 = +0.440, which pair carries stronger linear correlation?\n\n"
        "Finally, Flashcard F asks why raw prev_quarter_spend and avg_monthly_spend at r = +0.999 destabilize standard Ordinary Least Squares."
    ),
}

MOD4_BODY_PATCHES = {
    2: [
        (
            "9 Bureau NaNs (S3) → VIP IQR Collateral 73.8% vs P99 (S7–S10) → CreditHistory A34 Paradox (S12–S14) → 17-Col Matrix & NB04 Lab (S16–S25).",
            "Median vs Zero-Fill NaNs (S3–S6) → Tier P99 vs Global IQR (S7–S10) → OHE vs Ordinal A34 (S12–S14) → StandardScaler & Split-First Pipeline (S16–S25).",
        )
    ],
    3: [
        (
            "Median imputation (n=1,000) preserves the exact 26.83% median and shifts Std Dev by only 0.11 pts while retaining all 1,000 customer_ids. NEVER fill missing credit utilization with 0!",
            "Reject dropna() (loses 9 IDs & breaks live API scoring), Mean-fill (shifts skewed median 26.83% → 27.18%), and 0-fill (hides risk)—Train Median locks 26.83% across all 1,000 cards.",
        )
    ],
    4: [
        (
            "In live credit scoring pipelines, dropping NaN rows means refusing to generate a score for an active cardholder—ALWAYS build an explicit SimpleImputer in production!",
            "Listwise dropna() crashes live scoring APIs and biases MAR/MNAR cohorts—SimpleImputer(strategy='median', add_indicator=True) preserves all 1,000 IDs and retains missingness signals.",
        )
    ],
    5: [
        (
            "Setting add_indicator=True on SimpleImputer(strategy='median') fills 26.83% AND appends a binary missingindicator feature in case missingness itself correlates with default!",
            "Median + add_indicator=True beats both dropna() (drops 9 rows) and Mean/Zero-fill (distorts +0.758 skew or invents 0% debt), keeping 26.83% center exact with MNAR coverage.",
        )
    ],
    7: [
        (
            "Left: Global IQR fence ($7,763) slices through NovaPay Infinite VIPs; P99 cap ($13,899) + flag isolates the 10 true anomalies. Right: A34 hits 81.0% Good vs 44.1% A30 — ALWAYS One-Hot Encode (drop='first')!",
            "Global IQR ($7,763) wrongly flags 73.8% of Infinite VIPs (vs Tier P99 $13,899 saving 158/160 VIPs), while non-monotonic A30–A34 (81.0% vs 44.1%) forbids fake 0–4 ordinal ints.",
        )
    ],
    9: [
        (
            "Remember Module 1: NovaPay Infinite is only 16% of accounts (160) yet drives 35.5% of spend ($1.37M) at 6.87% default! Clobbering 118/160 Infinite VIPs destroys Model 5 spend forecasts!",
            "Pooled Global IQR ($7,763) clips 118/160 NovaPay Infinite VIPs (73.8% of Apex's $1.37M margin engine!)—switching to Tier-Aware P99 ($13,899) isolates ONLY the 10 true spikes.",
        )
    ],
    14: [
        (
            "Almost 4 out of 5 cardholders (79.63%) hitting 2+ trailing late payments default—justifying automatic credit-line freezes paired with utilization monitoring.",
            "Linear slopes miss step-function risk: default jumps 4.17× from 0 lates (19.10%) to 2+ lates (79.63%), proving why delinquency threshold indicators beat raw linear assumptions.",
        )
    ],
    15: [
        (
            "Generic AI tools don't know payments economics; banking ratios (Spend / Credit Limit = line velocity, Util / Income = debt-to-earnings burden) unlock true predictive lift.",
            "Generic AutoML polynomials miss domain mechanics—interpretable banking ratios (Util/Income r=-0.587, Spend/Limit r=-0.277) deliver stronger ECOA-defensible lift than raw inputs.",
        )
    ],
    16: [
        (
            "Remember to drop spend_capped vs raw prev_quarter_spend redundancy and inspect VIF before leaving all ratios inside unregularized OLS (Module 5)!",
            "Engineered ratios outperform raw inputs (Util/Income r=-0.587), provided we drop raw prev_quarter_spend redundancy instead of leaving duplicate uncapped columns inside OLS.",
        )
    ],
    17: [
        (
            "Audit X.columns explicitly right before train_test_split: confirm customer_id, true_persona, and cross-mandate targets never slip into X!",
            "Unlike naive pipelines that keep all table columns, explicitly purging customer_id, true_persona, and cross-mandate future targets stops fake 99% leakage before splitting.",
        )
    ],
    19: [
        (
            "If you ever CANNOT winsorize heavy tails beforehand, RobustScaler() scales by (x - Median) / IQR—completely immune to $30,335 anomalies!",
            "MinMaxScaler [0, 1] crushes 990 normal cards into [0, 0.35] under a $30,335 outlier—use StandardScaler after P99 capping (or RobustScaler when capping is barred).",
        )
    ],
    20: [
        (
            "ANY model using Regularization Penalties (Ridge/Lasso), Gradient Weights (LogReg), or Euclidean/Variance Distances (K-Means/Ward/PCA) MUST scale; Tree threshold splits are scale-invariant!",
            "Unscaled dollars drop Mod 7 K-Means ARI from 0.9946 to 0.5404 and warp Lasso penalties—scale penalized/distance models via StandardScaler, while leaving Trees unscaled for plain-dollar rules.",
        )
    ],
    21: [
        (
            "Exact exam question: Why MUST SimpleImputer, StandardScaler, and OneHotEncoder be fit STRICTLY on X_train and only .transform() called on X_test? To prevent Data Leakage!",
            "Calling .fit_transform() before train_test_split leaks X_test medians, P99 caps, and variances into training—always split FIRST and call .transform(X_test) only (Q19).",
        )
    ],
    22: [
        (
            "Wrapping preprocessor + estimator into one Pipeline([('prep', preprocessor), ('clf', LogisticRegression())]) lets Apex serialize ONE .joblib artifact guaranteeing identical live scoring!",
            "Instead of fragile manual notebooks that re-scale test folds separately and drift in prod, ColumnTransformer + Pipeline locks train-only fit states into one deployable .joblib artifact.",
        )
    ],
    24: [
        (
            "Verify every output matches the reconciled seed=42 numbers on Slide 25 before entering certification review!",
            "Compare listwise drop (991 rows) vs Median Impute (1,000 rows, 26.83%) and check Mean=0/SD=1 on X_train during the 10-min sprint—exact parity sits on Slide 25.",
        )
    ],
    25: [
        (
            "100% numeric reconciliation confirmed across missingness, P99 outlier capping, delinquency nonlinearity, and leak-free ColumnTransformer output.",
            "Task 2 proves Median imputation preserves all 1,000 IDs at 26.83% (whereas dropna cuts 9 rows), and Task 4 confirms (750, 17) scaling without X_test leakage.",
        )
    ],
    28: [
        (
            "Ask one question before every preprocessing step: 'Would my model know this exact median, cap, or standard deviation when scoring ONE live customer tomorrow morning?'",
            "Eliminate Q19 traps cleanly: fitting imputer/scaler before splitting or on all 1,000 rows leaks holdout test stats—only X_train.fit() -> X_test.transform() stays leak-free.",
        )
    ],
    32: [
        (
            "Reorder even one step—like scaling BEFORE computing spend / credit_limit—and 0 / 0 standardized divisions explode to infinity!",
            "Order matters: compute business ratios BEFORE StandardScaler (never after, where zero-centered denominators cause 0/0 explosions!) and split BEFORE fitting any imputer.",
        )
    ],
    33: [
        (
            "Spend 50% of project rigor on Module 4 Diagnostics & Pipelines so Modules 5, 6, and 7 execute seamlessly with zero structural surprises.",
            "Module 4 beats throwing raw tables at complex algorithms: Tier P99 saves 118 Infinite VIPs (vs Global IQR), P99 + ratios cut Lasso RMSE 72%, and zero-leak pipelines clear SR 11-7.",
        )
    ],
    34: [
        (
            "Hours 1–8 built an unshakeable data foundation (20/29 Cert competencies complete). Now pivot straight into Supervised Modeling in Hours 9–16!",
            "Unlike rushed pilots that model dirty tables on Hour 1, Hours 1–8 eliminated join drops, NaN bias, and IQR VIP destruction—unlocking 20/29 cert competencies before Day 2 ML.",
        )
    ],
    35: [
        (
            "Question heading into Regression: Notice Max Error drops from $13,901 (Simple OLS) to $6,496 (Clean Multiple OLS) to $1,195 (Lasso α=11.94)—what does Lasso do to redundant predictors cleanly?",
            "Module 4's clean 17-col matrix powers Module 5: Max Error plunges from $13,901 (Simple OLS) → $6,566 (Clean OLS) → $1,195 (Lasso α=11.94) as L1 zeroes noisy clutter cleanly!",
        )
    ],
    37: [
        (
            "In regulated retail banking, ALWAYS run the missingness default-rate check before throwing away rows—if missingness correlates with bad outcomes, dropping rows biases underwriting!",
            "Check default rates on NaN vs non-NaN rows (~33.3% vs ~30.8% MCAR check) before choosing Median+indicator over dropna—blind deletion biases MAR/MNAR risk portfolios.",
        )
    ],
    38: [
        (
            "Sub-classing BaseEstimator + TransformerMixin takes 12 lines and turns any manual notebook outlier cap into an enterprise-grade, GridSearchCV-safe component!",
            "Hardcoding a static $13,899 scalar leaks validation quantiles inside CV loops—a 12-line BaseEstimator Winsorizer computes P99 inside each CV training fold automatically.",
        )
    ],
    40: [
        (
            "Notice why min(5, 2) - 1 = 1 reduces Cramér's V on any binary (GoodBad) cross-tab nicely to sqrt(χ² / N)—fast mental math in live executive meetings!",
            "Raw chi-square (38.53) inflates 100× when sample size scales 100×, misleading big-data teams—dividing N out via Cramér's V = 0.196 gives a scale-free signal strength gauge.",
        )
    ],
    43: [
        (
            "Keep StandardScaler (Mean=0, SD=1) vs MinMaxScaler ([0,1]) sharp for Q20, and keep RobustScaler ready in your toolkit whenever raw outlier caps aren't permitted.",
            "Choose StandardScaler over MinMaxScaler [0,1] on capped financial data (MinMax collapses 99% of cards if one spike leaks through), and use RobustScaler when P99 clipping is forbidden.",
        )
    ],
    44: [
        (
            "Any binary feature active on <= 1% of accounts (n=10, only ~2–3 in a 25% test split!) must pass k-fold cross-validation stability checks before underwriting approval.",
            "Keeping spend_outlier_flag blindly on only n=10 rows risks small-sample overfitting in 250-card test splits—validate sparse binary flags across k-fold CV before production approval.",
        )
    ],
    46: [
        (
            "Before keeping ANY feature in X: verify the exact timestamp when that column is recorded—any post-event behavior (next_quarter_spend when predicting GoodBad) is illegal Target Leakage!",
            "Reject post-T0 columns like next_quarter_spend in risk models or collections flags in origination—audit timestamp availability at decision time T0 instead of chasing fake 0.99 AUC.",
        )
    ],
    47: [
        (
            "One single call—preprocessor.set_output(transform='pandas')—preserves every engineered column name all the way into Module 5 Lasso weights and Module 6 SHAP charts!",
            "Default ColumnTransformer strips column names into anonymous NumPy arrays—calling .set_output(transform='pandas') preserves exact names for Lasso and SHAP auditing.",
        )
    ],
    49: [
        (
            "Poll every card A–F before revealing Slide 50's Answer Key and launching Module 5 Regression!",
            "Test all 6 preprocessing contrasts cold—Median vs 0-fill, P99 vs Global IQR, OHE vs Ordinal, StandardScaler vs MinMax, and split-first Pipelines—before Slide 50.",
        )
    ],
}

MOD4_NOTES_UPDATES = {
    3: (
        "Missingness Audit",
        "Opening Block 1, our canonical audit of bureau_snapshot_df (1,000 rows by 6 columns) reveals exactly where Apex National Bank's missing-data exposure lives before we transform a single column. Five bureau fields—annual_income_k, credit_limit, prev_quarter_spend, tenure_months, and late_payments_12m—have zero missing values, while credit_utilization_pct contains exactly 9 NaNs, or 0.9% of the portfolio. That matters enormously because Module 3 established credit_utilization_pct as our single strongest continuous default driver at Pearson r = -0.5590.\n\n"
        "Across the 991 non-null records, credit_utilization_pct posts a Mean of 35.58%, a Median of 26.83%, and a Sample Standard Deviation of 27.50%. Why do we reject all three tempting shortcuts—listwise dropna, Mean imputation, and Zero-fill? Listwise deletion discards nine active customer IDs, shrinks coverage from 1,000 down to 991, and crashes live scoring APIs whenever a bureau feed times out.\n\n"
        "Meanwhile, replacing those nine blanks with the sample Mean of 35.58% distorts our right-skewed (+0.758) utilization distribution, pushing the median upward from 26.83% to 27.18%, while filling missing credit utilization with 0.0% commits an even worse error by disguising unverified risk as zero-debt credit capacity.\n\n"
        "Choosing train-only Median imputation retains all 1,000 customer IDs, locks the exact 26.83% median, and shifts standard deviation by barely 0.11 points to 27.39%."
    ),
    4: (
        "MCAR / MAR / MNAR",
        "Before reaching for .fillna() in enterprise risk modeling, we classify why data vanished using Rubin's formal missing-data framework across three mechanisms: MCAR, MAR, and MNAR. Missing Completely At Random (MCAR) means the probability of a blank cell is unrelated to both known and missing numbers—such as a random 0.9% bureau API timeout hitting NovaPay Classic and NovaPay Infinite alike.\n\n"
        "Missing At Random (MAR) means missingness depends systematically on recorded columns like card_tier or account tenure, whereas Missing Not At Random (MNAR) is the high-risk regime where missingness depends on the unobserved distressed balance itself, such as strained borrowers suppressing delinquent trade lines.\n\n"
        "Distinguishing these mechanisms explains why simply running dropna() fails in production banking: Linear Regression, Lasso, and Logistic Regression throw ValueError on any NaN, yet dropping missing rows introduces severe selection bias under MAR or MNAR while refusing to score live applicants whenever bureau feeds lag.\n\n"
        "Instead of dropping accounts or filling with zero, fitting SimpleImputer(strategy='median', add_indicator=True) strictly on X_train guarantees zero test leakage, preserves 100% customer coverage at the 26.83% training median, and retains a binary missingness indicator in case missingness carries hidden MNAR default risk."
    ),
    7: (
        "P99 Spend Cap",
        "Opening Block 2, our paired canonical EDA findings chart proves why two naive textbook defaults fail severely on Apex National Bank's 1,000 cardholders—and why Tier-Aware P99 Winsorization plus One-Hot Encoding solve them cleanly. On the left tier-by-tier spend boxplot, the dotted gray Global Tukey IQR upper fence sits at $7,763, slicing straight through the middle of the NovaPay Infinite distribution—below Infinite's $8,543 median!\n\n"
        "Applying one portfolio-wide quartile cutoff across stratified banking tiers wrongly brands nearly three-quarters of healthy NovaPay Infinite VIPs—Apex's $1.37M margin engine—as broken outliers. Raising the threshold to the dashed gold 99th percentile at P99 = $13,899 preserves legitimate Infinite spending while isolating ONLY the 10 true injected anomalies above $18,000 stretching past $30,000.\n\n"
        "On the right stacked bar chart, CreditHistory codes A30 through A34 expose why naive ordinal integer encoding (0 through 4) also fails (chi-square = 38.5, Cramér's V = 0.20). Healthy Good repayment climbs from 44.1% on A30 to 55.3% on A31 and 66.6% on A32, then dips to 61.3% on A33 before surging to 81.0% on A34.\n\n"
        "Because risk moves non-monotonically across A30–A34, we reject ordinal integers and enforce drop='first' One-Hot Encoding alongside P99 Winsorization."
    ),
    9: (
        "Global IQR ($7,763)",
        "Quantifying exact tier-by-tier headcounts proves mathematically why naive Global Tukey IQR filtering backfires severely across Apex National Bank's four NovaPay tiers compared with Tier-Aware P99 Winsorization. A pooled $7,763 upper fence flags 167 accounts—16.7% of the entire bank—with catastrophic collateral skew concentrated squarely on our most profitable customers.\n\n"
        "Inside entry tiers, just 2 of 278 Classic accounts (0.7%) and 6 of 332 Platinum accounts (1.8%) exceed $7,763. Moving up-market, 41 of 230 Signature accounts (17.8%) get flagged, and an astonishing 118 out of 160 NovaPay Infinite VIPs (73.8%) get misclassified as anomalies! Connecting that back to Module 1 P&L economics exposes the disaster: those 160 Infinite cards represent just 16% of accounts yet drive $1.37 million—35.5% of quarterly spend—at a portfolio-best 6.87% default rate.\n\n"
        "Clipping 73.8% of Apex's core margin engine destroys Module 5 CFO spend forecasting accuracy and understates VIP value. Instead of pooled IQR, switching to Tier-Aware P99 Winsorization at $13,899.10 cuts maximum spend from $30,335 down to $13,899 (-54% range), isolates the 10 true anomalies, and leaves 158 of 160 healthy Infinite VIPs intact.\n\n"
        "Every outlier rule in banking must fit strictly inside X_train and respect tier economics rather than blind global percentiles."
    ),
    16: (
        "Engineered Ratios",
        "Our master ratio catalogue defines four engineered NovaPay and Apex banking primitives—showing why domain-specific financial ratios outperform feeding raw uncorrelated columns or generic polynomial grids into risk models. First, utilization_income_stress divides imputed credit utilization by annual_income_k, emerging as our strongest composite default signal (r = -0.587 in master design and -0.547 in Notebook 04 Cell 11).\n\n"
        "Second, spend_to_limit_ratio divides P99-capped spend_capped by credit_limit, capturing quarterly credit-line turnover velocity at r = -0.2768 against GoodBad while keeping Infinite VIP spend intact below $13,899. Third, income_to_limit_ratio divides annual_income_k by credit_limit to index liquidity cushion cleanly at r = -0.2702.\n\n"
        "Fourth, avg_ticket_size divides spend_capped by np.maximum(total_txn_count_qtr, 1) rather than dividing blindly by raw transaction counts, preventing division-by-zero crashes on our four dormant zero-swipe cards while isolating $344 Infinite luxury tickets for Module 7 K-Means segmentation.\n\n"
        "Crucially, we include spend_outlier_flag and drop raw redundant prev_quarter_spend instead of leaving duplicate columns that distort OLS, giving compliance teams clear features defensible under ECOA."
    ),
    17: (
        "Target Isolation",
        "Prior to calling train_test_split or fitting any Scikit-Learn estimator, enterprise governance mandates a strict Target Isolation and Collinearity Pruning audit rather than letting all 16 raw table columns enter feature matrix X indiscriminately.\n\n"
        "Three non-feature columns must be excluded unconditionally. First, customer_id strings (APEX-10001 through APEX-11000) are arbitrary IDs carrying zero out-of-sample generalization; unpruned trees memorize ID ranges instead of risk behavior. Second, cross-mandate future targets must stay strictly quarantined by decision timeline: Module 5 CFO forecasting predicts next_quarter_spend and MUST exclude GoodBad, while Module 6 CRO default scoring predicts GoodBad and MUST exclude next_quarter_spend—because defaulted cards drop toward $0 spending afterward, giving models fake 99% retrospective accuracy that fails on Day-0 applicants.\n\n"
        "Third, Module 7 CMO K=4 clustering runs strictly unsupervised, stripping true_persona, GoodBad, and next_quarter_spend completely from X rather than cheating with target labels, reserving true_persona solely for post-hoc ARI = 0.9946 validation.\n\n"
        "Finally, isolating Module 3's collinear pair—prev_quarter_spend versus avg_monthly_spend at r = +0.999 and VIF = 15.19—prepares Module 5 to choose LassoCV (R^2 = 0.9811) over unstable Collinear OLS."
    ),
    19: (
        "Stress-Ratio",
        "Our empirical scaling and ratio diagnostics plot proves both the predictive lift of engineered banking ratios and why StandardScaler outperforms MinMaxScaler [0, 1] under residual dollar tails. On the left stratification boxplot across GoodBad, Bad (0) defaulters record a median utilization_income_stress of 1.28 versus just 0.19 for healthy Good (1) cardholders—nearly a sevenfold surge capturing joint debt-to-income strain.\n\n"
        "On the right density comparison under extreme spend tails, the mathematical flaw of choosing MinMaxScaler [0, 1] stands out sharply. Because MinMaxScaler places (max minus min) in its denominator, one extreme $30,335 outlier grabs score 1.0 and crushes 990 normal cardholders into a tight spike between 0.0 and 0.35, destroying nearly two-thirds of behavioral separation across tiers.\n\n"
        "Teal StandardScaler instead divides by training-fold standard deviation sigma, centering accounts smoothly around Mean = 0.0 with unit SD = 1.0 so genuine NovaPay Platinum, Signature, and Infinite VIP spend separation stays preserved across regression, logistic odds, and clustering without leaking test moments.\n\n"
        "Whenever banking policy forbids P99 Winsorization beforehand, RobustScaler offers a resilient alternative by scaling via (x - Median) / IQR cleanly without outlier collapse."
    ),
    20: (
        "MUST Be Scaled",
        "Our scaling governance matrix divides every algorithm across Modules 5, 6, and 7 into two clear buckets so teams never skip scaling on distance/penalized models nor waste time scaling tree splits. Every algorithm optimizing shrinkage penalties, gradient weights, or Euclidean distances belongs on the MUST SCALE side backed by StandardScaler inside a Scikit-Learn Pipeline.\n\n"
        "That mandatory StandardScaler cohort spans Module 5 RidgeCV, LassoCV (alpha = 11.94), and ElasticNetCV, Module 6 Logistic Regression (ROC-AUC 0.8478), and Module 7 K-Means clustering, Agglomerative Ward linkage, and PCA. Why must we reject unscaled inputs here? Because unscaled $40K limits against 1.5 late payments make penalty alpha tax tiny-unit features unevenly and cause spend variance to swamp cross-border travel 57,900 to 1—collapsing K-Means ARI from 0.9946 down to 0.5404!\n\n"
        "On the SCALE-INVARIANT side sit Module 6 Decision Trees (unpruned and pruned d=4) and our 200-tree Random Forest (max_depth=6). Because binary inequalities like utilization > 49.5% or Spend <= $3,400 depend purely on rank order, monotonic scaling changes tree accuracy by 0%.\n\n"
        "Keeping trees unscaled preserves plain-English dollar rules for Credit Officers while StandardScaler safeguards leak-free linear and clustering geometry."
    ),
    21: (
        "Split FIRST",
        "Certification Question 19 establishes the single most important engineering boundary protecting ML validity and Federal Reserve SR 11-7 compliance: run train_test_split FIRST, and fit all imputers, P99 Winsorization caps, OneHotEncoders, and StandardScalers strictly inside X_train before calling .transform(X_test).\n\n"
        "Why must teams reject the common shortcut of calling .fit_transform() across all 1,000 rows prior to splitting? Because in Python it executes silently with zero exceptions—yet holdout test rows inject their future medians, standard deviations, and upper quantiles backward into training constants. That leaks unseen test distributions into fitted weights and manufactures inflated validation AUC or RMSE scores that collapse abruptly on live customers.\n\n"
        "Even worse, scaling X_train once globally prior to 5-fold cross-validation in Module 6 GridSearchCV leaks validation-fold statistics straight into the four training folds on every hyperparameter step.\n\n"
        "In the zero-leakage standard, partitioning X_train (750 or 800 rows) and X_test FIRST, fitting the 26.83% training median, the $13,899 P99 ceiling protecting Infinite VIPs, OHE(drop='first'), and StandardScaler inside ColumnTransformer and Pipeline on X_train guarantees 0.0% test leakage across holdouts and CV folds."
    ),
    25: (
        "Guided Lab Solutions",
        "Reconciling every Cell 11 output confirms 100% numeric consistency across our seed=42 benchmark while proving empirically why each Module 4 pipeline choice beats naive alternatives prior to Module 5. In Task 1, among our engineered ratios, spend_to_limit_ratio leads GoodBad correlation at r = -0.2768, followed by income_to_limit_ratio at r = -0.2702 and avg_txn_ticket at r = +0.0203 (valuable for isolating $344 Infinite travel tickets in Module 7), while utilization_income_stress drives composite separation at -0.5473 in Cell 11 (-0.587 master).\n\n"
        "In Task 2, both df_dropped and df_med_imp show zero total NaNs, yet listwise dropna truncates active portfolio reach down to 991 accounts instead of preserving all 1,000 customer IDs at exact 26.83% median and 27.39% standard deviation under Median imputation.\n\n"
        "In Task 3, converting Good=1 survival into default probability proves why linear assumptions miss risk cliffs: default surges 4.17x from 19.10% at 0 late payments up to 79.63% at 2+ late payments.\n\n"
        "In Task 4, prep.fit_transform(X_train) produces a (750, 17) matrix at Mean = 0.00 and SD = 1.00, while (250, 17) X_test transforms cleanly via frozen constants rather than leaking test moments."
    ),
    33: (
        "Feature Hygiene",
        "Executive teams occasionally mistake CRISP-DM Phase 3 Data Preparation for routine janitorial cleanup, yet these four reconciled business outcomes prove why Module 4 Feature Hygiene outperforms chasing ever-more-complex models on raw dirty data.\n\n"
        "First, choosing Tier-Aware P99 Winsorization ($13,899) over textbook Global IQR ($7,763) spares 118 out of 160 NovaPay Infinite VIPs from destructive clipping, safeguarding estimation integrity across Apex's $1.37 million VIP margin engine and preserving accurate lifetime value forecasts.\n\n"
        "Second, bounding our 10 extreme spend anomalies alongside clean velocity features cuts Module 5 quarterly spend forecast error by nearly 72%—driving test RMSE down from $1,578 (Simple OLS) and $809 (Clean Multiple OLS) to $447 ($358 MAE, 7.31% WAPE) under scaled LassoCV.\n\n"
        "Third, capturing CreditHistory A34's +36.9 percentage-point survival span (81.0% vs 44.1% on A30) via drop='first' One-Hot Encoding instead of fake ordinal numbers, flagging the 4.17x late-payment cliff, and engineering utilization_income_stress lifts Module 6 Logistic Regression to 0.8478 ROC-AUC and slashes expected loss 53.0%—while split-first Pipelines guarantee 0.00% leakage under SR 11-7."
    ),
    34: (
        "Data Foundation",
        "Reaching Hour 8 of 16 marks the exact midpoint of our NovaPay and Apex National Bank program, uniting CRISP-DM Business Understanding, Data Understanding, and Data Preparation into one audited 17-column dataset—proving why investing half our hours in data hygiene beats jumping blindly into Day-1 modeling.\n\n"
        "Across Hours 1 through 5 (Modules 1 and 2), we translated NovaPay Four-Party economics ($3.85M quarterly spend, 1.85% = $71,241.86 fee pool, and $5,000 FP versus $150 FN asymmetry) into vectorized Python pipelines while preventing silent 1,000-to-996 inner-join drops. In Hour 6 (Module 3), we quantified $3,851 mean versus $2,964 median skew (+2.515), +120% Range inflation versus +3.5% IQR, r = -0.559 utilization risk, and +0.999 spend collinearity.\n\n"
        "Across Hours 7 and 8 (Module 4), we completed 20 of 29 Certification competencies by choosing 26.83% train-only median imputation over zero-fill, $13,899 P99 Winsorization over Global IQR ($7,763), drop='first' One-Hot Encoding over ordinal ranks, and split-first ColumnTransformer pipelines.\n\n"
        "Hours 9 through 16 now harvest this foundation: Module 5 solves CFO Spend Forecasting (LassoCV R^2 = 0.9811, $447 RMSE), Module 6 builds CRO Default Risk (LogReg AUC = 0.8478, -53.0% loss), and Module 7 delivers CMO K=4 Personas (ARI = 0.9946)."
    ),
    35: (
        "Bridge to Module 5",
        "Completing Module 4 hands a spotless, zero-leakage 17-column feature matrix directly into Module 5: Supervised Regression and Regularization inside 05_Spend_Forecasting_Regression.ipynb (2 Hours, 80/20 holdout n = 200 test cards), where every metric improvement connects straight back to Hours 7 and 8.\n\n"
        "Simple OLS starts with spend_capped alone at R^2 = 0.7643, RMSE = $1,578, MAPE = 24.18%, and Max Error = $13,901—proving immediately why single-feature trend lines miss household income and credit headroom. Introducing our clean Module 4 features and drop='first' One-Hot indicators propels Clean Multiple OLS to R^2 = 0.9380 (Adjusted R^2 = 0.9361) while cutting RMSE nearly in half to $809 and Max Error to $6,566.\n\n"
        "Next, we confront Module 3's collinearity alert—diagnosing avg_monthly_spend at Variance Inflation Factor VIF = 15.19—and reject unstable Collinear OLS through a scaled regularization bake-off pitting RidgeCV (L2, alpha = 0.01, RMSE $450) and ElasticNetCV against LassoCV (L1, alpha = 11.94).\n\n"
        "Because Tier-Aware P99 capping preserved Infinite VIP spend velocity while isolating spikes and preventing leakage, LassoCV zeroes redundant clutter cleanly—winning Test R^2 = 0.9811, RMSE = $447, WAPE = 7.31%, and Max Error = $1,195."
    ),
    40: (
        "Step by Step",
        "Working through the exact hand algebra behind our CreditHistory contingency test confirms chi2 = 38.5338 and Cramér's V = 0.1963 directly from raw counts—and explains why banking analysts never trust raw Chi-Square p-values alone on large portfolios. Across all 1,000 Apex cardholders, baseline Good standing equals 692 / 1,000 = 0.692 (69.2% Good) and Bad equals 0.308.\n\n"
        "Under the null hypothesis of statistical independence between bureau history and default, every tier's expected Good count equals RowTotal * 0.692. On multi-bank seasoned tier A34 (n = 305 cards), expected Good standing equals 305 * 0.692 = 211.1, yet actual portfolio outcomes deliver 247 Good accounts—a remarkable +35.9 surplus.\n\n"
        "Summing (O_ij - E_ij)^2 / E_ij across all ten cells in the 5 x 2 table yields chi2 = 38.5338 at dof = (5 - 1)(2 - 1) = 4 (p = 8.70e-8). Here is the trap: multiplying every bank count by 100x inflates raw chi2 100x from 38.53 to 3,853 at identical default percentages, turning trivial 0.2% noise statistically significant.\n\n"
        "Instead of relying on sample-size-sensitive chi2 alone, Cramér's V divides N back out via sqrt(chi2 / (N * (min(rows, cols) - 1))) = sqrt(38.5338 / 1,000) = 0.1963, giving a true scale-free signal strength metric."
    ),
    43: (
        "RobustScaler",
        "Comparing all three Scikit-Learn continuous scalers side by side connects Module 4 preprocessing formulas straight back to Module 3's parametric versus non-parametric toolkit—explaining why StandardScaler wins once P99 capping runs, and why RobustScaler beats MinMaxScaler whenever capping is forbidden. StandardScaler() transforms via (x - mu) / sigma into Mean = 0 and SD = 1, giving ideal stability after Tier-Aware P99 Winsorization ($13,899) bounds anomalies and protects Infinite VIP spend—making it our default choice across Modules 5, 6, and 7 for Exam Q20.\n\n"
        "By contrast, MinMaxScaler() maps (x - min) / (max - min) strictly into [0, 1]. While useful for bounded 0-to-100% pixel values, its vulnerability to extreme tails is severe: whenever uncapped anomalies inflate Range by +120.0%, MinMaxScaler crushes 99% of normal borrowers into a cramped sliver near zero.\n\n"
        "RobustScaler() implements Module 3's outlier-resistant order statistics directly in Python: subtracting the 50th percentile Median Q2 and dividing by Interquartile Range (Q3 - Q1) anchors Median = 0 and IQR = 1 with near-total immunity to $30,335 anomalies because IQR shifted just +3.5% under outliers.\n\n"
        "Keeping StandardScaler (Mean=0, SD=1) sharp against MinMaxScaler ([0, 1]) clears Exam Q20 while keeping RobustScaler ready when clipping is barred."
    ),
}
