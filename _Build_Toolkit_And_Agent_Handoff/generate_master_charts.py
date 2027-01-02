import os, json, math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import StrMethodFormatter
from scipy.stats import chi2_contingency
from sklearn.metrics import roc_curve, roc_auc_score, confusion_matrix, r2_score, mean_squared_error, mean_absolute_percentage_error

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
OUT_DIR = "/home/antigravity/work/charts_master_fixed"
os.makedirs(OUT_DIR, exist_ok=True)
plt.show = lambda *a, **k: None

# 1. mslide07_img4.png -> Mod4 S07 (NovaPay tiers + A30..A34 Chi-square)
nb1 = json.load(open(f"{REPO}/01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb"))
ns1 = {}
exec("".join(nb1["cells"][3]["source"]), ns1)
df1, _, _, _ = ns1["load_novapay_apex_data"](seed=42)
sp1 = df1["prev_quarter_spend"]
iqr_f = sp1.quantile(0.75) + 1.5 * (sp1.quantile(0.75) - sp1.quantile(0.25))
p99_v = float(np.percentile(sp1, 99))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
tiers_np = ["NovaPay Classic", "NovaPay Platinum", "NovaPay Signature", "NovaPay Infinite"]
pal_np = {"NovaPay Classic": "#64748B", "NovaPay Platinum": TEAL, "NovaPay Signature": "#2B3990", "NovaPay Infinite": NAVY}
sns.boxplot(data=df1, x="card_tier", y="prev_quarter_spend", order=tiers_np, hue="card_tier", palette=pal_np, legend=False, ax=ax1,
            flierprops=dict(marker="o", markerfacecolor=RED, markeredgecolor=NAVY_DARK, markersize=4.5))
ax1.axhline(iqr_f, color=SLATE, linestyle=":", lw=1.6, label=f"Global IQR Fence (${iqr_f:,.0f})")
ax1.axhline(p99_v, color=GOLD, linestyle="--", lw=2.0, label=f"99th Pct Cap (${p99_v:,.0f})")
ax1.set_xticks(np.arange(4))
ax1.set_xticklabels(["NovaPay Classic", "NovaPay Platinum", "NovaPay Signature", "NovaPay Infinite"], fontsize=8.4, fontweight="bold")
ax1.set_xlabel("NovaPay Card Tier", fontsize=9.5, color=SLATE)
ax1.set_ylabel("Trailing Qtr Spend ($)", fontsize=9.5, color=SLATE, parse_math=False)
ax1.legend(loc="upper left", fontsize=8.2)
ax1.grid(axis="y", linestyle="--", alpha=0.35)
ax1.set_title("Raw Spend Boxplot — Outliers vs. Tier Structure", fontsize=11.0, fontweight="bold", color=NAVY)

ct_ch = pd.crosstab(df1["CreditHistory"], df1["GoodBad"], normalize="index").loc[["A30", "A31", "A32", "A33", "A34"]] * 100
chi2_v, p_v, _, _ = chi2_contingency(pd.crosstab(df1["CreditHistory"], df1["GoodBad"]))
cramer_v = np.sqrt(chi2_v / len(df1))
xb = np.arange(5)
ax2.bar(xb, ct_ch[0], width=0.58, color=RED, label="Bad (0)")
ax2.bar(xb, ct_ch[1], bottom=ct_ch[0], width=0.58, color=TEAL, label="Good (1)")
ax2.axhline(69.2, color=GOLD, linestyle="--", lw=1.8, label="Avg Good (69.2%)")
for i, ch_code in enumerate(["A30", "A31", "A32", "A33", "A34"]):
    gv = ct_ch.loc[ch_code, 1]
    bv = ct_ch.loc[ch_code, 0]
    ax2.text(i, bv + gv/2, f"{gv:.0f}%\nGood", ha="center", va="center", color="white", fontweight="bold", fontsize=8.8)
ax2.set_xticks(xb); ax2.set_xticklabels(["A30", "A31", "A32", "A33", "A34"], fontsize=10.0, fontweight="bold")
ax2.set_ylim(0, 114); ax2.set_xlabel("Bureau Code", fontsize=9.5, color=SLATE); ax2.set_ylabel("Share (%)", fontsize=9.5, color=SLATE)
ax2.legend(loc="upper center", ncol=3, fontsize=8.0, frameon=True)
ax2.grid(axis="y", linestyle="--", alpha=0.35)
ax2.set_title(f"CreditHistory x GoodBad (chi2={chi2_v:.1f}, V={cramer_v:.2f})", fontsize=11.0, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mslide07_img4.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

# 2. mslide09_img4.png -> Mod5 S03 (Set B Clean MLR Parity & 6-Model Holdout MAPE/RMSE)
nb5 = json.load(open(f"{REPO}/05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb"))
ns5 = {"__name__": "__main__"}
for ci, c in enumerate(nb5["cells"]):
    if c["cell_type"] == "code":
        exec(compile("".join(c["source"]), f"nb5:{ci}", "exec"), ns5)
y_te5 = ns5["y_test"]; p_mlr5 = ns5["pred_mlr"]; best_p5 = ns5["best_pred"]
mlr_r2 = r2_score(y_te5, p_mlr5); mlr_rmse = np.sqrt(mean_squared_error(y_te5, p_mlr5))

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
ax1.scatter(y_te5, best_p5, alpha=0.68, s=34, color=TEAL, edgecolors=NAVY_DARK, lw=0.4, label=f"Lasso L1 (R²={r2_score(y_te5, best_p5):.4f}, RMSE=${np.sqrt(mean_squared_error(y_te5, best_p5)):,.0f})")
lims5 = [400, 15800]
ax1.plot(lims5, lims5, color=GOLD, linestyle="--", lw=2.3, label="Perfect Forecast (y_hat = y)")
ax1.set_xlim(lims5); ax1.set_ylim(lims5)
ax1.set_xlabel("Actual Next Qtr Spend ($)", fontsize=9.5, color=SLATE, parse_math=False)
ax1.set_ylabel("Predicted Spend ($)", fontsize=9.5, color=SLATE, parse_math=False)
ax1.legend(loc="upper left", fontsize=8.3)
ax1.grid(linestyle="--", alpha=0.35)
ax1.set_title(f"Lasso Champion Parity (R²={r2_score(y_te5, best_p5):.4f}, RMSE=${np.sqrt(mean_squared_error(y_te5, best_p5)):,.0f})", fontsize=10.8, fontweight="bold", color=NAVY, parse_math=False)

mods5 = [
    ("Simple\nOLS", ns5["pred_slr"], SLATE),
    ("Clean\nMLR (6f)", ns5["pred_mlr"], TEAL),
    ("Collinear\nOLS (9f)", ns5["preds_map"]["OLS (All 9 Collinear Features)"], RED),
    ("Ridge\n(L2)", ns5["preds_map"]["Ridge Regression (L2)"], NAVY),
    ("Lasso\n(L1)", ns5["best_pred"], GOLD),
    ("Elastic\nNet", ns5["preds_map"]["Elastic-Net (L1 + L2)"], "#2B3990"),
]
x5 = np.arange(6)
mapes5 = [mean_absolute_percentage_error(y_te5, p)*100 for _, p, _ in mods5]
rmses5 = [np.sqrt(mean_squared_error(y_te5, p)) for _, p, _ in mods5]
cols5 = [m[2] for m in mods5]
ax2.bar(x5, mapes5, width=0.56, color=cols5, edgecolor=NAVY_DARK, lw=0.6)
for i, (mp, rm) in enumerate(zip(mapes5, rmses5)):
    ax2.text(i, mp + 0.6, f"{mp:.1f}%\n(${rm:,.0f})", ha="center", va="bottom", fontsize=8.4, fontweight="bold", color=NAVY_DARK, parse_math=False)
ax2.set_xticks(x5); ax2.set_xticklabels([m[0] for m in mods5], fontsize=8.6, fontweight="bold")
ax2.set_ylim(0, 31.5); ax2.set_ylabel("MAPE (%)", fontsize=9.5, color=SLATE)
ax2.grid(axis="y", linestyle="--", alpha=0.35)
ax2.set_title("Canonical Holdout MAPE (%) & RMSE ($)", fontsize=11.0, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mslide09_img4.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

# 3. mslide11_img4.png -> Mod6 S03 (Set B ROC Curves & Asymmetric Cost Optimization)
nb6 = json.load(open(f"{REPO}/06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb"))
ns6 = {"__name__": "__main__"}
for ci, c in enumerate(nb6["cells"]):
    if c["cell_type"] == "code":
        exec(compile("".join(c["source"]), f"nb6:{ci}", "exec"), ns6)
y_te6 = ns6["y_test"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
roc_specs = [
    ("LogReg", ns6["y_prob_lr"], NAVY, "-", 2.5),
    ("Random Forest", ns6["rf_probs"], TEAL, "-", 2.3),
    ("Tuned DT", ns6["dt_tuned"].predict_proba(ns6["X_test"])[:, 1], GOLD, "--", 2.2),
    ("Unpruned DT", ns6["dt_overfit"].predict_proba(ns6["X_test"])[:, 1], RED, ":", 2.1),
]
for nm, pr, col, ls, lw in roc_specs:
    fpr, tpr, _ = roc_curve(y_te6, pr)
    auc_v = roc_auc_score(y_te6, pr)
    ax1.plot(fpr, tpr, color=col, linestyle=ls, lw=lw, label=f"{nm} (AUC={auc_v:.4f})")
ax1.plot([0, 1], [0, 1], color="#94A3B8", linestyle="--", lw=1.2, label="Chance (0.50)")
ax1.set_title("Canonical Holdout ROC Curves (n=250)", fontsize=11.0, fontweight="bold", color=NAVY)
ax1.set_xlabel("False Positive Rate", fontsize=9.5, color=SLATE); ax1.set_ylabel("True Positive Rate", fontsize=9.5, color=SLATE)
ax1.legend(loc="lower right", fontsize=8.3); ax1.grid(linestyle="--", alpha=0.35)

cuts = [0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80]
losses6, rec6 = [], []
for c in cuts:
    pc = (ns6["y_prob_lr"] >= c).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_te6, pc).ravel()
    losses6.append((fp * 5000 + fn * 150) / 1e3)
    rec6.append(tn / (tn + fp) * 100)
ax2.plot(cuts, losses6, marker="o", lw=2.5, ms=7, color=RED, label="Expected Loss ($K)")
for i in [0, 2, 4, 6]:
    ax2.text(cuts[i] + (0.015 if i==0 else (-0.01 if i==6 else 0)), losses6[i] + 5.0, f"${losses6[i]:,.1f}K", ha="center", fontsize=8.5, fontweight="bold", color=RED, parse_math=False)
ax2.set_xlabel("P(Good) Approval Cutoff", fontsize=9.5, color=SLATE); ax2.set_ylabel("Expected Loss ($K)", color=RED, fontweight="bold")
ax2.set_ylim(45, 165); ax2.tick_params(axis="y", labelcolor=RED)
ax2r = ax2.twinx()
ax2r.plot(cuts, rec6, marker="s", linestyle="--", lw=2.2, ms=6.5, color=TEAL, label="Bad-Class Recall %")
ax2r.set_ylabel("Bad Recall (%)", color=TEAL, fontweight="bold"); ax2r.set_ylim(55, 96); ax2r.tick_params(axis="y", labelcolor=TEAL)
l1, lb1 = ax2.get_legend_handles_labels(); l2, lb2 = ax2r.get_legend_handles_labels()
ax2.legend(l1 + l2, lb1 + lb2, loc="upper center", fontsize=8.2)
ax2.grid(linestyle="--", alpha=0.35)
ax2.set_xlim(0.47, 0.83)
ax2.set_title("Asymmetric Cost Optimization (FP=$5K, FN=$150)", fontsize=11.0, fontweight="bold", color=NAVY, parse_math=False)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mslide11_img4.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

# 4. mslide13_img4.png -> Mod7 S12 (Set B Elbow 1718->602 & Silhouette 0.5672 / ARI=0.9946)
nb7 = json.load(open(f"{REPO}/07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb"))
ns7 = {"__name__": "__main__"}
for ci, c in enumerate(nb7["cells"]):
    if c["cell_type"] == "code":
        exec(compile("".join(c["source"]), f"nb7:{ci}", "exec"), ns7)
ek = ns7["eval_k_df"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)
ks = ek["k"].values; wc = ek["WCSS_Inertia"].values; sl = ek["Silhouette_Score"].values
ax1.plot(ks, wc, marker="o", lw=2.4, ms=7, color=NAVY)
ax1.axvline(4, color=GOLD, linestyle="--", lw=2.0, label="Selected Elbow (K = 4)")
for k, w in zip(ks, wc):
    ax1.text(k, w + 55, f"{w:,.0f}", ha="center", fontsize=8.4, fontweight="bold", color=NAVY_DARK)
ax1.set_ylim(200, 1950); ax1.set_xlabel("K"); ax1.set_ylabel("Inertia (WCSS)")
ax1.legend(loc="upper right", fontsize=8.5); ax1.grid(linestyle="--", alpha=0.35)
ax1.set_title("K-Means Elbow Method (Canonical seed=42)", fontsize=11.0, fontweight="bold", color=NAVY)

barc = [GOLD if k == 4 else TEAL for k in ks]
ax2.bar(ks, sl, width=0.58, color=barc, edgecolor=NAVY_DARK, lw=0.6)
for k, s in zip(ks, sl):
    ax2.text(k, s + 0.015, f"{s:.4f}" if k == 4 else f"{s:.3f}", ha="center", fontsize=8.5, fontweight="bold", color=NAVY_DARK)
ax2.set_ylim(0, 0.76); ax2.set_xlabel("K"); ax2.set_ylabel("Silhouette Score")
ax2.grid(axis="y", linestyle="--", alpha=0.35)
ax2.set_title(f"Silhouette Score (K=4: {sl[2]:.4f}, ARI={ns7['ari_vs_true']:.4f})", fontsize=11.0, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mslide13_img4.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

# 5. mslide14_img4.png -> Mod7 S17 (Set B Persona Heatmap & Bubble Strategic Matrix)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
order_n = ["Affluent Global Travelers", "Everyday Prime Transactors", "High-Utilization Revolvers", "Dormant / Low-Engagement"]
prof = ns7["profile_df"].set_index("Persona_Name").loc[order_n]
seg7 = ns7["seg_df"]
tx_per = seg7.groupby("Persona_Name")["txns_count"].mean().loc[order_n] if "txns_count" in seg7.columns else pd.Series([108.8, 41.3, 30.9, 4.8], index=order_n)
# Verify actual transaction counts from NB01 transactions_df!
_, _, txns_df, _ = ns1["load_novapay_apex_data"](seed=42)
txn_cnts = seg7[["customer_id", "Persona_Name"]].merge(txns_df.groupby("customer_id").size().rename("tx_cnt"), on="customer_id", how="left").fillna({"tx_cnt": 0})
tx_mean = txn_cnts.groupby("Persona_Name")["tx_cnt"].mean().loc[order_n]

hmap = pd.DataFrame({
    "Inc\n($K)": prof["avg_income_k"],
    "Limit\n($K)": prof["avg_limit"] / 1000.0,
    "Spend\n($100)": prof["avg_spend"] / 100.0,
    "Util\n(%)": prof["avg_util_pct"],
    "XB\n(%)": prof["avg_xborder_pct"],
    "Def\n(%)": prof["default_rate_pct"],
})
hmap.index = [f"{nm.split()[0] if 'High' not in nm else 'High-Util'}\n(n={int(prof.loc[nm,'accounts'])})" for nm in order_n]
hmap_norm = (hmap - hmap.min()) / (hmap.max() - hmap.min())
sns.heatmap(hmap_norm, annot=hmap, fmt=".1f", cmap="YlGnBu", cbar=False, linewidths=1.2, linecolor="white", ax=ax1, annot_kws={"size": 9.2, "weight": "bold"})
ax1.set_title("Canonical K=4 Persona Scorecard (seed=42)", fontsize=11.0, fontweight="bold", color=NAVY)
ax1.set_yticklabels(ax1.get_yticklabels(), rotation=0, fontsize=8.8, fontweight="bold")

b_cols = [NAVY, TEAL, RED, GOLD]
for i, nm in enumerate(order_n):
    sub = seg7[seg7["Persona_Name"] == nm]
    pool_m = sub["prev_quarter_spend_clean"].sum() / 1e6
    sp_avg = prof.loc[nm, "avg_spend"]
    def_r = prof.loc[nm, "default_rate_pct"]
    lbl_s = nm.split()[0] if "High" not in nm else "High-Utilization"
    ax2.scatter([sp_avg], [def_r], s=pool_m * 380 + 180, color=b_cols[i], ec=NAVY_DARK, lw=1.4, alpha=0.88)
    dy = -13.5 if lbl_s in ("High-Utilization", "Everyday") else 11.5
    dx = 0 if lbl_s != "Dormant" else -350
    ha_v = "left" if lbl_s == "Dormant" else ("right" if lbl_s == "Affluent" else "center")
    if lbl_s == "Affluent": dx = 450
    ax2.text(sp_avg + dx, def_r + dy, f"{lbl_s}\n(${pool_m:.2f}M | {def_r:.1f}% def)", ha=ha_v,
             fontsize=8.4, fontweight="bold", color=NAVY_DARK, parse_math=False)
ax2.set_xlim(-500, 10200); ax2.set_ylim(-12, 95)
ax2.set_xlabel("Avg Qtr Spend ($)", fontsize=9.5, color=SLATE, parse_math=False)
ax2.set_ylabel("Post-Hoc Default Rate (%)", fontsize=9.5, color=SLATE)
ax2.grid(linestyle="--", alpha=0.35)
ax2.set_title("Persona Strategic Matrix (Bubble = Spend Pool)", fontsize=11.0, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mslide14_img4.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

print("Generated master fixed Set B charts:", sorted(os.listdir(OUT_DIR)))
