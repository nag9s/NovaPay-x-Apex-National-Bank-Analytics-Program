import os
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import StrMethodFormatter
from scipy.stats import skew, pearsonr, spearmanr, gaussian_kde
import seaborn as sns

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.9

NAVY = "#1A1F71"
NAVY_DARK = "#111552"
GOLD = "#F7B600"
TEAL = "#008080"
RED = "#C0392B"
SLATE = "#475569"

OUT_DIR = "/home/antigravity/work/charts_mod3"
os.makedirs(OUT_DIR, exist_ok=True)

with open("/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb") as f:
    nb1 = json.load(f)
ns = {}
for c in nb1["cells"]:
    src = "".join(c["source"])
    if c["cell_type"] == "code" and "def load_novapay_apex_data" in src:
        exec(src, ns)
        break
df, bureau_df, txns_df, monthly_df = ns["load_novapay_apex_data"](seed=42)
with open("/home/antigravity/work/mod3_metrics.json") as f:
    M3 = json.load(f)

df_core = df[df["prev_quarter_spend"] < 18000].copy()


def chart_tier_mean_vs_median():
    fig, ax = plt.subplots(figsize=(9.2, 4.7), dpi=220)
    ts = M3["tier_stats"]
    tiers = [r["tier"].replace("NovaPay ", "") for r in ts]
    means = [r["mean"] for r in ts]
    meds = [r["median"] for r in ts]
    skews = [r["skew"] for r in ts]
    x = np.arange(4)
    w = 0.36
    b1 = ax.bar(x - w/2, means, width=w, color=NAVY, label="Mean Spend ($)")
    b2 = ax.bar(x + w/2, meds, width=w, color=TEAL, label="Median Spend ($)")
    for idx in range(4):
        ax.text(x[idx] - w/2, means[idx] + 180, f"${means[idx]:,.0f}", ha="center", va="bottom",
                fontsize=8.8, fontweight="bold", color=NAVY, parse_math=False)
        ax.text(x[idx] + w/2, meds[idx] + 180, f"${meds[idx]:,.0f}", ha="center", va="bottom",
                fontsize=8.8, fontweight="bold", color=TEAL, parse_math=False)
        badge_col = RED if skews[idx] > 2.0 else TEAL
        ax.text(x[idx], max(means[idx], meds[idx]) + 880, f"Skew: {skews[idx]:.2f}",
                ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=badge_col,
                bbox=dict(boxstyle="round,pad=0.22", fc="#F8FAFC", ec=badge_col, lw=1.0))

    ax.set_xticks(x)
    ax.set_xticklabels([f"{t}\n(n={r['n']})" for t, r in zip(tiers, ts)], fontsize=9.8, fontweight="bold")
    ax.set_ylabel("Quarterly Card Spend ($)", fontsize=10, color=SLATE, parse_math=False)
    ax.set_ylim(0, 10800)
    ax.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.legend(loc="upper left", fontsize=9.5)
    ax.set_title("Central Tendency Across NovaPay Tiers: Skew Pulls Classic/Signature Mean > Median",
                 fontsize=11.5, fontweight="bold", color=NAVY, pad=10, parse_math=False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod3_tier_mean_vs_median.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_range_vs_iqr_resistance():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)

    s_full = df["prev_quarter_spend"]
    s_core = df_core["prev_quarter_spend"]
    metrics = ["Range\n(Max - Min)", "Std Dev\n(ddof=1)", "Mean\nSpend", "IQR\n(Q3 - Q1)", "Median\nSpend"]
    clean_v = [s_core.max() - s_core.min(), s_core.std(ddof=1), s_core.mean(),
               s_core.quantile(0.75) - s_core.quantile(0.25), s_core.median()]
    full_v = [s_full.max() - s_full.min(), s_full.std(ddof=1), s_full.mean(),
              s_full.quantile(0.75) - s_full.quantile(0.25), s_full.median()]
    pct_diff = [(f - c) / c * 100.0 for f, c in zip(full_v, clean_v)]

    # Left: Percentage distortion bar chart
    y = np.arange(len(metrics))[::-1]
    cols = [RED, RED, GOLD, TEAL, TEAL]
    ax1.barh(y, pct_diff, color=cols, height=0.55, edgecolor=NAVY_DARK, linewidth=0.6)
    for yi, pd_v, fv, cv in zip(y, pct_diff, full_v, clean_v):
        ax1.text(pd_v + 2.5, yi, f"+{pd_v:.1f}% (${cv:,.0f} → ${fv:,.0f})",
                 va="center", ha="left", fontsize=8.8, fontweight="bold",
                 color=RED if pd_v > 50 else (NAVY_DARK if pd_v > 5 else TEAL), parse_math=False)
    ax1.set_yticks(y)
    ax1.set_yticklabels(metrics, fontsize=9.5, fontweight="bold")
    ax1.set_xlim(0, 205)
    ax1.set_xlabel("Relative Metric Distortion Caused by 10 Anomalies (%)", fontsize=9.5, color=SLATE)
    ax1.grid(axis="x", linestyle="--", alpha=0.4)
    ax1.set_title("10 Outliers Distort Range (+120.0%) vs. IQR (+3.5%)", fontsize=11.4, fontweight="bold", color=NAVY)

    # Right: Clean vs Full Dollar Comparison on Range vs IQR
    cats = ["Range (Sensitive)", "Std Dev (Sensitive)", "IQR (Resistant)"]
    c_vals = [clean_v[0], clean_v[1], clean_v[3]]
    f_vals = [full_v[0], full_v[1], full_v[3]]
    xc = np.arange(3)
    w = 0.35
    ax2.bar(xc - w/2, c_vals, width=w, color=TEAL, label="Clean Core (n=990, <$18K)")
    ax2.bar(xc + w/2, f_vals, width=w, color=RED, label="Full Portfolio (n=1,000)")
    for i in range(3):
        ax2.text(xc[i] - w/2, c_vals[i] + 550, f"${c_vals[i]:,.0f}", ha="center", va="bottom", fontsize=8.6, color=TEAL, fontweight="bold", parse_math=False)
        ax2.text(xc[i] + w/2, f_vals[i] + 550, f"${f_vals[i]:,.0f}", ha="center", va="bottom", fontsize=8.6, color=RED, fontweight="bold", parse_math=False)
    ax2.set_xticks(xc)
    ax2.set_xticklabels(cats, fontsize=9.6, fontweight="bold")
    ax2.set_ylim(0, 34500)
    ax2.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.legend(loc="upper right", fontsize=8.6)
    ax2.set_title("Dispersion Dollar Shift: Full vs. Clean Portfolio", fontsize=11.4, fontweight="bold", color=NAVY, parse_math=False)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod3_range_vs_iqr_resistance.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_three_shapes_skewness():
    from matplotlib.ticker import FuncFormatter
    fmt_k = FuncFormatter(lambda x, _: f"${x/1e3:.0f}K")
    fig, axes = plt.subplots(1, 3, figsize=(13.0, 4.4), dpi=220)
    rng = np.random.default_rng(42)

    # 1. Left-Skewed (Simulated Score / On-Time Repayment Index)
    left_data = 100 - rng.exponential(scale=12, size=1000)
    left_data = left_data[(left_data > 20) & (left_data <= 100)]
    sns.histplot(left_data, bins=22, stat="density", kde=True, color=GOLD, alpha=0.45, ax=axes[0])
    axes[0].axvline(np.mean(left_data), color=RED, linestyle="--", lw=2, label=f"Mean ({np.mean(left_data):.1f})")
    axes[0].axvline(np.median(left_data), color=NAVY, linestyle="-", lw=2, label=f"Median ({np.median(left_data):.1f})")
    axes[0].set_title(f"Negative / Left Skew ({skew(left_data):.2f})\nMean < Median", fontsize=10.8, fontweight="bold", color=NAVY)
    axes[0].legend(fontsize=8.2, loc="upper left")
    axes[0].set_xlabel("On-Time Bill Pay Rate (%)", fontsize=9, color=SLATE)
    axes[0].set_ylabel("Density", fontsize=9, color=SLATE)
    axes[0].grid(linestyle="--", alpha=0.35)

    # 2. Symmetric / Zero Skew (NovaPay Infinite Real Spend!)
    inf_sp = df[df["card_tier"] == "NovaPay Infinite"]["prev_quarter_spend"]
    sns.histplot(inf_sp, bins=16, stat="density", kde=True, color=TEAL, alpha=0.45, ax=axes[1])
    axes[1].axvline(inf_sp.mean(), color=RED, linestyle="--", lw=2, label=f"Mean (${inf_sp.mean():,.0f})")
    axes[1].axvline(inf_sp.median(), color=NAVY, linestyle="-", lw=2, label=f"Median (${inf_sp.median():,.0f})")
    axes[1].set_title(f"Near-Symmetric: Infinite (Skew +{skew(inf_sp):.2f})\nMean ~ Median", fontsize=10.8, fontweight="bold", color=TEAL, parse_math=False)
    axes[1].legend(fontsize=8.2, loc="upper right")
    axes[1].set_xlabel("NovaPay Infinite Spend ($K)", fontsize=9, color=SLATE, parse_math=False)
    axes[1].xaxis.set_major_formatter(fmt_k)
    axes[1].set_ylabel("")
    axes[1].grid(linestyle="--", alpha=0.35)

    # 3. Positive / Right Skew (Portfolio Spend!)
    sp = df["prev_quarter_spend"]
    sns.histplot(sp, bins=26, stat="density", kde=True, color=NAVY, alpha=0.40, ax=axes[2])
    axes[2].axvline(sp.mean(), color=RED, linestyle="--", lw=2, label=f"Mean (${sp.mean():,.0f})")
    axes[2].axvline(sp.median(), color=GOLD, linestyle="-", lw=2, label=f"Median (${sp.median():,.0f})")
    axes[2].set_title(f"Positive / Right Skew (+{skew(sp):.3f})\nMean > Median (EXAM Q16!)", fontsize=10.8, fontweight="bold", color=RED, parse_math=False)
    axes[2].legend(fontsize=8.2, loc="upper right")
    axes[2].set_xlabel("Portfolio Quarterly Spend ($K)", fontsize=9, color=SLATE, parse_math=False)
    axes[2].xaxis.set_major_formatter(fmt_k)
    axes[2].set_ylabel("")
    axes[2].grid(linestyle="--", alpha=0.35)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod3_three_shapes_skewness.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_pearson_vs_spearman():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.7), dpi=220)

    # Left: prev_quarter_spend vs next_quarter_spend (Raw vs Core without 10 anomalies)
    out = df[df["prev_quarter_spend"] >= 18000]
    r_raw_p, _ = pearsonr(df["prev_quarter_spend"], df["next_quarter_spend"])
    r_core_p, _ = pearsonr(df_core["prev_quarter_spend"], df_core["next_quarter_spend"])
    r_raw_s, _ = spearmanr(df["prev_quarter_spend"], df["next_quarter_spend"])
    r_core_s, _ = spearmanr(df_core["prev_quarter_spend"], df_core["next_quarter_spend"])

    ax1.scatter(df_core["prev_quarter_spend"], df_core["next_quarter_spend"], color=NAVY, alpha=0.55, s=22, label=f"Core (n=990): Pearson r={r_core_p:.2f}")
    ax1.scatter(out["prev_quarter_spend"], out["next_quarter_spend"], color=RED, s=68, marker="X", label=f"10 Anomalies drag Pearson r={r_raw_p:.2f}")
    ax1.set_title("Outliers Hijack Pearson r (Raw +0.77 vs. Core +0.97)", fontsize=11.3, fontweight="bold", color=NAVY, parse_math=False)
    ax1.set_xlabel("Trailing Quarter Spend ($)", fontsize=9.8, color=SLATE, parse_math=False)
    ax1.set_ylabel("Next Quarter Spend ($)", fontsize=9.8, color=SLATE, parse_math=False)
    ax1.xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax1.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax1.legend(loc="lower right", fontsize=8.4)
    ax1.grid(linestyle="--", alpha=0.4)

    # Right: Bar comparison Pearson vs Spearman across Full vs Clean Core
    labels = ["PrevSpend vs\nNextSpend", "PrevSpend vs\nAvgMoSpend", "Income vs\nPrevSpend"]
    inc_p_f, _ = pearsonr(df["annual_income_k"], df["prev_quarter_spend"])
    inc_p_c, _ = pearsonr(df_core["annual_income_k"], df_core["prev_quarter_spend"])
    avg_p_f, _ = pearsonr(df["prev_quarter_spend"], df["avg_monthly_spend"])
    avg_p_c, _ = pearsonr(df_core["prev_quarter_spend"], df_core["avg_monthly_spend"])
    avg_s_f, _ = spearmanr(df["prev_quarter_spend"], df["avg_monthly_spend"])
    inc_s_f, _ = spearmanr(df["annual_income_k"], df["prev_quarter_spend"])

    p_full = [r_raw_p, avg_p_f, inc_p_f]
    s_full = [r_raw_s, avg_s_f, inc_s_f]
    p_core = [r_core_p, avg_p_c, inc_p_c]

    xb = np.arange(3)
    w = 0.25
    ax2.bar(xb - w, p_full, width=w, color=RED, label="Pearson Full (Outlier Hit)")
    ax2.bar(xb, s_full, width=w, color=GOLD, label="Spearman Rank Full (Robust!)")
    ax2.bar(xb + w, p_core, width=w, color=TEAL, label="Pearson Core (Clean n=990)")
    for i in range(3):
        ax2.text(xb[i] - w, p_full[i] + 0.02, f"{p_full[i]:.2f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color=RED)
        ax2.text(xb[i], s_full[i] + 0.02, f"{s_full[i]:.2f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color=NAVY_DARK)
        ax2.text(xb[i] + w, p_core[i] + 0.02, f"{p_core[i]:.3f}" if i == 1 else f"{p_core[i]:.2f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold", color=TEAL)

    ax2.set_xticks(xb)
    ax2.set_xticklabels(labels, fontsize=8.8, fontweight="bold")
    ax2.set_ylim(0, 1.18)
    ax2.set_ylabel("Correlation Coefficient (r / rho)", fontsize=9.8, color=SLATE)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.legend(loc="upper right", fontsize=8.1)
    ax2.set_title("Spearman Resists Outliers (Core Collinearity r=+0.999)", fontsize=10.6, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod3_pearson_vs_spearman.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_util_and_collinearity():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.7), dpi=220)

    # Left: Util% by GoodBad (r = -0.5590)
    sns.boxplot(data=df, x="GoodBad", y="credit_utilization_pct",
                hue="GoodBad", palette={0: RED, 1: TEAL}, legend=False, ax=ax1, width=0.45)
    g_m = df[df["GoodBad"] == 1]["credit_utilization_pct"].mean()
    b_m = df[df["GoodBad"] == 0]["credit_utilization_pct"].mean()
    ax1.annotate(f"Bad (0) Mean: {b_m:.1f}%", xy=(0, b_m), xytext=(0.15, 86),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4),
                 bbox=dict(boxstyle="round,pad=0.2", fc="#FEF2F2", ec=RED), fontsize=8.8, fontweight="bold", color=RED)
    ax1.annotate(f"Good (1) Mean: {g_m:.1f}%", xy=(1, g_m), xytext=(0.45, 10),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4),
                 bbox=dict(boxstyle="round,pad=0.2", fc="#ECFDF5", ec=TEAL), fontsize=8.8, fontweight="bold", color=TEAL)
    ax1.set_xticks([0, 1])
    ax1.set_xticklabels(["Bad / Default (0, n=308)", "Good / Healthy (1, n=692)"], fontsize=9.4, fontweight="bold")
    ax1.set_xlabel("Cardholder Standing (GoodBad)", fontsize=9.8, color=SLATE)
    ax1.set_ylabel("Credit Utilization (%)", fontsize=9.8, color=SLATE)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_title("Top Risk Correlation: Util% vs GoodBad (r = -0.5590)", fontsize=11.3, fontweight="bold", color=NAVY)

    # Right: PrevSpend vs AvgMoSpend Core Collinearity (r = +0.999)
    out = df[df["prev_quarter_spend"] >= 18000]
    ax2.scatter(df_core["prev_quarter_spend"], df_core["avg_monthly_spend"], color=TEAL, alpha=0.55, s=22,
                label="Core (n=990): r = +0.9990 (Exact Linear Twin!)")
    ax2.scatter(out["prev_quarter_spend"], out["avg_monthly_spend"], color=RED, s=70, marker="X",
                label="10 Anomalies distort raw line")
    ax2.set_xlabel("prev_quarter_spend ($)", fontsize=9.8, color=SLATE, parse_math=False)
    ax2.set_ylabel("avg_monthly_spend ($)", fontsize=9.8, color=SLATE, parse_math=False)
    ax2.xaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax2.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax2.legend(loc="upper left", fontsize=8.3)
    ax2.grid(linestyle="--", alpha=0.4)
    ax2.set_title("Hazard #3: r = +0.999 Multicollinearity Alert (VIF = 15.19)", fontsize=11.0, fontweight="bold", color=RED)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod3_util_and_collinearity.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_cv_and_bounds():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)

    # Left: Coefficient of Variation (CV% = SD / Mean * 100) across 6 features
    d = sorted(M3["disp"], key=lambda r: r["cv_pct"])
    names = [r["feature"].replace("_", " ").title().replace("Pct", "%").replace("K", " ($K)") for r in d]
    cvs = [r["cv_pct"] for r in d]
    cols = [TEAL if v < 55 else GOLD if v < 75 else RED for v in cvs]
    yp = np.arange(len(names))
    ax1.barh(yp, cvs, color=cols, height=0.56, edgecolor=NAVY_DARK, linewidth=0.5)
    for idx, v in enumerate(cvs):
        ax1.text(v + 1.8, idx, f"{v:.1f}%", va="center", ha="left", fontsize=9.2, fontweight="bold", color=NAVY_DARK)
    ax1.set_yticks(yp)
    ax1.set_yticklabels(names, fontsize=9.0, fontweight="bold")
    ax1.set_xlim(0, 108)
    ax1.set_xlabel("Coefficient of Variation (CV = SD / Mean x 100%)", fontsize=9.4, color=SLATE)
    ax1.grid(axis="x", linestyle="--", alpha=0.4)
    ax1.set_title("Scale-Free Spread Comparison (CV%)", fontsize=11.3, fontweight="bold", color=NAVY)

    # Right: Correlation Bounds -1 to +1 spectrum (EXAM Q17)
    ax2.set_xlim(-1.15, 1.15)
    ax2.set_ylim(-0.6, 4.8)
    ax2.axhline(2.1, color=NAVY_DARK, lw=3.0, zorder=1)
    for tick in [-1.0, -0.5, 0.0, 0.5, 1.0]:
        ax2.plot([tick, tick], [1.92, 2.28], color=NAVY_DARK, lw=2.2)
        ax2.text(tick, 1.55, f"{tick:+.1f}", ha="center", va="top", fontsize=9.5, fontweight="bold", color=NAVY_DARK)

    pts = [
        (-0.559, "Util% vs\nGoodBad\n(-0.559)", RED, 3.25),
        (-0.440, "Late12m vs\nGoodBad\n(-0.440)", RED, 0.55),
        (0.036, "Age vs\nSpend\n(+0.036)", SLATE, 3.25),
        (0.890, "Income vs\nNextSpend\n(+0.89)", TEAL, 0.55),
        (0.999, "Prev vs\nAvgMo\n(+0.999)", NAVY, 3.40),
    ]
    for rv, lbl, col, yt in pts:
        ax2.scatter([rv], [2.1], s=110, color=col, zorder=5, edgecolors="white", lw=1.2)
        ax2.annotate(lbl, xy=(rv, 2.1), xytext=(rv, yt), ha="center", va="center",
                     arrowprops=dict(arrowstyle="->", color=col, lw=1.4),
                     bbox=dict(boxstyle="round,pad=0.22", fc="#F8FAFC", ec=col, lw=1.2),
                     fontsize=8.3, fontweight="bold", color=col)
    ax2.axis("off")
    ax2.set_title("Exact Correlation Bounds: -1 <= r <= +1 (EXAM Q17)", fontsize=11.3, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod3_cv_and_bounds.png"), dpi=220, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    chart_tier_mean_vs_median()
    chart_range_vs_iqr_resistance()
    chart_three_shapes_skewness()
    chart_pearson_vs_spearman()
    chart_util_and_collinearity()
    chart_cv_and_bounds()
    print("Generated 6 Module 3 charts in", OUT_DIR)
    print(sorted(os.listdir(OUT_DIR)))
