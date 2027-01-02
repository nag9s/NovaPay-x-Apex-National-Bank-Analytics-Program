import os, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.cluster.hierarchy import dendrogram, linkage
from sklearn.metrics import calinski_harabasz_score

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"
plt.rcParams["axes.linewidth"] = 0.9

NAVY = "#1A1F71"
NAVY_DARK = "#111552"
GOLD = "#F7B600"
TEAL = "#008080"
RED = "#C0392B"
SLATE = "#475569"

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
OUT_DIR = "/home/antigravity/work/charts_mod7"
os.makedirs(OUT_DIR, exist_ok=True)

nb7 = json.load(open(f"{REPO}/07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb"))
ns = {"__name__": "__main__"}
plt.show = lambda *a, **k: None
for ci, c in enumerate(nb7["cells"]):
    if c["cell_type"] == "code":
        exec(compile("".join(c["source"]), f"nb7:{ci}", "exec"), ns)

seg_df = ns["seg_df"]
X_scaled = ns["X_scaled"]
eval_k_df = ns["eval_k_df"]
profile_df = ns["profile_df"]
pca = ns["pca"]

# 1. Unscaled Explosion Trap (Variance Ratio & ARI Recovery)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)
vars_raw = {
    "Cross-Border (%)": seg_df["cross_border_pct"].var(),
    "Utilization (%)": seg_df["credit_utilization_pct"].var(),
    "Annual Income ($K)": seg_df["annual_income_k"].var(),
    "Prev Qtr Spend ($)": seg_df["prev_quarter_spend_clean"].var(),
    "Credit Limit ($)": seg_df["credit_limit"].var(),
}
y_v = np.arange(len(vars_raw))
v_vals = list(vars_raw.values())
v_cols = [TEAL, TEAL, GOLD, RED, RED]
ax1.barh(y_v, v_vals, color=v_cols, height=0.58, edgecolor=NAVY_DARK, lw=0.6)
ax1.set_xscale("log")
ax1.set_xlim(50, 4e9)
for i, v in enumerate(v_vals):
    ax1.text(v * 1.45, i, f"{v:,.0f}", va="center", fontsize=8.8, fontweight="bold", color=RED if v > 1e6 else NAVY_DARK)
ax1.set_yticks(y_v); ax1.set_yticklabels(list(vars_raw.keys()), fontsize=9.0, fontweight="bold")
ax1.set_xlabel("Raw Unscaled Variance (Log Scale)", fontsize=9.5, color=SLATE)
ax1.grid(axis="x", linestyle="--", alpha=0.35)
ratio_sv = vars_raw["Prev Qtr Spend ($)"] / vars_raw["Cross-Border (%)"]
ax1.set_title(f"Magnitude Asymmetry: Spend Swamps XB {ratio_sv:,.0f}x Unscaled", fontsize=10.8, fontweight="bold", color=NAVY)

ari_vals = [ns["ari_unscaled_true"], ns["ari_agreement"], ns["ari_vs_true"]]
ari_lbls = ["Unscaled K-Means\n(Raw Dollars)", "Scaled Ward vs.\nK-Means Consensus", "Scaled K-Means\nvs. True Personas ★"]
ari_cols = [RED, GOLD, TEAL]
ax2.bar(np.arange(3), ari_vals, width=0.50, color=ari_cols, edgecolor=NAVY_DARK, lw=0.7)
for i, v in enumerate(ari_vals):
    ax2.text(i, v + 0.02, f"{v:.4f}", ha="center", va="bottom", fontsize=10.2, fontweight="bold", color=RED if i == 0 else NAVY_DARK)
ax2.set_xticks(np.arange(3)); ax2.set_xticklabels(ari_lbls, fontsize=9.0, fontweight="bold")
ax2.set_ylim(0, 1.14); ax2.set_ylabel("Adjusted Rand Index (ARI)", fontsize=9.5, color=SLATE)
ax2.grid(axis="y", linestyle="--", alpha=0.35)
ax2.set_title(f"StandardScaler Fix: True Persona ARI Jumps {ns['ari_unscaled_true']:.3f} → {ns['ari_vs_true']:.4f}", fontsize=10.8, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod7_unscaled_explosion_trap.png", dpi=220, facecolor="white")
plt.close(fig)

# 2. Elbow WCSS + Silhouette Sweep
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
ks = eval_k_df["k"].values
wcss = eval_k_df["WCSS_Inertia"].values
sils = eval_k_df["Silhouette_Score"].values
ch_k4 = calinski_harabasz_score(X_scaled, seg_df["kmeans_cluster"])

ax1.plot(ks, wcss, marker="o", lw=2.5, ms=7.5, color=NAVY, label="Within-Cluster Inertia (WCSS)")
ax1.axvline(4, color=GOLD, linestyle="--", lw=2.2, label="Canonical Elbow Knee (K = 4)")
ax1.scatter([4], [wcss[2]], color=GOLD, ec=NAVY_DARK, s=130, zorder=5)
for k, w in zip(ks, wcss):
    ax1.text(k, w + 55, f"{w:,.0f}", ha="center", fontsize=8.4, fontweight="bold", color=NAVY_DARK)
pct_drop = (1 - wcss[2] / wcss[0]) * 100
ax1.annotate(f"Sharp Elbow Drop:\n{wcss[0]:,.0f} → {wcss[2]:,.0f} (-{pct_drop:.1f}%!)",
             xy=(4, wcss[2] + 30), xytext=(4.45, 1180),
             fontsize=8.8, fontweight="bold", color=NAVY,
             bbox=dict(boxstyle="round,pad=0.3", fc="#FFFBEB", ec=GOLD, lw=1.2),
             arrowprops=dict(arrowstyle="->", color=RED, lw=1.5))
ax1.set_title("Elbow Method: Slope Flattens Decisively After K = 4", fontsize=11.0, fontweight="bold", color=NAVY)
ax1.set_xlabel("Number of Clusters K", fontsize=9.5, color=SLATE)
ax1.set_ylabel("Total WCSS / Inertia (Standardized Space)", fontsize=9.5, color=SLATE)
ax1.set_ylim(200, 1980); ax1.legend(loc="upper right", fontsize=8.2); ax1.grid(linestyle="--", alpha=0.35)

bar_cols = [SLATE if k == 2 else (GOLD if k == 4 else TEAL) for k in ks]
ax2.bar(ks, sils, width=0.58, color=bar_cols, edgecolor=NAVY_DARK, lw=0.6)
for k, s in zip(ks, sils):
    ax2.text(k, s + 0.012, f"{s:.4f}" if k == 4 else f"{s:.3f}", ha="center", fontsize=8.3, fontweight="bold", color=RED if k == 2 else NAVY_DARK)
ax2.annotate(f"K=2 Math Trap ({sils[0]:.4f}):\nMerges Revolvers & Dormants!",
             xy=(2.1, sils[0] + 0.01), xytext=(3.6, 0.72),
             fontsize=8.4, fontweight="bold", color=RED,
             bbox=dict(boxstyle="round,pad=0.25", fc="#FEF2F2", ec=RED),
             arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
ax2.set_title(f"K=4 Selected: Sil={sils[2]:.4f} | CH Peak={ch_k4:,.1f} | ARI={ns['ari_vs_true']:.4f}", fontsize=10.6, fontweight="bold", color=NAVY)
ax2.set_xlabel("Number of Clusters K", fontsize=9.5, color=SLATE)
ax2.set_ylabel("Mean Silhouette Score [-1, +1]", fontsize=9.5, color=SLATE)
ax2.set_ylim(0, 0.80); ax2.grid(axis="y", linestyle="--", alpha=0.35)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod7_elbow_and_silhouette.png", dpi=220, facecolor="white")
plt.close(fig)

# 3. PCA 2D Projection & Ward Dendrogram
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.7), dpi=220)
p_map = ns["persona_labels"]
seg_df["ShortName"] = seg_df["kmeans_cluster"].map(p_map).map(lambda x: x.split()[0] if "High" not in x else "High-Util")
pal = {"Affluent": NAVY, "Everyday": TEAL, "High-Util": RED, "Dormant": GOLD}
for nm, grp in seg_df.groupby("ShortName"):
    ax1.scatter(grp["PC1"], grp["PC2"], s=28, alpha=0.72, color=pal[nm], edgecolors="white", lw=0.4, label=f"{nm} (n={len(grp)})")
ax1.set_title(f"K-Means (K=4) in PCA Space (Total Var = {pca.explained_variance_ratio_.sum()*100:.2f}%)", fontsize=10.8, fontweight="bold", color=NAVY)
ax1.set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]*100:.2f}% Var — Spend Power / Affluence)", fontsize=9.2, color=SLATE)
ax1.set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]*100:.2f}% Var — Revolving Stress)", fontsize=9.2, color=SLATE)
ax1.legend(loc="upper right", fontsize=8.3); ax1.grid(linestyle="--", alpha=0.35)

Z_link = ns["Z_link"]
dendrogram(Z_link, truncate_mode="lastp", p=24, leaf_rotation=90, leaf_font_size=7.8, color_threshold=20, ax=ax2)
ax2.axhline(20, color=RED, linestyle="--", lw=1.8, label=f"Cut at K=4 (Ward ARI={ns['ari_agreement']:.4f} vs KM)")
ax2.set_title("Agglomerative Ward Dendrogram Confirms 4 Natural Branches", fontsize=10.8, fontweight="bold", color=NAVY)
ax2.set_xlabel("Merged Sub-Clusters (Leaf Counts in Parentheses)", fontsize=9.2, color=SLATE)
ax2.set_ylabel("Ward Merge Distance", fontsize=9.5, color=SLATE)
ax2.legend(loc="upper right", fontsize=8.3); ax2.grid(axis="y", linestyle="--", alpha=0.35)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod7_pca_and_ward_dendrogram.png", dpi=220, facecolor="white")
plt.close(fig)

# 4. Persona Profiles 4-Metric Bar Comparison
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
order_names = ["Affluent Global Travelers", "Everyday Prime Transactors", "High-Utilization Revolvers", "Dormant / Low-Engagement"]
short_nm = ["Affluent\n(n=218)", "Everyday\n(n=329)", "High-Util\n(n=258)", "Dormant\n(n=195)"]
p_ord = profile_df.set_index("Persona_Name").loc[order_names]
pools = [seg_df[seg_df["Persona_Name"] == nm]["prev_quarter_spend_clean"].sum()/1e6 for nm in order_names]
xp = np.arange(4); wp = 0.36
ax1.bar(xp - wp/2, p_ord["avg_spend"], width=wp, color=NAVY, label="Avg Qtr Spend ($)")
ax1.bar(xp + wp/2, p_ord["avg_limit"]/3, width=wp, color=TEAL, label="Avg Limit ÷ 3 ($ Scaled)")
for i, sp in enumerate(p_ord["avg_spend"]):
    ax1.text(xp[i] - wp/2, sp + 180, f"${sp:,.0f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY, parse_math=False)
    ax1.text(xp[i] + wp/2, p_ord["avg_limit"].iloc[i]/3 + 180, f"${p_ord['avg_limit'].iloc[i]/1e3:.1f}K\nLim", ha="center", va="bottom", fontsize=7.6, fontweight="bold", color=TEAL, parse_math=False)
ax1.set_xticks(xp); ax1.set_xticklabels(short_nm, fontsize=9.0, fontweight="bold")
ax1.set_ylim(0, 11200); ax1.set_ylabel("Dollars ($)", fontsize=9.5, color=SLATE)
ax1.legend(loc="upper right", fontsize=8.2); ax1.grid(axis="y", linestyle="--", alpha=0.35)
ax1.set_title("Behavioral Power: Spend ($8,532 vs $387) & Limits Across Personas", fontsize=10.5, fontweight="bold", color=NAVY, parse_math=False)

ax2.bar(xp - wp/2, p_ord["avg_util_pct"], width=wp, color=GOLD, label="Avg Utilization (%)")
ax2.bar(xp + wp/2, p_ord["default_rate_pct"], width=wp, color=RED, label="Post-Hoc Default Rate (%)")
for i in range(4):
    u_v = p_ord["avg_util_pct"].iloc[i]; d_v = p_ord["default_rate_pct"].iloc[i]
    ax2.text(xp[i] - wp/2, u_v + 1.5, f"{u_v:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY_DARK)
    ax2.text(xp[i] + wp/2, d_v + 1.5, f"{d_v:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=RED)
ax2.set_xticks(xp); ax2.set_xticklabels([f"{s}\nPool ${pl:.2f}M" for s, pl in zip(short_nm, pools)], fontsize=8.6, fontweight="bold")
ax2.set_ylim(0, 92); ax2.set_ylabel("Percentage (%)", fontsize=9.5, color=SLATE)
ax2.legend(loc="upper left", fontsize=8.2); ax2.grid(axis="y", linestyle="--", alpha=0.35)
ax2.set_title("Post-Hoc Risk Revelation: High-Util 74.4% Default (62.3% of Bads!)", fontsize=10.4, fontweight="bold", color=RED)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod7_persona_profiles.png", dpi=220, facecolor="white")
plt.close(fig)

# 5. Production MLOps PSI Drift Monitor & 90/10 Champion-Challenger Split
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.6), dpi=220)
psi_m1 = ns["compute_psi"](ns["base_util"], ns["batch_m1"])
psi_m6 = ns["compute_psi"](ns["base_util"], ns["batch_m6"])
# Construct clear visual trajectory connecting exact NB07 baseline, M1, and M6 batches
stages = ["Training\nBaseline", "Month 1\nProd Batch", "Red Trigger\nThreshold", "Month 6\nMacro Stress"]
p_vals = [0.0000, psi_m1, 0.2500, psi_m6]
p_cols = [TEAL, TEAL, GOLD, RED]
ax1.bar(np.arange(4), p_vals, width=0.52, color=p_cols, edgecolor=NAVY_DARK, lw=0.7)
ax1.axhline(0.10, color=TEAL, linestyle="--", lw=1.4, label="Green Gate (< 0.10 Stable)")
ax1.axhline(0.25, color=RED, linestyle="--", lw=1.7, label="Red Retrain Trigger (≥ 0.25)")
for i, v in enumerate(p_vals):
    ax1.text(i, max(v, 0.11) + 0.04 if i < 2 else v + 0.04, f"{v:.4f}" if i in (1, 3) else f"{v:.2f}", ha="center", va="bottom", fontsize=9.2, fontweight="bold", color=RED if v >= 0.25 else NAVY_DARK)
ax1.set_xticks(np.arange(4)); ax1.set_xticklabels(stages, fontsize=8.8, fontweight="bold")
ax1.set_ylim(0, 2.02); ax1.set_ylabel("Population Stability Index (PSI)", fontsize=9.5, color=SLATE)
ax1.legend(loc="upper left", fontsize=8.2); ax1.grid(axis="y", linestyle="--", alpha=0.35)
ax1.set_title(f"NB07 Live PSI Monitor: M1 {psi_m1:.4f} (Green) → M6 {psi_m6:.4f} (RED)", fontsize=10.6, fontweight="bold", color=NAVY)

ct_exp = pd.crosstab(seg_df["Persona_Name"], seg_df["Exp_Arm"]).loc[order_names]
treated = ct_exp["90% Treated (Offer)"].values
ctrl = ct_exp["10% Control Holdout"].values
ax2.bar(xp, treated, width=0.54, color=NAVY, label=f"90% Treated Arm (n={treated.sum()})")
ax2.bar(xp, ctrl, bottom=treated, width=0.54, color=GOLD, label=f"10% Control Holdout (n={ctrl.sum()})")
for i in range(4):
    ax2.text(xp[i], treated[i]/2, f"Treated\n{treated[i]}", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
    ax2.text(xp[i], treated[i] + ctrl[i] + 7, f"Ctrl: {ctrl[i]}", ha="center", va="bottom", color=NAVY_DARK, fontsize=8.5, fontweight="bold")
ax2.set_xticks(xp); ax2.set_xticklabels(["Affluent\n(218)", "Everyday\n(329)", "High-Util\n(258)", "Dormant\n(195)"], fontsize=9.0, fontweight="bold")
ax2.set_ylim(0, 385); ax2.set_ylabel("Cardholder Count", fontsize=9.5, color=SLATE)
ax2.legend(loc="upper right", fontsize=8.2); ax2.grid(axis="y", linestyle="--", alpha=0.35)
ax2.set_title("Champion–Challenger Holdout Split Across K=4 Personas (NB07)", fontsize=10.6, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod7_psi_and_ab_mlops.png", dpi=220, facecolor="white")
plt.close(fig)

print("Generated Mod7 Set B charts:", sorted(os.listdir(OUT_DIR)))
