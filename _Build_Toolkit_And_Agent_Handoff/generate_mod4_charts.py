import os
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.ticker import StrMethodFormatter
import seaborn as sns
from scipy.stats import chi2_contingency
from sklearn.preprocessing import StandardScaler, MinMaxScaler

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.9

NAVY = "#1A1F71"
NAVY_DARK = "#111552"
GOLD = "#F7B600"
TEAL = "#008080"
RED = "#C0392B"
SLATE = "#475569"

OUT_DIR = "/home/antigravity/work/charts_mod4"
os.makedirs(OUT_DIR, exist_ok=True)

with open("/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb") as f:
    nb1 = json.load(f)
ns = {}
for c in nb1["cells"]:
    src = "".join(c["source"])
    if c["cell_type"] == "code" and "def load_novapay_apex_data" in src:
        exec(src, ns); break
df, bureau_df, txns_df, monthly_df = ns["load_novapay_apex_data"](seed=42)

df_prep = df.copy()
med_util = bureau_df["credit_utilization_pct"].median()
df_prep["util_imp"] = bureau_df["credit_utilization_pct"].fillna(med_util)
p99 = float(np.percentile(df_prep["prev_quarter_spend"], 99))
df_prep["spend_capped"] = df_prep["prev_quarter_spend"].clip(upper=p99)
df_prep["spend_outlier_flag"] = (df_prep["prev_quarter_spend"] > p99).astype(int)
df_prep["utilization_income_stress"] = df_prep["util_imp"] / df_prep["annual_income_k"]
df_prep["spend_to_limit_ratio"] = df_prep["spend_capped"] / df_prep["credit_limit"]


def chart_iqr_vs_p99_damage():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)

    tiers = ["NovaPay Classic", "NovaPay Platinum", "NovaPay Signature", "NovaPay Infinite"]
    sp = df["prev_quarter_spend"]
    iqr_fence = sp.quantile(0.75) + 1.5 * (sp.quantile(0.75) - sp.quantile(0.25))  # $7,763.49
    iqr_pcts = []
    p99_pcts = []
    iqr_cnts = []
    p99_cnts = []
    totals = []
    for t in tiers:
        sub = df[df["card_tier"] == t]["prev_quarter_spend"]
        totals.append(len(sub))
        ic = int((sub > iqr_fence).sum())
        pc = int((sub > p99).sum())
        iqr_cnts.append(ic); p99_cnts.append(pc)
        iqr_pcts.append(ic / len(sub) * 100.0)
        p99_pcts.append(pc / len(sub) * 100.0)

    x = np.arange(4)
    w = 0.36
    ax1.bar(x - w/2, iqr_pcts, width=w, color=RED, label="Global IQR ($7,763) Collateral Hit (%)")
    ax1.bar(x + w/2, p99_pcts, width=w, color=TEAL, label="Tier-Aware P99 ($13,899) Isolated (%)")
    for idx in range(4):
        ax1.text(x[idx] - w/2, iqr_pcts[idx] + 1.8, f"{iqr_pcts[idx]:.1f}%\n({iqr_cnts[idx]})",
                 ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=RED)
        ax1.text(x[idx] + w/2, p99_pcts[idx] + 1.8, f"{p99_pcts[idx]:.1f}%\n({p99_cnts[idx]})",
                 ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=TEAL)
    ax1.set_xticks(x)
    ax1.set_xticklabels([f"{t.replace('NovaPay ','')}\n(n={n})" for t, n in zip(tiers, totals)], fontsize=9.2, fontweight="bold")
    ax1.set_ylim(0, 92)
    ax1.set_ylabel("Share of Tier Flagged / Clipped (%)", fontsize=9.5, color=SLATE)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.legend(loc="upper left", fontsize=8.3)
    ax1.set_title("Global IQR Destroys 73.8% of Infinite VIPs (118/160)!", fontsize=11.2, fontweight="bold", color=RED)

    # Right: Before vs After P99 Winsorization Max Spend & Skewness
    metrics = ["Max Spend\n($30.3K → $13.9K)", "Spend Range\n($30.3K → $13.8K)", "Skewness (x1000)\n(2.515 → 1.07)"]
    before = [sp.max(), sp.max() - sp.min(), sp.skew() * 1000]
    after = [df_prep["spend_capped"].max(), df_prep["spend_capped"].max() - df_prep["spend_capped"].min(), df_prep["spend_capped"].skew() * 1000]
    y2 = np.arange(2)[::-1]
    b_raw = [sp.max(), sp.max() - sp.min()]
    b_cap = [df_prep["spend_capped"].max(), df_prep["spend_capped"].max() - df_prep["spend_capped"].min()]
    ax2.barh(y2 + 0.18, b_raw, height=0.33, color=RED, label="Raw Spend (10 Anomalies)")
    ax2.barh(y2 - 0.18, b_cap, height=0.33, color=TEAL, label="P99 Capped + Flag ($13,899)")
    for yi, r_v, c_v in zip(y2, b_raw, b_cap):
        ax2.text(r_v + 400, yi + 0.18, f"${r_v:,.0f}", va="center", ha="left", fontsize=9, fontweight="bold", color=RED, parse_math=False)
        ax2.text(c_v + 400, yi - 0.18, f"${c_v:,.0f}", va="center", ha="left", fontsize=9, fontweight="bold", color=TEAL, parse_math=False)
    ax2.set_yticks(y2)
    ax2.set_yticklabels(["Portfolio Max Spend", "Portfolio Spend Range"], fontsize=9.5, fontweight="bold")
    ax2.set_xlim(0, 36500)
    from matplotlib.ticker import FuncFormatter
    ax2.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"${x/1e3:.0f}K"))
    ax2.grid(axis="x", linestyle="--", alpha=0.4)
    ax2.legend(loc="lower right", fontsize=8.4)
    ax2.set_title("P99 Winsorization Slashes Tail Volatility -54%", fontsize=11.2, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod4_iqr_vs_p99_damage.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_late_pay_cliff():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)

    buckets = df["late_payments_12m"].clip(upper=2)
    lbls = ["0 Late Payments\n(n=712)", "1 Late Payment\n(n=180)", "2+ Late Payments\n(n=108)"]
    def_rates = [(1 - df.loc[buckets == k, "GoodBad"].mean()) * 100.0 for k in [0, 1, 2]]
    cols = [TEAL, GOLD, RED]
    bars = ax1.bar([0, 1, 2], def_rates, color=cols, width=0.52, edgecolor=NAVY_DARK, lw=0.8)
    for i, v in enumerate(def_rates):
        ax1.text(i, v + 2.2, f"{v:.2f}% Default", ha="center", va="bottom",
                 fontsize=10.2, fontweight="bold", color=RED if i == 2 else NAVY_DARK)
    ax1.annotate("4.17x Risk Surge!\n(19.10% → 79.63%)", xy=(2, def_rates[2]), xytext=(0.45, 75),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.8),
                 bbox=dict(boxstyle="round,pad=0.3", fc="#FEF2F2", ec=RED, lw=1.2),
                 fontsize=9.5, fontweight="bold", color=RED)
    ax1.set_xticks([0, 1, 2])
    ax1.set_xticklabels(lbls, fontsize=9.4, fontweight="bold")
    ax1.set_ylim(0, 95)
    ax1.set_ylabel("Cohort Default Rate (% Bad)", fontsize=9.8, color=SLATE)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_title("Delinquency Nonlinearity: 4.17x Default Cliff", fontsize=11.4, fontweight="bold", color=NAVY)

    # Right: Non-monotonic CreditHistory Good Rates + Ordinal Trap warning
    ct = pd.crosstab(df["CreditHistory"], df["GoodBad"], normalize="index") * 100.0
    codes = ["A30", "A31", "A32", "A33", "A34"]
    good_pct = [ct.loc[c, 1] for c in codes]
    ns_cnt = [int((df["CreditHistory"] == c).sum()) for c in codes]
    ax2.plot(range(5), good_pct, marker="o", markersize=9, linewidth=2.6, color=NAVY)
    ax2.scatter([0], [good_pct[0]], s=140, color=RED, zorder=5)
    ax2.scatter([4], [good_pct[4]], s=140, color=TEAL, zorder=5)
    for i, (gp, nc) in enumerate(zip(good_pct, ns_cnt)):
        ax2.text(i, gp + 3.2, f"{gp:.1f}%\n(n={nc})", ha="center", va="bottom",
                 fontsize=8.8, fontweight="bold", color=TEAL if i == 4 else (RED if i == 0 else NAVY_DARK))
    ax2.axhline(69.2, color=GOLD, linestyle="--", lw=1.6, label="Portfolio Avg Good (69.2%)")
    ax2.set_xticks(range(5))
    ax2.set_xticklabels([f"{c}\n(Ord={i}?)" for i, c in enumerate(codes)], fontsize=9.0, fontweight="bold")
    ax2.set_ylim(30, 98)
    ax2.set_ylabel("Good / Healthy Account Rate (%)", fontsize=9.8, color=SLATE)
    ax2.legend(loc="lower right", fontsize=8.8)
    ax2.grid(linestyle="--", alpha=0.4)
    ax2.set_title("Non-Monotonic A34 (81.0%) Proves Ordinal 0–4 Fails!", fontsize=11.4, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod4_late_pay_and_a34.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_engineered_and_scalers():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)

    # Left: Utilization Income Stress & Spend-to-Limit separation by GoodBad
    good_st = df_prep[df_prep["GoodBad"] == 1]["utilization_income_stress"]
    bad_st = df_prep[df_prep["GoodBad"] == 0]["utilization_income_stress"]
    sns.boxplot(data=df_prep, x="GoodBad", y="utilization_income_stress",
                hue="GoodBad", palette={0: RED, 1: TEAL}, legend=False, ax=ax1, width=0.45)
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels([f"Bad (0) Med: {bad_st.median():.2f}", f"Good (1) Med: {good_st.median():.2f}"],
                        fontsize=9.3, fontweight="bold")
    ax1.set_xlabel("Standing (GoodBad)", fontsize=9.5, color=SLATE)
    ax1.set_ylabel("utilization_income_stress (Util% / Income$K)", fontsize=9.2, color=SLATE, parse_math=False)
    ax1.set_ylim(0, 3.0)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_title("Engineered Stress Ratio: High Separation Signal", fontsize=11.2, fontweight="bold", color=NAVY)

    # Right: StandardScaler vs MinMaxScaler distortion by $30K outlier on raw spend
    raw = df[["prev_quarter_spend"]].values
    sc_std = StandardScaler().fit_transform(raw).ravel()
    sc_mm = MinMaxScaler().fit_transform(raw).ravel()
    sns.kdeplot(sc_mm, color=RED, fill=True, alpha=0.30, lw=2.2, label="MinMaxScaler [0,1] (Crushed by $30K!)", ax=ax2)
    sns.kdeplot(sc_std[sc_std < 3], color=TEAL, fill=True, alpha=0.30, lw=2.2, label="StandardScaler z-score (Preserves Variance)", ax=ax2)
    ax2.set_xlabel("Scaled Feature Value Range", fontsize=9.5, color=SLATE)
    ax2.set_ylabel("Density", fontsize=9.5, color=SLATE)
    ax2.set_xlim(-1.5, 3.5)
    ax2.legend(loc="upper right", fontsize=8.3)
    ax2.grid(linestyle="--", alpha=0.4)
    ax2.set_title("StandardScaler vs. MinMaxScaler Under Outliers (EXAM Q20)", fontsize=11.2, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod4_engineered_and_scalers.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_pipeline_leakage():
    fig, ax = plt.subplots(figsize=(11.8, 4.5), dpi=220)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off")

    # Top Bad Flow (Data Leakage!)
    bad_box = patches.FancyBboxPatch((0.25, 3.35), 11.5, 2.25, boxstyle="round,pad=0.06,rounding_size=0.14",
                                     facecolor="#FEF2F2", edgecolor=RED, linewidth=2.0)
    ax.add_patch(bad_box)
    ax.text(6.0, 5.22, "DATA LEAKAGE ANTI-PATTERN  (FORBIDDEN BY SR 11-7 & EXAM Q19!)",
            ha="center", va="center", fontsize=11.0, fontweight="bold", color=RED)
    b_steps = [
        (0.55, "1. Full 1,000 Rows\n(Train + Holdout)"),
        (3.45, "2. .fit_transform()\nMedian + Scaler on ALL!"),
        (6.55, "3. Train/Test Split\n(Test stats leaked in!)"),
        (9.35, "4. Fake High AUC\nCrashes in Prod!"),
    ]
    for bx, btxt in b_steps:
        p = patches.FancyBboxPatch((bx, 3.65), 2.35, 1.15, boxstyle="round,pad=0.04,rounding_size=0.12",
                                   facecolor="#FFFFFF", edgecolor=RED, linewidth=1.3)
        ax.add_patch(p)
        ax.text(bx + 1.175, 4.22, btxt, ha="center", va="center", fontsize=8.8, fontweight="bold", color=RED)

    # Bottom Good Flow (Leak-Free Pipeline)
    good_box = patches.FancyBboxPatch((0.25, 0.35), 11.5, 2.45, boxstyle="round,pad=0.06,rounding_size=0.14",
                                      facecolor="#ECFDF5", edgecolor=TEAL, linewidth=2.0)
    ax.add_patch(good_box)
    ax.text(6.0, 2.45, "ZERO-LEAKAGE PRODUCTION STANDARD  (sklearn Pipeline + ColumnTransformer)",
            ha="center", va="center", fontsize=11.0, fontweight="bold", color=TEAL)
    g_steps = [
        (0.55, "1. Split FIRST!\nX_train (750/800)\nX_test Holdout"),
        (3.45, "2. Pipe .fit(X_train)\nMed 26.83% + Scaler\n+ OHE(drop='first')"),
        (6.55, "3. Pipe .transform()\nApply Frozen Train\nParams to X_test"),
        (9.35, "4. True Generalization\nClean Mod 5–7 Score\nSR 11-7 Audited"),
    ]
    for gx, gtxt in g_steps:
        p = patches.FancyBboxPatch((gx, 0.62), 2.35, 1.40, boxstyle="round,pad=0.04,rounding_size=0.12",
                                   facecolor=NAVY, edgecolor=TEAL, linewidth=1.3)
        ax.add_patch(p)
        ax.text(gx + 1.175, 1.32, gtxt, ha="center", va="center", fontsize=8.8, fontweight="bold", color="#FFFFFF")

    ax.set_title("Zero-Leakage Governance: Split BEFORE Fitting Imputers, Scalers, or Encoders",
                 fontsize=12.0, fontweight="bold", color=NAVY, pad=6)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod4_pipeline_leakage.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_scaling_governance_matrix():
    fig, ax = plt.subplots(figsize=(11.4, 4.4), dpi=220)
    ax.set_xlim(0, 12); ax.set_ylim(0, 6); ax.axis("off")

    left = patches.FancyBboxPatch((0.3, 0.4), 5.5, 4.9, boxstyle="round,pad=0.06,rounding_size=0.16",
                                  facecolor="#EEF2FF", edgecolor=NAVY, linewidth=2.0)
    right = patches.FancyBboxPatch((6.2, 0.4), 5.5, 4.9, boxstyle="round,pad=0.06,rounding_size=0.16",
                                   facecolor="#ECFDF5", edgecolor=TEAL, linewidth=2.0)
    ax.add_patch(left); ax.add_patch(right)

    ax.text(3.05, 4.92, "MUST SCALE  (StandardScaler)", ha="center", va="center", fontsize=11.4, fontweight="bold", color=NAVY)
    ax.text(3.05, 4.30, "Why: Penalties, Gradient Descent, or Distances\nexplode on $40K limits vs. 1.5 late pays!", ha="center", va="center", fontsize=8.4, color=RED, fontweight="bold", parse_math=False, linespacing=1.25)
    must_items = [
        "• Mod 5: RidgeCV, LassoCV (alpha=11.94), ElasticNet",
        "• Mod 6: Logistic Regression (AUC 0.8478, Odds Ratios)",
        "• Mod 7: K-Means Clustering (Euclidean distance!)",
        "• Mod 7: Agglomerative Ward & PCA 2D Projection",
    ]
    for i, it in enumerate(must_items):
        ax.text(0.55, 3.45 - i * 0.68, it, ha="left", va="center", fontsize=9.1, fontweight="bold", color=NAVY_DARK)

    ax.text(8.95, 4.92, "SCALE-INVARIANT  (Trees)", ha="center", va="center", fontsize=11.4, fontweight="bold", color=TEAL)
    ax.text(8.95, 4.30, "Why: Binary threshold splits (Util > 49.5%)\nstay invariant to any positive rescaling!", ha="center", va="center", fontsize=8.4, color=TEAL, fontweight="bold", linespacing=1.25)
    inv_items = [
        "• Mod 6: Single Decision Tree (Unpruned & Pruned d=4)",
        "• Mod 6: Random Forest (200 Trees, max_depth=6)",
        "• Advantage: Raw dollar split rules (Spend <= $3,400)",
        "  translate straight into Credit Officer policies!",
    ]
    for i, it in enumerate(inv_items):
        ax.text(6.45, 3.45 - i * 0.68, it, ha="left", va="center", fontsize=9.1, fontweight="bold", color="#0F172A")

    ax.set_title("Mandatory Scaling Governance Matrix Across Modules 5, 6 & 7",
                 fontsize=12.0, fontweight="bold", color=NAVY, pad=6)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod4_scaling_matrix.png"), dpi=220, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    chart_iqr_vs_p99_damage()
    chart_late_pay_cliff()
    chart_engineered_and_scalers()
    chart_pipeline_leakage()
    chart_scaling_governance_matrix()
    print("Generated 5 Module 4 charts in", OUT_DIR)
    print(sorted(os.listdir(OUT_DIR)))
