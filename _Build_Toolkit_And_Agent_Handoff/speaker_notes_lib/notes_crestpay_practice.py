"""Detailed Instructor Coaching Scripts for CrestPay 01-07 Practice Notebooks."""

NOTES_CRESTPAY_PRACTICE = {
    '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/01_Practice_CrestPay_Horizon_Blueprint.ipynb': [
        {
            'is_practice': True,
            'target_md_idx': 1,
            'code_idx': 2,
            'title': 'CrestPay Sandbox Initialization (B2B Merchant Acquiring Schema)',
            'timing': 'Lab Setup / Min 0–2',
            'spoken': (
                'Welcome to our first CrestPay and Horizon Commerce transfer lab, where we port the CRISP-DM discipline from our NovaPay and Apex National Bank issuing curriculum into B2B merchant acquiring and SMB working-capital lending. Instead of scoring consumer credit cards, we now underwrite 1,000 Horizon marketplace sellers, analyze 6,000 Q1 settlement orders, and track 24 months of platform Gross Merchandise Volume under a 2.10% blended take rate and an $8,000 default versus $240 decline trade-off.\n\n'
                "When you run this Setup cell, `load_crestpay_horizon_data(seed=42)` uses NumPy's deterministic PCG64 generator to build four relational DataFrames directly in memory alongside our shared Indigo, Amber, Emerald, and Crimson chart palette. Think of these four tables as exact B2B counterparts to our earlier bank warehouse: `merchants_df` mirrors `cardholders_df`, `kyb_snapshot_df` mirrors `bureau_snapshot_df`, `orders_df` mirrors `transactions_df`, and `monthly_gmv_df` mirrors `monthly_portfolio_df`.\n\n"
                'Always execute this initialization cell first before touching any Task cell below—skipping Setup causes immediate `NameError` failures, and changing `seed=42` shifts every merchant dollar figure and default rate away from our room benchmarks. Keep these raw source tables untouched in place as you build derived summaries.\n\n'
                "Verify your console prints exact dimensions: `merchants=(1000, 16)`, `kyb=(1000, 6)`, `orders=(6000, 7)`, and `monthly=(24, 5)`. With all four synchronized B2B tables loaded in memory, we are ready to establish CrestPay's target leakage firewall and C-suite economic baselines."
            ),
            'statements': [
                ('load_crestpay_horizon_data(seed=42)', 'Constructs 4 relational tables: merchants_df (1000x16), kyb_snapshot_df (1000x6), orders_df (6000x7), monthly_gmv_df (24x5).', 'Notice 4 parallel entity equivalents to NovaPay: merchants~cardholders, KYB~bureau, orders~transactions, monthly_gmv~monthly_portfolio.'),
            ],
            'output_interp': 'Target output: merchants=(1000, 16), kyb=(1000, 6), orders=(6000, 7), monthly=(24, 5).',
            'diagram_interp': None,
            'room_check': "Ask: 'Looking at merchants_df, which 4 columns CANNOT be fed into predictive models as X features?' -> merchant_id (identifier), next_quarter_gmv & LoanStatus (future targets), true_segment (hidden cluster key).",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 3,
            'code_idx': 4,
            'title': 'Coaching Hint — Task 1: Schema Shapes & Leakage-Safe Input Filter',
            'timing': 'Lab Task 1 / Min 2–7',
            'spoken': (
                "Here is what our first CrestPay task builds: a formal schema audit and target leakage firewall across Horizon Commerce's four tables. Just as we quarantined `card_id`, `next_quarter_spend`, `GoodBad`, and `true_persona` in Module 1 at NovaPay and Apex National Bank, we must wall off identifier and post-cutoff columns before any model touches `merchants_df`.\n\n"
                "Inside your Task 1 `# TODO` block, start by looping across name-and-DataFrame pairs for `merchants_df`, `kyb_snapshot_df`, `orders_df`, and `monthly_gmv_df`, printing each table's `.shape` tuple alongside `list(tbl.columns)` so every field spelling is visible on screen. Next, examine the `forbidden_cols` Python set already declared in the starter cell—holding `merchant_id`, `next_quarter_gmv`, `LoanStatus`, and `true_segment`—and construct `safe_feature_cols` using a list comprehension over `merchants_df.columns` keeping only columns absent from `forbidden_cols`.\n\n"
                'Watch carefully for three subtle traps before hitting Run. First, Python string checks are strictly case-sensitive: `LoanStatus` uses PascalCase while `next_quarter_gmv` and `true_segment` use snake_case—one casing typo lets a protected column slip through and trips the assertion. Second, never leave `true_segment` in your predictors; although unsupervised clustering uses zero labels, `true_segment` stores hidden ground truth reserved strictly for Module 7 post-hoc audits. Third, keep `total_orders_qtr` inside the safe list because it measures trailing Q1 activity known prior to Q2 cutoff.\n\n'
                "As your code runs, verify that all four table shapes print cleanly—`(1000, 16)`, `(1000, 6)`, `(6000, 7)`, and `(24, 5)`—and that `assert len(safe_feature_cols) == 12` passes silently. Locking those exact 12 pre-decision predictors protects CrestPay's CFO revenue forecasts and CRO underwriting models from fatal look-ahead leakage."
            ),
            'statements': [
                ('set exclusion + list comprehension', 'Exclude identifier, both future supervised targets, and hidden unsupervised cluster truth.', 'Sanity target: exact length 12 safe columns.'),
                ('sorted / list(tbl.columns)', 'Print table shapes and exact field inventory cleanly for schema governance documentation.', 'Catches subtle misspellings like risk_rating vs. RiskRating early.'),
            ],
            'output_interp': 'Expect 4 table shape printouts + exact 12 safe predictor names passed assertion.',
            'diagram_interp': None,
            'room_check': "Hint if assert fails with 13 or 15 cols: check exact casing on 'LoanStatus' and remember to exclude 'true_segment'.",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 5,
            'code_idx': 6,
            'title': 'Coaching Hint — Task 2: 33.3x Unit Economics & Tier Concentration Table',
            'timing': 'Lab Task 2 / Min 7–15',
            'spoken': (
                "In Task 2, we translate CrestPay's B2B lending economics into hard dollar break-even math and map default concentration across Horizon Commerce's four seller tiers. At NovaPay and Apex Bank, a $5,000 charge-off against a $150 decline cost created a 33.3x asymmetry requiring $270,270 in card spend at 1.85% interchange to recover; here we evaluate that exact economic tension on SMB merchants yielding a 2.10% blended take rate.\n\n"
                "Using the three starter constants (`TAKE_RATE`, `COST_FP`, `COST_FN`), compute `breakeven_gmv` by dividing `COST_FP` by `TAKE_RATE`, and derive `asymmetry_ratio` by dividing `COST_FP` by `COST_FN`. Next, construct `tier_summary` by grouping `merchants_df` on `'seller_tier'` with `.agg()` to compute merchant counts, summed `prev_quarter_gmv`, and the mean of `LoanStatus`. Chain `.reindex()` with an ordered tier list running from `Horizon Starter` through `Horizon Enterprise`, then compute percentage GMV share and default percentage.\n\n"
                'Watch closely for two classic pitfalls before executing. First, `LoanStatus` encodes `1` for Healthy accounts and `0` for Defaulted accounts—so taking `LoanStatus.mean() * 100` reports survival rate rather than default rate! You must invert it as `1 - LoanStatus.mean()` before multiplying by 100, otherwise Enterprise looks like 98.65% default instead of 1.35%. Second, `.groupby()` sorts tier strings alphabetically (`Enterprise`, `Growth`, `Pro`, `Starter`) unless you enforce business progression with `.reindex(tier_order)`.\n\n'
                "When your code runs cleanly, look for Break-Even GMV equal to **`$380,952.38`** (roughly `36.2` average merchants erased per missed default!) and Cost Asymmetry at **`33.3x`**. Across ordered tiers, `Horizon Starter` (`309` sellers, `18.03%` GMV share) posts a **`49.19%` default rate**, `Growth` runs `30.19%`, `Pro` drops to `15.38%`, and `Enterprise` (`28.34%` GMV share) defaults at just **`1.35%`**—highlighting CrestPay's urgent underwriting hotspot."
            ),
            'statements': [
                ('COST_FP / TAKE_RATE & COST_FP / COST_FN', 'Quantifies how many dollars of healthy merchant GMV one missed default erases.', 'Expect Break-Even ~$381K (~36 average merchants!) and 33.3x asymmetry.'),
                ("groupby('seller_tier').agg(...).reindex(tier_order)", 'Summarizes Merchant counts, Total GMV sum, GMV Share %, and Default Rate % across all 4 tiers.', 'Horizon Starter should show high default concentration (~49%), whereas Horizon Enterprise holds ~28% GMV share at ~1.4% default!'),
            ],
            'output_interp': 'Expect Break-Even GMV = $380,952.38, Asymmetry = 33.3x, and 4 ordered Horizon tiers.',
            'diagram_interp': None,
            'room_check': 'Trap rescue: if Default_Rate_Pct prints ~50% for Enterprise and ~98% for Starter, they forgot `1 - LoanStatus.mean()` (LoanStatus=1 means Healthy, NOT Default!).',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 7,
            'code_idx': 8,
            'title': 'Coaching Hint — Task 3: np.polyfit Trend & Dual-Axis Executive Chart',
            'timing': 'Lab Task 3 / Min 15–24',
            'spoken': (
                "Task 3 pairs CrestPay's 24-month platform GMV trajectory with its underlying portfolio default curve in a dual-axis executive figure, transferring our Module 1 visualization pattern from NovaPay and Apex National Bank. Executive committees frequently celebrate top-line GMV expansion without spotting credit deterioration trending alongside growth.\n\n"
                "Begin by computing `growth_pct` on `monthly_gmv_df['total_platform_gmv']` comparing month index `-1` against month index `0`, and scale the monthly series by `1e6` for clean dollar-million labels. To extract the linear trend, generate an integer sequence via `np.arange(len(monthly_gmv_df))` and pass it alongside your GMV array into `np.polyfit(..., deg=1)` to unpack `(slope, intercept)`. Then initialize a `1 × 2` Matplotlib figure with `plt.subplots()`, plot GMV and the dashed OLS trend on `axes[0]`, add a secondary vertical axis via `axes[0].twinx()` for `default_rate_pct`, and draw the ordered tier default bars on `axes[1]`.\n\n"
                "Watch out for three common traps here. First, never feed string month labels like `'2025-01'` directly into `np.polyfit()`; polynomial regression requires numeric coordinates (`np.arange(24)`), reserving strings strictly for `.set_xticklabels()`. Second, keep scaling consistent when printing `Slope`: if `np.polyfit` ran on raw dollars, divide `slope` by `1e6`, whereas if you fitted on pre-divided millions, dividing again shrinks the number by a million. Third, omitting `.twinx()` crushes a `2%–4%` default line flat onto the bottom of a `$5M` axis.\n\n"
                'Verify your console outputs **`+34.64%` 24-month GMV growth** and a linear slope of **`+$0.0566M` (`$56.6K`) per month**. Visually, look for the Indigo GMV curve rising from roughly `$3.9M` toward `$5.4M` while dotted Crimson defaults edge upward from `2.5%` toward `3.4%` next to the sharp tier default drop from `49.2%` Starter to `1.4%` Enterprise—proving growth demands automated risk gating.'
            ),
            'statements': [
                ('np.polyfit(np.arange(len(...)), series, deg=1)', 'Fits linear OLS trend slope & intercept returning (slope, intercept).', 'Expect ~+34.6% 24-month growth (~+$0.057M/mo linear trend).'),
                ('axes[0].twinx()', 'Creates an independent right Y-axis sharing the 24-month horizontal time axis.', 'Separates $M GMV growth cleanly from % default trend.'),
            ],
            'output_interp': 'Expect GMV Growth ~+34.64%, Slope ~+$0.0566M/mo, plus 2-panel Chart (Trendline + Tier Default Bars).',
            'diagram_interp': None,
            'room_check': 'Bug rescue: if TypeError complains inside np.polyfit about strings/dates, replace month strings with `np.arange(24)` integer index.',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 9,
            'code_idx': 10,
            'title': 'Coaching Hint — Task 4: Order Aggregation & CRISP-DM Task Litmus Test',
            'timing': 'Lab Task 4 / Min 24–30',
            'spoken': (
                'Our final Module 1 task shifts down to order-level granularity across `6,000` Q1 purchases in `orders_df` and locks in the four-way CRISP-DM problem-framing test. Just as NovaPay and Apex Bank audited Groceries leadership and 14.22% cross-border swipes before distinguishing regression, classification, and clustering questions, CrestPay aligns vertical revenue mix with exact mathematical task definitions.\n\n'
                "Calculate `intl_share_pct` directly from the `0/1` flag `orders_df['is_intl_buyer']` using `.mean() * 100`. Next, build `cat_rank` by grouping `orders_df` on `'category'` with `as_index=False`, passing named aggregations into `.agg()` for order count, summed `order_amount`, and mean ticket size, then chaining `.sort_values(..., ascending=False)` on total GMV. Complete the task by filling all four keys of `task_map` using the exact taxonomy labels specified in the Markdown instructions above.\n\n"
                'Stay alert for two subtle mistakes before running. First, calling `.sort_values()` without `ascending=False` places the smallest vertical in row zero, and sorting by order count rather than summed `order_amount` hides high-ticket B2B segments. Second, separate `Q2_Next_Qtr_GMV` cleanly from `Q3_Loan_Default` inside `task_map`: both use labeled historical outcomes, yet Q2 forecasts continuous dollars (`Supervised Regression`) while Q3 predicts discrete `0/1` credit survival (`Supervised Classification`), and Q4 segments sellers with zero target labels (`Unsupervised Clustering`).\n\n'
                'As your code finishes, look for **`21.03%` cross-border order share**, **`Electronics`** ranking first at `1,490` orders and `$611,796.05` GMV, and **`B2B Supplies`** capturing second place in total GMV (`$303,386.93`) on just `585` orders thanks to a category-leading **`$518.61`** average order ticket. Proper task classification ensures CrestPay matches every C-suite question to the right loss function.'
            ),
            'statements': [
                ("orders_df.groupby('category', as_index=False).agg(...).sort_values(..., ascending=False)", 'Ranks marketplace GMV, order counts, and ticket size across 6 retail verticals.', 'Expect Electronics #1 (~$612K GMV) and ~21% international buyer share.'),
                ('task_map dictionary mapping 4 business questions', 'Distinguishes Descriptive vs. Supervised Regression vs. Classification vs. Unsupervised Clustering.', 'Exact 4 answers: Descriptive, Supervised Regression, Supervised Classification, Unsupervised Clustering.'),
            ],
            'output_interp': 'Expect ~21.03% cross-border share, Electronics top GMV category, and verified 4-key task_map.',
            'diagram_interp': None,
            'room_check': "Ask: 'Why is Q2 (next_quarter_gmv) Regression while Q3 (LoanStatus) is Classification?' -> Continuous dollar prediction vs. binary 0/1 outcome.",
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/02_Practice_Python_NumPy_Pandas_Viz.ipynb': [
        {
            'is_practice': True,
            'target_md_idx': 1,
            'code_idx': 2,
            'title': 'CrestPay Engineering Sandbox Setup',
            'timing': 'Lab Setup / Min 0–2',
            'spoken': (
                'Welcome to Module 2 Practice on CrestPay and Horizon Commerce, where we transfer Python control flow, NumPy array mechanics, Pandas relational merges, and Seaborn visual grammar into B2B acquiring engineering. Just as our NovaPay and Apex National Bank lab caught silent join drops and bureau missingness before running statistics, here we inspect those exact structural hazards across `1,000` SMB merchants and `6,000` Q1 marketplace orders.\n\n'
                'Run this Setup cell once to invoke `load_crestpay_horizon_data(seed=42)` and initialize `merchants_df`, `kyb_snapshot_df`, `orders_df`, and `monthly_gmv_df` alongside `numpy`, `pandas`, `matplotlib.pyplot`, `seaborn`, and our CrestPay color constants. Keeping `seed=42` locked guarantees every fee readout, quarterly reshape sum, dormant merchant ID, and four-panel diagnostic plot matches identically across every laptop in the room.\n\n'
                'Make sure Setup executes completely before running Task 1, because every `# TODO` cell below pulls from these four in-memory DataFrames. Avoid modifying `merchants_df` or `kyb_snapshot_df` in place during merges or slices so downstream validation tasks always start from clean raw records.\n\n'
                'Check that your console prints exact table shapes: `merchants=(1000, 16)`, `kyb=(1000, 6)`, `orders=(6000, 7)`, and `monthly=(24, 5)`. With deterministic B2B data ready, we can build defensive fee helpers, master NumPy dimensionality, rescue dormant accounts from inner-join loss, and plot a four-panel diagnostic grid.'
            ),
            'statements': [
                ('load_crestpay_horizon_data(seed=42)', 'Reproduces identical merchant/order cohorts across all learner laptops.', 'Baseline verification before coding tasks 1–4.'),
            ],
            'output_interp': 'Target shape printout: merchants=(1000, 16), kyb=(1000, 6), orders=(6000, 7), monthly=(24, 5).',
            'diagram_interp': None,
            'room_check': 'Verify Setup executes green before Task 1.',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 3,
            'code_idx': 4,
            'title': 'Coaching Hint — Task 1: Dict .get() Pricing Function & Threshold Branching',
            'timing': 'Lab Task 1 / Min 2–8',
            'spoken': (
                "Task 1 converts CrestPay's tiered settlement pricing and credit-line utilization bands into reusable, fault-tolerant Python helpers. At NovaPay and Apex National Bank, we wrapped interchange schedules inside `estimate_interchange` to eliminate manual spreadsheet errors; here we implement `estimate_crestpay_fee` and `util_risk_band` for B2B merchant fee modeling and early credit-stress flagging.\n\n"
                'Inside `estimate_crestpay_fee(gmv_usd: float, tier: str, is_intl: bool = False) -> float`, store the four tier base rates (`0.0175` Starter through `0.0240` Enterprise) in a dictionary, retrieve the tier safely via `.get(tier, 0.0185)` fallback, add `0.0090` conditionally when `is_intl` is True, multiply by `gmv_usd`, and return `round(..., 2)`. Next, define `util_risk_band(util_pct: float) -> str` checking `>= 75.0`, `>= 40.0`, and `< 40.0`, then slice `.head(6)` on `merchants_df` and iterate with `enumerate(zip(...), start=1)` to format domestic and international fees.\n\n'
                "Watch closely for two classic Python bugs before testing. First, branch order inside `if/elif/else` is critical: placing `>= 40.0` before `>= 75.0` traps an `85%` maxed-out merchant inside `'Elevated'` and makes `'High Stress'` unreachable dead code—always evaluate the strictest upper bound first! Second, never index the rate dictionary directly with square brackets `rates[tier]`, because any unseen partner tier crashes batch scoring with a `KeyError` instead of falling back cleanly via `.get()`.\n\n"
                "Verify your sample call for `$10,000` `'Horizon Pro'` international GMV prints **`$305.00`** (`2.15% + 0.90% = 3.05%`), and check your six-merchant loop starts with `CREST-10001` (`Horizon Starter`: `$135.60` domestic / `$205.34` international | `High Stress`) and `CREST-10005` (`Horizon Enterprise`: `$475.79` domestic / `$654.21` international | `Healthy`). Defensive helpers keep CrestPay billing pipelines immune to unexpected merchant tier strings."
            ),
            'statements': [
                ('rates.get(tier, fallback) + (0.0090 if is_intl else 0.0)', 'Maps Horizon tiers (1.75% to 2.40%) safely plus optional +90 bps cross-border uplift, rounded to 2 decimals.', 'Sample sanity check: $10,000 Pro Intl (2.15% + 0.90% = 3.05%) yields $305.00.'),
                ('zip() + enumerate(..., start=1)', 'Iterates aligned merchant slices cleanly without error-prone manual index offsets.', 'Tests logic cleanly across first 6 rows.'),
            ],
            'output_interp': 'Expect Sample Pro Intl Fee = $305.00 and 6 formatted merchant lines with DomFee, IntlFee, and Risk Band.',
            'diagram_interp': None,
            'room_check': "Bug rescue: if every merchant >= 40% prints 'Elevated' instead of 'High Stress', reverse the `if/elif` branch order!",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 5,
            'code_idx': 6,
            'title': 'Coaching Hint — Task 2: NumPy Attributes vs. Methods, Axis Sum & Resize vs. Reshape',
            'timing': 'Lab Task 2 / Min 8–15',
            'spoken': (
                "Task 2 sharpens core NumPy array skills on CrestPay's 2025 monthly GMV series, echoing our NovaPay and Apex Bank inspection of array properties, callable-versus-attribute errors, and safe reshaping. Since Pandas columns rest directly on NumPy buffers, understanding axis orientation and `.reshape()` versus `np.resize()` protects quarterly revenue aggregations from silent truncation bugs.\n\n"
                'Working from the pre-sliced `gmv_2025` array, inspect its `.shape`, `.ndim`, `.dtype`, and `.size` attributes without parentheses alongside `np.size(gmv_2025)`. Then deliberately invoke `gmv_2025.size()` inside a `try / except TypeError` block so you observe the exact runtime exception firsthand. Afterward, reshape `gmv_2025` into `(4, 3)` and chain `.sum(axis=1)` to compute quarterly GMV totals, verify `gmv_2025.shape` remains `(12,)`, and compare non-mutating `.reshape()` against cyclic `np.resize(np.array([10, 20, 30]), (2, 3))`.\n\n'
                'Guard against two common array mistakes here. First, collapsing `.sum()` along `axis=0` instead of `axis=1` adds down the four quarters to produce three cross-quarter month columns instead of four quarterly totals—remember `axis=1` sums horizontally across the three months of each row! Second, appreciate why `.reshape()` beats `np.resize()` on financial data: `.reshape(4, 3)` raises an immediate `ValueError` if an array accidentally contains 13 months, whereas `np.resize()` silently drops or repeats elements without warning.\n\n'
                "Expect attributes `(12,)`, `ndim=1`, `float64`, `size=12`, a caught `TypeError: 'int' object is not callable`, and 2025 quarterly sums equal to **`[$12.465M, $12.081M, $12.135M, $13.911M]`**—clearly spotlighting Horizon Commerce's Q4 holiday commerce spike—while `gmv_2025.shape` stays `(12,)` and `np.resize` tiles `[[10, 20, 30], [10, 20, 30]]`."
            ),
            'statements': [
                ('arr.shape / ndim / dtype / size (NO parentheses!)', 'Inspects structural NumPy metadata properties rather than calling functions.', "Calling .size() raises TypeError: 'int' object is not callable."),
                ('.reshape(4, 3).sum(axis=1) vs. np.resize()', 'Reshapes 12 months non-destructively into (4, 3) summing across columns (axis=1) vs. cyclic tiling with np.resize.', 'Confirm original gmv_2025 stays shape (12,) untouched.'),
            ],
            'output_interp': 'Expect Quarterly sums (~$12.47M, $12.08M, $12.14M, $13.91M) and preserved (12,) source vector.',
            'diagram_interp': None,
            'room_check': 'Hint: if `sum()` gives a single scalar or 3 values instead of 4 quarterly numbers, switch `axis=0` to `axis=1`!',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 7,
            'code_idx': 8,
            'title': 'Coaching Hint — Task 3: Set Difference Dormant Detection & Inner vs. Left Merge',
            'timing': 'Lab Task 3 / Min 15–22',
            'spoken': (
                "Task 3 exposes CrestPay's version of NovaPay's signature relational data trap: silent row loss during inner joins alongside hidden bureau nulls. Just as four dormant Apex cardholders made zero Q1 swipes, four active Horizon Commerce merchants processed zero Q1 orders while nine KYB snapshots returned missing utilization readings.\n\n"
                "Start by grouping `orders_df` on `'merchant_id'` (`as_index=False`) with `.agg()` to compute each seller's order count and summed `order_amount`. Run `pd.merge()` twice on `'merchant_id'` joining `merchants_df` with that order summary: first with `how='inner'` and second with `how='left'` chained to `.fillna()` to zero-fill unmatched counts and GMV. Next, use Python `set` subtraction between `merchants_df['merchant_id']` and `orders_df['merchant_id']` wrapped in `sorted()` to pinpoint the missing IDs, audit `kyb_snapshot_df.isnull().sum()`, and count compound stressed accounts (`> 65` utilization and `>= 2` missed settlements).\n\n"
                "Watch closely for three traps before running. First, leaving `how='left'` without `.fillna(0)` creates four `NaN` rows that break downstream ratio arithmetic in Module 4! Second, when writing the compound `.loc[...]` mask combining `>` and `>=` with `&`, you MUST wrap *each* comparison inside parentheses—omitting parentheses raises a `ValueError` or `TypeError` because Python binds `&` tighter than comparison operators. Third, inspect column-wise `.isnull().sum()` alongside `.sum().sum()` to prove which exact column holds all nulls.\n\n"
                "Check your output for Inner Join **`996`** rows versus Left Join **`1,000`** rows, isolating exact dormant sellers **`['CREST-10142', 'CREST-10389', 'CREST-10615', 'CREST-10894']`**, **`9`** KYB nulls exclusively in `credit_line_util_pct`, and **`104`** high-stress merchants—keeping every dormant and distressed seller visible to Growth and Risk teams."
            ),
            'statements': [
                ("pd.merge(..., how='inner') vs. how='left'.fillna(...)", 'Contrasts silent row loss (996) against complete portfolio preservation (1,000) with zero-order fills.', 'Identifies 4 dormant merchant IDs cleanly.'),
                ('compound mask (&) with parentheses + kyb_snapshot_df.isnull().sum().sum()', 'Combines `>65` util and `>=2` missed settlements safely with parens, plus audits exact 9 KYB nulls.', 'Missing parens around `&` raises ValueError: ambiguous truth value!'),
            ],
            'output_interp': 'Expect 4 dormant CREST IDs (Inner=996 vs Left=1,000), 9 KYB nulls, and 104 high-stress compound rows.',
            'diagram_interp': None,
            'room_check': 'Bug rescue: forgetting parentheses around `(cond1) & (cond2)` crashes with TypeError/ValueError because `&` binds tighter than `>` in Python!',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 9,
            'code_idx': 10,
            'title': 'Coaching Hint — Task 4: Selecting Right Plot Types in a 2x2 Diagnostic Grid',
            'timing': 'Lab Task 4 / Min 22–30',
            'spoken': (
                "Our closing Module 2 task assembles a four-panel Seaborn diagnostic grid across CrestPay's merchant book, applying the same chart-grammar principles we practiced on NovaPay and Apex National Bank: matching visual geometry directly to numeric-versus-categorical data relationships before tuning labels.\n\n"
                "Instantiate `fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.0))` and assign each Seaborn chart via `ax=axes[r, c]`. On `[0, 0]`, plot `sns.scatterplot` of `annual_revenue_k` versus `prev_quarter_gmv` colored by `hue='seller_tier'` using ONLY core merchants below `$35,000` (`core_m`). On `[0, 1]`, pass the full unfiltered `merchants_df` into `sns.boxplot` by ordered `seller_tier` (`order=tier_order`). On `[1, 0]`, plot `sns.barplot` with `errorbar=None` across tiers, and on `[1, 1]`, plot `sns.histplot(..., kde=True)` on `credit_line_util_pct` split by `hue='LoanStatus'`.\n\n"
                "Three practical pitfalls frequently appear here. First, never filter `< 35000` globally on `merchants_df`: Panel 1 needs the core filter so 10 flash-sale outliers don't crush 990 merchants into the bottom edge, whereas Panel 2 needs unfiltered `merchants_df` specifically so boxplot fliers expose those 10 spikes! Second, pass `errorbar=None` (modern Seaborn replacement for deprecated `ci=None`) on the barplot, and rotate x-axis tick labels (`tick_params(axis='x', rotation=15)`) on panels `[0, 1]` and `[1, 0]` so tier titles do not overlap. Third, flip `render_grid = True` and call `plt.tight_layout()`.\n\n"
                'Inspect all four completed subplots: linear Revenue-to-GMV bands across `$3K–$23K` core merchants, 10 crimson boxplot outliers spanning `$44K–$64K`, tier average GMV peaking near `$20.2K` in `Horizon Enterprise`, and dramatic separation on the utilization KDE where Defaults (`0`) surge across `75%–95%` utilization while Healthy merchants (`1`) concentrate below `45%`.'
            ),
            'statements': [
                ('fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.0))', 'Instantiates a 2-row x 2-column Matplotlib grid passing `ax=axes[r, c]` cleanly into each Seaborn call.', "Remember to filter core `< 35000` ONLY on Scatter so extreme spikes don't crush normal merchants, while plotting full `merchants_df` on Boxplot so outliers show!"),
            ],
            'output_interp': "Expect crisp 4-panel chart without overlapping x-tick labels (`tick_params(axis='x', rotation=15)`).",
            'diagram_interp': None,
            'room_check': 'Bug rescue: Matplotlib TypeError or overlapping ticks? Check `ax=axes[r, c]` indexing (0-based tuples!) and add `plt.tight_layout()`.',
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/03_Practice_Descriptive_Stats_Portfolio.ipynb': [
        {
            'is_practice': True,
            'target_md_idx': 1,
            'code_idx': 2,
            'title': 'CrestPay Descriptive Statistics Sandbox',
            'timing': 'Lab Setup / Min 0–2',
            'spoken': (
                'Welcome to Module 3 Practice on CrestPay and Horizon Commerce, where we dissect statistical location, spread, tail kurtosis, and Pearson versus Spearman correlation stability across our B2B seller portfolio. Just as Module 3 at NovaPay and Apex National Bank proved how 10 extreme spend outliers above `$18K` inflated Mean and damaged linear correlation, here we quantify how 10 merchant flash-sale GMV spikes distort CrestPay metrics.\n\n'
                'Execute this Setup cell once to run `load_crestpay_horizon_data(seed=42)`, import `scipy.stats`, and materialize `merchants_df`, `kyb_snapshot_df`, `orders_df`, and `monthly_gmv_df` deterministically in memory. Across Tasks 1 through 4, we audit both merchant-level distributions (`merchants_df`) and transaction-level order tickets (`orders_df`) to diagnose right-tail asymmetry before any Winsorization or imputation occurs.\n\n'
                'Do not clip or filter out the 10 high-GMV anomalies permanently inside Setup—Module 3 measures raw statistical fragility first, saving P99 Winsorization for Module 4. Verify this Setup cell finishes with a green checkmark and keeps `seed=42` fixed so your means, standard deviations, and correlation coefficients match room targets to four decimals.\n\n'
                "Confirm your console reports `merchants=(1000, 16)`, `kyb=(1000, 6)`, `orders=(6000, 7)`, and `monthly=(24, 5)`. With identical ground truth initialized, let's measure exactly how 1% extreme merchant activity warps naive executive averages and linear correlations."
            ),
            'statements': [
                ('load_crestpay_horizon_data(seed=42)', 'Produces deterministic CrestPay DataFrames ready for statistical summary.', 'Ensures every student converges on exact dollar means and correlation coefficients.'),
            ],
            'output_interp': 'Target output: merchants=(1000, 16), orders=(6000, 7).',
            'diagram_interp': None,
            'room_check': 'Ensure Setup finishes before running Task 1.',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 3,
            'code_idx': 4,
            'title': 'Coaching Hint — Task 1: Quantifying Mean vs. Median Outlier Distortion & .mode()',
            'timing': 'Lab Task 1 / Min 2–8',
            'spoken': (
                "Task 1 measures Mean-versus-Median divergence on `prev_quarter_gmv` to expose how 10 flash-sale outliers pull CrestPay's average merchant volume artificially upward. At NovaPay and Apex Bank, right-tail skew drove Mean `+$887.34` (`~30%`) above Median; here we run that same full-versus-core sensitivity test on Horizon Commerce sellers and extract categorical and discrete modes.\n\n"
                "Assign `s_all` to `merchants_df['prev_quarter_gmv']` and derive `s_core` using boolean indexing `< 35000` to separate the `990` typical sellers from the `10` extreme `$44K–$64K` spikes. Compute `.mean()`, `.median()`, dollar gap, and percentage gap on both slices so you can compare how sharply Mean moves versus Median. Finish by extracting the modal `seller_tier` and modal `missed_settlements_12m` cleanly using `.mode().iloc[0]`.\n\n"
                'Watch for two subtle pitfalls before running. First, Pandas `.mode()` always returns a `Series` rather than a scalar value in case multiple modes tie! Leaving off `.iloc[0]` prints an ugly Series index header instead of a clean string or integer inside formatted output. Second, notice why Core Median (`$8,616.50`) still sits noticeably below Core Mean (`$10,087.56`) even with all 10 flash spikes removed: legitimate `Horizon Enterprise` merchants form a second upper-volume cluster around `$17.5K–$23K` that pulls the core arithmetic average rightward.\n\n'
                'Look for Full Portfolio (`n=1,000`) to print Mean **`$10,525.87`** versus Median **`$8,698.88`**—a **`+$1,826.99` (`+21.0%`)** divergence—whereas Core (`n=990`) pulls Mean down `$438.31` to **`$10,087.56`** while nudging Median just `$82.38` to **`$8,616.50`**. Your modes should print `Horizon Growth` and `0` missed settlements, proving why Risk and Treasury teams must pair Median alongside Mean.'
            ),
            'statements': [
                ('s_all[s_all < 35000] + .mean() / .median()', 'Isolates core merchants from the 10 flash GMV anomalies (> $40K) to quantify average vs. median resilience.', 'Expect Full Mean ~$10,526 vs Median ~$8,699 (+$1,827 gap!).'),
                ('.mode().iloc[0]', 'Returns modal `seller_tier` (Horizon Growth) and modal `missed_settlements_12m` (0).', 'Avoid omitting `.iloc[0]` which prints a Pandas Series header.'),
            ],
            'output_interp': 'Expect Full ($10,525.87 mean / $8,698.88 median) vs. Core ($10,087.56 mean / $8,616.50 median).',
            'diagram_interp': None,
            'room_check': 'Trap check: What threshold cleanly strips the 10 CrestPay GMV flash spikes? `prev_quarter_gmv < 35000`!',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 5,
            'code_idx': 6,
            'title': 'Coaching Hint — Task 2: IQR, CV%, Pandas vs. NumPy ddof & Fisher Kurtosis',
            'timing': 'Lab Task 2 / Min 8–16',
            'spoken': (
                'Task 2 audits dispersion metrics, reconciles the Pandas-versus-NumPy standard deviation discrepancy (`ddof=1`), and diagnoses skewness and excess kurtosis across four CrestPay variables. Just as our NovaPay and Apex Bank dispersion matrix exposed extreme heavy tails on trailing spend and transaction amounts, here we evaluate whether merchant variability reflects uniform spread or rare tail spikes.\n\n'
                "Working on `util = merchants_df['credit_line_util_pct']`, compute Range (`max - min`), Interquartile Range (`.quantile(0.75) - .quantile(0.25)`), and Coefficient of Variation `(std / mean) * 100`. Next, print Pandas `util.std()`, default NumPy `np.std(util.to_numpy())`, and corrected `np.std(util.to_numpy(), ddof=1)` side by side to prove exact parity. Finally, build a four-row shape table calling `.skew()` and `.kurtosis()` on `owner_age`, `credit_line_util_pct`, `prev_quarter_gmv`, and `orders_df['order_amount']`.\n\n"
                "Keep two statistical nuances top of mind before hitting Run. First, Pandas `.std()` applies Bessel's sample correction (`ddof=1`, dividing by `N - 1`), whereas `np.std()` defaults to population (`ddof=0`, dividing by `N`)—passing `ddof=1` into `np.std()` aligns them identically! Second, Pandas `.kurtosis()` returns *Fisher excess kurtosis* centered at `0.0` for a Normal bell curve (already subtracting `3.0`), so negative numbers simply indicate flatter platykurtic tails rather than a bug.\n\n"
                'Expect `Util Range = 91.99%`, `IQR = 50.89%`, `CV = 65.91%`, and exact `ddof=1` parity at **`26.7072`** (versus `26.6938` with `ddof=0`). On your four-row table, `owner_age` sits near symmetry (`skew=0.102, kurt=-0.381`), `credit_line_util_pct` shows negative excess kurtosis (`-1.033`), `order_amount` spikes (`skew=2.347, kurt=7.714`), and `prev_quarter_gmv` erupts to **`skew = 2.947` and `kurtosis = 15.040`**—confirming why Module 4 must Winsorize Q1 GMV.'
            ),
            'statements': [
                ('quantile(0.75) - quantile(0.25) & (std / mean) * 100', 'Computes IQR (~50.89%) and Coefficient of Variation (~65.91%) on credit_line_util_pct.', 'Reinforces scale-free dispersion measurement.'),
                ('.skew() & .kurtosis() across 4 variables', 'Diagnoses symmetry (owner_age ~0.10) vs. heavy right tails (prev_quarter_gmv skew ~2.95, excess kurtosis ~15.04).', 'Note Pandas kurtosis is already Fisher excess kurtosis (Normal = 0).'),
            ],
            'output_interp': 'Expect Util IQR=50.89%, CV=65.91%, ddof=1 mismatch fixed at 26.7072, and 4-row skewness/kurtosis table.',
            'diagram_interp': None,
            'room_check': "Quiz: 'Which CrestPay variable exhibits negative excess kurtosis (-1.033, platykurtic / flatter peak than Normal)?' -> `credit_line_util_pct`!",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 7,
            'code_idx': 8,
            'title': 'Coaching Hint — Task 3: Pearson Collapse (0.8757 -> 0.9937) vs. Spearman Stability',
            'timing': 'Lab Task 3 / Min 16–23',
            'spoken': (
                "Task 3 stages our clearest proof of why leverage outliers shatter Pearson covariance while rank-based Spearman correlation stays rock steady. At NovaPay and Apex Bank, 10 spend spikes depressed linear correlation between prior and next-quarter spend; here we quantify that exact collapse between `prev_quarter_gmv` and `next_quarter_gmv` across Horizon Commerce's 1,000 merchants.\n\n"
                "Filter `core_sub` using `prev_quarter_gmv < 35000` (`n=990`), then call `.corr(method='pearson')` and `.corr(method='spearman')` between `prev_quarter_gmv` and `next_quarter_gmv` on both full `merchants_df` and `core_sub`. Next, create a `1 × 2` figure: on the left panel, draw `sns.histplot` of full `prev_quarter_gmv` using explicit `np.arange(0, 72000, 3000)` bins plus dashed Mean and solid Median `axvline` lines; on the right panel, scatter `core_sub` Q1 versus Q2 GMV.\n\n"
                'Watch out for two common mistakes in this cell. First, if you accidentally pass full `merchants_df` instead of `core_sub` into the right-hand scatter plot, those 10 anomalous `$44K–$64K` spikes stretch the horizontal axis and crush normal merchants into the lower-left corner. Second, specify explicit `$3,000` step bin edges via `np.arange(0, 72000, 3000)` on the histogram so the bimodal separation between the `$3K–$12K` SME cluster and `$17.5K–$23K` Enterprise cluster renders sharply.\n\n'
                'Verify these striking numbers in your printout: across all `1,000` merchants, Pearson collapses to **`r = 0.8757`** while Spearman holds at **`rho = 0.9725`**. Removing just the 10 flash-sale spikes boosts Pearson **`+0.1180`** up to **`r = 0.9937`**, whereas Spearman shifts by just `-0.0002` (`0.9723`)—proving extraordinary Q1-to-Q2 revenue persistence once top-1% flash noise is tamed.'
            ),
            'statements': [
                (".corr(method='pearson') vs. .corr(method='spearman') on Full vs Core", 'Quantifies dramatic Pearson r fragility under leverage spikes vs. monotonic rank invariance.', 'Then overlay dashed Mean & solid Median vlines atop GMV histplot + core Q1/Q2 scatter.'),
            ],
            'output_interp': 'Expect Full r=0.8757 / rho=0.9725 vs. Core r=0.9937 / rho=0.9723 (+0.1180 Pearson rescue).',
            'diagram_interp': None,
            'room_check': 'Bug rescue: if scatter still looks crushed into the bottom-left corner, make sure Panel 2 uses `core_sub` (`< 35000`), NOT full `merchants_df`!',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 9,
            'code_idx': 10,
            'title': 'Coaching Hint — Task 4: Domain-Safe Correlation Matrix, Mask & LoanStatus Drivers',
            'timing': 'Lab Task 4 / Min 23–30',
            'spoken': (
                "Our Module 3 finale builds an audit-checked lower-triangle correlation heatmap across CrestPay's 10 numeric variables and extracts the strongest positive and negative drivers of merchant health (`LoanStatus`). At NovaPay and Apex National Bank, this heatmap simultaneously flagged `credit_utilization_pct` (`r = -0.559`) driving defaults and `r = +0.999` collinearity previewing Module 5 VIF trouble; let's uncover CrestPay's counterparts.\n\n"
                "Compute `corr_mat` via `.corr(method='pearson')` on `merchants_df[corr_cols]` and run a strict `assert` ensuring every entry lies inside `[-1.0, +1.0]` within `1e-12` floating tolerance. Isolate the `LoanStatus` column, apply `.drop('LoanStatus')` to strip target self-correlation, and print `.idxmax()` / `.max()` and `.idxmin()` / `.min()`. Then construct an upper-triangle boolean mask with `np.triu(..., k=1)` over a ones matrix matching `corr_mat`, and render `sns.heatmap()` passing `mask=mask`, `annot=True`, `fmt='.2f'`, `cmap='RdBu_r'`, `vmin=-1`, `vmax=1`, and `center=0`.\n\n"
                "Catch three subtle bugs before executing. First, forgetting `.drop('LoanStatus')` causes `.idxmax()` to falsely report `'LoanStatus (+1.0000)'` as its own top driver! Second, inside `np.triu(..., k=1)`, using `k=0` erases the `1.00` main diagonal along with the upper triangle, whereas `k=1` preserves the diagonal cleanly while hiding duplicate mirror cells above it. Third, omitting `vmin=-1, vmax=1, center=0` shifts neutral white off zero and exaggerates weak noise.\n\n"
                'Confirm your printout identifies **`Strongest Positive Healthy Driver: working_cap_limit (+0.3564)`** and **`Strongest Negative Default Driver: credit_line_util_pct (-0.5507)`** (followed closely by `missed_settlements_12m` near `-0.46`). Also scan your heatmap for glowing crimson **`+0.96`** connecting `annual_revenue_k` and `working_cap_limit`—an early warning light for Module 5 collinearity and CRO credit policy!'
            ),
            'statements': [
                ("drivers = corr_mat['LoanStatus'].drop('LoanStatus')", "Avoids returning 'LoanStatus (+1.00)' as top driver by dropping target self-correlation.", 'Identifies working_cap_limit (+0.356) positive vs credit_line_util_pct (-0.551) risk driver.'),
                ('np.triu(..., k=1) mask inside sns.heatmap(..., vmin=-1, vmax=1, center=0)', 'Masks upper mirror triangle above diagonal cleanly with symmetric Red-White-Blue centering.', 'Look closely for +0.96 collinearity between annual_revenue_k and working_cap_limit!'),
            ],
            'output_interp': 'Expect Strongest Positive = working_cap_limit (+0.3564), Negative = credit_line_util_pct (-0.5507), and clean triangular heatmap.',
            'diagram_interp': None,
            'room_check': "Common slip: forgetting `.drop('LoanStatus')` makes `.idxmax()` return `'LoanStatus'` with value 1.0000!",
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/04_Practice_Diagnostic_EDA_FeatureEng.ipynb': [
        {
            'is_practice': True,
            'target_md_idx': 1,
            'code_idx': 2,
            'title': 'CrestPay EDA & Feature Engineering Setup',
            'timing': 'Lab Setup / Min 0–2',
            'spoken': (
                'Welcome to Module 4 Practice on CrestPay and Horizon Commerce, where we convert our Module 3 diagnostics into a clean, leak-free `1,000 × 17` feature matrix ready for Modules 5 through 7. Just as our NovaPay and Apex National Bank preprocessing lab tackled 9 missing bureau records, 167 false Tukey flags, `CreditHistory` contingency testing, and train-only scaling, here we engineer those exact defenses for B2B merchant lending.\n\n'
                'Execute this Setup cell once to invoke `load_crestpay_horizon_data(seed=42)` and import `chi2_contingency` from `scipy.stats`, `SimpleImputer` from `sklearn.impute`, `train_test_split` from `sklearn.model_selection`, and `StandardScaler` alongside `MinMaxScaler` from `sklearn.preprocessing`. Having every table and Scikit-Learn transformer loaded in memory ensures consistent benchmarks across all four tasks.\n\n'
                'Verify Setup completes cleanly before running Task 1, and notice how `merchants_df` stores uncorrupted ground truth while `kyb_snapshot_df` carries the `9` missing `credit_line_util_pct` values (`0.9%` missingness). Always operate on fresh `.copy()` snapshots when comparing imputation or Winsorization options so raw source columns stay unmutated.\n\n'
                'Confirm your console outputs `merchants=(1000, 16)`, `kyb=(1000, 6)`, `orders=(6000, 7)`, and `monthly=(24, 5)`. With ground truth and imperfect KYB records side by side, we are ready to evaluate missingness strategies, protect VIP tiers from naive outlier clipping, and lock down leak-free scaling.'
            ),
            'statements': [
                ('load_crestpay_horizon_data(seed=42) & sklearn preprocessing', 'Initializes ground-truth merchants alongside flawed kyb_snapshot_df (9 NaNs).', 'Guarantees exact imputation benchmark parity.'),
            ],
            'output_interp': 'Target shape printout: merchants=(1000, 16), kyb=(1000, 6).',
            'diagram_interp': None,
            'room_check': 'Confirm zero import errors before starting Task 1.',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 3,
            'code_idx': 4,
            'title': 'Coaching Hint — Task 1: Missing KYB Strategy Benchmark & SimpleImputer(add_indicator=True)',
            'timing': 'Lab Task 1 / Min 2–9',
            'spoken': (
                "Task 1 benchmarks missing-data remedies on `kyb_snapshot_df` (`9` missing `credit_line_util_pct` entries, `0.9%`) against uncorrupted ground truth in `merchants_df`. At NovaPay and Apex National Bank, dropping nulls lost sample coverage while mean imputation shifted the `26.83%` median upward; here we run the exact same head-to-head audit plus Scikit-Learn's missingness indicator.\n\n"
                "Create three independent copies of `kyb_snapshot_df`—`df_drop` via `.dropna()`, `df_mean` filled with the column `.mean()`, and `df_med` filled with the column `.median()`—and assemble a four-row comparison DataFrame alongside `merchants_df` Ground Truth showing row count, mean, median, and standard deviation. Then instantiate `SimpleImputer(strategy='median', add_indicator=True)`, run `.fit_transform()` on double-bracketed `kyb_snapshot_df[['credit_line_util_pct']]`, and inspect `.statistics_[0]` alongside the indicator flag sum and post-imputation null count.\n\n"
                "Watch closely for three common errors here. First, passing single-bracket `kyb_snapshot_df['credit_line_util_pct']` into `SimpleImputer.fit_transform()` raises a 1D `ValueError`—always pass double brackets `[[]]` to supply a `(1000, 1)` 2D DataFrame! Second, setting `add_indicator=True` outputs a *two-column* NumPy array where column `0` holds imputed percentages and column `1` holds `0/1` missingness flags (`sum == 9`), preserving audit signal if bureau outages correlate with risk. Third, call `.copy()` before `.fillna()` so mean and median fills never overwrite `kyb_snapshot_df`.\n\n"
                "Look for Ground Truth (`Mean 40.522%, Median 36.745%, Std 26.707`) compared against `dropna` (`991` rows), Mean Imputation (pulling Median up `+0.40pp` to **`37.145%`**), and Median Imputation (`1,000` rows holding Median tight at **`36.750%`**), matching `SimpleImputer`'s learned **`36.75%`**, `9` flags, and `0` remaining nulls."
            ),
            'statements': [
                ('dropna vs. fillna(mean) vs. fillna(median)', 'Benchmarks sample survival (991 vs 1,000) and distribution drift across 3 strategies.', 'Median preserves 36.75% closely while Mean shifts median up to 37.145%.'),
                ("SimpleImputer(strategy='median', add_indicator=True).fit_transform(kyb_snapshot_df[['credit_line_util_pct']])", 'Returns 2-column array: [imputed values, 0/1 binary missingness flags].', 'Check `imp_out[:, 1].sum() == 9` and `np.isnan(imp_out[:, 0]).sum() == 0`.'),
            ],
            'output_interp': 'Expect 4-row Strategy table + SimpleImputer learned median=36.75%, missing_flags=9, nulls_after=0.',
            'diagram_interp': None,
            'room_check': "Trap rescue: if SimpleImputer crashes with ValueError about 1D array, add double brackets `[['credit_line_util_pct']]`.",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 5,
            'code_idx': 6,
            'title': 'Coaching Hint — Task 2: Exposing 132 Enterprise False Flags via Tukey vs. P99 Clip',
            'timing': 'Lab Task 2 / Min 9–16',
            'spoken': (
                "Task 2 exposes a classic business-destroying statistical trap: applying a global Tukey IQR upper fence to multi-tier merchant revenue. At NovaPay and Apex Bank, pooled Tukey (`$7,763.49`) wrongly flagged `167` legitimate high-limit cardholders including `Infinite` VIPs; here on Horizon Commerce, naive pooled filtering threatens almost CrestPay's entire flagship `Horizon Enterprise` tier.\n\n"
                "Using the `eda_df` copy of `merchants_df`, extract `Q1` (`.quantile(0.25)`) and `Q3` (`.quantile(0.75)`) on `prev_quarter_gmv` to compute the pooled Tukey Upper Fence (`Q3 + 1.5 × (Q3 - Q1)`), then count both total violations and `'Horizon Enterprise'` sellers exceeding that fence. Next, derive the 99th percentile threshold using `.quantile(0.99)`, Winsorize `prev_quarter_gmv` via `.clip(upper=p99)` into `eda_df['prev_gmv_clean']` while preserving all `1,000` rows, and plot side-by-side `sns.boxplot` panels overlaid with dashed `axvline` boundaries.\n\n"
                "Stay mindful of two critical engineering rules before executing. First, never delete high-GMV accounts using `.drop()` or boolean row removal—`.clip(upper=p99)` caps only the 10 `$44K–$64K` flash-sale spikes cleanly down to the 99th percentile ceiling while keeping all `1,000` rows aligned with `kyb_snapshot_df`. Second, when filtering Enterprise false flags, wrap both `(eda_df['seller_tier'] == 'Horizon Enterprise')` and `(g > tukey_fence)` inside parentheses around `&` so operator precedence never raises a `ValueError`.\n\n"
                'Verify your output prints Pooled Tukey Fence **`$18,286.85`** flagging `205` rows—including **`132` out of `148` legitimate `Horizon Enterprise` VIPs!** By contrast, P99 Winsorization sits cleanly at **`$23,020.98`**, taming the 10 flash anomalies while keeping every Enterprise merchant safe for downstream modeling.'
            ),
            'statements': [
                ('tukey_fence = q3 + 1.5 * (q3 - q1) vs. p99 = g.quantile(0.99)', 'Quantifies 205 pooled Tukey violations (132 VIPs!) vs. targeted P99 capping at ~$23,021.', 'Write capped GMV into new `prev_gmv_clean` column without deleting a single row.'),
            ],
            'output_interp': 'Expect Tukey=$18,286.85 (205 flags, 132 Enterprise) vs. P99=$23,020.98 preserving all 1,000 rows + 2 boxplots.',
            'diagram_interp': None,
            'room_check': 'Hint: use `sns.boxplot(x=...)` with `axes[r].axvline(...)` to overlay dashed threshold fences cleanly.',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 7,
            'code_idx': 8,
            'title': "Coaching Hint — Task 3: RiskRating Cross-Tab, Chi-Square & Cramer's V",
            'timing': 'Lab Task 3 / Min 16–22',
            'spoken': (
                "Task 3 tests whether CrestPay's categorical KYB bureau rating (`RiskRating B10–B14`) predicts merchant repayment (`LoanStatus`) strongly enough to justify One-Hot Encoding. At NovaPay and Apex National Bank, testing `CreditHistory A30–A34` yielded `chi2 = 38.53` and Cramér's `V = 0.196` across non-linear jumps; let's verify how sharply Horizon Commerce's bureau tiers separate healthy sellers from defaults.\n\n"
                "Generate two `pd.crosstab()` tables comparing `eda_df['RiskRating']` against `eda_df['LoanStatus']`: first a raw integer frequency table `ct_counts`, and second a row-normalized rate table `ct_rates` with `normalize='index'` multiplied by `100` to display `Default_Pct (0)` and `Healthy_Pct (1)` per rating. Pass `ct_counts` into `scipy.stats.chi2_contingency()` to unpack `chi2`, `p_val`, and `dof`, then derive Cramér's `V` by taking the square root of `chi2` divided by `N` times `(min(ct_counts.shape) - 1)`.\n\n"
                'Watch closely for the single deadliest bug in contingency testing: NEVER pass the percentage table `ct_rates` into `chi2_contingency()`! Because Chi-Square scales proportionally with raw sample counts (`N = 1,000`), passing row percentages summing to `100` fabricates tiny bogus `chi2` statistics and completely wrong p-values—always pass un-normalized integer `ct_counts`. Also double-check `min(ct_counts.shape) - 1` equals `1` since `LoanStatus` has `2` outcome columns.\n\n'
                'Check your cross-tab readout for an extraordinary survival gradient: thin-file `B10` survives at only `19.05%` Healthy (`80.95%` default!), jumping unevenly across `B11` (`52.50%`), `B12` (`62.88%`), and `B13` (`69.70%`), up to established **`B14` at `93.83%` Healthy**! With **`chi2 = 162.42`** (`dof=4`, `p = 4.43e-34`) and **`Cramer V = 0.403`**, One-Hot Encoding protects linearity across those uneven jumps.'
            ),
            'statements': [
                ("chi2_contingency(pd.crosstab(eda_df['RiskRating'], eda_df['LoanStatus']))", 'Computes exact Chi-Square (162.42, dof=4, p=4.43e-34) solely on integer counts.', "Derive Cramer's V via `np.sqrt(chi2 / (N * (min(shape) - 1)))` -> 0.403 (strong effect!)."),
            ],
            'output_interp': "Expect B10=19.05% Healthy up to B14=93.83% Healthy, chi2=162.42, Cramer's V=0.403.",
            'diagram_interp': None,
            'room_check': 'Bug rescue: calling `chi2_contingency(ct_rates)` produces bogus small chi2 and invalid p-values—always pass un-normalized counts!',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 9,
            'code_idx': 10,
            'title': 'Coaching Hint — Task 4: Zero-Div Ratio Guard, (1000x17) Dummies & Leak-Free Scalers',
            'timing': 'Lab Task 4 / Min 22–30',
            'spoken': (
                'Task 4 brings Module 4 together by crafting financial stress ratios, encoding our `(1000, 17)` modeling matrix, and verifying zero-leakage train-only scaling. Just as NovaPay and Apex National Bank engineered `utilization_income_stress` (`r = -0.5473`) and protected zero-swipe accounts before scaling, CrestPay relies on safe ratio guards and strict split boundaries before feeding downstream classifiers.\n\n'
                "On `eda_df`, engineer `util_rev_stress` (`credit_line_util_pct` over `annual_revenue_k`), `gmv_to_limit_ratio` (`prev_gmv_clean` over `working_cap_limit`), and `avg_order_ticket` (`prev_gmv_clean` divided by `np.maximum(total_orders_qtr, 1)`), then inspect their correlations with `LoanStatus`. Next, combine the `10` continuous features with `['seller_tier', 'RiskRating']`, call `pd.get_dummies(..., columns=cat_cols, drop_first=True, dtype=int)` to create `encoded_df`, assert shape `(1000, 17)`, run an `80/20` stratified `train_test_split(..., stratify=eda_df['LoanStatus'], random_state=42)`, and call `.fit_transform()` on `X_train` before `.transform()` ONLY on `X_test`.\n\n"
                'Guard against three critical traps here. First, without `np.maximum(total_orders_qtr, 1)`, dividing by `total_orders_qtr` injects `inf` across the four dormant sellers from Module 2! Second, specify `dtype=int` and `drop_first=True` inside `pd.get_dummies()` so booleans become clean `0/1` integers and redundant baseline categories drop cleanly (`10` numeric + `3` tier + `4` rating = `17`). Third, NEVER call `.fit()` or `.fit_transform()` on `X_test` or before splitting—doing so leaks holdout mean and standard deviation.\n\n'
                'Expect **`util_rev_stress` to reach `r = -0.5780`** with `LoanStatus` (beating every raw feature!), **`encoded_df.shape == (1000, 17)`**, and training `StandardScaler` (`mean ~ 0, std ~ 1`) plus `MinMaxScaler` (`[0.0, 1.0]`) verified strictly on the 800-merchant training partition for clean downstream modeling.'
            ),
            'statements': [
                ("np.maximum(eda_df['total_orders_qtr'], 1)", 'Eliminates ZeroDivisionError / inf values across the 4 dormant zero-order merchants.', 'Essential engineering guard before computing ticket ratios.'),
                ('pd.get_dummies(..., drop_first=True, dtype=int)', 'Combines 10 numeric + 3 seller_tier + 4 RiskRating columns into exact shape (1000, 17).', 'Then split stratified 80/20 BEFORE fitting StandardScaler & MinMaxScaler strictly on X_train!'),
            ],
            'output_interp': 'Expect util_rev_stress corr ~-0.578, shape=(1000, 17), Train StandardScaler mean~0/std~1 & MinMax [0, 1].',
            'diagram_interp': None,
            'room_check': 'Check: why does `encoded_df` reach 17 cols? 10 `num_cols` + 3 (`seller_tier`, 4-1) + 4 (`RiskRating`, 5-1) = 17.',
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/05_Practice_GMV_Forecasting_Regression.ipynb': [
        {
            'is_practice': True,
            'target_md_idx': 1,
            'code_idx': 2,
            'title': 'CrestPay GMV Forecasting Sandbox & Train/Test Split',
            'timing': 'Lab Setup / Min 0–2',
            'spoken': (
                "Welcome to Module 5 Practice on CrestPay and Horizon Commerce, where we tackle the CFO's continuous dollar forecasting mandate: predicting `next_quarter_gmv` so Treasury accurately budgets CrestPay's `2.10%` blended take-rate revenue. Just as our NovaPay and Apex National Bank lab progressed from single-feature OLS (`RMSE $1,578`) through `VIF = 15.19` diagnostics to regularized `LassoCV` (`R2 = 0.9811`), here we execute that complete regression pipeline on SMB sellers.\n\n"
                'Running this Setup cell initializes `seed=42` CrestPay data, imports `statsmodels.api`, `variance_inflation_factor`, `train_test_split`, `StandardScaler`, `Pipeline`, `LinearRegression`, `RidgeCV`, `LassoCV`, `ElasticNetCV`, and five regression metrics. It also applies P99 Winsorization (`prev_gmv_clean`) and builds a deterministic `80/20` holdout partition (`train_df` with `800` sellers, `test_df` with `200`, `random_state=42`).\n\n'
                'Execute Setup once before coding Task 1, and inspect the printed minimum target value (`$3,247.73`). Because every merchant processes strictly positive Q2 volume above `$3,247`, `MAPE` never suffers zero-division explosions—a sanity check every analyst should confirm before trusting percentage errors. Do not re-split `reg_df` inside later cells so all models compete on identical holdout merchants.\n\n'
                "Confirm your console outputs `Train=800, Test=200` and `min(next_quarter_gmv)=$3,247.73`. With clean Winsorized inputs locked across identical partitions, let's test how accurately CrestPay forecasts quarterly marketplace revenue."
            ),
            'statements': [
                ('train_test_split(..., test_size=0.20, random_state=42)', 'Generates deterministic train_df (800) and test_df (200) datasets for CFO regression models.', 'Zero NaNs or zeros in target verify MAPE stability.'),
            ],
            'output_interp': 'Target output: Train=800, Test=200, min(next_quarter_gmv)=$3,247.73.',
            'diagram_interp': None,
            'room_check': 'Confirm setup executes cleanly before Task 1.',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 3,
            'code_idx': 4,
            'title': 'Coaching Hint — Task 1: Simple vs. Multiple Regression Holdout Suite',
            'timing': 'Lab Task 1 / Min 2–8',
            'spoken': (
                "Task 1 builds CrestPay's baseline regression benchmark, comparing a single-variable Simple Linear Regression against a six-feature Multiple Linear Regression across five CFO accuracy diagnostics. At NovaPay and Apex National Bank, moving from one predictor to six halved RMSE from `$1,578` down to `$809`; here we quantify how much merchant capacity, revenue, international mix, missed settlements, and tenure sharpen Horizon Commerce forecasts.\n\n"
                'Define a reusable `reg_metrics(name, y_true, y_pred)` helper returning `Test_R2` (`r2_score`), `MAE_USD`, `RMSE_USD` via `np.sqrt(mean_squared_error(...))`, `MAPE_Pct` (`mean_absolute_percentage_error(...) * 100`), and `MaxErr_USD` (`max_error`). Fit one `LinearRegression()` (`slr`) using only `prev_gmv_clean`, fit a second (`mlr`) using the six `base_feats` defined in the starter cell, score both on `test_df`, and store both rows inside `results_t1`.\n\n'
                "Watch closely for two classic Scikit-Learn traps before hitting Run. First, fitting `slr` on single brackets `train_df['prev_gmv_clean']` crashes `.fit()` with `ValueError: Expected 2D array, got 1D array instead`—always use double brackets `[['prev_gmv_clean']]` so Scikit-Learn sees a `(800, 1)` 2D DataFrame! Second, modern Scikit-Learn dropped the `squared=False` flag from `mean_squared_error()`, so take `np.sqrt(...)` explicitly to compute dollar `RMSE` and multiply `MAPE` by `100` for clean percentages.\n\n"
                'Expect Simple LR to achieve `Test_R2 = 0.9853`, `MAE = $591.26`, `RMSE = $740.48`, `MAPE = 6.51%`, and `MaxErr = $2,266.88`. Adding the five business features improves Multiple LR across every column: `Test_R2 = 0.9877`, `MAE = $549.78`, **`RMSE = $678.35`**, `MAPE = 6.11%`, and **`MaxErr = $1,896.45`**—cutting worst single-merchant forecast error by `$370`.'
            ),
            'statements': [
                ('eval helper returning R2, MAE, np.sqrt(MSE), MAPE*100, max_error', 'Standardizes regression benchmarking cleanly across SLR and MLR.', 'Notice MAPE drops from 6.51% -> 6.11% and MaxErr drops $2,267 -> $1,896.'),
            ],
            'output_interp': 'Expect Simple LR (R2=0.9853, RMSE=$740.48) vs. Multiple LR (R2=0.9877, RMSE=$678.35).',
            'diagram_interp': None,
            'room_check': "Bug rescue: if ValueError hits on `slr.fit()`, check double brackets around `[['prev_gmv_clean']]`.",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 5,
            'code_idx': 6,
            'title': 'Coaching Hint — Task 2: statsmodels add_constant() & Exposing VIF > 18,000!',
            'timing': 'Lab Task 2 / Min 8–15',
            'spoken': (
                'Task 2 transitions from Scikit-Learn prediction into `statsmodels` parameter inference and multicollinearity detection via Variance Inflation Factors (`VIF`). At NovaPay and Apex Bank, adding redundant `avg_monthly_spend` created `VIF = 15.19` and hid true feature significance; on CrestPay, adding `avg_monthly_gmv` beside `prev_gmv_clean` triggers an even sharper covariance shock.\n\n'
                "First fit `sm.OLS()` on `train_df['next_quarter_gmv']` against `sm.add_constant(train_df[base_feats])`, printing coefficients (`.params`), t-stats (`.tvalues`), p-values (`.pvalues`), and `.rsquared_adj` across the clean six-feature model. Second, create `X_sm_col` wrapping all nine `collinear_feats` in `sm.add_constant()`, iterate through `enumerate(collinear_feats)` calling `variance_inflation_factor(X_sm_col.values, i + 1)`, and sort descending into `vif_df`.\n\n"
                "Catch both classic `statsmodels` traps before running! Trap 1: unlike Scikit-Learn, `sm.OLS()` has no automatic intercept—omitting `sm.add_constant()` forces the regression plane through origin `(0, 0)`, warping slopes and inflating R-squared. Trap 2: inside `variance_inflation_factor(X_sm_col.values, i + 1)`, always pass `i + 1` rather than `i`! Column `0` of `X_sm_col` is `'const'`, so starting at `0` shifts every feature's `VIF` off by one position and inspects the constant column instead of `prev_gmv_clean`.\n\n"
                'Verify your Clean 6-Feature OLS table shows all six predictors significant at `p = 0.0000` (`Adj R2 = 0.9895`), where each missed settlement strips `-$266.96` in Q2 GMV and each `+1%` international mix adds `+$20.23`. Then inspect the 9-feature `VIF` shock: because trailing Q1 GMV roughly equals `3 × avg_monthly_gmv`, **`prev_gmv_clean` hits `VIF = 18,670.43`** and **`avg_monthly_gmv` hits `18,646.19`**, alongside `working_cap_limit` (`18.56`) and `annual_revenue_k` (`15.34`), flagging severe parameter instability for Task 3.'
            ),
            'statements': [
                ('sm.OLS(y_tr, sm.add_constant(X_tr)).fit()', 'Fits exact classical OLS; remember to include sm.add_constant()!', "Never pass i=0 to variance_inflation_factor()—use i + 1 to skip 'const' column 0."),
            ],
            'output_interp': 'Expect Clean Adj R2=0.9895 and 9-Feature VIF led by prev_gmv_clean ~18,670 & avg_monthly_gmv ~18,646.',
            'diagram_interp': None,
            'room_check': "Quiz: 'Why is `working_cap_limit` VIF=18.56 here?' -> Recall from Mod 3 heatmap: `annual_revenue_k` and `working_cap_limit` correlate at r = +0.96!",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 7,
            'code_idx': 8,
            'title': 'Coaching Hint — Task 3: Standardized Shrinkage Bake-Off (Pipeline + Lasso Pruning)',
            'timing': 'Lab Task 3 / Min 15–23',
            'spoken': (
                'Task 3 resolves that `VIF > 18,600` explosion using cross-validated regularization wrapped cleanly inside `Pipeline`, directly transferring our Module 5 champion bake-off from NovaPay and Apex National Bank. Seeing how L1 and L2 shrinkage behave when two near-identical GMV predictors fight each other reveals why penalized pipelines belong in every production forecasting stack.\n\n'
                "Define `alphas = np.logspace(-2, 3, 40)` over `collinear_feats` (`X_tr_f`, `X_te_f`) and construct four `Pipeline([('sc', StandardScaler()), ('m', ...)])` models: `'OLS'` (`LinearRegression`), `'Ridge (L2)'` (`RidgeCV`), `'Lasso (L1)'` (`LassoCV`), and `'ElasticNet'` (`ElasticNetCV` with `l1_ratio=[0.2, 0.5, 0.9]`), setting `cv=5`, `random_state=42`, and `max_iter=10000` on coordinate-descent solvers. Fit each pipeline on training data, evaluate holdout predictions into `bench_df`, and pull `.named_steps['m'].coef_` to tabulate standardized weights across all four estimators.\n\n"
                "Watch closely for three common mistakes here. First, NEVER apply Ridge or Lasso directly to unscaled columns outside a `StandardScaler` `Pipeline`: because penalties shrink raw weight sizes, `$50,000` limits and `42`-year ages experience unfair penalization unless standardized per fold! Second, keep `max_iter=10000` on `LassoCV` and `ElasticNetCV` so coordinate descent converges across extreme collinearity (any mild `ConvergenceWarning` on weak `ElasticNet` alphas reflects tiny duality tolerance, not broken code). Third, extract weights via `.named_steps['m'].coef_`, since `pipe.coef_` fails.\n\n"
                'Compare both tables side by side: **`Lasso (L1)` wins overall holdout `RMSE = $677.10`** (`R2 = 0.9877, MAE = $548.48, MAPE = 6.10%`). Even more dramatic, inspect standardized weights: unregularized `OLS` wildly swings `prev_gmv_clean` to `+$7,738.18` and flips `avg_monthly_gmv` to **`-$2,879.50`**, whereas `Ridge` keeps both positive (`+$4,534.87` & `+$320.45`) and **`Lasso (L1)` zeros redundant `avg_monthly_gmv` cleanly to `0.00`**!'
            ),
            'statements': [
                ("Pipeline([('sc', StandardScaler()), ('m', RidgeCV/LassoCV/ElasticNetCV)])", 'Aligns all 9 predictors onto z-score units inside 5-fold cross-validation.', "Inspect `.named_steps['m'].coef_` across models to watch OLS collinearity instability vanish."),
            ],
            'output_interp': 'Expect Holdout RMSE ~$677.10 (Lasso), R2=0.9877, and Lasso shrinking redundant avg_monthly_gmv exactly to 0.00.',
            'diagram_interp': None,
            'room_check': 'Trap rescue: if ElasticNet prints ConvergenceWarning, ignore minor duality tolerances or tighten alphas grid; Lasso converges cleanly at max_iter=10000.',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 9,
            'code_idx': 10,
            'title': 'Coaching Hint — Task 4: Residual Diagnostics & 2.10% Take-Rate Rollup',
            'timing': 'Lab Task 4 / Min 23–30',
            'spoken': (
                "Our Module 5 finale verifies L.I.N.E. residual assumptions on our `Lasso (L1)` champion and delivers the CFO revenue rollup at CrestPay's `2.10%` blended take rate. At NovaPay and Apex National Bank, `10.76%` per-account MAPE cancelled out down to `0.07%` portfolio error; here we test whether CrestPay's 200 holdout merchants achieve similar aggregate precision for Treasury budgeting.\n\n"
                "Calculate residuals (`y_actual - y_pred`) from `preds_map['Lasso (L1)']` and build a `1 × 2` diagnostic canvas. On `axes[0]`, scatter Actual (`y_te_f`) against Predicted (`best_pred`) and overlay a dashed 45-degree identity line across `[y_te_f.min(), y_te_f.max()]`. On `axes[1]`, scatter Predicted Q2 GMV on the x-axis against Residuals on the y-axis with a dashed horizontal `axhline(0.0)`. Finally, multiply both summed actual and summed predicted Q2 GMV by `0.021` to compute dollar and percentage revenue variance (`(pred_rev - actual_rev) / actual_rev * 100`).\n\n"
                'Avoid two subtle diagnostic slips before running. First, in Panel 2, ALWAYS plot Residuals against *Predicted* `y_hat` horizontally—never against *Actual* `y_test`! Putting `y` on the horizontal axis while `y - y_hat` sits on the vertical axis mathematically creates an artificial positive upward slope even on a perfectly unbiased model. Second, inspect residual symmetry across both the `$4K–$14K` SMB band and the `$20K–$26K` Enterprise cluster to verify homoscedastic spread.\n\n'
                "Expect tight 45-degree alignment and flat `+/-$1,500` residual scatter centered evenly around zero. On the CFO take-rate rollup, Actual 200-merchant revenue equals **`$49,112.81`** versus Lasso's Predicted **`$49,317.55`**—just **`+$204.74` (`+0.417%`) variance** despite `6.10%` per-merchant MAPE, giving CrestPay Treasury reliable quarterly fee forecasts."
            ),
            'statements': [
                ('sum * 0.021 portfolio revenue check + 2-panel scatter residuals', 'Verifies zero-centered homoscedastic scatter around y=0 and CFO take-rate revenue forecast precision.', 'Expect Actual ~$49,113 vs Predicted ~$49,318 (~+0.42% portfolio variance).'),
            ],
            'output_interp': 'Expect symmetric Actual vs Predicted + residual plots and +$204.74 (+0.417%) revenue variance.',
            'diagram_interp': None,
            'room_check': 'Check: why plot Residuals against PREDICTED y_hat on the X-axis rather than Actual y? Using Actual on X induces spurious mechanical positive tilt!',
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/06_Practice_Merchant_Default_Classification.ipynb': [
        {
            'is_practice': True,
            'target_md_idx': 1,
            'code_idx': 2,
            'title': 'CrestPay Merchant Risk Sandbox Setup',
            'timing': 'Lab Setup / Min 0–2',
            'spoken': (
                "Welcome to Module 6 Practice on CrestPay and Horizon Commerce, where we pivot from continuous CFO volume forecasting to the CRO's top underwriting challenge: binary merchant default classification (`LoanStatus`, `1 = Healthy`, `0 = Default`). Just as NovaPay and Apex National Bank balanced a `$5,000` charge-off against a `$150` missed fee across `1,000` cardholders (`69.2% Good`), CrestPay faces an `$8,000` False Positive default loss versus `$240` False Negative lost margin across `1,000` merchants (`70.90% Healthy`).\n\n"
                'Running this Setup cell loads `seed=42` data, imports `LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`, `GridSearchCV`, `Pipeline`, `StandardScaler`, and classification metrics (`confusion_matrix`, `accuracy_score`, `precision_score`, `recall_score`, `roc_auc_score`, `roc_curve`). It also P99-winsorizes `prev_quarter_gmv`, encodes the 8 numeric and 2 categorical features via `pd.get_dummies(..., drop_first=True, dtype=int)` into `X` (`1000 × 15`), and applies a stratified `75/25` `train_test_split(..., stratify=y, random_state=42)`.\n\n'
                'Run Setup first and never re-split `X` and `y` inside Tasks 1 through 4 so every classifier trains on the exact same `750` sellers and tests on the exact same `250` holdout sellers. Notice why `stratify=y` is mandatory: it preserves identical `70.90%` Healthy / `29.10%` Default proportions in both Train and Test sets.\n\n'
                'Verify your console prints `X=(1000, 15) | Train=750 | Test=250 | Healthy=70.90%`. With clean stratified risk matrices locked in memory, we are ready to benchmark explainable Logistic scorecards against tree ensembles and minimize dollar risk loss.'
            ),
            'statements': [
                ('train_test_split(..., test_size=0.25, stratify=y, random_state=42)', 'Builds stratified 750/250 merchant risk benchmark maintaining 70.90% Healthy prevalence.', 'Zero leakage check confirms targets removed cleanly from X.'),
            ],
            'output_interp': 'Target output: X=(1000, 15) | Train=750 | Test=250 | Healthy=70.90%.',
            'diagram_interp': None,
            'room_check': 'Ensure Setup finishes before Task 1.',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 3,
            'code_idx': 4,
            'title': 'Coaching Hint — Task 1: LogReg Scorecard Pipeline, Confusion Matrix & Odds Ratios',
            'timing': 'Lab Task 1 / Min 2–8',
            'spoken': (
                "Task 1 builds CrestPay's explainable Logistic Regression baseline scorecard—our Federal Reserve SR 11-7 and ECOA compliant underwriting benchmark—mirroring our NovaPay and Apex National Bank scorecard (`Acc=82.0%, AUC=0.8478`). In regulated SMB working-capital lending, credit risk committees demand both accurate default rank-ordering and fully auditable log-odds feature weights.\n\n"
                "Construct a `Pipeline` pairing `StandardScaler()` with `LogisticRegression(max_iter=1000, random_state=42)`, fit it on `(X_train, y_train)`, and generate both discrete `0/1` class predictions via `.predict(X_test)` and continuous survival probabilities `P(LoanStatus = 1)` via `.predict_proba(X_test)[:, 1]`. Unpack `confusion_matrix(y_test, y_pred_lr).ravel()` into `(tn, fp, fn, tp)`, report `accuracy_score`, `precision_score`, `recall_score`, and `roc_auc_score`, then extract `.named_steps['clf'].coef_[0]` and exponentiate via `np.exp()` to build a sorted Odds Ratio driver table.\n\n"
                "Watch closely for three classic classification traps before hitting Run. First, NEVER pass discrete `.predict()` labels into `roc_auc_score()`—evaluating ROC-AUC requires continuous probability scores from `.predict_proba(X_test)[:, 1]`, otherwise AUC drops artificially! Second, read matrix orientation accurately under `0=Default, 1=Healthy`: `tn` (`[0,0]`) are defaults blocked, whereas **`fp` (`[0,1]`) are missed defaulters mistakenly approved at `$8,000` loss each**! Third, slice `.coef_[0]` out of Scikit-Learn's 2D `(1, 15)` coefficient array before calling `np.exp()`, and verify `StandardScaler()` lives inside the `Pipeline` so Odds Ratios reflect comparable 1-SD changes.\n\n"
                'Look for **`TN=50, FP=23, FN=13, TP=164`**, delivering **`Acc = 0.8560`**, `Prec = 0.8770`, `Recall = 0.9266`, and **`ROC-AUC = 0.8761`**. On your Odds Ratio table, **`RiskRating_B14` (`OR = 2.2021`)** more than doubles survival odds and `annual_revenue_k` (`1.8668`) strongly shields repayment, whereas `credit_line_util_pct` (`OR = 0.5330`) and `missed_settlements_12m` (`0.6312`) sharply raise merchant default risk.'
            ),
            'statements': [
                ("Pipeline([('sc', StandardScaler()), ('clf', LogisticRegression(max_iter=1000, random_state=42))])", 'Fits standardized merchant default scorecard reaching Acc ~85.6%, AUC ~0.876.', 'Notice RiskRating_B14 doubles survival odds (2.20x), while high utilization halves odds (0.53x).'),
            ],
            'output_interp': 'Expect TN=50, FP=23, FN=13, TP=164 | Acc=0.8560 | ROC-AUC=0.8761.',
            'diagram_interp': None,
            'room_check': 'Common slip: passing binary `.predict()` into `roc_auc_score()` instead of continuous `.predict_proba()[:, 1]` drops ROC-AUC falsely!',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 5,
            'code_idx': 6,
            'title': 'Coaching Hint — Task 2: Overfit Tree Gap, GridSearchCV & Random Forest Ensemble',
            'timing': 'Lab Task 2 / Min 8–16',
            'spoken': (
                "Task 2 pits CrestPay's Logistic baseline against an unpruned Decision Tree, a `GridSearchCV`-tuned tree, and a 200-tree Random Forest ensemble. Pay close attention to a striking contrast with NovaPay and Apex National Bank: on Apex consumer cards, Logistic Regression (`0.8478`) beat Random Forest (`0.8180`), whereas on CrestPay's non-linear SMB merchant tiers, bagging 200 trees may pull ahead!\n\n"
                "Fit an unrestricted `DecisionTreeClassifier(random_state=42)` (`dt_raw`), then tune a `GridSearchCV` tree (`param_grid` over `criterion`, `max_depth=[3,4,5]`, and `min_samples_leaf=[8,15,25]` with `scoring='roc_auc'`, `cv=5`) extracting `best_estimator_`. Next, train `RandomForestClassifier(n_estimators=200, max_depth=8, min_samples_leaf=8, random_state=42, n_jobs=-1)`. Loop across all four classifiers tracking `Train_Acc`, `Test_Acc`, `Overfit_Gap`, `Bad_Recall` (`tn / (tn + fp)`), `ROC_AUC`, and `FP_Missed_Bad`, plus inspect `.get_depth()` and `.get_n_leaves()` on both trees.\n\n"
                "Keep three crucial details in view before executing. First, compute `Train_Acc` on `X_train` rather than `X_test` so the train-minus-test `Overfit_Gap` exposes memorization cleanly. Second, set `scoring='roc_auc'` inside `GridSearchCV` instead of default accuracy so cross-validation optimizes probability ranking across risk cutoffs. Third, remember `Bad_Recall` measures actual default capture (`tn / (tn + fp)`), NOT `recall_score` which evaluates class `1` (Healthy).\n\n"
                'Expect Unpruned DT to memorize **`depth=16, 122 leaves`** (`Train 1.0000 -> Test 0.7040`, `Overfit_Gap = 29.6%`, `AUC = 0.6380`, `FP = 38`). `GridSearchCV` selects `gini, max_depth=4, min_samples_leaf=25` (`13` leaves), lifting `AUC` to `0.8407`. And unlike NovaPay, **200-Tree Random Forest takes first place on CrestPay with `Test_Acc = 0.8640`, `FP = 20`, `Bad_Recall = 0.7260`, and `ROC-AUC = 0.8823`**—proving empirical holdout testing always picks the domain winner.'
            ),
            'statements': [
                ("GridSearchCV(DecisionTreeClassifier(random_state=42), param_grid=..., scoring='roc_auc', cv=5)", 'Finds max_depth=4, min_samples_leaf=25 lifting DT AUC from 0.6380 up to 0.8407.', 'Benchmark cleanly against 200-tree Random Forest (`Test Acc=0.864, AUC=0.8823`).'),
            ],
            'output_interp': 'Expect Unpruned DT (1.000->0.704, 122 leaves), Tuned DT (depth=4, 13 leaves, AUC=0.8407), RF (86.4% Test, AUC=0.8823).',
            'diagram_interp': None,
            'room_check': "Discussion: 'Notice RF edges LogReg on CrestPay (0.882 vs 0.876) whereas LogReg led on NovaPay (0.848 vs 0.818)! Why?' -> Always let out-of-sample CV decide linear vs. ensemble winners on each portfolio!",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 7,
            'code_idx': 8,
            'title': 'Coaching Hint — Task 3: 3-Panel Classification Visual Suite',
            'timing': 'Lab Task 3 / Min 16–22',
            'spoken': (
                "Task 3 packs global model discrimination, default-cutoff errors, and Random Forest split drivers into one three-panel visual dashboard, replicating our `1 × 3` underwriting visual from NovaPay and Apex National Bank. Presenting all three diagnostics side by side lets CrestPay's CRO team compare ROC frontiers, dollar-bearing False Positives, and behavioral feature drivers simultaneously.\n\n"
                "Initialize `fig, axes = plt.subplots(1, 3, figsize=(15.2, 4.4))`. On `axes[0]`, iterate over all four fitted classifiers (`pipe_lr`, `dt_raw`, `dt_tuned`, `rf_model`), compute continuous scores via `.predict_proba(X_test)[:, 1]`, pass `(y_test, probs)` into `roc_curve()`, plot `fpr` versus `tpr` labeled with `roc_auc_score`, and add a dashed `[0, 1]` diagonal. On `axes[1]`, plot `confusion_matrix(y_test, rf_model.predict(X_test))` inside `sns.heatmap()` using `annot=True, fmt='d', cmap='Blues'`. On `axes[2]`, map `rf_model.feature_importances_` onto `X.columns` in a `Series`, sort ascending, take `.tail(8)`, and render `axes[2].barh()`.\n\n"
                "Watch out for three rendering traps here. First, omitting `fmt='d'` in `sns.heatmap()` displays integer cell counts in scientific notation like `1.6e+02` instead of crisp `163`! Second, Matplotlib `barh()` plots index `0` at the bottom and index `-1` at the top—sorting descending with `.head(8)` puts the weakest feature at the top and buries the #1 driver at the bottom! Always chain `.sort_values(ascending=True).tail(8)` so the strongest Gini driver anchors the top bar. Third, set `render_clf_viz = True` and call `plt.tight_layout()`.\n\n"
                'Inspect your rendered three-panel dashboard: Emerald `Random Forest (0.882)` and Indigo `LogReg (0.876)` hug the upper-left ROC boundary above `Tuned DT (0.841)` and `Overfit DT (0.638)`, the RF matrix highlights `TN=53, FP=20, FN=14, TP=163`, and **`credit_line_util_pct` (> 0.30)** tops Gini risk drivers ahead of `missed_settlements_12m` and `working_cap_limit`.'
            ),
            'statements': [
                ("axes[0] roc_curve + axes[1] heatmap(fmt='d') + axes[2] barh", 'Visualizes multi-model ROC frontier, exact FP errors (20 for RF at 0.50), and top Gini drivers.', 'Sorting `.sort_values(ascending=True).tail(8)` places biggest driver cleanly at top of horizontal bars.'),
            ],
            'output_interp': 'Expect crisp 3-panel figure comparing ROC AUC (0.882 RF vs 0.876 LogReg) and `credit_line_util_pct` leading Gini drivers.',
            'diagram_interp': None,
            'room_check': 'Bug rescue: if Gini bars print upside-down with weakest feature at top, check `.sort_values(ascending=True)`!',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 9,
            'code_idx': 10,
            'title': 'Coaching Hint — Task 4: $8,000 FP vs. $240 FN Expected Loss Sweep',
            'timing': 'Lab Task 4 / Min 22–30',
            'spoken': (
                "Our closing Module 6 task captures the CRO's biggest balance-sheet win: replacing Scikit-Learn's naive `0.50` approval threshold with cost-aligned cutoff optimization. At NovaPay and Apex National Bank, raising the cutoff from `0.50` to `0.80` under a `$5,000` versus `$150` penalty cut expected losses roughly in half; here we sweep thresholds `[0.50, 0.60, 0.70, 0.80]` across CrestPay's `$8,000` FP versus `$240` FN (`33.3x`) cost matrix.\n\n"
                'Implement `sweep(y_true, probs)` iterating over `[0.50, 0.60, 0.70, 0.80]`. Inside the loop, convert probabilities into binary approvals by testing `probs >= t` cast to integers, unpack `confusion_matrix(y_true, p_t).ravel()` into `(tn_t, fp_t, fn_t, tp_t)`, and calculate `Approved` (`tp_t + fp_t`), `Bad_Recall` (`tn_t / max(1, tn_t + fp_t)`), and `Expected_Loss_USD` by multiplying missed defaults `fp_t` by `$8,000` plus declined healthy accounts `fn_t` by `$240`. Run `sweep()` on both Logistic Regression (`y_prob_lr`) and Random Forest (`rf_model.predict_proba(X_test)[:, 1]`), and calculate percentage loss savings from `0.50` to `0.80`.\n\n'
                'Catch two common mistakes before hitting Run. First, if `Approved` and `Bad_Recall` stay frozen across every threshold row, you accidentally referenced static `.predict()` (`0.50` default) instead of thresholding `probs >= t` dynamically! Second, understand why stricter thresholds reduce net loss even as `FN_Declined_Good` rises: sacrificing `$240` margin on borderline sellers prevents far deadlier `$8,000` defaults.\n\n'
                'Check your console benchmarks: on Logistic Regression, tightening `0.50 -> 0.80` cuts missed defaults `23 -> 11` (`Bad_Recall 68.49% -> 84.93%`) and lowers Expected Loss `$187,120 -> $101,680`—saving **`$85,440` (`-45.7%`)** across `250` test sellers! Sweeping our Random Forest champion to `0.80` drops missed defaults to just **`8` accounts (`89.04%` Bad Recall)** and crushes Expected Loss down to **`$78,160`**.'
            ),
            'statements': [
                ('expected_loss = fp * 8000 + fn * 240', 'Evaluates dollar loss minimization across 4 stricter underwriting gates without retraining.', 'Observe Bad_Recall climbing from 68.5% -> 84.9% (LR) and 72.6% -> 89.0% (RF).'),
            ],
            'output_interp': 'Expect LogReg loss savings -$85,440 (-45.7%) and RF $78,160 minimum loss at cutoff 0.80.',
            'diagram_interp': None,
            'room_check': 'Bug rescue: if `Bad_Recall` stays frozen across all cutoffs, verify predictions use `(probs >= t).astype(int)` and NOT fixed `pipe_lr.predict()`!',
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/07_Practice_Merchant_Segmentation.ipynb': [
        {
            'is_practice': True,
            'target_md_idx': 1,
            'code_idx': 2,
            'title': 'CrestPay Unsupervised Clustering Sandbox Setup',
            'timing': 'Lab Setup / Min 0–2',
            'spoken': (
                "Welcome to Module 7 Practice—our capstone CrestPay and Horizon Commerce lab—pivoting from supervised credit and GMV targets into the CMO's Unsupervised Learning mandate. Just as NovaPay and Apex National Bank standardized five behavioral cardholder dimensions with zero target leakage (`Silhouette 0.5672, ARI 0.9909`) and monitored stability with monthly PSI, here we discover CrestPay's natural B2B seller personas from unlabeled operational traits.\n\n"
                'Executing this Setup cell loads `seed=42` CrestPay data, imports `dendrogram`, `linkage`, `StandardScaler`, `KMeans`, `AgglomerativeClustering`, `silhouette_score`, `adjusted_rand_score`, and `PCA`, and transforms four unlabeled business features—`annual_revenue_k`, `working_cap_limit`, `credit_line_util_pct`, and `intl_sales_pct`—through `StandardScaler().fit_transform()` into `X_scaled` (`1000 × 4`).\n\n'
                'Pause to verify two crucial safeguards before jumping into Task 1. First, neither `LoanStatus` nor `true_segment` enters `cluster_features`: feeding `LoanStatus` creates target leakage at merchant onboarding, while feeding `true_segment` invalidates unsupervised discovery. Second, standardizing onto z-scores via `StandardScaler` is mandatory so `$50,000` working-capital limits do not overwhelm `0–100%` utilization and international share in Euclidean centroid distances.\n\n'
                'Confirm your console prints `Unsupervised Matrix Ready -> shape=(1000, 4), mean~0, std=1`. With an unbiased, scale-balanced feature space in memory, we are ready to select optimal `K`, validate cross-algorithm stability, profile commercial offers, and deploy a monthly PSI drift gate.'
            ),
            'statements': [
                ('StandardScaler().fit_transform(merchants_df[cluster_features])', 'Centers and scales the 4 merchant axes cleanly before K-Means & Ward clustering.', 'Confirm shape (1000, 4) before sweeping K.'),
            ],
            'output_interp': 'Target output: X_scaled shape=(1000, 4), mean~0, std=1.',
            'diagram_interp': None,
            'room_check': "Ask: 'Why shouldn't `LoanStatus` enter `X_scaled`?' -> Targets cannot leak into unsupervised merchant discovery.",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 3,
            'code_idx': 4,
            'title': 'Coaching Hint — Task 1: K=2..8 Elbow Inertia & Silhouette Peak Sweep',
            'timing': 'Lab Task 1 / Min 2–8',
            'spoken': (
                "Task 1 runs CrestPay's dual cluster-selection diagnostics—Elbow WCSS (`.inertia_`) alongside Silhouette Score—across `k = 2..8` to reveal how many natural merchant tribes exist inside Horizon Commerce. At NovaPay and Apex National Bank, Silhouette peaked at `k=2` (`0.640`) before plateauing at `k=4` (`0.5672`), leaving room for judgment; wait until you observe how sharply CrestPay's four B2B segments peak together right at `k=4`!\n\n"
                "Iterate `k` through `range(2, 9)`, instantiating `KMeans(n_clusters=k, n_init=25, random_state=42)` and calling `.fit_predict(X_scaled)`. Append each model's `.inertia_` and `silhouette_score(X_scaled, lbls)` into tracking lists, assemble `sweep_k` summarizing `k`, `WCSS_Inertia`, and `Silhouette`, and plot Elbow WCSS alongside Silhouette curves on a `1 × 2` canvas with dashed vertical `axvline(4)` reference lines marking the joint optimum.\n\n"
                'Watch closely for three classic unsupervised mistakes before executing. First, ALWAYS compute `silhouette_score(X_scaled, lbls)` on standardized `X_scaled`—never on raw unscaled `merchants_df[cluster_features]`! Evaluating Silhouette on unscaled dollars distorts Euclidean distances by orders of magnitude relative to the space `KMeans` actually clustered. Second, specify `n_init=25` alongside `random_state=42` so 25 independent centroid restarts prevent unlucky local minima. Third, remember `range(2, 9)` evaluates `2` through `8` cleanly (`Silhouette` requires at least two clusters).\n\n'
                'Verify your diagnostic table and plots converge unambiguously: `WCSS_Inertia` plunges from `1,356.1` (`k=2`) to `571.9` (`k=3`) to **`163.5` (`k=4`)** before flattening (`146.0` down to `115.9`), while **`Silhouette` shoots cleanly to a sharp summit right at `K=4` (`0.7635`)**—far above `k=2` (`0.6588`), `k=3` (`0.6463`), `k=5` (`0.6452`), and `k=8` (`0.3428`). Four distinct B2B merchant personas stand mathematically proven.'
            ),
            'statements': [
                ('KMeans(n_clusters=k, n_init=25, random_state=42).fit_predict(X_scaled)', 'Records `.inertia_` and `silhouette_score` across k=2..8 with dual vertical lines at k=4.', 'Always pass n_init >= 10 (25 recommended) for deterministic global centroids.'),
            ],
            'output_interp': 'Expect unambiguous joint Elbow + Silhouette peak at K=4 (WCSS=163.5, Silhouette=0.7635).',
            'diagram_interp': None,
            'room_check': 'Trap rescue: compute `silhouette_score(X_scaled, lbls)` passing standardized `X_scaled`—NEVER unscaled `merchants_df`!',
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 5,
            'code_idx': 6,
            'title': 'Coaching Hint — Task 2: Cross-Algorithm ARI=1.000, PCA (95.6%) & Ward Dendrogram',
            'timing': 'Lab Task 2 / Min 8–16',
            'spoken': (
                "Task 2 cross-validates whether CrestPay's `K=4` structure holds across completely different clustering math—comparing centroid K-Means against hierarchical Ward linkage—while projecting all four dimensions into 2D `PCA` alongside a truncated Ward dendrogram. At NovaPay and Apex Bank, this consensus audit posted `ARI = 0.9909` and `92.1%` PCA variance; let's verify CrestPay's geometric stability.\n\n"
                "Fit both `KMeans(n_clusters=4, n_init=25, random_state=42)` and `AgglomerativeClustering(n_clusters=4, linkage='ward')` via `.fit_predict(X_scaled)`, then score partition consensus between both label arrays using `adjusted_rand_score()`. Next, project `X_scaled` onto two components with `PCA(n_components=2, random_state=42).fit_transform(X_scaled)` and sum `pca.explained_variance_ratio_ * 100`. Render a `1 × 2` figure pairing a `sns.scatterplot` of `PC1` versus `PC2` (`hue` by cluster) on the left with `dendrogram(linkage(X_scaled, method='ward'), truncate_mode='lastp', p=16)` on the right.\n\n"
                "Avoid three subtle errors before running. First, NEVER compare K-Means and Ward labels via direct equality (`==`): two algorithms can discover identical groups while assigning arbitrary integer IDs (`0` vs `2`), crashing naive accuracy whereas `adjusted_rand_score` measures pairwise co-membership cleanly regardless of cluster numbering! Second, fit both clustering estimators on full 4D `X_scaled` and apply `PCA` strictly afterward for visualization—never discard variance before clustering. Third, omitting `truncate_mode='lastp', p=16` draws `1,000` unreadable dense leaf stems across the dendrogram baseline.\n\n"
                'Look for **`Cross-Algorithm ARI = 1.0000`** (`100%` partition agreement between K-Means and Ward!) alongside **`95.58%` PCA variance explained**, visually revealing four crisp, non-overlapping merchant islands matching the four high-level vertical trunks on your truncated Ward dendrogram and validating robust CMO targeting.'
            ),
            'statements': [
                ('adjusted_rand_score(km4, agg4) & PCA(n_components=2).fit_transform(X_scaled)', 'Proves 1.0000 KMeans/Ward agreement and captures 95.58% variance in 2D scatter.', 'Fit clustering on X_scaled first, project PCA ONLY afterward for visual sanity.'),
            ],
            'output_interp': 'Expect ARI=1.0000, PCA Explained Variance=95.58%, and 2-panel PCA + Truncated Ward Dendrogram.',
            'diagram_interp': None,
            'room_check': "Bug rescue: omitting `truncate_mode='lastp'` renders 1,000 unreadable dense vertical lines at the bottom of the dendrogram!",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 7,
            'code_idx': 8,
            'title': 'Coaching Hint — Task 3: Unscaled Dollar Profiling, Post-Hoc ARI & Trait-Based Naming',
            'timing': 'Lab Task 3 / Min 16–23',
            'spoken': (
                "Task 3 turns abstract cluster integers into CrestPay's executive CMO commercial matrix, verifying post-hoc accuracy against hidden `true_segment` labels and enforcing trait-based offer routing. Just as NovaPay and Apex National Bank decoded four unscaled cardholder tribes without hardcoding cluster IDs, CrestPay must link every merchant persona to both growth promotions and credit-risk guardrails.\n\n"
                "Attach `km4` onto a fresh `.copy()` of `merchants_df` (`prof_df`), aggregate **unscaled** means across `annual_revenue_k`, `working_cap_limit`, `credit_line_util_pct`, `intl_sales_pct`, `prev_quarter_gmv`, and `LoanStatus` (`count` on `merchant_id`), and invert `Healthy_Pct` via `(1 - LoanStatus.mean()) * 100` to obtain `Default_Rate_Pct`. Audit unsupervised recovery via `adjusted_rand_score(merchants_df['true_segment'], km4)`. Then write a dynamic trait-based labeler inspecting `Avg_Intl_Pct > 35`, `Avg_Util_Pct > 60`, and `Avg_Util_Pct < 20` via `.apply(..., axis=1)` and `.map()` tailored CMO offers.\n\n"
                "Guard against three critical mistakes here. First, NEVER summarize `X_scaled` z-scores for commercial stakeholders—always aggregate unscaled `merchants_df` dollars and percentages! Second, remember to invert `1 - LoanStatus.mean()` so healthy clusters do not display inverted default rates. Third, NEVER hardcode integer IDs like `{0: 'Power Wholesalers'}`: centroid numbers permute across random seeds, which breaks automated CRM targeting unless labels follow behavioral thresholds dynamically.\n\n"
                'Expect **`Post-Hoc Validation ARI = 1.0000`** (`1,000` of `1,000` merchants recovered with zero labels!) across four sharp tribes: **Cross-Border Power Wholesalers** (`n=218, $431.46K rev, 55.84% intl, 3.21% def`) -> FX rebates & line upgrades; **High-Util Credit-Stressed Sellers** (`n=258, 80.68% util, 72.87% def!`) -> **FREEZE promo offers** & repayment coaching; **Steady Domestic Retailers** (`n=327, 40.08% util, 21.71% def`) -> seasonal inventory credit; and **Dormant Micro Sellers** (`n=197, 8.91% util, 12.69% def`) -> zero-fee activation rebates.'
            ),
            'statements': [
                ("adjusted_rand_score(merchants_df['true_segment'], km4) & unscaled groupby()", 'Verifies post-hoc ground truth recovery (1.0000!) and maps 4 actionable CMO merchant offers.', 'Notice High-Util Credit-Stressed Sellers (~72.9% default!) MUST freeze promo offers immediately.'),
            ],
            'output_interp': 'Expect Post-Hoc ARI=1.0000 and 4 crisp merchant tribes (Wholesalers 3.2% def, Steady 21.7%, Credit-Stressed 72.9%, Dormant 12.7%).',
            'diagram_interp': None,
            'room_check': "Quiz: 'Why shouldn't marketing send Working-Cap Promo Offers to Cluster 1 (80.7% util)?' -> They post a 72.9% default rate—promotional lending destroys $8,000 per default!",
            'plot_file': None,
        },
        {
            'is_practice': True,
            'target_md_idx': 9,
            'code_idx': 10,
            'title': 'Coaching Hint — Task 4: Implementing Production PSI Drift Monitor with Zero-Bin Safety',
            'timing': 'Lab Task 4 / Min 23–30',
            'spoken': (
                "Our final CrestPay exercise builds the MLOps production safeguard closing our entire program: **Population Stability Index (`PSI`)** drift monitoring on `credit_line_util_pct`, directly transferring NovaPay's Month 1 (`0.0072` Green) versus Month 6 (`1.7190` Red) retraining gate. Because realized SMB loan charge-offs lag 90 to 180 days, monitoring input utilization distribution shifts alerts Risk and MLOps months before defaults hit P&L.\n\n"
                'Inside `compute_psi(expected, actual, bins=10)`, compute decile bin edges on `expected` using `np.quantile` across `np.linspace(0, 1, bins + 1)`. Widen `edges[0]` to `-np.inf` and `edges[-1]` to `+np.inf`, count observations per bin via `np.histogram(..., bins=edges)[0]`, convert both arrays into proportions (`e_pct`, `a_pct`), stabilize with `np.clip(..., 1e-4, 1.0)`, and sum the weighted log-odds bin contributions using `np.log(a_pct / e_pct)`. Test `base_u` against synthetic Month 1 normal noise (`~+1.2%` to `+1.5%` shift) and Month 6 macro stress (`+18%` surge, via `np.random.default_rng(99)` clipped to `[2, 99]`), gating `< 0.10` GREEN, `0.10–0.25` AMBER, and `>= 0.25` RED.\n\n'
                'Two numerical safeguards prevent production crashes inside `compute_psi()`. First, failing to replace `edges[0], edges[-1]` with `-np.inf, +np.inf` drops future observations exceeding training min/max outside `np.histogram()` bins during macro stress! Second, omitting `np.clip(..., 1e-4, 1.0)` triggers `ZeroDivisionError` or `np.log(0)` `nan` failures whenever severe utilization surges empty low-utilization deciles.\n\n'
                'Expect **Month 1 Normal `PSI = 0.0273` (`GREEN < 0.10 Stable`)** confirming segmentation stability, versus **Month 6 Macro Stress `PSI = 2.3170` (`RED >= 0.25 RETRAIN!`)**, automatically halting stale marketing triggers and alerting Risk governance to recalibrate.'
            ),
            'statements': [
                ('np.quantile(expected, np.linspace(0, 1, 11)) + +/-np.inf bounds + np.clip(1e-4)', 'Computes Population Stability Index comparing decile histograms with infinite wing catchers and log safety.', 'Gate rules: <0.10 GREEN, 0.10-0.25 AMBER, >=0.25 RED RETRAIN.'),
            ],
            'output_interp': 'Expect Month 1 Normal PSI=0.0273 (GREEN) vs. Month 6 Macro Stress PSI=2.3170 (RED >=0.25 RETRAIN!).',
            'diagram_interp': None,
            'room_check': "Bug rescue: ZeroDivisionError or `nan` in PSI happens if `edges[0], edges[-1]` aren't widened to `-/+ np.inf` OR bin probabilities aren't clipped to `1e-4`!",
            'plot_file': None,
        },
    ],
}
