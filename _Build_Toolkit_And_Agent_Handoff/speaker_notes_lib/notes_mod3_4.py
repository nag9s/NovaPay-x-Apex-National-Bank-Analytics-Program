"""Detailed Instructor Speaker Notes for Modules 3 & 4 (Pre-Read + Main Live Labs)."""

NOTES_MOD3_4 = {
    # =========================================================================
    # MODULE 3 PRE-READ
    # =========================================================================
    "03_Mod3_Descriptive_Stats_Portfolio/00_PreRead_Mod3_Statistics_Correlation_Constructs.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Zero-Friction Pre-Read Setup & Deterministic Banking Tables",
            "timing": "Pre-Class / Min 0–2",
            "spoken": (
                "Let's establish a deterministic statistical laboratory before we compute a single average, standard deviation, or correlation on the NovaPay and Apex National Bank portfolio. Statistical intuition fails quickly if every machine generates slightly different numbers or if external file downloads break during live analysis, so this self-contained setup cell guarantees identical figures down to four decimal places across our entire session.\n\n"
                "Looking at the top of the cell, _REQUIRED_PKGS pairs seven module names—numpy, pandas, matplotlib, seaborn, scipy, sklearn, and statsmodels—with their pip package names so importlib.util.find_spec(mod) is None can probe what is already installed without running slow imports. Only when _missing is non-empty do we inspect globals().get(\"get_ipython\") to run %pip install -q inside notebooks or subprocess.check_call in standard Python. Next, we import NumPy, Pandas, Matplotlib, and Seaborn, apply sns.set_theme(style=\"whitegrid\"), and lock our five NovaPay and Apex palette hex constants. Inside load_novapay_apex_data(seed: int = 42), passing seed=42 to np.random.default_rng(seed) creates an isolated PCG64 generator instead of legacy global np.random.seed(), which external libraries could reset silently.\n\n"
                "Inside the generator, we build 1,000 accounts weighted across four personas, assign CreditHistory codes A30 through A34, simulate GoodBad flags, inject 10 extreme spend outliers between $19,500 and $32,000 using replace=False so 10 distinct accounts receive spikes, mask 9 bureau cells with np.nan, and synthesize 6,000 swipes plus 24 monthly rows. Calling load_novapay_apex_data(seed=42) confirms Connected NovaPay x Apex Pre-Read Dataset Ready! with cardholders_df shaped at (1000, 16).\n\n"
                "With cardholders_df, bureau_snapshot_df, transactions_df, and monthly_portfolio_df verified in RAM, let's move directly to Cell 4 to see how those 10 spend outliers distort the portfolio Mean versus the Median."
            ),
            "statements": [
                ("importlib.util.find_spec(mod) is None", "Probes core statistical dependencies (numpy, pandas, scipy, matplotlib, seaborn) before loading.", "Avoids blocking Google Colab start-up with slow reinstalls while catching missing packages cleanly."),
                ("load_novapay_apex_data(seed=42)", "Constructs the 4 synchronized NovaPay x Apex tables deterministically in RAM.", "Reproducible synthetic benchmarks ensure learners verify exact mathematical outputs against slides."),
            ],
            "output_interp": "Confirms cardholders_df (1,000 x 16) is loaded and ready for Module 3 statistical constructs.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why does transactions_df contain 6,000 rows while cardholders_df contains 1,000?' -> Multiple card swipes per account; swipe amounts exhibit extreme positive tail skew compared to quarterly totals.",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "Mean vs. Median Sensitivity & Safe .mode().iloc[0] Unpacking",
            "timing": "Pre-Class / Min 2–6",
            "spoken": (
                "Here we examine central tendency on prev_quarter_spend and discover why quoting an arithmetic average alone on skewed card balances misleads both treasury budgets and risk profiling. By separating our 10 injected spend spikes from the 990 core NovaPay and Apex National Bank cardholders, we can measure exact outlier distortion while also catching a subtle Pandas .mode() return-type quirk.\n\n"
                "On line 1, we isolate s_spend = cardholders_df[\"prev_quarter_spend\"] as a Series, and on line 2 we construct s_core = cardholders_df.loc[s_spend < 16000, \"prev_quarter_spend\"]. Using .loc[row_mask, column] rather than chained bracket slicing prevents ambiguous view-versus-copy warnings while stripping out only the 10 anomalies above $16,000. On lines 4 and 5, we call .mean() and .median() on both s_spend and s_core, formatting dollars with f\"${...:,.2f}\" so thousands commas and two-decimal cents print cleanly. Then on lines 6 and 7, notice why we write cardholders_df['card_tier'].mode().iloc[0] and cardholders_df['late_payments_12m'].mode().iloc[0]: unlike .mean(), Pandas .mode() always returns a Series in case a distribution has multimodal ties, so omitting .iloc[0] dumps a raw Series object with index numbers and dtype metadata into KPI summaries.\n\n"
                "Look closely at the executed numbers in our console output. Across all 1,000 accounts, Full Mean sits at $3,850.91 while Full Median sits at $2,963.57—an $887.34 right-skew gap. Once s_core drops just those 10 extreme accounts, Core Mean tumbles by $206.63 down to $3,644.28, whereas Core Median moves by only $21.05 to $2,942.52. Below that, type(cardholders_df['card_tier'].mode()).__name__ proves the return type is Series, while .iloc[0] cleanly extracts modal tier NovaPay Platinum and modal delinquency count 0.\n\n"
                "Keep that division of labor in mind: Finance uses the Mean for total dollar additivity, while Risk relies on the Median to describe a typical cardholder. Next, let's advance to Cell 6 to quantify portfolio dispersion, resolve the ddof=1 versus ddof=0 trap between Pandas and NumPy, and plot our first histograms."
            ),
            "statements": [
                ("s_core = s_spend[s_spend < 16000]", "Boolean filters out the 10 injected extreme spend anomalies while keeping the 990 core accounts.", "Side-by-side comparison proves why Median resists outliers when summarizing asymmetric money variables."),
                (".mean() vs. .median()", "Computes arithmetic center vs. 50th-percentile middle observation on a Pandas Series.", "Whenever Mean exceeds Median sharply (right skew), banking teams report both so VIP outliers do not distort typical-borrower targets."),
                ("cardholders_df['card_tier'].mode().iloc[0]", "Extracts the first scalar element from the Pandas Series returned by .mode().", "Prevents printing '0 NovaPay Platinum / Name: card_tier, dtype: object' inside clean KPI summaries."),
            ],
            "output_interp": "Prints Full ($3,850.91 mean / $2,963.57 median) vs. Core ($3,644.28 mean / $2,942.52 median), modal tier 'NovaPay Platinum', and modal delinquency count '0'.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why does .mode() return a Pandas Series instead of a single number or string?' -> Distributions can be bimodal or multimodal with exact ties.",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "Sample Dispersion (ddof=1), Coefficient of Variation & Histogram + KDE",
            "timing": "Pre-Class / Min 6–11",
            "spoken": (
                "Locating the center is never enough on its own—we also need to quantify how widely NovaPay cardholders spread around that center and catch a silent standard-deviation default mismatch between Pandas and NumPy that trips up financial reconciliations across Apex National Bank.\n\n"
                "Starting on line 1, we select util = cardholders_df[\"credit_utilization_pct\"] and compute q1, q3 = util.quantile(0.25), util.quantile(0.75) so we can compare full min-max Range (util.max() - util.min()) against the middle-50% Interquartile Range (q3 - q1), which stays immune to single extreme endpoints. Next, we compare util.std(ddof=1) against np.std(util.to_numpy()) and np.std(util.to_numpy(), ddof=1). Notice this critical parameter difference: Pandas .std() defaults to sample ddof=1 (Bessel's n - 1 denominator), whereas NumPy np.std() defaults to population ddof=0 (dividing by n), causing a silent discrepancy unless ddof=1 is passed explicitly. We also calculate Coefficient of Variation via (util.std(ddof=1) / util.mean()) * 100 and check .skew() on age and txn_amount. Then util_bins = np.arange(0, 110, 10) creates exact 10-percentage-point boundaries from 0 to 100 because np.arange's stop value 110 is exclusive—passing 100 would drop the final 90–100% bucket! Inside plt.subplots(1, 2, figsize=(11, 3.6)), sns.histplot(..., kde=True) overlays continuous KDE curves while axvline marks dashed ALERT_RED Mean and solid NOVAPAY_NAVY Median.\n\n"
                "Verify the executed console output: credit utilization spans a 98.50% Range alongside a 45.44% IQR and a 77.43% Coefficient of Variation. Right beneath that, Pandas std(ddof=1) prints 27.4735 while bare NumPy std(ddof=0) prints 27.4597, and passing ddof=1 aligns NumPy back to 27.4735. Meanwhile, cardholder age reads +0.286 skewness (near symmetric), whereas swipe-level txn_amount jumps to +3.617 (strongly right-skewed).\n\n"
                "Look at both panels on screen. On the left, Age (Skew=+0.29: Symmetric) forms 15 teal bars across ages 21 to 75 with the dashed red Mean line and solid navy Median line sitting practically stacked near 39. On the right, Utilization % displays ten crisp 10%-wide navy bars with a smooth KDE wave peaking above 200 accounts in the 20–30% bin, dipping around 50–60%, and rising into a secondary distressed hump near 70–90%. Next, let's head to Cell 8 to test Pearson versus Spearman correlation and lower-triangle heatmaps."
            ),
            "statements": [
                ("q3 - q1 (IQR) vs. max() - min() (Range)", "Computes middle-50% spread (45.44%) alongside full min-max span (98.50%).", "IQR shields dispersion measurement from single extreme minimum or maximum points."),
                ("np.std(arr, ddof=1) vs. util.std(ddof=1)", "Aligns NumPy Bessel-corrected sample denominator (n-1) with Pandas default behavior.", "Skipping ddof=1 in NumPy causes tiny rounding mismatches when reconciling financial reporting against pandas audits."),
                ("bins=np.arange(0, 110, 10)", "Builds explicit 10-percentage-point histogram bucket boundaries [0, 10, ..., 100].", "Remember np.arange stop value 110 is exclusive so the final tick cleanly lands at 100%."),
            ],
            "output_interp": "Documents Range=98.50%, IQR=45.44%, Pandas ddof=1=27.4735 vs. NumPy ddof=0=27.4597, CV=77.43%, Age skew=+0.286, and Txn skew=+3.617.",
            "diagram_interp": "Left panel ('Age (Skew=+0.29: Symmetric)'): Bell-shaped teal histogram where red dashed Mean (38.9) and navy solid Median (39.0) sit practically stacked together. Right panel ('Utilization %'): Ten crisp 10%-wide navy bars with overlaid KDE showing heavy concentration around 10–30%, tapering steadily before rising slightly near the 70–90% distressed tail.",
            "room_check": "Ask: 'If Variable A has Mean=$100, SD=$20 and Variable B has Mean=$100,000, SD=$5,000, which varies more relative to its scale?' -> Compute CV = SD/Mean: A has 20% CV vs. B at 5% CV.",
            "plot_file": "00_PreRead_Mod3_Statistics_Correlation_Constructs__C6_0.png",
        },
        {
            "target_md_idx": 7, "code_idx": 8,
            "title": "Pearson r vs. Spearman rho & Lower-Triangle Correlation Heatmap",
            "timing": "Pre-Class / Min 11–15",
            "spoken": (
                "Stepping from single-column shape into pairwise relationships, this cell measures how income, credit limits, utilization, quarterly spend, and GoodBad repayment status move together across Apex's portfolio—and reveals how extreme dollar outliers break Pearson correlation while leaving Spearman rank correlation steady.\n\n"
                "We slice six core columns into cols and compute both p_mat = cardholders_df[cols].corr(method=\"pearson\") and s_mat = cardholders_df[cols].corr(method=\"spearman\"). Because Pearson uses raw squared deviations, extreme dollar amounts distort it heavily, whereas method=\"spearman\" replaces raw values with sorted ranks from 1 to 1,000 first. Next, assert p_mat.min().min() >= -1.0 - 1e-12 and p_mat.max().max() <= 1.0 + 1e-12 enforces the mathematical [-1, +1] invariant with a 1e-12 floating-point tolerance so diagonal rounding like 1.0000000000000002 never throws a false failure. After pulling spend correlations via .loc['prev_quarter_spend', 'next_quarter_spend'], notice why we write p_mat[\"GoodBad\"].drop(\"GoodBad\").idxmin(): dropping GoodBad removes the target's own +1.00 entry so .idxmin() returns the true strongest negative predictor label instead of self-correlation. For the heatmap, mask = np.triu(np.ones_like(p_mat, dtype=bool), k=1) masks the redundant upper mirror triangle while k=1 keeps the main diagonal visible (leaving default k=0 would blank out the 1.00 diagonal too), and sns.heatmap(..., vmin=-1, vmax=1, center=0) locks neutral zero squarely at white.\n\n"
                "In the printed output, look at prev_quarter_spend versus next_quarter_spend: Pearson r falls to +0.7656 under the pull of our 10 spend spikes, yet Spearman rho stays high at +0.9151. Below that, .idxmin() identifies credit_utilization_pct as the strongest negative linear driver of GoodBad repayment survival.\n\n"
                "Examine the 6x6 lower-triangle heatmap titled Lower-Triangle Correlation Mask (Apex Subset): the upper triangle is cleanly hidden, leaving 1.00 dark crimson tiles down the diagonal. Warm crimson tiles (+0.92 between credit_limit and next_quarter_spend, +0.89 between annual_income_k and next_quarter_spend, and +0.87 between annual_income_k and credit_limit) confirm tight spend-capacity coupling, while the cool blue -0.56 tile on the bottom GoodBad row flags credit_utilization_pct. With these four foundational constructs verified, we are ready to enter the live Module 3 portfolio notebook."
            ),
            "statements": [
                (".corr(method='pearson') vs. .corr(method='spearman')", "Measures linear covariance vs. monotonic rank correlation on cardholders_df.", "Always inspect both when right-skewed outliers exist so a broken Pearson score does not hide a strong monotonic signal."),
                ("assert min >= -1.0 - 1e-12 and max <= 1.0 + 1e-12", "Unit sanity check proving floating-point precision stays within mathematical [-1, +1] bounds.", "Defends automated reporting pipelines from impossible |r| > 1 errors."),
                ("np.triu(np.ones_like(p_mat, dtype=bool), k=1)", "Builds an upper-triangle boolean mask shifting k=1 step above the main diagonal so k=0 self-correlations remain visible.", "Eliminates redundant mirror clutter so decision-makers scan unique pairwise correlations instantly."),
            ],
            "output_interp": "Proves prev vs. next spend jumps from r=+0.7656 (Pearson) to rho=+0.9151 (Spearman), and identifies credit_utilization_pct as the strongest negative driver of GoodBad.",
            "diagram_interp": "Lower-triangle 6x6 heatmap using diverging RdBu_r colormap centered at 0: Deepest blue (-0.56) flags credit_utilization_pct vs. GoodBad; brightest warm coral/red tiles (+0.92 credit_limit vs prev_quarter_spend / next_quarter_spend and +0.89 annual_income_k vs next_quarter_spend) highlight tight capacity-spend coupling, with the upper triangle cleanly hidden.",
            "room_check": "Ask: 'Inside np.triu(..., k=1), what happens if you forget k=1 (leaving default k=0)?' -> It hides the main diagonal of 1.00 self-correlations too; k=1 keeps the diagonal visible.",
            "plot_file": "00_PreRead_Mod3_Statistics_Correlation_Constructs__C8_0.png",
        },
    ],

    # =========================================================================
    # MODULE 3 MAIN NOTEBOOK
    # =========================================================================
    "03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Module 3 Lab Setup & SciPy Version Verification",
            "timing": "Hour 5 (Min 00–03)",
            "spoken": (
                "Let's launch Module 3 live execution, where we apply CRISP-DM Phase 2 Data Understanding across the NovaPay and Apex National Bank portfolio. Before auditing central tendency, dispersion, shape, and collinearity traps, this standalone setup cell verifies our statistical dependencies and constructs the canonical seed=42 banking tables cleanly in memory.\n\n"
                "At the top, _REQUIRED_PKGS lists five foundational packages—numpy, pandas, matplotlib, seaborn, and scipy—checking importlib.util.find_spec(mod) is None so we only trigger quiet %pip install -q inside notebooks or subprocess.check_call in plain Python when a library is actually missing. We then import NumPy, Pandas, Matplotlib, Seaborn, and from scipy import stats, apply sns.set_theme(style=\"whitegrid\"), and define our five NovaPay and Apex hex palette constants. Inside load_novapay_apex_data(seed: int = 42), np.random.default_rng(seed) initializes an isolated PCG64 generator rather than legacy global np.random.seed(), ensuring identical synthetic figures on every laptop regardless of platform.\n\n"
                "Executing load_novapay_apex_data(seed=42) builds cardholders_df, bureau_snapshot_df (with 9 utilization NaNs staged for Module 4), transactions_df, and monthly_portfolio_df in RAM—including the 10 injected spend spikes ($19,500 to $32,000) in prev_quarter_spend. Our verification print lines confirm Module 3 Descriptive Statistics Environment Ready!, cardholders_df at 1,000 rows x 16 columns, transactions_df at 6,000 rows x 7 columns, and SciPy Version 1.18.1 via the safe hasattr(stats, 'scipy') version lookup.\n\n"
                "With all 1,000 cardholders, 6,000 Q1 transactions, and SciPy 1.18.1 verified without errors, let's proceed straight into Cell 4 for Part 1: measuring Mean, Median, and Mode across the full book and across card tiers."
            ),
            "statements": [
                ("import scipy, scipy.stats as stats", "Imports SciPy statistical functions alongside version metadata.", "Powers exact kurtosis/skew checks and establishes baseline tooling before Module 4 hypothesis testing."),
                ("load_novapay_apex_data(seed=42)", "Re-instantiates exact deterministic DataFrames for standalone notebook execution.", "Guarantees anyone joining directly at Module 3 matches canonical portfolio stats identically."),
            ],
            "output_interp": "Prints cardholders_df (1,000 x 16), transactions_df (6,000 x 7), and SciPy Version 1.18.1.",
            "diagram_interp": None,
            "room_check": "Check: Verify every learner prints 1,000 x 16 and SciPy version without errors before moving to Part 1.",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "Central Tendency Audit: Mean vs. Median Divergence Across Card Tiers",
            "timing": "Hour 5 (Min 03–15)",
            "spoken": (
                "In Part 1, we quantify exactly how 10 extreme spend anomalies skew Apex National Bank's portfolio averages and pinpoint which NovaPay card tiers absorb that distortion. Distinguishing Mean from Median here keeps Finance from overstating typical borrower spend while preserving total dollar additivity.\n\n"
                "On line 1, core_df = cardholders_df[cardholders_df[\"prev_quarter_spend\"] < 16000] strips out the 10 anomalies above $16,000, giving us spend_full (n=1,000) alongside spend_core (n=990). After printing .mean(), .median(), and the gap on both slices, block 2 extracts modal values using .mode().iloc[0] on card_tier, late_payments_12m, and CreditHistory, counting matching accounts with boolean .sum(). Calling .iloc[0] is mandatory because .mode() returns a Series to accommodate ties; without .iloc[0], printing or comparing the result fails or spills Series metadata. In block 3, we define tier_order = [\"NovaPay Classic\", \"NovaPay Platinum\", \"NovaPay Signature\", \"NovaPay Infinite\"], run groupby(\"card_tier\")[\"prev_quarter_spend\"].agg(accounts=\"count\", mean_spend=\"mean\", median_spend=\"median\"), and apply .reindex(tier_order)—preventing Pandas from sorting alphabetically (Classic, Infinite, Platinum, Signature) and scrambling card progression—before subtracting median_spend from mean_spend.\n\n"
                "Examine the three output blocks closely. Full portfolio Mean is $3,850.91 versus a $2,963.57 Median (+$887.34 gap), whereas Core Mean drops to $3,644.28 versus a $2,942.52 Median (+$701.76 gap)—proving 10 outliers inflated the Mean by +$206.63 while nudging the Median by only +$21.05. Modal counts confirm NovaPay Platinum leads at 332 of 1,000 accounts, 0 late payments appears on 712 accounts, and CreditHistory A32 is most common. Across tiers, Classic (278 accounts) posts $1,563.82 Mean vs $655.56 Median (+$908.27 gap), Platinum (332) posts $2,893.51 vs $2,750.47 (+$143.04), Signature (230) leaps to $4,735.38 vs $3,519.68 (+$1,215.71), and Infinite (160) reads $8,539.91 vs $8,542.94 (-$3.02).\n\n"
                "Notice why Infinite's gap sits near zero while Classic and Signature jump sharply: Infinite spend is high yet symmetric, whereas lower tiers absorb extreme outlier spikes. Next, let's jump to Cell 6 for Part 2 to measure portfolio spread across six numeric features."
            ),
            "statements": [
                ("cardholders_df[cardholders_df['prev_quarter_spend'] < 16000]", "Separates 990 core accounts from the 10 spend spikes above $16,000.", "Isolates exact dollar sensitivity of Mean (+$206.63 shift) vs. Median (+$21.05 shift)."),
                (".groupby('card_tier')['prev_quarter_spend'].agg(...).reindex(tier_order)", "Aggregates account count, mean, and median per tier, then enforces business hierarchy ordering.", "Prevents alphabetical sorting ('Classic, Infinite, Platinum, Signature') from scrambling tier progression."),
                ("tier_ct['mean_minus_median'] = ...", "Quantifies directional skew gap per card segment directly in dollars.", "Reveals Classic (+$908.27) and Signature (+$1,215.71) suffer right-tail skew while Infinite (-$3.02) is symmetric."),
            ],
            "output_interp": "Documents full vs. core spend divergence, modal values (Platinum=332, 0 lates=712, CreditHistory='A32'), and the 4-tier central tendency table.",
            "diagram_interp": None,
            "room_check": "Ask: 'Look at NovaPay Infinite: Mean is $8,539.91 and Median is $8,542.94 (-$3 gap). Why is Signature's gap +$1,215.71 while Infinite's is zero?' -> Signature carries outlier/heavy right-tail accounts pulling its average far past its middle cardholder.",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "6-Feature Dispersion Profile & Outliers Inflating Range (+120%) vs. IQR (+3.5%)",
            "timing": "Hour 5 (Min 15–26)",
            "spoken": (
                "Two cardholder segments can share an identical $3,000 average spend while hiding totally different volatility and risk. In Part 2, we build a six-feature dispersion profile across Apex National Bank and test how drastically those 10 spend outliers distort min-max Range compared to the Interquartile Range.\n\n"
                "We iterate through profile_cols—age, annual_income_k, credit_limit, credit_utilization_pct, prev_quarter_spend, and next_quarter_spend—computing q1, q3 = s.quantile(0.25), s.quantile(0.75) for iqr = q3 - q1 and rng_val = s.max() - s.min(). Next, std_val = s.std(ddof=1) and var_val = s.var(ddof=1) explicitly pass ddof=1 so sample variance uses Bessel's n - 1 denominator rather than population n. Because raw standard deviations cannot be compared across years, dollars, and percentage points, cv_pct = (std_val / s.mean()) * 100 standardizes spread as a unitless percentage of the mean. We print dispersion_df with .to_string(index=False) to suppress meaningless row numbers, then contrast range_full versus range_core and iqr_full versus iqr_core on prev_quarter_spend.\n\n"
                "Scan the Coefficient of Variation column (CV_Pct) in our console table: age shows low relative volatility (Mean 38.92, Median 39.00, IQR 15.00, SD 10.60, CV 27.2%), followed by annual_income_k (CV 45.4%), next_quarter_spend (CV 66.3%), credit_limit (Mean $13,030.10, SD $8,882.67, CV 68.2%), and credit_utilization_pct (Mean 35.48%, Median 26.68%, Range 98.50%, IQR 45.44%, SD 27.47%, CV 77.4%). Trailing prev_quarter_spend hits 92.1% CV (Mean $3,850.91, Max $30,335.30, SD $3,545.12), flagging immediate need for Winsorization before regression. Beneath the table, our outlier check proves Range explodes from $13,753.57 (Core) to $30,255.30 (Full)—a +120.0% inflation—while IQR shifts only +3.5%, from $2,238.22 to $2,315.75.\n\n"
                "That +120.0% versus +3.5% divergence proves why enterprise monitoring replaces fragile min-max thresholds with IQR fences. Let's now execute Cell 7 to visualize this spend skewness and tier-level divergence side by side."
            ),
            "statements": [
                ("q1, q3 = s.quantile(0.25), s.quantile(0.75); iqr = q3 - q1", "Calculates Interquartile Range spanning the 25th to 75th percentiles across 6 numeric columns.", "Standard robust volatility metric immune to bottom 25% and top 25% tail outliers."),
                ("cv_pct = (s.std(ddof=1) / s.mean()) * 100", "Standardizes spread as a unitless percentage of the mean.", "Lets the room compare dispersion cleanly across incompatible units (Years vs. Dollars vs. Percentage Points)."),
                ("full vs. core Range & IQR check", "Quantifies +120.0% Range blow-up vs. +3.5% IQR stability on spend.", "Convinces business leaders to ditch Min-Max Range alerts in favor of IQR bounds."),
            ],
            "output_interp": "Produces the full 6-row dispersion matrix (Age CV 27.2%, Income CV 45.4%, Limit CV 68.2%, Util CV 77.4%, PrevSpend CV 92.1%, NextSpend CV 66.3%) and Range/IQR sensitivity audit.",
            "diagram_interp": None,
            "room_check": "Ask: 'Suppose an underwriting VP asks why Credit Limit SD ($8,883) isn't comparable directly to Utilization SD (27.5%). Which metric solves that?' -> Coefficient of Variation (68.2% vs. 77.4%).",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 7,
            "title": "Visual Lab: Right-Skewed Histogram & Grouped Tier Divergence Bars",
            "timing": "Hour 5 (Min 26–35)",
            "spoken": (
                "Executive stakeholders absorb distribution asymmetries far faster visually than in tables, so Visual 1 pairs a full-portfolio spend histogram on the left with a tier-by-tier Mean versus Median grouped bar chart on the right.\n\n"
                "We create fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.0)). On axes[0], sns.histplot(cardholders_df[\"prev_quarter_spend\"], bins=40, kde=True, color=APEX_TEAL, alpha=0.45, ax=axes[0]) plots 40 fine-grained dollar buckets with 0.45 bar translucency so the smooth KDE line stays readable. Two axvline overlays mark dashed ALERT_RED Mean ($3,851, linestyle=\"--\", linewidth=2.2) and solid NOVAPAY_NAVY Median ($2,964, linestyle=\"-\", linewidth=2.4), while axes[0].annotate(...) draws an arrow from (15500, 95) directly toward (25000, 5) inside a light red callout box. On axes[1], x_pos = np.arange(len(tier_order)) and bar_w = 0.36 position NOVAPAY_NAVY Mean bars at x_pos - bar_w / 2 and NOVAPAY_GOLD Median bars at x_pos + bar_w / 2; omitting that half-width offset would draw bars directly on top of one another. We label bars +$150 above bar tops, shorten x-tick labels, and set axes[1].set_ylim(0, tier_ct[\"mean_spend\"].max() * 1.18) for 18% top headroom before saving mod3_central_tendency_dispersion.png at dpi=180.\n\n"
                "Applying plt.tight_layout() alongside bbox_inches=\"tight\" keeps axis labels, legends, and the $8,540 / $8,543 top annotations crisp across the 1350 x 500 figure without clipping.\n\n"
                "Look across both panels on screen. On the left, Right-Skewed Portfolio Spend: Mean > Median reveals heavy teal mass between $500 and $4,500 plus a secondary VIP hump near $8,000–$10,000, keeping the solid navy Median line ($2,964) clearly left of the dashed red Mean ($3,851) as the red arrow points to sparse outlier bars stretching past $20,000 and $30,000. On the right, Mean vs. Median Spend by NovaPay Card Tier contrasts Classic ($1,564 vs $656) and Signature ($4,735 vs $3,520) wide gaps against tight Platinum ($2,894 vs $2,750) and level Infinite ($8,540 vs $8,543). Next, let's proceed to Cell 9 for Part 3: Symmetry, Skewness, and Excess Kurtosis."
            ),
            "statements": [
                ("sns.histplot(..., bins=40, kde=True)", "Overlaps 40 fine-grained spend bars with a smooth continuous density estimate.", "Shows the main hump peaking below $4,000 while extreme tail accounts drag the distribution rightward."),
                ("axes[0].axvline(mean) vs. axvline(median)", "Draws dashed red Mean ($3,851) and solid navy Median ($2,964) vertical markers.", "Provides an instant eyeball test for Mean > Median positive skewness."),
                ("axes[1].bar(x - width/2, mean) & bar(x + width/2, median)", "Plots paired bar offsets per card tier using plt.ylim(..., *1.18) headroom.", "Exposes tier-specific skewness gaps without cramping value labels near the top border."),
            ],
            "output_interp": "Renders and saves mod3_central_tendency_dispersion.png (1350 x 500).",
            "diagram_interp": "Left panel ('Right-Skewed Portfolio Spend: Mean > Median'): Tall teal density mass near $500–$4,500 with solid Navy Median line to the left of dashed Red Mean line and tiny bars reaching past $30,000. Right panel ('Mean vs. Median Spend by NovaPay Card Tier'): Paired Navy (Mean) and Gold (Median) bars climb sharply from Classic ($1,564 vs $656) and Platinum ($2,894 vs $2,750) to Signature ($4,735 vs $3,520) and level Infinite ($8,540 vs $8,543).",
            "room_check": "Ask: 'For typical NovaPay Classic customers, why would quoting Average Spend ($1,564) mislead marketing?' -> Half of Classic customers spend $656 or less; outliers doubled the mean.",
            "plot_file": "03_Descriptive_Stats_Portfolio__C7_0.png",
        },
        {
            "target_md_idx": 8, "code_idx": 9,
            "title": "Symmetry, Skewness & Excess Kurtosis Across 6 Banking Distributions",
            "timing": "Hour 5 (Min 35–46)",
            "spoken": (
                "Beyond center and spread, distribution shape tells us whether Gaussian bell-curve assumptions hold or whether heavy tails will destabilize unscaled linear regression in Module 5. In Part 3, we benchmark six banking and synthetic series across Skewness and Excess Kurtosis.\n\n"
                "We create an isolated rng_sym = np.random.default_rng(42) and simulate symmetric_score via rng_sym.normal(loc=720.0, scale=45.0, size=10000) as our exact Gaussian baseline. Next, we slice infinite_income from NovaPay Infinite accounts, construct a left-skewed satisfaction score via pd.Series(100.0 - rng_sym.exponential(scale=12.0, size=2000), name=\"left_skewed_csat\").clip(20, 100)—calling .clip(20, 100) prevents extreme exponential draws from dipping below realistic CSAT bounds—and pull right_skewed_txns = transactions_df[\"txn_amount\"]. Looping over all six series, we call .mean(), .median(), .skew(), and .kurtosis(). Note carefully that Pandas .kurtosis() computes Fisher excess kurtosis where a Normal bell curve equals 0.0 (rather than Pearson kurtosis = 3.0). For our Relationship label, normalizing abs(mean_v - med_v) / ser.std() < 0.05 checks symmetry in standard-deviation units so dollar variables and age share one fair threshold.\n\n"
                "Review all six rows printed in the audit table: Exact Normal Credit Score lands at Mean 719.54, Median 719.41, Skewness -0.003, Excess_Kurtosis 0.053 (Mean ~ Median). Both NovaPay Infinite Income (Mean 149.07, Median 148.10, Skew +0.098, Kurtosis -0.060) and Cardholder Age (Mean 38.92, Median 39.00, Skew +0.286, Kurtosis -0.264) remain nearly symmetric. In contrast, Apex Mobile App CSAT Score exhibits strong negative left skew (Mean 87.62 < Median 91.27, Skew -1.822, Kurtosis 4.401) because an unhappy low-rating tail drags the Mean downward. Finally, Q1 Transaction Amount spikes to +3.617 Skewness and 23.461 Excess Kurtosis ($87.73 vs $60.46), and Trailing Qtr Spend hits +2.515 Skewness and 11.594 Kurtosis ($3,850.91 vs $2,963.57).\n\n"
                "Those large positive excess kurtosis figures prove our spend tails are heavily leptokurtic, carrying high regression leverage. Let's run Cell 10 next to inspect left-skewed, symmetric, and right-skewed shapes side by side."
            ),
            "statements": [
                ("rng_sym.normal(loc=720.0, scale=45.0, size=10000)", "Generates an ideal synthetic Normal distribution baseline for calibration.", "Shows near-zero empirical skewness (-0.003) and excess kurtosis (+0.053) under pure Gaussian conditions."),
                ("100.0 - rng_sym.exponential(scale=12.0)", "Crafts a realistic bounded left-skewed mobile app CSAT series.", "Teaches learners to recognize Mean < Median when unhappy customers form a low-score left tail."),
                ("ser.skew() & ser.kurtosis()", "Calls Pandas Fisher-Pearson skewness and Fisher excess kurtosis (Normal = 0.0).", "Warning: SciPy kurtosis defaults to Fisher (excess=0), though some tools report Pearson kurtosis (=3 for Normal); always verify baseline=0."),
            ],
            "output_interp": "Prints the 6-row table contrasting Exact Normal (-0.003 / 0.053), Infinite Income (+0.098 / -0.060), Left-Skewed CSAT (-1.822 / 4.401), Age (+0.286 / -0.264), Q1 Transactions (+3.617 / 23.461), and Trailing Spend (+2.515 / 11.594).",
            "diagram_interp": None,
            "room_check": "Ask: 'On a left-skewed CSAT distribution (skew = -1.822), which sits further to the left: the Mean or the Median?' -> The Mean (87.62 < 91.27), dragged downward by angry 1-star ratings.",
            "plot_file": None,
        },
        {
            "target_md_idx": 8, "code_idx": 10,
            "title": "Visual Lab: Left-Skewed vs. Symmetric vs. Right-Skewed Tails",
            "timing": "Hour 5 (Min 46–52)",
            "spoken": (
                "Visual 2 translates our shape audit into a clean three-panel triptych. Placing left-skewed, symmetric, and right-skewed histograms side by side cements the visual relationship between tail direction, the dashed Mean line, and the solid Median line.\n\n"
                "We set up fig, axes = plt.subplots(1, 3, figsize=(14.5, 4.5)) and define panels as three 5-tuples pairing axes[0] (left_skewed_series, ALERT_RED), axes[1] (symmetric_score, APEX_TEAL), and axes[2] (right_skewed_txns[right_skewed_txns < 400], NOVAPAY_NAVY). Look carefully at that < 400 slice on Panel 3: without capping displayed transactions below $400, rare luxury swipes above $1,300 stretch the x-axis out so far that the main transaction bulk collapses against the left wall—and remember that filtering < 400 gives the plotted subset Skewness +1.78 (Mean 80.6, Median 59.6) compared to +3.617 on all 6,000 rows. Inside the loop, sns.histplot(data_s, bins=30, kde=True, color=col, alpha=0.40, ax=ax) overlays translucent bars and a KDE curve, m_val, med_val, and sk_val update dynamically per panel, axvline draws dashed ALERT_RED Mean (linestyle=\"--\", linewidth=2.0) and solid black Median (color=\"#111111\", linewidth=2.2), and plt.savefig(\"mod3_symmetry_skewness.png\", dpi=180, bbox_inches=\"tight\") exports the 1450 x 450 figure.\n\n"
                "Computing m_val, med_val, and sk_val inside the loop rather than hardcoding text guarantees every legend and subtitle strictly matches the plotted subset.\n\n"
                "Read all three panels from left to right. On the left, Negatively (Left) Skewed (Skewness = -1.82) stacks coral App Satisfaction Score bars near 90–100 with a long tail stretching toward 20, pulling dashed red Mean: 87.6 LEFT of solid black Median: 91.3. In the center, Symmetric Distribution (Skewness = -0.00) builds a balanced teal bell curve of Simulated Credit Bureau Scores around 720 where Mean: 719.5 and Median: 719.4 overlap identically. On the right, Positively (Right) Skewed (Skewness = +1.78) peaks near $30–$70 in Q1 Transaction Amount while pushing dashed red Mean: 80.6 RIGHT of solid black Median: 59.6. Next, let's advance to Cell 12 for Part 4: Correlation analysis."
            ),
            "statements": [
                ("plt.subplots(1, 3, figsize=(14.5, 4.5))", "Creates three horizonally aligned axes sharing common visual overlays.", "Enables instant left/symmetric/right shape comparison in one glance."),
                ("ax.axvline(mean) & ax.axvline(median)", "Places dashed red Mean and solid black Median reference lines across all three shapes.", "Demonstrates visually that Mean chases the longer tail in every skewed distribution."),
            ],
            "output_interp": "Generates and saves mod3_symmetry_skewness.png (1450 x 450).",
            "diagram_interp": "Three aligned histplots with KDE overlays: Panel 1 (Coral Left-Skewed CSAT, Skew=-1.82) stacks mass near 90–100 with dashed red Mean (87.6) left of solid Median (91.3); Panel 2 (Teal Symmetric Simulated Bureau Score, Skew=-0.00) forms a bell curve centered at 719.5 with overlapping Mean (719.5) and Median (719.4); Panel 3 (Navy Right-Skewed Q1 Transactions <$400, Skew=+1.78) spikes near $30–$80 while pushing dashed red Mean ($80.6) noticeably right of Median ($59.6).",
            "room_check": "Ask: 'Suppose you build an OLS regression on a target with Skew = +3.62 and Kurtosis = +23.5. What risk do those extreme right-tail points create?' -> Disproportionate squared-error leverage pulling regression slopes off the main bulk.",
            "plot_file": "03_Descriptive_Stats_Portfolio__C10_0.png",
        },
        {
            "target_md_idx": 11, "code_idx": 12,
            "title": "Correlation Audit: Outlier Distortion, Collinearity (0.999) & Target Drivers",
            "timing": "Hour 5 (Min 52–Hour 6 Min 02)",
            "spoken": (
                "In Part 4, we move from univariate distributions to multi-feature relationships—identifying which cardholder variables predict next_quarter_spend and GoodBad repayment status while catching outlier-induced correlation distortion and Module 5 multicollinearity traps early.\n\n"
                "We assemble 11 numeric and binary columns inside corr_cols, then compute both pearson_mat = cardholders_df[corr_cols].corr(method=\"pearson\") and spearman_mat = cardholders_df[corr_cols].corr(method=\"spearman\"). Evaluating both side by side guards against dismissing a strong monotonic signal simply because outliers broke linear Pearson covariance. Next, min_r = pearson_mat.min().min() and max_r = pearson_mat.max().max() feed assert min_r >= -1.0 - 1e-12 and max_r <= 1.0 + 1e-12, enforcing valid [-1, +1] mathematical bounds with 1e-12 floating-point tolerance so diagonal rounding never triggers a false error. We then compare prev_quarter_spend versus next_quarter_spend across full data (r_spend_full, rho_spend_full) and outlier-free core_df (r_spend_core), compute r_collinear between prev_quarter_spend and avg_monthly_spend, and build target_corr using .drop([\"next_quarter_spend\"]) and .drop([\"GoodBad\"]) to remove trivial +1.0000 self-correlations.\n\n"
                "Look closely at the printed diagnostics: first, observed Pearson r sits strictly inside [-0.5590, 1.0000]. Second, full-portfolio prev_quarter_spend vs next_quarter_spend plunges to Pearson r = +0.7656 due to the 10 spend spikes, while Spearman rho stays strong at +0.9151—and dropping those 10 spikes restores Core Pearson r to +0.9718! Third, prev_quarter_spend vs avg_monthly_spend on Core reaches +0.9990, sounding an immediate multicollinearity alarm for Module 5 VIF. Fourth, in the target table, next_quarter_spend tracks avg_monthly_spend (0.9705), cross_border_pct (0.9302), credit_limit (0.9201), and annual_income_k (0.8904), while GoodBad drops with credit_utilization_pct (-0.5590) and late_payments_12m (-0.4361) and rises with credit_limit (+0.3625) and annual_income_k (+0.3603). Notice too how credit_utilization_pct vs next_quarter_spend shows r = -0.2750 yet Spearman rho = +0.0017 because persona spending is non-monotonic.\n\n"
                "Remember that correlation strictly measures co-movement rather than causation. Let's execute Cell 13 to turn this 11x11 matrix and target driver ranking into an executive dashboard."
            ),
            "statements": [
                ("pearson_mat = cardholders_df[corr_cols].corr(method='pearson')", "Calculates linear correlation matrix across 11 portfolio columns.", "Remember correlation strictly measures co-movement (-1 to +1)—never infer causation from r alone!"),
                ("spearman_mat = cardholders_df[corr_cols].corr(method='spearman')", "Calculates rank-based monotonic correlations resistant to extreme dollar magnitudes.", "Reveals true Spend continuity (+0.9151) even before outlier cleaning."),
                ("assert min_r >= -1.0 - 1e-12 and max_r <= 1.0 + 1e-12", "Programmatic mathematical guardrail confirming valid correlation domain.", "Catches numerical instability or broken manual covariance formulas automatically."),
            ],
            "output_interp": "Verifies [-0.5590, 1.0000] bounds, proves Core Spend linearity (+0.9718) and +0.9990 collinearity, and compares Pearson vs. Spearman target correlations across all 10 features.",
            "diagram_interp": None,
            "room_check": "Ask: 'Notice credit_utilization_pct has Pearson r = -0.2750 with next_quarter_spend, yet Spearman rho = +0.0017. Why?' -> Utilization behaves non-monotonically across tiers (Infinite VIPs spend hugely at 19% util; stressed revolvers spend moderately at 78% util; Dormants barely spend at 6% util).",
            "plot_file": None,
        },
        {
            "target_md_idx": 11, "code_idx": 13,
            "title": "Visual Lab: Full Matrix Heatmap & Target Default Driver Tornado Chart",
            "timing": "Hour 6 (Min 02–10)",
            "spoken": (
                "Visual 3 distills our correlation audit into two coordinated views: a clean lower-triangle correlation heatmap on the left to spotlight collinear feature clusters, paired with a sorted horizontal bar chart on the right ranking the linear drivers of GoodBad.\n\n"
                "We create fig, axes = plt.subplots(1, 2, figsize=(14.5, 5.6), gridspec_kw={\"width_ratios\": [1.35, 1.0]}), giving the 11x11 heatmap 35% wider space than the bar chart so cell annotations never crowd. After mapping compact labels via short_names and computing core_corr = core_df[corr_cols].corr(method=\"pearson\").rename(...), mask = np.triu(np.ones_like(core_corr, dtype=bool), k=1) conceals the duplicate upper triangle while k=1 preserves the 1.00 diagonal. Inside sns.heatmap(...), passing cmap=\"RdBu_r\", vmin=-1.0, vmax=1.0, center=0.0, fmt=\".2f\", linewidths=0.5, and annot_kws={\"size\": 8} locks zero cleanly at white. On axes[1], gb_corr = core_df[corr_cols].corr(method=\"pearson\")[\"GoodBad\"].drop(\"GoodBad\").rename(short_names).sort_values() strips the target's self-correlation and orders drivers ascending, bar_colors encodes negative values in ALERT_RED and positive values in APEX_TEAL, set_xlim(-0.75, 0.75) preserves room for +/-0.025 value labels, and plt.savefig(\"mod3_correlation_heatmap.png\", dpi=180, bbox_inches=\"tight\") exports the 1450 x 560 dashboard.\n\n"
                "Computing core_corr on core_df removes the 10 extreme anomalies so true structural relationships emerge clearly—including +0.97 between PrevSpend and NextSpend and +1.00 (rounded from +0.9990) between PrevSpend and AvgMoSpend.\n\n"
                "Inspect both panels on screen. On the left, Core Portfolio Pearson Correlation Matrix (-1 <= r <= +1) glows dark crimson (+0.81 to +1.00) across the Income, Limit, PrevSpend, AvgMoSpend, XBorder%, and NextSpend block, with cool blue -0.56 and -0.44 tiles along the bottom GoodBad row. On the right, Linear Drivers of Non-Default (GoodBad = 1) places Alert Red risk bars at the bottom—Util% (-0.56) and Late12m (-0.44)—climbing cleanly into Apex Teal stability bars led by Tenure (+0.34), Income (+0.36), and Limit (+0.36). Next, let's complete Cell 15 for the Module 3 Capstone checkpoint."
            ),
            "statements": [
                ("gridspec_kw={'width_ratios': [1.35, 1.0]}", "Allocates wider space to the 10x10 heatmap and compact horizontal space to the driver ranking.", "Balances dense matrix legibility alongside crisp text labels on the bar chart."),
                ("gb_corr = core_df_corr['GoodBad'].drop('GoodBad').sort_values()", "Sorts feature correlations with repayment outcome from worst default risk to strongest healthy signal.", "Transforms a noisy row of numbers into an instant ordered risk-driver ranking."),
                ("color=['#C0392B' if v < 0 else '#008080']", "Maps negative risk associations to Alert Red and positive repayment stability to Apex Teal.", "Encodes directionality pre-attentively without forcing executives to read minus signs."),
            ],
            "output_interp": "Renders and saves mod3_correlation_heatmap.png (1450 x 560).",
            "diagram_interp": "Left ('Core Portfolio Pearson Correlation Matrix'): Diverging heatmap highlighting near-perfect +1.00 redundancy between prev_quarter_spend and avg_monthly_spend plus dark red +0.89–+0.97 cluster across income/limit/cross-border spend, and blue negative stripes down utilization/late_payments against GoodBad. Right ('Linear Drivers of Non-Default'): Horizontal bar chart from bottom credit_utilization_pct (-0.56 red) and late_payments_12m (-0.44 red) up to credit_limit (+0.36 teal) and annual_income_k (+0.36 teal).",
            "room_check": "Ask: 'On the right chart, why is credit_utilization_pct shaded Alert Red (-0.56)?' -> Target GoodBad=1 means Non-Defaulter; therefore negative correlation means higher utilization strongly drives Bad (Default=0).",
            "plot_file": "03_Descriptive_Stats_Portfolio__C13_0.png",
        },
        {
            "target_md_idx": 14, "code_idx": 15,
            "title": "Module 3 Guided Practice & Verification Checkpoint",
            "timing": "Hour 6 (Min 10–18)",
            "spoken": (
                "To wrap up Module 3 before entering data preparation, this guided capstone checkpoint answers four rapid-fire requests from Apex National Bank's CFO and Risk Committee—profiling swipe-level transactions, verifying age symmetry, pinpointing GoodBad extremes, and locking down descriptive statistical taxonomy.\n\n"
                "In item 1, we pull txn_amt = transactions_df[\"txn_amount\"] and calculate .mean(), .median(), .max() - .min() Range, .quantile(0.75) - .quantile(0.25) IQR, and .skew(). In item 2, we evaluate .mean(), .median(), and .skew() on age_s = cardholders_df[\"age\"] to check whether |skewness| stays below 0.3. In item 3, we form gb_series = cardholders_df[corr_cols].corr(method=\"pearson\")[\"GoodBad\"].drop(\"GoodBad\")—remember that omitting .drop(\"GoodBad\") makes .idxmax() falsely return \"GoodBad\" with r = +1.0000! We then extract both column names and numeric values via .idxmax(), .max(), .idxmin(), and .min(), verifying -1 <= val <= 1 directly inside the f-strings. In item 4, we formally assign [Mean, Median, Mode, Range] to their proper statistical families.\n\n"
                "Check every printed verification line: first, Q1 Transaction Amount averages $87.73 against a $60.45 Median, with a $1,378.79 Range, $74.66 IQR, and +3.617 Skewness—proving swipe amounts are strongly right-skewed due to luxury and travel high tickets. Second, Cardholder Age prints 38.92 yrs Mean versus 39.00 yrs Median with +0.286 Skewness, confirming approximate symmetry. Third, excluding GoodBad itself, strongest positive driver is credit_limit (r = +0.3625, valid within [-1, +1]: True) and strongest negative driver is credit_utilization_pct (r = -0.5590, valid: True). Fourth, Mean, Median, and Mode belong strictly to Central Tendency, whereas Range (Max - Min), IQR, Variance, and Standard Deviation belong to Dispersion.\n\n"
                "Lock in that taxonomy rule—Range is always a measure of Dispersion, never Central Tendency. With CRISP-DM Phase 2 complete, we are ready for Module 4 (00_PreRead_Mod4 and 04_Diagnostic_EDA_FeatureEng.ipynb) to repair those 9 bureau NaNs, Winsorize our 10 spend anomalies, and engineer leak-free model features."
            ),
            "statements": [
                ("transactions_df['txn_amount'] statistics", "Confirms swipe Mean ($87.73), Median ($60.45), Range ($1,378.79), IQR ($74.66), Skew (+3.617).", "Proves transaction logs are strongly right-skewed due to luxury/travel high tickets."),
                ("gb_series.idxmax() & .idxmin()", "Identifies credit_limit (+0.3625) and credit_utilization_pct (-0.5590) programmatically.", "Validates [-1, +1] range assertion automatically before signing off."),
            ],
            "output_interp": "Prints verified swipe profile, Age profile (+0.286), GoodBad extremes, and Descriptive Taxonomy mapping.",
            "diagram_interp": None,
            "room_check": "Ask: 'Is IQR a measure of Central Tendency or Dispersion?' -> Dispersion (Certification Exam staple!).",
            "plot_file": None,
        },
    ],

    # =========================================================================
    # MODULE 4 PRE-READ
    # =========================================================================
    "04_Mod4_Diagnostic_EDA_FeatureEng/00_PreRead_Mod4_EDA_Preprocessing_Constructs.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Module 4 Pre-Read Setup & Loading the Flawed Bureau Table",
            "timing": "Pre-Class / Min 0–2",
            "spoken": (
                "Entering Module 4 Pre-Read, we pivot from describing clean patterns to repairing realistic banking data flaws without leaking holdout statistics into training. This setup cell initializes our shared NovaPay and Apex National Bank tables deterministically—including bureau_snapshot_df, which injects 9 missing utilization values alongside unmasked ground-truth cardholders_df.\n\n"
                "At the top of the cell, _REQUIRED_PKGS pairs seven module names—numpy, pandas, matplotlib, seaborn, scipy, sklearn, and statsmodels—with their pip package names and probes each via importlib.util.find_spec(mod) is None. Only if _missing is non-empty do we check globals().get(\"get_ipython\") to invoke quiet %pip install -q inside Colab or Jupyter, or fall back to subprocess.check_call; skipping find_spec and reinstalling unconditionally slows every restart. Next, we import NumPy, Pandas, Matplotlib, and Seaborn, set sns.set_theme(style=\"whitegrid\"), and lock our five NovaPay and Apex hex constants. Inside load_novapay_apex_data(seed: int = 42), passing seed=42 to np.random.default_rng(seed) creates an isolated PCG64 generator rather than legacy global np.random.seed(), guaranteeing identical synthetic data across every laptop.\n\n"
                "Calling load_novapay_apex_data(seed=42) builds cardholders_df (1,000 rows by 16 columns, holding 10 injected spend spikes between $19,500 and $32,000 via replace=False), copies six underwriting columns into bureau_snapshot_df using .copy(), and assigns np.nan via bureau_snapshot_df.iloc[missing_idx, 3] = np.nan across 9 distinct rows in credit_utilization_pct alongside 6,000 rows in transactions_df and 24 rows in monthly_portfolio_df. Our output prints Connected NovaPay x Apex Pre-Read Dataset Ready! (cardholders_df: (1000, 16) ).\n\n"
                "With clean ground-truth cardholders_df and flawed bureau_snapshot_df both active in memory, let's advance to Cell 4 to audit those 9 missing entries and contrast Pandas .fillna() against Scikit-Learn's SimpleImputer."
            ),
            "statements": [
                ("from sklearn.impute import SimpleImputer ... StandardScaler", "Loads scikit-learn preprocessing primitives alongside SciPy stats.", "Establishes the fit-transform pipeline mindset needed to avoid data leakage."),
                ("load_novapay_apex_data(seed=42)", "Reproduces the exact 9 bureau NaNs and 1,000 cardholder rows deterministically.", "Ensures identical benchmark numbers during pre-class practice."),
            ],
            "output_interp": "Confirms cardholders_df (1,000 x 16) loaded smoothly.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why can't Scikit-Learn fit() accept raw NaNs directly in standard linear/logistic pipelines?' -> Linear algebra operations raise ValueError on NaN inputs unless imputed first.",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "Missing Value Audit & Pandas .fillna() vs. sklearn SimpleImputer()",
            "timing": "Pre-Class / Min 2–5",
            "spoken": (
                "Standard linear and logistic estimators in Scikit-Learn raise ValueError immediately if even a single NaN enters .fit(). Here we inspect the 9 missing values inside bureau_snapshot_df and compare quick Pandas workarounds against Scikit-Learn's SimpleImputer, which persists training statistics cleanly for live NovaPay and Apex National Bank underwriting.\n\n"
                "After importing SimpleImputer from sklearn.impute, we call bureau_snapshot_df.isnull().sum() to audit missing counts column by column before picking a repair rule. Next, we benchmark three approaches: df_drop = bureau_snapshot_df.dropna() discards incomplete rows outright, whereas df_imp = bureau_snapshot_df.copy() creates an independent DataFrame copy before computing med_val = df_imp[\"credit_utilization_pct\"].median() and calling .fillna(med_val)—skipping .copy() silently mutates bureau_snapshot_df in place or triggers SettingWithCopyWarning. Then we instantiate imputer = SimpleImputer(strategy=\"median\") and call imp_array = imputer.fit_transform(bureau_snapshot_df[[\"credit_utilization_pct\"]]). Passing strategy=\"median\" resists high-utilization tail distortion better than strategy=\"mean\", while double brackets [[\"credit_utilization_pct\"]] supply the mandatory 2D (n_samples, n_features) matrix rather than a 1D Series that crashes with ValueError. Unlike ad-hoc Pandas .fillna(), wrapping imputation in SimpleImputer captures the learned statistic inside imputer.statistics_[0] so cross-validation pipelines can fit on training rows and transform holdout rows with zero leakage. Notice also how df_imp.isnull().sum().sum() reduces a DataFrame across columns whereas np.isnan(imp_array).sum() checks NumPy ndarrays.\n\n"
                "Check the exact console output: the column audit isolates 9 nulls in credit_utilization_pct and 0 across the other five columns. Calling dropna() drops len(df_drop) down to 991 rows. Both Pandas .fillna(median) and SimpleImputer(strategy=\"median\") retain all 1,000 rows, learn the identical 26.83% median stored in imputer.statistics_[0], and leave 0 nulls behind.\n\n"
                "Never fill missing credit utilization with 0, because zero-filling disguises unverified borrowers as completely debt-free! Next, let's move to Cell 6 to expose the pooled Tukey IQR fence trap and apply P99 .clip() Winsorization."
            ),
            "statements": [
                ("bureau_snapshot_df.isnull().sum()", "Audits null counts per column cleanly showing 9 missing in credit_utilization_pct.", "Always inspect exact per-column null totals before picking drop vs. impute strategies."),
                ("df_imp['credit_utilization_pct'].fillna(med_val)", "Replaces all 9 missing entries with 26.83% across an exploratory DataFrame copy.", "Notice .copy() protects original bureau_snapshot_df from mutating mid-experiment."),
                ("SimpleImputer(strategy='median').fit_transform(...)", "Fits median statistic inside a scikit-learn object preserving fitted .statistics_[0].", "Double brackets [[...]] pass the required 2D array to scikit-learn transformers."),
            ],
            "output_interp": "Proves dropna() loses 9 rows (991), whereas both .fillna() and SimpleImputer retain all 1,000 rows with 0 nulls left and learned median = 26.83%.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why did we wrap ['credit_utilization_pct'] in double brackets inside SimpleImputer.fit_transform()?' -> Scikit-Learn transformers require 2D (n_samples, n_features) arrays, not 1D Series.",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "Tukey IQR Trap vs. P99 Winsorization (.clip()) + Boxplots",
            "timing": "Pre-Class / Min 5–9",
            "spoken": (
                "Aggressive outlier filtering is one of the fastest ways to harm banking P&L: when a card portfolio mixes everyday mass tiers with affluent VIP accounts, a naive pooled outlier rule falsely flags high-value customers. Here we contrast Tukey's IQR fence against 99th-percentile .clip() Winsorization and inspect before-and-after boxplots.\n\n"
                "We start with spend = cardholders_df[\"prev_quarter_spend\"], calculate q1, q3 = spend.quantile(0.25), spend.quantile(0.75) and iqr = q3 - q1, and compute Tukey's upper fence = q3 + 1.5 * iqr. Next, we compute p99 = spend.quantile(0.99) and run clipped = spend.clip(upper=p99). Passing upper=p99 caps only values above the 99th percentile without changing lower observations or dropping any rows—preserving sample size unlike row deletion. After printing (spend > fence).sum(), clipped.max(), and len(clipped), we allocate plt.subplots(1, 2, figsize=(10.5, 3.6)), pass x=spend and x=clipped into sns.boxplot(...) so boxes render horizontally along the dollar axis, overlay dashed NOVAPAY_NAVY axvline markers at fence and p99, set legends at fontsize=8, apply plt.tight_layout(), and save preread4_winsorization.png.\n\n"
                "Examine the two printed thresholds carefully: the pooled Tukey Fence lands at $7,763.49, flagging 167 accounts—nearly 17% of the bank, sweeping up legitimate NovaPay Infinite VIPs whose spend averages over $8,500! By contrast, the P99 Cap sits at $13,899.10, reducing clipped.max() cleanly from $30,335.30 down to $13,899.10 while keeping all 1,000 rows intact.\n\n"
                "Look across both boxplots on screen. On the left, Raw Q1 Spend (10 Spikes Pull Tail to $32k) compresses the red IQR box below $5,000 while the dashed navy Tukey Fence $7,763 cuts straight across legitimate upper-tier circles and isolated anomalies stretch past $30,000. On the right, P99 Winsorized Spend (All 1,000 Rows Preserved) lets the teal box ($2,000–$4,300) and whisker ($7,763) expand clearly, keeping legitimate VIP circles intact while stacking only the capped top-1% spikes right along the dashed navy P99 Cap $13,899 boundary. Next, let's head to Cell 8 for categorical contingency tests and One-Hot Encoding."
            ),
            "statements": [
                ("fence = q3 + 1.5 * (q3 - q1)", "Computes pooled global Tukey upper outlier threshold ($7,763.49).", "Reveals why pooling vastly different customer tiers produces false outlier flags."),
                ("clipped = spend.clip(upper=spend.quantile(0.99))", "Winsorizes (caps) extreme values above the 99th percentile ($13,899.10) without deleting rows.", "Eliminates squared-error explosions in OLS regression while preserving sample size and legitimate Infinite VIP volume."),
            ],
            "output_interp": "Shows Tukey Fence ($7,763.49, flagging 167 rows!) vs. P99 Cap ($13,899.10, keeping max=$13,899.10 across all 1,000 accounts).",
            "diagram_interp": "Left red Boxplot: Dense narrow red box squashed on the left below $5,000 while dashed navy Tukey Fence ($7,763) slices straight through upper spenders and isolated anomalies march past $30,000. Right teal Boxplot: Clean IQR box expansion up to ~$13,900 max whisker with the dashed navy P99 cap sitting cleanly at the far right boundary ($13,899).",
            "room_check": "Ask: 'What is the difference between trimming (dropping) outliers vs. Winsorizing (.clip()) them?' -> Trimming deletes rows (losing data/risk records); Winsorizing caps extreme values to a clean threshold ceiling while preserving n=1,000.",
            "plot_file": "00_PreRead_Mod4_EDA_Preprocessing_Constructs__C6_0.png",
        },
        {
            "target_md_idx": 7, "code_idx": 8,
            "title": "Categorical Diagnostics: Chi-Square, Cramer's V & pd.get_dummies(drop_first=True)",
            "timing": "Pre-Class / Min 9–12",
            "spoken": (
                "Before converting text columns into numeric model inputs, we must verify empirically whether categories separate repayment risk and encode them without breaking linear algebra invertibility. Here we pair row-normalized cross-tabs, Pearson's Chi-Square test with Cramér's V, and drop_first=True One-Hot Encoding.\n\n"
                "After importing chi2_contingency from scipy.stats, we build ct_counts = pd.crosstab(cardholders_df[\"CreditHistory\"], cardholders_df[\"GoodBad\"]) with raw integer counts, alongside ct_rates = pd.crosstab(..., normalize=\"index\") * 100. Setting normalize=\"index\" scales each row to 100% so small categories compare cleanly against large ones; critically, we pass ct_counts—never normalized percentages—into chi2_contingency(ct_counts) because percentages corrupt Chi-Square math. Unpacking the 4-tuple (chi2, p_val, dof, _) lets us calculate scale-free cramers_v = np.sqrt(chi2 / (n_tot * (min(ct_counts.shape) - 1))) inside [0, 1], correcting for Chi-Square's dependence on sample size n. Below that, pd.get_dummies(..., columns=[\"card_tier\", \"CreditHistory\"], drop_first=True, dtype=int) encodes the first five rows: drop_first=True omits one reference baseline per feature to avoid the Dummy Variable Trap (perfect multicollinearity), and dtype=int returns 0/1 integers rather than Pandas 2.x True/False booleans.\n\n"
                "Check the printed tables: row-normalized Good (1) survival climbs from 44.1% in A30 (55.9% Bad) and 55.3% in A31 up to 66.6% in A32, dips to 61.3% in A33, and reaches 81.0% in A34 (19.0% Bad). The independence test confirms statistical significance (chi2=38.53, dof=4, p=8.70e-08) with moderate effect strength (Cramer's V=0.196), while small_ohe prints a crisp 5-row integer table with credit_limit and 0/1 indicator columns for NovaPay Infinite, NovaPay Platinum, CreditHistory_A32, and CreditHistory_A34.\n\n"
                "Because A33 scores worse than A32, arbitrary 0..4 integer mapping would inject false linearity—making One-Hot Encoding mandatory. Next, let's advance to Cell 10 to enforce stratified splitting and leak-free train-only scaling."
            ),
            "statements": [
                ("pd.crosstab(..., normalize='index') * 100", "Turns raw contingency counts into row percentages so rare tiers (e.g. A30) can be compared cleanly.", "Row normalization reveals true risk rates without raw volume distortion."),
                ("chi2_contingency(ct_counts) & cramers_v", "Computes Pearson Chi-Square p-value and scale-free effect strength Cramer's V in [0, 1].", "Chi2 grows mechanically with sample size n; Cramer's V isolates real association strength (0.196 here)."),
                ("pd.get_dummies(..., drop_first=True, dtype=int)", "One-hot encodes categories into k-1 integer indicator columns.", "Omitting drop_first=True triggers the Dummy Variable Trap (perfect rank collinearity in OLS); omitting dtype=int returns bools."),
            ],
            "output_interp": "Documents Chi2=38.53 (dof=4, p=8.70e-08), Cramer's V=0.196, and displays a clean 0/1 integer 5-row one-hot matrix.",
            "diagram_interp": None,
            "room_check": "Ask: 'If CreditHistory has 5 categories (A30..A34) and we pass drop_first=True, how many dummy columns appear?' -> 4 columns (A31..A34); A30 becomes the implicit baseline represented when all 4 equal 0.",
            "plot_file": None,
        },
        {
            "target_md_idx": 9, "code_idx": 10,
            "title": "Stratified Split & Leak-Free Train-Only Scaling Rule",
            "timing": "Pre-Class / Min 12–15",
            "spoken": (
                "No feature engineering pipeline survives model validation if test-set means, standard deviations, or min-max extremes leak into training. This cell enforces the core engineering protocol across NovaPay and Apex National Bank modeling workflows: execute a stratified train-test split first, then fit StandardScaler and MinMaxScaler exclusively on training observations.\n\n"
                "After importing train_test_split, StandardScaler, and MinMaxScaler, we slice num_cols = [\"annual_income_k\", \"credit_limit\", \"credit_utilization_pct\"] and call train_test_split(cardholders_df[num_cols], cardholders_df[\"GoodBad\"], test_size=0.20, random_state=42, stratify=cardholders_df[\"GoodBad\"]). Setting test_size=0.20 reserves 200 holdout accounts alongside 800 training rows, random_state=42 locks reproducibility, and stratify=cardholders_df[\"GoodBad\"] balances Good/Bad prevalence across both sets; omitting stratify lets random sampling skew defaulter counts between Train and Test. Next, we instantiate std_scaler = StandardScaler() (z-scores with mean 0 and SD 1, well suited to linear, logistic, and K-Means models) and mm_scaler = MinMaxScaler() (bounded onto [0.0, 1.0], common for neural networks though sensitive to extreme tails). Look closely at lines 13–15: std_scaler.fit_transform(X_tr) fits parameters strictly on X_tr, while std_scaler.transform(X_te) applies those frozen training parameters to X_te—calling .fit_transform() on X_te or on full data leaks holdout distribution stats!\n\n"
                "Verify the printed checks using axis=0 (column-wise down rows rather than across features): Train Good%=69.25% matches Test Good%=69.00% tightly via stratify=y. On X_tr_std, mean(axis=0).round(3) prints [ 0.  0. -0.] and std(axis=0).round(3) prints [1. 1. 1.]; on X_tr_mm, min reads [0. 0. 0.] and max reads [1. 1. 1.]. Note that X_te_std is not expected to average exact 0.000—a slight test-mean offset proves zero holdout statistics leaked!\n\n"
                "With imputation, Winsorization, chi2_contingency, drop_first=True encoding, and train-only scaling verified, we are ready to launch the main Module 4 lab (04_Diagnostic_EDA_FeatureEng.ipynb) and build Apex's full Phase 3 pipeline."
            ),
            "statements": [
                ("train_test_split(..., test_size=0.20, random_state=42, stratify=y)", "Holds out 20% test rows while preserving exact 69.2% class ratio across Train and Test.", "Prevents unlucky random splits from putting disproportionately more defaulters into the test set."),
                ("std_scaler.fit_transform(X_tr) then .transform(X_te)", "Standardizes training columns to z-scores (mean 0, SD 1) and freezes those parameters for X_test.", "Note X_te_std mean won't equal exact 0.000—that's the proof zero test statistics leaked!"),
                ("mm_scaler = MinMaxScaler()", "Scales features strictly onto bounded [0.0, 1.0] intervals.", "Contrast: StandardScaler tolerates mild tails better (SVM/Linear/K-Means), while MinMaxScaler clips to [0,1] (Neural Nets)."),
            ],
            "output_interp": "Verifies exact 69.20% Train/Test Good match plus StandardScaler (mean~0, std~1) and MinMaxScaler (min=0, max=1) on training data.",
            "diagram_interp": None,
            "room_check": "Ask: 'Suppose your holdout set after X_test_std = std_scaler.transform(X_test) has mean = +0.08 instead of 0.00. Is your code broken?' -> No! That proves zero test-set information leaked into training parameters.",
            "plot_file": None,
        },
    ],

    # =========================================================================
    # MODULE 4 MAIN NOTEBOOK
    # =========================================================================
    "04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb": [
        {
            "target_md_idx": 0, "code_idx": 1,
            "title": "Module 4 Setup & Exposing Missingness in bureau_snapshot_df",
            "timing": "Hour 6 (Min 18–21)",
            "spoken": (
                "Let's launch Module 4 live execution, transitioning from CRISP-DM Phase 2 Data Understanding into Phase 3 Data Preparation—the stage consuming 40%–50% of enterprise analytics effort. This setup cell initializes both clean ground-truth cardholders_df and flawed bureau_snapshot_df side by side so we can benchmark every repair against true unmasked utilization.\n\n"
                "At the top, _REQUIRED_PKGS pairs six core packages—numpy, pandas, matplotlib, seaborn, scipy, and sklearn—with their pip names and checks importlib.util.find_spec(mod) is None before invoking quiet %pip install -q via globals().get(\"get_ipython\") or subprocess.check_call only when missing. We then import NumPy, Pandas, Matplotlib, Seaborn, StandardScaler, MinMaxScaler, and train_test_split upfront so later cells stay uncluttered, apply sns.set_theme(style=\"whitegrid\"), and lock our five NovaPay and Apex hex constants. Inside load_novapay_apex_data(seed: int = 42), passing seed=42 to np.random.default_rng(seed) creates an isolated PCG64 generator instead of legacy global np.random.seed(), building 1,000 accounts with 10 spend spikes ($19,500–$32,000) via replace=False before slicing bureau_snapshot_df with .copy() and injecting 9 random MCAR np.nan values at bureau_snapshot_df.iloc[missing_idx, 3] = np.nan.\n\n"
                "Executing the cell prints Module 4 Diagnostic EDA Environment Ready!, confirms cardholders_df at (1000, 16), and verifies bureau_snapshot_df at (1000, 6) with (Missing: 9) via int(bureau_snapshot_df.isnull().sum().sum()). Keeping unmasked cardholders_df intact alongside flawed bureau_snapshot_df gives us an exact benchmark for measuring Mean, Median, and SD recovery.\n\n"
                "With both ground-truth and flawed bureau tables verified in memory, let's proceed straight into Cell 3 for Part 1: our missing-value audit and three-way imputation benchmark."
            ),
            "statements": [
                ("load_novapay_apex_data(seed=42)", "Provides both clean baseline cardholders_df and flawed bureau_snapshot_df (9 NaNs).", "Enables controlled A/B benchmarking of imputation error against true unmasked utilization."),
            ],
            "output_interp": "Confirms cardholders_df (1,000 x 16) and bureau_snapshot_df (1,000 x 6, Missing: 9).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why keep cardholders_df intact while repairing bureau_snapshot_df?' -> Having ground truth lets us measure how closely Mean vs. Median imputation recovers the true 26.68% / 27.473% distribution.",
            "plot_file": None,
        },
        {
            "target_md_idx": 2, "code_idx": 3,
            "title": "Three-Way Missingness Benchmark & SimpleImputer(add_indicator=True)",
            "timing": "Hour 6 (Min 21–32)",
            "spoken": (
                "In Part 1, we repair the 9 missing entries in bureau_snapshot_df. Because credit_utilization_pct is Apex's strongest predictor of default, dropping the column or filling nulls with 0 would severely distort risk scoring—so we benchmark row drop, Mean imputation, and Median imputation against ground truth, then verify Scikit-Learn's SimpleImputer.\n\n"
                "First, missing_counts = bureau_snapshot_df.isnull().sum() and missing_pct compute audit_tbl. Next, we create three non-destructive branches: df_dropped = bureau_snapshot_df.dropna(), df_mean_imp = bureau_snapshot_df.copy() filled via .mean(), and df_med_imp = bureau_snapshot_df.copy() filled via .median()—using .copy() protects bureau_snapshot_df from in-place mutation across comparisons. We assemble comp_df rounded to 3 decimals comparing Rows, Mean_Util, Median_Util, and Std_Util against unmasked cardholders_df. Finally, we import SimpleImputer, instantiate sklearn_imp = SimpleImputer(strategy=\"median\", add_indicator=True), and execute imp_matrix = sklearn_imp.fit_transform(bureau_snapshot_df[[\"credit_utilization_pct\"]]). Double brackets supply the required 2D array, while add_indicator=True appends a second 0/1 binary missingness column so models retain signal if bureau pull failures correlate with thin-file risk!\n\n"
                "Inspect the three printed outputs carefully: audit_tbl finds exactly 9 nulls (0.9%) in credit_utilization_pct and 0 elsewhere. Ground Truth sits at 1,000 rows, Mean 35.480%, Median 26.68%, SD 27.473%. Strategy A (dropna) sacrifices 9 records (991 rows, Mean 35.578%, Median 26.83%, SD 27.503%). Strategy B (Mean Imputation) keeps 1,000 rows yet pushes Median_Util upward by +0.50 percentage points to 27.18% (SD 27.379%) due to right skew. Strategy C (Median Imputation) keeps all 1,000 rows with Median_Util at 26.83% (Mean 35.500%, SD 27.391%), aligning with SimpleImputer (Learned train median = 26.83%, Flags retained = 9, Post-impute NaNs = 0).\n\n"
                "In production pipelines, always fit that median strictly inside X_train. Next, let's jump to Cell 5 for Part 2: contrasting pooled Tukey IQR fences against 99th-percentile Winsorization."
            ),
            "statements": [
                ("comp_df comparing dropna vs. Mean vs. Median", "Measures row survival alongside Mean, Median, and SD distortion against ground truth.", "Proves empirically why right-skewed banking features demand Median rather than Mean imputation."),
                ("SimpleImputer(strategy='median', add_indicator=True)", "Replaces 9 NaNs with learned median (26.83%) AND appends a 0/1 binary missingness flag column.", "Under MCAR/MNAR in credit underwriting, failing to return a bureau utilization pull itself carries risk predictive signal."),
            ],
            "output_interp": "Audits 9 nulls (0.9% in credit_utilization_pct), prints the 4-row Strategy Benchmark, and confirms SimpleImputer learns 26.83%, creates 9 flags, and leaves 0 NaNs.",
            "diagram_interp": None,
            "room_check": "Ask: 'When missingness isn't purely random (e.g., thin-file risky borrowers fail bureau lookup more often), what crucial extra signal preserves predictive value?' -> add_indicator=True creates a binary missing-flag feature.",
            "plot_file": None,
        },
        {
            "target_md_idx": 4, "code_idx": 5,
            "title": "Tukey IQR Fence vs. P99 Winsorization & Before/After Boxplots",
            "timing": "Hour 6 (Min 32–42)",
            "spoken": (
                "In Part 2, we treat the 10 extreme prev_quarter_spend anomalies spotted in Module 2 and quantified in Module 3. Blindly purging statistical outliers across a multi-tier portfolio risks stripping out Apex's highest-value NovaPay Infinite cardholders, so we compare Tukey's pooled IQR fence against targeted 99th-percentile Winsorization.\n\n"
                "We begin with eda_df = cardholders_df.copy(), compute q1, q3, iqr = q3 - q1, upper_fence = q3 + 1.5 * iqr, and p99_cap = eda_df[\"prev_quarter_spend\"].quantile(0.99), then slice iqr_outliers (> upper_fence) and extreme_anomalies (> 18000). Look at line 19: eda_df[\"prev_quarter_spend_clean\"] = eda_df[\"prev_quarter_spend\"].clip(upper=p99_cap). Instead of deleting rows or overwriting prev_quarter_spend in place—which breaks SR 11-7 raw data traceability—we write capped values into a separate _clean column. Below that, plt.subplots(1, 2, figsize=(13.5, 4.6)) pairs horizontal boxplots (x=...): axes[0] plots raw spend in ALERT_RED with flierprops=dict(marker=\"o\", markerfacecolor=ALERT_RED, markersize=5) and a dashed NOVAPAY_NAVY axvline(upper_fence), while axes[1] plots prev_quarter_spend_clean in APEX_TEAL before saving mod4_outlier_treatment.png at dpi=180.\n\n"
                "Read the console audit numbers: given Q1 = $1,974.11, Q3 = $4,289.86, and IQR = $2,315.75, the pooled Tukey Upper Fence drops to $7,763.49—falsely flagging 167 accounts (nearly 17% of the bank!), including most NovaPay Infinite VIPs averaging $8,540. Meanwhile, the 99th Percentile Cap sits at $13,899.10, cleanly isolating only the top 1% (10 injected anomalies > $18k) while keeping all 1,000 customer rows.\n\n"
                "Compare both panels in mod4_outlier_treatment.png. On the left, BEFORE Outlier Treatment: Raw prev_quarter_spend squashes the red IQR box toward the left wall while the dashed navy IQR Fence ($7,763) slices directly through legitimate upper spenders and 10 extreme red dots stretch past $30,000. On the right, AFTER Outlier Capping (99th Percentile Winsorization) expands the teal box cleanly across the axis, keeping legitimate VIP circles between $7,763 and $12,000 while capping the extreme tail squarely at $13,899. Next, let's proceed to Cell 7 for Part 3: CreditHistory cross-tabulation and Chi-Square diagnostics."
            ),
            "statements": [
                ("upper_fence = q3 + 1.5 * iqr", "Calculates $4,289.86 + 1.5 * $2,315.75 = $7,763.49 pooled fence.", "Demonstrates textbook pooled IQR fences misclassify multi-tier luxury portfolios as outliers."),
                ("eda_df['prev_quarter_spend'].clip(upper=p99_cap)", "Caps only extreme values > $13,899.10 while writing into a NEW clean column prev_quarter_spend_clean.", "Best practice: preserve raw prev_quarter_spend untouched and create _clean alongside it for full audit lineage."),
            ],
            "output_interp": "Confirms Tukey flags 167 rows at $7,763.49 vs. P99 Cap ($13,899.10) cleanly isolating top-1% injected anomalies >$18K; saves mod4_outlier_treatment.png.",
            "diagram_interp": "Side-by-side horizontal boxplots: Left red panel ('BEFORE Outlier Treatment') compresses the IQR box completely to the left edge while the dashed navy IQR Fence ($7,763) slices straight into normal dots and 10 extreme red fliers shoot past $30,000. Right teal panel ('AFTER Outlier Capping') expands cleanly to show the full median, quartiles, upper whisker near $11K, and clean capped maximum right at $13,899.",
            "room_check": "Ask: 'Suppose a modeler winsorized using `eda_df['prev_quarter_spend'] = ...` overwriting the original column before an audit. What SR 11-7 rule did they violate?' -> Data lineage traceability; always keep raw values or explicit anomaly flags alongside capped features.",
            "plot_file": "04_Diagnostic_EDA_FeatureEng__C5_0.png",
        },
        {
            "target_md_idx": 6, "code_idx": 7,
            "title": "CreditHistory (A30–A34) Surprise: Contingency Test, Cramer's V & Charts",
            "timing": "Hour 6 (Min 42–55)",
            "spoken": (
                "Never guess the risk order of alphabetical credit bureau codes from their names alone. In Part 3, we execute cross-tabulation and a Chi-Square independence test on CreditHistory (A30–A34) versus GoodBad to expose a counterintuitive survivorship gradient and prove why ordinal integer encoding would corrupt regression.\n\n"
                "We build ct_counts = pd.crosstab(eda_df[\"CreditHistory\"], eda_df[\"GoodBad\"], margins=True) (adding All row and column sums for volume inspection) and ct_rates = pd.crosstab(..., normalize=\"index\") * 100 (normalizing each code row to 100% so small cohorts compare fairly against large ones). Look at line 16: we create un-margined integer counts ct_raw_chi = pd.crosstab(eda_df[\"CreditHistory\"], eda_df[\"GoodBad\"]) before calling chi2_contingency(ct_raw_chi)—passing ct_counts (with All totals) or normalized percentages into chi2_contingency would corrupt degrees of freedom and p-values. We then derive cramers_v = np.sqrt(chi2_val / (len(eda_df) * (min(ct_raw_chi.shape) - 1))). In the 1350 x 480 figure, axes[0] stacks ct_plot[0] (ALERT_RED Bad) beneath ct_plot[1] (APEX_TEAL Good) via bottom=ct_plot[0].values, while axes[1] draws five colored bars with +1.5 value labels and set_ylim(0, 105) headroom before saving mod4_credithistory_crosstab.png.\n\n"
                "Look closely at the printed numbers: A32 dominates volume (521 accounts: 174 Bad, 347 Good), followed by A34 (305 accounts: 58 Bad, 247 Good), A33 (93), A31 (47), and thin-file A30 (34). Row-normalized Good survival climbs from just 44.12% in A30 (55.88% default!) and 55.32% in A31 to 66.60% in A32, dips back to 61.29% in A33, and peaks at 80.98% in A34 (19.02% default). Chi-Square proves genuine separation (chi2 = 38.53, dof=4, p = 8.70e-08) with moderate Cramer's V = 0.196.\n\n"
                "Examine both panels on screen. On the left, Account Counts by Bureau CreditHistory Code reveals A32 (521 accounts) and A34 (305 accounts, mostly dark teal) holding most portfolio volume. On the right, Good (Non-Defaulter) Rate (%) steps upward from red A30 (44.1%) and orange A31 (55.3%) to navy A32 (66.6%), drops at slate A33 (61.3%), and rises to teal A34 (81.0%). Because A33 falls below A32, the codes are non-monotonic and must be One-Hot Encoded in Cell 9 rather than mapped 0..4."
            ),
            "statements": [
                ("pd.crosstab(..., margins=True) vs. normalize='index'", "Produces total frequency counts (n=1,000) alongside per-code survival percentages.", "Exposes true risk ordering cleanly regardless of differing sample counts (only 34 accounts in A30 vs. 521 in A32)."),
                ("chi2_contingency(ct_raw_chi) & np.sqrt(chi2/(n*(k-1)))", "Tests H0 of independence (chi2=38.53, p=8.70e-08) and computes scale-free Cramer's V (0.196).", "Confirms CreditHistory differences aren't random sampling noise—even though Cramer's V tells us it's one contributing feature, not a silver bullet."),
            ],
            "output_interp": "Shows A30=44.12% Good up to A34=80.98% Good, Chi2=38.53 (dof=4, p=8.70e-08, Cramer's V=0.196), and generates mod4_credithistory_crosstab.png.",
            "diagram_interp": "Left ('Account Counts by Bureau CreditHistory Code'): Stacked vertical bars contrasting Red Bad (0) vs. Teal Good (1) volumes—A32 dominates volume (521 accts) and A34 is second largest (305 accts, mostly dark teal). Right ('Good Rate % by CreditHistory Code'): Left-to-right bars climb from Red A30 (44.1%) through Orange A31 (55.3%) to Navy A32 (66.6%), dip at Slate A33 (61.3%), and peak at Teal A34 (81.0%), proving non-monotonicity and justifying One-Hot Encoding.",
            "room_check": "Ask: 'Why MUST CreditHistory be One-Hot Encoded instead of mapped 0, 1, 2, 3, 4?' -> Notice A33 (61.3%) is WORSE than A32 (66.6%), meaning code suffixes are non-monotonic categorical labels—integer mapping would bake false linear math into regression.",
            "plot_file": "04_Diagnostic_EDA_FeatureEng__C7_0.png",
        },
        {
            "target_md_idx": 8, "code_idx": 9,
            "title": "Domain Feature Engineering, 17-Col One-Hot Matrix & Leak-Free Scaling",
            "timing": "Hour 6 (Min 55–Hour 7 Min 06)",
            "spoken": (
                "In Part 4, we assemble every cleaned ingredient into Apex National Bank's modeling matrix—crafting domain-specific financial ratios, One-Hot Encoding categorical labels without the Dummy Variable Trap, and enforcing a stratified split prior to scaling.\n\n"
                "First, we engineer three ratios with np.round: spend_to_limit_ratio = prev_quarter_spend_clean / credit_limit (4 decimals), avg_txn_ticket = prev_quarter_spend_clean / total_txn_count_qtr (2 decimals), and income_to_limit_ratio = (annual_income_k * 1000) / credit_limit (multiplying by 1,000 puts numerator and denominator in matching dollars!). Notice we use Winsorized prev_quarter_spend_clean rather than raw outlier spend, and keep income_to_limit_ratio on eda_df for Cell 11 while selecting 10 continuous features in num_cols alongside cat_cols = [\"card_tier\", \"CreditHistory\"]. Calling encoded_df = pd.get_dummies(eda_df[num_cols + cat_cols], columns=cat_cols, drop_first=True, dtype=int) drops reference baselines card_tier_NovaPay Classic and CreditHistory_A30 to avoid singular collinearity, while dtype=int emits clean 0/1 integers instead of booleans. Next, train_test_split(encoded_df, eda_df[\"GoodBad\"], test_size=0.20, random_state=42, stratify=eda_df[\"GoodBad\"]) creates our 800/200 split FIRST, StandardScaler() and MinMaxScaler() call .fit_transform(X_train[num_cols]) strictly on training data, .transform(X_test[num_cols]) applies frozen params to holdout data without touching 0/1 dummy columns, and wrapping output in pd.DataFrame(..., columns=num_cols) restores feature names lost by NumPy arrays.\n\n"
                "Verify the printed diagnostics: encoded_df.shape lands squarely at (1000, 17)—10 continuous columns plus 3 card_tier dummies (Infinite, Platinum, Signature) and 4 CreditHistory dummies (A31 through A34). On X_train_std, checking annual_income_k, credit_limit, and credit_utilization_pct shows mean = 0.000 and std = 1.001 (Pandas .std() divides by n - 1 on 800 rows while StandardScaler divides by n), and X_train_mm spans exact 0.0 to 1.0 bounds.\n\n"
                "With our leak-free (1000, 17) matrix and train-only scalers verified, let's wrap up Module 4 in Cell 11 by measuring the correlation of engineered stress ratios and quantifying multi-delinquency risk lift."
            ),
            "statements": [
                ("spend_to_limit_ratio / avg_txn_ticket / income_to_limit_ratio", "Combines cleaned numerator and limit/frequency denominators into scaled behavioral stress ratios.", "Captures balance relative to credit line capacity—far more informative than raw spend dollars alone."),
                ("pd.get_dummies(eda_df[num_cols + cat_cols], columns=cat_cols, drop_first=True, dtype=int)", "Converts 10 continuous + 2 categorical features cleanly into the exact (1000, 17) integer/float model matrix.", "Notice card_tier_NovaPay Classic and CreditHistory_A30 drop as reference baselines automatically."),
                ("std_scaler.fit_transform(X_train[num_cols]); std_scaler.transform(X_test[num_cols])", "Fits z-score mean/SD solely on 800 training rows (mean~0, std~1.001) and applies them frozen to 200 test rows.", "Strict zero-leakage protocol required before entering Module 5 and Module 6 modeling."),
            ],
            "output_interp": "Verifies shape (1000, 17), exact feature names, StandardScaler Train stats (mean=0.000, std=1.001), and MinMaxScaler bounds (0.0 to 1.0).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why shouldn't binary 0/1 One-Hot dummy columns necessarily be fed through MinMaxScaler?' -> They already sit strictly on [0, 1]! Only continuous columns require explicit scale alignment here.",
            "plot_file": None,
        },
        {
            "target_md_idx": 10, "code_idx": 11,
            "title": "Module 4 Guided Lab: Stress Ratio Power & Delinquency 4.17x Risk Lift",
            "timing": "Hour 7 (Min 06–15)",
            "spoken": (
                "Before handing clean features to Module 5 Regression and Module 6 Classification, this final Module 4 checkpoint tests the predictive power of engineered banking stress ratios, confirms zero residual nulls across repaired bureau tables, and quantifies how steeply default rates climb once delinquencies accumulate.\n\n"
                "On line 1, we construct eda_df[\"utilization_income_stress\"] = np.round(eda_df[\"credit_utilization_pct\"] / eda_df[\"annual_income_k\"], 4) to scale revolving credit pressure relative to income capacity, then evaluate .corr()[\"GoodBad\"].drop(\"GoodBad\") across all four engineered ratios (dropping \"GoodBad\" removes the trivial +1.0000 self-correlation). On line 6, int(df_dropped.isnull().sum().sum()) and int(df_med_imp.isnull().sum().sum()) perform a final zero-null sanity check across both repaired bureau extracts. Look closely at lines 8–9: because GoodBad == 1 represents a Non-Defaulter, computing (1 - eda_df.loc[..., \"GoodBad\"].mean()) * 100 converts survival probability directly into Default Rate for late_payments_12m == 0 versus late_payments_12m >= 2 (omitting 1 - would measure survival instead of default!), and dividing def_two_plus / def_zero_late yields exact relative risk lift.\n\n"
                "Inspect every printed output: utilization_income_stress achieves r = -0.5473 correlation with GoodBad (rivaling raw utilization's -0.5590), followed by spend_to_limit_ratio (-0.2768), income_to_limit_ratio (-0.2702), and avg_txn_ticket (+0.0203). Both df_dropped and df_med_imp confirm 0 missing values remaining. Most strikingly, cardholders with 0 late payments default at 19.10%, whereas cardholders with 2+ late payments surge to 79.63% default—a massive 4.17x risk lift!\n\n"
                "That 4.17x jump foreshadows why non-linear tree splits in Module 6 pair so effectively with linear scorecards, while P99 Winsorization, drop_first=True encoding, and train-only scaling eliminate leakage ahead of Module 5. With CRISP-DM Phase 3 Data Preparation complete, we are ready to step into Module 5 (05_Spend_Forecasting_Regression.ipynb) to forecast next_quarter_spend and resolve our r = +0.9990 collinearity trap using VIF, Ridge, and Lasso."
            ),
            "statements": [
                ("eda_df['credit_utilization_pct'] / eda_df['annual_income_k']", "Engineers an income-normalized utilization stress metric and audits correlation vs. GoodBad.", "Demonstrates high-leverage domain feature engineering achieving r = -0.5473 predictive power."),
                ("def_two_plus / def_zero_late", "Computes conditional default rates for 0 vs. >=2 12-month delinquencies.", "Quantifies non-linear risk escalation (19.10% -> 79.63%, 4.17x lift) supporting non-linear thresholds in Mod 6."),
            ],
            "output_interp": "Prints engineered ratio correlations (utilization_income_stress = -0.5473), 0 post-treatment nulls check, and 4.17x delinquency lift.",
            "diagram_interp": None,
            "room_check": "Ask: 'Before handing data from Module 4 to Module 5 Regression, name two bugs we just eliminated.' -> Extreme spend anomaly distortion (P99 Winsorization) and categorical/test-set leakage (drop_first=True + train-only scaling).",
            "plot_file": None,
        },
    ],
}
