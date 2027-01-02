import json
import os
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
from matplotlib.patches import FancyBboxPatch

# Official Palette
NOVAPAY_NAVY = "#1A1F71"
NOVAPAY_GOLD = "#F7B600"
APEX_TEAL = "#008080"
ALERT_RED = "#C0392B"
NEUTRAL_GRAY = "#F4F6F9"
SLATE = "#1E293B"
MUTED = "#64748B"
SOFT_GREEN = "#0F766E"

OUT_DIR = "/home/antigravity/work/charts_mod1"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 0.9,
    "axes.titlesize": 12.0,
    "axes.titleweight": "bold",
    "axes.labelsize": 10.5,
    "xtick.labelsize": 9.5,
    "ytick.labelsize": 9.5,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

# Load canonical seed=42 data directly from Notebook 01 loader
nb1 = json.load(open("/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb"))
ns = {}
exec("".join(nb1["cells"][3]["source"]), ns)
ch = ns["cardholders_df"]
bu = ns["bureau_snapshot_df"]
tx = ns["transactions_df"]
mp = ns["monthly_portfolio_df"]


def clean_ax(ax, keep_right=False):
    ax.spines["top"].set_visible(False)
    if not keep_right:
        ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linestyle="--", alpha=0.35, color="#94A3B8")
    ax.set_axisbelow(True)


# ---------------------------------------------------------
# Chart 1: 24-Month Macro Spend & Interchange Trajectory
# ---------------------------------------------------------
fig, ax1 = plt.subplots(figsize=(8.6, 4.3), dpi=220)
months = mp["month"]
spend_m = mp["total_portfolio_spend"] / 1e6
inter_k = mp["novapay_interchange_rev"] / 1e3

ax1.plot(months, spend_m, color=NOVAPAY_NAVY, marker="o", lw=2.6, ms=5.5, label="Monthly Portfolio Spend ($M)")
ax1.fill_between(months, spend_m, 2.9, color=NOVAPAY_NAVY, alpha=0.08)
ax1.set_ylabel("Total Portfolio Spend ($ Millions)", color=NOVAPAY_NAVY, fontweight="bold")
ax1.set_ylim(2.9, 4.72)
ax1.tick_params(axis="y", labelcolor=NOVAPAY_NAVY)
ax1.tick_params(axis="x", rotation=35)
clean_ax(ax1, keep_right=True)

ax2 = ax1.twinx()
ax2.spines["top"].set_visible(False)
ax2.plot(months, inter_k, color=APEX_TEAL, linestyle="--", marker="s", lw=1.8, ms=4, alpha=0.85, label="Est. 1.85% Interchange Pool ($K)")
ax2.set_ylabel("Est. 1.85% Interchange Pool ($K)", color=APEX_TEAL, fontweight="bold")
ax2.set_ylim(53.65, 87.32)
ax2.tick_params(axis="y", labelcolor=APEX_TEAL)

ax1.annotate(f"Jan 2025\n${spend_m.iloc[0]:.2f}M\n(${inter_k.iloc[0]:.1f}K fee)",
             xy=(months.iloc[0], spend_m.iloc[0]),
             xytext=(months.iloc[2], 3.58),
             fontsize=8.8, fontweight="bold", color=NOVAPAY_NAVY, parse_math=False,
             bbox=dict(boxstyle="round,pad=0.3", fc=NEUTRAL_GRAY, ec=NOVAPAY_NAVY, lw=1),
             arrowprops=dict(arrowstyle="->", color=NOVAPAY_NAVY, lw=1.2))

ax1.annotate(f"Dec 2026 (+34.6%)\n${spend_m.iloc[-1]:.2f}M\n(${inter_k.iloc[-1]:.1f}K fee)",
             xy=(months.iloc[-1], spend_m.iloc[-1]),
             xytext=(months.iloc[-8], 4.30),
             fontsize=8.8, fontweight="bold", color=APEX_TEAL, parse_math=False,
             bbox=dict(boxstyle="round,pad=0.3", fc="#ECFDF5", ec=APEX_TEAL, lw=1),
             arrowprops=dict(arrowstyle="->", color=APEX_TEAL, lw=1.2))

ax1.set_title("24-Month Macro Portfolio Growth: +34.63% Spend & Interchange Expansion (seed=42)",
              color=NOVAPAY_NAVY, pad=12, parse_math=False)
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, loc="upper left", frameon=True, facecolor="white", framealpha=0.92, fontsize=8.8)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/m1_chart_24m_trend.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 2: Card Tier Avg Spend vs. Default Rate (NB01 Cell 4)
# ---------------------------------------------------------
tier_order = ["NovaPay Classic", "NovaPay Platinum", "NovaPay Signature", "NovaPay Infinite"]
tier_short = ["NovaPay Classic\n(n=278)", "NovaPay Platinum\n(n=332)", "NovaPay Signature\n(n=230)", "NovaPay Infinite\n(n=160)"]
ts = ch.groupby("card_tier").agg(
    avg_spend=("prev_quarter_spend", "mean"),
    default_rate=("GoodBad", lambda s: (1 - s.mean()) * 100),
).reindex(tier_order)

fig, ax1 = plt.subplots(figsize=(8.4, 4.4), dpi=220)
x = np.arange(len(tier_order))
bar_colors = ["#64748B", APEX_TEAL, NOVAPAY_NAVY, NOVAPAY_GOLD]
ax1.bar(x, ts["avg_spend"], width=0.52, color=bar_colors, edgecolor="white", linewidth=1.2)
ax1.set_xticks(x)
ax1.set_xticklabels(tier_short, fontweight="bold")
ax1.set_ylabel("Avg Quarterly Spend ($)", color=NOVAPAY_NAVY, fontweight="bold")
ax1.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
ax1.set_ylim(0, 11400)
clean_ax(ax1, keep_right=True)

ax2 = ax1.twinx()
ax2.spines["top"].set_visible(False)
ax2.plot(x, ts["default_rate"], color=ALERT_RED, marker="D", lw=2.6, ms=8, label="Default Rate (%)")
ax2.set_ylabel("Cohort Default Rate (%)", color=ALERT_RED, fontweight="bold")
ax2.set_ylim(0, 58)
ax2.tick_params(axis="y", labelcolor=ALERT_RED)

for idx, (sp, dr) in enumerate(zip(ts["avg_spend"], ts["default_rate"])):
    ax1.text(idx, sp + 240, f"${sp:,.2f}", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=SLATE, parse_math=False)
    if idx == 2:
        ax2.text(idx, dr - 5.2, f"{dr:.2f}%", ha="center", va="top", fontsize=9.0, fontweight="bold", parse_math=False,
                 color=ALERT_RED, bbox=dict(boxstyle="round,pad=0.18", fc="#FFF5F5", ec=ALERT_RED, lw=0.8))
    else:
        ax2.text(idx, dr + 2.8, f"{dr:.2f}%", ha="center", va="bottom", fontsize=9.0, fontweight="bold", parse_math=False,
                 color=ALERT_RED, bbox=dict(boxstyle="round,pad=0.18", fc="#FFF5F5", ec=ALERT_RED, lw=0.8))

ax2.annotate("Risk Hotspot\n(44.77% Util)", xy=(0.96, ts["default_rate"].iloc[1] + 0.5), xytext=(0.15, 50.0),
             fontsize=8.5, fontweight="bold", color=ALERT_RED, parse_math=False,
             bbox=dict(boxstyle="round,pad=0.22", fc="#FFF5F5", ec=ALERT_RED, lw=0.8),
             arrowprops=dict(arrowstyle="->", color=ALERT_RED, lw=1.1))
ax1.annotate("Margin Engine\n(35.5% of Spend)", xy=(2.74, ts["avg_spend"].iloc[3] * 0.88), xytext=(1.78, 9600),
             fontsize=8.5, fontweight="bold", color=NOVAPAY_NAVY, parse_math=False,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FFFBEB", ec=NOVAPAY_GOLD, lw=1),
             arrowprops=dict(arrowstyle="->", color=NOVAPAY_NAVY, lw=1.1))

ax1.set_title("Card-Tier Spend vs. Default Risk Divergence (Canonical seed=42)", color=NOVAPAY_NAVY, pad=12)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/m1_chart_tier_dual.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 3: Share Comparison (% Accounts vs % Spend vs % Defaults)
# ---------------------------------------------------------
tier_shares = ch.groupby("card_tier").agg(
    accts=("customer_id", "count"),
    spend=("prev_quarter_spend", "sum"),
    bads=("GoodBad", lambda s: (s == 0).sum()),
).reindex(tier_order)
pct_accts = tier_shares["accts"] / tier_shares["accts"].sum() * 100
pct_spend = tier_shares["spend"] / tier_shares["spend"].sum() * 100
pct_bads = tier_shares["bads"] / tier_shares["bads"].sum() * 100

fig, ax = plt.subplots(figsize=(8.0, 4.1), dpi=220)
categories = ["Portfolio Accounts\n(n = 1,000)", "Total Qtr Spend\n($3,850,912)", "Total Defaults\n(n = 308 Bad)"]
mat = np.vstack([pct_accts.values, pct_spend.values, pct_bads.values])
t_colors = ["#64748B", APEX_TEAL, NOVAPAY_NAVY, NOVAPAY_GOLD]
t_labels = ["NovaPay Classic", "NovaPay Platinum", "NovaPay Signature", "NovaPay Infinite"]

y_pos = np.arange(len(categories))[::-1]
left = np.zeros(3)
for col_idx in range(4):
    vals = mat[:, col_idx]
    ax.barh(y_pos, vals, left=left, height=0.52, color=t_colors[col_idx], edgecolor="white", lw=1.2, label=t_labels[col_idx])
    for r_idx in range(3):
        if vals[r_idx] >= 6.5:
            txt_color = "white" if col_idx != 3 else SLATE
            ax.text(left[r_idx] + vals[r_idx] / 2, y_pos[r_idx], f"{vals[r_idx]:.1f}%",
                    ha="center", va="center", fontsize=9.5, fontweight="bold", color=txt_color)
        else:
            ax.annotate(f"{vals[r_idx]:.1f}%", xy=(left[r_idx] + vals[r_idx] / 2, y_pos[r_idx] - 0.26),
                        xytext=(left[r_idx] - 1.5, y_pos[r_idx] - 0.42), fontsize=8.5, fontweight="bold", color=ALERT_RED,
                        arrowprops=dict(arrowstyle="->", color=ALERT_RED, lw=0.9))
    left += vals

ax.set_yticks(y_pos)
ax.set_yticklabels(categories, fontweight="bold", color=SLATE)
ax.set_xlim(0, 100)
ax.set_ylim(-0.65, 2.55)
ax.xaxis.set_major_formatter(mtick.PercentFormatter())
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", linestyle="--", alpha=0.35, color="#94A3B8")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.14), ncol=4, frameon=False, fontsize=9.2)
ax.set_title("Structural Imbalance: Classic + Platinum Drive 81.2% of Defaults vs. Infinite 35.5% of Spend",
             color=NOVAPAY_NAVY, pad=28, fontsize=11)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/m1_chart_tier_share.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 4: Asymmetric P&L Economics (FP $5,000 vs FN $150)
# ---------------------------------------------------------
fig, (axL, axR) = plt.subplots(1, 2, figsize=(10.0, 4.1), dpi=220)

labels_l = ["1 Default Loss\n(Write-Off)", "Break-Even Spend\n(@ 1.85% Fee)"]
vals_l = [5000, 270270]
axL.bar(labels_l, vals_l, color=[ALERT_RED, NOVAPAY_NAVY], width=0.46)
axL.set_yscale("log")
axL.set_ylim(1000, 1400000)
axL.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
axL.set_ylabel("Dollar Amount (USD, Log Scale)", fontweight="bold", color=SLATE)
axL.set_title("1 Default ($5K) Wipes $270,270 Spend", color=NOVAPAY_NAVY, fontsize=11, parse_math=False)
clean_ax(axL)
axL.text(0, 5000 * 1.28, "$5,000\nPrincipal Loss", ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=ALERT_RED, parse_math=False)
axL.text(1, 270270 * 1.24, "$270,270\n(~70.2 Avg Accts)", ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=NOVAPAY_NAVY, parse_math=False)

labels_r = ["False Positive (FP)\nBad Approved Good", "False Negative (FN)\nGood Declined Bad"]
vals_r = [5000, 150]
axR.bar(labels_r, vals_r, color=[ALERT_RED, APEX_TEAL], width=0.46)
axR.set_ylim(0, 6400)
axR.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
axR.set_ylabel("Expected Error Cost ($ per Account)", fontweight="bold", color=SLATE)
axR.set_title("33.3× Asymmetric Cost: FP vs. FN", color=NOVAPAY_NAVY, fontsize=11, parse_math=False)
clean_ax(axR)
axR.text(0, 5150, "$5,000 Loss\n(33.3× Penalty)", ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=ALERT_RED, parse_math=False)
axR.text(1, 320, "$150 Missed Fee\n(1× Opportunity)", ha="center", va="bottom", fontsize=9.0, fontweight="bold", color=APEX_TEAL, parse_math=False)

fig.tight_layout(w_pad=3.2)
fig.savefig(f"{OUT_DIR}/m1_chart_asymmetric_pnl.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 5: Predictive Uncertainty (NB01 Cell 6)
# ---------------------------------------------------------
core = ch[ch["prev_quarter_spend"] < 16000].copy()
r_core = core["prev_quarter_spend"].corr(core["next_quarter_spend"])
slope, intercept = np.polyfit(core["prev_quarter_spend"], core["next_quarter_spend"], 1)
x_line = np.linspace(core["prev_quarter_spend"].min(), core["prev_quarter_spend"].max(), 100)
y_line = slope * x_line + intercept

fig, ax = plt.subplots(figsize=(8.2, 4.3), dpi=220)
ax.scatter(core["prev_quarter_spend"], core["next_quarter_spend"],
           alpha=0.45, s=26, color=APEX_TEAL, edgecolors="white", lw=0.3,
           label="Individual Cardholders (Actual Realized Outcomes)")
ax.plot(x_line, y_line, color=NOVAPAY_NAVY, lw=2.5, label=f"Expected Linear Trend (ŷ = ${intercept:,.0f} + {slope:.2f}x)")
ax.fill_between(x_line, y_line - 900, y_line + 900, color=NOVAPAY_GOLD, alpha=0.22, label="Probabilistic Uncertainty Band (±$900)")

near4k = core[(core["prev_quarter_spend"] >= 3900) & (core["prev_quarter_spend"] <= 4150)]
low_pt = near4k.loc[near4k["next_quarter_spend"].idxmin()]
high_pt = near4k.loc[near4k["next_quarter_spend"].idxmax()]
ax.scatter([low_pt["prev_quarter_spend"], high_pt["prev_quarter_spend"]],
           [low_pt["next_quarter_spend"], high_pt["next_quarter_spend"]],
           color=ALERT_RED, s=65, zorder=5, edgecolors="black", lw=0.8)
ax.vlines(4020, low_pt["next_quarter_spend"], high_pt["next_quarter_spend"], colors=ALERT_RED, linestyles="dotted", lw=1.6)
ax.annotate(f"Same ~$4K Prior Spend:\nOutcomes span ${low_pt['next_quarter_spend']:,.0f}–${high_pt['next_quarter_spend']:,.0f}",
            xy=(high_pt["prev_quarter_spend"], high_pt["next_quarter_spend"]),
            xytext=(5300, 12200), fontsize=8.8, fontweight="bold", color=ALERT_RED, parse_math=False,
            bbox=dict(boxstyle="round,pad=0.3", fc="#FFF5F5", ec=ALERT_RED, lw=1),
            arrowprops=dict(arrowstyle="->", color=ALERT_RED, lw=1.2))

ax.xaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
ax.set_xlabel("Trailing Quarter Spend ($)", fontweight="bold")
ax.set_ylabel("Realized Next-Quarter Spend ($)", fontweight="bold")
ax.set_title(f"Predictive Analytics Estimates Probabilities & Trends — Not Certainty (Core r = {r_core:.4f})", color=NOVAPAY_NAVY, pad=10)
clean_ax(ax)
ax.legend(loc="upper left", frameon=True, facecolor="white", fontsize=8.5)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/m1_chart_predictive_uncertainty.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 6: Transaction Telemetry (Merchant Cats + Channels)
# ---------------------------------------------------------
cat_vol = tx.groupby("merchant_category")["txn_amount"].sum().sort_values(ascending=True)
ch_mix = tx["auth_channel"].value_counts(normalize=True) * 100

fig, (axL, axR) = plt.subplots(1, 2, figsize=(9.6, 4.1), dpi=220, gridspec_kw={"width_ratios": [1.25, 1.1]})
colors_cat = ["#94A3B8", "#64748B", APEX_TEAL, "#2B4394", NOVAPAY_NAVY, NOVAPAY_GOLD]
bars_c = axL.barh(cat_vol.index, cat_vol.values / 1e3, color=colors_cat, height=0.58)
axL.set_xlim(0, 168)
axL.set_xlabel("Quarterly Transaction Volume ($K)", fontweight="bold")
axL.set_title("Merchant Category Dollar Volume (n=6,000 Txns)", color=NOVAPAY_NAVY, fontsize=11)
axL.spines["top"].set_visible(False)
axL.spines["right"].set_visible(False)
axL.grid(axis="x", linestyle="--", alpha=0.35, color="#94A3B8")
for b in bars_c:
    w = b.get_width()
    axL.text(w + 2.5, b.get_y() + b.get_height()/2, f"${w:,.1f}K", va="center", fontsize=8.8, fontweight="bold", color=SLATE, parse_math=False)

ch_colors = [NOVAPAY_NAVY, APEX_TEAL, NOVAPAY_GOLD]
wedges, texts, autotexts = axR.pie(
    ch_mix.values, labels=ch_mix.index, autopct="%1.2f%%", startangle=140,
    pctdistance=0.80, labeldistance=1.14,
    colors=ch_colors, wedgeprops=dict(width=0.42, edgecolor="white", linewidth=2),
    textprops=dict(fontsize=8.8, fontweight="bold", color=SLATE)
)
for idx_at, at in enumerate(autotexts):
    at.set_color("white" if idx_at != 2 else SLATE)
    at.set_fontsize(8.0)
axR.text(0, 0, "Cross-Border\n14.22%\n(853 Txns)", ha="center", va="center", fontsize=8.2, fontweight="bold", color=NOVAPAY_NAVY)
axR.set_title("Auth Channel & Cross-Border Mix", color=NOVAPAY_NAVY, fontsize=11)

fig.tight_layout(w_pad=2.5)
fig.savefig(f"{OUT_DIR}/m1_chart_merchant_channels.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 7: CRISP-DM Real-World Effort Allocation
# ---------------------------------------------------------
phases = [
    "6. Deployment & Governance",
    "5. Evaluation (Stats + ROI)",
    "4. Modeling (ML Training)",
    "3. Data Preparation (EDA)",
    "2. Data Understanding",
    "1. Business Understanding",
]
effort = [5, 10, 17.5, 45, 15, 10]
p_colors = [MUTED, APEX_TEAL, NOVAPAY_NAVY, NOVAPAY_GOLD, "#2B4394", NOVAPAY_NAVY]
fig, ax = plt.subplots(figsize=(8.0, 3.8), dpi=220)
bars_p = ax.barh(phases, effort, color=p_colors, height=0.58)
ax.set_xlim(0, 74)
ax.xaxis.set_major_formatter(mtick.PercentFormatter())
ax.set_xlabel("Share of Enterprise Data Science Project Time (%)", fontweight="bold")
ax.set_title("CRISP-DM Effort Allocation: Why Data Prep Takes 40%–50% of Effort", color=NOVAPAY_NAVY, pad=10)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="x", linestyle="--", alpha=0.35, color="#94A3B8")
labels_txt = ["Ongoing", "10%", "15%–20%", "40%–50% (Critical Bottleneck)", "15%", "10%"]
for idx, (b, lbl) in enumerate(zip(bars_p, labels_txt)):
    w = b.get_width()
    c = ALERT_RED if idx == 3 else SLATE
    ax.text(w + 1.2, b.get_y() + b.get_height()/2, lbl, va="center", fontsize=9.2, fontweight="bold", color=c)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/m1_chart_crispdm_effort.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 8: Utilization Buckets vs. Default Rate (Diagnostic Preview)
# ---------------------------------------------------------
bins = [0, 20, 40, 60, 80, 100]
b_labels = ["0%–20%\n(n=354)", "20%–40%\n(n=351)", "40%–60%\n(n=44)", "60%–80%\n(n=150)", "80%–100%\n(n=101)"]
ch["util_bin"] = pd.cut(ch["credit_utilization_pct"], bins=bins, labels=b_labels, right=False)
ub = ch.groupby("util_bin", observed=False).agg(def_rate=("GoodBad", lambda s: (1 - s.mean()) * 100))

fig, ax = plt.subplots(figsize=(7.6, 3.8), dpi=220)
u_colors = [APEX_TEAL, "#2B4394", NOVAPAY_GOLD, "#E67E22", ALERT_RED]
bars_u = ax.bar(ub.index.astype(str), ub["def_rate"], color=u_colors, width=0.55)
ax.axhline(30.80, color=NOVAPAY_NAVY, linestyle="--", lw=1.6, label="Portfolio Avg Default Rate (30.80%)")
ax.set_ylim(0, 92)
ax.yaxis.set_major_formatter(mtick.PercentFormatter())
ax.set_ylabel("Default Rate (%)", fontweight="bold")
ax.set_title("Early Signal Preview: Utilization Surge Drives Non-Linear Default Risk", color=NOVAPAY_NAVY, pad=10)
clean_ax(ax)
for b in bars_u:
    h = b.get_height()
    ax.text(b.get_x() + b.get_width()/2, h + 2.0, f"{h:.1f}%", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=SLATE)
ax.legend(loc="upper left", frameon=True, facecolor="white", fontsize=9)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/m1_chart_util_default_risk.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 9 (Buffer): Interchange Break-Even Sensitivity
# ---------------------------------------------------------
rates = [0.0150, 0.0185, 0.0220]
eads = [2500, 5000, 7500, 10000]
fig, ax = plt.subplots(figsize=(7.8, 3.9), dpi=220)
for rate, col, mk in zip(rates, [ALERT_RED, NOVAPAY_NAVY, APEX_TEAL], ["o", "s", "D"]):
    breakeven = [e / rate / 1000 for e in eads]
    ax.plot(eads, breakeven, marker=mk, lw=2.4, color=col, label=f"Interchange Fee = {rate*100:.2f}%")
    if rate == 0.0185:
        for e, be in zip(eads, breakeven):
            ax.annotate(f"${be:,.0f}K", xy=(e, be), xytext=(e, be + 35), ha="center", fontsize=8.8, fontweight="bold", color=NOVAPAY_NAVY)

ax.scatter([5000], [270.27], color=NOVAPAY_GOLD, s=110, zorder=6, edgecolors=NOVAPAY_NAVY, lw=1.5)
ax.xaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}"))
ax.yaxis.set_major_formatter(mtick.StrMethodFormatter("${x:,.0f}K"))
ax.set_xlabel("Default Principal Balance / EAD ($)", fontweight="bold")
ax.set_ylabel("Healthy Spend Required ($ Thousands)", fontweight="bold")
ax.set_ylim(0, 760)
ax.set_title("Sensitivity Analysis: Healthy Spend Needed to Offset One Charge-Off", color=NOVAPAY_NAVY, pad=10)
clean_ax(ax)
ax.legend(loc="upper left", frameon=True, facecolor="white", fontsize=9)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/m1_chart_interchange_sensitivity.png", dpi=220, bbox_inches="tight")
plt.close(fig)


# ---------------------------------------------------------
# Chart 10 (Buffer): Cohort 70/30 vs. Prime Production 97/3
# ---------------------------------------------------------
fig, ax = plt.subplots(figsize=(7.6, 3.7), dpi=220)
groups = ["Training Cohort (seed=42)\nBalanced 70/30 Oversample", "Production Prime Portfolio\nReal-World Base Rate"]
good_vals = [69.2, 97.0]
bad_vals = [30.8, 3.0]
y = np.arange(len(groups))[::-1]
ax.barh(y, good_vals, height=0.45, color=APEX_TEAL, label="Good (Non-Defaulter = 1)")
ax.barh(y, bad_vals, left=good_vals, height=0.45, color=ALERT_RED, label="Bad (Defaulter = 0)")
for idx in range(2):
    ax.text(good_vals[idx]/2, y[idx], f"{good_vals[idx]:.1f}% Good", ha="center", va="center", color="white", fontweight="bold", fontsize=10)
    if bad_vals[idx] >= 10:
        ax.text(good_vals[idx] + bad_vals[idx]/2, y[idx], f"{bad_vals[idx]:.1f}% Bad", ha="center", va="center", color="white", fontweight="bold", fontsize=10)
    else:
        ax.annotate(f"{bad_vals[idx]:.1f}% Bad", xy=(98.5, y[idx]), xytext=(84, y[idx] - 0.36),
                    fontsize=9.5, fontweight="bold", color=ALERT_RED,
                    arrowprops=dict(arrowstyle="->", color=ALERT_RED, lw=1.2))
ax.set_yticks(y)
ax.set_yticklabels(groups, fontweight="bold")
ax.set_xlim(0, 100)
ax.set_ylim(-0.55, 1.55)
ax.xaxis.set_major_formatter(mtick.PercentFormatter())
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.15), ncol=2, frameon=False, fontsize=9.5)
ax.set_title("Why Lab Cohort Uses 30.8% Default Rate & Requires Prior-Odds Recalibration", color=NOVAPAY_NAVY, pad=24)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/m1_chart_base_rate_context.png", dpi=220, bbox_inches="tight")
plt.close(fig)

print("Generated charts:", sorted(os.listdir(OUT_DIR)))
