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

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.9

NAVY = "#1A1F71"
NAVY_DARK = "#111552"
GOLD = "#F7B600"
TEAL = "#008080"
RED = "#C0392B"
SLATE = "#475569"
BG_LIGHT = "#F8FAFC"

OUT_DIR = "/home/antigravity/work/charts_mod2"
os.makedirs(OUT_DIR, exist_ok=True)

with open("/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb") as f:
    nb1 = json.load(f)
ns = {}
for c in nb1["cells"]:
    src = "".join(c["source"])
    if c["cell_type"] == "code" and "def load_novapay_apex_data" in src:
        exec(src, ns)
        break
cardholders_df, bureau_df, txns_df, monthly_df = ns["load_novapay_apex_data"](seed=42)
with open("/home/antigravity/work/mod2_metrics.json") as f:
    M = json.load(f)


def chart_5lib_stack():
    fig, ax = plt.subplots(figsize=(7.6, 4.7), dpi=220)
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.2)
    ax.axis("off")

    layers = [
        (0.4, "Python 3.12 Core Language", "Variables, Dicts, Lists, Functions, List Comprehensions", "#334155", "#FFFFFF"),
        (1.5, "NumPy  (FOUNDATION ENGINE — C-Speed ndarray)", "Vectorized math, .shape / .size / .dtype, reshape() vs. resize()", TEAL, "#FFFFFF"),
        (2.6, "Pandas  (Built Directly ON TOP of NumPy)", "DataFrames, NaN audits, .loc/.iloc, groupby(), merge/join/concat", NAVY, "#FFFFFF"),
        (3.7, "Matplotlib  &  Seaborn", "OOP Figure/Axes Engine  +  Statistical Viz (Boxplot, Hist, Heatmap)", "#2B3990", "#FFFFFF"),
        (4.8, "Scikit-Learn  (Modules 5–7 Predictive ML)", "Linear/Lasso Regression, Logistic/RF Classification, K-Means Clustering", GOLD, NAVY_DARK),
    ]
    for y, title, sub, bg, fg in layers:
        rect = patches.FancyBboxPatch(
            (0.6, y), 8.8, 0.90,
            boxstyle="round,pad=0.06,rounding_size=0.14",
            facecolor=bg, edgecolor="#0F172A", linewidth=1.2
        )
        ax.add_patch(rect)
        ax.text(5.0, y + 0.57, title, ha="center", va="center", fontsize=11.5, fontweight="bold", color=fg, parse_math=False)
        ax.text(5.0, y + 0.25, sub, ha="center", va="center", fontsize=9.2, color=fg, alpha=0.95, parse_math=False)

    ax.annotate("", xy=(5.0, 2.60), xytext=(5.0, 2.40),
                arrowprops=dict(arrowstyle="->", color=GOLD, lw=2.5))
    ax.set_title("The 5-Library Python Analytics Stack at NovaPay x Apex Bank",
                 fontsize=13, fontweight="bold", color=NAVY, pad=8, parse_math=False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_5lib_stack.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_yoy_growth():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.7), dpi=220)
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    x = np.arange(12)
    w = 0.37

    b1 = ax1.bar(x - w/2, M["s25_m"], width=w, color="#64748B", label="2025 Portfolio ($M)")
    b2 = ax1.bar(x + w/2, M["s26_m"], width=w, color=NAVY, label="2026 Portfolio ($M)")
    ax1.set_xticks(x)
    ax1.set_xticklabels(months, fontsize=9)
    ax1.set_ylabel("Monthly Spend ($ Millions)", fontsize=10, color=SLATE, parse_math=False)
    ax1.set_ylim(0, 5.0)
    ax1.yaxis.set_major_formatter(StrMethodFormatter("${x:.1f}M"))
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.legend(loc="upper left", fontsize=8.8)
    ax1.set_title("Monthly Card Spend: 2025 vs. 2026 ($M)", fontsize=11.5, fontweight="bold", color=NAVY, parse_math=False)

    bars = ax2.bar(x, M["yoy_pct"], color=TEAL, alpha=0.90, edgecolor=NAVY_DARK, linewidth=0.5)
    bars[1].set_color(GOLD)
    bars[1].set_edgecolor(NAVY_DARK)
    ax2.axhline(M["yoy_mean"], color=RED, linestyle="--", linewidth=2.0,
                label=f"Mean YoY Growth: +{M['yoy_mean']:.2f}%")
    for idx, val in enumerate(M["yoy_pct"]):
        ax2.text(idx, val + 0.55, f"+{val:.1f}%", ha="center", va="bottom", fontsize=7.6,
                 fontweight="bold" if idx == 1 else "normal", color=NAVY_DARK, parse_math=False)
    ax2.set_xticks(x)
    ax2.set_xticklabels(months, fontsize=9)
    ax2.set_ylabel("Year-over-Year Growth (%)", fontsize=10, color=SLATE)
    ax2.set_ylim(0, 29)
    ax2.grid(axis="y", linestyle="--", alpha=0.4)
    ax2.legend(loc="upper right", fontsize=8.8)
    ax2.set_title("Vectorized NumPy YoY Growth (+18.48% Avg)", fontsize=11.5, fontweight="bold", color=NAVY, parse_math=False)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_yoy_growth.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_reshape_vs_resize():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.0, 4.7), dpi=220)

    # Left: 2025 Q1-Q4 sums from spend_2025.reshape(4, 3).sum(axis=1)
    q_labels = ["2025 Q1\n(Jan–Mar)", "2025 Q2\n(Apr–Jun)", "2025 Q3\n(Jul–Sep)", "2025 Q4\n(Oct–Dec)"]
    q_vals_m = [v / 1e6 for v in M["qtr25"]]
    q26_vals_m = [v / 1e6 for v in M["qtr26"]]
    xq = np.arange(4)
    w = 0.36
    b1 = ax1.bar(xq - w/2, q_vals_m, width=w, color="#64748B", label="2025 Quarterly Sum")
    b2 = ax1.bar(xq + w/2, q26_vals_m, width=w, color=NAVY, label="2026 Quarterly Sum")
    for b in b1:
        ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 0.18,
                 f"${b.get_height():.2f}M", ha="center", va="bottom", fontsize=8.3, color=SLATE, parse_math=False)
    for b in b2:
        ax1.text(b.get_x() + b.get_width()/2, b.get_height() + 0.18,
                 f"${b.get_height():.2f}M", ha="center", va="bottom", fontsize=8.3, fontweight="bold", color=NAVY, parse_math=False)
    ax1.set_xticks(xq)
    ax1.set_xticklabels(q_labels, fontsize=9)
    ax1.set_ylim(0, 14.5)
    ax1.yaxis.set_major_formatter(StrMethodFormatter("${x:.0f}M"))
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.legend(loc="upper left", fontsize=8.8)
    ax1.set_title("spend.reshape(4, 3).sum(axis=1) Quarterly Proof", fontsize=11.5, fontweight="bold", color=NAVY, parse_math=False)

    # Right: Visual comparison reshape() vs resize()
    ax2.set_xlim(0, 10)
    ax2.set_ylim(0, 6)
    ax2.axis("off")
    c1 = patches.FancyBboxPatch((0.3, 3.2), 9.4, 2.35, boxstyle="round,pad=0.06,rounding_size=0.14",
                                facecolor="#EEF2FF", edgecolor=TEAL, linewidth=1.8)
    ax2.add_patch(c1)
    ax2.text(0.6, 5.18, "arr.reshape(4, 3)  —  NON-DESTRUCTIVE (Safe Default)", fontsize=10.8, fontweight="bold", color=TEAL)
    ax2.text(0.6, 4.60, "• Returns NEW view/array; original arr.shape remains UNCHANGED (12,)", fontsize=9.4, color="#1E293B")
    ax2.text(0.6, 4.08, "• Strict element conservation: 4 x 3 MUST equal 12 (raises ValueError on mismatch)", fontsize=9.4, color="#1E293B")
    ax2.text(0.6, 3.55, "• Best for: Quarterly rollups, Scikit-Learn .reshape(-1, 1) feature vectors", fontsize=9.4, fontweight="bold", color=NAVY)

    c2 = patches.FancyBboxPatch((0.3, 0.35), 9.4, 2.45, boxstyle="round,pad=0.06,rounding_size=0.14",
                                facecolor="#FEF2F2", edgecolor=RED, linewidth=1.8)
    ax2.add_patch(c2)
    ax2.text(0.6, 2.42, "arr.resize((2, 6))  —  IN-PLACE MUTATION (Spelling: 'resize' with Z)", fontsize=10.8, fontweight="bold", color=RED)
    ax2.text(0.6, 1.84, "• Mutates arr directly in memory and returns None (overwrites original shape!)", fontsize=9.4, color="#1E293B")
    ax2.text(0.6, 1.32, "• Can shrink (truncating tail elements) or grow (zero-padding new slots)", fontsize=9.4, color="#1E293B")
    ax2.text(0.6, 0.75, "• Note: np.resize(a, shape) returns copy & repeats elements cyclically vs. 0-pad!", fontsize=9.4, fontweight="bold", color=RED)

    ax2.set_title("NumPy Exam Trap: reshape() vs. resize()", fontsize=11.5, fontweight="bold", color=NAVY)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_reshape_vs_resize.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_null_audit():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.7), dpi=220)

    # Left: Scores DataFrame visual table highlighting 2 NaNs
    ax1.set_xlim(0, 10)
    ax1.set_ylim(0, 12)
    ax1.axis("off")
    ax1.set_title("'Scores' Certification Lab (10 Rows x 4 Cols, 2 NaNs)", fontsize=11.2, fontweight="bold", color=NAVY)

    rows = [
        ("idx", "name", "score", "attempts", "qualify"),
        ("a", "Anastasia", "12.5", "1", "yes"),
        ("b", "Dima", "9.0", "3", "no"),
        ("c", "Katherine", "16.5", "2", "yes"),
        ("d", "James", "NaN", "3", "no"),
        ("e", "Emily", "9.0", "2", "no"),
        ("f", "Michael", "20.0", "3", "yes"),
        ("g", "Matthew", "14.5", "1", "yes"),
        ("h", "Laura", "NaN", "1", "no"),
        ("i", "Kevin", "8.0", "2", "no"),
        ("j", "Jonas", "19.0", "1", "yes"),
    ]
    xs = [0.4, 1.5, 4.2, 6.2, 8.1]
    ws = [1.0, 2.6, 1.9, 1.8, 1.5]
    for r_i, row in enumerate(rows):
        y = 10.6 - r_i * 0.95
        for c_i, val in enumerate(row):
            bg = NAVY if r_i == 0 else ("#FEE2E2" if val == "NaN" else ("#F1F5F9" if r_i % 2 == 1 else "#FFFFFF"))
            fg = "#FFFFFF" if r_i == 0 else (RED if val == "NaN" else "#0F172A")
            rect = patches.Rectangle((xs[c_i], y), ws[c_i], 0.88, facecolor=bg, edgecolor="#CBD5E1", linewidth=0.7)
            ax1.add_patch(rect)
            ax1.text(xs[c_i] + ws[c_i]/2, y + 0.44, val, ha="center", va="center",
                     fontsize=8.6, fontweight="bold" if (r_i == 0 or val == "NaN") else "normal", color=fg)
    ax1.text(5.0, 0.28, "Scores.isnull().sum() -> score: 2  |  Scores.isnull().sum().sum() -> 2 Total NaNs",
             ha="center", va="center", fontsize=9.0, fontweight="bold", color=RED)

    # Right: bureau_snapshot_df 1,000 x 6 missingness
    miss = bureau_df.isnull().sum()
    cols = list(miss.index)[::-1]
    vals = list(miss.values)[::-1]
    colors = [RED if v > 0 else "#CBD5E1" for v in vals]
    y_pos = np.arange(len(cols))
    ax2.barh(y_pos, vals, color=colors, height=0.55, edgecolor=NAVY_DARK, linewidth=0.4)
    for idx, v in enumerate(vals):
        lbl = f"{v} NaNs ({v/10:.1f}%)" if v > 0 else "0"
        ax2.text(v + 0.25, idx, lbl, va="center", ha="left",
                 fontsize=9.5, fontweight="bold" if v > 0 else "normal",
                 color=RED if v > 0 else SLATE)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(cols, fontsize=9.5)
    ax2.set_xlim(0, 12.8)
    ax2.set_xlabel("Missing Values Count (out of 1,000 rows)", fontsize=9.5, color=SLATE)
    ax2.grid(axis="x", linestyle="--", alpha=0.4)
    ax2.set_title("Apex bureau_snapshot_df.isnull().sum() (9 NaNs)", fontsize=11.2, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_null_audit.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_merge_join_concat():
    fig, ax = plt.subplots(figsize=(10.5, 4.4), dpi=220)
    methods = [
        "pd.concat([Jan, Feb, Mar],\naxis=0, ignore_index=True)",
        "pd.merge(cardholders, txns,\non='customer_id', how='left')",
        "cardholders.join(cust_txn,\nhow='inner')  [DANGER!]"
    ]
    counts = [6000, 1000, 996]
    colors = [TEAL, NAVY, RED]
    y_pos = np.arange(len(methods))[::-1]

    bars = ax.barh(y_pos, counts, color=colors, height=0.52, edgecolor=NAVY_DARK, linewidth=0.7)
    labels = [
        "6,000 rows (Exact Jan+Feb+Mar vertical stack — 0 rows lost)",
        "1,000 rows (Preserves all cardholders; 4 dormant accounts get NaN)",
        "996 rows (-4 dormant accounts SILENTLY DROPPED by inner join!)"
    ]
    for y, cnt, lbl in zip(y_pos, counts, labels):
        ax.text(cnt + 90, y, lbl, va="center", ha="left", fontsize=9.2,
                fontweight="bold", color=RED if cnt == 996 else NAVY_DARK)

    ax.set_yticks(y_pos)
    ax.set_yticklabels(methods, fontsize=9.6, fontweight="bold")
    ax.set_xlim(0, 10200)
    ax.set_xlabel("Resulting Row Count After Operation", fontsize=10, color=SLATE)
    ax.grid(axis="x", linestyle="--", alpha=0.4)
    ax.set_title("Combining NovaPay x Apex Tables: pd.concat() vs. pd.merge() vs. df.join()",
                 fontsize=12.2, fontweight="bold", color=NAVY, pad=10, parse_math=False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_merge_join_concat.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_line_and_scatter():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)

    # Left: Line chart interchange revenue
    dts = pd.to_datetime(monthly_df["month"])
    rev_k = monthly_df["novapay_interchange_rev"] / 1e3
    ax1.plot(dts, rev_k, marker="o", markersize=4.5, linewidth=2.3, color=NAVY, label="Monthly Interchange ($K)")
    ax1.fill_between(dts, rev_k.min() - 2, rev_k, color=NAVY, alpha=0.08)
    ax1.annotate(f"Start: ${rev_k.iloc[0]:.1f}K\n(Jan 2025)",
                 xy=(dts.iloc[0], rev_k.iloc[0]), xytext=(dts.iloc[2], rev_k.iloc[0] + 6.5),
                 arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.4),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#EEF2FF", ec=NAVY), fontsize=8.5, fontweight="bold")
    ax1.annotate(f"Peak: ${rev_k.iloc[-1]:.1f}K\n(Dec 2026)",
                 xy=(dts.iloc[-1], rev_k.iloc[-1]), xytext=(dts.iloc[-8], rev_k.iloc[-1] + 1.5),
                 arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.4),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#ECFDF5", ec=TEAL), fontsize=8.5, fontweight="bold")
    ax1.set_title("Line Chart: 24-Month Interchange Revenue ($K)", fontsize=11.5, fontweight="bold", color=NAVY, parse_math=False)
    ax1.set_ylabel("Est. Interchange Pool ($K)", fontsize=9.8, color=SLATE, parse_math=False)
    ax1.set_ylim(55, 84)
    ax1.tick_params(axis="x", rotation=25, labelsize=8.3)
    ax1.grid(linestyle="--", alpha=0.4)

    # Right: Scatter plot Annual Income vs Prev Quarter Spend by Tier
    tier_cfg = [
        ("NovaPay Classic", "#64748B"),
        ("NovaPay Platinum", TEAL),
        ("NovaPay Signature", GOLD),
        ("NovaPay Infinite", NAVY),
    ]
    for tier, col in tier_cfg:
        sub = cardholders_df[cardholders_df["card_tier"] == tier]
        ax2.scatter(sub["annual_income_k"], sub["prev_quarter_spend"],
                    color=col, label=tier, alpha=0.72, s=26, edgecolors="white", linewidth=0.3)
    out = cardholders_df[cardholders_df["prev_quarter_spend"] > 18000]
    ax2.scatter(out["annual_income_k"], out["prev_quarter_spend"], facecolors="none",
                edgecolors=RED, s=90, linewidths=1.6, label="10 Extreme Anomalies (>$18K)")
    ax2.set_title("Scatter Plot: Income ($K) vs. Trailing Spend ($)", fontsize=11.5, fontweight="bold", color=NAVY, parse_math=False)
    ax2.set_xlabel("Annual Income ($K)", fontsize=9.8, color=SLATE, parse_math=False)
    ax2.set_ylabel("Trailing Quarter Spend ($)", fontsize=9.8, color=SLATE, parse_math=False)
    ax2.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax2.legend(loc="upper right", fontsize=8.0, framealpha=0.95)
    ax2.grid(linestyle="--", alpha=0.4)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_line_and_scatter.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_boxplot_and_hist():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)

    order = ["NovaPay Classic", "NovaPay Platinum", "NovaPay Signature", "NovaPay Infinite"]
    pal = {"NovaPay Classic": "#94A3B8", "NovaPay Platinum": "#2B3990", "NovaPay Signature": TEAL, "NovaPay Infinite": NAVY}
    sns.boxplot(
        data=cardholders_df, x="card_tier", y="prev_quarter_spend",
        order=order, hue="card_tier", palette=pal, legend=False, ax=ax1,
        flierprops=dict(marker="o", markerfacecolor=RED, markeredgecolor=NAVY_DARK, markersize=5.5, alpha=0.9)
    )
    ax1.axhline(18000, color=RED, linestyle="--", linewidth=1.3, label="Outlier Spotlight ($18,000)")
    ax1.annotate("APEX-10642\nClassic: $30,335", xy=(0, 30335.3), xytext=(0.45, 28600),
                 arrowprops=dict(arrowstyle="->", color=RED, lw=1.4),
                 bbox=dict(boxstyle="round,pad=0.25", fc="#FEF2F2", ec=RED), fontsize=8.3, fontweight="bold", color=RED, parse_math=False)
    ax1.set_xticklabels(["Classic", "Platinum", "Signature", "Infinite"], fontsize=9.5)
    ax1.set_xlabel("Card Tier", fontsize=9.8, color=SLATE)
    ax1.set_ylabel("Trailing Quarter Spend ($)", fontsize=9.8, color=SLATE, parse_math=False)
    ax1.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
    ax1.legend(loc="upper right", fontsize=8.5)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_title("Boxplot: Outlier Detection (10 Anomalies >$18K)", fontsize=11.5, fontweight="bold", color=NAVY, parse_math=False)

    # Right: Bimodal Utilization Histogram + KDE
    good_u = cardholders_df[cardholders_df["GoodBad"] == 1]["credit_utilization_pct"].dropna()
    bad_u = cardholders_df[cardholders_df["GoodBad"] == 0]["credit_utilization_pct"].dropna()
    sns.histplot(good_u, bins=22, stat="density", kde=True, color=TEAL, alpha=0.38, label="Good (1, n=692) ~20% peak", ax=ax2)
    sns.histplot(bad_u, bins=22, stat="density", kde=True, color=RED, alpha=0.38, label="Bad (0, n=308) ~78% peak", ax=ax2)
    ax2.axvline(75, color=NAVY_DARK, linestyle="--", linewidth=1.4, label="75% Risk Cutoff")
    ax2.set_xlabel("Credit Utilization (%)", fontsize=9.8, color=SLATE)
    ax2.set_ylabel("Density", fontsize=9.8, color=SLATE)
    ax2.legend(loc="upper right", fontsize=8.2)
    ax2.grid(linestyle="--", alpha=0.4)
    ax2.set_title("Bimodal Utilization: Clear Good vs. Bad Separation", fontsize=11.5, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_boxplot_and_hist.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_merchant_dashboard():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)

    cats = list(M["cat_totals"].keys())[::-1]
    vals = [M["cat_totals"][k] / 1e3 for k in cats]
    cols = [NAVY if v > 100 else TEAL if v > 65 else "#64748B" for v in vals]
    y_pos = np.arange(len(cats))
    ax1.barh(y_pos, vals, color=cols, height=0.58, edgecolor=NAVY_DARK, linewidth=0.4)
    for idx, v in enumerate(vals):
        ax1.text(v + 2.2, idx, f"${v:,.1f}K", va="center", ha="left", fontsize=9.0, fontweight="bold", color=NAVY_DARK, parse_math=False)
    ax1.set_yticks(y_pos)
    ax1.set_yticklabels(cats, fontsize=9.5)
    ax1.set_xlim(0, 158)
    ax1.set_xlabel("Q1 Transaction Volume ($K across 6,000 Txns)", fontsize=9.5, color=SLATE, parse_math=False)
    ax1.grid(axis="x", linestyle="--", alpha=0.4)
    ax1.set_title("Q1 Volume by Merchant Category ($526.4K Sample)", fontsize=11.4, fontweight="bold", color=NAVY, parse_math=False)

    ct_auth = pd.crosstab(txns_df["merchant_category"], txns_df["auth_channel"], normalize="index") * 100
    ct_auth = ct_auth[["Contactless", "E-Com Token", "Chip"]].loc[list(M["cat_totals"].keys())]
    sns.heatmap(ct_auth, annot=True, fmt=".1f", cmap="YlGnBu", cbar_kws={"label": "Channel Share (%)"},
                linewidths=0.6, linecolor="white", ax=ax2, vmin=15, vmax=55)
    ax2.set_title("Auth Channel Mix (%) by Merchant Category", fontsize=11.4, fontweight="bold", color=NAVY)
    ax2.set_xlabel("Authorization Channel", fontsize=9.5, color=SLATE)
    ax2.set_ylabel("")
    ax2.tick_params(axis="y", labelsize=9.0)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_merchant_dashboard.png"), dpi=220, facecolor="white")
    plt.close(fig)


def chart_platinum_hotspot():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)

    plat = cardholders_df[cardholders_df["card_tier"] == "NovaPay Platinum"]["credit_utilization_pct"].dropna()
    low_p = plat[plat <= 75]
    hi_p = plat[plat > 75]
    bins = np.linspace(0, 100, 21)
    ax1.hist(low_p, bins=bins, color=NAVY, alpha=0.78, edgecolor="white", label=f"<=75% Util (n={len(low_p)})")
    ax1.hist(hi_p, bins=bins, color=RED, alpha=0.88, edgecolor="white", label=f">75% High-Risk Hotspot (n=79)")
    ax1.axvline(75, color=GOLD, linestyle="--", linewidth=2.2, label="75% Filter Threshold")
    ax1.set_xlabel("Platinum Credit Utilization (%)", fontsize=9.8, color=SLATE)
    ax1.set_ylabel("Cardholder Count", fontsize=9.8, color=SLATE)
    ax1.legend(loc="upper right", fontsize=8.5)
    ax1.grid(axis="y", linestyle="--", alpha=0.4)
    ax1.set_title("Pandas .loc Filter: 79 High-Risk Platinum Accounts", fontsize=11.5, fontweight="bold", color=NAVY)

    top3 = M["top_inf"]
    names = [f"{r['customer_id']}\n(Qtr ${r['prev_quarter_spend']:,.0f})" for r in top3][::-1]
    tix = [r["q1_avg_ticket"] for r in top3][::-1]
    y_pos = np.arange(3)
    ax2.barh(y_pos, tix, color=[TEAL, "#2B3990", GOLD], height=0.52, edgecolor=NAVY_DARK, linewidth=0.7)
    for idx, v in enumerate(tix):
        ax2.text(v + 6, idx, f"${v:.2f} / txn", va="center", ha="left", fontsize=9.5, fontweight="bold", color=NAVY_DARK, parse_math=False)
    ax2.set_yticks(y_pos)
    ax2.set_yticklabels(names, fontsize=9.2, fontweight="bold")
    ax2.set_xlim(0, 445)
    ax2.set_xlabel("Average Q1 Transaction Ticket ($)", fontsize=9.8, color=SLATE, parse_math=False)
    ax2.grid(axis="x", linestyle="--", alpha=0.4)
    ax2.set_title("Capstone Lab: Top 3 NovaPay Infinite Avg Tickets", fontsize=11.5, fontweight="bold", color=NAVY)

    fig.tight_layout()
    fig.savefig(os.path.join(OUT_DIR, "mod2_platinum_hotspot.png"), dpi=220, facecolor="white")
    plt.close(fig)


if __name__ == "__main__":
    chart_5lib_stack()
    chart_yoy_growth()
    chart_reshape_vs_resize()
    chart_null_audit()
    chart_merge_join_concat()
    chart_line_and_scatter()
    chart_boxplot_and_hist()
    chart_merchant_dashboard()
    chart_platinum_hotspot()
    print("Generated 9 charts in", OUT_DIR)
    print(sorted(os.listdir(OUT_DIR)))
