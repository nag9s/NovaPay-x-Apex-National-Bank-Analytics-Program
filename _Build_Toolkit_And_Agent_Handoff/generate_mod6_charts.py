import os, json, math
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import confusion_matrix, roc_auc_score, roc_curve, brier_score_loss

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
OUT_DIR = "/home/antigravity/work/charts_mod6"
os.makedirs(OUT_DIR, exist_ok=True)

nb6 = json.load(open(f"{REPO}/06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb"))
ns = {"__name__": "__main__"}
plt.show = lambda *a, **k: None
for ci, c in enumerate(nb6["cells"]):
    if c["cell_type"] == "code":
        exec(compile("".join(c["source"]), f"nb6:{ci}", "exec"), ns)

y_test = ns["y_test"]
y_train = ns["y_train"]
y_prob_lr = ns["y_prob_lr"]
rf_probs = ns["rf_probs"]
X = ns["X"]
X_train, X_test = ns["X_train"], ns["X_test"]
pipe_lr = ns["pipe_lr"]
dt_overfit = ns["dt_overfit"]
dt_tuned = ns["dt_tuned"]
rf_model = ns["rf_model"]
clf_bench = ns["clf_bench"]
lr_thresh_df = ns["lr_thresh_df"]

# 1. Sigmoid & Expected Loss Curve
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
z_vals = np.linspace(-6, 6, 300)
sig_vals = 1.0 / (1.0 + np.exp(-z_vals))
ax1.plot(z_vals, sig_vals, lw=2.6, color=NAVY, label="Logistic Sigmoid σ(z)")
ax1.axhspan(0, 0.50, color="#FEE2E2", alpha=0.55, label="Auto-Decline (<0.50: 70 accts, 72.9% def)")
ax1.axhspan(0.50, 0.80, color="#FEF3C7", alpha=0.65, label="Manual Review [0.50, 0.80): 46 accts, 32.6% def")
ax1.axhspan(0.80, 1.0, color="#CCFBF1", alpha=0.55, label="Instant Approve (≥0.80: 134 accts, 8.2% def)")
ax1.axhline(0.50, color=SLATE, linestyle="--", lw=1.2)
ax1.axhline(0.80, color=TEAL, linestyle="--", lw=1.8)
ax1.scatter([0, math.log(0.8/0.2)], [0.50, 0.80], color=GOLD, ec=NAVY_DARK, s=85, zorder=5)
ax1.set_title("Logistic Sigmoid → Three Underwriting Lanes (n=250)", fontsize=11.0, fontweight="bold", color=NAVY)
ax1.set_xlabel("Linear Log-Odds Risk Score (z = wᵀx + b)", fontsize=9.5, color=SLATE)
ax1.set_ylabel("Predicted P(Good Account)", fontsize=9.5, color=SLATE)
ax1.legend(loc="lower right", fontsize=7.8, framealpha=0.95)
ax1.grid(linestyle="--", alpha=0.35)

cuts = np.linspace(0.50, 0.80, 7)
losses, brecs = [], []
for c in cuts:
    p_c = (y_prob_lr >= c).astype(int)
    tn_c, fp_c, fn_c, tp_c = confusion_matrix(y_test, p_c).ravel()
    losses.append((fp_c * 5000 + fn_c * 150) / 1e3)
    brecs.append(tn_c / (tn_c + fp_c) * 100)
ax2.plot(cuts, losses, marker="o", lw=2.5, ms=7, color=RED, label="Expected Loss ($K)")
for cx, lx in zip([0.50, 0.60, 0.70, 0.80], [losses[0], losses[2], losses[4], losses[6]]):
    ax2.text(cx, lx + 4.5, f"${lx:,.1f}K", ha="center", fontweight="bold", fontsize=8.8, color=RED, parse_math=False)
ax2.set_ylabel("Expected Loss ($K per 250 Accts)", color=RED, fontweight="bold", fontsize=9.5)
ax2.set_xlim(0.47, 0.83)
ax2.set_xlabel("P(Good) Approval Cutoff Threshold", fontsize=9.5, color=SLATE)
ax2.set_ylim(45, 165)
ax2.tick_params(axis="y", labelcolor=RED)
ax2_r = ax2.twinx()
ax2_r.plot(cuts, brecs, marker="s", linestyle="--", lw=2.3, ms=6.5, color=TEAL, label="Bad Recall (%)")
ax2_r.set_ylabel("Defaulter Capture / Bad Recall (%)", color=TEAL, fontweight="bold", fontsize=9.5)
ax2_r.set_ylim(55, 96)
ax2_r.tick_params(axis="y", labelcolor=TEAL)
l1, lb1 = ax2.get_legend_handles_labels(); l2, lb2 = ax2_r.get_legend_handles_labels()
ax2.legend(l1 + l2, lb1 + lb2, loc="upper center", fontsize=8.3)
ax2.grid(linestyle="--", alpha=0.35)
ax2.set_title(f"Asymmetric P&L: Loss ${losses[0]:.1f}K → ${losses[-1]:.1f}K (-{(1-losses[-1]/losses[0])*100:.1f}%)", fontsize=11.0, fontweight="bold", color=NAVY, parse_math=False)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod6_sigmoid_and_pnl.png", dpi=220, facecolor="white")
plt.close(fig)

# 2. Confusion Matrices 0.50 vs 0.80
fig, axes = plt.subplots(1, 2, figsize=(12.0, 4.7), dpi=220)
for ax, thr, title_tag in [
    (axes[0], 0.50, "Default Policy Cutoff (p ≥ 0.50)"),
    (axes[1], 0.80, "Cost-Optimal CRO Cutoff (p ≥ 0.80)"),
]:
    preds = (y_prob_lr >= thr).astype(int)
    cm = confusion_matrix(y_test, preds)
    tn, fp, fn, tp = cm.ravel()
    loss_v = fp * 5000 + fn * 150
    acc_v = (tn + tp) / len(y_test) * 100
    labels_txt = np.array([
        [f"TN = {tn}\nCatch Bad ($0)", f"FP = {fp}\nMissed Bad (-${fp*5000:,})"],
        [f"FN = {fn}\nDecline Good (-${fn*150:,})", f"TP = {tp}\nApprove Good (+Margin)"],
    ])
    sns.heatmap(cm, annot=labels_txt, fmt="", cmap="Blues" if thr == 0.80 else "OrRd",
                cbar=False, linewidths=1.5, linecolor="white", ax=ax, annot_kws={"size": 9.8, "weight": "bold"})
    ax.set_xticklabels(["Pred Bad (0)", "Pred Good (1)"], fontweight="bold", fontsize=9.5)
    ax.set_yticklabels(["Actual Bad (0)", "Actual Good (1)"], fontweight="bold", fontsize=9.5, va="center")
    ax.set_title(f"{title_tag}\nAcc = {acc_v:.1f}% | Bad Rec = {tn/(tn+fp)*100:.1f}% | Loss = ${loss_v:,}", fontsize=10.5, fontweight="bold", color=NAVY if thr == 0.80 else RED, parse_math=False)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod6_confusion_matrices.png", dpi=220, facecolor="white")
plt.close(fig)

# 3. Gini vs Entropy Curves & RF Feature Importances
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.6), dpi=220)
p_grid = np.linspace(0.001, 0.999, 300)
gini = 2 * p_grid * (1 - p_grid)
entropy = -(p_grid * np.log2(p_grid) + (1 - p_grid) * np.log2(1 - p_grid))
ax1.plot(p_grid, entropy, lw=2.5, color=NAVY, label="Entropy H(p) [max 1.0]")
ax1.plot(p_grid, gini, lw=2.5, color=TEAL, label="Gini Impurity 2p(1-p) [max 0.5]")
ax1.plot(p_grid, gini * 2, lw=1.6, linestyle="--", color=GOLD, label="2× Scaled Gini (Near-Identical Shape)")
ax1.axvline(0.5, color="#94A3B8", linestyle=":", lw=1.2)
ax1.set_title("Split Impurity Functions: Gini vs. Entropy Shape Parity", fontsize=11.0, fontweight="bold", color=NAVY)
ax1.set_xlabel("Proportion of Good Accounts (p)", fontsize=9.5, color=SLATE)
ax1.set_ylabel("Node Impurity Measure", fontsize=9.5, color=SLATE)
ax1.legend(loc="lower center", fontsize=8.3)
ax1.grid(linestyle="--", alpha=0.35)

rf_imp = pd.Series(rf_model.feature_importances_, index=X.columns).sort_values(ascending=True).tail(8)
y_rf = np.arange(len(rf_imp))
rf_cols = [RED if "util" in k or "late" in k else (GOLD if "limit" in k or "income" in k else TEAL) for k in rf_imp.index]
ax2.barh(y_rf, rf_imp.values * 100, height=0.60, color=rf_cols, edgecolor=NAVY_DARK, lw=0.5)
for i, v in enumerate(rf_imp.values * 100):
    ax2.text(v + 0.5, i, f"{v:.1f}%", va="center", fontsize=8.8, fontweight="bold", color=NAVY_DARK)
ax2.set_yticks(y_rf); ax2.set_yticklabels(rf_imp.index, fontsize=8.8, fontweight="bold")
ax2.set_xlim(0, 36.5)
ax2.set_xlabel("Gini Impurity Reduction Importance (%)", fontsize=9.5, color=SLATE)
ax2.grid(axis="x", linestyle="--", alpha=0.35)
ax2.set_title("Random Forest (200 Trees) Top Default Drivers (NB06)", fontsize=11.0, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod6_gini_and_rf_importance.png", dpi=220, facecolor="white")
plt.close(fig)

# 4. Overfitting Shock (Train vs Test Accuracy & ROC-AUC)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
short_names = [
    "LogReg\n(Linear)",
    f"Unpruned DT\n(d={dt_overfit.get_depth()}, {dt_overfit.get_n_leaves()} lvs)",
    f"Tuned DT\n(d={dt_tuned.get_depth()}, {dt_tuned.get_n_leaves()} lvs)",
    "Random Forest\n(200 Trees)",
]
x_m = np.arange(4); wm = 0.36
tr_accs = clf_bench["Train_Acc"].values * 100
te_accs = clf_bench["Test_Acc"].values * 100
ax1.bar(x_m - wm/2, tr_accs, width=wm, color=NAVY, label="Train Accuracy (%)")
ax1.bar(x_m + wm/2, te_accs, width=wm, color=TEAL, label="Holdout Test Accuracy (%)")
for i in range(4):
    ax1.text(x_m[i] - wm/2, tr_accs[i] + 1.2, f"{tr_accs[i]:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY)
    ax1.text(x_m[i] + wm/2, te_accs[i] + 1.2, f"{te_accs[i]:.1f}%", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=RED if i == 1 else TEAL)
ax1.annotate("High-Variance Collapse!\n-31.2 pts (100% → 68.8%)", xy=(1 + wm/2, te_accs[1] + 2), xytext=(1.1, 45),
             fontsize=8.5, fontweight="bold", color=RED, bbox=dict(boxstyle="round,pad=0.25", fc="#FEF2F2", ec=RED),
             arrowprops=dict(arrowstyle="->", color=RED, lw=1.4))
ax1.set_xticks(x_m); ax1.set_xticklabels(short_names, fontsize=8.8, fontweight="bold")
ax1.set_ylim(30, 114); ax1.set_ylabel("Accuracy (%)", fontsize=9.5, color=SLATE)
ax1.legend(loc="lower right", fontsize=8.2); ax1.grid(axis="y", linestyle="--", alpha=0.35)
ax1.set_title("Overfitting Diagnosis: Train Memorization vs. Holdout", fontsize=11.0, fontweight="bold", color=NAVY)

aucs = clf_bench["ROC_AUC"].values
auc_cols = [GOLD, RED, TEAL, NAVY]
ax2.bar(x_m, aucs, width=0.52, color=auc_cols, edgecolor=NAVY_DARK, lw=0.7)
for i, a in enumerate(aucs):
    ax2.text(i, a + 0.015, f"{a:.4f}", ha="center", va="bottom", fontsize=9.6, fontweight="bold", color=RED if i == 1 else NAVY_DARK)
ax2.set_xticks(x_m); ax2.set_xticklabels(short_names, fontsize=8.8, fontweight="bold")
ax2.set_ylim(0.50, 0.96); ax2.set_ylabel("Holdout ROC-AUC (n=250)", fontsize=9.5, color=SLATE)
ax2.grid(axis="y", linestyle="--", alpha=0.35)
ax2.set_title("Threshold-Free Ranking: LogReg Wins AUC = 0.8478", fontsize=11.0, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod6_overfitting_shock.png", dpi=220, facecolor="white")
plt.close(fig)

# 5. Prior-Odds Recalibration (69.2/30.8 Lab -> 95/5 & 96.8/3.2 Real Portfolio)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)
p_lab = float(y_train.mean())
lo_raw = np.log(np.clip(y_prob_lr, 1e-9, 1 - 1e-9) / np.clip(1 - y_prob_lr, 1e-9, 1.0))
delta_95 = math.log((0.95 / 0.05) / (p_lab / (1 - p_lab)))
p_95 = 1.0 / (1.0 + np.exp(-(lo_raw + delta_95)))

sns.kdeplot(y_prob_lr, fill=True, color=RED, alpha=0.32, lw=2.2, label=f"Raw 69.2/30.8 Lab (Med={np.median(y_prob_lr):.3f})", ax=ax1, clip=(0, 1))
sns.kdeplot(p_95, fill=True, color=TEAL, alpha=0.38, lw=2.2, label=f"Calibrated 95/5 Book (Med={np.median(p_95):.3f})", ax=ax1, clip=(0, 1))
ax1.axvline(0.9709, color=NAVY, linestyle="--", lw=1.6, label="Bayes Breakeven P(Good)=97.09%")
ax1.set_title("Prior-Odds Intercept Shift: Δ = +2.1350 (ROC-AUC 0.8478 Fixed)", fontsize=10.4, fontweight="bold", color=NAVY)
ax1.set_xlabel("Predicted Probability P(Good Account)", fontsize=9.5, color=SLATE)
ax1.set_ylabel("Density", fontsize=9.5, color=SLATE)
ax1.legend(loc="upper left", fontsize=7.9); ax1.grid(linestyle="--", alpha=0.35)

# Right: Brier Calibration Error Across Models
b_models = ["Unpruned DT\n(d=15, 129 lvs)", "Tuned DT\n(d=4, 12 lvs)", "Random Forest\n(200 Trees)", "LogReg\n(SR 11-7 Champ)"]
b_vals = clf_bench.iloc[[1, 2, 3, 0]]["Brier"].values
b_cols = [RED, GOLD, "#2B3990", TEAL]
ax2.bar(np.arange(4), b_vals, width=0.52, color=b_cols, edgecolor=NAVY_DARK, lw=0.7)
for i, v in enumerate(b_vals):
    ax2.text(i, v + 0.008, f"{v:.4f}", ha="center", va="bottom", fontsize=9.5, fontweight="bold", color=TEAL if i == 3 else NAVY_DARK)
ax2.set_xticks(np.arange(4)); ax2.set_xticklabels(b_models, fontsize=8.8, fontweight="bold")
ax2.set_ylim(0, 0.36); ax2.set_ylabel("Brier Calibration Score (Lower = Better)", fontsize=9.5, color=SLATE)
ax2.grid(axis="y", linestyle="--", alpha=0.35)
ax2.set_title("Probability Calibration Audit: LogReg Brier = 0.1367 (Best)", fontsize=10.8, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod6_prior_recalibration.png", dpi=220, facecolor="white")
plt.close(fig)

print("Generated Mod6 Set B charts:", sorted(os.listdir(OUT_DIR)))
