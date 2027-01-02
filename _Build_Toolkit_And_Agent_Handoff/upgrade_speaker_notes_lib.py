# -*- coding: utf-8 -*-
"""Upgrade all 5 speaker_notes_lib modules:
1. Replace 00_PreRead_Mod2 with the 11-step Pandas Getting Started progression.
2. Re-align shifted code_idx, target_md_idx (1-to-1: code_idx - 1), plot_file, and Cell X refs
   across 01_Intro, 02_Python, 03_Descriptive, 05_Spend, and 06_Default.
3. Expand all thin (1-statement) NovaPay Setup / Mod7 PreRead C08 and CrestPay 01-07
   Practice + Solutions statement tables to >= 2-4 crisp parameter/output/graph rows,
   preserving Practice non-spoiler discipline and updating Stage Quick-Win output_interp notes.
"""

import os
import re
import sys
import pprint
import nbformat

WORK = "/home/antigravity/work"
LIB_DIR = os.path.join(WORK, "speaker_notes_lib")
REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
PLOTS_DIR = os.path.join(WORK, "nb_inspect", "plots")

sys.path.insert(0, WORK)
import clean_speaker_notes_lib as csl
from speaker_notes_lib import (
    notes_mod1_2,
    notes_mod3_4,
    notes_mod5_7,
    notes_crestpay_practice,
    notes_crestpay_solutions,
)

# ---------------------------------------------------------------------------
# 1. Expanded 11-Step 00_PreRead_Mod2 Notes (Zero CSV, Pandas Getting Started)
# ---------------------------------------------------------------------------
PREREAD_MOD2_11 = [
    {
        'target_md_idx': 1,
        'code_idx': 2,
        'title': 'Step 1: Shared In-Memory Banking Datasets & Instant Top-3 Schema Quick Win',
        'timing': 'Pre-Class / Min 0–2',
        'spoken': (
            "Welcome to Module 2 Pre-Read—redesigned as a calm, eleven-step progression modeled on the official Pandas Getting Started tutorials so each building block delivers an immediate quick win right in browser RAM. Rather than loading brittle external CSV files or compressing Pandas and Matplotlib into four dense cells, this opening Setup initializes all four NovaPay × Apex National Bank tables deterministically at `seed=42` and displays top rows immediately.\n\n"
            "At the top of the cell, `_REQUIRED_PKGS` pairs `numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `sklearn`, and `statsmodels` with pip package names and probes `importlib.util.find_spec(mod) is None` before importing—skipping slow installs whenever libraries already exist and checking `get_ipython()` to invoke quiet `%pip install -q` inside notebooks when needed. Next, `sns.set_theme(style=\"whitegrid\")` locks clean presentation styling, five brand hex constants (`NOVAPAY_NAVY`, `NOVAPAY_GOLD`, `APEX_TEAL`, `ALERT_RED`, `SLATE_GRAY`) anchor chart palettes, and `load_novapay_apex_data(seed=42)` uses an isolated `np.random.default_rng(seed)` stream to synthesize `1,000` cardholders, `1,000` bureau snapshots (`9` missing utilization cells), `6,000` Q1 swipes (omitting `4` dormant cards), and `24` monthly portfolio aggregates.\n\n"
            "On the final six lines, instead of ending Setup with a single opaque confirmation message, `cardholders_df[...].head(3).to_string(index=False)` and `transactions_df[...].head(3).to_string(index=False)` print clean aligned previews immediately. Passing `index=False` strips arbitrary `0..2` DataFrame indices so learners spot `APEX-10001` (`NovaPay Classic`, `$5,500` limit, `$2,441.60` spend, `GoodBad=1`) alongside individual swipe `TXN-500001` (`2026-03-11`, `E-Commerce`, `$19.31`) at first glance.\n\n"
            "With all four synchronized tables verified at `(1000, 16)`, `(1000, 6)`, `(6000, 7)`, and `(24, 5)` directly in memory, let's transition to Step 2 in Cell 4 to explore why NumPy arrays underpin Pandas and why trailing parentheses on `.size()` fail cleanly inside `try / except`."
        ),
        'statements': [
            ('importlib.util.find_spec(mod) is None', 'Probes whether core libraries exist before importing, invoking %pip or subprocess only on missing packages.', 'Prevents redundant Colab reinstall delays while remaining zero-setup across environments.'),
            ('load_novapay_apex_data(seed=42)', 'Instantiates isolated np.random.default_rng(42) to generate all 4 relational tables directly in memory.', 'Replaces brittle local CSV paths while planting 9 bureau NaNs and 4 dormant zero-txn IDs.'),
            (".head(3).to_string(index=False)", 'Extracts the first 3 rows and renders clean un-indexed console tables immediately after setup.', 'Immediate quick win: contrasts account grain (APEX-10001) vs transaction grain (TXN-500001).'),
        ],
        'output_interp': 'Prints shapes cardholders (1000, 16), bureau (1000, 6), transactions (6000, 7), monthly (24, 5) alongside aligned top-3 preview rows.',
        'diagram_interp': None,
        'room_check': "Ask: 'Why does transactions_df contain 6,000 rows while cardholders_df holds 1,000?' -> Multiple Q1 swipes roll up to one account; joining carelessly drops the 4 dormant cardholders.",
        'plot_file': None,
    },
    {
        'target_md_idx': 3,
        'code_idx': 4,
        'title': 'Step 2: NumPy ndarray Attributes, try/except Error Trap & Vectorized YoY Math',
        'timing': 'Pre-Class / Min 2–4',
        'spoken': (
            "Pandas stores numeric columns internally on top of NumPy `ndarray` buffers, so mastering core array properties and vectorized arithmetic first eliminates silent type and loop bugs later. In Cell 4, we isolate Apex's 2025 and 2026 monthly spend vectors, inspect four key structural attributes, trap a common attribute-versus-method error safely, and compute twelve monthly growth rates without writing a single Python loop.\n\n"
            "First, `monthly_portfolio_df['total_portfolio_spend'].iloc[:12].to_numpy()` and `.iloc[12:].to_numpy()` slice exact 12-month contiguous `float64` arrays (`spend_2025` and `spend_2026`). Next, we examine `.shape` (`(12,)`), `.ndim` (`1`), `.dtype` (`float64`), and `.size` (`12`)—stored properties accessed WITHOUT trailing parentheses—alongside the standalone function `np.size(spend_2025)`. Putting `_ = spend_2025.size()` inside `try / except TypeError as err:` proves why appending parentheses tries calling an integer (`12()`) and raises `TypeError` instead of returning length.\n\n"
            "In the executed console lines, `yoy_pct = np.round(((spend_2026 - spend_2025) / spend_2025) * 100.0, 2)` applies elementwise subtraction, division, scaling, and 2-decimal rounding across all 12 pairs simultaneously in C speed, printing `[16.87 24.75 22.18 19.62 15.38 15.77 17.7  13.53 16.75 19.83 22.4  17.01]` and averaging **`+18.48%`** YoY monthly growth (`February` surges `+24.75%`).\n\n"
            "Importantly, `np.round(..., 2)` keeps console output executive-ready without overflowing decimals. Now let's move to Step 3 in Cell 6 to practice reshaping 1D monthly vectors into 2D `(4, 3)` quarterly matrices along `axis=1` versus `axis=0`."
        ),
        'statements': [
            (".iloc[:12].to_numpy()", 'Extracts 12 contiguous 2025 monthly totals out of Pandas Series as a raw 1D C-contiguous ndarray.', 'Separates positional array buffers from DataFrame index alignment before matrix math.'),
            ("spend_2025.shape / .ndim / .dtype / .size vs. np.size()", 'Reads array properties cleanly without parentheses while trapping .size() inside try/except TypeError.', 'Calling .size() fails with TypeError: \'int\' object is not callable; np.size(arr) works as a function.'),
            ("np.round(((spend_2026 - spend_2025) / spend_2025) * 100.0, 2)", 'Executes elementwise Year-over-Year growth math across all 12 months in one vectorized expression.', 'Produces Mean 2026 YoY monthly growth +18.48% with zero Python for-loops.'),
        ],
        'output_interp': 'Verifies ndarray shape=(12,) ndim=1 float64 size=12, traps TypeError on .size(), and prints 12 YoY growth values averaging +18.48%.',
        'diagram_interp': None,
        'room_check': "Ask: 'Why does `spend_2025.size` succeed while `spend_2025.size()` raises a TypeError?' -> On NumPy ndarrays, `.size` is a stored integer attribute, NOT a callable method.",
        'plot_file': None,
    },
    {
        'target_md_idx': 5,
        'code_idx': 6,
        'title': 'Step 3: NumPy .reshape(4, 3), Axis Sums (axis=1 vs. 0), .resize() & .astype()',
        'timing': 'Pre-Class / Min 4–7',
        'spoken': (
            "Financial reporting constantly transforms flat monthly time series into quarterly grids—and confusing non-mutating `.reshape()`, in-place `.resize()`, cyclic `np.resize()`, or reduction `axis` directions silently breaks treasury totals. Cell 6 isolates every reshaping behavior cleanly before entering Pandas tables.\n\n"
            "First, `qtr_mat = spend_2025.reshape(4, 3)` reorganizes our 12 elements into 4 quarterly rows by 3 monthly columns while leaving `spend_2025.shape` untouched at `(12,)`. Calling `qtr_mat.sum(axis=1)` sums horizontally across the 3 columns of each row to deliver four quarterly spend totals (`[$9.64M, $10.28M, $10.20M, $10.48M]`), whereas `qtr_mat.sum(axis=0)` collapses vertically down Q1–Q4 to yield three month-in-quarter sums (`[$13.39M, $13.47M, $13.74M]`). Passing `axis=0` when Finance expects quarterly numbers is a classic directional inversion bug.\n\n"
            "Next, we contrast resizing safeguards directly: on an isolated `arr_copy = spend_2025.copy()`, calling `arr_copy.resize((2, 6))` mutates the array dimensions in place and returns `None` (`arr_copy = arr_copy.resize(...)` would overwrite the variable with `None`!). Conversely, the standalone function `np.resize(np.array([10, 20, 30]), (2, 3))` stretches shorter inputs by repeating `[10, 20, 30]` into two rows, and drops excess elements quietly without raising a `ValueError`. Finally, `.iloc[:4].to_numpy().astype(np.int64)` strips trailing `.0` decimals from whole credit limits `[5500, 8400, 9200, 6600]`.\n\n"
            "Prefer strict `.reshape()` on production financial pipelines so any missing or extra 13th month halts loudly rather than silently tiling stale numbers. Step 4 in Cell 8 transitions directly into Pandas `Series`, custom-indexed `DataFrame`, `.info()`, `.describe()`, and missing-value detection."
        ),
        'statements': [
            ("spend_2025.reshape(4, 3).sum(axis=1) vs. .sum(axis=0)", 'Reorganizes 12 elements cleanly (4 quarters x 3 months) and contrasts row-wise vs column-wise aggregation.', 'axis=1 yields 4 quarterly sums ($9.64M..$10.48M); original spend_2025 stays (12,).'),
            ("arr_copy.resize((2, 6)) vs. np.resize([10,20,30], (2, 3))", 'Demonstrates in-place None-returning ndarray.resize() vs cyclic repetition in standalone np.resize().', 'Production rule: .reshape() throws ValueError on length mismatches (safe!), while np.resize() silently repeats or drops.'),
            (".to_numpy().astype(np.int64)", 'Casts float64 dollar limits [5500.0..6600.0] cleanly to compact integer storage.', 'Confirms int64 dtype [5500 8400 9200 6600].'),
        ],
        'output_interp': 'Verifies Q1-Q4 sums [$9.64M..$10.48M], month-in-quarter totals [$13.39M..$13.74M], cyclic [[10,20,30],[10,20,30]], and int64 cast.',
        'diagram_interp': None,
        'room_check': "Ask: 'Why is `.reshape(4, 3)` safer than `np.resize(..., (4, 3))` on quarterly spend reporting?' -> If only 11 months arrive, `.reshape` fails loudly with a ValueError whereas `np.resize` silently repeats Month 1!",
        'plot_file': None,
    },
    {
        'target_md_idx': 7,
        'code_idx': 8,
        'title': 'Step 4: Pandas Series vs. DataFrame, .head/.tail/.info/.describe & NaN Upcasting',
        'timing': 'Pre-Class / Min 7–10',
        'spoken': (
            "Following Tutorial 1 of Pandas Getting Started, Cell 8 introduces how Pandas represents 1D `Series` columns and 2D labeled `DataFrame` tables—using both a lightweight 10-row `Scores` ledger and Apex National Bank's actual `1,000`-row `bureau_snapshot_df`. Seeing column types and null counts right up front prevents hidden string or `NaN` bugs.\n\n"
            "First, `cardholders_df['prev_quarter_spend']` extracts a labeled `Series` (`name=prev_quarter_spend`, `dtype=float64`, `shape=(1000,)`). Next, `Scores = pd.DataFrame(exam_data, index=['a'..'j'])` attaches explicit letter row labels, displays `.head(3)` and `.tail(2)`, and inspects `Scores.isnull().sum().sum()`. Importantly, injecting two `np.nan` holes into `score` automatically upcasts integer entries `[9, 20, 8, 19]` into **`float64`** because standard NumPy integer arrays cannot hold `NaN`.\n\n"
            "Below `Scores`, calling `bureau_snapshot_df.info()` reports `1000 entries` (`RangeIndex 0..999`, `47.0 KB`), highlighting `991 non-null` in `credit_utilization_pct` against `1000 non-null` in all other columns—confirmed directly by `.isnull().sum()` (`9` missing utilization values). Finally, `.describe().round(2)` computes summary quartiles across four Apex metrics: `credit_utilization_pct` averages `35.48%` (median `26.68%`), while `prev_quarter_spend` averages `$3,850.91` against median `$2,963.57` and max **`$30,335.30`**—exposing right-tail spend skew immediately.\n\n"
            "Combining `.info()`, `.isnull().sum()`, and `.describe()` builds a zero-blindspot diagnostic routine for every new dataset. Next, let's proceed to Step 5 in Cell 10 to select column slices, `.isin()` filters, `.notna()` guards, and `.loc` versus `.iloc` ranges cleanly."
        ),
        'statements': [
            ("pd.DataFrame(exam_data, index=['a'..'j'])", 'Builds a labeled 10-row table holding mixed numeric scores (with 2 np.nan holes), ints, and strings.', 'Notice float64 upcasting on score triggered by np.nan; verified via .head(3), .tail(2), and .isnull().sum().sum().'),
            ("bureau_snapshot_df.info() & .isnull().sum()", 'Audits schema memory footprint (47.0 KB), non-null counts per column, and exact missing counts.', 'Exposes 9 missing credit_utilization_pct feeds (991 non-null of 1,000) before analysis starts.'),
            ("cardholders_df[...].describe().round(2)", 'Generates count, mean, std, min, quartiles (25/50/75%), and max across continuous banking metrics.', 'Mean $3,850.91 vs Median $2,963.57 and Max $30,335.30 expose right-skew outliers cleanly.'),
        ],
        'output_interp': 'Verifies Scores (2 NaNs, float64), bureau_snapshot_df (9 NaNs in credit_utilization_pct), and Apex core summary stats.',
        'diagram_interp': None,
        'room_check': "Ask: 'On `Scores['score']`, even though 8 numbers were entered cleanly (like `9`, `20`), why did Pandas store the column as `float64`?' -> Legacy NumPy `int64` cannot encode `np.nan`, triggering automatic float upcasting.",
        'plot_file': None,
    },
    {
        'target_md_idx': 9,
        'code_idx': 10,
        'title': 'Step 5: Step-by-Step Subsetting — Columns, .isin(), .notna(), Masks & .loc vs. .iloc',
        'timing': 'Pre-Class / Min 10–13',
        'spoken': (
            "Modeled on Tutorial 3 of Pandas Getting Started, Cell 10 isolates row and column selection cleanly before touching aggregations or joins. Most Pandas syntax crashes come from dropping double brackets, leaving out boolean parentheses around `&`, or mixing label-inclusive `.loc` slicing with exclusive `.iloc` slicing.\n\n"
            "In execution order, `cardholders_df[['customer_id', ...]]` passes a list inside brackets to preserve `DataFrame` output (top 3 printed via `.head(3).to_string(index=False)`). Next, `isin(['NovaPay Platinum', 'NovaPay Infinite'])` filters `492` accounts cleanly without stacking verbose `|` OR statements, while `.notna()` selects the `991` of `1,000` bureau rows with non-missing utilization. On the first 20 rows (`sample_20`), `.loc[(cond1) & (cond2), cols]` pairs row filtering and column selection in one view-safe step—wrapping each condition inside parentheses because Python binds bitwise `&` tighter than `>` or `>=`!\n\n"
            "In the executed results, that compound stress filter returns `6` high-risk cards out of the first `20` (`APEX-10001` at `75.45%` / `1` late through `APEX-10017` at `78.92%` / `1` late). Directly beneath, contrasting `Scores.loc['d':'f', ['name', 'score']]` against `Scores.iloc[3:6, [0, 1]]` proves the golden indexing rule: `.loc` stop label `'f'` IS INCLUSIVE (`d, e, f` = 3 rows), whereas integer positional `.iloc[3:6]` stops BEFORE index `6` (`3, 4, 5` = identical 3 rows).\n\n"
            "With clean selection and slicing semantics verified, let's advance to Step 6 in Cell 12 to compute P&L and credit-capacity features across entire columns using zero row loops."
        ),
        'statements': [
            (".isin(['NovaPay Platinum', 'NovaPay Infinite']) & .notna()", 'Clean vectorized membership filtering (492 rows) and explicit non-null selection (991 of 1,000 rows).', 'Avoids brittle chained `|` masks and `.dropna()` side effects during initial audits.'),
            (".loc[(util > 50) & (late >= 1), cols]", 'Combines compound row mask + target column list safely in one .loc expression.', 'Omitting parentheses around each comparison triggers ValueError / TypeError precedence crashes.'),
            ("Scores.loc['d':'f'] vs. Scores.iloc[3:6]", 'Contrasts label-inclusive slicing (both endpoints included) vs positional half-open Python slicing (stop excluded).', 'Proves both return identical rows d, e, f despite different ending semantics.'),
        ],
        'output_interp': 'Verifies 492 Platinum/Infinite rows, 991 non-null bureau rows, 6 high-risk accounts in top 20, and identical d..f slices.',
        'diagram_interp': None,
        'room_check': "Ask: 'On `Scores` labeled `'a'..'j'`, how many rows return from `Scores.loc['d':'f']` vs `Scores.iloc[3:6]`?' -> Both return 3 rows (`d, e, f`), because `.loc` includes `'f'` while `.iloc` stops before `6`.",
        'plot_file': None,
    },
    {
        'target_md_idx': 11,
        'code_idx': 12,
        'title': 'Step 6: Creating Vectorized Derived Columns Without Slow Row Loops',
        'timing': 'Pre-Class / Min 13–15',
        'spoken': (
            "Tutorial 5 of Pandas Getting Started teaches one vital production performance lesson: NEVER write a Python `for`-loop (`iterrows()`) to derive row-by-row financial ratios. Cell 12 applies elementwise Series arithmetic across an isolated six-account copy to add interchange fees, unused credit headroom, and limit usage ratios in single vectorized expressions.\n\n"
            "On line 1, `work_df = cardholders_df[...].head(6).copy()` explicitly calls `.copy()` before assigning new columns—eliminating Pandas `SettingWithCopyWarning` errors by detaching the 6-row slice cleanly from master `cardholders_df`. Next, three vectorized expressions execute across all rows simultaneously in C-speed NumPy loops: `work_df['est_interchange_usd'] = (work_df['prev_quarter_spend'] * 0.0185).round(2)`, `credit_headroom_usd` (`credit_limit - prev_quarter_spend`), and `limit_usage_pct` (`(spend / limit) * 100.0` rounded to 1 decimal).\n\n"
            "Across the six printed accounts, `APEX-10001` (`$5,500` limit, `$2,441.60` spend) generates `$45.17` Q1 interchange while retaining `$3,058.40` unused capacity (`44.4%` Q1 limit usage). By contrast, VIP `APEX-10005` (`NovaPay Infinite`, `$29,500` limit, `$8,112.71` spend) contributes **`$150.09`** in quarterly fees—over `25x` `APEX-10003`'s `$5.78` fee—while maintaining `$21,387.29` of comfortable open headroom (`27.5%`).\n\n"
            "Elementwise Series operations handle six rows or six million rows using identical concise syntax. Now let's move to Step 7 in Cell 14 to normalize text labels with `.str` accessors and extract calendar features from timestamps using `.dt`."
        ),
        'statements': [
            (".head(6).copy()", 'Creates an explicit independent DataFrame copy prior to new column assignment.', 'Prevents SettingWithCopyWarning and protects master cardholders_df from accidental slice mutation.'),
            ("(spend * 0.0185).round(2) & (limit - spend)", 'Executes elementwise scalar and column-to-column arithmetic across all rows in C-speed vector loops.', 'Calculates est_interchange_usd, credit_headroom_usd, and limit_usage_pct with zero Python row iteration.'),
        ],
        'output_interp': 'Displays enriched 6-account table contrasting APEX-10001 ($45.17 fee, 44.4% usage) vs APEX-10005 ($150.09 fee, $21,387.29 headroom).',
        'diagram_interp': None,
        'room_check': "Ask: 'Why call `.copy()` after `.head(6)` before assigning `work_df[\"est_interchange_usd\"]`?' -> Explicit `.copy()` avoids ambiguous view assignment warnings.",
        'plot_file': None,
    },
    {
        'target_md_idx': 13,
        'code_idx': 14,
        'title': 'Step 7: Text Normalization (.str) & Time Series Date Extraction (.dt)',
        'timing': 'Pre-Class / Min 15–18',
        'spoken': (
            "Real-world banking data pipelines mix messy tier labels and raw `datetime64` transaction timestamps. Drawing directly from Tutorials 8 and 10 of Pandas Getting Started, Cell 14 introduces vectorized `.str` string helpers and `.dt` calendar extractors so feature engineering runs cleanly across `6,000` Q1 swipes without brittle Python string splitting.\n\n"
            "In Section 1, `text_df` slices five cardholders and chains `.str.replace('NovaPay ', '', regex=False).str.upper()`—passing `regex=False` accelerates exact substring replacement while `.str` safely preserves missing values without crashing on `None`. Right below, `.str.contains('Signature|Infinite', regex=True)` builds a boolean flag marking premium tiers (`regex=True` treats `|` as logical OR). In Section 2 on `transactions_df['txn_date']`, `.dt.month`, `.dt.day_name()`, and `.dt.to_period('M').astype(str)` extract numeric month (`1..3`), weekday labels (`Wednesday`, `Tuesday`), and `YYYY-MM` period buckets directly from native `datetime64` columns.\n\n"
            "Evaluating full Q1 seasonality via `.dt.month.value_counts().sort_index().to_dict()` confirms `2,069` swipes in January (`1`), `1,816` in shorter February (`2`), and `2,115` in March (`3`)—summing cleanly to all `6,000` rows in `transactions_df` (`APEX-10005` `INFINITE` flips `is_high_volume_tier = True`).\n\n"
            "With clean string parsing and calendar extraction mastered, let's advance to Step 8 in Cell 16 for frequency counting, descending outlier sorting, and named split-apply-combine aggregation across all 1,000 cardholders."
        ),
        'statements': [
            (".str.replace(..., regex=False).str.upper() & .str.contains('Signature|Infinite', regex=True)", 'Applies vectorized string cleanup and regex pattern matching safely over object/string Series.', 'Uses regex=False for fast literal stripping vs regex=True for pipe OR matching.'),
            (".dt.month / .dt.day_name() / .dt.to_period('M')", 'Extracts integer months, day-of-week names, and YYYY-MM monthly cohorts directly from datetime64 timestamps.', 'Powers Q1 swipe count verification {1: 2069, 2: 1816, 3: 2115} cleanly in one line.'),
        ],
        'output_interp': 'Prints tier_short/is_high_volume_tier table, top 5 parsed Q1 swipe dates, and monthly volume dictionary {1: 2069, 2: 1816, 3: 2115}.',
        'diagram_interp': None,
        'room_check': "Ask: 'Why pass `regex=False` inside `.str.replace(\"NovaPay \", \"\", regex=False)`?' -> Disabling regex avoids special-character overhead and runs faster on literal prefix cleanup.",
        'plot_file': None,
    },
    {
        'target_md_idx': 15,
        'code_idx': 16,
        'title': 'Step 8: Summary Statistics, .value_counts(), Outlier Sorting & Named GroupBy',
        'timing': 'Pre-Class / Min 18–21',
        'spoken': (
            "Tutorial 6 of Pandas Getting Started focuses on aggregating categorical mix and split-apply-combine KPIs across whole cohorts. In Cell 16, we combine normalized frequency counts, descending top-3 anomaly sorting, and named `groupby` metrics across all `1,000` Apex accounts—quickly exposing both extreme spend spikes and Platinum/Classic credit stress.\n\n"
            "First, `cardholders_df['card_tier'].value_counts(normalize=True).mul(100).round(1)` converts raw row counts into clean portfolio share percentages (`normalize=True`). Second, chaining `.sort_values('prev_quarter_spend', ascending=False).head(3)` ranks the highest spenders immediately to spotlight extreme outliers before regression modeling. Third, `cardholders_df.groupby('card_tier', as_index=False).agg(...)` sets `as_index=False` so `card_tier` stays a regular column instead of collapsing into the row index—pairing explicit tuples (`accounts=('customer_id', 'count')`, `mean_spend`, `median_spend`, `avg_util_pct`, `repay_rate_pct=('GoodBad', lambda s: s.mean() * 100.0)`) before sorting ascending by `mean_spend`.\n\n"
            "All three printouts reveal commercial structure right away. Platinum holds the largest share (`33.2%`), followed by Classic (`27.8%`), Signature (`23.0%`), and Infinite (`16.0%`). Sorting top spenders instantly exposes planted anomalies **`APEX-10642` (`NovaPay Classic`, `$30,335.30`)**, `APEX-10090` (`Platinum`, `$28,927.08`), and `APEX-10015` (`Signature`, `$28,392.06`). Meanwhile, the `groupby` scorecard proves Classic (`$1,563.82` mean vs `$655.56` median, `59.71%` repayment) and Platinum (`44.77%` util, `58.43%` repayment) diverge dramatically from Infinite (`$8,539.91` mean vs `$8,542.94` median, `93.12%` repayment).\n\n"
            "By setting `as_index=False`, our grouped table stays flat and merge-ready. Now let's explore Step 9 in Cell 18 to reshape summaries between cross-tabs, pivot tables, and tidy long formats via `.melt()`."
        ),
        'statements': [
            (".value_counts(normalize=True).mul(100).round(1)", 'Computes normalized category shares directly in percentage points without manual N-division.', 'Shows Platinum 33.2%, Classic 27.8%, Signature 23.0%, Infinite 16.0%.'),
            (".sort_values('prev_quarter_spend', ascending=False).head(3)", 'Surfaces largest Q1 spend records instantly for visual outlier verification.', 'Exposes APEX-10642 ($30,335.30) despite low Classic tier, priming Mod 3-4 P99 capping.'),
            (".groupby('card_tier', as_index=False).agg(..., lambda s: s.mean() * 100.0)", 'Executes SQL-style named split-apply-combine metrics while keeping card_tier as a plain column.', 'Omitting as_index=False locks card_tier into the index, complicating subsequent merges.'),
        ],
        'output_interp': 'Prints tier mix %, top 3 anomalous accounts ($30,335.30 max), and 4-tier scorecard showing repay rates 58.43% (Platinum) to 93.12% (Infinite).',
        'diagram_interp': None,
        'room_check': "Ask: 'On `card_tier` sorting, why does Classic show `$1,563.82` Mean vs `$655.56` Median while Infinite matches at `$8,539.91` vs `$8,542.94`?' -> Classic absorbs extreme right-tail outliers like APEX-10642 ($30,335.30)!",
        'plot_file': None,
    },
    {
        'target_md_idx': 17,
        'code_idx': 18,
        'title': 'Step 9: Reshaping Layouts — pd.crosstab(normalize), .pivot_table() & .melt()',
        'timing': 'Pre-Class / Min 21–24',
        'spoken': (
            "Model pipelines and heatmaps often demand data in completely different geometries—two-dimensional cross-tabs for contingency heatmaps versus narrow tidy records for Seaborn grouped plotting. Following Tutorial 7 of Pandas Getting Started, Cell 18 practices converting between frequency cross-tabs, aggregated pivots, and unpivoted long tables via `.melt()`.\n\n"
            "First, `pd.crosstab(cardholders_df['card_tier'], cardholders_df['GoodBad'], normalize='index').mul(100).round(1)` converts raw counts into row-normalized percentages summing to `100%` across each card tier, letting `160` Infinite accounts compare fairly against `332` Platinum accounts. Second, `.pivot_table(index='card_tier', columns='GoodBad', values='prev_quarter_spend', aggfunc='median')` moves beyond counts to cross-tabulate median dollar spend per risk group. Third, `wide_2.melt(id_vars=['customer_id', 'card_tier'], value_vars=['prev_quarter_spend', 'credit_limit'], var_name='metric', value_name='amount_usd')` melts wide metric columns vertically into normalized `metric` / `amount_usd` pairs.\n\n"
            "In the executed results, `pd.crosstab` confirms Default risk peaks in **Platinum (`41.6%`)** and **Classic (`40.3%`)** before plummeting to **Infinite (`6.9%` Default, `93.1%` Healthy)**. In the pivot table, look closely at Classic: defaulting Classic accounts carry **`$2,305.27` median spend**—over `5.5x` healthy Classic accounts (`$416.00`) because heavy stressed spenders blow out low limits! Finally, `.melt()` cleanly expands `2` wide accounts into `4` long metric rows ready for tidy Seaborn `hue='metric'` plotting.\n\n"
            "With 2D reshaping (`crosstab`, `pivot_table`) and unpivoting (`.melt()`) clear, let's jump to Step 10 in Cell 20 to combine separate banking tables safely—and expose the exact 4 dormant cards deleted by careless inner joins."
        ),
        'statements': [
            ("pd.crosstab(..., normalize='index').mul(100).round(1)", 'Generates row-wise default vs survival percentages cleanly across uneven tier populations.', 'Directly supplies normalized inputs for Module 2/4 Seaborn heatmaps (Platinum 41.6% Default vs Infinite 6.9%).'),
            (".pivot_table(index='card_tier', columns='GoodBad', values='prev_quarter_spend', aggfunc='median')", 'Aggregates a continuous target cleanly across 2D categorical rows and columns.', 'Exposes Classic defaulters ($2,305.27 median) spending 5.5x healthy Classic cards ($416.00)!'),
            (".melt(id_vars=..., value_vars=..., var_name='metric', value_name='amount_usd')", 'Unpivots multiple wide feature columns vertically into tidy key-value records (2 rows -> 4 rows).', 'Essential tidy reshaping step prior to multi-metric Seaborn facet plots.'),
        ],
        'output_interp': 'Verifies normalized tier risk rates, Classic $2,305 vs $416 median spend divergence, and clean 2->4 row melt output.',
        'diagram_interp': None,
        'room_check': "Ask: 'On `.pivot_table()`, why did Classic Bad accounts spend MORE ($2,305 median) than Classic Good accounts ($416)?' -> Low-limit Classic cards that push high utilization balances are heavily liquidity-stressed.",
        'plot_file': None,
    },
    {
        'target_md_idx': 19,
        'code_idx': 20,
        'title': 'Step 10: Combining Tables (merge inner vs. left, .join & vertical pd.concat)',
        'timing': 'Pre-Class / Min 24–27',
        'spoken': (
            "Tutorial 8 of Pandas Getting Started combines data across multiple tables—precisely where silent data loss enters real analytics pipelines. Cell 20 tests `pd.merge` side-by-side on a controlled 3-account sample first, scales that audit to all `1,000` Apex cardholders, and verifies index-aligned `.join()` alongside vertical `pd.concat()`.\n\n"
            "After collapsing `6,000` Q1 swipes into one row per transacting customer (`txn_rollup = transactions_df.groupby('customer_id', as_index=False)...`), we slice `mini_cards` holding two active accounts (`APEX-10001`, `APEX-10002`) plus dormant zero-swipe **`APEX-10168`**. Running `pd.merge(..., on='customer_id', how='inner')` retains only `2` rows—silently deleting `APEX-10168`—whereas `how='left'` followed by `.fillna({'txn_cnt': 0})` preserves all `3` accounts with `txn_cnt = 0.0`. Scaling both joins portfolio-wide proves `INNER` shrinks from `1,000` down to **`996` rows**, dropping four dormant accounts that `LEFT` preserves.\n\n"
            "At the bottom of Cell 20, `mini_cards.set_index('customer_id').join(txn_rollup.set_index('customer_id'), how='left')` confirms `.join()` merges on DataFrame indices (`shape (3, 3)`), while `pd.concat([jan, feb], axis=0, ignore_index=True)` stacks January and February swipe batches vertically into `(4, 7)`. Passing `ignore_index=True` resets stale original row numbers cleanly to `0..3` instead of leaving duplicated indices!\n\n"
            "Always run post-merge `len()` assertions when joining master tables with event logs—never let inner joins purge inactive accounts invisibly. Let's finish with Step 11 in Cell 22 to translate tidy tables into Pandas `.plot()` and a four-panel Seaborn chart grammar."
        ),
        'statements': [
            ("pd.merge(..., on='customer_id', how='inner') vs. how='left'.fillna({'txn_cnt': 0})", 'Contrasts silent deletion of dormant accounts (996) against complete retention with zero-count fills (1,000).', 'Omitting .fillna(0) leaves NaN gaps that poison downstream ticket-size divisions.'),
            (".set_index('customer_id').join(..., how='left')", 'Demonstrates index-keyed horizontal table joining producing clean (3, 3) output.', 'Use .join() when matching aligned indices and pd.merge() for explicit column-key SQL joins.'),
            ("pd.concat([jan, feb], axis=0, ignore_index=True)", 'Stacks monthly transaction DataFrames vertically (axis=0) while resetting a clean 0..3 RangeIndex.', 'Without ignore_index=True, original scattered index numbers create duplicate label traps.'),
        ],
        'output_interp': 'Proves dormant APEX-10168 drops under INNER (2 rows / 996 portfolio) vs saved under LEFT (3 rows / 1,000 portfolio), plus (3, 3) join and (4, 7) concat.',
        'diagram_interp': None,
        'room_check': "Ask: 'Suppose you write `pd.merge(..., how='left')` and skip `.fillna({'txn_cnt': 0})`. What breaks in Module 4?' -> Dividing spend by NaN propagates NaN across dormant accounts instead of clean zero tickets.",
        'plot_file': None,
    },
    {
        'target_md_idx': 21,
        'code_idx': 22,
        'title': 'Step 11: Quick Plotting (df.plot) & 4-Panel Seaborn Grammar (Scatter, Box, Bar)',
        'timing': 'Pre-Class / Min 27–30',
        'spoken': (
            "Completing our progression with Tutorial 4 of Pandas Getting Started, Cell 22 connects fast exploratory `df.plot()` directly to publication-grade object-oriented Matplotlib and Seaborn panels (`fig, axes = plt.subplots(2, 2, figsize=(14.2, 8.2))`). Choosing plot geometry intentionally—and filtering anomalies from scatter plots while retaining them inside boxplots—turns raw columns into instant portfolio insights.\n\n"
            "In panel `[0, 0]`, `monthly_portfolio_df.plot(x='month', y='total_portfolio_spend', kind='line', marker='o', legend=False, ax=axes[0, 0])` routes Pandas plotting straight into a targeted subplot axis with `30`-degree rotated month ticks. On `[0, 1]`, `sns.scatterplot` plots the first `150` core non-outlier cards (`< 16000`) colored by `hue='card_tier'` and ordered strictly via `hue_order=tier_order` (`alpha=0.75`). On `[1, 0]`, `sns.boxplot` renders unfiltered `head(200)` cards with bright red outlier fliers (`flierprops=dict(marker='o', markerfacecolor=ALERT_RED, markersize=5)`), while `[1, 1]` calls modern `sns.barplot(..., hue='card_tier', legend=False, errorbar=None)` (`errorbar=None` avoids cluttered error whiskers and replaces deprecated `ci=None`) before `plt.tight_layout()` and `plt.savefig('preread2_viz_grammar.png', dpi=150)`.\n\n"
            "Calling `plt.savefig()` ahead of `plt.show()` guarantees the full `1420 x 820` four-panel dashboard writes to disk before interactive backends flush figure memory.\n\n"
            "Reading all four rendered panels of `preread2_viz_grammar.png` clockwise: Top-Left traces monthly portfolio spend rising smoothly from `~$3.16M` (Jan 2025) through `$3.47M` (Apr 2025) and `$4.15M` (Apr 2026) up to `~$4.25M` (Dec 2026). Top-Right splits the core scatter into two distinct spatial groups: Classic (blue), Platinum (orange), and lower Signature (green) cluster below `$105K` income and `$5,200` spend, separated cleanly from the high-limit Signature and Infinite (red) cloud spanning `$122K–$170K` income and `$5,200–$11,500` spend. Bottom-Right climbs smoothly via clean whisker-free tier mean bars from `~$1,564` (Classic) up to `~$8,540` (Infinite), while Bottom-Left exposes extreme red outlier dots peaking near **`$28.9K`** on Platinum and **`$28.4K`** on Signature—handing off straight into Module 2's main live coding notebook."
        ),
        'statements': [
            ("df.plot(x='month', y='total_portfolio_spend', kind='line', marker='o', legend=False, ax=axes[0, 0])", 'Integrates Pandas built-in quick plotting straight onto an object-oriented Matplotlib subplot Axes.', 'Proves df.plot() works seamlessly inside fig, axes dashboard layouts via ax=.'),
            ("sns.scatterplot(..., hue='card_tier', hue_order=tier_order, alpha=0.75)", 'Plots core (<$16K) income vs spend colored cleanly by ordered card tier.', 'Passing hue_order preserves Classic->Infinite legend progression instead of arbitrary data order.'),
            ("sns.boxplot(..., flierprops=...) & sns.barplot(..., errorbar=None)", 'Pairs outlier-highlighting flier styling with modern whisker-free barplot grammar.', 'Uses errorbar=None (Seaborn >=0.12 standard) and executes savefig() cleanly before plt.show().'),
        ],
        'output_interp': 'Renders and saves the 4-panel preread2_viz_grammar.png dashboard (1420 x 820) uniting Pandas .plot() with Seaborn Scatter, Boxplot, and Barplot.',
        'diagram_interp': "Top-Left ('Pandas .plot()'): Navy monthly spend line climbs from ~$3.16M (Jan 2025) through ~$4.15M (Apr 2026) up to ~$4.25M (Dec 2026). Top-Right ('sns.scatterplot'): Clean dual-cluster separation between <$105K Classic/Platinum/lower-Signature (<$5.2K spend) vs $122K-$170K affluent Signature/Infinite ($5.2K-$11.5K spend). Bottom-Left ('sns.boxplot'): Boxes step upward across tiers while bright red circle fliers pinpoint spikes at ~$28.9K (Platinum) and ~$20.5K/$28.4K (Signature). Bottom-Right ('sns.barplot(errorbar=None)'): Clean mean bars climb from ~$1,564 (Classic) to ~$8,540 (Infinite).",
        'room_check': "Ask: 'Why use `hue_order=tier_order` and `errorbar=None` on Seaborn panels?' -> `hue_order` stops legends from scrambling alphabetically/by encounter order, and `errorbar=None` uses modern Seaborn syntax to eliminate distracting CI whiskers.",
        'plot_file': '00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs__C22_0.png',
    },
]


# ---------------------------------------------------------------------------
# Helper: Single-pass Cell reference rewriter
# ---------------------------------------------------------------------------
def remap_cell_refs(text: str, mapping: dict) -> str:
    if not text or not mapping:
        return text
    return re.sub(
        r'\bCell (\d+)\b',
        lambda m: f"Cell {mapping.get(int(m.group(1)), int(m.group(1)))}",
        text,
    )


def remap_notebook_entries(entries: list, code_map: dict, plot_stem: str = None, ref_map: dict = None):
    for e in entries:
        old_ci = e['code_idx']
        new_ci = code_map[old_ci]
        e['code_idx'] = new_ci
        e['target_md_idx'] = new_ci - 1
        if e.get('plot_file') and plot_stem:
            e['plot_file'] = f"{plot_stem}__C{new_ci}_0.png"
        if ref_map:
            e['spoken'] = remap_cell_refs(e['spoken'], ref_map)


# ---------------------------------------------------------------------------
# 2. Enrichment Patches for Thin Cells (stmts=1 -> >= 2-4 param rows)
# ---------------------------------------------------------------------------
EXTRA_STATEMENTS = {
    # --- NovaPay Setup & Mod7 PreRead C08 ---
    ('02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb', 2): [
        ('importlib.util.find_spec(mod) is None', 'Scans numpy, pandas, matplotlib, seaborn, and scikit-learn availability before running quiet installs.', 'Avoids Colab/JupyterLite setup latency when libraries are already present.'),
        ('load_novapay_apex_data(seed=42) + .head(3).to_string(index=False)', 'Loads all 4 synchronized NovaPay tables deterministically and immediately previews top-3 cardholder rows.', 'Quick win verifies pd/np/sklearn versions alongside APEX-10001..10003 right after boot.'),
    ],
    ('04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb', 1): [
        ('load_novapay_apex_data(seed=42) & sklearn preprocessing imports', 'Generates clean ground-truth cardholders_df alongside flawed bureau_snapshot_df (9 MCAR NaNs) and imports StandardScaler, MinMaxScaler, train_test_split.', 'Provides exact ground truth for Phase 3 imputation and scaling benchmarks.'),
        ("bureau_snapshot_df[...isna()].head(3).to_string()", 'Displays the first 3 missing utilization accounts (rows 169, 196, 202) immediately after data load.', 'Stage quick win confirms genuine NaNs in credit_utilization_pct alongside intact income/limit/spend values.'),
    ],
    ('05_Mod5_Spend_Forecasting_Regression/00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb', 2): [
        ('importlib.util.find_spec(_REQUIRED_PKGS) & load_novapay_apex_data(seed=42)', 'Verifies statsmodels + scikit-learn runtime dependencies and initializes seed=42 tables.', 'Prevents package mismatches between Colab and local notebooks.'),
        ("cardholders_df[['customer_id', 'prev_quarter_spend', 'avg_monthly_spend', 'next_quarter_spend']].head(3)", 'Prints top-3 spend and collinear monthly averages right after setup.', 'Previews both target (next_quarter_spend) and collinear twin (avg_monthly_spend) immediately.'),
    ],
    ('05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb', 1): [
        ('import statsmodels.api as sm; variance_inflation_factor; RidgeCV/LassoCV/ElasticNetCV', 'Preloads both inference engines (OLS, VIF) and cross-validated shrinkage pipelines.', 'Keeps every regression section clean and comparable across identical holdout splits.'),
        (".clip(upper=quantile(0.99)) + .head(3).to_string(index=False)", 'Applies P99 spend Winsorization upfront and previews top-3 clean regression accounts alongside min/mean/max target bounds.', 'Verifies strictly positive domain ($570.39 to $15,954.48) so MAPE division stays safe.'),
    ],
    ('06_Mod6_Default_Risk_Classification/00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb', 2): [
        ('load_novapay_apex_data(seed=42)', 'Reproduces the 1,000-account risk cohort (692 Good / 308 Bad) identically across runs.', 'Guarantees bit-for-bit parity on Logistic Regression log-odds and Decision Tree splits.'),
        ("cardholders_df[['customer_id', 'card_tier', 'credit_utilization_pct', 'CreditHistory', 'GoodBad']].head(3)", 'Previews classification features, categorical CreditHistory codes, and binary GoodBad target immediately.', 'Quick win highlights mixed continuous + categorical inputs needing One-Hot Encoding in Cell 4.'),
    ],
    ('07_Mod7_Cardholder_Segmentation/00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb', 2): [
        ('load_novapay_apex_data(seed=42)', 'Initializes the cardholder table while withholding GoodBad and true_persona from unsupervised clustering.', 'Maintains target-free unsupervised discipline prior to K-Means and Ward clustering.'),
        ("cardholders_df[['customer_id', 'annual_income_k', 'credit_limit', 'credit_utilization_pct', 'cross_border_pct']].head(3)", 'Displays the 4 purely behavioral clustering axes alongside raw dollar/percent scale differences right away.', 'Immediate quick win shows why $5,500-$9,200 limits require StandardScaler vs 1.64%-75.45% ratios.'),
    ],
    ('07_Mod7_Cardholder_Segmentation/00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb', 8): [
        ("demo = cardholders_df[cluster_cols].copy(); demo['cluster'] = km4", 'Attaches cluster assignments onto raw unscaled dollar and percentage features without overwriting master tables.', 'Never aggregate standardized z-scores for CMO targeting—work in real commercial dollars and %.'),
        ("demo.groupby('cluster').mean().round(1) & .index.map(name_map)", 'Computes clean unscaled cluster centroids rounded to 1 decimal and maps labels into a readable profiling table.', 'Exposes Segment 0 (78.0% util high stress), Segment 2 ($148.8K / 32.9% xborder), and Segment 3 (6.8% dormant) clearly.'),
        ('Trait-based naming production guardrail', 'Production pipelines replace hardcoded integer keys {0..3} with behavioral threshold rules.', 'Protects CRM targeting whenever K-Means cluster integer labels permute across retrains.'),
    ],

    # --- CrestPay Practice Notebooks (Zero Solutions Spoilers!) ---
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/01_Practice_CrestPay_Horizon_Blueprint.ipynb', 2): [
        ('load_crestpay_horizon_data(seed=42)', 'Initializes deterministic 1,000-merchant sandbox tables (merchants_df, kyb_snapshot_df, orders_df, monthly_gmv_df) in memory.', 'Reproduces identical benchmark figures across every learner laptop.'),
        ('4-party B2B economics constants & quick-win inspection readiness', 'Establishes 2.10% blended take rate vs $8,000 default charge-off (33.3x asymmetry) upfront.', 'Sets commercial risk stakes before auditing schema, tier P&L, and 24-month trends.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/02_Practice_Python_NumPy_Pandas_Viz.ipynb', 2): [
        ('load_crestpay_horizon_data(seed=42)', 'Materializes identical CrestPay 4-table B2B dataset directly in RAM for zero-file practice.', 'Verifies shapes (1000, 16) merchants and (6000, 7) orders cleanly.'),
        ('Shared Seaborn theme & palette tokens', 'Configures whitegrid plotting theme and CrestPay brand colors (CRESTPAY_INDIGO, EMERALD_TEAL, RISK_CRIMSON).', 'Standardizes visual contrast before Task 4 multi-panel Seaborn layout.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/02_Practice_Python_NumPy_Pandas_Viz.ipynb', 10): [
        ('fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.0))', 'Creates a 2-row x 2-column grid passing explicit ax=axes[r, c] handles into each Seaborn chart.', 'Remember 0-based tuple indexing axes[0, 0]..axes[1, 1] and plt.tight_layout() before show().'),
        ("core_m (< 35000) scatter vs. full merchants_df boxplot", 'Restricts outlier-sensitive scatterplot to core sellers (<$35K) while keeping unfiltered outliers visible inside boxplot.', 'Never drop outliers globally; preserve them on Boxplot so flash spikes ($44K-$64K) stand out.'),
        ("sns.barplot(..., errorbar=None) & tick_params(axis='x', rotation=15)", 'Uses modern errorbar=None (instead of deprecated ci=None) and tilts overlapping Horizon tier labels.', 'Also watch ascending numeric sort on LoanStatus hue (0 vs 1) inside [1, 1] histplot(kde=True).'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/03_Practice_Descriptive_Stats_Portfolio.ipynb', 2): [
        ('load_crestpay_horizon_data(seed=42)', 'Generates deterministic 1,000 merchant and 6,000 order records retaining all 10 flash GMV spikes.', 'Deliberately leaves raw anomalies untouched until Module 4 Winsorization.'),
        ('from scipy import stats', 'Preloads SciPy statistical helpers alongside Pandas/NumPy for Tasks 1–4.', 'Ensures identical four-decimal averages, ddof=1 SD parity, and correlation bounds.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/03_Practice_Descriptive_Stats_Portfolio.ipynb', 8): [
        ("core_sub = merchants_df[prev_quarter_gmv < 35000]", 'Separates 990 core sellers from 10 extreme anomalies before comparing linear vs rank correlation.', 'Passing unfiltered data into Panel 2 scatter collapses core sellers into the bottom-left corner.'),
        (".corr(method='pearson') vs. .corr(method='spearman')", 'Measures extreme sensitivity of raw covariance (0.8757 -> 0.9937) vs monotonic rank invariance (0.9725).', 'Remember Spearman converts values to sorted ranks 1..N first so outliers cannot skew covariance.'),
        ("np.arange(0, 72000, 3000) bins + axvline(mean/median)", 'Defines crisp $3,000 histogram bins with vertical Mean and Median markers on axes[0].', 'Exposes bimodal SME ($3K-$12K) vs Enterprise ($18K-$23K) clusters plus tail spikes.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/04_Practice_Diagnostic_EDA_FeatureEng.ipynb', 2): [
        ('load_crestpay_horizon_data(seed=42)', 'Initializes clean ground-truth merchants_df alongside flawed kyb_snapshot_df carrying 9 utilization nulls.', 'Allows exact accuracy benchmarking against true unmasked utilization.'),
        ('chi2_contingency, SimpleImputer, train_test_split, StandardScaler, MinMaxScaler', 'Preloads all SciPy contingency and Scikit-Learn preprocessing transformers cleanly upfront.', 'Enforces unified split-first, train-only preprocessing architecture across Tasks 1–4.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/04_Practice_Diagnostic_EDA_FeatureEng.ipynb', 6): [
        ("tukey_fence = q3 + 1.5 * (q3 - q1) vs. p99 = g.quantile(0.99)", 'Contrasts pooled Tukey fence ($18,286.85) flagging 132 legitimate Enterprise VIPs vs surgical P99 capping ($23,020.98).', 'Apply .clip(upper=p99) into new column prev_gmv_clean without deleting rows.'),
        ("((seller_tier == 'Horizon Enterprise') & (g > tukey_fence)).sum()", 'Counts exact Enterprise false positives via parenthesized boolean conditions.', 'Forgetting parentheses around & raises ValueError due to Python operator precedence.'),
        ("sns.boxplot(x=...) + axes[r].axvline(...)", 'Visualizes BEFORE vs AFTER horizontal boxplots with vertical dashed threshold references.', 'Confirms compressed box expansion while keeping Enterprise dots safely inside P99.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/04_Practice_Diagnostic_EDA_FeatureEng.ipynb', 8): [
        ("pd.crosstab(eda_df['RiskRating'], eda_df['LoanStatus'], normalize='index') * 100", 'Normalizes contingency rows to 100% so small cohort B10 (42 accts) compares cleanly against B14 (308 accts).', 'Reveals dramatic 19.05% (B10) to 93.83% (B14) survival gradient.'),
        ("chi2_contingency(ct_counts) & cramers_v = np.sqrt(chi2 / (N * (min(shape) - 1)))", 'Tests independence STRICTLY on raw integer ct_counts (never normalized percentages!) and scales Cramer V into [0, 1].', 'Expect chi2=162.42, p=4.43e-34, Cramer V=0.403 justifying One-Hot Encoding.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/05_Practice_GMV_Forecasting_Regression.ipynb', 2): [
        ('train_test_split(..., test_size=0.20, random_state=42) on P99-clean reg_df', 'Constructs frozen 800-train / 200-test regression partitions after P99 GMV Winsorization.', 'Guarantees fair holdout benchmarking across SLR, MLR, OLS, Ridge, Lasso, and ElasticNet.'),
        ('min(next_quarter_gmv) = $3,247.73 positive-domain check + sklearn/statsmodels imports', 'Confirms strictly positive targets before modeling while importing sm.OLS, VIF, and CV shrinkage estimators.', 'Zero or negative targets break MAPE denominators; >$3,247 domain ensures stable percentage metrics.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/05_Practice_GMV_Forecasting_Regression.ipynb', 4): [
        ("LinearRegression().fit(train_df[['prev_gmv_clean']], y) vs. base_feats", 'Contrasts double-bracketed 2D single-feature SLR input against 6-feature MLR input.', 'Single brackets pass a 1D Series and raise ValueError inside Scikit-Learn .fit().'),
        ('np.sqrt(mean_squared_error(...)), MAE, MAPE*100, max_error', 'Computes 5 holdout metrics using np.sqrt(MSE) since modern Scikit-Learn dropped squared=False.', 'Expect RMSE dropping from $740.48 (SLR) to $678.35 (MLR) and MaxErr $2,267 -> $1,896.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/05_Practice_GMV_Forecasting_Regression.ipynb', 6): [
        ("sm.OLS(y_tr, sm.add_constant(X_tr)).fit()", 'Explicitly prepends intercept column before classical OLS inference (unlike automatic Scikit-Learn intercepts).', 'Omitting add_constant forces regression lines through origin (0, 0).'),
        ('variance_inflation_factor(X_sm_col.values, i + 1)', 'Computes VIF across collinear_feats using index offset i + 1 to skip column 0 (const).', 'Exposes VIF > 18,600 on GMV twins alongside VIF > 15 on working_cap_limit / annual_revenue_k.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/05_Practice_GMV_Forecasting_Regression.ipynb', 8): [
        ("Pipeline([('sc', StandardScaler()), ('m', RidgeCV/LassoCV/ElasticNetCV(cv=5))])", 'Wraps training-fold z-score standardization inside 5-fold CV so large dollars and small rates face equal penalty.', 'Apply max_iter=10000 and l1_ratio=[0.2, 0.5, 0.9] cleanly across np.logspace(-2, 3, 40).'),
        ("named_steps['m'].coef_", 'Inspects learned standardized weights directly from the inner estimator step inside each Pipeline.', 'Contrasts unregularized OLS collinear sign flipping (-$2,879.50) vs Lasso L1 zeroing avg_monthly_gmv to 0.00.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/05_Practice_GMV_Forecasting_Regression.ipynb', 10): [
        ("axes[1].scatter(best_pred, y_te - best_pred) + axhline(0.0)", 'Plots L.I.N.E. residuals against PREDICTED values (y_hat) on X rather than Actuals (y) to prevent artificial tilt.', 'Checks zero-centered homoscedastic spread across both SMB ($4K-$14K) and Enterprise ($20K-$26K) clusters.'),
        ('sum * 0.021 take-rate portfolio error check', 'Compares summed predicted vs actual 200-merchant Q2 fee pools at 2.10% take rate.', 'Error cancellation brings aggregate variance near +0.417% ($49,113 actual vs $49,318 predicted).'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/06_Practice_Merchant_Default_Classification.ipynb', 2): [
        ("pd.get_dummies(..., drop_first=True, dtype=int) -> (1000, 15)", 'Encodes 8 continuous + 2 categorical features into clean 0/1 integer matrix omitting reference baselines.', 'Prevents Dummy Variable Trap and avoids Pandas boolean dtype quirks.'),
        ("train_test_split(X, y, test_size=0.25, stratify=y, random_state=42)", 'Locks 750/250 partitions preserving exact 70.90% Healthy class balance in both sets.', 'Keeps identical test holdout sellers across Logistic Regression, Decision Trees, and Random Forest.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/06_Practice_Merchant_Default_Classification.ipynb', 4): [
        ("Pipeline([('sc', StandardScaler()), ('clf', LogisticRegression(max_iter=1000, random_state=42))])", 'Fits standardized log-odds scorecard generating discrete .predict() and continuous .predict_proba()[:, 1] scores.', 'Never pass discrete .predict() into roc_auc_score()—use column 1 continuous probabilities!'),
        ("confusion_matrix(y_test, y_pred).ravel() & np.exp(named_steps['clf'].coef_[0])", 'Unpacks [tn, fp, fn, tp] (flagging Top-Right FP defaults) and converts log-odds weights into Odds Ratios.', 'Expect Acc ~85.6%, AUC ~0.876, and RiskRating_B14 OR ~2.20x vs credit_line_util_pct OR ~0.53x.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/06_Practice_Merchant_Default_Classification.ipynb', 6): [
        ("DecisionTreeClassifier(random_state=42) vs. GridSearchCV(..., scoring='roc_auc', cv=5)", 'Exposes depth-16 memorization (100% Train -> 70.4% Test) vs 5-fold AUC-guided tree pruning (depth 4, 13 leaves).', 'Optimizing scoring=\'roc_auc\' preserves ranking power across future risk thresholds.'),
        ("RandomForestClassifier(n_estimators=200, max_depth=8, min_samples_leaf=8, n_jobs=-1) & Bad_Recall", 'Trains 200 bagged trees and tracks class-0 default capture tn / (tn + fp) cleanly vs recall_score (class 1).', 'RF edges LogReg on CrestPay (AUC 0.8823 vs 0.8761) due to B2B seller-tier nonlinearities.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/06_Practice_Merchant_Default_Classification.ipynb', 8): [
        ('roc_curve(y_test, model.predict_proba(X_test)[:, 1]) loop', 'Traces continuous discrimination frontiers across all 4 classifiers over [0, 1] dashed diagonal.', 'Places RF (0.882) and LogReg (0.876) cleanly at top-left frontier.'),
        ("sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Blues') & .sort_values(ascending=True).tail(8)", 'Formats integer counts cleanly (without scientific 1.6e+02) and places top Gini driver at top of barh.', 'Recall Matplotlib barh draws index 0 at the bottom, so ascending sort puts credit_line_util_pct on top.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/06_Practice_Merchant_Default_Classification.ipynb', 10): [
        ("(probs >= t).astype(int) over [0.50, 0.60, 0.70, 0.80]", 'Thresholds predicted P(Healthy) probabilities cleanly without retraining any model weights.', 'Frozen metrics across rows mean static .predict() was used instead of dynamic >= t!'),
        ('Expected_Loss = fp * 8000 + fn * 240', 'Quantifies asymmetric 33.3x penalty trade-off across gates for both LogReg and Random Forest.', 'Sacrificing $240 margin on borderline cases prevents $8,000 charge-offs (LR saves -$85.4K; RF hits $78.2K min).'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/07_Practice_Merchant_Segmentation.ipynb', 2): [
        ("StandardScaler().fit_transform(merchants_df[cluster_features])", 'Standardizes 4 operational dimensions (revenue, cap limit, util %, intl %) onto mean 0, std 1.', 'Prevents $50,000 credit limits from overpowering percentage axes in Euclidean distance.'),
        ('Target-free feature list verification (shape 1000 x 4)', 'Strictly excludes LoanStatus, next_quarter_gmv, and true_segment before fitting KMeans or Ward linkage.', 'Zero target leakage ensures segments reflect genuine operational behavior.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/07_Practice_Merchant_Segmentation.ipynb', 4): [
        ("KMeans(n_clusters=k, n_init=25, random_state=42).fit_predict(X_scaled) for k in range(2, 9)", 'Tests 7 cluster counts with 25 random centroid restarts and passes NO y label argument.', 'Tracks both .inertia_ (WCSS) and silhouette_score(X_scaled, lbls) on standardized coordinates.'),
        ('Elbow + Silhouette dual curve with axvline(4)', 'Identifies unanimous joint corner (WCSS 163.5) and Silhouette peak (0.7635) at K=4.', 'Always evaluate Silhouette on scaled X_scaled—never raw unscaled dollars!'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/07_Practice_Merchant_Segmentation.ipynb', 6): [
        ("AgglomerativeClustering(n_clusters=4, linkage='ward') & adjusted_rand_score(km4, agg4)", 'Validates cluster consensus (ARI=1.0000) across two completely distinct algorithm families regardless of integer ID numbering.', 'Direct == label comparison fails when algorithms swap cluster ID numbers.'),
        ("PCA(n_components=2, random_state=42) & dendrogram(linkage(..., method='ward'), truncate_mode='lastp', p=16)", 'Projects 4D clusters onto 2 visual axes (95.58% variance) AFTER clustering, paired with top-16 Ward merge tree.', 'Omitting truncate_mode renders 1,000 unreadable leaf stems across the bottom axis.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/07_Practice_Merchant_Segmentation.ipynb', 8): [
        ('prof_df.groupby(cluster).mean() on UNSCALED merchants_df + (1 - LoanStatus) * 100', 'Profiles commercial metrics in real dollars/$K/% and inverts Healthy survival rate to true Default Rate %.', 'Never brief CMOs on z-score means or confuse Healthy % with Default %.'),
        ("Post-hoc adjusted_rand_score(true_segment, km4) & behavioral label mapping", 'Evaluates unsupervised recovery strictly after modeling (ARI=1.0000) and labels cohorts by traits (>35% intl, >60% util).', 'Trait-based rules protect promo freezes (72.87% default cluster) even when centroid numbers permute.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Practice_Notebooks/07_Practice_Merchant_Segmentation.ipynb', 10): [
        ('edges = np.quantile(expected, np.linspace(0, 1, 11)); edges[0], edges[-1] = -np.inf, np.inf', 'Computes baseline decile quantiles widened with infinite outer boundaries to catch out-of-range test surges.', 'Prevents stressed Month-6 utilization values from dropping outside np.histogram bins.'),
        ('np.clip(pct, 1e-4, 1.0) & sum((a - e) * np.log(a / e))', 'Prevents ZeroDivisionError/NaN in empty deciles and triggers GREEN (<0.10), AMBER (0.10-0.25), RED (>=0.25) MLOps gates.', 'Catches macro stress (Month 1=0.0273 GREEN vs Month 6=2.3170 RED) before 90-180 day defaults hit.'),
    ],

    # --- CrestPay Solutions Notebooks ---
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/01_Solutions_CrestPay_Horizon_Blueprint.ipynb', 2): [
        ('importlib.util.find_spec(...) & load_crestpay_horizon_data(seed=42)', 'Initializes zero-install environment and builds 1,000 merchants, 1,000 KYB snapshots, 6,000 orders, and 24 monthly rows.', 'Guarantees reproducible seed=42 benchmarks down to the cent.'),
        ("merchants_df[...].head(3).to_string(index=False)", 'Stage Quick-Win displays CREST-10001..10003 right after data generation.', 'Immediate view contrasts tier, working_cap_limit, prev_quarter_gmv, and LoanStatus before Task 1.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/01_Solutions_CrestPay_Horizon_Blueprint.ipynb', 4): [
        ("for tbl_name, tbl in [...]: tbl.shape, list(tbl.columns)", 'Audits structural grain and schemas across all 4 synchronized CrestPay tables.', 'Prevents grain mixups between 1,000 merchant accounts and 6,000 individual orders.'),
        ("merchants_df[...].head(4).to_string(index=False) & .dtypes", 'Verifies clean numeric/string machine types and surfaces leaky forward targets (next_quarter_gmv, LoanStatus).', 'Firewall check keeps post-origination targets excluded from application features.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/01_Solutions_CrestPay_Horizon_Blueprint.ipynb', 10): [
        ("gmv_m = monthly_gmv_df['total_platform_gmv'].to_numpy() / 1e6; np.polyfit(np.arange(24), gmv_m, deg=1)", 'Scales 24-month platform GMV into millions and fits OLS linear monthly growth slope (+$0.0688M/mo).', 'Always pass numeric positions np.arange(24) instead of text dates into np.polyfit.'),
        ("fig, axes = plt.subplots(1, 2, figsize=(13, 4.4)) + axes[1].twinx()", 'Pairs 24-month macro trend (+34.64%) beside tier GMV bars + secondary default-rate diamonds.', 'Exposes the commercial X-crossover: Starter 43.3% / Growth 38.4% risk vs Enterprise 1.4% default.'),
        ('plt.tight_layout(); plt.savefig(..., dpi=150); plt.show()', 'Saves mod1_crestpay_overview.png to disk prior to interactive buffer release.', 'Rendered image confirms crisp margins, non-overlapping ticks, and readable twin-axis annotations.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/01_Solutions_CrestPay_Horizon_Blueprint.ipynb', 13): [
        ("orders_df['is_intl_buyer'].mean() * 100", 'Direct binary mean gives exact 19.65% international order share across 6,000 Q1 orders.', 'Faster and cleaner than manual conditional row filtering.'),
        ("orders_df.groupby('category', as_index=False).agg(...).sort_values('Total_GMV', ascending=False)", 'Aggregates Orders, Total_GMV, and Avg_Ticket per B2B category ranked descending.', 'Surfaces Wholesale Supplies ($565.8K, 21.8% GMV) cleanly ahead of Cloud & SaaS.'),
        ('CRISP-DM 3-Question ML Task Classifier', 'Maps business requests explicitly to Descriptive Summary, Supervised Regression (GMV), or Classification (LoanStatus).', 'Locks exact modeling targets before transitioning into Module 2 data engineering.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/02_Solutions_Python_NumPy_Pandas_Viz.ipynb', 2): [
        ('load_crestpay_horizon_data(seed=42)', 'Loads all 4 B2B commerce tables deterministically using isolated default_rng(42).', 'Plants exact 4 dormant merchants and 9 missing KYB cells matching Modules 2–4.'),
        ("merchants_df[['merchant_id', 'seller_tier', 'credit_line_util_pct', 'prev_quarter_gmv']].head(3)", 'Stage Quick-Win displays CREST-10001..10003 right after setup.', 'Immediately exposes Starter 79.81% high utilization beside low-utilization CREST-10003 (8.65%).'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/02_Solutions_Python_NumPy_Pandas_Viz.ipynb', 13): [
        ("core_m = merchants_df[prev_quarter_gmv < 35000]; sns.scatterplot(data=core_m, hue='seller_tier', hue_order=tier_order, alpha=0.65)", 'Filters flash spikes (<$35K) ONLY for Scatterplot so core SME and Enterprise clouds separate legibly.', 'Maintains canonical tier legend progression cleanly via hue_order.'),
        ("sns.boxplot(data=merchants_df, flierprops=dict(marker='o', markerfacecolor=RISK_CRIMSON, markersize=5))", 'Plots unfiltered merchants_df on [0, 1] so all 10 flash anomalies ($44.4K–$63.8K) render as crimson dots.', 'Contrasts scale isolation discipline between scatter vs boxplot panels.'),
        ("sns.barplot(..., errorbar=None) & sns.histplot(..., hue='LoanStatus', kde=True, bins=20)", 'Eliminates bar error whiskers via errorbar=None and overlays Healthy vs Default utilization densities.', 'Observes Seaborn sorting LoanStatus=0 (blue) before 1 (orange), prompting explicit palette dicts in prod.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb', 2): [
        ('load_crestpay_horizon_data(seed=42) & from scipy import stats', 'Builds deterministic 1,000-merchant dataset with 10 flash GMV spikes and loads SciPy statistical tooling.', 'Maintains raw tail spikes untouched until Module 4 Winsorization.'),
        ("merchants_df[['merchant_id', 'seller_tier', 'prev_quarter_gmv', 'credit_line_util_pct']].head(3)", 'Stage Quick-Win previews CREST-10001..10003 Q1 GMV and utilization directly after setup.', 'Confirms clean table load alongside CREST-10001 ($7,748.66 / 79.81% util).'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb', 4): [
        ('s_all = merchants_df["prev_quarter_gmv"]; s_core = s_all[s_all < 35000]', 'Isolates 990 core sellers below $35,000 to measure exact dollar sensitivity of Mean vs Median.', 'Mean plunges -$438.31 ($10,525.87 -> $10,087.56) while Median shifts just -$82.38 ($8,698.88 -> $8,616.50).'),
        (".mode().iloc[0] on seller_tier & missed_settlements_12m", 'Safely unpacks first element from Pandas .mode() Series to avoid ugly multi-line Series printouts.', 'Confirms modal seller tier Horizon Growth (361 accts) and modal 0 missed settlements.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb', 7): [
        ("util.quantile(0.75) - util.quantile(0.25) & (util.std() / util.mean()) * 100", 'Quantifies Range (91.99%), middle-50% IQR (50.89%), and unitless CV% (65.91%) across utilization.', 'CV standardizes dispersion comparisons across dollars, years, and percentage metrics.'),
        ('util.std() vs. np.std(arr) vs. np.std(arr, ddof=1)', 'Proves Pandas Bessel sample correction (26.7072, ddof=1) vs NumPy default population denominator (26.6938, ddof=0).', 'Passing ddof=1 in NumPy aligns financial variance reconciliations identically.'),
        ('.skew() & .kurtosis() across 4 variables (Fisher excess)', 'Diagnoses normal owner_age (+0.102 skew) vs severe leptokurtic prev_quarter_gmv (+2.947 skew, +15.040 excess kurtosis).', 'Recall Pandas .kurtosis() already subtracts 3.0 (Normal = 0.0).'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb', 10): [
        (".corr(method='pearson') vs. .corr(method='spearman') on Full vs Core", 'Proves 10 spikes crush Pearson (0.8757 -> 0.9937, +0.1180 swing) while Spearman remains invariant (0.9725 -> 0.9723).', 'Spearman rank transform insulates initial signal discovery from leverage outliers.'),
        ('np.arange(0, 72000, 3000) bins + axvline(mean/median) & axes[1].scatter(core_sub)', 'Renders bimodal crimson histogram + core linear scatter saved as mod3_crestpay_skew.png.', 'Histogram exposes SME ($3K-$12K) vs Enterprise ($18K-$23K) clusters plus $64K outliers; Panel 2 separates both clusters cleanly.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb', 13): [
        ('assert corr_mat.min().min() >= -1.0 - 1e-12 and corr_mat.max().max() <= 1.0 + 1e-12', 'Validates mathematical [-1, +1] bounds across the 10x10 matrix allowing floating-point rounding tolerance.', 'Guards automated correlation scripts from impossible > 1.00 assertions.'),
        ("corr_mat['LoanStatus'].drop('LoanStatus') -> .idxmax() / .idxmin()", 'Strips self-correlation (+1.00) before identifying top positive (working_cap_limit +0.3564) and risk (util -0.5507) drivers.', 'Omitting .drop() returns LoanStatus itself as top driver.'),
        ("np.triu(np.ones_like(corr_mat, dtype=bool), k=1) inside sns.heatmap(..., vmin=-1, vmax=1, center=0)", 'Masks redundant upper triangle above diagonal (k=1 keeps 1.00 self-correlations!) with centered RdBu_r colors.', 'Glowing +0.96 tile between annual_revenue_k and working_cap_limit previews Module 5 VIF trouble.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/04_Solutions_Diagnostic_EDA_FeatureEng.ipynb', 2): [
        ('load_crestpay_horizon_data(seed=42) + chi2_contingency, SimpleImputer, scalers', 'Generates intact merchants_df alongside kyb_snapshot_df (9 MCAR NaNs) and loads preprocessing transformers.', 'Allows exact A/B imputation fidelity tracking against ground truth.'),
        ("merchants_df[['merchant_id', 'RiskRating', 'credit_line_util_pct', 'prev_quarter_gmv']].head(3)", 'Stage Quick-Win previews initial merchant ratings (B10, B12, B14) and utilization rates.', 'Immediate view previews stark B10 79.81% util vs B14 8.65% util before contingency tests.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/04_Solutions_Diagnostic_EDA_FeatureEng.ipynb', 4): [
        ('kyb_snapshot_df.dropna() vs. .fillna(.mean()) vs. .fillna(.median())', 'Benchmarks sample loss (991 rows) and +0.40pp Mean bias (37.145%) against Median preservation (36.750%, 1,000 rows).', 'Right skew makes Mean fill distort typical merchant utilization; always copy() before fillna().'),
        ("SimpleImputer(strategy='median', add_indicator=True).fit_transform(kyb_snapshot_df[['credit_line_util_pct']])", 'Passes mandatory 2D [[]] slice, learns 36.75% median, and appends a 0/1 missingness flag column (9 flags, 0 NaNs left).', 'Preserves bureau outage telemetry in case missingness signals thin-file risk.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/04_Solutions_Diagnostic_EDA_FeatureEng.ipynb', 7): [
        ("tukey_fence = q3 + 1.5*(q3-q1) vs. ((seller_tier == 'Horizon Enterprise') & (g > tukey_fence)).sum()", 'Quantifies global Tukey damage ($18,286.85 fence falsely flags 205 rows including 132 of 148 Enterprise VIPs!).', 'Demonstrates why pooled IQR fences destroy luxury/enterprise tiers in multi-tier data.'),
        ("eda_df['prev_gmv_clean'] = g.clip(upper=p99) + 2-panel horizontal boxplot", 'Caps only top-1% flashes at $23,020.98 into a fresh _clean column while keeping all 1,000 rows and raw column lineage intact.', 'Visual mod4_crestpay_winsorize.png shows compressed red box expanding clearly in teal with Enterprise intact.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/04_Solutions_Diagnostic_EDA_FeatureEng.ipynb', 10): [
        ("pd.crosstab(RiskRating, LoanStatus, normalize='index') * 100", 'Computes row-normalized survival rates from 19.05% (B10, n=42) to 93.83% (B14, n=308).', 'Fairly compares small thin-file cohorts against dominant ratings.'),
        ('chi2_contingency(ct_counts) & np.sqrt(chi2 / (N * (min(ct_counts.shape) - 1)))', 'Tests statistical independence strictly on raw counts (chi2=162.42, p=4.43e-34) with Cramer V=0.403.', 'Uneven rate steps (+33.5pp, +10.4pp, +6.8pp, +24.1pp) prove One-Hot Encoding beats integer mapping 0..4.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/05_Solutions_GMV_Forecasting_Regression.ipynb', 2): [
        (".clip(upper=quantile(0.99)) + train_test_split(reg_df, test_size=0.20, random_state=42)", 'Winsorizes Q1 flash anomalies to $23,020.98 and locks identical 800-train / 200-test partitions.', 'Ensures fair head-to-head benchmarking across all regression estimators.'),
        ("train_df[['merchant_id', 'seller_tier', 'prev_gmv_clean', 'next_quarter_gmv']].head(3)", 'Stage Quick-Win displays top 3 training merchants alongside min(next_quarter_gmv)=$3,247.73 confirmation.', 'Strictly positive >$3,247 domain protects MAPE percentage metrics against zero division.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/05_Solutions_GMV_Forecasting_Regression.ipynb', 4): [
        ("reg_metrics() -> r2_score, MAE, np.sqrt(mean_squared_error), MAPE*100, max_error", 'Evaluates 5 complementary dollar and percentage diagnostics without using deprecated squared=False.', 'MaxError ($2,267 -> $1,896) exposes worst-account tails hidden inside average RMSE.'),
        ("LinearRegression().fit(train_df[['prev_gmv_clean']], ...) vs. train_df[base_feats]", 'Uses mandatory 2D [[]] DataFrame for single-feature SLR (R2=0.9853, RMSE=$740.48) vs 6-feature MLR (R2=0.9877, RMSE=$678.35).', 'Omitting double brackets on 1 feature crashes Scikit-Learn .fit() with 1D ValueError.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/05_Solutions_GMV_Forecasting_Regression.ipynb', 10): [
        ("alphas = np.logspace(-2, 3, 40) inside Pipeline([('sc', StandardScaler()), ('m', ...)])", 'Standardizes 9 collinear features inside each 5-fold CV split across 40 log penalties [0.01..1000].', 'Keeps $50K credit limits and 40-yr ages on fair z-score footing with zero holdout leakage.'),
        ("LassoCV(..., cv=5, max_iter=10000) vs ElasticNetCV(l1_ratio=[0.2, 0.5, 0.9])", 'Tunes L1/L2 shrinkage (Lasso wins RMSE=$677.10, alpha=6.61) using high iteration budget for collinear stability.', 'Extracts .named_steps[\'m\'].coef_ proving OLS (-$2,879.50) flips negative while Lasso zeroes avg_monthly_gmv (0.00).'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/05_Solutions_GMV_Forecasting_Regression.ipynb', 13): [
        ("axes[0].scatter(y_te_f, best_pred) & axes[1].scatter(best_pred, y_te_f - best_pred) + axhline(0.0)", 'Diagnoses 45-degree fit and homoscedastic residual scatter against PREDICTED y_hat (mod5_crestpay_residuals.png).', 'Plotting residuals against Actual y induces artificial positive slope; predicted y_hat stays clean +/-$1.5K.'),
        ('(y_te_f.sum() * 0.021) vs. (best_pred.sum() * 0.021)', 'Aggregates individual merchant forecasts into CFO 2.10% take-rate pool revenue ($49,112.81 vs $49,317.55).', 'Error cancellation shrinks 6.10% per-seller MAPE down to just +0.417% ($204.74) portfolio precision.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb', 2): [
        ("pd.get_dummies(..., columns=['seller_tier', 'RiskRating'], drop_first=True, dtype=int)", 'Transforms 8 numeric + 2 categorical attributes into clean (1000, 15) 0/1 integer model matrix.', 'drop_first=True avoids Dummy Variable Trap; dtype=int prevents boolean columns.'),
        ("train_test_split(X, y, test_size=0.25, random_state=42, stratify=y) + head(3)", 'Creates identical 750/250 partitions preserving 70.90% Healthy prevalence and previews X_train top rows.', 'Stage Quick-Win confirms scaled revenue, limits, and util distributions cleanly upfront.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb', 4): [
        ("Pipeline([('sc', StandardScaler()), ('clf', LogisticRegression(max_iter=1000, random_state=42))])", 'Fits standardized SR 11-7 scorecard; .predict_proba(X_test)[:, 1] outputs continuous P(Healthy) scores.', 'Achieves Acc=0.8560, Prec=0.8770, Recall=0.9266, ROC-AUC=0.8761.'),
        ("confusion_matrix(y_test, y_pred_lr).ravel() & np.exp(named_steps['clf'].coef_[0])", 'Unpacks TN=50, FP=23 ($8K losses), FN=13, TP=164 and exponentiates log-odds into Odds Ratios.', 'Shows RiskRating_B14 (OR=2.2021) more than doubling survival odds while utilization (0.5330) nearly halves them.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb', 7): [
        ("GridSearchCV(DecisionTreeClassifier(random_state=42), param_grid=..., scoring='roc_auc', cv=5)", 'Sweeps 18 depth/leaf pairs choosing {criterion: gini, max_depth: 4, min_samples_leaf: 25}, cutting leaves 122 -> 13.', 'Rescues Test Acc from overfit 70.40% (1.000 Train!) up to 83.20% (AUC 0.8407).'),
        ("RandomForestClassifier(n_estimators=200, max_depth=8, min_samples_leaf=8, n_jobs=-1)", 'Trains 200 bagged trees achieving top CrestPay holdout discrimination (Acc 86.4%, Bad_Recall 72.6%, AUC 0.8823, FP=20).', 'Unlike Apex cards (LogReg led), CrestPay SMB tier nonlinearities give RF a +0.0062 AUC lead.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb', 10): [
        ("roc_curve(y_test, mdl.predict_proba(X_test)[:, 1]) loop", 'Plots continuous ranking curves across all 4 classifiers on axes[0] over random diagonal.', 'RF (0.882) and LogReg (0.876) cleanly hug top-left boundary.'),
        ("sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Blues') & .sort_values(ascending=True).tail(8)", 'Renders exact integer counts (TN=53, FP=20, FN=14, TP=163) and sorts top 8 Gini drivers cleanly upward.', 'Visual mod6_crestpay_dashboard.png shows credit_line_util_pct (~0.28) far ahead of missed_settlements_12m (~0.13).'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb', 13): [
        ("COST_FP=8000, COST_FN=240; (probs >= t).astype(int) over [0.50..0.80]", 'Sweeps decision gates dynamically without model refits to evaluate asymmetric 33.3x dollar exposure.', 'Raising gate 0.50 -> 0.80 halves missed defaults cleanly.'),
        ('Expected_Loss_USD = fp_t * 8000 + fn_t * 240', 'Quantifies P&L impact across both LogReg ($187,120 -> $101,680, -$85,440 / -45.7%) and RF ($163,360 -> $78,160, FP=8).', 'Proves accepting FN=$240 margin loss avoids catastrophic FP=$8,000 defaults.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb', 2): [
        ("StandardScaler().fit_transform(merchants_df[cluster_features]) -> shape (1000, 4)", 'Centers and scales 4 operational dimensions while keeping LoanStatus, GMV target, and true_segment hidden.', 'Prevents $4K-$75K working-cap limits from crushing percentage features in Euclidean distances.'),
        ("pd.DataFrame(X_scaled, columns=cluster_features).head(3).round(2).to_string(index=False)", 'Stage Quick-Win previews top 3 z-scored merchants immediately after scaling.', 'Verifies mean~0 / std=1 standardized geometry before sweeping K=2..8.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb', 4): [
        ("KMeans(n_clusters=k, n_init=25, random_state=42).fit_predict(X_scaled) for k in range(2, 9)", 'Launches 25 centroid initializations per k across 2..8 using zero target y inputs.', 'Identifies unmistakable Elbow corner at k=4 (WCSS drops 1356.1 -> 571.9 -> 163.5).'),
        ('silhouette_score(X_scaled, lbls) + 1x2 axvline(4) visual', 'Evaluates geometric cohesion-separation in standardized space, peaking sharply at K=4 (0.7635).', 'Visual mod7_crestpay_k_select.png confirms unanimous convergence at K=4 unlike Apex\'s K=2 vs K=4 trade-off.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb', 7): [
        ("AgglomerativeClustering(n_clusters=4, linkage='ward') & adjusted_rand_score(km4, agg4)", 'Validates cluster consensus (ARI=1.0000!) between centroid partitioning and hierarchical Ward merges.', 'ARI measures pair co-membership accurately even when cluster integers permute across runs.'),
        ("PCA(n_components=2, random_state=42) & dendrogram(linkage(..., method='ward'), truncate_mode='lastp', p=16)", 'Visualizes 95.58% 2D PCA variance (after clustering in 4D!) alongside top-16 hierarchical merges.', 'Visual mod7_crestpay_pca_dendro.png renders 4 isolated clusters matching 4 clear Ward trunks above y=10..25.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb', 10): [
        ("prof_df.groupby('cluster').agg(...) on unscaled merchants_df", 'Aggregates commercial averages in real revenue $K, limits, util %, intl %, and inverts Default_Rate_Pct.', 'Avoids reporting abstract z-scores to Marketing leadership.'),
        ("label_cluster(row) dynamic mapper + adjusted_rand_score(true_segment, km4)", 'Assigns persona names from behavioral rules (>35% intl, >60% util) and audits hidden recovery post-hoc (ARI=1.0000).', 'Prevents 72.87% defaulting cluster from receiving credit promo blasts even if KMeans IDs permute.'),
    ],
    ('09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb', 13): [
        ("np.quantile(expected, np.linspace(0, 1, bins + 1)) with edges[0], edges[-1] = -np.inf, np.inf", 'Locks training baseline deciles and widens extreme tails infinitely to catch macro stress excursions.', 'Prevents out-of-range future merchant utilization records from being dropped silently.'),
        ("np.clip(e_cnt / len(expected), 1e-4, 1.0) & sum((a - e) * np.log(a / e))", 'Stabilizes empty histogram deciles against log(0) / ZeroDivisionError and gates GREEN/AMBER/RED thresholds.', 'Catches Month 1 (0.0273 GREEN) -> Month 6 (+18pp shift = 2.3170 RED RETRAIN!) immediately.'),
    ],
}


def apply_upgrades():
    # --- 1. notes_mod1_2.py ---
    m12 = notes_mod1_2.NOTES_MOD1_2
    # Shift 01_Intro
    remap_notebook_entries(
        m12['01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb'],
        code_map={3: 3, 5: 5, 7: 7, 8: 9, 10: 11, 12: 13, 14: 15},
        plot_stem='01_Intro_NovaPay_Apex_Blueprint',
        ref_map={8: 9, 10: 11, 12: 13, 14: 15},
    )
    # Replace 00_PreRead_Mod2 with 11-step progression
    m12['02_Mod2_Python_NumPy_Pandas_Viz/00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb'] = PREREAD_MOD2_11
    # Shift 02_Python
    remap_notebook_entries(
        m12['02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb'],
        code_map={2: 2, 4: 4, 6: 6, 7: 8, 9: 10, 10: 12, 11: 14, 13: 16, 14: 18, 15: 20, 17: 22},
        plot_stem='02_Python_NumPy_Pandas_Viz',
        ref_map={7: 8, 9: 10, 10: 12, 11: 14, 13: 16, 14: 18, 15: 20, 17: 22},
    )
    m12['02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb'][0]['output_interp'] = (
        'Prints installed versions of NumPy, Pandas, Matplotlib, Seaborn, and Scikit-Learn, loads all 4 canonical seed=42 tables, and previews top 3 cardholders.'
    )

    # --- 2. notes_mod3_4.py ---
    m34 = notes_mod3_4.NOTES_MOD3_4
    remap_notebook_entries(
        m34['03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb'],
        code_map={2: 2, 4: 4, 6: 6, 7: 8, 9: 10, 10: 12, 12: 14, 13: 16, 15: 18},
        plot_stem='03_Descriptive_Stats_Portfolio',
        ref_map={7: 8, 9: 10, 10: 12, 12: 14, 13: 16, 15: 18},
    )
    m34['03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb'][0]['output_interp'] = (
        'Prints cardholders_df (1,000 x 16), transactions_df (6,000 x 7), SciPy Version 1.18.1, and top-3 Stage Quick-Win preview rows.'
    )
    m34['04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb'][0]['output_interp'] = (
        'Confirms cardholders_df (1,000 x 16), bureau_snapshot_df (1,000 x 6, Missing: 9), and previews the first 3 NaN utilization rows (169, 196, 202).'
    )
    m34['04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb'][4]['output_interp'] = (
        'Verifies shape (1000, 17), X_train (800, 17) / X_test (200, 17) split preview, StandardScaler Train stats (mean=0.000, std=1.001), and MinMaxScaler bounds (0.0 to 1.0).'
    )

    # --- 3. notes_mod5_7.py ---
    m57 = notes_mod5_7.NOTES_MOD5_7
    m57['05_Mod5_Spend_Forecasting_Regression/00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb'][0]['output_interp'] = (
        'Confirms cardholders_df (1,000 x 16) is initialized alongside a 3-row quick-win preview of prev_quarter_spend, avg_monthly_spend, and next_quarter_spend.'
    )
    remap_notebook_entries(
        m57['05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb'],
        code_map={1: 1, 3: 3, 5: 5, 7: 7, 8: 9, 9: 11},
        plot_stem='05_Spend_Forecasting_Regression',
        ref_map={8: 9, 9: 11},
    )
    m57['05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb'][0]['output_interp'] = (
        'Confirms next_quarter_spend ranges $570.39–$15,954.48 (Mean $5,121.74) and previews top 3 Winsorized regression rows.'
    )
    m57['05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb'][1]['output_interp'] = (
        'Verifies Train (800, 16) / Test (200, 16) split preview and prints Simple LR (R2=0.7643, RMSE=$1,578.21) vs Multiple LR (R2=0.9380, RMSE=$809.16).'
    )
    m57['06_Mod6_Default_Risk_Classification/00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb'][0]['output_interp'] = (
        'Confirms cardholders_df (1,000 x 16) initialized alongside a 3-row quick-win preview of utilization, CreditHistory, and binary GoodBad.'
    )
    remap_notebook_entries(
        m57['06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb'],
        code_map={1: 1, 3: 3, 5: 5, 6: 7, 7: 9},
        plot_stem='06_Default_Risk_Classification',
        ref_map={6: 7, 7: 9},
    )
    m57['06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb'][0]['output_interp'] = (
        'Confirms X=(1000, 15), Train=750, Test=250 (69.2% Good), and displays first 3 stratified X_train rows.'
    )
    m57['07_Mod7_Cardholder_Segmentation/00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb'][0]['output_interp'] = (
        'Confirms cardholders_df (1,000 x 16) is loaded with top-3 behavioral feature rows previewed.'
    )
    m57['07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb'][0]['output_interp'] = (
        'Verifies 5-feature unlabeled X_scaled (1000, 5) mean=0/std=1 alongside top-3 standardized rows.'
    )

    # --- 4. Apply statement upgrades across all matching keys ---
    all_mods = [m12, m34, m57, notes_crestpay_practice.NOTES_CRESTPAY_PRACTICE, notes_crestpay_solutions.NOTES_CRESTPAY_SOLUTIONS]
    for mod in all_mods:
        for rel, entries in mod.items():
            for e in entries:
                key = (rel, e['code_idx'])
                if key in EXTRA_STATEMENTS:
                    e['statements'] = EXTRA_STATEMENTS[key]

    # --- 5. Update quick-win notes on CrestPay Solutions setups ---
    for rel, entries in notes_crestpay_solutions.NOTES_CRESTPAY_SOLUTIONS.items():
        if 'output_interp' in entries[0] and 'Stage Quick-Win' not in entries[0]['output_interp']:
            entries[0]['output_interp'] += ' Also prints Stage Quick-Win 3-row schema preview.'

    # --- 6. Validate EVERYTHING cleanly before writing files ---
    merged = {}
    for mod in all_mods:
        merged.update(mod)

    assert len(merged) == 28, f"Expected 28 notebooks, got {len(merged)}"
    plots_on_disk = set(os.listdir(PLOTS_DIR))

    errors = []
    total_cells = 0
    plot_cells = 0
    for rel, entries in merged.items():
        nb = nbformat.read(os.path.join(REPO, rel), as_version=4)
        actual_codes = [i for i, c in enumerate(nb.cells) if c.cell_type == 'code']
        note_codes = [e['code_idx'] for e in entries]
        if actual_codes != note_codes:
            errors.append(f"Index mismatch {rel}: actual={actual_codes} != notes={note_codes}")
        for k, e in enumerate(entries):
            total_cells += 1
            if e['target_md_idx'] != e['code_idx'] - 1:
                errors.append(f"Non-adjacent {rel} C{e['code_idx']}: md={e['target_md_idx']}")
            if len(e['statements']) < 2:
                errors.append(f"Thin statements {rel} C{e['code_idx']}: len={len(e['statements'])}")
            for row in e['statements']:
                if not (isinstance(row, tuple) and len(row) == 3 and all(isinstance(x, str) and x.strip() for x in row)):
                    errors.append(f"Bad statement row in {rel} C{e['code_idx']}: {row}")
            if e['spoken'].count('\n\n') != 3:
                errors.append(f"Paragraph count != 4 in {rel} C{e['code_idx']}: paras={e['spoken'].count(chr(10)+chr(10))+1}")
            cues = csl.UNIFIED_CUE.findall(e['spoken'])
            if cues:
                errors.append(f"Cue hits in {rel} C{e['code_idx']}: {cues}")
            has_img = any('image/png' in (o.get('data') or {}) for o in nb.cells[e['code_idx']].get('outputs', []))
            if has_img:
                plot_cells += 1
                if not e.get('diagram_interp'):
                    errors.append(f"Missing diagram_interp in {rel} C{e['code_idx']}")
                if not e.get('plot_file') or e['plot_file'] not in plots_on_disk:
                    errors.append(f"Missing plot_file on disk for {rel} C{e['code_idx']}: {e.get('plot_file')}")
            # Verify any Cell X reference in spoken exists as a code cell in that notebook
            for m in re.finditer(r'\bCell (\d+)\b', e['spoken']):
                cnum = int(m.group(1))
                if cnum not in actual_codes:
                    errors.append(f"Dead ref Cell {cnum} in {rel} C{e['code_idx']} (actual={actual_codes})")

    if errors:
        print("VALIDATION FAILED:")
        for err in errors:
            print(" -", err)
        sys.exit(1)

    # --- 7. Persist nicely formatted Python files ---
    files_spec = [
        ("notes_mod1_2.py", "Detailed Instructor Speaker Notes for Modules 1 & 2 (Pre-Read + Main Live Labs).", "NOTES_MOD1_2", notes_mod1_2.NOTES_MOD1_2),
        ("notes_mod3_4.py", "Detailed Instructor Speaker Notes for Modules 3 & 4 (Pre-Read + Main Live Labs).", "NOTES_MOD3_4", notes_mod3_4.NOTES_MOD3_4),
        ("notes_mod5_7.py", "Detailed Instructor Speaker Notes for Modules 5, 6 & 7 (Pre-Read + Main Live Labs).", "NOTES_MOD5_7", notes_mod5_7.NOTES_MOD5_7),
        ("notes_crestpay_practice.py", "Read-Aloud Coaching Scripts for CrestPay 01-07 Practice Notebooks.", "NOTES_CRESTPAY_PRACTICE", notes_crestpay_practice.NOTES_CRESTPAY_PRACTICE),
        ("notes_crestpay_solutions.py", "Read-Aloud Speaker Notes for CrestPay 01-07 Solutions Notebooks.", "NOTES_CRESTPAY_SOLUTIONS", notes_crestpay_solutions.NOTES_CRESTPAY_SOLUTIONS),
    ]
    for fname, doc, varname, data in files_spec:
        out_path = os.path.join(LIB_DIR, fname)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(f'"""{doc}"""\n\n{varname} = ')
            f.write(pprint.pformat(data, width=120, sort_dicts=False))
            f.write("\n")
        print(f"Wrote {out_path} ({len(data)} notebooks)")

    print(f"SUCCESS: Validated {len(merged)} notebooks, {total_cells} 1-to-1 cells, {plot_cells} chart cells, 0 cues, 0 errors!")


if __name__ == "__main__":
    apply_upgrades()
