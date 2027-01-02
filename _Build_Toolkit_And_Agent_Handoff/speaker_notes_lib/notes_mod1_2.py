"""Detailed Instructor Speaker Notes for Modules 1 & 2 (Pre-Read + Main Live Labs)."""

NOTES_MOD1_2 = {
    # =========================================================================
    # MODULE 1 PRE-READ
    # =========================================================================
    "01_Mod1_Foundations_And_Economics/00_PreRead_Mod1_Python_DataStructures_Foundations.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Zero-Install Environment Check & Deterministic Data Loader",
            "timing": "Pre-Class / Min 0–2",
            "spoken": (
                "Let's initialize a clean, reproducible analytics runtime before writing a single line of NovaPay × Apex "
                "National Bank code. Instead of downloading fragile CSV files or reinstalling heavy libraries mid-session, "
                "this single setup cell builds our entire four-table banking environment directly in memory so every "
                "workstation reproduces the exact same numbers down to the cent, aligning with Federal Reserve SR 11-7 model "
                "validation standards.\n\n"

                "Look at the dependency probe at the top: `_REQUIRED_PKGS` pairs import module names with pip package names, "
                "and `importlib.util.find_spec(mod) is None` checks whether `numpy`, `pandas`, `matplotlib`, `seaborn`, "
                "`scipy`, `sklearn`, and `statsmodels` already exist without loading them into RAM. Only if `_missing` is "
                "non-empty does the fallback check `get_ipython()` to invoke `%pip install -q` in Colab/Jupyter or "
                "`subprocess.check_call` in pure Python—preventing slow, redundant installs. Next, we import standard aliases "
                "(`np`, `pd`, `plt`, `sns`), enable `sns.set_theme(style=\"whitegrid\")`, and define NovaPay × Apex brand "
                "constants (`NOVAPAY_NAVY`, `NOVAPAY_GOLD`, `APEX_TEAL`, `ALERT_RED`, `SLATE_GRAY`).\n\n"

                "Inside `load_novapay_apex_data(seed=42)`, notice we instantiate `rng = np.random.default_rng(seed)` rather "
                "than legacy `np.random.seed(42)`, isolating NumPy's modern `PCG64` generator from external library side "
                "effects. That generator simulates `n = 1000` accounts (`APEX-10001` through `APEX-11000`) across four latent "
                "cardholder personas, fits logistic `GoodBad` survival probabilities and linear `next_quarter_spend`, plants "
                "`10` extreme spend anomalies (`$19,500–$32,000`), injects `9` missing utilization cells into "
                "`bureau_snapshot_df`, builds `6,000` Q1 swipes in `transactions_df`, and computes `24` monthly portfolio "
                "rows at `1.85%` interchange.\n\n"

                "Watch the confirmation line confirm `cardholders_df: (1000, 16)` in memory. Every table we inspect across "
                "this Pre-Read and all seven modules now shares this deterministic `seed=42` foundation, so let's move "
                "straight to Cell 4 and inspect the scalar data types stored inside row zero."
            ),
            "statements": [
                ("importlib.util.find_spec(mod) is None", "Checks whether required libraries (numpy, pandas, matplotlib, seaborn) are already installed without importing them.", "Avoids slow redundant pip installs on Colab or JupyterLite while gracefully auto-installing only if missing."),
                ("np.random.default_rng(seed=42)", "Instantiates an isolated, reproducible NumPy random number generator seeded to 42.", "Preferred over legacy np.random.seed(42) global state, which can be silently altered by third-party libraries."),
                ("load_novapay_apex_data(seed=42)", "Generates four relational banking DataFrames in memory: cardholders_df, bureau_snapshot_df, transactions_df, monthly_portfolio_df.", "Eliminates broken file paths, Excel date corruption, and permissions friction across learners."),
            ],
            "output_interp": "Confirmation prints the exact shapes of cardholders_df (1,000 x 16) plus shared NovaPay palette hex constants (NOVAPAY_NAVY, NOVAPAY_GOLD, APEX_TEAL, ALERT_RED).",
            "diagram_interp": None,
            "room_check": "Ask: 'If two analysts run this same cell on Mac vs. Windows with seed=42, will APEX-10001's spend differ?' -> No; deterministic PCG64 guarantees bit-for-bit parity. Bug rescue: If ModuleNotFoundError occurs later, ensure Setup Cell 2 actually finished executing (green checkmark).",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "Scalar Primitives (str, int, float, bool), Rounding & f-Strings",
            "timing": "Pre-Class / Min 2–5",
            "spoken": (
                "Let's inspect Python's fundamental scalar data types by pulling a live account straight out of Apex National "
                "Bank's master cardholder table. In banking analytics, mixing up raw text strings, exact integers, and "
                "floating-point dollars leads to silent type crashes or broken fee formulas, while unformatted floats clutter "
                "executive dashboards with ten trailing decimals.\n\n"

                "Walk down the first six lines in execution order: `row0 = cardholders_df.iloc[0]` slices positional row `0` "
                "(`APEX-10001`) as a labeled Series. We then cast explicit scalars: `str(row0[\"customer_id\"])` stores text, "
                "`int(row0[\"tenure_months\"])` extracts whole-month tenure, `float(row0[\"prev_quarter_spend\"])` captures "
                "decimal dollar spend, `bool(row0[\"GoodBad\"] == 1)` converts numeric `1` into logical `True`, and `audit_note "
                "= None` initializes an explicit `NoneType` placeholder. Notice why `GoodBad` stays integer `1` or `0` inside "
                "`cardholders_df` rather than string labels: storing `0/1` lets `.mean()` calculate portfolio survival rates "
                "directly, whereas storing `\"$2,441.60\"` as a string instead of float `2441.6` triggers a `TypeError` or "
                "repeats the text string when multiplied by `interchange_rate = 0.0185`.\n\n"

                "Next, look at the inspection loop `for var_name, val in [...]`: calling `type(val).__name__` extracts clean "
                "type names (`str`, `int`, `float`, `bool`, `NoneType`) instead of verbose `<class '...'>` wrappers, while "
                "field-width specifiers like `{var_name:11s}` align columns neatly. The final line formats an executive KPI "
                "using `f\"${qtr_spend:,.2f}\"` (inserting thousands commas and two decimal places) and "
                "`f\"{interchange_rate:.2%}\"` (automatically multiplying `0.0185` by `100` to print `1.85%`).\n\n"

                "Look at the executed output for `APEX-10001`: `tenure=37`, `qtr_spend=2441.6`, `is_good=True`, and "
                "`audit_note=None`, producing the clean executive line `Spend=$2,441.60 | Fee (1.85%)=$45.17`. With clean "
                "scalars and currency formatting locked in, let's step into Cell 6 to combine values using Python's four core "
                "collections."
            ),
            "statements": [
                ("type(val).__name__", "Returns the clean string name of a variable's data type ('str', 'int', 'float', 'bool').", "Teaching __name__ makes console diagnostics readable instead of printing verbose <class '...'> strings."),
                ("int(...) / float(...) / bool(...)", "Explicit type casting or inspection of integer tenure, decimal dollar spend, and 0/1 repayment flag.", "Note why credit default flag GoodBad uses 1/0 integers in tabular ML so .mean() directly computes approval/survival rate."),
                ("f\"${qtr_spend:,.2f}\" and f\"{interchange_rate:.2%}\"", "Format specifiers inserting thousands commas (,), two decimals (.2f), or automatic x100 percentage scaling (.2%).", "Prevents sloppy scientific notation or unrounded 10-decimal floats on boardroom reports."),
            ],
            "output_interp": "Shows APEX-10001 ($2,441.60 spend * 1.85% = $45.17 estimated interchange revenue) and proves every row metric has an explicit machine type.",
            "diagram_interp": None,
            "room_check": "Ask: 'If qtr_spend was stored as \"$2,441.60\" (a string) instead of 2441.60 (float), what happens when you multiply by 0.0185?' -> TypeError or wrong string repetition bug. Bug rescue: strip '$' and ',' before .astype(float).",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "Python Collections (list, tuple, dict, set) & Exposing the 4 Dormant Cards",
            "timing": "Pre-Class / Min 5–9",
            "spoken": (
                "Now let's connect Python's four built-in collection types—`list`, `tuple`, `dict`, and `set`—directly to "
                "daily operations at NovaPay and Apex National Bank. Rather than treating containers as abstract syntax, each "
                "line here solves a real production problem: ordering card tiers, locking table dimensions, looking up "
                "interchange schedules safely, and reconciling active versus dormant cards.\n\n"

                "Start with lists and tuples: `tier_order` initializes three ordered tier names, and `.append(\"NovaPay "
                "Infinite\")` mutates that list in place to add the fourth VIP tier. Notice `tier_order[0]` reads the first "
                "element (`NovaPay Classic`), `tier_order[-1]` reads the last (`NovaPay Infinite`), and `tier_order[1:3]` "
                "returns `['NovaPay Platinum', 'NovaPay Signature']`—stopping strictly before index `3` because Python slices "
                "are right-exclusive! On the next line, `n_rows, n_cols = cardholders_df.shape` unpacks an immutable `tuple` "
                "`(1000, 16)`: Pandas returns `.shape` as a tuple rather than a list specifically so structural dimensions "
                "cannot be accidentally mutated mid-script.\n\n"

                "Next, `tier_rates` builds a dictionary mapping each NovaPay card tier to its base interchange rate (`0.0145` "
                "Classic up to `0.0225` Infinite). Compare `tier_rates[\"NovaPay Signature\"]`, which prints `0.0195`, against "
                "`tier_rates.get(\"NovaPay Corporate\", 0.0150)`, which returns `0.015`: bare bracket lookup on an unseen tier "
                "raises a fatal `KeyError` and halts nightly scoring batches, whereas `.get(key, default)` falls back "
                "cleanly. Finally, we convert `cardholders_df[\"customer_id\"]` and `transactions_df[\"customer_id\"]` into "
                "unordered hash `set`s and compute `sorted(all_card_ids - active_txn_ids)`.\n\n"

                "Look closely at that final output: `1000 master IDs - 996 transacting IDs` isolates exact dormant accounts "
                "`['APEX-10168', 'APEX-10187', 'APEX-10444', 'APEX-10853']` in one O(1) hash subtraction. Remember these four "
                "zero-swipe cards—we will uncover how inner joins silently delete them in Module 2. Next, let's package "
                "pricing rules into reusable typed functions in Cell 8."
            ),
            "statements": [
                ("tier_order.append('NovaPay Infinite') & slice [1:3]", "Mutates an ordered Python list and extracts elements at indices 1 and 2 (right-exclusive stop index).", "Remember Python slices stop BEFORE index 3—returning Platinum and Signature, NOT Infinite."),
                ("n_rows, n_cols = cardholders_df.shape", "Unpacks the immutable 2-element tuple (1000, 16) returned by Pandas .shape.", "DataFrame dimensions are tuples because structural row/column counts shouldn't be accidentally mutated like a list."),
                ("tier_rates.get('NovaPay Corporate', 0.0150)", "Safe dictionary lookup returning a fallback default (1.50%) if the key is absent.", "Replaces bare tier_rates['Unknown'], which crashes live batch scripts with a fatal KeyError."),
                ("sorted(all_card_ids - active_txn_ids)", "Computes mathematical set difference between 1,000 cardholders and 996 transactors.", "O(1) hash lookup instantly catches the 4 dormant zero-transaction cards in one readable line."),
            ],
            "output_interp": "Identifies the exact 4 dormant customer IDs (996 transacting cards vs. 1,000 issued cards) and confirms tuple unpacking works cleanly on cardholders_df (1,000 x 16).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why use .get(key, default) instead of dict[key] in production scoring pipelines?' -> Any unseen merchant tier drops cleanly to the fallback rate instead of crashing the nightly job.",
            "plot_file": None,
        },
        {
            "target_md_idx": 7, "code_idx": 8,
            "title": "Type-Hinted Functions (def, Default Arguments, Early Return)",
            "timing": "Pre-Class / Min 9–12",
            "spoken": (
                "Let's replace fragile copy-pasted spreadsheet formulas with reusable, type-hinted Python functions that "
                "serve as a single source of truth for NovaPay × Apex interchange pricing. When finance, analytics, and risk "
                "teams all call the exact same function, pricing changes update in one place instead of drifting across "
                "dozens of scripts.\n\n"

                "Inspect the signature line by line: `def estimate_interchange(spend_usd: float, card_tier: str, "
                "is_cross_border: bool = False) -> float:` declares expected input types (`float`, `str`, `bool`), a default "
                "argument (`is_cross_border = False`), and a return type annotation (`-> float`), followed by a triple-quoted "
                "docstring readable via `help()`. Although Python does not block mismatched types at runtime, type hints "
                "enable IDE autocomplete checks and prevent downstream engineers from passing a tier string where a dollar "
                "amount belongs. Because `is_cross_border` defaults to `False`, domestic callers can omit that third argument "
                "entirely without triggering a missing-argument `TypeError`.\n\n"

                "Inside the function body, `base_rate = tier_rates.get(card_tier, 0.0150)` safely retrieves the card tier's "
                "domestic fee rate (`1.45%` Classic through `2.25%` Infinite, defaulting to `1.50%` on unknown tiers). Then "
                "the inline ternary expression `fx_bonus = 0.0085 if is_cross_border else 0.0` adds an `85` basis-point "
                "cross-border uplift only when `is_cross_border` is `True`, and `return round(spend_usd * (base_rate + "
                "fx_bonus), 2)` multiplies total spend by the combined rate rounded to exact cents. We pull `sample_row = "
                "cardholders_df.iloc[0]` (`APEX-10001`, `NovaPay Classic`, `$2,441.60` spend) and test both domestic and "
                "cross-border calls.\n\n"

                "Look at the executed output: omitting the flag produces `$35.40` (`35.4`, reflecting `1.45%` Classic "
                "domestic interchange), while passing `is_cross_border=True` lifts the combined `2.30%` pool to `$56.16`. Now "
                "let's combine functions with `if/elif/else` decision logic, `zip()`, and list comprehensions in Cell 10."
            ),
            "statements": [
                ("def estimate_interchange(...) -> float:", "Defines a typed function declaring expected inputs and return type.", "Type hints don't enforce runtime types in Python, but prevent team confusion and enable IDE checks."),
                ("fx_bonus = 0.0085 if is_cross_border else 0.0", "Inline ternary conditional adding an 85 bps foreign-exchange fee uplift when True.", "Cleaner and less bug-prone than multi-line if/else assignments when picking a single modifier."),
                ("cardholders_df.iloc[0]", "Extracts the first row (positional index 0) as a Series keyed by column names.", "Allows inspecting realistic values from APEX-10001 directly inside function tests."),
            ],
            "output_interp": "Proves APEX-10001 (NovaPay Classic, $2,441.60 spend) yields $35.40 domestic fee (1.45%) vs. $56.16 cross-border fee (2.30%).",
            "diagram_interp": None,
            "room_check": "Ask: 'If I call estimate_interchange(2441.60, \"NovaPay Classic\") without a 3rd argument, why doesn't Python crash?' -> Default parameter is_cross_border=False takes effect automatically.",
            "plot_file": None,
        },
        {
            "target_md_idx": 9, "code_idx": 10,
            "title": "Control Flow (if/elif/else), Loops (zip, enumerate) & List Comprehensions",
            "timing": "Pre-Class / Min 12–15",
            "spoken": (
                "Let's translate Apex National Bank's credit utilization policy thresholds into deterministic control flow "
                "and Pythonic batch filtering. In production credit scoring and portfolio monitoring, subtle ordering "
                "mistakes inside conditional branches or off-by-one indexing loops can silently misroute high-risk accounts "
                "into low-risk marketing campaigns.\n\n"

                "Look first at `assign_util_bucket(util_pct: float) -> str`: notice we test `if util_pct >= 75.0:` strictly "
                "BEFORE `elif util_pct >= 40.0:` and `else:`. Python evaluates branches top-to-bottom and exits immediately "
                "at the first `True` condition; if someone mistakenly placed `util_pct >= 40.0` first, a maxed-out `90%` "
                "revolver would match `>= 40.0` and return `\"Elevated (40-75%)\"`, turning `\"High Stress (>=75%)\"` into "
                "unreachable dead code! Next, we slice `first_5 = cardholders_df.head(5)` and iterate with `for idx, (cid, "
                "util) in enumerate(zip(first_5[\"customer_id\"], first_5[\"credit_utilization_pct\"]), start=1):`, pairing "
                "aligned Series element-by-element with 1-based numbering rather than error-prone `range(len(...))` counters.\n\n"

                "Below the loop, the list comprehension `[(cid, round(sp, 2)) for cid, sp in zip(..., ...) if sp > 4000]` "
                "combines `zip()` pairing, conditional filtering (`if sp > 4000`), and tuple construction in one readable "
                "expression—faster and cleaner than allocating an empty list and calling `.append()` inside a loop. Look at "
                "the executed output: `APEX-10001` (`75.45%`) and `APEX-10004` (`79.09%`) land accurately in `High Stress "
                "(>=75%)`, whereas `APEX-10002` (`34.55%`), `APEX-10003` (`5.09%`), and `APEX-10005` (`23.02%`) register as "
                "`Healthy (<40%)`.\n\n"

                "Meanwhile, the list comprehension filters the first ten accounts down to two high-spend VIPs: "
                "`('APEX-10005', 8112.71)` and `('APEX-10009', 8732.5)`. Now let's bring all of these Python building blocks "
                "together into Pandas tables, a linear trendline, and our first multi-panel chart in Cell 12."
            ),
            "statements": [
                ("if util_pct >= 75.0 ... elif >= 40.0 ... else", "Top-down threshold classifier mapping utilization percentages to risk buckets.", "Always test strictest/highest bounds first because Python exits at the first True branch."),
                ("enumerate(zip(ids, utils), start=1)", "Pairs two equal-length Series element-by-element while generating a 1-based counter.", "Far safer and more Pythonic than manual range(len(...)) integer indexing."),
                ("[(cid, round(sp, 2)) for cid, sp in zip(...) if sp > 4000]", "Compact list comprehension combining iteration and conditional filtering in one expression.", "Faster and cleaner than building an empty list and calling .append() inside a loop."),
            ],
            "output_interp": "Displays risk labels for APEX-10001 through APEX-10005 and extracts top spenders above $4,000 among the first 10 cardholders.",
            "diagram_interp": None,
            "room_check": "Ask: 'What happens if I swap the >= 40.0 check above >= 75.0?' -> Everyone >= 40% gets caught by Elevated, making High Stress unreachable dead code.",
            "plot_file": None,
        },
        {
            "target_md_idx": 11, "code_idx": 12,
            "title": "First Pandas Table + Matplotlib Subplots & np.polyfit Trendline",
            "timing": "Pre-Class / Min 15–19",
            "spoken": (
                "Let's bridge core Python into the data analytics stack—turning lists of dictionaries into structured Pandas "
                "tables, fitting a quick OLS linear trend over 2025 monthly spend, and exporting a two-panel Matplotlib "
                "figure for Apex leadership. Every pattern here reappears directly inside Module 1's live executive "
                "walkthrough.\n\n"

                "First, `spend_series = cardholders_df[\"prev_quarter_spend\"]` isolates a single `float64` `Series` column "
                "from our `(1000, 16)` `DataFrame`, and the loop appends four summary dictionaries into `summary_rows` before "
                "`pd.DataFrame(summary_rows)` turns dictionary keys into column headers (`Tier`, `Accounts`, `Avg_Spend`), "
                "printed cleanly via `.to_string(index=False)`. Next, we slice `m12 = monthly_portfolio_df.head(12)`, create "
                "numeric positions `x_idx = np.arange(len(m12))` (`0` through `11`), scale spend into millions (`y_m = ... / "
                "1e6`), and fit `slope, intercept = np.polyfit(x_idx, y_m, deg=1)`. Passing `np.arange(12)` instead of raw "
                "`month` timestamps is essential because `np.polyfit` expects numeric coordinates rather than datetime "
                "strings.\n\n"

                "Look at the exact printed output: `NovaPay Classic` (`278` accounts, `$1,563.82`), `NovaPay Platinum` "
                "(`332`, `$2,893.51`), `NovaPay Signature` (`230`, `$4,735.38`), and `NovaPay Infinite` (`160`, `$8,539.91`), "
                "alongside a 2025 trend slope of `+$0.0282M / month`. For plotting, we call `fig, axes = plt.subplots(1, 2, "
                "figsize=(11, 3.6))` for object-oriented panel indexing (`axes[0]` and `axes[1]`), thin crowded dates with "
                "`set_xticks(x_idx[::2])`, and call `plt.savefig(\"preread1_monthly_trend.png\", dpi=150)` BEFORE "
                "`plt.show()`—because `plt.show()` clears the active canvas and causes any trailing `savefig()` to write a "
                "blank white box.\n\n"

                "Inspect the rendered figure on screen: on the left panel (`Axes[0]`), the dark navy line climbs from "
                "`$3.16M` in January 2025 to an April peak near `$3.47M`, dips gently through mid-year (`~$3.37M`), and "
                "surges to `$3.64M` in December while the red dashed `np.polyfit` trendline cuts cleanly upward across the "
                "year. On the right panel (`Axes[1]`), four teal bars climb sharply from Classic (`$1,563.82`) up to Infinite "
                "(`$8,539.91`), setting the stage for Module 1's main NovaPay × Apex banking blueprint."
            ),
            "statements": [
                ("pd.DataFrame(rows_from_dicts)", "Builds a structured table directly from a list of dictionaries (matching JSON/API records).", "Every dictionary key automatically becomes a column header."),
                ("np.polyfit(x_idx, y_m, deg=1)", "Fits a degree-1 linear polynomial (OLS line slope and intercept) to 12 monthly totals.", "Gives an instant numeric monthly growth slope (+$0.03M/mo in 2025) without loading Scikit-Learn yet."),
                ("fig, axes = plt.subplots(1, 2, figsize=(11, 3.6))", "Creates a 1-row, 2-column grid of independent Axes objects.", "Object-oriented plotting scales cleanly to multi-panel dashboards unlike global plt.plot()."),
                ("plt.savefig(..., dpi=150) BEFORE plt.show()", "Writes the rendered PNG to disk while figure memory is still populated.", "Calling savefig() after show() writes an empty white box on Jupyter/Colab."),
            ],
            "output_interp": "Prints Series/DataFrame types, the 4-tier summary table ($1,563.82 Classic up to $8,539.91 Infinite), and the 2025 linear growth slope.",
            "diagram_interp": "Left Axes[0]: Navy line shows 2025 monthly spend rising from ~$3.16M to ~$3.64M with the red dashed np.polyfit linear trend cutting cleanly upward through seasonal dips. Right Axes[1]: Teal bars reveal sharp spend stratification across tiers, culminating in Infinite (~$8,540 average).",
            "room_check": "Ask: 'Why did I put plt.savefig() on line 24 above plt.show()?' -> Because plt.show() flushes/resets the active Matplotlib figure buffer.",
            "plot_file": "00_PreRead_Mod1_Python_DataStructures_Foundations__C12_0.png",
        },
    ],

    # =========================================================================
    # MODULE 1 MAIN LIVE LAB
    # =========================================================================
    "01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb": [
        {
            "target_md_idx": 2, "code_idx": 3,
            "title": "Deterministic Four-Table Banking Environment Initialization",
            "timing": "Hour 1 (Min 08–12)",
            "spoken": (
                "Let's boot up the unified NovaPay × Apex National Bank data warehouse for our entire 16-hour analytics "
                "program. In regulated banking, Federal Reserve SR 11-7 model risk management demands exact reproducibility "
                "across every validator's laptop, so instead of relying on brittle file paths or manual downloads, this setup "
                "cell constructs four synchronized banking tables deterministically right in browser RAM.\n\n"

                "At the top, `_REQUIRED_PKGS` checks `numpy`, `pandas`, `matplotlib`, and `seaborn` using "
                "`importlib.util.find_spec(mod) is None`, running quiet `pip` installation only when a package is genuinely "
                "missing via Colab `%pip` magic or `subprocess.check_call`. We then set `sns.set_theme(style=\"whitegrid\")`, "
                "register our four brand palette constants (`NOVAPAY_NAVY`, `NOVAPAY_GOLD`, `APEX_TEAL`, `ALERT_RED`), and "
                "define `load_novapay_apex_data(seed=42)` powered by `rng = np.random.default_rng(seed)`. Using "
                "`default_rng(42)` locks NumPy's `PCG64` generator into an isolated stream immune to global `np.random.seed` "
                "mutations.\n\n"

                "Look at the four synchronized DataFrames printed upon execution: `cardholders_df` holds `1,000 rows x 16 "
                "columns` (`APEX-10001`..`APEX-11000`, including `10` extreme `$19.5k–$32k` spend outliers planted for "
                "Modules 3–4); `bureau_snapshot_df` holds `1,000 rows x 6 columns` with `9` deliberate `NaN` holes inside "
                "`credit_utilization_pct` (never zero-fill unscored bureau holes blindly!); `transactions_df` contains `6,000 "
                "rows x 7 columns` of Q1 swipes omitting `4` dormant cardholders; and `monthly_portfolio_df` tracks `24 rows "
                "x 5 columns` from Jan 2025 through Dec 2026 at `1.85%` interchange.\n\n"

                "With all four tables verified in memory down to the cent, let's jump directly into CRISP-DM Phase 2 at Cell "
                "5 to audit schema types, table grain, and our target-leakage firewall."
            ),
            "statements": [
                ("rng = np.random.default_rng(seed=42)", "Locks the seed=42 data generation engine identically across every classroom machine.", "Enables instant room debugging—when someone quotes row 5 or Q2 totals, everyone sees the exact same cent."),
                ("bureau_snapshot_df (9 deliberate NaNs)", "Slices bureau attributes and injects 9 missing credit_utilization_pct records (~0.9%).", "Plants realistic dirty-feed conditions for Module 2/4 imputation rather than sanitizing everything upfront."),
                ("transactions_df (4 dormant IDs omitted)", "Generates 6,000 card swipes excluding 4 valid zero-spend cardholders.", "Deliberately primes Module 2's inner-join data loss trap (1,000 -> 996 rows)."),
            ],
            "output_interp": "Confirms exact sizes: cardholders_df (1,000 x 16), bureau_snapshot_df (1,000 x 6, 9 Missing), transactions_df (6,000 x 7), monthly_portfolio_df (24 x 5).",
            "diagram_interp": None,
            "room_check": "Ask: 'Notice bureau_snapshot_df reports Missing: 9 right out of the gate—should we blindly fill those with 0.0%?' -> Never! 0% utilization falsely classifies an unscored borrower as risk-free.",
            "plot_file": None,
        },
        {
            "target_md_idx": 4, "code_idx": 5,
            "title": "Schema, Grain & Target Leakage Firewall Audit",
            "timing": "Hour 1 (Min 12–18)",
            "spoken": (
                "Before calculating a single KPI or fitting a model, a Principal Architect always runs a schema, grain, and "
                "leakage audit—matching CRISP-DM Phase 2 (Data Understanding). Here we inspect the account-level structure of "
                "`cardholders_df` (`1,000` rows by `16` columns), where one row represents one unique Apex cardholder, rather "
                "than `transactions_df`, where one row equals a single card swipe.\n\n"

                "Look at the two statements executing here: `display_cols` selects eight core audit columns without mutating "
                "`cardholders_df`, and `cardholders_df[display_cols].head().to_string(index=False)` prints the first five "
                "accounts (`APEX-10001` through `APEX-10005`) cleanly aligned without arbitrary `0–4` index numbers or column "
                "truncation ellipses. Right below, `cardholders_df[display_cols].dtypes` verifies exact storage types so "
                "numeric features never sneak in disguised as text strings: `customer_id` and `card_tier` remain strings "
                "(`str`), five dollar and behavioral fields carry continuous `float64` precision, and `GoodBad` stores exact "
                "`int64` (`1` = healthy non-defaulter, `0` = defaulter).\n\n"

                "Read across the five printed accounts closely: `APEX-10001` (`NovaPay Classic`, `$62.17K` income, `$5,500` "
                "limit) carries `75.45%` utilization and `$2,441.60` spend (`GoodBad = 1`), `APEX-10002` (`Platinum`, "
                "`34.55%`) spends `$3,601.19` (`GoodBad = 1`), `APEX-10003` (`Classic`, `5.09%`) spends `$312.41` (`GoodBad = "
                "1`), while `APEX-10004` (`Classic`, `$6,600` limit) hits `79.09%` utilization and defaults (`GoodBad = 0`). "
                "By contrast, VIP `APEX-10005` (`Infinite`, `$148.07K` income, `$29,500` limit) holds `23.02%` utilization "
                "with `$8,112.71` spend (`GoodBad = 1`). Crucially, `next_quarter_spend` is strictly Module 5's target and "
                "`GoodBad` is Module 6's target (alongside `true_persona` for Module 7)—leaving `next_quarter_spend` inside a "
                "live application scorecard predicting `GoodBad` creates fatal look-ahead target leakage that fakes high lab "
                "accuracy and fails completely in production.\n\n"

                "With table grain verified and our target-leakage firewall locked in, let's compute Apex's baseline "
                "descriptive unit economics in Cell 7."
            ),
            "statements": [
                ("cardholders_df[display_cols].head()", "Subsets 8 audit columns and renders the top 5 accounts without mutating the source table.", "Suppresses index=False for clean executive alignment instead of cluttering output with row numbers 0–4."),
                ("cardholders_df[display_cols].dtypes", "Displays exact machine storage types (float64, int64, str/object).", "Confirms numeric targets are true floats/ints while card_tier/customer_id stay string labels."),
            ],
            "output_interp": "Shows APEX-10001..10005 values: e.g., APEX-10001 carries $5,500 limit, 75.45% util, GoodBad = 0 (default), while APEX-10005 (Infinite) has $29,500 limit, 20.69% util, $8,112.71 spend, GoodBad = 1.",
            "diagram_interp": None,
            "room_check": "Ask: 'If I am scoring a brand-new card application today in Module 6, why is including next_quarter_spend fatal?' -> Look-ahead target leakage; next quarter hasn't occurred yet at decision time.",
            "plot_file": None,
        },
        {
            "target_md_idx": 6, "code_idx": 7,
            "title": "Portfolio Snapshot & Tier Economics Audit (Descriptive Unit Economics)",
            "timing": "Hour 1 (Min 18–26)",
            "spoken": (
                "Let's run our baseline Descriptive Analytics audit (\"What happened?\") and expose the sharp commercial risk "
                "asymmetry governing the NovaPay × Apex National Bank open-loop partnership. While NovaPay routes "
                "authorizations and Apex earns `1.85%` interchange on gross purchase volume, Apex National Bank absorbs "
                "`100%` of credit charge-offs whenever an account defaults.\n\n"

                "Trace the code top to bottom: `cardholders_df[\"prev_quarter_spend\"].sum()` totals portfolio Q1 volume, "
                "multiplying by `0.0185` yields the interchange fee pool, `.mean()` averages utilization, and "
                "`cardholders_df[\"GoodBad\"].mean() * 100` converts the binary `1/0` flag directly into healthy survival "
                "percentage (`69.20%`)—making `(1 - mean) * 100` equal the exact default rate (`30.80%`). Watch out for "
                "forgetting `1 -`: calling `GoodBad.mean()` directly reports the non-defaulter survival rate, not the default "
                "rate! Below that, `.groupby(\"card_tier\").agg(...)` computes named metrics—including `lambda s: (1 - "
                "s.mean()) * 100` for tier default rate—while `.reindex(tier_order)` enforces natural tier progression "
                "(`Classic -> Platinum -> Signature -> Infinite`) instead of Pandas' default alphabetical sorting, which "
                "would place `Infinite` second.\n\n"

                "Look at the executed numbers: `1,000` accounts generated `$3,850,911.53` in trailing spend and `$71,241.86` "
                "in interchange against `35.48%` mean utilization and `308` defaults (`30.80%`). At `1.85%` interchange, "
                "losing a single `$5,000` charge-off wipes out `$5,000 / 0.0185 = $270,270.27` of healthy spend (~`70.2` "
                "average accounts!). Now inspect the tier table: `NovaPay Platinum` (`332` accounts, `44.77%` utilization) "
                "erupts to `41.57%` default alongside `NovaPay Classic` (`278` accounts, `40.29%` default)—meaning Classic "
                "and Platinum together drive `250` of all `308` defaults (`81.2%`)—while `160` `NovaPay Infinite` VIPs "
                "generate `$1,366,385.73` (`35.48%` of total spend) at only `6.87%` default.\n\n"

                "Portfolio-wide averages clearly conceal extreme tier divergence—let's prove that visually in Cell 8 with a "
                "dual-axis macro-versus-tier figure."
            ),
            "statements": [
                ("cardholders_df['GoodBad'].mean() * 100", "Takes the mean of 1/0 binary flags to compute the exact healthy survival percentage (69.20%).", "Complements to (1 - mean) * 100 = 30.80% default rate cleanly without counting rows manually."),
                (".groupby('card_tier').agg(..., lambda s: (1 - s.mean()) * 100)", "Computes tier counts, average spend, sum spend, mean utilization, and inline default rate.", "Named aggregation makes every metric explicit instead of multi-level tuple column names."),
                (".reindex(tier_order)", "Forces logical business ordering (Classic -> Platinum -> Signature -> Infinite) instead of alphabetical sort.", "Without reindex(), alphabetical sorting scrambles tier progression (Classic, Infinite, Platinum, Signature)."),
            ],
            "output_interp": "Portfolio spend = $3,850,911.53 ($71,241.86 interchange). Tier splits: Classic (278 accts, $1,563.82, 40.29% def), Platinum (332, $2,893.51, 41.57% def), Signature (230, $4,735.38, 20.43% def), Infinite (160, $8,539.91, 6.87% def). Combined Classic+Platinum drive 250/308 = 81.2% of all defaults.",
            "diagram_interp": None,
            "room_check": "Ask: 'At 1.85% interchange and ~$5,000 charge-off per default, how much clean purchase volume does Apex need to break even on ONE bad card?' -> $5,000 / 0.0185 = $270,270.27 (~70.2 average accounts).",
            "plot_file": None,
        },
        {
            "target_md_idx": 6, "code_idx": 8,
            "title": "Visual Proof: 24-Month Macro Trend vs. Tier Divergence Dual-Axis Chart",
            "timing": "Hour 1 (Min 26–33)",
            "spoken": (
                "Let's see visually how blended portfolio averages mislead executive committees. If leadership only monitors "
                "top-line monthly volume, Apex's card program looks like an effortless growth story—yet slicing spend and "
                "default risk side-by-side across tiers uncovers an immediate structural inversion.\n\n"

                "Walk through both subplots on `fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))`: on `axes[0]`, we divide "
                "`total_portfolio_spend` by `1e6` to plot monthly volume in millions with navy markers, add "
                "`axes[0].fill_between(..., alpha=0.08)` for subtle visual grounding without hiding gridlines, and rotate "
                "date ticks `45` degrees. On `axes[1]`, `x_pos = np.arange(len(tier_order))` anchors four color-coded spend "
                "bars (`#7F8C8D` slate, `APEX_TEAL`, `NOVAPAY_NAVY`, `NOVAPAY_GOLD`), while `ax2 = axes[1].twinx()` attaches "
                "an independent right Y-axis for red diamond default percentages (`ALERT_RED`, `marker=\"D\"`).\n\n"

                "Notice two deliberate formatting safeguards on `axes[1]`: first, `ax2.grid(False)` disables secondary "
                "horizontal gridlines so misaligned twin grids never clutter the chart; second, `set_ylim` headroom (`* 1.18` "
                "on spend, `* 1.35` on default rate) guarantees the formatted loop annotations (`$1,564`..`$8,540` and "
                "`40.3%`..`6.9%`) sit cleanly inside the frame. Calling `plt.tight_layout()` and "
                "`plt.savefig(\"mod1_portfolio_overview.png\", dpi=180, bbox_inches=\"tight\")` before `plt.show()` locks the "
                "exported slide image cleanly.\n\n"

                "Look across the rendered figure: on the left panel, 24-month portfolio spend rises steadily from `$3.16M` in "
                "January 2025 to `$4.25M` in December 2026 (`+34.63%` overall growth) with mild mid-year seasonality. On the "
                "right panel, spend bars and red default diamonds form a striking X-shaped crossover: average spend marches "
                "from `$1,564` (Classic) and `$2,894` (Platinum) through `$4,735` (Signature) up to `$8,540` (Infinite), "
                "while default risk peaks at `40.3%` (Classic) and `41.6%` (Platinum) before plunging to `20.4%` (Signature) "
                "and `6.9%` (Infinite). Let's translate this business reality into our 7-module architecture in Cell 10."
            ),
            "statements": [
                ("axes[0].fill_between(..., alpha=0.08)", "Shades subtle light-navy area beneath the 24-month line chart to anchor volume magnitude.", "Subtle alpha=0.08 adds polish without obscuring gridlines."),
                ("ax2 = axes[1].twinx()", "Creates a secondary Y-axis sharing the exact same X categories (card tiers).", "Essential when plotting incompatible units ($0–$10K spend bars vs. 0–50% default rate line)."),
                ("ax2.grid(False)", "Turns off horizontal gridlines on the secondary Y-axis.", "Prevents ugly doubled/misaligned horizontal grid clutter across dual-axis charts."),
            ],
            "output_interp": "Saves mod1_portfolio_overview.png (1300 x 480) cleanly before rendering inline.",
            "diagram_interp": "Left panel: Continuous upward trajectory over 24 months (2025-01 through 2026-12) from ~$3.16M to ~$4.25M (+34.6%). Right panel: Bars step sharply upward (Classic $1,564, Platinum $2,894, Signature $4,735, Infinite $8,540), while the red diamond line peaks at Platinum (41.6%) and Classic (40.3%) before plunging through Signature (20.4%) down to Infinite (6.9%).",
            "room_check": "Ask: 'Why did we explicitly set ax2.grid(False) after creating twinx()?' -> Dual Y-axes have independent ticks; double grids clutter the slide and confuse executives.",
            "plot_file": "01_Intro_NovaPay_Apex_Blueprint__C8_0.png",
        },
        {
            "target_md_idx": 9, "code_idx": 10,
            "title": "Mapping C-Suite Questions Across the 7-Module Analytics Roadmap",
            "timing": "Hour 1 (Min 33–39)",
            "spoken": (
                "Let's complete CRISP-DM Phase 1 (Problem Definition) by mapping every C-suite question at NovaPay and Apex "
                "National Bank onto a formal 7-module machine learning roadmap. Teams that skip this framing step often "
                "deploy the wrong algorithm—building a continuous dollar regressor when Credit Risk needs a calibrated "
                "probability gate, or leaking future targets into unsupervised segmentation.\n\n"

                "Look at how concisely the code builds this architectural blueprint: `roadmap_df = pd.DataFrame([...])` "
                "constructs a clean 7-row lookup table from a list of structured Python dictionaries, where matching keys "
                "(`Module`, `Analytics_Type`, `Business_Question`, `Target_Variable`, `ML_Task`) align automatically into "
                "columns. Calling `print(roadmap_df.to_string(index=False))` forces Pandas to display every single word of "
                "`Business_Question` and `Target_Variable` across the full table width instead of truncating long text behind "
                "ellipses (`...`) or printing arbitrary `0–6` row indices.\n\n"

                "Trace the printed table using the 3-Question ML Litmus Test: Modules 1–4 progress from Problem Definition "
                "and Data Wrangling (`Clean Merged DataFrames`) through Descriptive Statistical Profiling and Diagnostic EDA "
                "(`Engineered Feature Matrix`). Then look sharply at Modules 5, 6, and 7: Module 5 predicts a continuous "
                "dollar quantity (\"How much will each cardholder spend next quarter?\") via Supervised Regression on "
                "`next_quarter_spend`; Module 6 predicts a binary outcome (\"Which accounts have high default probability?\") "
                "via Supervised Classification on `GoodBad` (`1=Good, 0=Bad`); and Module 7 drops `Target_Variable` "
                "completely (`None (Unsupervised Segments)`) to discover organic customer personas via Clustering.\n\n"

                "Locking the right target variable and ML paradigm upfront prevents wasted modeling cycles and guarantees "
                "Federal Reserve SR 11-7 audit clarity. Before touching predictive algorithms, let's prove one crucial "
                "principle about forecasting in Cell 12: predictive analytics estimates trends under uncertainty—never "
                "deterministic certainty."
            ),
            "statements": [
                ("pd.DataFrame([...])", "Builds a clean 7-row architectural lookup table mapping business questions to targets and ML paradigms.", "Locks the distinction between Supervised (Mod 5–6, labeled y) and Unsupervised (Mod 7, unlabeled X) before writing ML code."),
                (".to_string(index=False)", "Prints every column completely without Pandas truncation ellipses ('...').", "Essential when presenting multi-sentence Business_Question columns inside Colab outputs."),
            ],
            "output_interp": "Prints the 7-module architecture table pairing business mandates directly with target variables (next_quarter_spend, GoodBad, None).",
            "diagram_interp": None,
            "room_check": "Ask: 'Which column disappears completely in Module 7?' -> Target_Variable ('None — Unsupervised Segments').",
            "plot_file": None,
        },
        {
            "target_md_idx": 11, "code_idx": 12,
            "title": "Probabilistic Uncertainty Proof: Trend vs. Individual Scatter (Core r = 0.9718)",
            "timing": "Hour 1 (Min 39–47)",
            "spoken": (
                "Before building our first predictive model later in the program, let's dismantle the most dangerous "
                "executive myth in analytics: predictive models do NOT deliver 100% crystal-ball certainty for individual "
                "accounts. Mathematically, every forecast takes the form `y = f(X) + ε`, meaning real-world outcomes always "
                "retain an irreducible random shock term `ε`.\n\n"

                "Follow the code execution line by line: first we store full `corr_r`, then slice `core_df = "
                "cardholders_df[cardholders_df[\"prev_quarter_spend\"] < 16000]` to temporarily set aside the `10` extreme "
                "spend outliers (`$19.5k–$32k`) so they don't compress the entire core scatter cloud into the bottom corner. "
                "We plot actual cardholder pairs with `ax.scatter(..., alpha=0.45, s=28, color=APEX_TEAL, "
                "edgecolors=\"white\")` so overlapping density stays visible, fit a reference line via `slope, intercept = "
                "np.polyfit(..., 1)` over `100` evenly spaced `np.linspace(...)` points, and shade a `+/- $900` corridor "
                "using `ax.fill_between(x_line, y_line - 900, y_line + 900, color=NOVAPAY_GOLD, alpha=0.20)`.\n\n"

                "Notice the dynamic f-string title computes core correlation `0.97` (`0.9718` to four decimals in stdout), "
                "and we call `plt.savefig(\"mod1_predictive_uncertainty.png\", dpi=180, bbox_inches=\"tight\")` prior to "
                "`plt.show()`. Even with a remarkably strong linear correlation of `r = 0.9718`, roughly `5%–6%` of realized "
                "spending variance stems from unmeasured life events—sudden travel, job transitions, medical expenses, or "
                "wallet share shifts.\n\n"

                "Look at the rendered scatter plot: trailing quarter spend spans `$0` to `$14,000` on the horizontal axis "
                "against realized next-quarter spend up to `$17,500` vertically, with teal cardholder points clustering "
                "around the dark navy trendline inside the gold uncertainty band. Yet slice straight upward at `$4,000` "
                "trailing spend and observe real cardholders spreading roughly from `$3,600` to `$6,000` next quarter—visual "
                "proof that models forecast expected trajectories and probability bands, never guaranteed outcomes. Let's "
                "apply Module 1's skills in Cell 14's guided lab."
            ),
            "statements": [
                ("cardholders_df[cardholders_df['prev_quarter_spend'] < 16000]", "Temporarily filters out the 10 planted $19.5k–$30.3k anomalies to display clean core trend behavior.", "Keeps outliers from crushing the visual slope; Modules 3–4 examine outlier distortion systematically."),
                ("np.polyfit(core_df['prev_quarter_spend'], core_df['next_quarter_spend'], 1)", "Fits an illustrative linear expected-value line through the core scatter cloud.", "Visualizes expected value E[Y|X] separately from individual variance around the line."),
                ("ax.fill_between(x_line, y_line - 900, y_line + 900, alpha=0.20)", "Shades a +- $900 gold uncertainty band around expected predictions.", "Makes residual noise intuitive to non-technical CFOs before introducing RMSE in Module 5."),
            ],
            "output_interp": "Prints core correlation r = 0.9718 and explicitly contrasts expected portfolio trend vs. individual variance.",
            "diagram_interp": "Teal dots cluster tightly along an upward diagonal (Trailing Spend $0–$14K vs. Next-Quarter Spend $0–$17K), pierced by the Navy trendline inside a shaded gold +/- $900 probabilistic corridor; vertical scatter at any fixed X proves forecasts carry dispersion.",
            "room_check": "Ask: 'If an executive demands 100% accuracy per cardholder next quarter, how do you answer?' -> Predictive analytics estimates expected trends and risk probabilities under uncertainty—never deterministic certainty.",
            "plot_file": "01_Intro_NovaPay_Apex_Blueprint__C12_0.png",
        },
        {
            "target_md_idx": 13, "code_idx": 14,
            "title": "Module 1 Guided Practice Lab: Channel Mix, Merchant Volume & Problem Taxonomy",
            "timing": "Hour 1 (Min 47–58)",
            "spoken": (
                "Let's close Module 1 with a practical analyst checkpoint answering three concrete requests from Apex "
                "National Bank's VP of Risk using the `6,000`-row Q1 authorization log `transactions_df` and our analytics "
                "taxonomy. Every single expression here combines clean Pandas indexing with exact problem framing.\n\n"

                "Trace the reference solution line by line: first, `cross_border_share = "
                "transactions_df[\"is_cross_border\"].mean() * 100` computes the exact percentage of international transactions "
                "directly from the `0/1` indicator column—because the arithmetic mean of binary zeros and ones equals the "
                "proportion of ones (`sum / count`) without writing extra boilerplate. Second, `cat_volume = "
                "transactions_df.groupby(\"merchant_category\")[\"txn_amount\"].sum().sort_values(ascending=False)` sums Q1 "
                "dollar volume per merchant vertical and sorts strictly descending so the highest-grossing category sits "
                "cleanly at `.index[0]` with its dollar sum at `.iloc[0]`.\n\n"

                "Read the executed `seed=42` output carefully: cross-border authorizations account for `14.22%` (`853` out of "
                "`6,000` Q1 swipes, generating NovaPay's `+85` bps FX interchange uplift). Across merchant categories, "
                "`Groceries` tops volume at `$131,573.26`, followed by `Dining` (`$117,365.86`), `E-Commerce` "
                "(`$111,008.96`), `Travel & Airlines` (`$75,098.47`), `Fuel` (`$60,991.42`), and `Luxury Retail` "
                "(`$30,367.79`). Below the ranking, check the three framing classifications: Request A (\"What was our total "
                "Dining spend last quarter?\") summarizes historical transactions and is strictly Descriptive Analytics; "
                "Request B (\"Predict next-quarter spend for APEX-10042\") outputs a continuous dollar figure (Predictive – "
                "Regression); and Request C (\"Flag whether APEX-10042 will default\") predicts a binary `0/1` risk class "
                "(Predictive – Classification).\n\n"

                "With Module 1's unit economics, CRISP-DM framing, and uncertainty principles locked in, we are ready for "
                "Module 2 (`00_PreRead_Mod2` and `02_Python_NumPy_Pandas_Viz.ipynb`), where we tackle NumPy internals, the "
                "`1,000 -> 996` relational join trap, and diagnostic visualizations."
            ),
            "statements": [
                ("transactions_df['is_cross_border'].mean() * 100", "Computes exact cross-border percentage directly from 0/1 indicator flags.", "Demonstrates a recurring Pandas shortcut: mean of binary 0/1 equals proportion of 1s."),
                (".groupby('merchant_category')['txn_amount'].sum().sort_values(ascending=False)", "Aggregates dollar volume by merchant category and ranks descending.", "Uses index[0] / iloc[0] cleanly after sorting descending to extract the top merchant winner."),
            ],
            "output_interp": "Cross-border share = 14.22% of 6,000 Q1 transactions. Top category = Groceries ($131,573.26), followed by Dining ($117,365.86). Classifies A -> Descriptive, B -> Predictive Regression, C -> Predictive Classification.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why is Request A (\"What was total Dining spend last quarter?\") NOT Predictive Analytics?' -> It summarizes historical past telemetry; only B and C estimate unknown future outcomes.",
            "plot_file": None,
        },
    ],

    # =========================================================================
    # MODULE 2 PRE-READ
    # =========================================================================
    "02_Mod2_Python_NumPy_Pandas_Viz/00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Pre-Read Data Setup & Shared Environment Verification",
            "timing": "Pre-Class / Min 0–2",
            "spoken": (
                "Let's initialize the Module 2 Pre-Read runtime using the exact same `seed=42` NovaPay × Apex National Bank "
                "tables we explored in Module 1. By keeping the underlying credit-card schema consistent, every syntax drill "
                "on `try / except` debugging, NumPy array attributes, `.loc` versus `.iloc` slicing, relational joins, and "
                "Seaborn chart grammar maps straight onto live banking records instead of disposable toy data.\n\n"

                "At the top, `_REQUIRED_PKGS` checks seven foundational libraries—`numpy`, `pandas`, `matplotlib`, `seaborn`, "
                "`scipy`, `sklearn` (`scikit-learn`), and `statsmodels`—using `importlib.util.find_spec(mod) is None` so "
                "already-installed packages load instantly without triggering redundant `pip` calls. Only if `_missing` finds "
                "absent dependencies does the cell fall back cleanly to `%pip install -q` inside Colab/Jupyter via "
                "`get_ipython()` or `subprocess.check_call([sys.executable, \"-m\", \"pip\", \"install\", \"-q\", *_missing])`. Next, "
                "`sns.set_theme(style=\"whitegrid\")` standardizes plot grids and registers five brand hex colors "
                "(`NOVAPAY_NAVY`, `NOVAPAY_GOLD`, `APEX_TEAL`, `ALERT_RED`, `SLATE_GRAY`).\n\n"

                "Inside `load_novapay_apex_data(seed=42)`, calling `np.random.default_rng(seed)` isolates NumPy's `PCG64` "
                "random stream—superior to mutable global `np.random.seed(42)` state—and materializes four synchronized "
                "tables in RAM: `cardholders_df` (`1,000 x 16` across four personas with `10` extreme spend outliers), "
                "`bureau_snapshot_df` (`1,000 x 6` carrying `9` intentional `NaN` values in `credit_utilization_pct`), "
                "`transactions_df` (`6,000 x 7` Q1 swipes across `996` active accounts, leaving `4` dormant IDs unswiped), "
                "and `monthly_portfolio_df` (`24 x 5` at `1.85%` interchange).\n\n"

                "Look closely as the confirmation line prints `cardholders_df: (1000, 16)`. Now let's move into Cell 4 to "
                "master NumPy `ndarray` attributes, exception handling, and reshaping mechanics."
            ),
            "statements": [
                ("load_novapay_apex_data(seed=42)", "Materializes identical seed=42 NovaPay tables locally in RAM.", "Prevents context switching between synthetic toy toys and real portfolio tables."),
            ],
            "output_interp": "Confirms cardholders_df (1,000 x 16) is loaded cleanly with palette hex constants ready.",
            "diagram_interp": None,
            "room_check": "Confirm all participants see the Connected message before proceeding to Cell 4.",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "NumPy Mechanics: Attributes vs. Functions, reshape(), resize(), & astype()",
            "timing": "Pre-Class / Min 2–7",
            "spoken": (
                "Every numeric column inside a Pandas DataFrame wraps a contiguous C-memory NumPy `ndarray`, making array "
                "internals essential before aggregating NovaPay's monthly portfolio telemetry. Let's examine four critical "
                "NumPy mechanics—attribute-versus-function parentheses, `axis` summation, `reshape()` versus `resize()`, and "
                "`.astype()` casting—directly on Apex's 2025 monthly spend.\n\n"

                "First, `spend_2025 = monthly_portfolio_df[\"total_portfolio_spend\"].iloc[:12].to_numpy()` extracts the first "
                "`12` months into a 1D `float64` array. Notice `.shape` (`(12,)`), `.ndim` (`1`), `.dtype` (`float64`), and "
                "`.size` (`12`) are metadata properties with NO parentheses, whereas `np.size(spend_2025)` is a standalone "
                "function that takes parentheses. Inside `try / except TypeError as err:`, calling `spend_2025.size()` "
                "intentionally triggers `TypeError: 'int' object is not callable` because `.size` already evaluates to "
                "integer `12`—wrapping that trap in `try / except` lets us see the exact failure without halting notebook "
                "execution.\n\n"

                "Next, `qtr_mat = spend_2025.reshape(4, 3)` reorganizes those `12` months into `4` Quarters by `3` Months "
                "while leaving `spend_2025.shape` untouched at `(12,)`; requesting `(4, 4)` would fail loudly with "
                "`ValueError` because `16 != 12`. Calling `np.round(qtr_mat.sum(axis=1), 2)` sums horizontally across the `3` "
                "monthly columns (`axis=1`) to return 2025 quarterly totals `[$9,637,086.51, $10,279,815.76, $10,203,826.86, "
                "$10,482,137.98]`, whereas `axis=0` would collapse vertically down quarters and yield three month-slot sums. "
                "By contrast, `arr_copy.resize((2, 6))` mutates in place (requiring `.copy()` first), "
                "`np.resize(np.array([10, 20, 30]), (2, 3))` repeats values cyclically `[[10, 20, 30], [10, 20, 30]]` instead "
                "of rejecting mismatched shapes, and `.astype(np.int64)` cleanly casts the first three limits from floats "
                "into `[5500, 8400, 9200]`.\n\n"

                "Always favor non-mutating `.reshape()` over in-place or cyclic resizing in banking pipelines so upstream "
                "totals never silently corrupt. Next, let's audit custom-indexed DataFrames and `NaN` counts in Cell 6."
            ),
            "statements": [
                ("spend_2025.shape / .ndim / .dtype / .size", "Inspects array dimensions, axis count, element numeric type, and total cell count (NO parentheses).", "Attribute reads are instant metadata properties, NOT callable methods."),
                ("try: _ = spend_2025.size() except TypeError", "Intentionally catches the classic .size() vs np.size() syntax bug safely without halting execution.", "Teaches learners to recognize 'int object is not callable' immediately during live debugging."),
                ("spend_2025.reshape(4, 3) vs. arr_copy.resize((2, 6))", "reshape returns a new (4, 3) view keeping original (12,) untouched; .resize() mutates in place.", "Prefer .reshape() in analytical scripts; note np.resize([10,20,30], (2,3)) cyclically repeats values when enlarged!"),
                (".astype(np.int64)", "Returns a new array casting float limits cleanly to 64-bit integers.", "Safe non-mutating way to convert currency or binary flags without altering the source array."),
            ],
            "output_interp": "Shows shape=(12,), ndim=1, size=12, quarterly axis=1 sums, unchanged original (12,) shape, cyclic np.resize repeat [[10,20,30],[10,20,30]], and int64 limit cast.",
            "diagram_interp": None,
            "room_check": "Ask: 'Suppose you call spend_2025.reshape(4, 4) on 12 monthly figures—why does NumPy raise ValueError?' -> 4*4 = 16 elements cannot match size 12.",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "DataFrame Creation with Custom Index Labels & Double .sum().sum() NaN Audit",
            "timing": "Pre-Class / Min 7–11",
            "spoken": (
                "Before joining tables or fitting credit scorecards at Apex National Bank, we need to understand how Pandas "
                "indexes rows and represents missing observations using IEEE-754 `np.nan` (\"Not a Number\"). This cell pairs a "
                "classic 10-row `Scores` practice table alongside our `1,000`-row external `bureau_snapshot_df` feed to "
                "practice programmatic missingness audits.\n\n"

                "Inspect `Scores = pd.DataFrame(exam_data, index=labels)`: four lists (`name`, `score`, `attempts`, `qualify` "
                "holding `\"yes\"`/`\"no\"` strings) combine into a `10 x 4` table with custom string row keys `'a'` through "
                "`'j'` mapped onto hidden integer positions `0` through `9`. Notice `exam_data[\"score\"]` mixes numeric "
                "entries (`12.5`, `9`, `16.5`, `20`, `14.5`, `8`, `19`) with two `np.nan` placeholders; because standard "
                "integer arrays cannot represent missingness, Pandas automatically upcasts `score` to `float64` (`9.0`, "
                "`20.0`, `19.0`). Next, contrast `Scores.isnull().sum()`—which returns an `int64` Series counting `True = 1` "
                "nulls vertically per column (converted via `.to_dict()`)—against chained `Scores.isnull().sum().sum()`, "
                "which sums across columns to produce one scalar total. Remember `.isnull()` is a method requiring `()`; "
                "writing `df[isnull.sum()]` triggers `NameError`.\n\n"

                "Read both executed audits side-by-side: `Scores` reports `{'name': 0, 'score': 2, 'attempts': 0, 'qualify': "
                "0}` for a table total of `2` missing cells (row `'d'` James and row `'h'` Laura). Running the exact same "
                "expression on `bureau_snapshot_df` (`1,000 x 6`, covering `annual_income_k`, `credit_limit`, "
                "`prev_quarter_spend`, `credit_utilization_pct`, `tenure_months`, and `late_payments_12m`) returns `0` nulls "
                "in five columns and isolates all `9` missing entries (`0.9%`) exclusively inside `credit_utilization_pct`.\n\n"

                "Locating missingness by column upfront stops pipelines from blindly dropping healthy records or zero-filling "
                "unscored bureau holes. Next, let's master `.loc` versus `.iloc` slicing boundaries and named `groupby` "
                "aggregations in Cell 8."
            ),
            "statements": [
                ("pd.DataFrame(exam_data, index=labels)", "Builds a 10-row DataFrame assigning custom string row index labels 'a' through 'j'.", "Distinguishes explicit string labels (.loc) from hidden integer positions 0..9 (.iloc)."),
                ("Scores.isnull().sum().sum()", "First .sum() sums True=1 per column; second .sum() aggregates across all columns into scalar total (2).", "Pairs nicely with bureau_snapshot_df.isnull().sum().sum() = 9 across 1,000 rows."),
            ],
            "output_interp": "Displays Scores ('a'..'j' with James and Laura NaNs = 2) and verifies bureau_snapshot_df holds exactly 9 NaNs inside credit_utilization_pct.",
            "diagram_interp": None,
            "room_check": "Ask: 'What syntax error happens if someone writes df[isnull.sum()] instead of df.isnull().sum()?' -> NameError/SyntaxError; isnull() is a method on DataFrames.",
            "plot_file": None,
        },
        {
            "target_md_idx": 7, "code_idx": 8,
            "title": "Indexing Boundaries (.loc Inclusive vs. .iloc Exclusive) & Named GroupBy",
            "timing": "Pre-Class / Min 11–15",
            "spoken": (
                "Let's master one of Pandas' sharpest slicing gotchas—inclusive label boundaries (`.loc`) versus half-open "
                "integer boundaries (`.iloc`)—before applying compound boolean filters and named aggregations to Apex "
                "cardholders. Confusing slice endpoints or Python bitwise precedence silently drops boundary rows or crashes "
                "filters with `TypeError`.\n\n"

                "Compare the first two prints carefully: `Scores.loc[\"d\":\"f\", [\"name\", \"score\"]]` selects by string row and "
                "column labels and INCLUDES endpoint `'f'` (`d`, `e`, `f`), whereas `Scores.iloc[3:6, [0, 1]]` selects by "
                "0-based integer positions `[3, 6)` and STOPS BEFORE position `6` (returning positions `3`, `4`, `5`—the "
                "exact same three exam records: James, Emily, and Michael). Next, we isolate `sample_cards = "
                "cardholders_df.head(20)` and combine row filtering with explicit projection `[\"customer_id\", \"card_tier\", "
                "\"credit_utilization_pct\", \"late_payments_12m\", \"GoodBad\"]` inside one atomic `.loc[mask, cols]` statement: "
                "`(sample_cards[\"credit_utilization_pct\"] > 50.0) & (sample_cards[\"late_payments_12m\"] >= 1)`. Wrapping each "
                "comparison in parentheses is mandatory because bitwise `&` binds tighter than `>` or `>=` (and using "
                "Python's `and` keyword raises `ValueError: The truth value of a Series is ambiguous`), while single-step "
                "`.loc` avoids `SettingWithCopyWarning` from chained `df[cond][cols]`.\n\n"

                "Below that, `cardholders_df.head(100).groupby(\"card_tier\", as_index=False).agg(accts=..., avg_spend=...)` "
                "builds flat named summary columns keeping `card_tier` as a regular column via `as_index=False`, printed via "
                "`.round(2).to_string(index=False)`. In the output, `high_util` flags `6` stressed accounts in the first `20` "
                "rows (`APEX-10004` at `79.09%`, `APEX-10007` at `59.03%`, `APEX-10008` at `82.37%`, and `APEX-10013` at "
                "`72.72%` all defaulted with `GoodBad = 0`, alongside `APEX-10001` and `APEX-10017` at `GoodBad = 1`), while "
                "the first-100 rollup reports `Classic` (`28`, `$1,861.42`), `Infinite` (`15`, `$8,316.74`), `Platinum` "
                "(`36`, `$3,047.60`), and `Signature` (`21`, `$6,744.89`).\n\n"

                "Clean `.loc` masks and flat `as_index=False` tables feed straight into relational joins—so let's preview the "
                "four-dormant-card inner-join drop in Cell 10."
            ),
            "statements": [
                ("Scores.loc['d':'f', ['name', 'score']]", "Label-based selection: end label 'f' IS INCLUDED.", "Label slicing is inclusive on both sides because string indices don't follow 0-up arithmetic."),
                ("Scores.iloc[3:6, [0, 1]]", "Integer-position selection: stops BEFORE row index 6 (rows 3, 4, 5).", "Matches standard Python list slicing semantics [start:stop)."),
                ("(cond1) & (cond2)", "Compound element-wise boolean filter requiring parentheses around each comparison.", "Omitting parentheses raises TypeError because bitwise & binds tighter than > or == in Python."),
                (".groupby('card_tier', as_index=False).agg(accts=('customer_id', 'count'), ...)", "Named aggregation keeping card_tier as a flat column rather than a row index.", "Prevents downstream merge errors and multi-index tuple headers."),
            ],
            "output_interp": "Shows identical d,e,f subset from .loc vs .iloc, prints high-util accounts (>50% util & 1+ late) from the first 20 rows, and summarizes first 100 cardholders by tier.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why did Pandas raise TypeError if I forget parentheses in s['a'] > 5 & s['b'] == 1?' -> Operator precedence parses 5 & s['b'] first unless wrapped in (...).",
            "plot_file": None,
        },
        {
            "target_md_idx": 9, "code_idx": 10,
            "title": "Relational Combining Preview: The 4 Dormant Cards Inner-Join Drop",
            "timing": "Pre-Class / Min 15–19",
            "spoken": (
                "Let's expose a silent data-integrity failure that breaks banking ETL jobs every day: default inner joins "
                "quietly dropping valid zero-activity customers. Here we pull a three-account slice—`APEX-10001`, "
                "`APEX-10002`, and dormant `APEX-10168`—to compare `pd.merge()`, `df.join()`, and `pd.concat()` side-by-side.\n\n"

                "First, `mini_cards` filters those three accounts via `.isin([...])` and selects `[\"customer_id\", "
                "\"card_tier\", \"credit_limit\"]`, while `mini_txn_rollup` counts Q1 swipes per `customer_id` using "
                "`transactions_df.groupby(\"customer_id\", as_index=False).agg(txn_cnt=(\"txn_id\", \"count\"))`. Running "
                "`pd.merge(mini_cards, mini_txn_rollup, on=\"customer_id\", how=\"inner\")`—which is also `pd.merge()`'s default "
                "if `how` is omitted—keeps only keys present in BOTH tables, silently erasing `APEX-10168` (`$9,800` Platinum "
                "limit, `0` Q1 swipes) with zero warnings! Switching to `how=\"left\"` chained with `.fillna({\"txn_cnt\": 0})` "
                "preserves all three accounts and replaces the missing count cleanly with `0.0` (notice `NaN` prior to "
                "filling upcasts `txn_cnt` from integer `5` to `float64` `5.0`).\n\n"

                "Look at the two remaining combiners below: calling `.set_index(\"customer_id\")` on both frames lets "
                "`mini_cards.set_index(\"customer_id\").join(mini_txn_rollup.set_index(\"customer_id\"), how=\"left\")` execute the "
                "identical left join on the DataFrame Index rather than a column key, returning shape `(3, 3)`. Then `jan = "
                "transactions_df[transactions_df[\"txn_date\"].dt.month == 1].head(2)` and `feb = ... == 2` extract two January "
                "and two February swipes stacked vertically across identical 7-column schemas via `pd.concat([jan, feb], "
                "axis=0, ignore_index=True)` into `(4, 7)`—passing `ignore_index=True` resets a fresh `0..3` row index so "
                "original slice labels never collide. Notice the printed proof: inner merge returns only `2` rows "
                "(`APEX-10001` = `5`, `APEX-10002` = `10`), while left merge preserves all `3` accounts with `APEX-10168` "
                "accurately recorded at `0.0`.\n\n"

                "Always left-join from master customer tables and verify row counts before and after merging. Next, let's "
                "review chart selection grammar in Cell 12."
            ),
            "statements": [
                ("pd.merge(mini_cards, mini_txn_rollup, on='customer_id', how='inner')", "Retains only keys present in BOTH tables—silently dropping APEX-10168 (0 Q1 swipes).", "Dangerous default when auditing master cardholder tables against sparse transaction logs."),
                ("how='left' + .fillna({'txn_cnt': 0})", "Retains every master cardholder and fills missing transaction rollups explicitly with 0.", "Correct pattern whenever joining customer master tables to behavioral logs."),
                ("left.set_index('customer_id').join(right.set_index(...), how='left')", "Index-aligned relational join mirroring pd.merge cleanly when keys already sit on the index.", "Cleaner syntax when chaining multiple tables sharing the same index key."),
                ("pd.concat([jan, feb], axis=0, ignore_index=True)", "Stacks rows vertically and resets a fresh 0..N index cleanly.", "Without ignore_index=True, original indices collide (multiple rows sharing index 42)."),
            ],
            "output_interp": "Inner merge prints 2 rows (APEX-10168 vanished!); Left merge prints all 3 rows with APEX-10168 preserved cleanly at txn_cnt = 0.0.",
            "diagram_interp": None,
            "room_check": "Ask: 'When merging 1,000 cardholders with transaction summaries across 996 transacting IDs, what join protects the 4 dormant accounts?' -> how='left'.",
            "plot_file": None,
        },
        {
            "target_md_idx": 11, "code_idx": 12,
            "title": "Seaborn & Matplotlib Grammar Trio (Scatter, Boxplot, Barplot)",
            "timing": "Pre-Class / Min 19–24",
            "spoken": (
                "Let's practice selecting the right Seaborn visualization primitive for each analytical question across a "
                "synchronized three-panel figure. Choosing visual encodings deliberately—scatter plots for two continuous "
                "features, boxplots for distribution quantiles and outliers, and sorted bar plots for category means—keeps "
                "executive decks crisp and distortion-free.\n\n"

                "Trace `fig, axes = plt.subplots(1, 3, figsize=(15.2, 4.0))` left to right: first, we slice `sample_150 = "
                "cardholders_df[cardholders_df[\"prev_quarter_spend\"] < 16000].head(150)` and pass `x=\"annual_income_k\", "
                "y=\"prev_quarter_spend\", hue=\"card_tier\", alpha=0.75, ax=axes[0]` into `sns.scatterplot()`, keeping "
                "`alpha=0.75` so dense clusters stay visible and filtering `< 16000` strictly on scatter so extreme spikes "
                "don't flatten normal accounts into the bottom edge. Second, on `axes[1]`, "
                "`sns.boxplot(data=cardholders_df.head(200), ..., order=tier_order, flierprops=dict(marker=\"o\", "
                "markerfacecolor=ALERT_RED, markersize=5))` inspects unfiltered records so `1.5 x IQR` outlier fliers pop in "
                "bright red. Third, on `axes[2]`, `sns.barplot(data=cardholders_df, ..., order=tier_order, hue=\"card_tier\", "
                "legend=False, errorbar=None)` computes mean Q1 spend across all `1,000` accounts—using modern Seaborn "
                "`errorbar=None` instead of deprecated `ci=None` to remove sampling whiskers and pairing `hue=` with "
                "`legend=False` for palette compliance.\n\n"

                "Explicit titles (`Scatter: Income vs. Spend (150 Accts)`, `Boxplot: Outlier Detection (200 Accts)`, "
                "`sns.barplot: Mean Q1 Spend by Tier`), `tick_params(axis=\"x\", rotation=20)`, `plt.tight_layout()`, and "
                "`plt.savefig(\"preread2_viz_grammar.png\", dpi=150)` before `plt.show()` guarantee a crisp, non-blank PNG "
                "export.\n\n"

                "Inspect all three rendered panels: Left Scatter separates a dense lower-left mass cluster (`$30K–$105K` "
                "income, `<$5,200` spend) from an upper-right Infinite/Signature cluster (`$120K–$170K` income, "
                "`$5,200–$11,500` spend); Middle Boxplot keeps quartile boxes compact below `$10,000` while red outlier "
                "circles jump near `$28,900` (Platinum) and `$20,400–$28,400` (Signature); and Right Barplot rises cleanly "
                "from Classic (`~$1,564`) through Platinum (`~$2,894`) and Signature (`~$4,735`) to Infinite (`~$8,540`). We "
                "are ready for Module 2's main 4-hour engineering notebook."
            ),
            "statements": [
                ("sns.scatterplot(..., hue='card_tier', alpha=0.75)", "Maps 2 numeric axes + categorical tier color with slight transparency.", "Transparency (alpha) prevents dense overlapping dots from hiding sample density."),
                ("sns.boxplot(..., flierprops=dict(marker='o', markerfacecolor=ALERT_RED))", "Renders Q1-Median-Q3 box, 1.5*IQR whiskers, and highlights extreme outliers in red.", "Best instant diagnostic visual to expose anomalies prior to modeling."),
                ("sns.barplot(..., errorbar=None)", "Plots average spend per tier without black bootstrapped confidence interval bars.", "Updated Seaborn v0.12+ parameter replacing deprecated ci=None."),
            ],
            "output_interp": "Renders a clean 3-panel Matplotlib/Seaborn figure saved to preread2_viz_grammar.png.",
            "diagram_interp": "Left: Income vs. Spend scatter clusters upward by tier. Middle: Boxplot flags red anomaly fliers clearly above the bulk box/whiskers. Right: Barplot shows Clean tier spend hierarchy rising from Classic to Infinite.",
            "room_check": "Ask: 'Which parameter replaced deprecated ci=None in modern Seaborn?' -> errorbar=None.",
            "plot_file": "00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs__C12_0.png",
        },
    ],

    # =========================================================================
    # MODULE 2 MAIN LIVE LAB
    # =========================================================================
    "02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Module 2 Stack Version Audit (Pandas Built on Top of NumPy)",
            "timing": "Hour 2 (Min 00–05)",
            "spoken": (
                "Welcome to Module 2's four-hour data engineering and visualization lab on the NovaPay × Apex National Bank "
                "warehouse. Just like in Module 1, this standalone initialization cell rebuilds our deterministic `seed=42` "
                "data ecosystem in browser RAM while auditing the active runtime versions of the five-layer Python analytics "
                "stack.\n\n"

                "At the top, `_REQUIRED_PKGS` checks five core libraries—`numpy`, `pandas`, `matplotlib`, `seaborn`, and "
                "`sklearn` (`scikit-learn`)—using `importlib.util.find_spec(mod) is None`. Only if `_missing` is non-empty "
                "does the fallback check `get_ipython()` to invoke `%pip install -q` in Colab/Jupyter or "
                "`subprocess.check_call([sys.executable, \"-m\", \"pip\", \"install\", \"-q\", *_missing])` in pure Python—preventing "
                "slow, redundant reinstalls. We enable `sns.set_theme(style=\"whitegrid\")`, register five shared visual "
                "palette constants (`NOVAPAY_NAVY`, `NOVAPAY_GOLD`, `APEX_TEAL`, `ALERT_RED`, `SLATE_GRAY`), and invoke "
                "`load_novapay_apex_data(seed=42)` powered by `np.random.default_rng(seed)` (`PCG64`), generating four latent "
                "personas (`Affluent Global Traveler`, `Everyday Prime Transactor`, `High-Utilization Revolver`, `Dormant / "
                "Low-Engagement`) identically across every seat.\n\n"

                "Look at the executed runtime audit printout: `NumPy 2.5.5`, `Pandas 3.1.2 (built on top of NumPy!)`, "
                "`Matplotlib 3.11.2`, `Seaborn 0.13.2`, and `Scikit-Learn 1.10.0`. Checking active library versions upfront "
                "eliminates silent parameter drift across environments—confirming Seaborn `0.13.2` supports `errorbar=None` "
                "and verifying `sklearn` is ready for Modules 4–7, while seeing Pandas sit directly atop NumPy explains why "
                "vectorized operations run at compiled C speed.\n\n"

                "With `cardholders_df` (`1,000 x 16`), `bureau_snapshot_df` (`9` missing cells), `transactions_df` (`6,000` "
                "swipes across `996` active IDs), and `monthly_portfolio_df` (`24` months) verified in memory, let's move "
                "into Cell 4 to encode NovaPay's pricing and risk policy rules in core Python."
            ),
            "statements": [
                ("pd.__version__ / np.__version__ / sklearn.__version__", "Prints live package versions powering the zero-install environment.", "Verifying library versions first eliminates mystery parameter mismatches across student notebooks."),
            ],
            "output_interp": "Prints installed versions of NumPy, Pandas, Matplotlib, Seaborn, and Scikit-Learn plus all 4 canonical seed=42 tables.",
            "diagram_interp": None,
            "room_check": "Ask: 'Which core engine sits directly beneath Pandas DataFrames in memory?' -> NumPy C-arrays.",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "Core Python Functions, Tier Fee Dictionaries & Batch List Comprehensions",
            "timing": "Hour 2 (Min 05–20)",
            "spoken": (
                "Before slicing million-row DataFrames, Solution Architects encode commercial fee schedules and underwriting "
                "rules into clean, auditable Python functions. Under Federal Reserve SR 11-7 governance, keeping pricing and "
                "risk cutoffs inside typed, single-source-of-truth functions prevents threshold drift across notebooks and "
                "lets Risk Committees inspect logic line by line.\n\n"

                "Trace the three constructs in execution order: first, `sample_account` models `APEX-10005` (`NovaPay "
                "Infinite`, `$29,500` limit, `$8,112.71` Q1 spend, `38.5%` cross-border share) as a key-value dictionary "
                "mirroring live payment-gateway JSON payloads. Second, `calculate_novapay_interchange(spend_usd: float, "
                "card_tier: str, is_cross_border: bool = False) -> float` declares explicit type hints, queries "
                "`tier_rates.get(card_tier, 0.0150)` (`1.45%` Classic, `1.65%` Platinum, `1.95%` Signature, `2.25%` Infinite, "
                "`1.50%` safe fallback avoiding `KeyError`), and adds ternary `fx_bonus = 0.0085 if is_cross_border else 0.0` "
                "(`85` bps) before `round(..., 2)`. Third, `assign_risk_band(util_pct: float, late_payments: int) -> str` "
                "evaluates severe thresholds FIRST (`if late_payments >= 2 or util_pct >= 80.0: return \"High Risk\"`) before "
                "`elif late_payments == 1 or util_pct >= 50.0:`—because `or` short-circuits, even `0` late payments at `85%` "
                "utilization triggers `High Risk`, whereas swapping those branches would trap maxed-out accounts in `Medium "
                "Risk`.\n\n"

                "Below the functions, two list comprehensions filter `sample_txns` for swipes `>= $1,000` and score "
                "cross-border Infinite fees (`3.10%`) in concise single-line expressions. Look at the executed output: "
                "`APEX-10005` yields `$182.54` domestic (`2.25%`) versus `$251.49` cross-border (`3.10%`), high-value "
                "transactions `[1280.0, 2450.0, 3100.0]` yield `[39.68, 75.95, 96.1]`, and `assign_risk_band(79.0, 1)` "
                "returns `Medium Risk` because `79.0 < 80.0` and `late_payments == 1 < 2`.\n\n"

                "Having verified single-account policy logic in pure Python, let's scale up to vectorized NumPy arrays across "
                "full portfolio time series in Cell 6."
            ),
            "statements": [
                ("sample_account = {'customer_id': 'APEX-10005', ...}", "Models a single cardholder record cleanly in a key-value Python dict.", "Mirrors JSON payloads sent by payment gateways and REST scoring APIs."),
                ("tier_rates.get(card_tier, 0.0150)", "Looks up base tier interchange bps with a safe 1.50% fallback.", "Guarantees zero KeyError outages on future new tier names."),
                ("if late_payments >= 2 or util_pct >= 80.0: return 'High Risk'", "Multi-condition OR gate prioritizing severe delinquency or maxed utilization first.", "Notice evaluating >= 80% before >= 50% ensures 79% + Late=1 falls accurately into Medium Risk? Wait—check: 79% < 80% and late=1 satisfies elif -> Medium Risk!"),
                ("[amt for amt in sample_txns if amt >= 1000.0]", "Filters high-value purchases in one readable list comprehension before batch-scoring fees.", "Demonstrates map+filter transformation cleanly in core Python."),
            ],
            "output_interp": "APEX-10005 Infinite ($8,112.71) returns $182.54 domestic vs. $251.49 cross-border fee; filters [1280.0, 2450.0, 3100.0] and classifies (79%, Late=1) -> Medium Risk.",
            "diagram_interp": None,
            "room_check": "Ask: 'What happens if util_pct is 85% and late_payments is 0?' -> First branch triggers High Risk because `or` only needs one condition True.",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "NumPy Array Inspection (.shape/.size vs .size()) & Vectorized YoY Growth",
            "timing": "Hour 2 (Min 20–35)",
            "spoken": (
                "Let's examine NumPy `ndarray` internals—the contiguous C-memory array engine powering Pandas—and demonstrate "
                "how vectorization computes an entire year of NovaPay × Apex growth rates in one loop-free expression. "
                "Understanding array attributes versus functions also eliminates one of Python's most frequent beginner "
                "runtime errors.\n\n"

                "Start by slicing `spend_2025 = monthly_portfolio_df[\"total_portfolio_spend\"].iloc[:12].to_numpy()` "
                "(January–December 2025, `12` rows) and `spend_2026 = ...iloc[12:].to_numpy()` (January–December 2026, `12` "
                "rows), extracting explicit 1D arrays via modern `.to_numpy()` rather than legacy `.values`. Inspecting "
                "metadata properties requires NO parentheses: `type(spend_2025)` prints `<class 'numpy.ndarray'>`, `.dtype` "
                "prints `float64`, `.ndim` prints `1`, `.shape` prints `(12,)`, and `.size` prints `12`—matching standalone "
                "function `np.size(spend_2025)`. Watch the `try / except TypeError as err:` block prove why parentheses break "
                "attributes: calling `spend_2025.size()` tries to invoke the integer `12` like a function and raises "
                "`TypeError: 'int' object is not callable`.\n\n"

                "Next, look at `yoy_growth_pct = ((spend_2026 - spend_2025) / spend_2025) * 100` printed cleanly via "
                "`np.round(yoy_growth_pct, 2)`: unlike Python `list`s—where subtracting two lists raises `TypeError`—NumPy "
                "subtracts and divides all `12` aligned month pairs simultaneously in compiled C loops with zero per-element "
                "Python type-checking overhead, running 50–100x faster than Python `for` loops. Below that, "
                "`type(cardholders_df['credit_limit'].values)` prints `<class 'numpy.ndarray'>`, proving literally that "
                "Pandas DataFrame columns wrap NumPy arrays in memory.\n\n"

                "Read the executed 2026-versus-2025 YoY growth array across all 12 months: `[16.87, 24.75, 22.18, 19.62, "
                "15.38, 15.77, 17.7, 13.53, 16.75, 19.83, 22.4, 17.01]` percent—spanning `+13.53%` in August up to `+24.75%` "
                "in February and averaging a robust `+18.48%` YoY portfolio expansion. Now let's move into Cell 7 to reshape "
                "1D monthly vectors into 2D quarterly matrices without falling into in-place `.resize()` traps."
            ),
            "statements": [
                ("monthly_portfolio_df['total_portfolio_spend'].iloc[:12].to_numpy()", "Extracts 2025 monthly spend directly as a contiguous 1D NumPy ndarray.", "Modern Pandas standard replacing older .values when wanting explicit array semantics."),
                ("spend_2025.size vs. np.size(spend_2025)", "Reads the integer attribute vs. calling the standalone NumPy function.", "Demonstrates inside try/except why .size() crashes with TypeError: 'int' object is not callable."),
                ("((spend_2026 - spend_2025) / spend_2025) * 100", "Element-wise C-speed vectorized arithmetic across all 12 month pairs simultaneously.", "Up to 50–100x faster than Python loops and cleanly handles array broadcasting."),
                ("type(cardholders_df['credit_limit'].values)", "Inspects underlying DataFrame storage backing.", "Proves literally that Pandas columns sit directly atop numpy.ndarray memory."),
            ],
            "output_interp": "Shows ndarray attributes (float64, ndim=1, shape=(12,), size=12), catches TypeError safely, and reports 12 monthly YoY rates averaging +18.48% growth.",
            "diagram_interp": None,
            "room_check": "Ask: 'In one word, why is `arr1 + arr2` in NumPy so much faster than a Python for-loop?' -> Vectorization (compiled contiguous C loops without per-element Python type checks).",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 7,
            "title": "Array Dimensionality: .reshape(4, 3) vs. In-Place .resize() vs. np.resize()",
            "timing": "Hour 2 (Min 35–48)",
            "spoken": (
                "Let's master array dimensionality transformations—contrasting non-destructive `.reshape()` against in-place "
                "`.resize()`, cyclic `np.resize()`, and `.astype()` casting on Apex's 2025 monthly spend. In treasury "
                "reporting, confusing view-based reshaping with mutating or cyclically repeating resizes can silently distort "
                "multi-million-dollar quarterly rollups.\n\n"

                "Trace `qtr_matrix = spend_2025.reshape(4, 3)` first: reshaping our `12`-element vector into `4` Quarters by "
                "`3` Months returns a `(4, 3)` view (`size = 12`, displayed cleanly via `np.round(qtr_matrix / 1e6, 3)` from "
                "`3.16` to `3.635` `$M`) while keeping `spend_2025.shape` untouched at `(12,)` and enforcing exact product "
                "parity (`4 * 3 == 12`, raising `ValueError` on mismatched shapes). Next, `qtr_totals = "
                "qtr_matrix.sum(axis=1)` sums horizontally across the `3` monthly columns (`axis=1`) and "
                "`enumerate(qtr_totals, start=1)` prints `2025 Q1..Q4` totals; passing `axis=0` instead would sum vertically "
                "down quarters and yield `3` month-slot totals rather than quarterly revenue!\n\n"

                "Now compare the two resize mechanics: `arr_demo = spend_2025.copy()` followed by `arr_demo.resize((2, 6))` "
                "mutates `arr_demo` in place into `2` half-years by `6` months (hence copying first protects `spend_2025`), "
                "whereas `np.resize(np.array([10, 20, 30]), (2, 3))` enlarges a 3-element vector into `(2, 3)` by repeating "
                "`[[10, 20, 30], [10, 20, 30]]` cyclically instead of throwing an error—a silent hazard if a 13-month file "
                "ever entered a 12-month reshape. Finally, `qtr_totals_int = qtr_totals.astype(np.int64)` creates a new array "
                "truncating decimal cents toward zero (`[9637086, 10279815]`) while preserving `float64` inside `qtr_totals`.\n\n"

                "Look at the executed 2025 quarterly totals: Q1 `$9,637,086.51`, Q2 `$10,279,815.76`, Q3 `$10,203,826.86`, "
                "and Q4 `$10,482,137.98`. With NumPy mechanics locked down, let's pivot in Cell 9 to Pandas DataFrame "
                "creation, custom string row indices, and bureau missing-data discovery."
            ),
            "statements": [
                ("spend_2025.reshape(4, 3)", "Returns a new (4 Quarters x 3 Months) array view leaving original spend_2025 (12,) untouched.", "Safest reshaping pattern in production notebooks; enforces product equality (4*3 == 12)."),
                ("qtr_matrix.sum(axis=1)", "Reduces across axis=1 (columns/months) returning 4 quarterly portfolio totals.", "Remember axis=0 collapses rows (across quarters); axis=1 collapses columns (across months)."),
                ("arr_demo.resize((2, 6)) vs. np.resize([10,20,30], (2,3))", "Method .resize mutates in place (zero return value); np.resize repeats sequence cyclically if larger.", "Using .resize in place risks corrupting upstream variables if not .copy()ed first."),
                ("qtr_totals.astype(np.int64)", "Casts float64 dollar totals cleanly down to whole integers in a new array.", "Truncates decimal cents toward zero; does not mutate qtr_totals."),
            ],
            "output_interp": "Prints the (4, 3) spend matrix ($3.16M–$3.64M), Q1–Q4 2025 sums ($9.64M–$10.48M), in-place (2, 6) mutation, cyclic np.resize output, and int64 cast proof.",
            "diagram_interp": None,
            "room_check": "Ask: 'On a (4 rows x 3 cols) matrix, which axis= argument computes the 4 quarterly totals?' -> axis=1 (collapses across the 3 monthly columns).",
            "plot_file": None,
        },
        {
            "target_md_idx": 8, "code_idx": 9,
            "title": "Scores Lab Verification & Exposing Apex's 9 Missing Bureau Records",
            "timing": "Hour 3 (Min 00–12)",
            "spoken": (
                "Let's transition from uniform NumPy arrays into Pandas DataFrames—adding custom row labels, heterogeneous "
                "column dtypes, and systematic `NaN` missingness audits across both the classic `Scores` certification table "
                "and Apex National Bank's external `bureau_snapshot_df` feed.\n\n"

                "At the top, `pd.DataFrame(exam_data, index=labels)` converts a dictionary of four 10-element lists (`name`, "
                "`score`, `attempts`, `qualify` holding `\"yes\"`/`\"no\"` strings) into a `10 x 4` DataFrame bound to explicit "
                "string row labels `'a'` through `'j'`. Notice `exam_data[\"score\"]` mixes numbers (`12.5`, `9`, `16.5`, `20`, "
                "`14.5`, `8`, `19`) with two IEEE-754 `np.nan` entries, forcing Pandas to store `score` as `float64` (`9.0`, "
                "`20.0`, `19.0`) while `attempts` stays `int64`. Below it, `Scores.isnull().sum()` counts `NaN` sentinels "
                "vertically per column into a Series, while chaining a second "
                "`.sum()`—`Scores.isnull().sum().sum()`—collapses that Series into a single grand total across the entire "
                "table. Always invoke `.isnull()` with parentheses; passing `isnull` without `()` or inside brackets raises "
                "immediate syntax/name errors.\n\n"

                "Read both executed missingness audits carefully: in `Scores`, `'score'` holds `2` missing values (row `'d'` "
                "James and row `'h'` Laura) while `'name'`, `'attempts'`, and `'qualify'` hold `0`, confirming "
                "`Scores.isnull().sum().sum() = 2`. Running the exact same audit on `bureau_snapshot_df` (`1,000 x 6`) "
                "returns `0` missing entries across all five clean columns (`annual_income_k`, `credit_limit`, "
                "`prev_quarter_spend`, `tenure_months`, `late_payments_12m`), isolating all `9` missing values (`0.9%`) "
                "solely inside `credit_utilization_pct`.\n\n"

                "Pinpointing those `9` bureau holes upfront keeps downstream models from dropping valid applicants blindly or "
                "filling missing utilization with `0.0%`—a mistake that falsely classifies unscored credit risk as spotless. "
                "Next, let's optimize dtypes, filter stressed Platinum accounts, and roll up `6,000` transactions in Cell 10."
            ),
            "statements": [
                ("pd.DataFrame(exam_data, index=labels)", "Aligns 10 learners onto custom index labels 'a' through 'j'.", "Essential setup for practicing .loc['d':'f'] vs .iloc[3:6] in live Q&A."),
                ("bureau_snapshot_df.isnull().sum()", "Returns Series showing exact missing count per column across all 1,000 rows.", "Isolates all 9 NaNs cleanly inside credit_utilization_pct without dropping any row yet."),
            ],
            "output_interp": "Confirms Scores holds 2 NaNs (in 'score' at rows d and h) and bureau_snapshot_df holds exactly 9 NaNs (0.9%) exclusively inside credit_utilization_pct.",
            "diagram_interp": None,
            "room_check": "Ask: 'What is Pandas' exact missing-value sentinel for floating-point numbers?' -> np.nan / NaN ('Not a Number').",
            "plot_file": None,
        },
        {
            "target_md_idx": 8, "code_idx": 10,
            "title": "Memory-Safe .astype(), .loc Platinum >75% Filter & Named Transaction Rollups",
            "timing": "Hour 3 (Min 12–28)",
            "spoken": (
                "Now let's put Pandas type casting, atomic `.loc` filtering, and named `groupby` aggregations to work on "
                "Apex's `6,000`-row Q1 authorization log and `1,000`-row cardholder master table. These three operations "
                "transform raw operational logs into memory-efficient, customer-grain analytics tables.\n\n"

                "First, `txns_clean = transactions_df.copy()` duplicates the raw table so type conversions never mutate "
                "source telemetry. Casting `is_cross_border` (`int64 -> bool`) into `is_cross_border_bool` makes binary flags "
                "explicit, casting repetitive `merchant_category` strings (`str -> category`) stores compact integer "
                "dictionary codes that slash RAM on multi-million-row swipe logs, and casting `txn_amount` (`float64 -> "
                "int64`) into `txn_amount_int` truncates cents while leaving raw `txn_amount` intact. Second, look at "
                "`high_risk_platinum = cardholders_df.loc[(cardholders_df[\"card_tier\"] == \"NovaPay Platinum\") & "
                "(cardholders_df[\"credit_utilization_pct\"] > 75.0), [\"customer_id\", \"annual_income_k\", \"credit_limit\", "
                "\"credit_utilization_pct\", \"late_payments_12m\", \"GoodBad\"]]`: parentheses around both boolean comparisons are "
                "mandatory because `&` binds tighter than `==` or `>`, and combining row mask plus column projection inside "
                "one atomic `.loc` prevents Pandas' `SettingWithCopyWarning` from chained `df[cond][cols]`.\n\n"

                "Third, `cust_txn_summary = transactions_df.groupby(\"customer_id\", as_index=False).agg(...)` collapses "
                "`6,000` swipes to one row per active cardholder with four explicit KPIs (`q1_txn_count`, `q1_txn_total_usd`, "
                "`q1_avg_ticket_usd`, `q1_cross_border_txns`) rounded to two decimals, keeping `customer_id` as a flat column "
                "(`as_index=False`) for downstream joins.\n\n"

                "Inspect the exact executed results: `high_risk_platinum` uncovers `79` stressed Platinum cardholders above "
                "`75%` utilization (including `APEX-10017` at `78.92%` and defaulters `APEX-10043` at `86.24%` / `3` late and "
                "`APEX-10064` at `84.74%` / `3` late), while `cust_txn_summary` shows `APEX-10001` (`5` swipes, `$712.05`, "
                "`$142.41` avg ticket), `APEX-10002` (`10` swipes, `$972.28`, `2` cross-border), and `APEX-10004` (`12` "
                "swipes, `$1,207.18`, `5` cross-border)—covering `996` active IDs and setting up our join trap in Cell 11."
            ),
            "statements": [
                (".astype(bool) / .astype('category') / .astype('int64')", "Converts column storage types on a copy without mutating raw transactions_df.", "Converting repeated string categories reduces memory footprint substantially on multi-million-row swipe tables."),
                ("cardholders_df.loc[(tier == 'NovaPay Platinum') & (util > 75.0), cols]", "Combines boolean mask row filtering and explicit column projection in one atomic .loc call.", "Avoids Pandas SettingWithCopyWarning chained-indexing bugs like df[cond][cols]."),
                ("transactions_df.groupby('customer_id', as_index=False).agg(...)", "Collapses 6,000 transaction rows into 1 row per active cardholder with 4 aggregated KPIs.", "Crucial relational step before joining cardholder demographics with transaction behavior."),
            ],
            "output_interp": "Identifies 79 NovaPay Platinum accounts above 75% utilization and aggregates transactions_df down to 996 customer summary rows (previewing the 4 missing dormant IDs!).",
            "diagram_interp": None,
            "room_check": "Ask: 'Notice groupby on transactions_df gave 996 rows instead of 1,000—where did the other 4 cardholders go?' -> They had zero Q1 transactions!",
            "plot_file": None,
        },
        {
            "target_md_idx": 8, "code_idx": 11,
            "title": "The Join Trap Exposed: pd.merge() vs. df.join() vs. pd.concat()",
            "timing": "Hour 3 (Min 28–45)",
            "spoken": (
                "Let's test all three Pandas relational combiners—`pd.merge()`, `df.join()`, and `pd.concat()`—across the "
                "full `1,000`-account Apex portfolio and witness the `1,000 -> 996` inner-join trap live. In production "
                "banking ETL, picking the wrong join type silently deletes dormant accounts without throwing a single error.\n\n"

                "Look closely at the first two operations: `enriched_cardholders = pd.merge(cardholders_df[[\"customer_id\", "
                "\"card_tier\", \"credit_limit\", \"GoodBad\"]], cust_txn_summary, on=\"customer_id\", how=\"left\")` joins on the "
                "shared `customer_id` column and preserves all `1,000` master accounts (`shape: (1000, 8)`), leaving the `4` "
                "dormant zero-swipe accounts (`APEX-10168`, `APEX-10187`, `APEX-10444`, `APEX-10853`) intact with `NaN` "
                "transaction metrics ready for `.fillna(0)` (notice those four `NaN`s force `q1_txn_count` to upcast to "
                "`float64`: `5.0`, `10.0`, `9.0`, `12.0`). Right underneath, `left_indexed` (`customer_id`, `card_tier`, "
                "`annual_income_k`) and `right_indexed` (`customer_id`, `q1_txn_count`, `q1_txn_total_usd`) call "
                "`.set_index(\"customer_id\")` before running `left_indexed.join(right_indexed, how=\"inner\")`—aligning on the "
                "index and quietly dropping those `4` dormant accounts down to `(996, 4)`!\n\n"

                "Below the joins, we split `transactions_df` by month via `.dt.month == 1`, `2`, and `3`, then stack them "
                "vertically using `pd.concat([jan_txns, feb_txns, mar_txns], axis=0, ignore_index=True)` (`2,069` January + "
                "`1,816` February + `2,115` March = `6,000` Q1 rows), passing `ignore_index=True` to build a clean `0..5999` "
                "index without colliding slice indices. By contrast, `pd.concat([demo_left, demo_right], axis=1)` stitches "
                "`[\"customer_id\", \"card_tier\"]` beside `[\"prev_quarter_spend\", \"GoodBad\"]` across `head(3)` rows—safe ONLY "
                "when left and right slices share identical 1-to-1 row alignment.\n\n"

                "Always check row counts before and after every relational merge: use `how=\"left\"` when enriching a master "
                "cardholder table, `df.join()` when tables share pre-indexed keys, and `pd.concat(..., axis=0)` when "
                "appending identical-schema time batches. Now let's move into Hour 4's visual analytics gallery starting with "
                "Cell 13."
            ),
            "statements": [
                ("pd.merge(..., on='customer_id', how='left')", "SQL-style key join keeping all 1,000 cardholders (filling unmatched dormant summaries with NaN -> 0).", "Primary workhorse for combining normalized CRM and transaction tables safely."),
                ("left_indexed.join(right_indexed, how='inner')", "Index-aligned fast join dropping 4 unmatched dormant accounts down to (996, 4).", "Use df.join() when joining already-indexed tables, and verify row count preservation afterward!"),
                ("pd.concat([jan, feb, mar], axis=0, ignore_index=True)", "Appends monthly splits vertically back into full 6,000 Q1 transactions.", "Use axis=0 for identical columns (time batches) and axis=1 ONLY when rows share exact alignment."),
            ],
            "output_interp": "Confirms enriched_cardholders shape (1000, 8) vs. inner joined_df shape (996, 4) vs. recombined_q1_txns = 6,000 rows.",
            "diagram_interp": None,
            "room_check": "Ask: 'If you merge Jan, Feb, and Mar CSV files with the exact same 7 columns, which function combines them—merge, join, or concat?' -> pd.concat(..., axis=0, ignore_index=True).",
            "plot_file": None,
        },
        {
            "target_md_idx": 12, "code_idx": 13,
            "title": "Visual Story 1: Line Chart (24-Mo Revenue Trend) & Scatter (Income vs. Spend)",
            "timing": "Hour 4 (Min 00–18)",
            "spoken": (
                "Let's step into Hour 4's executive visualization suite by pairing a chronological interchange revenue line "
                "chart with a two-variable income-versus-spend scatter plot. Selecting the right chart encoding for each "
                "variable type prevents visual distortion and lets CFOs read commercial growth and tier segmentation at a "
                "glance.\n\n"

                "Walk through `fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.0))`: on `axes[0]`, "
                "`axes[0].plot(monthly_portfolio_df[\"month\"], monthly_portfolio_df[\"novapay_interchange_rev\"] / 1e3, "
                "color=NOVAPAY_NAVY, marker=\"o\", linewidth=2.3, markersize=5.5)` connects `24` sequential calendar months "
                "scaled into `$ Thousands` (never connect unordered categories with lines!). On `axes[1]`, we first filter "
                "`core_df = cardholders_df[cardholders_df[\"prev_quarter_spend\"] < 16000]` before passing `annual_income_k` "
                "and `prev_quarter_spend` into `sns.scatterplot(..., hue=\"card_tier\", hue_order=[...], palette=tier_palette, "
                "alpha=0.72, s=42, ax=axes[1])`. Removing the `10` extreme `> $18,000` spikes on this scatter chart prevents "
                "them from compressing all `990` core accounts into the bottom-left corner, while `alpha=0.72` reveals point "
                "density.\n\n"

                "With `tick_params(axis=\"x\", rotation=45)`, `plt.tight_layout()`, and "
                "`plt.savefig(\"mod2_line_and_scatter.png\", dpi=180, bbox_inches=\"tight\")` placed cleanly before `plt.show()`, "
                "the underlying `1.85%` interchange pool climbs from `$58.45K` in January 2025 to `$78.70K` in December 2026 "
                "(`+34.63%`).\n\n"

                "Inspect both panels on screen: on the left line chart, monthly interchange rises steadily from `~$58.5K` in "
                "early 2025 to a Q1 2026 crest near `~$76.7K`, dips mildly across mid-2026 (`~$71.9K`), and climbs cleanly "
                "past `$78.7K` by late 2026. On the right scatter plot, two clear ecosystems emerge: a dense lower-left mass "
                "cluster (`$25K–$110K` income, `$0–$5,100` spend across Classic, Platinum, and Signature, including a flat "
                "`$0–$950` dormant band along the floor) versus an upper-right gold-and-navy Signature/Infinite cluster "
                "(`$115K–$210K` income, `$5,200–$13,900` spend). Next, let's expose those hidden extreme outliers and default "
                "risk thresholds in Cell 14."
            ),
            "statements": [
                ("axes[0].plot(monthly['month'], monthly['novapay_interchange_rev']/1e3, marker='o')", "Renders chronological revenue line chart scaled cleanly into $ Thousands.", "Line charts encode ordered sequence continuity—never use line charts across unordered categories!"),
                ("sns.scatterplot(data=core_df, x='annual_income_k', y='prev_quarter_spend', hue='card_tier')", "Draws individual cardholder points filtered (<$16K anomalies excluded for scale clarity) with tier hue.", "Exposes the sharp behavioral jump separating mass tiers ($25K–$110K income) from Infinite VIPs ($115K–$210K)."),
            ],
            "output_interp": "Generates and saves mod2_line_and_scatter.png (1350 x 500).",
            "diagram_interp": "Left: Monthly Interchange rises steadily from ~$58.5K (early 2025) past $78K (late 2026) with minor seasonal dips in Q2–Q3 2026. Right: Two distinct visual clusters appear—lower-left Classic/Platinum/Signature (<$5K spend, <$110K income) vs. upper-right Signature/Infinite cluster ($6K–$13K spend, $120K–$210K income).",
            "room_check": "Ask: 'Why did we remove spend >= $16,000 from the scatter plot before presenting to the CFO?' -> Extreme data anomalies would flatten the entire core relationship into the bottom corner.",
            "plot_file": "02_Python_NumPy_Pandas_Viz__C13_0.png",
        },
        {
            "target_md_idx": 12, "code_idx": 14,
            "title": "Visual Story 2: Boxplot Outlier Detection & Bifurcated Utilization KDE",
            "timing": "Hour 4 (Min 18–36)",
            "spoken": (
                "Now let's render the two most diagnostic risk charts in consumer banking—a tier-level boxplot that exposes "
                "extreme spend anomalies and a dual-class Histogram+KDE that uncovers the exact utilization threshold where "
                "defaults surge. Summary averages completely miss both signals.\n\n"

                "Walk through `axes[0]`: unlike Cell 13's filtered scatter, here we pass the full unfiltered `cardholders_df` "
                "into `sns.boxplot(..., x=\"card_tier\", y=\"prev_quarter_spend\", hue=\"card_tier\", order=tier_order_box, "
                "dodge=False, flierprops=dict(marker=\"o\", markerfacecolor=ALERT_RED, markersize=6, markeredgecolor=\"black\", "
                "alpha=0.85))` so `1.5 x IQR` outliers pop in crisp red circles. We remove Seaborn's redundant "
                "`axes[0].get_legend().remove()`, draw `axes[0].axhline(18000, color=ALERT_RED, linestyle=\"--\")`, set "
                "`ylim(-1000, 35500)`, and map clean labels `[\"Classic\", \"Platinum\", \"Signature\", \"Infinite\"]`. On `axes[1]`, "
                "`.map({1: \"Good (1 - Non-Defaulter)\", 0: \"Bad (0 - Defaulter)\"})` builds explicit legend classes passed via "
                "`hue_order` and `palette` into `sns.histplot(..., bins=25, kde=True, alpha=0.45)` so `Good` stays teal and "
                "`Bad` stays red.\n\n"

                "After exporting `mod2_boxplot_and_hist.png` prior to `plt.show()`, the audit print isolates all `10` extreme "
                "outliers above `$18,000`, topped by Classic `APEX-10642` (`$80.25K` income, `$30,335.30` Q1 spend), Platinum "
                "`APEX-10090` (`$89.79K`, `$28,927.08`), Signature `APEX-10015` (`$68.82K`, `$28,392.06`), Platinum "
                "`APEX-10800` (`$26,769.44`), and Platinum `APEX-10367` (`$22,506.96`).\n\n"

                "Look across both panels visually: on the left boxplot, all four tier IQRs and medians sit neatly under "
                "`$10,000` while the `10` red dots jump between `~$20,400` and `$30,335` well past the dashed `$18k` alert "
                "line (clearly separated from legitimate `$11k–$14k` Infinite spend). On the right Histogram+KDE, teal `Good` "
                "accounts peak sharply between `10%` and `35%` utilization before collapsing above `55%`, crossing the rising "
                "red `Bad` KDE curve right near `~50%` before defaulters surge into a heavy red peak around `75%–85%` "
                "utilization. Let's inspect merchant category mix next in Cell 15."
            ),
            "statements": [
                ("sns.boxplot(..., flierprops=dict(marker='o', markerfacecolor=ALERT_RED))", "Draws quartile boxes, 1.5*IQR whiskers, and highlights extreme spend outliers clearly.", "Boxplot is the definitive statistical visual for detecting outliers across groups (Q2/Mod4 Exam competency)."),
                ("axes[0].axhline(18000, linestyle='--', color=ALERT_RED)", "Overlays an explicit red threshold reference line across all 4 tiers.", "Visually separates the 10 data-error spikes (> $18K) from legitimate $10K–$14K Infinite VIP spend."),
                ("sns.histplot(..., bins=25, kde=True, hue=status_labels)", "Stacks smooth Kernel Density curves atop histograms comparing Good (1) vs. Bad (0) accounts.", "Exposes the sharp ~50% crossover threshold where default density overtakes healthy density."),
            ],
            "output_interp": "Identifies all 10 extreme outliers (> $18,000), topped by Classic APEX-10642 ($30,335.30 on $80.25K income) and Platinum APEX-10090 ($28,927.08).",
            "diagram_interp": "Left Boxplot: Boxes sit neatly below ~$10K while 10 bright red dots jump between $19.5K and $30.3K well past the $18K dashed threshold. Right Histogram+KDE: Teal Good density peaks sharply at 15–28% utilization, dropping near zero above 60%, while Red Bad density surges from 60%–95% peaking near 78%.",
            "room_check": "Ask: 'On a Boxplot, what is the line right down the middle of the colored box?' -> The Median (50th percentile Q2), NOT the Mean!",
            "plot_file": "02_Python_NumPy_Pandas_Viz__C14_0.png",
        },
        {
            "target_md_idx": 12, "code_idx": 15,
            "title": "Visual Story 3: Ranked Merchant Bar Chart & Channel Mix Heatmap",
            "timing": "Hour 4 (Min 36–50)",
            "spoken": (
                "Let's close Module 2's visual gallery by pairing a descending merchant dollar leaderboard with a "
                "row-normalized authorization channel heatmap. Aligning both panels on a single shared vertical category "
                "ordering lets NovaPay's payments and co-brand teams read volume scale and contactless adoption across the "
                "exact same rows without scanning back and forth.\n\n"

                "Look at `axes[0]`: `cat_totals = "
                "transactions_df.groupby(\"merchant_category\")[\"txn_amount\"].sum().sort_values(ascending=False)` ranks total "
                "Q1 dollar spend from largest to smallest (turning an unordered categorical axis into a visual leaderboard), "
                "and `cat_order = cat_totals.index` stores that descending sequence before plotting horizontal navy bars via "
                "`sns.barplot(x=cat_totals.values, y=cat_totals.index, color=NOVAPAY_NAVY, ax=axes[0])`. On `axes[1]`, "
                "`pivot_share = pd.crosstab(transactions_df[\"merchant_category\"], transactions_df[\"auth_channel\"], "
                "normalize=\"index\") * 100` normalizes each row to sum to `100%`—which is critical so high-volume `Groceries` "
                "never visually washes out channel percentages inside `Fuel` or `Luxury Retail`.\n\n"

                "Reindexing `pivot_share = pivot_share.loc[cat_order]` locks the heatmap rows into the identical "
                "top-to-bottom sequence as the bar chart, letting us drop duplicate Y-axis text via `axes[1].set_ylabel(\"\")`. "
                "Inside `sns.heatmap(...)`, `annot=True, fmt=\".1f\"` prints exact percentages to one decimal place across a "
                "sequential `cmap=\"YlGnBu\"` palette with `cbar_kws={\"label\": \"Share of Txns (%)\"}`, followed by "
                "`plt.tight_layout()` and `plt.savefig(\"mod2_merchant_dashboard.png\", dpi=180, bbox_inches=\"tight\")` ahead of "
                "`plt.show()`.\n\n"

                "Read both rendered panels horizontally: on the left, navy bars step cleanly down from `Groceries` "
                "(`$131,573.26`), `Dining` (`$117,365.86`), and `E-Commerce` (`$111,008.96`) through `Travel & Airlines` "
                "(`$75,098.47`) and `Fuel` (`$60,991.42`) down to `Luxury Retail` (`$30,367.79`). On the right heatmap, the "
                "center `Contactless` column glows deep navy across every vertical (`45.5%` Fuel up to `50.7%` Luxury "
                "Retail), `E-Com Token` holds a steady pale-teal `30.1%–31.9%`, and `Chip` trails in pale cream at "
                "`18.5%–23.2%`. Next, let's verify all Module 2 skills in Cell 17's capstone engineering lab."
            ),
            "statements": [
                ("cat_totals = transactions_df.groupby('merchant_category')['txn_amount'].sum().sort_values(ascending=False)", "Computes category sums and sorts descending so biggest revenue drivers sit at the top.", "Sorting bars turns unordered bar charts into instant executive leaderboards."),
                ("pd.crosstab(..., normalize='index') * 100", "Creates row-normalized percentage table summing to 100% horizontally per merchant category.", "Essential before plotting heatmaps so massive categories like Groceries don't visually drown smaller Fuel/Luxury rows."),
                ("sns.heatmap(pivot_share.loc[cat_order], annot=True, fmt='.1f', cmap='YlGnBu')", "Aligns row order identically to the left barplot and annotates exact percentages inside colored tiles.", "Shared ordering lets eyes read straight horizontally across both panels without searching."),
            ],
            "output_interp": "Renders and saves mod2_merchant_dashboard.png (1350 x 480).",
            "diagram_interp": "Left Barplot: Groceries leads (~$131.6K), followed by Dining (~$117.4K), E-Commerce (~$111K), Travel (~$74K), Fuel (~$61K), Luxury Retail (~$31K). Right Heatmap: Darkest blue column highlights Contactless (~45.5% Fuel up to ~50.7% Luxury), E-Com Token sits near ~30–32% (pale green-teal), and Chip trails around ~18.5%–23.2%.",
            "room_check": "Ask: 'Why did we pass `normalize=\"index\"` inside pd.crosstab()?' -> To compare authorization channel share (%) fairly per row regardless of differences in total category spend.",
            "plot_file": "02_Python_NumPy_Pandas_Viz__C15_0.png",
        },
        {
            "target_md_idx": 16, "code_idx": 17,
            "title": "Module 2 Capstone Practice Lab: Engineering Verification",
            "timing": "Hour 4 (Min 50–60)",
            "spoken": (
                "Let's execute all four Data Engineering Lead tasks together as our Module 2 capstone checkpoint—combining "
                "NumPy reshaping, non-mutating type conversion, relational transaction joins, and missingness verification on "
                "our `seed=42` Apex National Bank tables.\n\n"

                "Walk through each task in order: Task 1 extracts `monthly_portfolio_df[\"active_cards\"].to_numpy().reshape(2, "
                "12)`, transforming `24` sequential months into `2` calendar years by `12` months while checking `.shape` and "
                "`.size` attributes without parentheses and computing annual averages via `active_arr[0].mean()` and "
                "`active_arr[1].mean()`. Task 2 stores `limit_int = cardholders_df[\"credit_limit\"].astype(\"int64\")` in a "
                "standalone Series so the original `float64` schema on `cardholders_df` remains intact. Task 3 aggregates "
                "`transactions_df` per `customer_id` (`as_index=False`, renaming `txn_amount` to `avg_txn_ticket`), merges "
                "filtered `NovaPay Infinite` accounts via `pd.merge(..., on=\"customer_id\", how=\"inner\")`, and ranks "
                "`.sort_values(\"avg_txn_ticket\", ascending=False)`. Task 4 audits `bureau_snapshot_df.isnull().sum()` in one "
                "clean expression.\n\n"

                "Check every exact executed output: `active_arr` confirms `shape: (2, 12), size: 24` as active cards climb "
                "from `800.4` monthly average in 2025 to `842.3` in 2026; `limit_int` verifies `int64` (`[5500, 8400, "
                "9200]`); the top three `NovaPay Infinite` ticket leaders are `APEX-10899` (`$150.27K` income, `$7,110.28` Q1 "
                "spend, `$344.84` avg ticket), `APEX-10980` (`$273.05` avg ticket), and `APEX-10449` (`$212.98` avg ticket); "
                "and `bureau_snapshot_df.isnull().sum()` reconfirms all `9` missing cells inside `credit_utilization_pct`. "
                "Notice a key nuance in Task 3: `how=\"inner\"` works cleanly on `NovaPay Infinite` only because all `160` VIPs "
                "swiped in Q1—running `how=\"inner\"` on Platinum or Classic drops the `4` dormant IDs, so switching to "
                "`how=\"left\"` is safer in scheduled production jobs.\n\n"

                "With core Python functions, NumPy array mechanics, Pandas join discipline, and diagnostic visuals mastered, "
                "we are ready for Module 3 (`03_Descriptive_Stats_Portfolio.ipynb`), where we translate these patterns into "
                "formal skewness, Bessel `ddof=1` spread, and Pearson-versus-Spearman statistics."
            ),
            "statements": [
                ("monthly_portfolio_df['active_cards'].to_numpy().reshape(2, 12)", "Reshapes 24 months into 2 years x 12 months returning shape=(2,12), size=24.", "Validates .shape & .size attributes alongside mean(axis=1) year-over-year comparison (800.4 -> 842.3 active cards)."),
                ("cardholders_df['credit_limit'].astype('int64')", "Casts float limits to 64-bit integers cleanly in a separate variable without altering cardholders_df.", "Enforces defensive programming against accidental schema mutation."),
                ("pd.merge(..., on='customer_id', how='inner').sort_values('avg_txn_ticket', ascending=False)", "Joins filtered Infinite cardholders against average ticket rollups and ranks top 3.", "Note inner join works cleanly here because every Infinite cardholder transacted actively; watch out on dormant tiers!"),
                ("bureau_snapshot_df.isnull().sum()", "Audits every column's missing count in one expression.", "Reconfirms exact 9 NaNs exclusively inside credit_utilization_pct."),
            ],
            "output_interp": "Reports active cards 800.4 (2025) -> 842.3 (2026), credit_limit int64 cast, Top 3 Infinite ticket cards led by APEX-10899 ($344.84 avg ticket), and 9 bureau missing cells.",
            "diagram_interp": None,
            "room_check": "Ask: 'Suppose an Infinite cardholder in tomorrow's file had 0 Q1 swipes—how would you stop Task 3's inner merge from hiding them?' -> Switch how='inner' to how='left'.",
            "plot_file": None,
        },
    ],
}
