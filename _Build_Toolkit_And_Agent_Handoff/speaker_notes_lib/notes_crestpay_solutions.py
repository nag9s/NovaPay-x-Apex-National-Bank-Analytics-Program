"""Read-Aloud Speaker Notes for CrestPay 01-07 Solutions Notebooks."""

NOTES_CRESTPAY_SOLUTIONS = {
    '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/01_Solutions_CrestPay_Horizon_Blueprint.ipynb': [
        {
            'target_md_idx': 1, 'code_idx': 2,
            'title': 'CrestPay x Horizon Commerce Setup & Schema Blueprint',
            'timing': 'Debrief Min 0–2',
            'spoken': (
                "Now let's initialize the verified solution environment for CrestPay x Horizon Commerce, our B2B merchant-acquiring and working-capital analytics program. Across this track, CrestPay earns a 2.10% blended take rate on settled Gross Merchandise Volume, while an approved merchant default costs $8,000 against just $240 in missed margin on a false decline—a 33.3x cost asymmetry. This setup cell constructs the deterministic 1,000-merchant, 6,000-order, and 24-month telemetry warehouse.\n\n"
                'From line 1 onward, the setup execution flows cleanly. `_REQUIRED_PKGS` checks seven libraries—`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, and `statsmodels`—via `importlib.util.find_spec(mod) is None`, installing only missing dependencies through `%pip` or `subprocess.check_call`. Next, we import `numpy as np`, `pandas as pd`, `matplotlib.pyplot as plt`, and `seaborn as sns`, set `sns.set_theme(style="whitegrid")`, and define five palette constants (`CRESTPAY_INDIGO`, `HORIZON_AMBER`, `EMERALD_TEAL`, `RISK_CRIMSON`, `MUTED_SLATE`). Calling `load_crestpay_horizon_data(seed=42)` uses `np.random.default_rng(seed)` across `n = 1000` merchants, planting 10 GMV outliers (`outlier_idx`), 4 zero-order merchants (`dormant_merchants`), and 9 missing utilization cells (`nan_idx`).\n\n'
                "Console stdout confirms `merchants=(1000, 16)`, `kyb=(1000, 6)`, `orders=(6000, 7)`, and `monthly=(24, 5)`. Parallel to NovaPay x Apex National Bank's B2C schema, CrestPay mirrors the identical 1,000-entity, 6,000-event, 24-month structure, replacing `cardholders_df` with `merchants_df`, `bureau_snapshot_df` with `kyb_snapshot_df`, `transactions_df` with `orders_df`, and consumer `credit_limit` with B2B `working_cap_limit`.\n\n"
                "Generating everything deterministically in RAM avoids brittle CSV paths and ensures bit-for-bit parity across machines. Now let's run Task 1 to audit all four schemas and enforce our target-leakage firewall."
            ),
            'statements': [
                ('load_crestpay_horizon_data(seed=42)', 'Constructs synthetic B2B acquiring tables deterministically with CrestPay Indigo/Amber/Emerald/Crimson palette.', 'Establishes zero-path dependency across all 7 Solutions notebooks.'),
            ],
            'output_interp': 'Prints merchants=(1000, 16), kyb=(1000, 6), orders=(6000, 7), monthly=(24, 5).',
            'diagram_interp': None,
            'room_check': "Ask: 'What merchant-side column swaps in place of consumer `credit_limit`?' -> `working_cap_limit`!",
            'plot_file': None,
        },
        {
            'target_md_idx': 3, 'code_idx': 4,
            'title': 'Task 1 Solution: Auditing Tables & Enforcing the 12-Feature Leakage Wall',
            'timing': 'Debrief Min 2–6',
            'spoken': (
                "Before we run a single calculation or chart, Task 1 enforces CrestPay's schema governance and look-ahead leakage firewall across all four tables. Our predictive mandates span the CFO's next-quarter GMV forecast (`next_quarter_gmv`), the CRO's merchant loan survival model (`LoanStatus`, balancing $8,000 defaults against $240 missed margins), and the CMO's label-free segmentation (`true_segment`). Letting any future outcome or hidden audit key slip into training inputs would invalidate our models on live underwriting.\n\n"
                "Let's trace the solution cell statement by statement. First, the `for tbl_name, tbl in [...]` loop pairs each string label with its DataFrame—`merchants_df`, `kyb_snapshot_df`, `orders_df`, and `monthly_gmv_df`—and prints aligned names (`{tbl_name:18s}`), `.shape` dimensions, and `list(tbl.columns)` for full schema visibility. Next, `forbidden_cols = {'merchant_id', 'next_quarter_gmv', 'LoanStatus', 'true_segment'}` constructs an explicit Python `set` holding the primary identifier, both supervised targets, and the latent segment truth. We then build `safe_feature_cols = [c for c in merchants_df.columns if c not in forbidden_cols]` for O(1) hash membership filtering, lock exact column count via `assert len(safe_feature_cols) == 12`, and print the final 12 inputs.\n\n"
                "Reading the stdout confirmation, `merchants_df` (`1000 x 16`) narrows cleanly to 12 point-in-time inputs: `owner_age`, `annual_revenue_k`, `seller_tier`, `working_cap_limit`, `credit_line_util_pct`, `tenure_months`, `missed_settlements_12m`, `RiskRating`, `prev_quarter_gmv`, `avg_monthly_gmv`, `total_orders_qtr`, and `intl_sales_pct`. Importantly, `total_orders_qtr` belongs inside the 12 safe predictors because it summarizes trailing Q1 order counts known prior to the Q2 decision cutoff. Parallel to NovaPay consumer cards, CrestPay replicates NovaPay's 16-column structure, swapping `card_tier`, `CreditHistory`, `late_payments_12m`, `GoodBad`, and `true_persona` for `seller_tier`, `RiskRating`, `missed_settlements_12m`, `LoanStatus`, and `true_segment`.\n\n"
                "That `assert len(safe_feature_cols) == 12` statement acts as an automated production gate: if anyone accidentally alters column casing or leaves `true_segment` inside the predictors, execution halts immediately before artificial cross-validation accuracy can fool the team. Next, let's examine Task 2 to quantify CrestPay's unit economics and tier risk concentration."
            ),
            'statements': [
                ("forbidden_cols = {'merchant_id', 'next_quarter_gmv', 'LoanStatus', 'true_segment'}", 'Defines an explicit Python set of target/ID/oracle exclusions before feature assembly.', 'O(1) set exclusion pattern guarantees downstream pipelines can never leak targets.'),
            ],
            'output_interp': 'Displays all 4 schemas and confirms exact 12 leakage-safe predictor names.',
            'diagram_interp': None,
            'room_check': "Ask: 'Notice `total_orders_qtr` is allowed in the 12 safe inputs. Why isn't it leakage?' -> It summarizes Q1 trailing order volume BEFORE the next quarter cutoff.",
            'plot_file': None,
        },
        {
            'target_md_idx': 6, 'code_idx': 7,
            'title': 'Task 2 Solution: $380,952 Break-Even GMV & Tier Asymmetry Risk Hotspot',
            'timing': 'Debrief Min 6–12',
            'spoken': (
                "In Task 2, we translate CrestPay's unit economics into executive dollar terms and pinpoint exactly where credit losses concentrate across Horizon Commerce's four seller tiers. Because CrestPay collects a blended `2.10%` take rate on settled GMV while absorbing `$8,000` on each merchant loan default against just `$240` in foregone fee profit when declining a healthy account, understanding break-even volume and tier asymmetry is essential before choosing modeling thresholds.\n\n"
                "Let's trace every line of the solution code. We initialize `TAKE_RATE, COST_FP, COST_FN = 0.021, 8000.0, 240.0`, divide `COST_FP / TAKE_RATE` to obtain `breakeven_gmv`, compute `asymmetry_ratio = COST_FP / COST_FN`, and benchmark against `avg_q1_gmv = merchants_df['prev_quarter_gmv'].mean()`. Next, we declare `tier_order = ['Horizon Starter', 'Horizon Growth', 'Horizon Pro', 'Horizon Enterprise']` so business hierarchy replaces alphabetical sorting. Inside `merchants_df.groupby('seller_tier').agg(...)`, we aggregate `Merchants=('merchant_id', 'count')`, `Total_GMV=('prev_quarter_gmv', 'sum')`, and `Healthy_Pct=('LoanStatus', 'mean')`, then chain `.reindex(tier_order)`. Finally, we compute `GMV_Share_Pct` as tier GMV over total GMV times 100 and invert `Healthy_Pct` via `((1 - tier_summary['Healthy_Pct']) * 100).round(2)` because `LoanStatus == 1` indicates healthy repayment.\n\n"
                "In the executed numbers, Break-Even GMV equals **`$380,952.38`**, meaning one single `$8,000` charge-off erases the processing margin of **`36.2` average merchants** (`$10,525.87` mean Q1 GMV), creating an exact **`33.3x`** cost asymmetry! Across the four tiers, `Horizon Starter` (`309` merchants, `18.03%` GMV share) suffers a staggering **`49.19%` default rate**, `Horizon Growth` (`361`, `29.50%` share) posts **`30.19%`**, `Horizon Pro` (`182`, `24.13%` share) drops to **`15.38%`**, and `Horizon Enterprise` (`148`, `28.34%` share at `$2.98M`) defaults at just **`1.35%`**. Contrast this with NovaPay consumer banking: Apex's `1.85%` interchange and `$5,000 FP / $150 FN` produced the identical `33.3x` asymmetry (`$270,270.27` break-even, `~70.2` cardholders), with risk peaking at Platinum (`41.57%`) and Classic (`40.29%`) versus Infinite (`6.87%`). CrestPay's B2B gradient from `49.19%` down to `1.35%` is even steeper.\n\n"
                "Proportionally, `Horizon Starter` accounts make up `30.9%` of seller headcount yet only `18.0%` of GMV—chasing raw Starter sign-ups without underwriting controls floods the portfolio with `$8,000` defaults. Now let's inspect Task 3 to see whether 24-month platform GMV growth hid rising portfolio stress over time."
            ),
            'statements': [
                ('breakeven_gmv = 8000.0 / 0.021', 'Divides charge-off loss per missed default by 2.1% platform take rate ($380,952.38).', 'Translates risk loss into top-line GMV scale executives immediately grasp.'),
                ("((1 - tier_summary['Healthy_Pct']) * 100).round(2)", 'Converts binary survival `LoanStatus` mean directly into Default Rate (%) per ordered seller tier.', 'Highlights the sharp risk gradient across Starter (49.19%), Growth (30.19%), Pro (15.38%), and Enterprise (1.35%).'),
            ],
            'output_interp': 'Prints Break-Even GMV=$380,952.38 (~36.2 merchants), 33.3x cost asymmetry, and exact 4-tier breakdown ($1.90M Starter -> $2.98M Enterprise).',
            'diagram_interp': None,
            'room_check': "Ask: 'If Horizon Starter only represents 18.0% of GMV, why does risk management obsess over Starter accounts?' -> Starter accounts make up 30.9% of merchant count and suffer 49.2% defaults—triggering disproportionate $8,000 losses!",
            'plot_file': None,
        },
        {
            'target_md_idx': 9, 'code_idx': 10,
            'title': 'Task 3 Solution: +34.64% Macro Growth Trend & Dual-Axis Executive Visual',
            'timing': 'Debrief Min 12–18',
            'spoken': (
                "Task 3 evaluates CrestPay's 24-month platform expansion alongside seller-tier credit quality. Under our `2.10%` blended take rate and `33.3x` (`$8,000` vs `$240`) default asymmetry, rising top-line GMV can easily mask portfolio credit erosion unless we inspect dollar growth and default rates on paired axes.\n\n"
                "Let's trace the code step by step. `gmv_m = monthly_gmv_df['total_platform_gmv'].to_numpy() / 1e6` scales monthly GMV into millions, and `(gmv_m[-1] - gmv_m[0]) / gmv_m[0] * 100` computes 24-month growth. Because `np.polyfit` requires numeric x-coordinates rather than `'2025-01'` strings, we build `x_t = np.arange(len(monthly_gmv_df))` (`0..23`) and call `np.polyfit(x_t, gmv_m, deg=1)` to fit OLS `slope` and `intercept`. Next, `tier_def` computes `(1 - LoanStatus.mean()) * 100` reindexed to `tier_order`. On `plt.subplots(1, 2, figsize=(12.5, 4.2))`, `axes[0]` plots `gmv_m` (`CRESTPAY_INDIGO`, `marker='o', markersize=4`) and `slope * x_t + intercept` (`'--'`, `HORIZON_AMBER`), rotates `x_t[::4]` ticks `20` degrees, and attaches `ax_r = axes[0].twinx()` to overlay `default_rate_pct` (`':'`, `RISK_CRIMSON`). On `axes[1]`, we draw color-coded bars (`[RISK_CRIMSON, HORIZON_AMBER, MUTED_SLATE, EMERALD_TEAL]`), place labels at `val + 0.8`, add `+ 8` y-headroom, and call `plt.tight_layout()`, `plt.savefig('mod1_crestpay_exec.png', dpi=150)`, and `plt.show()`.\n\n"
                'Printed stdout confirms **`+34.64%` GMV growth** (`$4.13M` to `$5.56M`) along a **`+$0.0566M` (`+$56.6K`) per-month** OLS trendline, while monthly default rate rose from **`2.13%` to `3.28%`** (`3.30%` peak). Parallel to NovaPay consumer cards (`+34.63%`, `$3.16M` to `$4.25M`): adding `twinx()` keeps `2.1%–3.3%` rates from flattening near zero on a `$5M` axis and exposes steady credit creep.\n\n'
                "Across `mod1_crestpay_exec.png` from left to right, Left (`CrestPay Monthly GMV vs. Default Rate (2025-2026)`): the solid indigo line dips mid-2025 (`~$3.85M`), surges toward `$4.99M`, softens mid-2026, and finishes at `$5.56M` above the dashed amber OLS line (`~$3.93M` to `~$5.23M`), while the dotted crimson default line climbs steadily on the right axis. Right (`Default Rate (%) by Seller Tier`): crimson `Starter` (`49.2%`), amber `Growth` (`30.2%`), slate `Pro` (`15.4%`), and emerald `Enterprise` (`1.4%`) step down dramatically, bridging directly into Task 4's order mix and CRISP-DM framing."
            ),
            'statements': [
                ('np.polyfit(x_t, gmv_m, deg=1) & ax_r = axes[0].twinx()', 'Extracts exact monthly GMV slope (+$56.6K/mo) and pairs dollar growth against % default rate on dual Y-axes.', 'Paired cleanly with Panel 2 color-coded Seller Tier Default Rate bars.'),
            ],
            'output_interp': 'Prints +34.64% growth, +$0.0566M/mo slope, and saves mod1_crestpay_exec.png.',
            'diagram_interp': "Left ('CrestPay Monthly GMV vs. Default Rate 2025-2026'): Indigo solid line climbs seasonally from ~$3.9M toward ~$5.4M across the Amber dashed OLS trendline while the dotted Crimson default line trends upward on the right axis. Right ('Default Rate % by Seller Tier'): Dramatic staircase drop from Crimson Starter (49.2%), Amber Growth (30.2%), Slate Pro (15.4%) down to Emerald Enterprise (1.4%).",
            'room_check': "Ask: 'Why shouldn't default rate % and GMV ($M) share a single unscaled Y-axis?' -> Values around 2.5–3.5% become an invisible flat zero line next to $5M GMV.",
            'plot_file': '01_Solutions_CrestPay_Horizon_Blueprint__C10_0.png',
        },
        {
            'target_md_idx': 12, 'code_idx': 13,
            'title': 'Task 4 Solution: Marketplace GMV Mix & CRISP-DM Task Framing Check',
            'timing': 'Debrief Min 18–22',
            'spoken': (
                "Task 4 finishes our Module 1 blueprint by auditing Horizon Commerce's 6,000 Q1 order-level transactions and locking in the exact CRISP-DM problem taxonomy across all four business questions. Because cross-border orders earn CrestPay `2.85%` compared to `1.95%` on domestic checkouts—blending into our `2.10%` portfolio take rate—knowing category ticket sizes and international mix shapes both CFO revenue projections and CMO growth strategy.\n\n"
                "Follow the code line by line. First, `intl_share_pct = orders_df['is_intl_buyer'].mean() * 100` leverages a classic Pandas shortcut: taking `.mean()` of a binary `0/1` flag yields the exact proportion of `1`s. Next, we group `orders_df` by `'category'` with `as_index=False`, run `.agg(Orders=('order_id', 'count'), Total_GMV=('order_amount', 'sum'), Avg_Ticket=('order_amount', 'mean'))`, sort descending via `.sort_values('Total_GMV', ascending=False)`, and round to 2 decimals. We print `intl_share_pct` and `cat_rank.to_string(index=False)` cleanly without index clutter, then construct `task_map` mapping `'Q1_Top_Category'`, `'Q2_Next_Qtr_GMV'`, `'Q3_Loan_Default'`, and `'Q4_Natural_Personas'` to their exact analytical paradigms and print each mapping.\n\n"
                'In the executed output, cross-border buyers drive **`21.03%`** of all `6,000` Q1 orders (`$1,482,552.31` total Q1 order GMV). `Electronics` ranks `#1` in total GMV at **`$611,796.05`** (`1,490` orders, `$410.60` average ticket), while `B2B Supplies` holds the fewest orders (`585`) yet claims **`#2` in GMV (`$303,386.93`)** thanks to the highest single-order ticket of **`$518.61`**—followed by `Home & Garden` (`$225,731.74`), `Apparel` (`$144,511.29`), `Digital Goods` (`$108,633.67`), and `Health & Beauty` (`$88,492.63`). Parallel to NovaPay consumer cards: cross-border share there was `14.22%`, and everyday `Groceries` led category volume (`$131.6K`) on small swipes—whereas CrestPay sees nearly 50% more cross-border share (`21.03%`) and high-ticket B2B wholesale invoices.\n\n'
                'With `task_map` verifying our four-way litmus test—`Descriptive` for past category rankings, `Supervised Regression` for continuous `next_quarter_gmv`, `Supervised Classification` for binary `LoanStatus`, and `Unsupervised Clustering` for label-free merchant personas—our Module 1 foundation is locked in. Next, we move into Module 2 to build type-safe Python pricing functions, NumPy array aggregations, relational joins, and multi-panel diagnostic charts.'
            ),
            'statements': [
                ("orders_df.groupby('category', as_index=False).agg(...).sort_values('Total_GMV', ascending=False)", 'Computes multi-metric category leaderboard ranked by Q1 GMV dollars.', 'Confirms Electronics #1 revenue while B2B Supplies commands highest single-order ticket ($518.61).'),
            ],
            'output_interp': 'Reports 21.03% intl share, 6 ordered verticals, and verified 4-question task_map.',
            'diagram_interp': None,
            'room_check': "Ask: 'Which vertical has the smallest order count (585) yet ranks #2 in Total GMV ($303.4K)?' -> B2B Supplies thanks to $518.61 average order ticket!",
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/02_Solutions_Python_NumPy_Pandas_Viz.ipynb': [
        {
            'target_md_idx': 1, 'code_idx': 2,
            'title': 'CrestPay Engineering Solution Setup',
            'timing': 'Debrief Min 0–2',
            'spoken': (
                'Welcome to Module 2 Solutions for CrestPay x Horizon Commerce. Here we translate core Python, NumPy, Pandas, and Seaborn engineering primitives directly onto our B2B merchant-acquiring environment, where fees average `2.10%` of GMV and asymmetric `$8,000` default vs `$240` missed-margin stakes (`33.3x`) require airtight data pipelines with zero silent row drops or runtime key crashes.\n\n'
                'Let\'s verify what this Setup cell runs from top to bottom. It scans `_REQUIRED_PKGS` using `importlib.util.find_spec(mod) is None` to avoid slow reinstalls when libraries exist, imports `numpy`, `pandas`, `matplotlib.pyplot`, and `seaborn`, sets `sns.set_theme(style="whitegrid")`, and registers CrestPay\'s five color constants (`CRESTPAY_INDIGO`, `HORIZON_AMBER`, `EMERALD_TEAL`, `RISK_CRIMSON`, and `MUTED_SLATE`). Calling `load_crestpay_horizon_data(seed=42)` instantiates an isolated `np.random.default_rng(42)` generator producing all four relational tables in memory with the exact planted 4 dormant merchants, 9 KYB missing cells, and 10 flash-sale GMV spikes.\n\n'
                "The output confirms `merchants=(1000, 16)`, `kyb=(1000, 6)`, `orders=(6000, 7)`, and `monthly=(24, 5)`. Compared with NovaPay x Apex National Bank's Module 2 setup, our 1,000 merchants and 6,000 orders replicate the identical engineering traps—four dormant IDs and nine `NaN` utilization cells—so every defensive Python pattern transfers directly between consumer cards and B2B merchant acquiring.\n\n"
                "Once those four table dimensions print cleanly, we are ready for Task 1, where we encapsulate CrestPay's fee schedule and credit-line utilization banding inside type-hinted functions."
            ),
            'statements': [
                ('load_crestpay_horizon_data(seed=42)', 'Generates synchronized CrestPay tables deterministically.', 'Establishes reproducible starting point.'),
            ],
            'output_interp': 'Prints merchants=(1000, 16), kyb=(1000, 6), orders=(6000, 7), monthly=(24, 5).',
            'diagram_interp': None,
            'room_check': 'Check environment loaded cleanly.',
            'plot_file': None,
        },
        {
            'target_md_idx': 3, 'code_idx': 4,
            'title': 'Task 1 Solution: Typed Pricing Function & Utilization Risk Banding',
            'timing': 'Debrief Min 2–7',
            'spoken': (
                'Task 1 builds two production-ready Python functions for CrestPay Merchant Operations: a tiered fee calculator (`estimate_crestpay_fee`) and a credit-line stress classifier (`util_risk_band`). Hardcoding fee math or risk cutoffs repeatedly inside notebooks causes silent drift and runtime failures when new seller tiers arrive—so centralizing business rules in defensive, type-hinted helpers keeps revenue and risk calculations consistent.\n\n'
                "In execution order, each statement builds the B2B pricing engine: `def estimate_crestpay_fee(gmv_usd: float, tier: str, is_intl: bool = False) -> float:` declares explicit parameter types, a default boolean `is_intl=False`, and a `float` return type. Inside, `rates` maps `'Horizon Starter': 0.0175`, `'Horizon Growth': 0.0195`, `'Horizon Pro': 0.0215`, and `'Horizon Enterprise': 0.0240`. Calling `rates.get(tier, 0.0185)` guarantees safe fallback instead of raising a fatal `KeyError` on an unknown tier, while the inline ternary `+(0.0090 if is_intl else 0.0)` adds 90 basis points for international buyers before `round(..., 2)`. Next, `util_risk_band(util_pct: float) -> str` tests `util_pct >= 75.0` strictly BEFORE `>= 40.0` so maxed-out merchants do not get misclassified as `'Elevated'`. Finally, `sub = merchants_df.head(6)` pairs aligned columns inside `enumerate(zip(...), start=1)`, printing domestic and international fees alongside each risk label.\n\n"
                "Across the six printed merchants, `CREST-10001` (`Horizon Starter`, `$7,748.66` GMV, `79.81%` util) yields **`$135.60`** domestic vs **`$205.34`** international (`High Stress`); `CREST-10002` (`Pro`, `$9,522.47`, `40.71%`) yields **`$204.73`** / **`$290.44`** (`Elevated`); `CREST-10004` (`Starter`, `78.83%`) hits `High Stress`; and `CREST-10005` (`Horizon Enterprise`, `$19,824.50`, `29.93%`) yields **`$475.79`** domestic (`2.40%`) vs **`$654.21`** international (`3.30%`, `Healthy`). Contrast this with NovaPay's `calculate_novapay_interchange()`: Apex's rates ran `1.45%–2.25%` plus `0.85%` cross-border (`APEX-10005` Infinite yielded `$182.54` domestic / `$251.49` cross-border), whereas CrestPay's higher B2B ticket sizes and `1.75%–2.40% + 0.90%` structure generate larger per-account fee pools.\n\n"
                'Cleanly, `enumerate(..., start=1)` eliminates off-by-one manual index counters and `.get()` prevents batch scoring crashes on unseen tier strings. Next, Task 2 moves from scalar functions into NumPy array attributes, error trapping, and quarterly matrix reshaping.'
            ),
            'statements': [
                ('rates.get(tier, 0.0185) + (0.0090 if is_intl else 0.0)', 'Computes rounded domestic vs. international merchant processing fees defensively.', 'Handles unseen tier strings cleanly without KeyError.'),
                ('enumerate(zip(...), start=1)', 'Pairs aligned columns across the first 6 merchants with 1-based numbering.', 'Prints formatted table cleanly aligned via f-string field widths.'),
            ],
            'output_interp': 'Displays CREST-10001..10006 fees (e.g., CREST-10001 Starter $135.60 Dom / $205.34 Intl | High Stress; CREST-10005 Enterprise $475.79 Dom / $654.21 Intl | Healthy).',
            'diagram_interp': None,
            'room_check': "Ask: 'On CREST-10005 (Enterprise), why did DomFee equal $475.79?' -> Enterprise base rate is 2.40%, jumping to 3.30% on international buyers!",
            'plot_file': None,
        },
        {
            'target_md_idx': 6, 'code_idx': 7,
            'title': 'Task 2 Solution: Array Inspection, Attribute Error Trap, .reshape(4,3) & np.resize()',
            'timing': 'Debrief Min 7–13',
            'spoken': (
                "Task 2 drills into NumPy's internal `ndarray` design so Treasury and Finance analysts can roll monthly platform GMV up to quarterly totals cleanly without corrupting source series or falling into Python syntax traps. When reporting CrestPay's `2.10%` take-rate revenue across 2025, even a subtle dimension mismatch or silent tiling bug can misstate quarterly budgets by millions.\n\n"
                "Let's trace each statement carefully. First, `gmv_2025 = monthly_gmv_df['total_platform_gmv'].iloc[:12].to_numpy()` extracts the 12 months of 2025 into a contiguous 1D `ndarray`, and the f-string inspects four metadata attributes—`.shape`, `.ndim`, `.dtype`, and `.size` (no parentheses!)—alongside the standalone function `np.size(gmv_2025)`. Next, `_ = gmv_2025.size()` sits inside an explicit `try / except TypeError as err:` block to prove why adding parentheses to `.size` fails. We then call `qtr_mat = gmv_2025.reshape(4, 3)` to arrange 12 months into 4 quarterly rows by 3 monthly columns, sum horizontally across months via `qtr_mat.sum(axis=1) / 1e6` rounded to 3 decimals, verify `gmv_2025.shape` remains `(12,)`, and contrast `.reshape()` with `np.resize(np.array([10, 20, 30]), (2, 3))`.\n\n"
                "In the exact output: `shape=(12,)`, `ndim=1`, `dtype=float64`, `size=12`, and `np.size=12`, followed by the trapped error `TypeError: 'int' object is not callable`. Summing `qtr_mat` along `axis=1` yields 2025 quarterly totals of **`[12.465, 12.081, 12.135, 13.911]` `$M`**—clearly exposing a Q4 holiday surge (`$13.911M` vs `$12.081M` in Q2)—while `gmv_2025.shape` stays safely `(12,)`, and `np.resize` cyclically repeats `[10, 20, 30]` into two identical rows `[[10, 20, 30], [10, 20, 30]]`. Compared with NovaPay: Apex's 2025 quarterly spend ran `$9.64M` Q1 to `$10.48M` Q4 (`12` months reshaped identically via `.reshape(4, 3).sum(axis=1)`).\n\n"
                "This calculation demonstrates a vital safety rule: if a production feed ever sent 13 months instead of 12, `.reshape(4, 3)` immediately raises a `ValueError` and stops the pipeline, whereas `np.resize(..., (4, 3))` would silently drop month 13—or silently repeat elements when stretched! Now let's move to Task 3 to uncover relational merge data loss and compound risk filtering."
            ),
            'statements': [
                ('gmv_2025.reshape(4, 3).sum(axis=1) / 1e6', 'Groups 12 contiguous 2025 months into 4 rows x 3 months summing row-wise across axis=1 into $M.', 'Reveals clear Q4 seasonal commerce spike ($13.911M) cleanly.'),
                ('np.resize(np.array([10, 20, 30]), (2, 3))', "Contrasts cyclic element repetition against reshape's strict size-matching enforcement.", 'Remember `.reshape()` raises ValueError on mismatched counts (safer!), whereas `np.resize()` silently repeats elements.'),
            ],
            'output_interp': 'Logs attributes `(12,) ndim=1 float64 size=12`, trapped TypeError on `.size()`, 2025 quarters `[12.465, 12.081, 12.135, 13.911]`, and cyclic `[[10,20,30],[10,20,30]]`.',
            'diagram_interp': None,
            'room_check': "Ask: 'Suppose your 1D monthly vector had 13 months instead of 12—what happens if you run `.reshape(4, 3)` vs. `np.resize(..., (4, 3))`?' -> Reshape throws an immediate ValueError saving you; np.resize silently truncates month 13!",
            'plot_file': None,
        },
        {
            'target_md_idx': 9, 'code_idx': 10,
            'title': 'Task 3 Solution: Inner Join Loss (996) -> Left Recovery (1,000) & Dormant ID Set',
            'timing': 'Debrief Min 13–19',
            'spoken': (
                "Task 3 tackles one of the quietest, costliest bugs in banking data engineering: silent row deletion during table merges. When combining CrestPay's 1,000-merchant master table with 6,000 Q1 order logs, dropping dormant accounts corrupts reactivation outreach, while failing to audit missing KYB feeds or stressed delinquencies exposes the portfolio to `$8,000` default hits.\n\n"
                "Follow every line of code in order. First, `ord_agg = orders_df.groupby('merchant_id', as_index=False).agg(ord_cnt=('order_id', 'count'), ord_gmv=('order_amount', 'sum'))` collapses 6,000 individual orders to one row per transacting merchant. Next, we compare `merged_inner = pd.merge(..., how='inner')` directly against `merged_left = pd.merge(..., how='left').fillna({'ord_cnt': 0, 'ord_gmv': 0.0})`, keeping all master merchants and explicitly turning unmatched `NaN` counts and dollars into zeros. To pinpoint exactly who vanished in the inner merge, `dormant_ids = sorted(set(merchants_df['merchant_id']) - set(orders_df['merchant_id']))` performs O(1) hash set subtraction. We then chain `.isnull().sum().sum()` and `.isnull().sum().to_dict()` on `kyb_snapshot_df`, and finish with a parenthesized compound filter `(merchants_df['credit_line_util_pct'] > 65) & (merchants_df['missed_settlements_12m'] >= 2)` inside `.loc[...]`.\n\n"
                "In the printed results, `merged_inner` drops silently from `1,000` rows to **`996`**—losing 4 merchants without a single warning! `merged_left` restores all **`1,000`** rows, and our set difference isolates the exact four zero-order dormant accounts: **`['CREST-10142', 'CREST-10389', 'CREST-10615', 'CREST-10894']`**. Meanwhile, `kyb_snapshot_df` confirms exactly **`9` missing cells** (all inside `credit_line_util_pct`), and the compound filter flags **`104` severely stressed merchants** (`util > 65%` and `>= 2` missed settlements). Compared with NovaPay: Apex suffered the exact same `1,000 -> 996` inner-join drop (losing 4 dormant cardholders like `APEX-10168`) and `9` missing bureau utilization records.\n\n"
                "Two essential coding habits safeguard this merge: omitting `.fillna(0)` after `how='left'` leaves `NaN` counts that poison order-ticket divisions in Module 4, and omitting parentheses around `(cond1) & (cond2)` crashes Python because bitwise `&` binds tighter than `>`. Next, Task 4 brings all four tables' distributions alive inside a 2x2 Seaborn visual grid."
            ),
            'statements': [
                ("set(merchants_df['merchant_id']) - set(orders_df['merchant_id'])", 'Uses O(1) hash subtraction to pinpoint exact 4 zero-order merchants omitted by inner joins.', 'Matches the exact 4-row discrepancy across joins.'),
                ("pd.merge(..., how='left').fillna({'ord_cnt': 0, 'ord_gmv': 0.0})", 'Preserves all 1,000 rows while replacing post-join unmatched NaNs with meaningful zeros.', 'Prevents downstream NaNs inside order ratio math.'),
            ],
            'output_interp': 'Reports Inner=996 vs Left=1,000, 4 exact dormant CREST IDs, 9 credit_line_util_pct nulls, and 104 compound high-stress merchants.',
            'diagram_interp': None,
            'room_check': "Ask: 'If you didn't follow `how='left'` with `.fillna(0)`, what happens later in Module 4 when dividing GMV by `ord_cnt`?' -> NaNs propagate through derived ratio features.",
            'plot_file': None,
        },
        {
            'target_md_idx': 12, 'code_idx': 13,
            'title': 'Task 4 Solution: 2x2 Seaborn Diagnostic Visual Suite',
            'timing': 'Debrief Min 19–25',
            'spoken': (
                'Task 4 assembles four core Seaborn chart families inside a single `2 x 2` Matplotlib subplot layout so executives can inspect linear revenue-to-GMV scaling, outlier spikes, tier averages, and credit-line utilization default separation simultaneously. Choosing the right geometry per statistical question—and isolating extreme spikes from core scatter plots—keeps visual diagnostics honest and legible.\n\n'
                "Throughout the plotting script, formatting locks consistency. We lock `tier_order = ['Horizon Starter', 'Horizon Growth', 'Horizon Pro', 'Horizon Enterprise']` and create `core_m = merchants_df[merchants_df['prev_quarter_gmv'] < 35000]` exclusively for the scatter plot so the 10 flash-sale spikes do not crush the main merchant bands. After creating `fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.0))`, `[0, 0]` calls `sns.scatterplot` on `core_m` (`annual_revenue_k` vs `prev_quarter_gmv`, `hue='seller_tier', hue_order=tier_order, alpha=0.65`). `[0, 1]` runs `sns.boxplot` on full unfiltered `merchants_df` (`flierprops=dict(marker='o', markerfacecolor=RISK_CRIMSON, markersize=5)`) with 15-degree x-ticks so outliers stand out clearly. `[1, 0]` plots `sns.barplot(..., hue='seller_tier', legend=False, errorbar=None)` using modern `errorbar=None` instead of deprecated `ci=None`. Finally, `[1, 1]` plots `sns.histplot(data=merchants_df, x='credit_line_util_pct', hue='LoanStatus', kde=True, bins=20)`, followed by `plt.tight_layout()`, `plt.savefig('mod2_crestpay_viz_grid.png', dpi=150)`, and `plt.show()`.\n\n"
                "The output renders and saves `mod2_crestpay_viz_grid.png` (`1350 x 900`). Parallel to NovaPay consumer banking, while NovaPay's utilization KDE peaked near `~20%` for Good accounts vs `~78%` for Bad and its spend outliers spanned `$19.5K–$30.3K`, CrestPay shows an even cleaner structural split between SMB and Enterprise revenue bands alongside flash GMV anomalies stretching from `$44.4K` to `$63.8K`.\n\n"
                'Move clockwise around all four panels of `mod2_crestpay_viz_grid.png`. Top-Left (`1. Scatter`) reveals ascending diagonal clouds from blue Starter (`$70K–$170K` rev, `$3K–$8.5K` GMV) and orange/green Growth-Pro (`$170K–$300K`, `$7K–$12.5K`) to a separate red Enterprise cluster (`$330K–$540K`, `$17K–$23K`). Top-Right (`2. Boxplot`) raises tier medians cleanly while crimson flier dots pinpoint all 10 flash GMV spikes (`$44K–$64K`) across every tier. Bottom-Left (`3. Barplot`) confirms mean Q1 GMV rises from `~$6.1K` (Starter) to `~$20.2K` (Enterprise). Bottom-Right (`4. Histplot+KDE`) sorts numeric `LoanStatus` ascending (`0` steel-blue, `1` peach-orange), showing orange Healthy density concentrated between `5%` and `45%` utilization while blue Default density surges across `70%–95%` (crossing over around `~60%`)—a reminder to pass explicit `{0: RISK_CRIMSON, 1: EMERALD_TEAL}` colors in executive decks as we move into Module 3 statistics.'
            ),
            'statements': [
                ('sns.scatterplot / boxplot / barplot(errorbar=None) / histplot(kde=True)', 'Pairs four purpose-built Seaborn primitives across a 2x2 grid saved as mod2_crestpay_viz_grid.png.', 'Demonstrates scale discipline: core filter `< 35000` on Scatter vs unfiltered raw outliers on Boxplot.'),
            ],
            'output_interp': 'Renders and saves mod2_crestpay_viz_grid.png (1350 x 900).',
            'diagram_interp': 'Top-Left Scatter: Strong linear diagonal bands separating Starter ($3K–$8.5K), Growth/Pro ($7K–$12.5K), and Enterprise ($17K–$23K GMV). Top-Right Boxplot: Tier boxes rise cleanly across tiers while crimson outlier dots expose flash GMV spikes ($44K–$64K) across all tiers. Bottom-Left Barplot: Mean Q1 GMV climbs sharply from Starter (~$6.1K) to Enterprise (~$20.2K). Bottom-Right Histplot+KDE: Orange Healthy (1) mass concentrates between 5% and 45% utilization, whereas Blue Default (0) spikes sharply across 75%–95% utilization.',
            'room_check': "Ask: 'Notice on Bottom-Right Histplot why `LoanStatus=0` (Default) uses blue while `1` (Healthy) uses orange?' -> Seaborn assigns palette order sorted ascending on numeric 0, 1! Always pass an explicit `{0: RISK_CRIMSON, 1: EMERALD_TEAL}` palette dict in executive decks!",
            'plot_file': '02_Solutions_Python_NumPy_Pandas_Viz__C13_0.png',
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb': [
        {
            'target_md_idx': 1, 'code_idx': 2,
            'title': 'CrestPay Descriptive Statistics Solution Setup',
            'timing': 'Debrief Min 0–2',
            'spoken': (
                "Welcome to Module 3 Solutions, where we audit CrestPay x Horizon Commerce's portfolio statistics mathematically. Under a `2.10%` blended take rate and `$8,000` vs `$240` (`33.3x`) default asymmetry, confusing an outlier-inflated average with a typical merchant's GMV—or overlooking a subtle standard deviation denominator mismatch—distorts both CFO revenue budgets and CRO risk rules.\n\n"
                'From line 1 onward, the Setup cell executes deterministically. First, `_REQUIRED_PKGS` checks all seven core libraries—`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, and `statsmodels`—via `importlib.util.find_spec(mod) is None` so preinstalled kernels skip redundant installs. Next, we import `numpy as np`, `pandas as pd`, `matplotlib.pyplot as plt`, and `seaborn as sns`, activate `sns.set_theme(style="whitegrid")`, and define our five CrestPay palette hex constants (`CRESTPAY_INDIGO`, `HORIZON_AMBER`, `EMERALD_TEAL`, `RISK_CRIMSON`, `MUTED_SLATE`). Calling `load_crestpay_horizon_data(seed=42)` seeds `np.random.default_rng(42)` across 1,000 merchants, embedding the 10 `$44.4K–$63.8K` flash-sale spikes and 6,000 order tickets, and the final statement imports `from scipy import stats`.\n\n'
                "Console stdout confirms `merchants=(1000, 16)`, `kyb=(1000, 6)`, `orders=(6000, 7)`, and `monthly=(24, 5)`. Just as NovaPay's Module 3 lab examined 10 spend outliers (`$19.5K–$30.3K`) alongside skewed transaction swipes, CrestPay places those exact statistical distortion tests directly onto B2B merchant GMV and order amounts.\n\n"
                'With SciPy loaded and all 1,000 merchants synchronized, we turn to Task 1 to quantify exactly how much those 10 top-1% anomalies pull Mean GMV above Median GMV.'
            ),
            'statements': [
                ('load_crestpay_horizon_data(seed=42)', 'Generates deterministic 1,000 merchant and 6,000 order records.', 'Baseline reproducibility setup.'),
            ],
            'output_interp': 'Prints merchants=(1000, 16), kyb=(1000, 6), orders=(6000, 7), monthly=(24, 5).',
            'diagram_interp': None,
            'room_check': 'Proceed to Task 1 once printed.',
            'plot_file': None,
        },
        {
            'target_md_idx': 3, 'code_idx': 4,
            'title': 'Task 1 Solution: Mean (+$1,827 Over Median) & Mode Extraction',
            'timing': 'Debrief Min 2–6',
            'spoken': (
                "Task 1 measures central tendency sensitivity across CrestPay's trailing Q1 merchant volume (`prev_quarter_gmv`). When reporting typical merchant performance or projecting `2.10%` take-rate revenue per seller, a tiny cluster of flash-sale volume spikes can pull the arithmetic mean far away from the middle merchant.\n\n"
                "Let's trace the solution code statement by statement. First, `s_all = merchants_df['prev_quarter_gmv']` captures all 1,000 accounts, while `s_core = s_all[s_all < 35000]` filters out the 10 extreme flash-sale outliers above `$35,000`, leaving the `990` core merchants. Next, we compute `full_mean, full_med` and `core_mean, core_med` using `.mean()` and `.median()`, printing both dollar gaps (`full_mean - full_med`) and relative percentage divergence `((full_mean / full_med) - 1) * 100`. Finally, we extract the modal `seller_tier` and modal `missed_settlements_12m` by chaining `.mode().iloc[0]`—indexing `[0]` explicitly because Pandas `.mode()` returns a Series rather than a scalar in case of multimodal ties.\n\n"
                "In the printed comparison, on the Full Portfolio (`n=1,000`), Mean GMV equals **`$10,525.87`** versus Median GMV **`$8,698.88`**, a massive **`+$1,826.99` (`+21.0%`)** positive gap! Removing just the 10 spikes in Core Portfolio (`n=990`) pulls Mean down by **`$438.31`** (`$10,525.87 -> $10,087.56`), whereas Median nudges by merely **`$82.38`** (`$8,698.88 -> $8,616.50`), with modes confirming `Horizon Growth` (`361` merchants) and `0` missed settlements. Parallel to NovaPay consumer cards, Apex's Full Mean (`$3,850.91`) sat `+29.9%` above Median (`$2,963.57`), and stripping 10 spikes shifted Mean `-$206.63` vs Median `-$21.05` while `NovaPay Platinum` led modal count (`332`). Even in CrestPay's core, the bimodal Enterprise cluster (`$18K–$23K`) still holds Mean `+$1,471.06` above Median.\n\n"
                "As an operational standard, report Median when setting 'typical merchant' commercial targets, and reserve Mean strictly for aggregate dollar pool rollups (`1,000 x Mean = $10.53M`). Next, Task 2 audits portfolio dispersion, the `ddof=1` trap, and tail kurtosis."
            ),
            'statements': [
                ('s_all.mean() vs s_all.median() & mode().iloc[0]', 'Quantifies extreme sensitivity of arithmetic mean to top-1% GMV outliers while extracting Horizon Growth and 0 misses modes.', "Illustrates why median GMV benchmarks 'typical merchant' activity far more accurately."),
            ],
            'output_interp': 'Prints Full (+21.0% gap) vs Core GMV metrics plus Horizon Growth and 0 missed settlements modes.',
            'diagram_interp': None,
            'room_check': "Ask: 'Why is Core Median ($8,617) still noticeably below Core Mean ($10,088)?' -> Even without flash spikes, the bimodal cluster of high-volume Enterprise merchants ($18k–$24k) pulls the core mean rightward!",
            'plot_file': None,
        },
        {
            'target_md_idx': 6, 'code_idx': 7,
            'title': 'Task 2 Solution: Dispersion, ddof=1 Parity (26.7072) & Kurtosis Table',
            'timing': 'Debrief Min 6–12',
            'spoken': (
                'Task 2 audits how tightly merchant metrics cluster around their centers and resolves a subtle statistical mismatch between Pandas and NumPy standard deviations. Across risk modeling and CFO forecasting, measuring unit-free spread (`CV%`) and excess tail weight (`kurtosis`) tells us which features require Winsorization before linear modeling.\n\n'
                "Let's examine each line cleanly. We extract `util = merchants_df['credit_line_util_pct']`, calculate Interquartile Range `iqr_val = util.quantile(0.75) - util.quantile(0.25)`, and print `Range` (`max - min`), `IQR`, and Coefficient of Variation `(util.std() / util.mean()) * 100`. Next, we contrast `util.std()` directly against `np.std(util.to_numpy())` and `np.std(util.to_numpy(), ddof=1)` to demonstrate Bessel's `(n - 1)` degrees-of-freedom correction. Finally, we build `shape_tbl` calling `.skew()` and `.kurtosis()` (Pandas Fisher excess kurtosis, where a Normal bell curve equals `0.0`) across `owner_age`, `credit_line_util_pct`, `prev_quarter_gmv`, and `orders_df['order_amount']` rounded to 3 decimals.\n\n"
                "Decode the printed outputs carefully: `credit_line_util_pct` spans a **`91.99%`** Range, **`50.89%`** middle-half IQR, and **`65.91%`** CV. Crucially, Pandas `std(ddof=1)` reports **`26.7072`**, whereas NumPy's default `ddof=0` understates sample dispersion at **`26.6938`** until `ddof=1` is passed explicitly (`26.7072`)! In `shape_tbl`, `owner_age` (`skew = 0.102`, `kurtosis = -0.381`) looks near-Normal; `credit_line_util_pct` (`skew = 0.516`, `kurtosis = -1.033`) is platykurtic (broad and flat); `order_amount` hits `skew = 2.347, kurtosis = 7.714`; and `prev_quarter_gmv` erupts to **`skew = 2.947` and `Excess_Kurtosis = +15.040`**! Compared with NovaPay: Apex utilization showed `ddof=1` `27.4735` vs `ddof=0` `27.4597` (`CV = 77.43%`), while NovaPay `prev_quarter_spend` posted `skew = 2.515 / kurtosis = 11.594` and swipe `txn_amount` hit `3.617 / 23.461`.\n\n"
                "That `+15.040` excess kurtosis on unclipped `prev_quarter_gmv` is an explicit warning siren for linear regression: extreme squared deviations will drag OLS slopes off target unless winsorized. Next, let's see in Task 3 how those exact 10 spikes shatter Pearson correlation compared with Spearman rank correlation."
            ),
            'statements': [
                ('np.std(util.to_numpy(), ddof=1) & .skew() / .kurtosis()', 'Reconciles sample dispersion math cleanly and compares shape moments across merchant features and orders.', 'Highlights severe leptokurtic tail weight (+15.04) in unclipped merchant GMV.'),
            ],
            'output_interp': 'Prints Range=91.99%, IQR=50.89%, CV=65.91%, ddof parity, and 4-column Skew/Kurtosis audit.',
            'diagram_interp': None,
            'room_check': "Ask: 'Between `owner_age` (+0.102 skew) and `order_amount` (+2.347 skew), which benefits from Median summary?' -> `order_amount`!",
            'plot_file': None,
        },
        {
            'target_md_idx': 9, 'code_idx': 10,
            'title': 'Task 3 Solution: Outlier Crushing Pearson (-0.118) vs. Spearman Stability + Visual',
            'timing': 'Debrief Min 12–18',
            'spoken': (
                'Task 3 tests linear Pearson correlation (`r`) against rank-based Spearman correlation (`rho`) when measuring quarter-over-quarter GMV persistence (`prev_quarter_gmv` vs `next_quarter_gmv`). Because CFO revenue planning relies on Q1 GMV predicting Q2 GMV, discovering how severely just 1% of uncleaned outliers break Pearson covariance saves models from silent distortion.\n\n'
                "Line by line through this script, First, `core_sub = merchants_df[merchants_df['prev_quarter_gmv'] < 35000]` separates the 990 core sellers from the 10 spikes. We call `.corr(..., method='pearson')` and `.corr(..., method='spearman')` on both `merchants_df` (`r_all`, `rho_all`) and `core_sub` (`r_core`, `rho_core`), printing exact changes `r_core - r_all` and `rho_core - rho_all`. Next, `fig, axes = plt.subplots(1, 2, figsize=(11.5, 3.8))` creates two side-by-side axes: `axes[0]` calls `sns.histplot` with explicit `$3,000` bin edges (`np.arange(0, 72000, 3000)`), `kde=True`, and `RISK_CRIMSON`, overlaying dashed black Mean and solid `EMERALD_TEAL` Median vertical lines; `axes[1]` plots core scatter in `CRESTPAY_INDIGO` (`alpha=0.5, s=16`), saving `mod3_crestpay_skew.png` at `dpi=150`.\n\n"
                'In those console results, across all 1,000 merchants, Pearson collapses to **`r = 0.8757`** solely because of the 10 `$44.4K–$63.8K` spikes, whereas Spearman holds rock steady at **`rho = 0.9725`**. Remove those 10 rows and Pearson jumps **`+0.1180`** right back to **`r = 0.9937`**, while Spearman moves by a negligible **`-0.0002`** (`0.9723`)! Parallel to NovaPay consumer cards: outliers pulled Apex Pearson down from `0.9718` to `0.7656` (`+0.2062` hit) while Spearman stayed stable at `0.9151`. Both portfolios confirm why Spearman is our safest first-pass signal detector.\n\n'
                "Now inspect both panels of `mod3_crestpay_skew.png`. On the left (`Q1 GMV Right-Skewed Tail (10 Outliers)`), the crimson histogram and KDE reveal CrestPay's bimodal core—a primary `$3K–$12K` SME cluster and a secondary `$18K–$24K` Enterprise cluster—with the solid emerald teal Median (`$8,699`) clearly left of the dashed black Mean (`$10,526`) and tiny flat outlier bars trailing out past `$60K`. On the right (`Core Q1 vs Q2 GMV (Pearson r=0.994)`), indigo points form a razor-tight 45-degree linear progression across the SME (`$3K–$13K`) and Enterprise (`$17K–$23K`) clusters separated by the natural `$13K–$17K` tier gap—bridging cleanly to Task 4's full correlation matrix."
            ),
            'statements': [
                ("merchants_df[...].corr('pearson' vs 'spearman') + 2-panel skew visual", 'Contrasts rank robustness against raw covariance distortion and renders bimodal tail histogram + core linear scatter.', 'Saves mod3_crestpay_skew.png cleanly.'),
            ],
            'output_interp': 'Prints Full r=0.8757/rho=0.9725 vs Core r=0.9937/rho=0.9723 (+0.1180 rescue) and renders mod3_crestpay_skew.png.',
            'diagram_interp': "Left ('Q1 GMV Right-Skewed Tail (10 Outliers)'): Crimson histogram reveals a bimodal business core ($3K–$12K SME cluster and ~$18K–$23K Enterprise cluster) with solid Teal Median ($8,699) left of dashed Black Mean ($10,526) plus rare anomaly bars tailing out to $64K. Right ('Core Q1 vs Q2 GMV Pearson r=0.994'): Crisp 45-degree linear progression across two tightly packed SME and Enterprise merchant clusters.",
            'room_check': "Ask: 'On Panel 2, why is there an empty gap between $13,000 and $17,000 Q1 GMV?' -> Horizon Starter/Growth/Pro tiers sit below $14K while Enterprise merchants start around $17.5K—real multi-segment business structure!",
            'plot_file': '03_Solutions_Descriptive_Stats_Portfolio__C10_0.png',
        },
        {
            'target_md_idx': 12, 'code_idx': 13,
            'title': 'Task 4 Solution: Lower-Triangle Heatmap & Collinearity (r=0.96) Preview',
            'timing': 'Debrief Min 18–24',
            'spoken': (
                'Task 4 completes Module 3 by scanning the entire 10-feature CrestPay correlation matrix for two executive objectives: isolating which factors drive merchant loan survival (`LoanStatus`) versus default, and flagging severe predictor collinearity (`r >= 0.96`) before we enter regression modeling in Module 5.\n\n'
                "Follow every statement in order. We list the 10 numeric and target columns in `corr_cols` and compute `corr_mat = merchants_df[corr_cols].corr(method='pearson')`. Next, `assert corr_mat.min().min() >= -1.0 - 1e-12 and corr_mat.max().max() <= 1.0 + 1e-12` validates mathematically that no numerical bug breaks `[-1, +1]` bounds. To extract top risk drivers without returning `'LoanStatus'` itself (`1.00`), we write `drivers = corr_mat['LoanStatus'].drop('LoanStatus')` before calling `.idxmax()` and `.idxmin()`. For visualization, `mask = np.triu(np.ones_like(corr_mat, dtype=bool), k=1)` masks only the redundant upper triangle (`k=1` keeps the diagonal `1.00` visible!), and `sns.heatmap(..., mask=mask, annot=True, fmt='.2f', cmap='RdBu_r', vmin=-1, vmax=1, center=0)` draws a symmetric diverging map on `(9.5, 7.2)`, saved as `mod3_crestpay_heatmap.png`.\n\n"
                "In the printed driver rankings, the strongest positive healthy correlate is **`working_cap_limit` (`+0.3564`)**, followed closely by `annual_revenue_k` (`+0.35`), while the strongest negative default driver is **`credit_line_util_pct` (`-0.5507`)**, followed by `missed_settlements_12m` (`-0.46`). Parallel to NovaPay consumer cards, Apex's top positive driver was `credit_limit` (`+0.3625`) and top negative driver was `credit_utilization_pct` (`-0.5590`), proving nearly identical behavioral credit drivers across B2B and consumer lending.\n\n"
                "Across the lower-triangle `RdBu_r` heatmap (`mod3_crestpay_heatmap.png`), correlation structure stands out clearly. Glowing crimson `+0.96` connects `annual_revenue_k` directly to `working_cap_limit` (a preview of Module 5 VIF inflation!) and connects `working_cap_limit` to `next_quarter_gmv` (`+0.95` for `annual_revenue_k`), while strong red `+0.88` and `+0.89` link `prev_quarter_gmv` and `intl_sales_pct` to Q2 GMV. Along the bottom `LoanStatus` row, cool blue tiles `-0.55` (`credit_line_util_pct`) and `-0.46` (`missed_settlements_12m`) signal merchant credit stress—setting up Module 4's data repair and feature engineering."
            ),
            'statements': [
                ('assert bounds [-1, +1] & np.triu(..., k=1) heatmap', 'Validates correlation math, drops upper redundant mirror, and isolates strongest positive/negative LoanStatus drivers.', 'Saves mod3_crestpay_heatmap.png.'),
            ],
            'output_interp': 'Confirms Strongest Healthy Driver = working_cap_limit (+0.3564), Default Driver = credit_line_util_pct (-0.5507), and saves heatmap.',
            'diagram_interp': 'Lower-triangle 10x10 RdBu_r heatmap (`-1.0` to `+1.0`): Glowing crimson `+0.96` connects `annual_revenue_k` and `working_cap_limit`; bright red `+0.88`/`+0.89` link `prev_quarter_gmv` & `intl_sales_pct` to `next_quarter_gmv`; cool blue `-0.55` and `-0.46` along bottom row highlight `credit_line_util_pct` and `missed_settlements_12m` suppressing `LoanStatus`.',
            'room_check': "Ask: 'Why is `annual_revenue_k` vs `working_cap_limit` showing r = +0.96 a warning light for Module 5 OLS?' -> High predictor collinearity inflates standard errors and VIF > 10!",
            'plot_file': '03_Solutions_Descriptive_Stats_Portfolio__C13_0.png',
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/04_Solutions_Diagnostic_EDA_FeatureEng.ipynb': [
        {
            'target_md_idx': 1, 'code_idx': 2,
            'title': 'CrestPay EDA & Feature Engineering Setup',
            'timing': 'Debrief Min 0–2',
            'spoken': (
                'Welcome to Module 4 Solutions, covering CRISP-DM Data Preparation for CrestPay x Horizon Commerce. Before fitting a single regression or default model under our `2.10%` blended take rate and `$8,000` vs `$240` (`33.3x`) risk economics, we must repair 9 missing KYB records, cap the 10 flash-sale GMV outliers without harming Enterprise VIPs, validate `RiskRating` encoding, engineer domain stress ratios, and seal our train/test split against data leakage.\n\n'
                'From top to bottom, the Setup cell initializes the workspace cleanly. `_REQUIRED_PKGS` checks seven libraries—`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, and `statsmodels`—with `importlib.util.find_spec(mod) is None` before installing any missing package, imports `numpy as np`, `pandas as pd`, `matplotlib.pyplot as plt`, and `seaborn as sns`, applies `sns.set_theme(style="whitegrid")`, and registers our five CrestPay palette constants (`CRESTPAY_INDIGO`, `HORIZON_AMBER`, `EMERALD_TEAL`, `RISK_CRIMSON`, `MUTED_SLATE`). Running `load_crestpay_horizon_data(seed=42)` uses `np.random.default_rng(42)` to build clean ground-truth `merchants_df` alongside flawed `kyb_snapshot_df` carrying 9 deliberate MCAR `NaN`s inside `credit_line_util_pct`. The bottom four imports pull in `chi2_contingency` (`scipy.stats`), `SimpleImputer` (`sklearn.impute`), `train_test_split` (`sklearn.model_selection`), and `StandardScaler` plus `MinMaxScaler` (`sklearn.preprocessing`).\n\n'
                "Console stdout confirms `merchants=(1000, 16)`, `kyb=(1000, 6)`, `orders=(6000, 7)`, and `monthly=(24, 5)`. Just like NovaPay's `bureau_snapshot_df`, keeping uncorrupted `merchants_df` alongside flawed `kyb_snapshot_df` enables exact A/B accuracy benchmarking against ground truth.\n\n"
                "With Scikit-Learn preprocessing and SciPy contingency tests ready in memory, let's dive into Task 1 to evaluate missingness strategies and `SimpleImputer`."
            ),
            'statements': [
                ('load_crestpay_horizon_data(seed=42) & sklearn preprocessing', 'Builds deterministic 1,000-merchant dataset with 9 injected KYB NaNs.', 'Sets baseline for imputation comparison.'),
            ],
            'output_interp': 'Prints merchants=(1000, 16), kyb=(1000, 6), orders=(6000, 7), monthly=(24, 5).',
            'diagram_interp': None,
            'room_check': 'Confirm Setup executes cleanly.',
            'plot_file': None,
        },
        {
            'target_md_idx': 3, 'code_idx': 4,
            'title': 'Task 1 Solution: KYB Missingness Benchmark & SimpleImputer(add_indicator=True)',
            'timing': 'Debrief Min 2–7',
            'spoken': (
                'Task 1 benchmarks missing-value repair on `kyb_snapshot_df`, where `9` merchants (`0.9%`) lack a `credit_line_util_pct` bureau pull. Blindly dropping rows discards active accounts, while zero-filling falsely classifies unverified sellers as `0%` leveraged—putting `$8,000` per default directly at risk.\n\n'
                "Let's trace every line in order. Leaving raw `kyb_snapshot_df` untouched, we construct three independent copies: `df_drop = kyb_snapshot_df.dropna()`, `df_mean` filled via `.mean()`, and `df_med` filled via `.median()`. Next, we instantiate `imp = SimpleImputer(strategy='median', add_indicator=True)` and execute `imp_out = imp.fit_transform(kyb_snapshot_df[['credit_line_util_pct']])`. Double brackets pass the mandatory 2D array, while `add_indicator=True` outputs two columns: `imp_out[:, 0]` holds the imputed utilization percentages and `imp_out[:, 1]` holds a `0/1` missingness indicator. We compile a 4-row `tbl` comparing row counts, Mean, Median, and Std against `merchants_df` ground truth and inspect `imp.statistics_[0]`, flag counts, and remaining nulls.\n\n"
                "In the printed table, Ground Truth (`n=1,000`) sits at Mean `40.522%`, Median `36.745%`, Std `26.707`. Dropping rows shrinks volume to `n=991`. Mean Imputation fills all 9 holes with `40.567%`, shifting the distribution Median upward by **`+0.40 percentage points` to `37.145%`** because right-skewed mean exceeds median! By contrast, **Median Imputation retains all `1,000` rows AND preserves exact Median `36.750%`**! `SimpleImputer` learns `36.75%`, records **`missing_flags=9`**, and leaves **`nulls_after=0`**. Compared with NovaPay: Apex's bureau utilization (`median = 26.83%` vs `mean = 35.58%`) suffered a similar `+0.50pp` median bias under Mean Imputation (`26.68% -> 27.18%`).\n\n"
                "Critically, `add_indicator=True` protects credit underwriting: when a missing bureau pull signals thin-file risk rather than random noise, preserving that binary missingness flag lets downstream models learn from the gap itself. Next, let's examine Task 2 to shield `Horizon Enterprise` VIPs from pooled outlier fences."
            ),
            'statements': [
                ("SimpleImputer(strategy='median', add_indicator=True)", 'Imputes 36.75% learned median while appending a 0/1 indicator flag preserving missingness telemetry.', 'Confirm missing_flags==9 and nulls_after==0.'),
            ],
            'output_interp': 'Prints Ground Truth vs Drop 9 vs Mean vs Median table and confirms learned median=36.75%, flags=9, nulls=0.',
            'diagram_interp': None,
            'room_check': "Ask: 'Why did Mean Imputation shift the Median up to 37.145%?' -> Replacing 9 holes with a higher average (`40.57%`) pushes the middle observation upward.",
            'plot_file': None,
        },
        {
            'target_md_idx': 6, 'code_idx': 7,
            'title': 'Task 2 Solution: Tukey Trap (132 Enterprise False Positives!) vs. P99 Cap + Boxplots',
            'timing': 'Debrief Min 7–13',
            'spoken': (
                "Task 2 exposes why naive pooled outlier automation can devastate a B2B commercial portfolio. Importantly, `Horizon Enterprise` accounts generate `28.34%` of CrestPay's GMV at just a `1.35%` default rate—so accidentally clipping or deleting legitimate Enterprise merchants destroys massive `2.10%` take-rate revenue while barely helping risk.\n\n"
                "Let's inspect the code line by line. Copying `eda_df = merchants_df.copy()`, we extract `g = eda_df['prev_quarter_gmv']`, compute `q1, q3 = g.quantile(0.25), g.quantile(0.75)`, calculate the pooled `tukey_fence = q3 + 1.5 * (q3 - q1)`, and compute `p99 = g.quantile(0.99)`. Calling `eda_df['prev_gmv_clean'] = g.clip(upper=p99)` writes capped values into a fresh column so raw `prev_quarter_gmv` retains full lineage. We count false Enterprise flags via `((eda_df['seller_tier'] == 'Horizon Enterprise') & (g > tukey_fence)).sum()`, then construct `fig, axes = plt.subplots(1, 2, figsize=(11.5, 3.8))` plotting horizontal `sns.boxplot` panels (`RISK_CRIMSON` vs `EMERALD_TEAL`) with vertical dashed `tukey_fence` and `p99` reference lines, saving `mod4_crestpay_winsorize.png`.\n\n"
                "In the resulting printout, the pooled Tukey Fence lands at **`$18,286.85`**, flagging **`205` rows—including `132` out of `148` legitimate `Horizon Enterprise` VIPs** (`89.2%` of the entire top tier)! Why? Because 670 Starter and Growth merchants pull global `Q3` downward. Switching to **P99 Winsorization (`$23,020.98`)** surgically caps only the 10 `$44.4K–$63.8K` flash spikes while preserving all `1,000` merchants and every Enterprise VIP intact. Compared with NovaPay: Apex's pooled Tukey fence (`$7,763.49`) similarly misfired on `167` high-spend accounts (mostly NovaPay Infinite VIPs), rescued cleanly by P99 capping (`$13,899.10`).\n\n"
                "Across both panels of `mod4_crestpay_winsorize.png`, On the left (`Raw Q1 GMV (10 Flash Spikes)`), the crimson IQR box sits crushed left of `$11K` while the dashed black `Tukey $18,287` line slices directly through the dense Enterprise cluster (`$18.3K–$23K`) and 10 isolated anomaly circles trail out past `$60K`. On the right (`P99 Winsorized GMV (VIPs Safe)`), the emerald teal boxplot expands legibly across `$2.5K–$23K` (`~$6K–$11K` IQR, `~$8.7K` median, `~$18.3K` upper whisker), with every legitimate Enterprise circle safely inside the dashed `P99 $23,021` boundary—bridging directly into Task 3's bureau rating test."
            ),
            'statements': [
                ("((eda_df['seller_tier'] == 'Horizon Enterprise') & (g > tukey_fence)).sum()", 'Audits exact damage of global pooled fences against high-tier merchants (132 false flags!).', 'Replaced cleanly by `.clip(upper=g.quantile(0.99))` writing `prev_gmv_clean`.'),
            ],
            'output_interp': 'Reports Tukey=$18,286.85 (205 flags, 132 Enterprise VIPs!) vs P99=$23,020.98 across all 1,000 rows; saves mod4_crestpay_winsorize.png.',
            'diagram_interp': "Left ('Raw Q1 GMV (10 Flash Spikes)'): Crimson boxplot box sits squashed left of $11K while the black dashed Tukey line at $18,287 cuts straight into dense Enterprise dots and 10 extreme anomalies jump out to $64K. Right ('P99 Winsorized GMV (VIPs Safe)'): Emerald teal boxplot expands cleanly across $6K–$11K IQR with Enterprise observations safely inside the dashed P99 boundary at $23,021.",
            'room_check': "Ask: 'Why did the right boxplot still show black dots between $18.3K and $23K?' -> Those are normal boxplot flier markers past pooled Q3+1.5*IQR representing the legitimate Horizon Enterprise merchant tier!",
            'plot_file': '04_Solutions_Diagnostic_EDA_FeatureEng__C7_0.png',
        },
        {
            'target_md_idx': 9, 'code_idx': 10,
            'title': 'Task 3 Solution: RiskRating Contingency Test (Chi2=162.42, V=0.403)',
            'timing': 'Debrief Min 13–19',
            'spoken': (
                "Task 3 evaluates whether CrestPay's external KYB bureau code `RiskRating` (`B10` through `B14`) carries genuine statistical separation for predicting `LoanStatus`, and determines whether underwriting models should encode those ratings as sequential integers or One-Hot categories.\n\n"
                "In execution order, each statement computes exact contingency counts. First, `ct_counts = pd.crosstab(eda_df['RiskRating'], eda_df['LoanStatus'])` builds the raw `5 x 2` integer frequency table across `B10–B14`, while `ct_rates = pd.crosstab(..., normalize='index') * 100` normalizes each row horizontally into default and healthy percentages, renamed `'Default_Pct (0)'` and `'Healthy_Pct (1)'`. Critically, we pass **`ct_counts`**—never percentage-normalized `ct_rates`, which destroys Chi-Square sample-size weighting!—into `chi2, p_val, dof, _ = chi2_contingency(ct_counts)`. We then compute scale-free Cramer's V via `np.sqrt(chi2 / (len(eda_df) * (min(ct_counts.shape) - 1)))` (`min(shape) - 1 = 1`) and print the formatted rates and test statistics.\n\n"
                "Across `B10–B14`, the executed separation shows strong monotonic signal: thin-file `B10` (`42` merchants) survives at just **`19.05%` Healthy** (`80.95%` default!), `B11` (`120` merchants) jumps to **`52.50%`**, `B12` (`299`) reaches **`62.88%`**, `B13` (`231`) hits **`69.70%`**, and established `B14` (`308` merchants) surges to **`93.83%` Healthy** (just `6.17%` default!). Formal testing produces **`chi2 = 162.42`** (`dof = 4`, `p = 4.43e-34`) and **`Cramer's V = 0.403`**—indicating strong practical separation. Parallel to NovaPay's bureau `CreditHistory` (`A30–A34`): NovaPay climbed from `44.12%` (`A30`) to `80.98%` (`A34`) with `chi2 = 38.53` (`p = 8.70e-08`) and `Cramer's V = 0.196`. CrestPay's `RiskRating` posts over double NovaPay's Cramer's V (`0.403` vs `0.196`).\n\n"
                'Quantitatively, One-Hot Encoding is mandatory here: survival gains jump irregularly (`+33.45pp`, `+10.38pp`, `+6.82pp`, `+24.13pp`), so integer-coding `B10..B14` as `0..4` would bake distorted linear spacing into regression models. Next, Task 4 pairs One-Hot Encoding with ratio engineering and leak-free scaling.'
            ),
            'statements': [
                ("pd.crosstab(..., normalize='index') * 100 & chi2_contingency(ct_counts)", "Computes both row survival rates and formal count-based Chi-Square + Cramer's V.", 'Confirms huge structural predictive separation across RiskRating.'),
            ],
            'output_interp': "Prints B10..B14 rates (19.05% to 93.83%), Chi2=162.42 (dof=4, p=4.43e-34), and Cramer's V=0.403.",
            'diagram_interp': None,
            'room_check': "Ask: 'Compare Cramer's V = 0.403 (CrestPay) vs 0.196 (NovaPay): which credit bureau code carries stronger default separation?' -> CrestPay's RiskRating explains noticeably more relative variance!",
            'plot_file': None,
        },
        {
            'target_md_idx': 12, 'code_idx': 13,
            'title': 'Task 4 Solution: Safe Dormant Ratio Guard, (1000x17) Matrix & Leak-Free Split',
            'timing': 'Debrief Min 19–25',
            'spoken': (
                'Task 4 completes our CRISP-DM Data Preparation pipeline by engineering three domain liquidity ratios, constructing the exact `(1000, 17)` encoded feature matrix, and enforcing strict train-only scaling so holdout data never leaks into model statistics before Modules 5 through 7.\n\n'
                "Let's inspect the code line by line. First, we engineer `util_rev_stress` (`credit_line_util_pct / annual_revenue_k`), `gmv_to_limit_ratio` (`prev_gmv_clean / working_cap_limit`), and `avg_order_ticket` (`prev_gmv_clean / np.maximum(eda_df['total_orders_qtr'], 1)`). Importantly, `np.maximum(..., 1)`: without that floor guard, the 4 dormant zero-order merchants (`CREST-10142`, `CREST-10389`, `CREST-10615`, `CREST-10894`) would generate `inf` division-by-zero errors! Next, we print ratio correlations against `LoanStatus`, combine `10` numeric features (`num_cols`) with `2` categorical features (`seller_tier`, `RiskRating`) via `pd.get_dummies(..., columns=cat_cols, drop_first=True, dtype=int)` (`drop_first=True` avoids the Dummy Variable Trap; `dtype=int` returns clean `0/1` integers instead of booleans), and lock `(1000, 17)` with `assert encoded_df.shape == (1000, 17)`. Finally, `train_test_split(..., test_size=0.20, random_state=42, stratify=eda_df['LoanStatus'])` splits FIRST before fitting `StandardScaler` (`sc`) and `MinMaxScaler` (`mm`) strictly on `X_tr[num_cols]` (`fit_transform`) and applying `.transform(X_te[num_cols])`.\n\n"
                "The output metrics confirm predictive lift: engineered **`util_rev_stress` reaches `r = -0.5780`** against `LoanStatus`, beating every single raw feature (`credit_line_util_pct = -0.5507`), while `gmv_to_limit_ratio` records `-0.2479` and `avg_order_ticket` `+0.2435`. Matrix dimensions verify `(1000, 17)` (`10` numeric + `3` tier dummies + `4` RiskRating dummies), and training scalers confirm `mean~0`, `std~1`, and `[0.0, 1.0]` bounds cleanly. Compared with NovaPay: Apex's `utilization_income_stress` similarly hit `r = -0.5473` and produced an exact `(1000, 17)` matrix.\n\n"
                "One subtle modeling caution closes Module 4: dividing existing features like `util_rev_stress` introduces nonlinear collinearity, so we always audit VIF alongside cross-validation. With our clean, leak-free matrix ready, let's launch Module 5 to build the CFO's Q2 GMV forecasting models."
            ),
            'statements': [
                ("eda_df['prev_gmv_clean'] / np.maximum(eda_df['total_orders_qtr'], 1)", 'Eliminates ZeroDivisionError across 4 dormant accounts when engineering ticket average.', 'Notice engineered `util_rev_stress` reaches r = -0.5780 correlation with LoanStatus!'),
                ('assert encoded_df.shape == (1000, 17) + fit_transform(X_tr) -> transform(X_te)', 'Verifies exact encoded column structure and proves zero holdout data leaks into scaling stats.', 'Checks mean~0, std~1 and min=0, max=1 strictly on training slice.'),
            ],
            'output_interp': 'Prints engineered ratio correlations (`util_rev_stress = -0.5780`), verified `(1000, 17)` matrix, and Train-only scaler verification.',
            'diagram_interp': None,
            'room_check': "Ask: 'Why shouldn't `util_rev_stress` (`r = -0.578`) replace `credit_line_util_pct` silently without checking VIF in Module 5?' -> Dividing existing features induces nonlinear collinearity; evaluate via VIF & CV together!",
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/05_Solutions_GMV_Forecasting_Regression.ipynb': [
        {
            'target_md_idx': 1, 'code_idx': 2,
            'title': 'CrestPay GMV Forecasting Solution Setup',
            'timing': 'Debrief Min 0–2',
            'spoken': (
                "Welcome to Module 5 Solutions, addressing the CFO's core mandate: forecasting each merchant's `next_quarter_gmv` so Treasury can budget CrestPay's `2.10%` blended take-rate revenue accurately. Every dollar of forecast variance flows into quarterly revenue planning, so establishing a strict holdout split and Winsorized predictors upfront keeps every regression model benchmarked fairly.\n\n"
                'From top to bottom, the Setup cell locks reproducibility. `_REQUIRED_PKGS` checks our seven libraries—`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, and `statsmodels`—via `importlib.util.find_spec(mod) is None`, sets `sns.set_theme(style="whitegrid")` alongside our five CrestPay palette constants, loads our 1,000-merchant dataset via `load_crestpay_horizon_data(seed=42)`, and imports `statsmodels.api as sm`, `variance_inflation_factor`, `train_test_split`, `StandardScaler`, `Pipeline`, `LinearRegression`, `RidgeCV`, `LassoCV`, `ElasticNetCV`, plus five error metrics (`r2_score`, `mean_absolute_error`, `mean_squared_error`, `mean_absolute_percentage_error`, `max_error`). Next, we copy `reg_df = merchants_df.copy()`, cap the 10 flash-sale spikes via `.clip(upper=reg_df[\'prev_quarter_gmv\'].quantile(0.99))` into `prev_gmv_clean` (`$23,020.98`), and partition `train_test_split(reg_df, test_size=0.20, random_state=42)` so every model evaluates on identical holdout accounts.\n\n'
                'Stdout confirms `Train=800`, `Test=200`, and **`min(next_quarter_gmv)=$3,247.73`**. Parallel to NovaPay consumer cards (`min(next_quarter_spend) = $570.39`): because every CrestPay merchant processes over `$3,247` in Q2, `MAPE` denominators stay strictly positive and numerically stable across all 1,000 sellers.\n\n'
                'With our identical 800/200 holdout benchmark locked and outliers capped at P99, we evaluate Task 1 to compare Simple Linear Regression against a 6-feature Multiple Linear Regression baseline.'
            ),
            'statements': [
                ('train_test_split(reg_df, test_size=0.20, random_state=42)', 'Locks exact 800/200 merchant evaluation benchmark cleanly.', 'Guarantees zero MAPE division hazards.'),
            ],
            'output_interp': 'Prints Train=800, Test=200, min next_quarter_gmv=$3,247.73.',
            'diagram_interp': None,
            'room_check': 'Verify Setup finishes before Task 1.',
            'plot_file': None,
        },
        {
            'target_md_idx': 3, 'code_idx': 4,
            'title': 'Task 1 Solution: Simple LR (R2=0.9853) vs. Multiple LR (R2=0.9877, RMSE=$678)',
            'timing': 'Debrief Min 2–6',
            'spoken': (
                "Task 1 establishes our CFO forecasting baselines on identical `200` holdout merchants, testing whether trailing Q1 GMV alone suffices or whether working-capital capacity, annual revenue, international sales mix, missed settlements, and merchant tenure materially tighten dollar forecast precision across CrestPay's `2.10%` revenue base.\n\n"
                "Line by line through the code, the full pipeline unfolds cleanly: Helper `reg_metrics(name, y_true, y_pred)` computes five standardized holdout diagnostics: `Test_R2` (`r2_score`), `MAE_USD` (`mean_absolute_error`), `RMSE_USD` (`np.sqrt(mean_squared_error(...))`—because modern Scikit-Learn dropped `squared=False`), `MAPE_Pct` (`* 100`), and `MaxErr_USD` (`max_error`). We define `base_feats = ['prev_gmv_clean', 'annual_revenue_k', 'working_cap_limit', 'intl_sales_pct', 'missed_settlements_12m', 'tenure_months']`. Importantly, double brackets on `slr = LinearRegression().fit(train_df[['prev_gmv_clean']], train_df['next_quarter_gmv'])`—passing a 1D Series instead of a 2D `(800, 1)` DataFrame crashes Scikit-Learn! We then fit `mlr` strictly on `train_df[base_feats]`, score both models on `test_df`, and print `results_t1.to_string(index=False)`.\n\n"
                'In the two-row benchmark, Simple LR (`1 feat`) already reaches **`Test_R2 = 0.9853`**, `MAE = $591.26`, `RMSE = $740.48`, `MAPE = 6.51%`, and `MaxErr = $2,266.88`. Moving to Multiple LR (`6 feats`) lifts `Test_R2` to **`0.9877`** and improves every metric simultaneously: `MAE` falls to **`$549.78`**, **`RMSE` drops `-$62.13` to `$678.35`**, `MAPE` tightens to **`6.11%`**, and worst single-merchant miss shrinks by **`$370.43`** down to **`$1,896.45`**—improving `2.10%` take-rate visibility on large accounts! Contrast this with NovaPay consumer cards: Apex Simple LR scored only `R2 = 0.7643` (`RMSE = $1,578.21, MaxErr = $13,900.79`) before 6-feature MLR cut RMSE nearly in half to `$809.16` (`R2 = 0.9380`). B2B merchant GMV is far stickier quarter-to-quarter (`r = 0.994` core) than discretionary card spend.\n\n'
                "While Scikit-Learn's `LinearRegression` benchmarks holdout error cleanly, it omits `p`-values and collinearity diagnostics. Let's advance to Task 2 to inspect `statsmodels` OLS inference and expose an extreme `VIF > 18,000` shock."
            ),
            'statements': [
                ('reg_metrics() across SLR & MLR', 'Reports R2, MAE, RMSE, MAPE%, and Max Error cleanly on identical 200 test merchants.', 'Shows consistent error improvement across every diagnostic metric simultaneously.'),
            ],
            'output_interp': 'Outputs 2-row Task 1 table (`RMSE $740.48 -> $678.35`, `MaxErr $2,267 -> $1,896`).',
            'diagram_interp': None,
            'room_check': "Ask: 'Why is Simple LR R2 already 0.9853 on CrestPay vs 0.7643 on Apex?' -> B2B merchant GMV persistence (`r=0.994` core) is much tighter than consumer discretionary card spend!",
            'plot_file': None,
        },
        {
            'target_md_idx': 6, 'code_idx': 7,
            'title': 'Task 2 Solution: Clean OLS Inference (Adj R2=0.9895) vs. VIF=18,670 Explosion!',
            'timing': 'Debrief Min 6–13',
            'spoken': (
                'Task 2 switches from Scikit-Learn to `statsmodels` to verify whether every clean predictor earns genuine statistical significance (`p < 0.05`) and to audit what happens to Variance Inflation Factors (`VIF`) when an almost-exact redundant twin (`avg_monthly_gmv`) joins the regression alongside `prev_gmv_clean`.\n\n'
                "Follow both blocks closely. First, `X_sm_clean = sm.add_constant(train_df[base_feats])` prepends a constant `1.0` column named `'const'`—critical because `sm.OLS()` omits an intercept by default, forcing slopes through `(0, 0)` unless `add_constant` is called! Fitting `ols_clean = sm.OLS(train_df['next_quarter_gmv'], X_sm_clean).fit()`, we print `params`, `tvalues`, `pvalues`, and `rsquared_adj`. Next, we append `['avg_monthly_gmv', 'owner_age', 'credit_line_util_pct']` into 9-feature `collinear_feats`, call `sm.add_constant(...)`, and loop `variance_inflation_factor(X_sm_col.values, i + 1)`—using `i + 1` specifically to skip column `0` (`'const'`)—before sorting descending by VIF.\n\n"
                "Across both diagnostic tables, In Table 1 (`Adjusted R2 = 0.9895`), all 6 clean features hit **`p = 0.0000`**: every `$1` of prior Q1 GMV carries forward **`+$0.8650`** (`t = 52.57`), each missed ACH settlement drains **`-$266.96`** (`t = -9.06`), `+1%` international mix adds **`+$20.23`**, and each tenure month adds `+$7.15`. Now look at Table 2: injecting `avg_monthly_gmv` detonates **`prev_gmv_clean` VIF = `18,670.43`** and **`avg_monthly_gmv` VIF = `18,646.19`** (`1 - 1/18670 = 99.995%` linear redundancy since Q1 GMV ≈ `3 x avg_monthly_gmv`!), while `working_cap_limit` (`18.56`) and `annual_revenue_k` (`15.34`) also breach `VIF > 10` due to their `r = 0.96` correlation. Compared with NovaPay: Apex's `avg_monthly_spend` triggered `VIF = 15.19` (`credit_limit = 8.90`); CrestPay's tighter monthly relationship explodes VIF past `18,600`!\n\n"
                "Clearly, `owner_age` (`VIF = 1.01`) and `tenure_months` (`1.02`) remain completely orthogonal while the GMV twins destabilize the covariance matrix. Now let's watch Task 3 pit OLS against Ridge, Lasso, and ElasticNet on this exact collinear matrix."
            ),
            'statements': [
                ("sm.OLS(train_df['next_quarter_gmv'], sm.add_constant(...)).fit()", 'Recovers exact partial dollar slopes and p=0.0000 significance across 6 clean merchant drivers.', 'Note clean coefs hold intuitive signs until exact collinear twins enter.'),
                ('variance_inflation_factor(X_sm_col.values, i + 1)', 'Exposes catastrophic 18,670 VIF when including prev_gmv_clean + avg_monthly_gmv simultaneously.', 'Textbook demonstration of near-singular covariance matrices.'),
            ],
            'output_interp': 'Prints 6 clean features (all p=0.0000, Adj R2=0.9895) followed by VIF table peaking at 18,670.43.',
            'diagram_interp': None,
            'room_check': "Quiz: 'With VIF = 18,670 on `prev_gmv_clean`, roughly what R2 do the other 8 features achieve predicting `prev_gmv_clean`?' -> `1 - (1/18670) = 99.995%`!",
            'plot_file': None,
        },
        {
            'target_md_idx': 9, 'code_idx': 10,
            'title': 'Task 3 Solution: OLS Sign Inversion vs. Lasso Zeroing Redundant avg_monthly_gmv!',
            'timing': 'Debrief Min 13–20',
            'spoken': (
                'Task 3 demonstrates the regularization payoff on our `9`-feature `VIF = 18,670` specification. When unregularized OLS confronts near-identical predictors, coefficients can explode in opposite directions to cancel each other out—destroying business credibility even when holdout R2 looks fine. Here we test whether `RidgeCV`, `LassoCV`, and `ElasticNetCV` restore clean, trustworthy feature weights.\n\n'
                "Let's trace every statement in order. First, `alphas = np.logspace(-2, 3, 40)` generates 40 log-spaced penalties from `0.01` to `1,000.0`, while `X_tr_f, X_te_f, y_tr_f, y_te_f` slice `collinear_feats` and `next_quarter_gmv`. Every model sits inside `Pipeline([('sc', StandardScaler()), ('m', ...)])`: fitting `StandardScaler()` strictly inside each 5-fold CV split puts all predictors on z-score units so large-dollar limits and small-number ages face fair penalties without holdout leakage. We benchmark `LinearRegression()`, `RidgeCV(alphas=alphas, cv=5)`, `LassoCV(alphas=alphas, cv=5, random_state=42, max_iter=10000)`, and `ElasticNetCV(l1_ratio=[0.2, 0.5, 0.9], ..., max_iter=10000)`, recording `reg_metrics` and extracting standardized weights via `.named_steps['m'].coef_` (note coordinate descent emits expected duality-gap convergence warnings along ElasticNet's small-alpha grid).\n\n"
                'In Table 1, all four models hold `Test_R2 ≈ 0.9877`, with **`Lasso (L1)` (`alpha = 6.61`) winning lowest holdout `RMSE = $677.10`** (`MAE = $548.48, MAPE = 6.10%`). Now stare at Table 2 (`STANDARDIZED COEFFICIENTS`): under `VIF = 18,670`, unregularized **OLS slams `prev_gmv_clean = +$7,738.18` and flips `avg_monthly_gmv` violently negative to `-$2,879.50`**—claiming higher monthly GMV lowers next-quarter volume! Ridge `L2` stabilizes both (`+$4,534.87` and `+$320.45`), while **Lasso `L1` prunes redundant `avg_monthly_gmv` cleanly to `0.00`** and assigns sensible positive weights across `prev_gmv_clean` (`+$4,858.50`), `working_cap_limit` (`+$551.33`), `annual_revenue_k` (`+$551.20`), and `intl_sales_pct` (`+$361.86`). Contrast with NovaPay: on Apex (`VIF = 15.19`), Lasso (`alpha = 11.94`, `RMSE = $447.43`) pruned weak features (`tenure_months`, `age`, `credit_utilization_pct`) to `0.00`; on CrestPay (`VIF = 18,670`), Lasso eliminates the redundant `avg_monthly_gmv` twin directly!\n\n'
                "Imagine presenting OLS's `-$2,879.50` coefficient to a CFO—Lasso eliminates that collinearity illusion while winning holdout accuracy. Next, Task 4 checks Lasso's residual behavior and totals CrestPay's `2.10%` take-rate revenue."
            ),
            'statements': [
                ("Pipeline([('sc', StandardScaler()), ('m', RidgeCV/LassoCV/ElasticNetCV)])", 'Exposes unregularized OLS sign flipping under collinearity and demonstrates L1 sparsity removing `avg_monthly_gmv` (`0.00`).', 'Wins overall holdout RMSE ($677.10) across all 4 models.'),
            ],
            'output_interp': 'Outputs 4-model Holdout Benchmark (RMSE=$677.10 Lasso) and standardized weight table proving OLS (-2,879.50) vs Lasso (0.00).',
            'diagram_interp': None,
            'room_check': "Ask: 'If someone showed an executive OLS predicting that higher monthly GMV *hurts* next-quarter GMV by -$2,879/SD, what happened?' -> Classic collinearity cancellation with `prev_gmv_clean`!",
            'plot_file': None,
        },
        {
            'target_md_idx': 12, 'code_idx': 13,
            'title': 'Task 4 Solution: Lasso Residual Check & +0.417% Take-Rate Portfolio Accuracy',
            'timing': 'Debrief Min 20–26',
            'spoken': (
                "Task 4 verifies our Lasso champion against linear regression residual assumptions and translates individual merchant predictions into the CFO's aggregate `2.10%` take-rate revenue budget across all 200 holdout merchants.\n\n"
                "Step by step, the diagnostic workflow extracts Lasso residuals. We pull `best_pred = preds_map['Lasso (L1)']` and compute `res = y_te_f - best_pred` (`Actual - Predicted`). Creating `fig, axes = plt.subplots(1, 2, figsize=(11.5, 4.0))`, `axes[0]` plots `y_te_f` against `best_pred` (`CRESTPAY_INDIGO`, `alpha=0.6, s=22`) alongside a dashed `RISK_CRIMSON` 45-degree identity line spanning `[y_te_f.min(), y_te_f.max()]`. On `axes[1]`, we scatter `best_pred` on the horizontal axis against `res` on the vertical axis (`EMERALD_TEAL`) around `axes[1].axhline(0.0, linestyle='--', color=RISK_CRIMSON)`—always plotting residuals against predicted `y_hat` rather than actual `y` to avoid artificial positive slope! After saving `mod5_crestpay_residuals.png` (`dpi=150`) and calling `plt.show()`, we multiply both sums by `0.021` (`actual_rev`, `pred_rev`) and compute portfolio percentage variance.\n\n"
                "Decode the printed CFO rollup: across the 200 test sellers, Actual `2.10%` take-rate revenue equals **`$49,112.81`** while Lasso Predicted revenue equals **`$49,317.55`**—a tiny portfolio difference of **`+$204.74` (`+0.417%`)**! Even though single-merchant `MAPE` sits at `6.10%` (`RMSE = $677.10`, residual mean `-$48.75`), random positive and negative errors cancel across 200 accounts! Parallel to NovaPay consumer cards, Apex's `1.85%` interchange rollup reached `0.07%` portfolio error (`$18,105.68` vs `$18,119.22`, `143.8x` tighter than `10.76%` MAPE)—proving central-limit error cancellation across both consumer and B2B lending.\n\n"
                "Across both panels of `mod5_crestpay_residuals.png`, On the left (`Lasso Champion: Actual vs. Predicted`), slate-indigo dots track tightly along the dashed crimson 45-degree line across both the `$4K–$14K` SMB band and the `$20K–$26.6K` Enterprise cluster. On the right (`Residuals vs. Predicted (Zero-Centered Check)`), emerald dots scatter symmetrically above and below the crimson zero line (`-$1,855` to `+$1,665`, mostly within `+/-$1,500`) across both clusters with zero curved bias or megaphone fanning—confirming sound regression fit as we pivot to Module 6's CRO default classification."
            ),
            'statements': [
                ('res = y_te_f - best_pred & (pred_rev - actual_rev)/actual_rev*100', 'Audits homoscedastic residual scatter visually and demonstrates error cancellation on portfolio take-rate totals.', 'Saves mod5_crestpay_residuals.png.'),
            ],
            'output_interp': 'Prints Actual $49,112.81 vs Predicted $49,317.55 (+$204.74 / +0.417% variance) and renders mod5_crestpay_residuals.png.',
            'diagram_interp': "Left ('Lasso Champion: Actual vs. Predicted'): Slate-indigo points cluster cleanly on the red 45-degree line across both the $4K–$14K SMB group and $20K–$26K Enterprise cluster. Right ('Residuals vs. Predicted'): Emerald residuals scatter symmetrically above and below the zero-line (+/-$1,500) across both clusters with zero curved drift.",
            'room_check': "Ask: 'Does either the $5K–$14K group or the $20K–$26K Enterprise group show systematically curved prediction errors?' -> Neither—both hover cleanly around 0 error.",
            'plot_file': '05_Solutions_GMV_Forecasting_Regression__C13_0.png',
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb': [
        {
            'target_md_idx': 1, 'code_idx': 2,
            'title': 'CrestPay Merchant Classification Solution Setup',
            'timing': 'Debrief Min 0–2',
            'spoken': (
                "Welcome to Module 6 Solutions, addressing the CRO's merchant credit-underwriting mandate: predicting binary `LoanStatus` (`1 = Healthy`, `0 = Default`) under CrestPay's asymmetric **`$8,000` charge-off (`FP`) versus `$240` missed take-rate margin (`FN`)** trade-off (`33.3x`). Every modeling step—from leak-free encoding to cutoff sweeping—must keep that `$8,000` default loss front and center.\n\n"
                "Follow the Setup cell in execution order. After `_REQUIRED_PKGS` checks our seven libraries and `load_crestpay_horizon_data(seed=42)` generates the 1,000 merchants, we import `train_test_split`, `GridSearchCV`, `StandardScaler`, `Pipeline`, `LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`, and seven classification metrics (`confusion_matrix`, `accuracy_score`, `precision_score`, `recall_score`, `f1_score`, `roc_auc_score`, `roc_curve`). Next, we copy `clf_df = merchants_df.copy()`, winsorize `prev_gmv_clean` at `.quantile(0.99)` (`$23,020.98`), One-Hot Encode 8 numeric `num_cols` (`owner_age` through `intl_sales_pct`) and 2 categorical `cat_cols` (`seller_tier`, `RiskRating`) via `pd.get_dummies(..., drop_first=True, dtype=int)` into `X` (`1000 x 15`), assign `y = clf_df['LoanStatus']`, and execute `train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)`.\n\n"
                'Stdout confirms `X=(1000, 15) | Train=750, Test=250 | Healthy=70.90%` (`29.10%` default—so exact `73` actual defaulters and `177` healthy sellers sit inside `X_test`). Compared with NovaPay: Apex held `69.20%` Good / `30.80%` Bad (`77` Bad / `173` Good in test) under `$5,000 FP / $150 FN` costs.\n\n'
                "With identical stratified holdout sets locked for Logistic Regression, Decision Trees, and Random Forest, we examine Task 1's scorecard and Odds Ratios."
            ),
            'statements': [
                ('train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)', 'Constructs clean out-of-sample merchant underwriting benchmark.', 'Locks identical test merchants across LogReg, DTs, and RF.'),
            ],
            'output_interp': 'Prints X=(1000, 15) | Train=750 | Test=250 | Healthy=70.90%.',
            'diagram_interp': None,
            'room_check': 'Confirm Setup runs cleanly.',
            'plot_file': None,
        },
        {
            'target_md_idx': 3, 'code_idx': 4,
            'title': 'Task 1 Solution: Logistic Regression Matrix (Acc=85.6%, AUC=0.8761) & Odds Ratios',
            'timing': 'Debrief Min 2–7',
            'spoken': (
                "Task 1 constructs CrestPay's regulated Logistic Regression scorecard (`LoanStatus = 1` healthy repayment) and converts standardized log-odds weights into Odds Ratios so risk officers and compliance teams can explain exactly why each merchant rises or falls in creditworthiness.\n\n"
                "From top to bottom, the Logistic Regression pipeline stays leak-free. First, `pipe_lr = Pipeline([('sc', StandardScaler()), ('clf', LogisticRegression(max_iter=1000, random_state=42))])` fits scaling strictly inside training data before estimating L2-regularized log-odds on `X_train, y_train`. We generate hard `0.50`-cutoff predictions `y_pred_lr = pipe_lr.predict(X_test)` alongside continuous survival probabilities `y_prob_lr = pipe_lr.predict_proba(X_test)[:, 1]`—always slicing column `[:, 1]` for `P(LoanStatus=1)`, since column `[:, 0]` flips to default probability! Next, `tn, fp, fn, tp = confusion_matrix(y_test, y_pred_lr).ravel()` unpacks the `2 x 2` matrix (`Actual Bad / Pred Good` `FP` sits top-right in Scikit-Learn's `[0, 1]` label ordering), prints Accuracy, Precision, Recall, and `ROC-AUC`, and builds `or_df` with `np.exp(coef_[0])`, displaying `head(4)` and `tail(4)`.\n\n"
                'Across 250 holdout test merchants, `TN = 50` caught defaults, **`FP = 23` missed defaults (`$8,000` loss each!)**, `FN = 13` declined healthy sellers (`$240` each), and `TP = 164` approved healthy sellers—posting **`Acc = 0.8560`**, `Prec = 0.8770`, `Recall = 0.9266`, and **`ROC-AUC = 0.8761`**. On Odds Ratios, **`RiskRating_B14` (`OR = 2.2021`, `+0.7894`)** more than doubles healthy survival odds over baseline `B10`, `annual_revenue_k` boosts odds **`1.8668x`**, and `tenure_months` lifts odds `1.2105x`; conversely, **`credit_line_util_pct` (`OR = 0.5330`, `-0.6292`)** cuts survival odds nearly in half per standard deviation, alongside `Horizon Growth` (`0.5976`), `Horizon Starter` (`0.6244`), and `missed_settlements_12m` (`0.6312`). Compared with NovaPay: Apex LogReg hit `Acc = 0.8200` and `ROC-AUC = 0.8478` (`CreditHistory_A34` `OR = 2.89`, utilization `OR = 0.35`).\n\n'
                "By linearity, standardized log-odds provide instant, auditable adverse-action drivers—now let's see in Task 2 whether an unpruned tree overfits and whether Random Forest outperforms Logistic Regression on CrestPay SMBs."
            ),
            'statements': [
                ("Pipeline([('sc', StandardScaler()), ('clf', LogisticRegression(max_iter=1000))])", 'Solves standardized merchant scorecard returning both predictions and continuous P(Healthy) scores.', 'Exponentiates coef_[0] cleanly into RiskRating/behavioral Odds Ratios.'),
            ],
            'output_interp': 'Logs TN=50, FP=23, FN=13, TP=164 | Acc=0.8560 | AUC=0.8761 and top/bottom Odds Ratios.',
            'diagram_interp': None,
            'room_check': "Ask: 'Notice `Test_Acc` (85.6%) beats `Train_Acc` (81.5%) slightly on CrestPay (Overfit_Gap = -0.0413). Does a negative gap indicate overfitting?' -> No! Small negative holdout bounce confirms zero memorization.",
            'plot_file': None,
        },
        {
            'target_md_idx': 6, 'code_idx': 7,
            'title': 'Task 2 Solution: Memorization Shock (122 Leaves) vs. RF Challenger Lead (AUC=0.8823)',
            'timing': 'Debrief Min 7–14',
            'spoken': (
                'Task 2 benchmarks four model families side by side: Logistic Regression, an unconstrained Decision Tree, a 5-fold `GridSearchCV`-pruned Decision Tree, and a 200-tree Random Forest. Comparing training versus holdout accuracy catches memorization immediately while testing whether nonlinear B2B seller-tier interactions beat smooth additive log-odds.\n\n'
                "Let's trace the code step by step. First, `dt_raw = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)` runs with zero depth restrictions. Next, `grid_dt = GridSearchCV(DecisionTreeClassifier(random_state=42), param_grid={'criterion': ['gini', 'entropy'], 'max_depth': [3, 4, 5], 'min_samples_leaf': [8, 15, 25]}, scoring='roc_auc', cv=5, n_jobs=-1)` optimizes threshold-free ranking quality (`scoring='roc_auc'`) across 18 combinations, storing `dt_tuned = grid_dt.best_estimator_`. We then train `rf_model = RandomForestClassifier(n_estimators=200, max_depth=8, min_samples_leaf=8, random_state=42, n_jobs=-1)`, loop across all four estimators computing `Train_Acc`, `Test_Acc`, `Overfit_Gap`, `Bad_Recall` (`tn / (tn + fp)`), `ROC_AUC`, and `FP_Missed_Bad`, and inspect `.get_depth()` and `.get_n_leaves()`.\n\n"
                "In the comparison output, the overfitting gap stands out clearly! Unpruned `dt_raw` spirals to **`depth=16, leaves=122`**, memorizing **`100.00%` Train Acc** while crashing to **`70.40%` Test Acc (`Overfit_Gap = 29.60%`)**, `AUC = 0.6380`, and `38` missed defaults! `GridSearchCV` selects `{'criterion': 'gini', 'max_depth': 4, 'min_samples_leaf': 25}`, trimming the tree to `depth=4, leaves=13` and rescuing Test Acc to `83.20%` (`Overfit_Gap = 0.0027`, `AUC = 0.8407`, `FP = 24`). Most importantly, **`Random Forest (200 Trees)` wins CrestPay's holdout leaderboard**: `Test_Acc = 86.40%`, `Bad_Recall = 72.60%`, **`FP = 20`**, and **`ROC-AUC = 0.8823`** ahead of Logistic Regression (`0.8761`), with a slightly negative gap (`-0.0347`) confirming zero overfitting! Contrast that directly with NovaPay: on Apex consumer cards, LogReg (`0.8478`) beat Random Forest (`0.8180`); here in CrestPay SMB underwriting, genuine tier-by-utilization nonlinearities let Random Forest edge ahead by `+0.0062` AUC!\n\n"
                "This proves an essential engineering lesson: never assume linear or tree models win universally—let holdout CV decide, while remembering LogReg's native adverse-action explainability remains a strong compliance reason to keep both models in Champion-Challenger governance. Next, Task 3 renders this benchmark in a 3-panel visual dashboard."
            ),
            'statements': [
                ('RandomForestClassifier(n_estimators=200, max_depth=8, min_samples_leaf=8, random_state=42)', 'Builds 200 bagged trees achieving top CrestPay holdout discrimination (AUC 0.8823, 86.4% Acc).', 'Contrast against Apex consumer banking (where LogReg led)—proving empirical holdout CV picks winners, never guesswork!'),
            ],
            'output_interp': 'Prints 4-model Table (`LR 0.8761`, `Overfit DT 0.6380`, `Tuned DT 0.8407`, `RF 0.8823`) and tree complexity counts.',
            'diagram_interp': None,
            'room_check': "Ask: 'Even with RF at 0.8823 AUC vs LogReg 0.8761 (+0.0062), why might compliance teams still keep LogReg as Primary Scorecard?' -> Native SR 11-7 / ECOA log-odds additivity gives exact mathematical adverse-action codes without post-hoc SHAP approximations.",
            'plot_file': None,
        },
        {
            'target_md_idx': 9, 'code_idx': 10,
            'title': 'Task 3 Solution: 3-Panel Classification Visual Dashboard',
            'timing': 'Debrief Min 14–19',
            'spoken': (
                "Task 3 brings our 4-model underwriting bake-off into a single `1 x 3` CRO executive dashboard (`15.2 x 4.4`), combining threshold-free ROC discrimination, Random Forest's default `0.50` error counts, and the top eight Gini impurity split drivers.\n\n"
                "Across all three panels, interpretability meets performance. Initializing `fig, axes = plt.subplots(1, 3, figsize=(15.2, 4.4))`, Panel 1 loops `[('Logistic Reg', pipe_lr, CRESTPAY_INDIGO), ('Unpruned DT', dt_raw, RISK_CRIMSON), ('Tuned DT', dt_tuned, HORIZON_AMBER), ('Random Forest', rf_model, EMERALD_TEAL)]`, computes `fpr, tpr, _ = roc_curve(y_test, mdl.predict_proba(X_test)[:, 1])`, plots each curve with its `roc_auc_score` rounded to 3 decimals, and overlays the black dashed random diagonal `[0, 1]`. Panel 2 calls `cm_rf = confusion_matrix(y_test, rf_model.predict(X_test))` and renders `sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Blues', xticklabels=['Pred Bad', 'Pred Good'], yticklabels=['Actual Bad', 'Actual Good'])`. Panel 3 selects `pd.Series(rf_model.feature_importances_, index=X.columns).sort_values(ascending=True).tail(8)`—sorting ascending so `.tail(8)` puts the biggest driver cleanly at the top of `axes[2].barh(..., color=EMERALD_TEAL)`—and saves `mod6_crestpay_dashboard.png` (`dpi=150`).\n\n"
                "The output renders `mod6_crestpay_dashboard.png` (`1520 x 440`). Parallel to NovaPay's Module 6 dashboard: on Apex, Navy LogReg (`0.848`) towered above Teal Random Forest (`0.818`) and RF left `FP = 27` missed defaults at cutoff `0.50`; on CrestPay, Emerald Random Forest (`0.882`) edges past Indigo LogReg (`0.876`) and reduces `FP` down to `20`.\n\n"
                'Across all three panels of `mod6_crestpay_dashboard.png` from left to right, Panel 1 (`1. Multi-Model ROC Curves`) shows Emerald Random Forest (`0.882`) and dark Indigo Logistic Reg (`0.876`) hugging the top-left frontier tightly, Gold Tuned DT (`0.841`) just below, and Crimson Unpruned DT (`0.638`) sagging near the diagonal coin-flip line. Panel 2 (`2. RF Confusion Matrix (Cutoff=0.50)`) displays `TN=53` top-left, **`FP=20` top-right** (missed `$8,000` defaults), `FN=14` bottom-left, and `TP=163` darkest blue bottom-right. Panel 3 (`3. Top 8 RF Gini Risk Drivers`) orders horizontal emerald bars from **`credit_line_util_pct`** (`~0.28`) far ahead of `missed_settlements_12m` (`~0.13`), `intl_sales_pct` (`~0.115`), `annual_revenue_k` (`~0.105`), `prev_gmv_clean` (`~0.104`), `working_cap_limit` (`~0.07`), `RiskRating_B14` (`~0.06`), and `tenure_months` (`~0.045`). Because Gini measures split importance rather than sign, we proceed next to Task 4 to turn those scores into optimal dollar-saving cutoffs.'
            ),
            'statements': [
                ('1x3 Subplot Grid: ROC Curves + RF Heatmap + RF Gini Barh', 'Renders threshold-free performance, Top-Right FP error counts (20), and Top-8 tree split importances.', 'Saves mod6_crestpay_dashboard.png.'),
            ],
            'output_interp': 'Generates and saves mod6_crestpay_dashboard.png (1520 x 440).',
            'diagram_interp': "Left ('Multi-Model ROC Curves'): Emerald RF (0.882) and Slate LogReg (0.876) hug the top-left frontier tightly, with Gold Tuned DT (0.841) slightly below and Crimson Unpruned DT (0.638) sagging toward the black random diagonal. Center ('RF Confusion Matrix Cutoff=0.50'): Annotated blue 2x2 counts `TN=53`, `FP=20 (Top-Right missed $8K defaults!)`, `FN=14`, `TP=163`. Right ('Top 8 RF Gini Risk Drivers'): Emerald horizontal bars led by `credit_line_util_pct` (~0.28), `missed_settlements_12m` (~0.13), `intl_sales_pct` (~0.115), `annual_revenue_k` (~0.105), `prev_gmv_clean` (~0.104), `working_cap_limit` (~0.07), `RiskRating_B14` (~0.06), and `tenure_months` (~0.045).",
            'room_check': "Ask: 'On Panel 2, why did Random Forest drop Top-Right FP from 23 (LogReg) down to 20 at cutoff 0.50?' -> Higher default-threshold Bad recall (`72.6%` vs `68.5%`).",
            'plot_file': '06_Solutions_Merchant_Default_Classification__C10_0.png',
        },
        {
            'target_md_idx': 12, 'code_idx': 13,
            'title': 'Task 4 Solution: Asymmetric Cost ($8K vs. $240) Loss Minimization Sweep',
            'timing': 'Debrief Min 19–25',
            'spoken': (
                "Task 4 presents the financial capstone of Module 6: aligning our approval cutoff `t` with CrestPay's asymmetric **`$8,000` FP vs `$240` FN (`33.3x`)** cost matrix rather than trusting Scikit-Learn's symmetric `0.50` default gate.\n\n"
                "Line by line, threshold optimization turns probabilities into P&L. We define `COST_FP, COST_FN = 8000, 240` and helper `sweep(y_true, probs)` iterating `t` across `[0.50, 0.60, 0.70, 0.80]`. Rather than retraining models, each cutoff applies `p_t = (probs >= t).astype(int)`, unpacks `tn_t, fp_t, fn_t, tp_t = confusion_matrix(y_true, p_t).ravel()`, and records `Approved` (`tp_t + fp_t`), `FP_Missed_Bad`, `FN_Declined_Good`, `Bad_Recall` (`tn_t / max(1, tn_t + fp_t)`), and `Expected_Loss_USD = int(fp_t * COST_FP + fn_t * COST_FN)`. We run `sweep` on both `y_prob_lr` and `rf_model.predict_proba(X_test)[:, 1]` and compute LogReg's percentage loss reduction `(l50 - l80) / l50 * 100`.\n\n"
                "Across all 250 test merchants, the P&L shift is decisive: On Logistic Regression, raising the approval threshold from `0.50 -> 0.80` tightens approvals from `187 -> 131`, cuts missed defaults (`FP`) from **`23 -> 11`** (`Bad_Recall` jumps `68.49% -> 84.93%`), and slashes Expected Loss from **`$187,120` down to `$101,680`**—saving **`$85,440` (`-45.7%` risk loss)**! Right below, Random Forest tells a similar story: sweeping `0.50 -> 0.80` cuts `FP` from `20` down to just **`8` accounts** (`Bad_Recall` **`89.04%`**, `FN = 59`), crushing Expected Loss from `$163,360` down to **`$78,160`** (`-$85,200`, `-52.2%` reduction)! Even though `FN` climbs from `14 -> 59`, avoiding 12 `$8,000` charge-offs saves `$96,000` while turning away 45 extra healthy merchants costs only `$10,800`. Compared with NovaPay: Apex's LogReg cutoff sweep `0.50 -> 0.80` cut loss by `-53.0%` (`$132,850 -> $62,500`, `FP` `26 -> 11`).\n\n"
                "Mathematically, tuning threshold `t` moves CrestPay along the exact same ROC curve without touching weights—directly turning `33.3x` cost asymmetry into immediate P&L protection. With supervised regression and classification complete, let's enter Module 7 for unsupervised merchant segmentation and production PSI governance."
            ),
            'statements': [
                ('sweep(y_test, probs) evaluating [0.50, 0.60, 0.70, 0.80]', 'Quantifies FP*$8,000 + FN*$240 net dollar exposure across decision gates for both LR and RF.', 'Demonstrates executive threshold alignment directly maximizing P&L.'),
            ],
            'output_interp': 'Documents LogReg loss saving -$85,440 (-45.7%) and Random Forest hitting $78,160 minimum loss (only 8 missed defaults).',
            'diagram_interp': None,
            'room_check': "Ask: 'At RF threshold 0.80, 59 Healthy merchants got declined (`FN=59`), yet total expected loss plummeted from $163,360 to $78,160. Why?' -> Because avoiding 12 $8,000 charge-offs saves $96,000 while turning away 45 more healthy accounts only foregoes $10,800!",
            'plot_file': None,
        },
    ],
    '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb': [
        {
            'target_md_idx': 1, 'code_idx': 2,
            'title': 'CrestPay Merchant Segmentation Setup',
            'timing': 'Debrief Min 0–2',
            'spoken': (
                "Welcome to Module 7 Solutions, fulfilling the CMO's mandate through Unsupervised Learning. Unlike Modules 5 and 6—where targets `next_quarter_gmv` and `LoanStatus` supervised model training—here zero target labels enter clustering, ensuring natural merchant personas emerge purely from revenue, working-capital scale, credit-line utilization, and cross-border share.\n\n"
                'Let\'s step through the Setup cell in execution order. `_REQUIRED_PKGS` checks our seven libraries (`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `scikit-learn`, `statsmodels`) via `importlib.util.find_spec(mod) is None`, sets `sns.set_theme(style="whitegrid")` alongside CrestPay\'s five color constants (`CRESTPAY_INDIGO`, `HORIZON_AMBER`, `EMERALD_TEAL`, `RISK_CRIMSON`, `MUTED_SLATE`), and calls `load_crestpay_horizon_data(seed=42)` using `np.random.default_rng(42)` to materialize all 1,000 merchants. Next, we import `dendrogram, linkage` (`scipy.cluster.hierarchy`), `StandardScaler` (`sklearn.preprocessing`), `KMeans, AgglomerativeClustering` (`sklearn.cluster`), `silhouette_score, adjusted_rand_score` (`sklearn.metrics`), and `PCA` (`sklearn.decomposition`). We define `cluster_features = [\'annual_revenue_k\', \'working_cap_limit\', \'credit_line_util_pct\', \'intl_sales_pct\']`—deliberately keeping `LoanStatus`, `next_quarter_gmv`, and `true_segment` excluded—and call `X_scaled = StandardScaler().fit_transform(merchants_df[cluster_features])`.\n\n'
                "Stdout confirms `Unsupervised Matrix Ready -> shape=(1000, 4), mean~0, std=1`. Without `StandardScaler()`, `$4,000–$75,000` working-capital limits would overpower `0–100%` utilization inside Euclidean distances! Parallel to NovaPay's 5-feature matrix (`X_scaled` `(1000, 5)` including `prev_quarter_spend_clean`), where omitting scaling collapsed cluster recovery ARI from `0.9946` down to `0.5404`.\n\n"
                'With our standardized 4-axis geometry locked, zero target outcomes exposed, and K-Means, Ward hierarchical linkage, and PCA tools loaded in memory, we evaluate Task 1 to sweep `K = 2..8` and locate the joint Elbow and Silhouette optimum.'
            ),
            'statements': [
                ('StandardScaler().fit_transform(merchants_df[cluster_features])', 'Standardizes 4 purely operational features with zero LoanStatus or true_segment leakage.', 'Sets clean Euclidean geometry prior to KMeans.'),
            ],
            'output_interp': 'Prints Unsupervised Matrix Ready -> shape=(1000, 4), mean~0, std=1.',
            'diagram_interp': None,
            'room_check': 'Confirm Setup completes before Task 1.',
            'plot_file': None,
        },
        {
            'target_md_idx': 3, 'code_idx': 4,
            'title': 'Task 1 Solution: Unambiguous K=4 Joint Elbow & Silhouette Summit (0.7635)',
            'timing': 'Debrief Min 2–7',
            'spoken': (
                'Task 1 runs an objective cluster-count sweep from `k = 2` to `8` so the CMO selects merchant segments using joint geometric consensus rather than guesswork. Pairing Within-Cluster Sum of Squares (`WCSS` inertia) with Silhouette cohesion-separation scores protects us from picking too few coarse buckets or over-fragmenting campaigns.\n\n'
                "Line by line through this script, Defining `ks = list(range(2, 9))`, we loop `for k in ks:`, fit `KMeans(n_clusters=k, n_init=25, random_state=42)`—passing `n_init=25` so 25 independent centroid restarts eliminate poor local minima—and record `lbls = km.fit_predict(X_scaled)` (notice zero `y` argument!). We append `km.inertia_` (`wcss`) and `silhouette_score(X_scaled, lbls)` (`sils`, computed on standardized `X_scaled`, never unscaled dollars!), print `sweep_k`, then construct `fig, axes = plt.subplots(1, 2, figsize=(11.5, 3.8))`, plotting WCSS (`'o-'`, `CRESTPAY_INDIGO`) and Silhouette (`'s-'`, `EMERALD_TEAL`) with vertical dashed `HORIZON_AMBER` lines at `4` (`axvline(4)`), saving `mod7_crestpay_k_select.png`.\n\n"
                "The executed table delivers our clearest K-selection diagnostic across the curriculum: WCSS drops sharply from **`1,356.1` (`k=2`)** to **`571.9` (`k=3`)** to **`163.5` (`k=4`)**, then flattens abruptly across `146.0 -> 135.1 -> 124.7 -> 115.9` (`k=5..8`). Simultaneously, Silhouette climbs directly to an unmistakable peak right at **`K = 4` (`0.7635`)**—beating `k=2` (`0.6588`), `k=3` (`0.6463`), and `k=5` (`0.6452`) before falling to `0.3428` at `k=8`! Contrast this directly with NovaPay consumer banking: Apex's Silhouette peaked at `k=2` (`0.6398`) before forming a `k=4` elbow plateau (`WCSS = 602.1`, `Sil = 0.5672`). CrestPay's four B2B merchant groups separate cleanly in standardized space.\n\n"
                "Across both panels of `mod7_crestpay_k_select.png`, Left (`Elbow Method (WCSS)`): the indigo line plunges steeply to a sharp corner right on the dashed amber line at `k=4` (`163.5`) before turning nearly horizontal through `k=8`. Right (`Silhouette Score (Peaks at K=4)`): the emerald square-marked curve shoots straight up to its `0.7635` summit at the dashed amber `k=4` marker and tumbles downward afterward—bridging into Task 2's cross-algorithm consensus check."
            ),
            'statements': [
                ('KMeans(n_clusters=k, n_init=25, random_state=42) for k in range(2, 9)', 'Computes WCSS inertia and Silhouette Score cleanly across K=2..8 with paired dashed vertical guides.', 'Saves mod7_crestpay_k_select.png.'),
            ],
            'output_interp': 'Prints K=2..8 sweep peaking at K=4 (WCSS=163.5, Silhouette=0.7635) and renders mod7_crestpay_k_select.png.',
            'diagram_interp': "Left ('Elbow Method WCSS'): Steep indigo elbow plunges from 1,356 down to a sharp bend right on the Amber dashed line at `k=4` (163.5), flattening horizontally past `k=5..8`. Right ('Silhouette Score'): Emerald curve shoots straight up to a sharp summit peak at **`k=4` (`0.7635`)** before tumbling down to `0.3428` at `k=8`.",
            'room_check': "Ask: 'Compare CrestPay vs NovaPay Silhouette shapes: why did CrestPay peak sharply at K=4 (0.764) whereas NovaPay peaked at K=2 (0.640) before plateauing at K=4 (0.567)?' -> CrestPay's 4 B2B merchant groups sit farther apart in standardized space with minimal cluster boundary overlap.",
            'plot_file': '07_Solutions_Merchant_Segmentation__C4_0.png',
        },
        {
            'target_md_idx': 6, 'code_idx': 7,
            'title': 'Task 2 Solution: Perfect Cross-Algorithm Consensus (ARI=1.0000) & 95.6% PCA Space',
            'timing': 'Debrief Min 7–14',
            'spoken': (
                'Task 2 validates our `K = 4` solution without using any ground-truth labels: if centroid-based K-Means and bottom-up hierarchical Ward clustering independently discover the exact same merchant partitions, those segments reflect genuine structural topology rather than algorithm bias.\n\n'
                "Follow every line in execution order. First, `km4 = KMeans(n_clusters=4, n_init=25, random_state=42).fit_predict(X_scaled)` and `agg4 = AgglomerativeClustering(n_clusters=4, linkage='ward').fit_predict(X_scaled)` fit two distinct clustering paradigms on standardized space. Next, `ari_cross = adjusted_rand_score(km4, agg4)` measures permutation-invariant same-pair agreement even if cluster integer IDs differ. We then compress `X_scaled` onto 2 axes using `PCA(n_components=2, random_state=42)` (`X_2d`, strictly AFTER fitting clusters in 4D!) and print `pca.explained_variance_ratio_.sum() * 100`. Finally, `fig, axes = plt.subplots(1, 2, figsize=(12.2, 4.2))` draws `sns.scatterplot` (`palette='Set2', s=28, alpha=0.8`) on `axes[0]` and `dendrogram(linkage(X_scaled, method='ward'), truncate_mode='lastp', p=16, leaf_rotation=90)` on `axes[1]` (`truncate_mode='lastp', p=16` summarizes the top 16 merges so 1,000 leaves remain legible!), saving `mod7_crestpay_pca_dendro.png`.\n\n"
                'Two headline validation metrics confirm alignment: **`Cross-Algorithm Agreement ARI = 1.0000`**—100.00% agreement between K-Means and Ward across all 1,000 merchants!—and **`PCA Explained Variance = 95.58%`** (`PC1 = 72.80%`, `PC2 = 22.78%`). Compared with NovaPay: Apex reached a strong `ARI = 0.9909` and `92.1%` PCA variance (`94.36%` in Pre-Read), whereas CrestPay achieves exact `1.0000` consensus and captures nearly `96%` of 4D variance in two dimensions.\n\n'
                "Across both panels of `mod7_crestpay_pca_dendro.png`, Left (`PCA 2D Projection (K=4, ARI=1.000)`): `Set2` displays four compact, non-overlapping islands—green `Cluster 1` top-left (`PC1 ~ -1.4, PC2 ~ +1.2`), orange `Cluster 2` center-left (`PC1 ~ -0.2, PC2 ~ -0.1`), blue `Cluster 3` bottom-left (`PC1 ~ -1.2, PC2 ~ -1.5`), and pink `Cluster 0` isolated far right (`PC1 ~ +3.0, PC2 ~ +0.1`). Right (`Truncated Ward Dendrogram (lastp=16)`): an orange branch (`27+43+54+35+27+32 = 218` merchants) merges below `y=6` and rises via a single blue trunk to `y~73`, while three green trunks—`55+68+61+74 = 258`, collapsed leaf `(197)`, and `100+54+73+31+69 = 327`—merge cleanly above `y=28`, meaning any horizontal cut between `y=10` and `y=25` isolates all four segments cleanly for Task 3's persona profiling."
            ),
            'statements': [
                ("adjusted_rand_score(km4, agg4) + PCA(n_components=2) + dendrogram(..., truncate_mode='lastp', p=16)", 'Verifies exact ARI=1.0000 partition parity, 95.58% 2D PCA variance capture, and truncated Ward merge tree.', 'Saves mod7_crestpay_pca_dendro.png.'),
            ],
            'output_interp': 'Logs Cross-Algorithm ARI = 1.0000, PCA Variance = 95.58%, and renders mod7_crestpay_pca_dendro.png.',
            'diagram_interp': "Left ('PCA 2D Projection (K=4, ARI=1.000)'): Set2 scatterplot shows 4 widely separated compact clusters—Pink Cluster 0 isolated far right (`PC1 ~ +3.0`), Green Cluster 1 top-left (`PC1 ~ -1.4, PC2 ~ +1.2`), Orange Cluster 2 center-left (`PC1 ~ -0.2, PC2 ~ -0.1`), and Blue Cluster 3 bottom-left (`PC1 ~ -1.2, PC2 ~ -1.5`). Right ('Truncated Ward Dendrogram'): Clean 4-trunk hierarchy where cutting between `y=10` and `y=25` isolates all four segments.",
            'room_check': "Ask: 'Notice Cluster IDs in PCA legend changed between Pre-Read Mod 7 and Solutions (`0` was Pink right here, `2` was Pink in Pre-Read)! Why?' -> K-Means initializes centroid IDs arbitrarily—which is why Task 3 uses trait-based naming instead of hardcoded integers!",
            'plot_file': '07_Solutions_Merchant_Segmentation__C7_0.png',
        },
        {
            'target_md_idx': 9, 'code_idx': 10,
            'title': 'Task 3 Solution: Perfect Post-Hoc ARI (1.0000) & CMO Commercial Action Matrix',
            'timing': 'Debrief Min 14–21',
            'spoken': (
                'Task 3 translates numeric cluster assignments back into executive dollars, percentages, and risk-aware CMO campaigns—verifying post-hoc recovery against hidden `true_segment` while ensuring CrestPay never blasts credit-line promotions to defaulting merchants.\n\n'
                "Let's examine every line carefully. First, we attach `km4` onto a copy of **unscaled `merchants_df`** (`prof_df['cluster'] = km4`) rather than standardized z-scores so averages read in actual `$K` revenue and `%` utilization. Calling `prof_df.groupby('cluster').agg(...)` summarizes `Count`, `Avg_Rev_k`, `Avg_Cap_Limit`, `Avg_Util_Pct`, `Avg_Intl_Pct`, `Avg_GMV`, and `Healthy_Pct`, then inverts `Default_Rate_Pct = (1 - Healthy_Pct) * 100`. Crucially, `label_cluster(row)` assigns persona names dynamically by centroid traits (`Avg_Intl_Pct > 35`, `Avg_Util_Pct > 60`, `Avg_Util_Pct < 20`) instead of hardcoded integer IDs that permute across retrains, mapping `offer_map` onto `CMO_Offer`, and computing `adjusted_rand_score(merchants_df['true_segment'], km4)` strictly post-hoc.\n\n"
                'In the executed output, **`Post-Hoc Validation ARI vs Hidden true_segment = 1.0000`**—1,000 out of 1,000 merchants recovered cleanly without seeing a single label! Decode all four personas: Cluster `0` (**Cross-Border Power Wholesalers**, `n=218`) posts `$431.46K` revenue, `$49.9K` working cap, `22.23%` util, `55.84%` intl, and **`3.21%` default** -> `FX Rebates + Enterprise Working-Cap Line Upgrade`. Cluster `1` (**High-Util Credit-Stressed Sellers**, `n=258`) shows `$129.37K` revenue, **`80.68%` util**, and **`72.87%` default** -> **`FREEZE Promo Offers; Structured Repayment Coaching`** (preventing `$8,000` charge-offs!). Cluster `2` (**Steady Domestic Retailers**, `n=327`) sits at `$234.83K` revenue, `40.08%` util, `21.71%` default -> `Seasonal Inventory Credit + Loyalty Tier Boost`. Cluster `3` (**Dormant Micro Sellers**, `n=197`) sits at `$110.75K` revenue, **`8.91%` util**, `4.79%` intl, `12.69%` default -> `Zero-Fee Activation Rebate on First 5 Orders`. Compared with NovaPay: Apex scored `0.9946` post-hoc ARI across Affluent Travelers (`7.34%` def), High-Util Revolvers (`78.01%` util, `74.42%` def), Everyday Prime (`23.40%`), and Dormants (`11.79%`).\n\n'
                'Purely from features, unsupervised K-Means isolated that `72.87%` default segment directly from operational stress traits with zero target supervision. Next, Task 4 closes the curriculum with an automated monthly PSI drift monitor.'
            ),
            'statements': [
                ("prof_df.groupby('cluster').agg(...) + label_cluster(row) dynamic mapper", 'Profiles unscaled revenue, limits, utilization, intl %, default %, and assigns tailored CMO playbooks dynamically.', 'Guarantees cluster re-numbering never breaks production CRM offers.'),
            ],
            'output_interp': 'Verifies Post-Hoc ARI = 1.0000 and prints all 4 exact persona counts, KPIs, default rates, and CMO offers.',
            'diagram_interp': None,
            'room_check': "Ask: 'Why did High-Util Credit-Stressed Sellers achieve 72.87% default rate despite zero labels entering K-Means?' -> Unsupervised clustering organically discovered the liquidity-distressed segment straight from utilization & working-cap traits!",
            'plot_file': None,
        },
        {
            'target_md_idx': 12, 'code_idx': 13,
            'title': 'Task 4 Solution: Production PSI Drift Monitor (0.0273 GREEN -> 2.3170 RED)',
            'timing': 'Debrief Min 21–26',
            'spoken': (
                "Task 4 finishes our CrestPay x Horizon Commerce curriculum by deploying a production MLOps Population Stability Index (`PSI`) gate on `credit_line_util_pct`. Because merchant charge-offs take 90 to 180 days to materialize on accounting ledgers, monitoring incoming utilization drift catches macroeconomic recession stress immediately in Month 1 through Month 6 before `$8,000` defaults hit CrestPay's P&L.\n\n"
                'Line by line inside `compute_psi(expected, actual, bins=10)`, First, `edges = np.quantile(expected, np.linspace(0, 1, bins + 1))` computes baseline deciles from training data. Next, `edges[0], edges[-1] = -np.inf, np.inf` widens outer edges infinitely so stressed future batches above historical max do not drop out of histogram bounds. We count frequencies via `np.histogram(..., bins=edges)`, convert to bin shares, and apply `np.clip(..., 1e-4, 1.0)` on both `e_pct` and `a_pct` so empty bins never trigger `ZeroDivisionError` or `np.log(0)` crashes before summing `(a_pct - e_pct) * np.log(a_pct / e_pct)`. Using `rng_m = np.random.default_rng(99)`, we test Month 1 normal noise (`+1.2%` mean, `1.8%` SD) against Month 6 macro recession shock (`+18.0%` mean, `4.0%` SD) under regulated banking thresholds (`<0.10 GREEN`, `0.10-0.25 AMBER`, `>=0.25 RED RETRAIN!`).\n\n'
                "In the executed drift diagnostics, Month 1 (Normal) yields **`PSI = 0.0273` (`GREEN <0.10 Stable`)**, authorizing our `K = 4` segmentation and underwriting models to keep running smoothly. By Month 6 (Macro Stress, `+18pp` utilization surge), **`PSI explodes to 2.3170` (`RED >=0.25 RETRAIN!`)**—nearly ten times above the `0.25` threshold, automatically halting stale promo triggers and paging MLOps to recalibrate! Parallel to NovaPay: Apex's PSI monitor moved from `0.0072` (Month 1 `GREEN`) to `1.7190` (Month 6 `RED`). CrestPay's tighter B2B utilization clusters produce an even stronger `2.3170` shift signal.\n\n"
                'That closes our full seven-module CrestPay x Horizon Commerce solutions journey: from leakage firewalls and `33.3x` break-even math (`$380,952`), through P99 Winsorization, `Lasso` pruning `VIF=18,670` to `+0.417%` portfolio forecast precision, `Random Forest` and `0.80` cutoff loss minimization (`$78,160`), `ARI=1.0000` persona discovery, and automated `PSI` production governance.'
            ),
            'statements': [
                ('compute_psi(base_u, batch, bins=10)', 'Quantifies distribution drift from training deciles with infinite tail bounds and 1e-4 empty-bin clipping.', 'Standard regulated banking KPI triggering automated model retraining alerts.'),
            ],
            'output_interp': 'Logs Month 1 Normal PSI = 0.0273 (GREEN) vs Month 6 Macro Stress PSI = 2.3170 (RED >=0.25 RETRAIN!).',
            'diagram_interp': None,
            'room_check': "Wrap-Up Question: 'Compare CrestPay vs NovaPay PSI monitors—why does PSI trigger at 0.25 rather than waiting for quarterly charge-off reports?' -> Credit charge-offs lag 90–180 days; input utilization PSI catches macro recession stress immediately in Month 1–6 before losses hit P&L!",
            'plot_file': None,
        },
    ],
}
