#!/usr/bin/env python3
"""
Step 2:
1. Idempotently insert 13 dedicated Markdown sub-header cells before the stacked code cells
   in 01_Intro, 02_Python, 03_Descriptive_Stats, 05_Spend_Forecasting, and 06_Default_Risk
   so every single code cell across all 28 notebooks has 1-to-1 adjacency (target_md_idx == code_idx - 1).
2. Idempotently add concise Quick-Win intermediate stage checkpoints (.head(3) / .shape previews)
   across Setup and key transform/split cells in NovaPay (PreRead + Main) and CrestPay Solutions
   (zero changes to RNG calls, canonical seed=42 results, or CrestPay Practice # TODO stubs).
3. Re-execute all 21 executable notebooks (14 NovaPay + 7 CrestPay Solutions) via nbclient
   into isolated scratch dir /home/antigravity/work/nb_inspect/exec_tmp, and extract all 31 plot PNGs
   to /home/antigravity/work/nb_inspect/plots/.
"""
import base64
import os
import nbformat
from nbclient import NotebookClient

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
WORK = "/home/antigravity/work"
EXEC_DIR = f"{WORK}/nb_inspect/exec_tmp"
PLOTS_DIR = f"{WORK}/nb_inspect/plots"

STAGE_TAG = "# [Stage Quick-Win]"

# 13 dedicated 1-to-1 Markdown sub-header cells matched by stable substring inside target code cell
HEADER_INSERTIONS = {
    "01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb": [
        ("# Step 3: Visualizing Historical Portfolio Trends",
         "### Step 3: Visual Proof — 24-Month Macro Trend & Tier Divergence\n\n"
         "Charts below convert our descriptive tables into an immediate executive visual: 24-month portfolio volume climbing `+34.63%` alongside the dramatic divergence between high-risk Platinum (`41.57%`) and flagship Infinite (`6.87%`)."),
    ],
    "02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb": [
        ("# PART 2B: NUMPY ARRAY RESHAPING",
         "### Part 2B: Array Reshaping (`.reshape`), In-Place `.resize()` vs. `np.resize()` & `.astype()`\n\n"
         "Now let's reshape 12 monthly figures into a 4×3 quarterly matrix (`axis=1` vs. `axis=0`), contrast non-mutating `.reshape()` against `.resize()` and cyclic `np.resize()`, and cast limits to `int64`."),
        ("# PART 3B: PANDAS SELECTION",
         "### Part 3B: Pandas Selection (`.loc` vs. `.iloc`), Masking, `.astype()` & Named `groupby().agg()`\n\n"
         "With `NaN` behavior verified, we slice explicit label/positional ranges, cast `credit_limit` cleanly, filter `>75%` utilization Platinum hotspots, and aggregate `6,000` authorizations per cardholder."),
        ("# PART 3C: COMBINING DATAFRAMES",
         "### Part 3C: Combining DataFrames (`pd.merge`, `df.join`, `pd.concat`) & The `1,000 → 996` Trap\n\n"
         "Next we compare `how='inner'` vs. `how='left'` on Apex's `1,000` master accounts against `996` transacting customers—exposing how default inner joins silently drop the `4` zero-swipe accounts."),
        ("# PART 4B: VISUALIZATION — BOXPLOT",
         "### Visual Story 2: Boxplot Outlier Detection (`1.5×IQR`) & Bifurcated Utilization KDE\n\n"
         "Now let's inspect two complementary distribution views: red extreme spend fliers above `$18,000` (led by `APEX-10642` at `$30,335.30`) paired against Good vs. Bad utilization density separation."),
        ("# PART 4C: MULTI-PANEL EXECUTIVE VISUALIZATION",
         "### Visual Story 3: Ranked Merchant Bar Chart & Channel Mix Conditional Heatmap\n\n"
         "Here we translate transaction-level telemetry (`6,000` swipes) into a ranked merchant bar chart and an annotated channel-by-tier percentage matrix (`annot=True, fmt='.1f'`)."),
    ],
    "03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb": [
        ("# VISUAL 1: CENTRAL TENDENCY",
         "### Visual Lab 1: Right-Skewed Spend Histogram (`Mean` vs. `Median`) & Tier Divergence\n\n"
         "This dual-panel chart proves visually why extreme outliers pull the arithmetic mean `$887` above the median across Apex's `$3.85M` portfolio."),
        ("# VISUAL 2: THREE-PANEL PROOF",
         "### Visual Lab 2: Left-Skewed vs. Symmetric vs. Right-Skewed Distributions\n\n"
         "Compare skewness signs and tail direction across three standardized shapes (`credit_utilization_pct` vs. symmetric synthetic vs. `prev_quarter_spend`)."),
        ("# VISUAL 3: PORTFOLIO CORRELATION HEATMAP",
         "### Visual Lab 3: Full Correlation Matrix Heatmap & Target Default Driver Tornado\n\n"
         "Distill pairwise correlation structure (`r = +0.999` collinearity) alongside sorted linear drivers of `GoodBad` (`credit_utilization_pct r = -0.559`)."),
    ],
    "05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb": [
        ("#@title Visual: Actual vs Predicted",
         "### Visual Diagnostics: Actual vs. Predicted Spend & L.I.N.E. Residual Audit\n\n"
         "Inspect champion `LassoCV` holdout fit (`R² = 0.9811`, `RMSE = $447`) and verify residual symmetry, linearity, and near-constant variance around `$0`."),
        ("#@title Module 5 Capstone:",
         "### Module 5 CFO Capstone: `0.07%` Portfolio Interchange Revenue Rollup\n\n"
         "Roll card-level spend predictions across all `n = 200` holdout accounts into Treasury's `1.85%` interchange budget—proving why random errors cancel to `0.07%` aggregate accuracy."),
    ],
    "06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb": [
        ("#@title Visual: ROC Curves",
         "### Visual Dashboard: 4-Model ROC Overlay, RF Confusion Matrix & Gini Risk Drivers\n\n"
         "Compare ranking power across Logistic Regression (`0.8478`), Random Forest (`0.8180`), Tuned Tree (`0.7859`), and Overfit Tree (`0.6593`) alongside top split features."),
        ("#@title Module 6 Capstone:",
         "### Module 6 CRO Capstone: Asymmetric Cost Cutoff (`0.50 → 0.80`) & Bayes Recalibration\n\n"
         "Sweep probability cutoffs under Apex's `$5,000` False Positive vs. `$150` False Negative penalty (`-53.0%` loss cut) and recalibrate scorecard log-odds for low-default prime cohorts."),
    ],
}

# Stage checkpoints matched by notebook relative path -> list of (code_substring, snippet_to_append_to_cell)
STAGE_CHECKPOINTS = {
    "01_Mod1_Foundations_And_Economics/00_PreRead_Mod1_Python_DataStructures_Foundations.ipynb": [
        ("Connected NovaPay x Apex Pre-Read Dataset Ready!",
         f"\n{STAGE_TAG}\n"
         "print('cardholders_df sample (top 3):')\n"
         "print(cardholders_df[['customer_id', 'card_tier', 'credit_limit', 'prev_quarter_spend', 'GoodBad']].head(3).to_string(index=False))"),
    ],
    "01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb": [
        ("4. monthly_portfolio_df:",
         f"\n{STAGE_TAG}\n"
         "print('\\nPreview cardholders_df (top 3):')\n"
         "print(cardholders_df[['customer_id', 'card_tier', 'credit_limit', 'prev_quarter_spend', 'GoodBad']].head(3).to_string(index=False))"),
    ],
    "02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb": [
        ("SciPy / Pandas / NumPy versions",
         f"\n{STAGE_TAG}\n"
         "print('\\ncardholders_df preview (top 3):')\n"
         "print(cardholders_df[['customer_id', 'card_tier', 'credit_limit', 'credit_utilization_pct', 'prev_quarter_spend']].head(3).to_string(index=False))"),
    ],
    "03_Mod3_Descriptive_Stats_Portfolio/00_PreRead_Mod3_Statistics_Correlation_Constructs.ipynb": [
        ("Connected NovaPay x Apex Pre-Read Dataset Ready!",
         f"\n{STAGE_TAG}\n"
         "print('Quick Numeric Sample (top 3):')\n"
         "print(cardholders_df[['customer_id', 'card_tier', 'prev_quarter_spend', 'credit_utilization_pct']].head(3).to_string(index=False))"),
    ],
    "03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb": [
        ("SciPy Version",
         f"\n{STAGE_TAG}\n"
         "print('\\ncardholders_df core distributions (top 3):')\n"
         "print(cardholders_df[['customer_id', 'card_tier', 'annual_income_k', 'prev_quarter_spend', 'credit_utilization_pct']].head(3).to_string(index=False))"),
    ],
    "04_Mod4_Diagnostic_EDA_FeatureEng/00_PreRead_Mod4_EDA_Preprocessing_Constructs.ipynb": [
        ("Connected NovaPay x Apex Pre-Read Dataset Ready!",
         f"\n{STAGE_TAG}\n"
         "print('Missing bureau snapshot rows (first 3 of 9):')\n"
         "print(bureau_snapshot_df[bureau_snapshot_df['credit_utilization_pct'].isna()][['annual_income_k', 'credit_limit', 'credit_utilization_pct']].head(3).to_string())"),
        ("X_te_s = pd.DataFrame(",
         f"\n{STAGE_TAG}\n"
         "print(f'Split & Scaled Shapes -> X_train_s: {X_tr_s.shape} | X_test_s: {X_te_s.shape}')"),
    ],
    "04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb": [
        ("bureau_snapshot_df :",
         f"\n{STAGE_TAG}\n"
         "print('Sample missing utilization records (top 3 of 9):')\n"
         "print(bureau_snapshot_df[bureau_snapshot_df['credit_utilization_pct'].isna()][['annual_income_k', 'credit_limit', 'prev_quarter_spend', 'credit_utilization_pct']].head(3).to_string())"),
        ("X_train_mm[[\"annual_income_k\"",
         f"\n{STAGE_TAG}\n"
         "print(f'\\nEncoded Feature Matrix Shape -> X_train: {X_train.shape} | X_test: {X_test.shape}')\n"
         "print('Encoded sample columns (top 3 rows):')\n"
         "print(encoded_df.iloc[:3, :6].to_string(index=False))"),
    ],
    "05_Mod5_Spend_Forecasting_Regression/00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb": [
        ("Connected NovaPay x Apex Pre-Read Dataset Ready!",
         f"\n{STAGE_TAG}\n"
         "print('Regression columns sample (top 3):')\n"
         "print(cardholders_df[['customer_id', 'prev_quarter_spend', 'avg_monthly_spend', 'next_quarter_spend']].head(3).to_string(index=False))"),
    ],
    "05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb": [
        ("Ideal for Supervised Regression",
         f"\n{STAGE_TAG}\n"
         "print('Clean Regression Frame Sample (top 3):')\n"
         "print(reg_df[['customer_id', 'card_tier', 'prev_quarter_spend_clean', 'avg_monthly_spend', 'next_quarter_spend']].head(3).to_string(index=False))"),
        ("y_test = test_df[\"next_quarter_spend\"]",
         f"\n{STAGE_TAG}\n"
         "print(f'Train/Test Split Stage -> train: {train_df.shape} | test: {test_df.shape}')\n"
         "print(train_df[['customer_id', 'prev_quarter_spend_clean', 'annual_income_k', 'next_quarter_spend']].head(3).to_string(index=False))"),
    ],
    "06_Mod6_Default_Risk_Classification/00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb": [
        ("Connected NovaPay x Apex Pre-Read Dataset Ready!",
         f"\n{STAGE_TAG}\n"
         "print('Classification targets & features sample (top 3):')\n"
         "print(cardholders_df[['customer_id', 'card_tier', 'credit_utilization_pct', 'CreditHistory', 'GoodBad']].head(3).to_string(index=False))"),
    ],
    "06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb": [
        ("Class Balance    :",
         f"\n{STAGE_TAG}\n"
         "print('Stratified X_train sample (top 3 rows, first 6 cols):')\n"
         "print(X_train.iloc[:3, :6].to_string(index=False))"),
    ],
    "07_Mod7_Cardholder_Segmentation/00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb": [
        ("Connected NovaPay x Apex Pre-Read Dataset Ready!",
         f"\n{STAGE_TAG}\n"
         "print('Unsupervised clustering behavioral sample (top 3):')\n"
         "print(cardholders_df[['customer_id', 'annual_income_k', 'credit_limit', 'credit_utilization_pct', 'cross_border_pct']].head(3).to_string(index=False))"),
    ],
    "07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb": [
        ("Standardized Features Used",
         f"\n{STAGE_TAG}\n"
         "print('Standardized X_scaled preview (first 3 rows, mean~0 / std~1 check):')\n"
         "print(pd.DataFrame(X_scaled, columns=cluster_features).head(3).round(2).to_string(index=False))"),
    ],
    "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/01_Solutions_CrestPay_Horizon_Blueprint.ipynb": [
        ("Loaded CrestPay x Horizon Commerce",
         f"\n{STAGE_TAG}\n"
         "print(merchants_df[['merchant_id', 'seller_tier', 'working_cap_limit', 'prev_quarter_gmv', 'LoanStatus']].head(3).to_string(index=False))"),
    ],
    "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/02_Solutions_Python_NumPy_Pandas_Viz.ipynb": [
        ("Loaded CrestPay x Horizon Commerce",
         f"\n{STAGE_TAG}\n"
         "print(merchants_df[['merchant_id', 'seller_tier', 'credit_line_util_pct', 'prev_quarter_gmv']].head(3).to_string(index=False))"),
    ],
    "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb": [
        ("from scipy import stats",
         f"\n{STAGE_TAG}\n"
         "print(merchants_df[['merchant_id', 'seller_tier', 'prev_quarter_gmv', 'credit_line_util_pct']].head(3).to_string(index=False))"),
    ],
    "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/04_Solutions_Diagnostic_EDA_FeatureEng.ipynb": [
        ("from sklearn.preprocessing import StandardScaler",
         f"\n{STAGE_TAG}\n"
         "print(merchants_df[['merchant_id', 'RiskRating', 'credit_line_util_pct', 'prev_quarter_gmv']].head(3).to_string(index=False))"),
    ],
    "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/05_Solutions_GMV_Forecasting_Regression.ipynb": [
        ("Regression Split Ready",
         f"\n{STAGE_TAG}\n"
         "print(train_df[['merchant_id', 'seller_tier', 'prev_gmv_clean', 'next_quarter_gmv']].head(3).to_string(index=False))"),
    ],
    "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb": [
        ("Classification Ready ->",
         f"\n{STAGE_TAG}\n"
         "print(X_train.iloc[:3, :6].to_string(index=False))"),
    ],
    "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb": [
        ("Unsupervised Matrix Ready ->",
         f"\n{STAGE_TAG}\n"
         "print(pd.DataFrame(X_scaled, columns=cluster_features).head(3).round(2).to_string(index=False))"),
    ],
}

# Handle Mod2 Main Setup line safely (let's match actual line in C02 of Mod2 Main)
def check_and_insert_headers(rel: str, nb):
    specs = HEADER_INSERTIONS.get(rel, [])
    if not specs:
        return 0
    added = 0
    for code_sig, md_body in specs:
        idx = next((i for i, c in enumerate(nb.cells) if c.cell_type == "code" and code_sig in c.source), None)
        if idx is None:
            raise RuntimeError(f"Could not find code cell '{code_sig}' in {rel}")
        header_first_line = md_body.splitlines()[0]
        if idx > 0 and nb.cells[idx - 1].cell_type == "markdown" and header_first_line in nb.cells[idx - 1].source:
            continue
        nb.cells.insert(idx, nbformat.v4.new_markdown_cell(md_body + "\n"))
        added += 1
    return added


def apply_stage_checkpoints(rel: str, nb):
    specs = STAGE_CHECKPOINTS.get(rel, [])
    if not specs:
        return 0
    updated = 0
    for sig, snippet in specs:
        for cell in nb.cells:
            if cell.cell_type != "code":
                continue
            if STAGE_TAG in cell.source:
                # Could have multiple checkpoints in same cell; check specific snippet core line
                core_line = [ln for ln in snippet.splitlines() if ln.strip() and STAGE_TAG not in ln][-1]
                if core_line in cell.source:
                    continue
            if sig == "SciPy / Pandas / NumPy versions" and ("import pandas as pd" in cell.source and "load_novapay_apex_data(seed=42)" in cell.source):
                # Mod2 main setup check
                if "cardholders_df preview (top 3)" not in cell.source:
                    cell.source = cell.source.rstrip() + "\n" + snippet.lstrip("\n") + "\n"
                    updated += 1
                break
            elif sig in cell.source:
                core_line = [ln for ln in snippet.splitlines() if ln.strip() and STAGE_TAG not in ln][-1]
                if core_line in cell.source:
                    break
                # Insert either after specific line (for mid-cell like y_test = ...) or at end of cell
                if sig == "y_test = test_df[\"next_quarter_spend\"]":
                    lines = cell.source.splitlines()
                    out_lines = []
                    for ln in lines:
                        out_lines.append(ln)
                        if sig in ln:
                            out_lines.append(snippet.strip("\n"))
                    cell.source = "\n".join(out_lines) + "\n"
                else:
                    cell.source = cell.source.rstrip() + "\n" + snippet.lstrip("\n") + "\n"
                updated += 1
                break
    return updated


def execute_and_extract_plots(rel: str, nb):
    path = f"{REPO}/{rel}"
    os.makedirs(EXEC_DIR, exist_ok=True)
    os.makedirs(PLOTS_DIR, exist_ok=True)
    client = NotebookClient(nb, timeout=240, kernel_name="python3", resources={"metadata": {"path": EXEC_DIR}})
    client.execute()
    nbformat.write(nb, path)

    # Refresh plot PNGs for build_notebook_speaker_notes.py using exact naming: <stem>__C<code_idx>_0.png
    stem = os.path.splitext(os.path.basename(rel))[0]
    # Clear old PNGs for this stem first so shifted indices never leave stale PNGs
    for fn in os.listdir(PLOTS_DIR):
        if fn.startswith(f"{stem}__C") and fn.endswith(".png"):
            os.remove(os.path.join(PLOTS_DIR, fn))

    plot_idxs = []
    for ci, c in enumerate(nb.cells):
        if c.cell_type != "code":
            continue
        p_idx = 0
        for out in c.get("outputs", []):
            data = out.get("data", {})
            if "image/png" in data:
                b64 = data["image/png"]
                if isinstance(b64, list):
                    b64 = "".join(b64)
                out_png = f"{PLOTS_DIR}/{stem}__C{ci}_{p_idx}.png"
                with open(out_png, "wb") as f:
                    f.write(base64.b64decode(b64))
                if p_idx == 0:
                    plot_idxs.append((ci, f"{stem}__C{ci}_0.png"))
                p_idx += 1
    return plot_idxs


def main():
    exec_targets = [
        "01_Mod1_Foundations_And_Economics/00_PreRead_Mod1_Python_DataStructures_Foundations.ipynb",
        "01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb",
        "02_Mod2_Python_NumPy_Pandas_Viz/00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb",
        "02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb",
        "03_Mod3_Descriptive_Stats_Portfolio/00_PreRead_Mod3_Statistics_Correlation_Constructs.ipynb",
        "03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb",
        "04_Mod4_Diagnostic_EDA_FeatureEng/00_PreRead_Mod4_EDA_Preprocessing_Constructs.ipynb",
        "04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb",
        "05_Mod5_Spend_Forecasting_Regression/00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb",
        "05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb",
        "06_Mod6_Default_Risk_Classification/00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb",
        "06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb",
        "07_Mod7_Cardholder_Segmentation/00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb",
        "07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb",
        "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/01_Solutions_CrestPay_Horizon_Blueprint.ipynb",
        "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/02_Solutions_Python_NumPy_Pandas_Viz.ipynb",
        "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb",
        "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/04_Solutions_Diagnostic_EDA_FeatureEng.ipynb",
        "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/05_Solutions_GMV_Forecasting_Regression.ipynb",
        "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb",
        "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb",
    ]
    for rel in exec_targets:
        path = f"{REPO}/{rel}"
        nb = nbformat.read(path, as_version=4)
        n_hdrs = check_and_insert_headers(rel, nb)
        n_chk = apply_stage_checkpoints(rel, nb)
        plot_idxs = execute_and_extract_plots(rel, nb)
        # Verify strict 1-to-1 adjacency (every code cell directly preceded by a markdown cell)
        bad_adj = [i for i, c in enumerate(nb.cells) if c.cell_type == "code" and (i == 0 or nb.cells[i - 1].cell_type != "markdown")]
        assert not bad_adj, f"Non-adjacent code cells in {rel}: {bad_adj}"
        print(f"OK {os.path.basename(rel):56s} | +{n_hdrs} hdrs, +{n_chk} chks | plots={plot_idxs}")


if __name__ == "__main__":
    main()
