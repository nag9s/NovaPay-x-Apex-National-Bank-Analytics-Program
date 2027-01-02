#!/usr/bin/env python3
"""
Expand 02_Mod2_Python_NumPy_Pandas_Viz/00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb
into a calm, step-by-step 11-section Pandas Getting Started progression using in-memory
NovaPay x Apex National Bank & Scores datasets (zero CSV dependencies), then execute via nbclient.
"""
import os
import tempfile
import nbformat
from nbclient import NotebookClient

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
NB_PATH = f"{REPO}/02_Mod2_Python_NumPy_Pandas_Viz/00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb"


def md_cell(text: str):
    return nbformat.v4.new_markdown_cell(text.strip() + "\n")


def code_cell(code: str):
    return nbformat.v4.new_code_cell(code.strip() + "\n")


def main():
    orig_nb = nbformat.read(NB_PATH, as_version=4)
    # Extract canonical seed=42 data loader verbatim from existing Setup cell (C02)
    orig_setup_code = orig_nb.cells[2].source.strip()

    setup_with_quick_win = orig_setup_code + """

# Immediate Quick Win: Preview table shapes & top 3 rows right after loading
print(
    f"Tables -> cardholders: {cardholders_df.shape} | bureau: {bureau_snapshot_df.shape} "
    f"| transactions: {transactions_df.shape} | monthly: {monthly_portfolio_df.shape}"
)
print("\\ncardholders_df (top 3):")
print(cardholders_df[["customer_id", "card_tier", "credit_limit", "prev_quarter_spend", "GoodBad"]].head(3).to_string(index=False))
print("\\ntransactions_df (top 3):")
print(transactions_df[["txn_id", "customer_id", "txn_date", "merchant_category", "txn_amount"]].head(3).to_string(index=False))
"""

    c00 = md_cell(
        """# Module 2 Pre-Read: NumPy Arrays, Step-by-Step Pandas & Visualization Grammar
### NovaPay × Apex National Bank | Paced Foundations Companion for `02_Python_NumPy_Pandas_Viz.ipynb`

**Purpose:** Before tackling the full 4-hour engineering pipeline in `02_Python_NumPy_Pandas_Viz.ipynb`, step calmly through **every single foundational NumPy, Pandas, and Visualization building block**—modeled on the official [Pandas Getting Started](https://pandas.pydata.org/pandas-docs/stable/getting_started/index.html) flow using in-memory **NovaPay × Apex National Bank** and `Scores` datasets (**zero external CSV files needed**).

Each short step delivers an **immediate printed or visual quick win** before advancing to the next construct.

---
### 11-Step Learning Map (1 Concept per Cell)
1. **Shared Setup & Table Preview** — Verify `seed=42` tables & inspect top 3 rows immediately.
2. **Safety (`try / except`) & NumPy `ndarray` Attributes** — `.shape`, `.ndim`, `.dtype`, `.size` vs. `.size()`, plus vectorized YoY % math.
3. **NumPy Reshaping, Axis Math & Casting** — `.reshape(4, 3)`, `axis=0/1`, `.resize()` vs. `np.resize()`, and `.astype(np.int64)`.
4. **What Kind of Data Does Pandas Handle?** — `Series`, `DataFrame`, `.head()`, `.tail()`, `.info()`, `.describe()`, and `NaN` counts (`Scores` + `bureau_snapshot_df`).
5. **Selecting Subsets Step-by-Step** — Single column → column list → filter mask → `.isin()` / `.notna()` → compound `&` → `.loc` vs. `.iloc`.
6. **Creating Derived Columns Without Row Loops** — Vectorized interchange & credit-headroom columns.
7. **Text (`.str`) & Time Series (`.dt`) Accessors** — Clean tier strings and extract month/weekday timestamps.
8. **Summary Stats, Sorting & Split-Apply-Combine** — `.value_counts()`, `.sort_values()`, and `groupby(..., as_index=False).agg(...)`.
9. **Reshaping Table Layouts** — `pd.crosstab()`, `.pivot_table()`, and wide-to-long `.melt()`.
10. **Combining Multiple Tables** — `pd.merge()` (`inner` 996 trap vs. `left` 1,000 preservation), index `.join()`, and vertical `pd.concat()`.
11. **Quick Plotting (`df.plot()`) & Seaborn 4-Panel Grammar** — Line, Scatter, Boxplot, and Barplot with parameter/interpretation notes."""
    )

    c01 = md_cell(
        """## Step 1: Shared Setup & Quick Four-Table Preview (`seed=42`)

### What Happens Here?
We load the deterministic four-table **NovaPay × Apex National Bank** warehouse directly into RAM (`seed=42`) and immediately preview the first 3 rows of `cardholders_df` and `transactions_df` so we can see real account IDs, card tiers, spend amounts, and dates before touching a single formula."""
    )

    c03 = md_cell(
        """## Step 2: Defensive `try / except`, NumPy `ndarray` Attributes & Vectorized Math

### Why Inspect Attributes First?
* Every NumPy array exposes four core **attributes** (accessed **without** parentheses): `.shape`, `.ndim`, `.dtype`, and `.size`.
* **Classic Trap:** Writing `arr.size()` raises a `TypeError` because `.size` is an integer attribute, whereas `np.size(arr)` is a function. Wrapping risky calls inside `try / except TypeError` keeps pipelines safe.
* **Why Vectorize?** Subtracting or dividing aligned NumPy arrays computes all 12 months in one C-level vectorized expression—zero Python `for` loops."""
    )
    c04 = code_cell(
        """# 1D NumPy arrays for 2025 (months 0..11) and 2026 (months 12..23)
spend_2025 = monthly_portfolio_df["total_portfolio_spend"].iloc[:12].to_numpy()
spend_2026 = monthly_portfolio_df["total_portfolio_spend"].iloc[12:].to_numpy()

print("Attributes -> type:", type(spend_2025).__name__, "| shape:", spend_2025.shape,
      "| ndim:", spend_2025.ndim, "| dtype:", spend_2025.dtype, "| size:", spend_2025.size)
print("Function   -> np.size(spend_2025):", np.size(spend_2025))

try:
    _ = spend_2025.size()
except TypeError as err:
    print("Caught expected trap -> spend_2025.size() raised TypeError:", err)

# Vectorized elementwise YoY growth (%) across all 12 months without a loop
yoy_pct = np.round(((spend_2026 - spend_2025) / spend_2025) * 100.0, 2)
print("Monthly 2026 YoY growth (%):", yoy_pct)
print(f"Mean 2026 YoY monthly growth: +{yoy_pct.mean():.2f}%")"""
    )

    c05 = md_cell(
        """## Step 3: NumPy Reshaping (`.reshape`), Axis Sums (`axis=0/1`), `.resize()` & `.astype()`

### Key Rules Before Mixing Operations
* **`.reshape(rows, cols)`** returns a new view (`spend_2025.shape` stays `(12,)`). Summing along **`axis=1`** collapses across columns (returning 4 quarterly totals); **`axis=0`** sums down rows.
* **`arr.resize((r, c))`** mutates `arr` **in-place**; **`np.resize(arr, (r, c))`** creates a new array and **cycles elements** when enlarged.
* **`.astype(np.int64)`** converts element data types explicitly (e.g., floats → whole-dollar integers)."""
    )
    c06 = code_cell(
        """# Non-mutating .reshape(4, 3): 4 Quarters x 3 Months
qtr_mat = spend_2025.reshape(4, 3)
print("qtr_mat shape:", qtr_mat.shape, "| Original spend_2025.shape stays:", spend_2025.shape)
print("Quarterly totals (axis=1 across months):", np.round(qtr_mat.sum(axis=1), 2))
print("Month-in-quarter totals (axis=0 down Q1..Q4):", np.round(qtr_mat.sum(axis=0), 2))

# In-place .resize() vs. cyclic np.resize()
arr_copy = spend_2025.copy()
arr_copy.resize((2, 6))
print("In-place arr_copy.resize((2, 6)) shape:", arr_copy.shape)
print("Cyclic np.resize([10, 20, 30], (2, 3)):\\n", np.resize(np.array([10, 20, 30]), (2, 3)))

# Explicit type casting
limits_int = cardholders_df["credit_limit"].iloc[:4].to_numpy().astype(np.int64)
print("First 4 credit limits cast to int64:", limits_int, "| dtype:", limits_int.dtype)"""
    )

    c07 = md_cell(
        """## Step 4: What Kind of Data Does Pandas Handle? (`Series`, `DataFrame`, `.info()`, `.describe()` & `NaN`)

### Pandas Getting Started Intuition
* A **1D `Series`** represents a single column (`cardholders_df["prev_quarter_spend"]`); a **2D `DataFrame`** aligns labeled columns of potentially mixed types (`str`, `float64`, `int64`).
* Call **`.head()` / `.tail()`** to spot-check rows, **`.info()`** to audit column names/dtypes/non-null counts, and **`.describe()`** for quick numeric percentiles.
* Adding **`np.nan`** (*Not a Number*) into a numeric column automatically stores it as `float64`; `.isnull().sum().sum()` counts all missing cells across an entire table."""
    )
    c08 = code_cell(
        """# 1. Inspect a 1D Series vs. a custom-indexed 10-row DataFrame (with 2 intentional NaNs)
s_spend = cardholders_df["prev_quarter_spend"]
print(f"Series -> name={s_spend.name}, dtype={s_spend.dtype}, shape={s_spend.shape}")

exam_data = {
    "name": ["Anastasia", "Dima", "Katherine", "James", "Emily", "Michael", "Matthew", "Laura", "Kevin", "Jonas"],
    "score": [12.5, 9, 16.5, np.nan, 9, 20, 14.5, np.nan, 8, 19],
    "attempts": [1, 3, 2, 3, 2, 3, 1, 1, 2, 1],
    "qualify": ["yes", "no", "yes", "no", "no", "yes", "yes", "no", "no", "yes"],
}
Scores = pd.DataFrame(exam_data, index=["a", "b", "c", "d", "e", "f", "g", "h", "i", "j"])
print("\\nScores first 3 rows (.head(3)) & last 2 rows (.tail(2)):")
print(Scores.head(3))
print(Scores.tail(2))
print(f"\\nScores total NaNs: {Scores.isnull().sum().sum()} | score dtype (upcast by NaN): {Scores['score'].dtype}")

# 2. Structural & statistical overview on Apex core columns + bureau_snapshot_df NaNs
print("\\nbureau_snapshot_df.info():")
bureau_snapshot_df.info()
print("\\nbureau_snapshot_df NaNs per column:\\n", bureau_snapshot_df.isnull().sum())
print("\\nApex core numeric summary (.describe().round(2)):")
print(cardholders_df[["annual_income_k", "credit_limit", "credit_utilization_pct", "prev_quarter_spend"]].describe().round(2))"""
    )

    c09 = md_cell(
        """## Step 5: Selecting a Subset Step-by-Step (Columns, Masks, `.isin()`, `.loc` vs. `.iloc`)

### Building Selections Cleanly One Piece at a Time
1. **Column selection:** `df["col"]` returns a 1D `Series`; `df[["col1", "col2"]]` returns a 2D `DataFrame`.
2. **Row filtering:** Single boolean condition `df[cond]`, discrete membership **`.isin([...])`**, non-missing **`Series.notna()`**, or parenthesized compound masks `(cond1) & (cond2)`.
3. **Slicing boundaries:** **`.loc[row_label, col_label]`** is **label-inclusive** (`'d':'f'` includes `'f'`); **`.iloc[row_pos, col_pos]`** uses **0-based half-open Python positions** (`3:6` stops BEFORE position `6`)."""
    )
    c10 = code_cell(
        """# 1. Single column (Series) vs. column list (DataFrame)
cols_view = cardholders_df[["customer_id", "card_tier", "credit_utilization_pct", "late_payments_12m", "prev_quarter_spend"]]
print("Column subset (top 3):\\n", cols_view.head(3).to_string(index=False))

# 2. Single condition, .isin() membership & .notna() check
tier_subset = cols_view[cols_view["card_tier"].isin(["NovaPay Platinum", "NovaPay Infinite"])]
valid_bureau = bureau_snapshot_df[bureau_snapshot_df["credit_utilization_pct"].notna()]
print(f"\\n.isin([Platinum, Infinite]) rows: {len(tier_subset)} | .notna() bureau rows: {len(valid_bureau)} of {len(bureau_snapshot_df)}")

# 3. Compound boolean mask with .loc on first 20 rows
sample_20 = cols_view.head(20)
high_risk_sample = sample_20.loc[
    (sample_20["credit_utilization_pct"] > 50.0) & (sample_20["late_payments_12m"] >= 1),
    ["customer_id", "card_tier", "credit_utilization_pct", "late_payments_12m"],
]
print(f"\\nCompound mask (>50% util & >=1 late in first 20): {len(high_risk_sample)} rows\\n", high_risk_sample.to_string(index=False))

# 4. Inclusive .loc vs. half-open .iloc on Scores ('a'..'j')
print("\\n.loc['d':'f'] (includes 'f'):\\n", Scores.loc["d":"f", ["name", "score"]])
print("\\n.iloc[3:6] (stops before index 6 -> same 3 rows):\\n", Scores.iloc[3:6, [0, 1]])"""
    )

    c11 = md_cell(
        """## Step 6: Creating New Derived Columns Vectorized (Zero Row Loops!)

### Pandas Getting Started Principle: Vectorized Column Math
Like applying a single Excel column formula down an entire sheet at once, Pandas executes `df["new_col"] = df["col_a"] * 0.0185` elementwise across all rows simultaneously—never iterate row by row with `for idx in range(len(df))`."""
    )
    c12 = code_cell(
        """work_df = cardholders_df[["customer_id", "card_tier", "credit_limit", "prev_quarter_spend"]].head(6).copy()

# Elementwise arithmetic across entire columns at once (zero loops!)
work_df["est_interchange_usd"] = (work_df["prev_quarter_spend"] * 0.0185).round(2)
work_df["credit_headroom_usd"] = (work_df["credit_limit"] - work_df["prev_quarter_spend"]).round(2)
work_df["limit_usage_pct"] = ((work_df["prev_quarter_spend"] / work_df["credit_limit"]) * 100.0).round(1)

print("Enriched 6-account slice with vectorized P&L and capacity columns:")
print(work_df.to_string(index=False))"""
    )

    c13 = md_cell(
        """## Step 7: Manipulating Text (`.str`) & Time Series Dates (`.dt`)

### Two Built-In Accessors Every Analyst Needs
* **`.str`** applies vectorized string cleaning across every text value (`.str.replace()`, `.str.upper()`, `.str.contains()`).
* **`.dt`** extracts calendar parts directly from `datetime64` columns (`.dt.month`, `.dt.day_name()`, `.dt.to_period("M")`) without manual string slicing."""
    )
    c14 = code_cell(
        """# 1. Text cleaning & pattern matching with .str accessor
text_df = cardholders_df[["customer_id", "card_tier"]].head(5).copy()
text_df["tier_short"] = text_df["card_tier"].str.replace("NovaPay ", "", regex=False).str.upper()
text_df["is_high_volume_tier"] = text_df["card_tier"].str.contains("Signature|Infinite", regex=True)
print("Vectorized .str transformations:")
print(text_df.to_string(index=False))

# 2. Calendar decomposition with .dt accessor on transactions_df['txn_date']
txn_dates = transactions_df[["txn_id", "txn_date", "merchant_category", "txn_amount"]].head(5).copy()
txn_dates["txn_month"] = txn_dates["txn_date"].dt.month
txn_dates["day_name"] = txn_dates["txn_date"].dt.day_name()
txn_dates["year_month"] = txn_dates["txn_date"].dt.to_period("M").astype(str)
print("\\nVectorized .dt date extraction (first 5 Q1 swipes):")
print(txn_dates.to_string(index=False))
print("Full Q1 transaction counts by month:\\n", transactions_df["txn_date"].dt.month.value_counts().sort_index().to_dict())"""
    )

    c15 = md_cell(
        """## Step 8: Value Counts, Sorting & Split-Apply-Combine (`groupby().agg()`)

### Turning Row Ledgers Into Executive Tier Scorecards
* **`.value_counts(normalize=True)`** audits category shares cleanly.
* **`.sort_values(by=..., ascending=False)`** surfaces extreme VIPs or top outliers immediately.
* **`groupby(..., as_index=False).agg(...)`** computes flat named metrics in one SQL-equivalent table—ready for plotting or downstream joins."""
    )
    c16 = code_cell(
        """# 1. Category counts & percentages
print("Card tier portfolio mix (%):")
print(cardholders_df["card_tier"].value_counts(normalize=True).mul(100).round(1))

# 2. Sorting to spot top 3 spenders (exposes extreme anomalies immediately!)
print("\\nTop 3 accounts by trailing quarterly spend:")
print(cardholders_df[["customer_id", "card_tier", "annual_income_k", "prev_quarter_spend"]]
      .sort_values("prev_quarter_spend", ascending=False).head(3).to_string(index=False))

# 3. Clean named Split-Apply-Combine scorecard across all 1,000 cardholders
tier_summary = cardholders_df.groupby("card_tier", as_index=False).agg(
    accounts=("customer_id", "count"),
    mean_spend=("prev_quarter_spend", "mean"),
    median_spend=("prev_quarter_spend", "median"),
    avg_util_pct=("credit_utilization_pct", "mean"),
    repay_rate_pct=("GoodBad", lambda s: s.mean() * 100.0),
)
print("\\nNamed GroupBy Tier Scorecard (all 1,000 cards):")
print(tier_summary.sort_values("mean_spend").round(2).to_string(index=False))"""
    )

    c17 = md_cell(
        """## Step 9: Reshaping Table Layouts (`pd.crosstab()`, `.pivot_table()`, & `.melt()`)

### Wide Matrices vs. Tidy Long Data
* **`pd.crosstab(row_col, col_col, normalize='index')`** turns two categorical columns into row-normalized percentages (feeding our Module 2 heatmap and Module 4 $\\chi^2$ test!).
* **`df.pivot_table(...)`** builds a 2D executive summary grid with an aggregation function (`aggfunc='median'`).
* **`df.melt(...)`** unpivots wide metric columns into tidy **long format** (`variable`, `value`) required by multi-series Seaborn plots."""
    )
    c18 = code_cell(
        """# 1. pd.crosstab(): Tier vs. GoodBad repayment %, row-normalized
ct_pct = pd.crosstab(cardholders_df["card_tier"], cardholders_df["GoodBad"], normalize="index").mul(100).round(1)
ct_pct.columns = ["Default_Bad_Pct", "Healthy_Good_Pct"]
print("1. pd.crosstab() row-normalized risk mix (%):\\n", ct_pct)

# 2. .pivot_table(): Median Q1 spend by Card Tier x GoodBad status
piv = cardholders_df.pivot_table(
    index="card_tier", columns="GoodBad", values="prev_quarter_spend", aggfunc="median"
).round(2)
piv.columns = ["Bad_Median_USD", "Good_Median_USD"]
print("\\n2. .pivot_table() Median Q1 Spend ($):\\n", piv)

# 3. .melt(): Unpivot wide dollars into tidy long format on 2 sample accounts
wide_2 = cardholders_df[["customer_id", "card_tier", "prev_quarter_spend", "credit_limit"]].head(2)
long_4 = wide_2.melt(
    id_vars=["customer_id", "card_tier"],
    value_vars=["prev_quarter_spend", "credit_limit"],
    var_name="metric",
    value_name="amount_usd",
)
print("\\n3. .melt() Wide (2 rows) -> Long (4 rows):\\n", long_4.to_string(index=False))"""
    )

    c19 = md_cell(
        """## Step 10: Combining Multiple Tables (`pd.merge()`, `.join()`, `pd.concat()`) — The `1,000 → 996` Trap!

### Why Join Semantics Matter in Banking
* **`pd.merge(..., how='inner')`** keeps ONLY keys appearing in **both** DataFrames—silently erasing Apex's **4 dormant 0-swipe cards (`1,000 → 996`)**!
* **`pd.merge(..., how='left').fillna({'txn_cnt': 0})`** keeps **all 1,000 cardholders** and records dormant accounts explicitly with zero transactions.
* **`df.join()`** matches on the **DataFrame Index** instead of a regular column; **`pd.concat([a, b], axis=0)`** stacks matching monthly files vertically."""
    )
    c20 = code_cell(
        """# Mini demo + full 1,000-row verification using pre-aggregated transactions_df
txn_rollup = transactions_df.groupby("customer_id", as_index=False).agg(txn_cnt=("txn_id", "count"))
mini_cards = cardholders_df[cardholders_df["customer_id"].isin(["APEX-10001", "APEX-10002", "APEX-10168"])][
    ["customer_id", "card_tier", "credit_limit"]
]

print("Mini INNER merge (dormant APEX-10168 vanishes!):")
print(pd.merge(mini_cards, txn_rollup, on="customer_id", how="inner").to_string(index=False))

print("\\nMini LEFT merge (all 3 preserved with txn_cnt=0.0):")
print(pd.merge(mini_cards, txn_rollup, on="customer_id", how="left").fillna({"txn_cnt": 0}).to_string(index=False))

# Portfolio-wide audit
inner_full = pd.merge(cardholders_df[["customer_id"]], txn_rollup, on="customer_id", how="inner")
left_full = pd.merge(cardholders_df[["customer_id"]], txn_rollup, on="customer_id", how="left").fillna({"txn_cnt": 0})
print(f"\\nPortfolio row check -> INNER: {len(inner_full)} rows vs. LEFT: {len(left_full)} rows (4 dormant saved!)")

# Index-aligned .join() & vertical pd.concat()
joined_idx = mini_cards.set_index("customer_id").join(txn_rollup.set_index("customer_id"), how="left")
jan = transactions_df[transactions_df["txn_date"].dt.month == 1].head(2)
feb = transactions_df[transactions_df["txn_date"].dt.month == 2].head(2)
print("Index .join() shape:", joined_idx.shape, "| Vertical pd.concat(axis=0) shape:", pd.concat([jan, feb], axis=0, ignore_index=True).shape)"""
    )

    c21 = md_cell(
        """## Step 11: Quick Plotting (`df.plot()`) & `Matplotlib` / `Seaborn` 4-Panel Grammar

### Choosing & Customizing Charts Deliberately
* **Pandas quick plot (`df.plot(kind='line', ax=axes[0, 0])`)** renders fast exploratory trends directly from a DataFrame onto any Matplotlib subplot axis.
* **Seaborn primitives:** **`sns.scatterplot(..., hue='card_tier', alpha=0.75)`** prevents dot overlap; **`sns.boxplot(..., flierprops=...)`** spotlights extreme red outliers above `1.5×IQR`; **`sns.barplot(..., errorbar=None)`** compares clean category averages (using Seaborn `v0.12+` syntax).
* Always call `plt.tight_layout()` and `plt.savefig(...)` **before** `plt.show()`."""
    )
    c22 = code_cell(
        """fig, axes = plt.subplots(2, 2, figsize=(14.2, 8.2))
sample_150 = cardholders_df[cardholders_df["prev_quarter_spend"] < 16000].head(150)
tier_order = ["NovaPay Classic", "NovaPay Platinum", "NovaPay Signature", "NovaPay Infinite"]

# Top-Left: Direct Pandas .plot(kind='line') on 24-month portfolio trend
monthly_portfolio_df.plot(
    x="month", y="total_portfolio_spend", kind="line", marker="o",
    color=NOVAPAY_NAVY, linewidth=2.0, legend=False, ax=axes[0, 0]
)
axes[0, 0].set_title("Pandas .plot(): 24-Month Portfolio Spend Trend ($)")
axes[0, 0].set_xlabel("Month")
axes[0, 0].set_ylabel("Monthly Spend ($)")
axes[0, 0].tick_params(axis="x", rotation=30)

# Top-Right: Seaborn Scatter with hue + alpha
sns.scatterplot(
    data=sample_150, x="annual_income_k", y="prev_quarter_spend",
    hue="card_tier", hue_order=tier_order, alpha=0.75, ax=axes[0, 1]
)
axes[0, 1].set_title("sns.scatterplot(): Income vs. Spend (150 Core Cards)")

# Bottom-Left: Boxplot exposing extreme red anomaly fliers
sns.boxplot(
    data=cardholders_df.head(200), x="card_tier", y="prev_quarter_spend", order=tier_order,
    flierprops=dict(marker="o", markerfacecolor=ALERT_RED, markersize=5), ax=axes[1, 0]
)
axes[1, 0].set_title("sns.boxplot(): Outlier Detection (First 200 Cards)")
axes[1, 0].tick_params(axis="x", rotation=18)

# Bottom-Right: Clean Barplot without cluttered CI whiskers
sns.barplot(
    data=cardholders_df, x="card_tier", y="prev_quarter_spend", order=tier_order,
    hue="card_tier", legend=False, errorbar=None, ax=axes[1, 1]
)
axes[1, 1].set_title("sns.barplot(errorbar=None): Mean Q1 Spend by Tier")
axes[1, 1].tick_params(axis="x", rotation=18)

plt.tight_layout()
plt.savefig("preread2_viz_grammar.png", dpi=150)
plt.show()"""
    )

    c23 = md_cell(
        """---
### Pre-Read 2 Complete (11 Paced Steps)!
**Next:** Open **`02_Python_NumPy_Pandas_Viz.ipynb`** to apply every construct above across Apex National Bank's complete 4-hour engineering pipeline (`1,000 -> 996` join reconciliation, executive charts, and capstone drill)."""
    )

    new_nb = nbformat.v4.new_notebook()
    new_nb.metadata = orig_nb.metadata
    new_nb.cells = [
        c00,
        c01, code_cell(setup_with_quick_win),
        c03, c04,
        c05, c06,
        c07, c08,
        c09, c10,
        c11, c12,
        c13, c14,
        c15, c16,
        c17, c18,
        c19, c20,
        c21, c22,
        c23,
    ]

    exec_dir = "/home/antigravity/work/nb_inspect/exec_tmp"
    os.makedirs(exec_dir, exist_ok=True)
    client = NotebookClient(new_nb, timeout=180, kernel_name="python3", resources={"metadata": {"path": exec_dir}})
    client.execute()

    nbformat.write(new_nb, NB_PATH)
    print(f"Saved & executed {NB_PATH}: total cells={len(new_nb.cells)}, code cells={sum(1 for c in new_nb.cells if c.cell_type=='code')}")
    for idx, cell in enumerate(new_nb.cells):
        if cell.cell_type == "code":
            n_img = sum(1 for o in cell.outputs if "data" in o and "image/png" in o["data"])
            txt = "".join("".join(o.get("text", [])) for o in cell.outputs)
            first_out = txt.splitlines()[0][:80] if txt.splitlines() else "(figure)"
            print(f"  C{idx:02d} outs={len(cell.outputs)} imgs={n_img} | {first_out}")


if __name__ == "__main__":
    main()
