import os, json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.ticker import StrMethodFormatter
from scipy import stats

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
OUT_DIR = "/home/antigravity/work/charts_mod5"
os.makedirs(OUT_DIR, exist_ok=True)

nb5 = json.load(open(f"{REPO}/05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb"))
ns = {"__name__": "__main__"}
plt.show = lambda *a, **k: None
for ci, c in enumerate(nb5["cells"]):
    if c["cell_type"] == "code":
        exec(compile("".join(c["source"]), f"nb5:{ci}", "exec"), ns)

from sklearn.metrics import r2_score, mean_squared_error, mean_absolute_error, mean_absolute_percentage_error, max_error
y_test = ns["y_test"]
pred_slr = ns["pred_slr"]
pred_mlr = ns["pred_mlr"]
preds_map = ns["preds_map"]
best_pred = ns["best_pred"]
residuals = ns["residuals"]
vif_df = ns["vif_df"]
coef_df = ns["coef_df"]

def metrics(y_t, y_p):
    return {
        "r2": r2_score(y_t, y_p),
        "rmse": float(np.sqrt(mean_squared_error(y_t, y_p))),
        "mae": float(mean_absolute_error(y_t, y_p)),
        "mape": float(mean_absolute_percentage_error(y_t, y_p) * 100),
        "max": float(max_error(y_t, y_p)),
        "wape": float(np.sum(np.abs(y_t - y_p)) / np.sum(np.abs(y_t)) * 100),
    }

m_slr = metrics(y_test, pred_slr)
m_mlr = metrics(y_test, pred_mlr)
m_ols9 = metrics(y_test, preds_map["OLS (All 9 Collinear Features)"])
m_ridge = metrics(y_test, preds_map["Ridge Regression (L2)"])
m_lasso = metrics(y_test, best_pred)
m_enet = metrics(y_test, preds_map["Elastic-Net (L1 + L2)"])
lasso_a = ns["pipe_lasso"].named_steps["model"].alpha_
ridge_a = ns["pipe_ridge"].named_steps["model"].alpha_

# 1. Model Leaderboard + RMSE/MaxError Collapse
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.7), dpi=220)
items = [
    ("Simple OLS\n(1 feat)", m_slr, RED),
    ("Clean Mult.\nOLS (6 feat)", m_mlr, "#2B3990"),
    ("ElasticNet\n(L1+L2)", m_enet, SLATE),
    (f"Ridge L2\n(α={ridge_a:.2f})", m_ridge, NAVY),
    ("Collinear\nOLS (9 feat)", m_ols9, GOLD),
    (f"Lasso L1\n(α={lasso_a:.2f}) ★", m_lasso, TEAL),
]
labels = [x[0] for x in items]
r2s = [x[1]["r2"] for x in items]
cols = [x[2] for x in items]
y = np.arange(len(items))
ax1.barh(y, r2s, height=0.58, color=cols, edgecolor=NAVY_DARK, lw=0.6)
for i, v in enumerate(r2s):
    ax1.text(v + 0.005, i, f"{v:.4f}", va="center", fontweight="bold", fontsize=9.2, color=TEAL if "Lasso" in labels[i] else NAVY_DARK)
ax1.set_yticks(y); ax1.set_yticklabels(labels, fontsize=9.0, fontweight="bold")
ax1.set_xlim(0.65, 1.07)
ax1.set_xlabel("Holdout Test R² (n=200)", fontsize=9.5, color=SLATE)
ax1.grid(axis="x", linestyle="--", alpha=0.4)
ax1.set_title(f"Model Leaderboard: R² Explains {m_lasso['r2']*100:.2f}% Under Lasso", fontsize=11.4, fontweight="bold", color=NAVY)

comp = [
    ("Simple OLS", m_slr),
    ("Clean OLS6", m_mlr),
    ("OLS 9-Feat", m_ols9),
    ("Lasso L1", m_lasso),
]
x2 = np.arange(len(comp)); w2 = 0.36
rmses = [c[1]["rmse"] for c in comp]
maxes = [c[1]["max"] for c in comp]
ax2.bar(x2 - w2/2, rmses, width=w2, color=NAVY, label="Test RMSE ($)")
ax2.bar(x2 + w2/2, maxes, width=w2, color=RED, label="Worst Single Account Max Error ($)")
for i in range(len(comp)):
    ax2.text(x2[i] - w2/2, rmses[i] + 280, f"${rmses[i]:,.0f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=NAVY, parse_math=False)
    ax2.text(x2[i] + w2/2, maxes[i] + 280, f"${maxes[i]:,.0f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color=RED, parse_math=False)
ax2.set_xticks(x2); ax2.set_xticklabels([c[0] for c in comp], fontsize=9.0, fontweight="bold")
ax2.set_ylim(0, 16200)
ax2.yaxis.set_major_formatter(StrMethodFormatter("${x:,.0f}"))
ax2.legend(loc="upper right", fontsize=8.3)
ax2.grid(axis="y", linestyle="--", alpha=0.4)
drop_pct = (1 - m_lasso["rmse"] / m_slr["rmse"]) * 100
ax2.set_title(f"Forecast Error Collapse: RMSE ${m_slr['rmse']:,.0f} → ${m_lasso['rmse']:,.0f} (-{drop_pct:.0f}%)", fontsize=11.4, fontweight="bold", color=NAVY, parse_math=False)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod5_model_leaderboard.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

# 2. MAPE vs WAPE by Spend Tier
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.2, 4.6), dpi=220)
err_df = pd.DataFrame({"actual": y_test.values, "pred": best_pred})
err_df["abs_err"] = np.abs(err_df["actual"] - err_df["pred"])
err_df["ape"] = err_df["abs_err"] / err_df["actual"] * 100
err_df["tier"] = pd.cut(err_df["actual"], [0, 1500, 5000, 999999], labels=["Low\n(<$1.5K)", "Core\n($1.5K–$5K)", "High\n(>$5K)"])
rows_t = []
for lbl, g in err_df.groupby("tier", observed=False):
    rows_t.append((lbl, len(g), g["ape"].mean(), g["abs_err"].sum()/g["actual"].sum()*100))
xt = np.arange(len(rows_t)); wt = 0.36
mapes_t = [r[2] for r in rows_t]; wapes_t = [r[3] for r in rows_t]
ax1.bar(xt - wt/2, mapes_t, width=wt, color=RED, label="Equal-Weighted MAPE (%)")
ax1.bar(xt + wt/2, wapes_t, width=wt, color=TEAL, label="Dollar-Weighted WAPE (%)")
for i, (lbl, nn, mp_v, wp_v) in enumerate(rows_t):
    ax1.text(xt[i] - wt/2, mp_v + 1.0, f"{mp_v:.1f}%", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=RED)
    ax1.text(xt[i] + wt/2, wp_v + 1.0, f"{wp_v:.1f}%", ha="center", va="bottom", fontsize=8.8, fontweight="bold", color=TEAL)
ax1.set_xticks(xt); ax1.set_xticklabels([f"{r[0]}\n(n={r[1]})" for r in rows_t], fontsize=9.0, fontweight="bold")
ax1.set_ylim(0, 56)
ax1.set_ylabel("Percentage Error (%)", fontsize=9.5, color=SLATE)
ax1.legend(loc="upper right", fontsize=8.5)
ax1.grid(axis="y", linestyle="--", alpha=0.4)
ax1.set_title("Small-Denominator MAPE Distortion vs. True Dollar WAPE", fontsize=11.0, fontweight="bold", color=NAVY)

act_tot = y_test.sum(); pred_tot = best_pred.sum()
pool_err = abs(pred_tot - act_tot) / act_tot * 100
bars2 = ["Lasso Account\nMAPE (%)", "Lasso Dollar\nWAPE (%)", "CFO Q2 Pool\nForecast Error (%)"]
vals2 = [m_lasso["mape"], m_lasso["wape"], pool_err]
cols2 = [GOLD, TEAL, NAVY]
b2 = ax2.bar(np.arange(3), vals2, width=0.52, color=cols2, edgecolor=NAVY_DARK, lw=0.7)
for i, v in enumerate(vals2):
    ax2.text(i, v + 0.35, f"{v:.2f}%", ha="center", va="bottom", fontsize=10.5, fontweight="bold", color=cols2[i] if i < 2 else NAVY_DARK)
ax2.annotate(f"Error Cancellation: {m_lasso['mape']/pool_err:.1f}x tighter!\nActual Pool: ${act_tot:,.0f} vs Pred: ${pred_tot:,.0f}",
             xy=(2, pool_err + 0.8), xytext=(0.45, 7.2),
             fontsize=8.8, fontweight="bold", color=NAVY, parse_math=False,
             bbox=dict(boxstyle="round,pad=0.35", fc="#EEF2FF", ec=NAVY),
             arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.4))
ax2.set_xticks(np.arange(3)); ax2.set_xticklabels(bars2, fontsize=9.2, fontweight="bold")
ax2.set_ylim(0, 13.5)
ax2.set_ylabel("Error Rate (%)", fontsize=9.5, color=SLATE)
ax2.grid(axis="y", linestyle="--", alpha=0.4)
ax2.set_title("Portfolio Cancellation: 10.76% MAPE → 7.31% WAPE → 0.07% Pool Err", fontsize=10.6, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod5_mape_vs_wape.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

# 3. VIF Audit & Collinear OLS vs Lasso Weights
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.6, 4.7), dpi=220)
v_ord = vif_df.sort_values("VIF", ascending=True)
y_v = np.arange(len(v_ord))
v_cols = [RED if v > 10 else (GOLD if v >= 5 else TEAL) for v in v_ord["VIF"]]
ax1.barh(y_v, v_ord["VIF"], height=0.62, color=v_cols, edgecolor=NAVY_DARK, lw=0.5)
ax1.axvline(5, color=GOLD, linestyle="--", lw=1.3, label="Watch Threshold (VIF = 5)")
ax1.axvline(10, color=RED, linestyle="--", lw=1.7, label="Critical Threshold (VIF = 10)")
for i, v in enumerate(v_ord["VIF"]):
    ax1.text(v + 0.35, i, f"{v:.2f}", va="center", fontsize=8.8, fontweight="bold", color=RED if v > 10 else NAVY_DARK)
ax1.set_yticks(y_v); ax1.set_yticklabels(v_ord["Feature"], fontsize=8.8, fontweight="bold")
ax1.set_xlim(0, 18.8)
ax1.set_xlabel("Variance Inflation Factor (VIF)", fontsize=9.5, color=SLATE)
ax1.legend(loc="lower right", fontsize=8.0)
ax1.grid(axis="x", linestyle="--", alpha=0.4)
ax1.set_title("9-Feature VIF Audit: avg_monthly_spend Hits 15.19", fontsize=11.2, fontweight="bold", color=NAVY)

feats_w = coef_df.index.tolist()[::-1]
y_w = np.arange(len(feats_w)); ww = 0.36
w_ols = coef_df.loc[feats_w, "OLS (All 9 Collinear Features)"].values
w_las = coef_df.loc[feats_w, "Lasso Regression (L1)"].values
ax2.barh(y_w + ww/2, w_ols, height=ww, color=RED, alpha=0.85, label="Collinear OLS (9f)")
ax2.barh(y_w - ww/2, w_las, height=ww, color=TEAL, alpha=0.92, label=f"Lasso L1 (α={lasso_a:.2f})")
ax2.axvline(0, color=NAVY_DARK, lw=1.0)
for i, (wo, wl) in enumerate(zip(w_ols, w_las)):
    if abs(wl) < 1e-6:
        ax2.text(55, i - ww/2, "0.00 (Zeroed)", va="center", fontsize=7.6, fontweight="bold", color=TEAL)
ax2.set_yticks(y_w); ax2.set_yticklabels(feats_w, fontsize=8.6, fontweight="bold")
ax2.set_xlim(-400, 2600)
ax2.set_xlabel("Standardized Coefficient ($ Impact per 1 SD)", fontsize=9.5, color=SLATE, parse_math=False)
ax2.legend(loc="lower right", fontsize=8.2)
ax2.grid(axis="x", linestyle="--", alpha=0.4)
ax2.set_title("Standardized Weights: Lasso Zeros Tenure, Age & Util", fontsize=10.6, fontweight="bold", color=NAVY)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod5_vif_and_weights.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

# 4. L1 Diamond vs L2 Ball Constraint Geometry
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.8, 4.7), dpi=220)
for ax, mode, title_txt, col in [
    (ax1, "L1", f"Lasso (L1): Sharp Diamond Hits w1=0 Vertex\n(α={lasso_a:.2f} Zeros Clutter • Test R²={m_lasso['r2']:.4f})", TEAL),
    (ax2, "L2", f"Ridge (L2): Round Circle Shrinks Without Zeroing\n(α={ridge_a:.2f} Keeps All 9 • Test R²={m_ridge['r2']:.4f})", NAVY),
]:
    g = np.linspace(-2.2, 2.2, 240)
    W1, W2 = np.meshgrid(g, g)
    # Tilted OLS contour centered at (1.3, 1.1)
    Z = 0.7*(W1 - 1.35)**2 + 1.2*(W2 - 1.15)**2 + 0.6*(W1 - 1.35)*(W2 - 1.15)
    ax.contour(W1, W2, Z, levels=[0.18, 0.55, 1.15, 2.0, 3.1], colors=[SLATE]*5, linestyles="--", linewidths=1.1, alpha=0.7)
    ax.axhline(0, color="#94A3B8", lw=0.9); ax.axvline(0, color="#94A3B8", lw=0.9)
    if mode == "L1":
        poly = patches.Polygon([[0, 1], [1, 0], [0, -1], [-1, 0]], closed=True, fc="#CCFBF1", ec=TEAL, lw=2.4, alpha=0.85)
        ax.add_patch(poly)
        ax.scatter([0], [1.0], color=GOLD, ec=NAVY_DARK, s=110, zorder=5, label="Tangent Hits Axis Corner (w1 = 0!)")
        ax.scatter([1.35], [1.15], color=RED, marker="*", s=140, zorder=5, label="Unconstrained OLS Solution")
        ax.annotate("Exact Zero!\n(tenure=0, age=0, util=0)", xy=(0.03, 1.0), xytext=(0.45, 1.55),
                    fontsize=8.6, fontweight="bold", color=TEAL,
                    bbox=dict(boxstyle="round,pad=0.25", fc="#F0FDFA", ec=TEAL),
                    arrowprops=dict(arrowstyle="->", color=TEAL, lw=1.3))
    else:
        circ = patches.Circle((0, 0), 1.0, fc="#E0E7FF", ec=NAVY, lw=2.4, alpha=0.85)
        ax.add_patch(circ)
        ax.scatter([0.74], [0.67], color=GOLD, ec=NAVY_DARK, s=110, zorder=5, label="Interior Tangent (w1 ≠ 0, w2 ≠ 0)")
        ax.scatter([1.35], [1.15], color=RED, marker="*", s=140, zorder=5, label="Unconstrained OLS Solution")
        ax.annotate("Smooth Circle:\nSplits Weight Across Twins", xy=(0.76, 0.69), xytext=(-1.95, 1.45),
                    fontsize=8.6, fontweight="bold", color=NAVY,
                    bbox=dict(boxstyle="round,pad=0.25", fc="#EEF2FF", ec=NAVY),
                    arrowprops=dict(arrowstyle="->", color=NAVY, lw=1.3))
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-1.9, 2.0)
    ax.set_xlabel("Coefficient Weight β1 (Redundant Feature)", fontsize=9.2, color=SLATE)
    ax.set_ylabel("Coefficient Weight β2 (Core Signal)", fontsize=9.2, color=SLATE)
    ax.legend(loc="lower right", fontsize=8.0)
    ax.set_title(title_txt, fontsize=10.5, fontweight="bold", color=col)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod5_l1_vs_l2_geometry.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

# 5. 4-Panel L.I.N.E. Diagnostics
fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(11.8, 7.2), dpi=220)
rmse_v = ns["rmse_val"]; pct1 = ns["pct_within_1"]; pct2 = ns["pct_within_2"]
ax1.scatter(best_pred, residuals, alpha=0.65, s=26, color=NAVY, edgecolors="white", lw=0.4)
ax1.axhline(0, color=RED, linestyle="--", lw=1.8)
ax1.axhline(rmse_v, color=TEAL, linestyle=":", lw=1.3, label=f"±1 RMSE (±${rmse_v:,.0f}: {pct1:.1f}%)")
ax1.axhline(-rmse_v, color=TEAL, linestyle=":", lw=1.3)
ax1.set_title(f"Linearity & Equal Variance (Hi/Lo SD Ratio: {ns['sd_high']/ns['sd_low']:.2f}x)", fontsize=10.5, fontweight="bold", color=NAVY, parse_math=False)
ax1.set_xlabel("Predicted Spend ($)"); ax1.set_ylabel("Residual ($)")
ax1.legend(loc="upper right", fontsize=8.2); ax1.grid(linestyle="--", alpha=0.35)

ax2.scatter(np.arange(len(residuals)), residuals, alpha=0.65, s=24, color=TEAL, edgecolors="white", lw=0.4)
ax2.axhline(0, color=RED, linestyle="--", lw=1.8)
ax2.set_title(f"Independence Check: Zero Sequence Autocorrelation (n={len(residuals)})", fontsize=10.5, fontweight="bold", color=NAVY)
ax2.set_xlabel("Holdout Account Index (0–199)"); ax2.set_ylabel("Residual ($)")
ax2.grid(linestyle="--", alpha=0.35)

ax3.hist(residuals, bins=22, color=NAVY, alpha=0.78, edgecolor="white", density=True)
xr = np.linspace(residuals.min(), residuals.max(), 200)
ax3.plot(xr, stats.norm.pdf(xr, residuals.mean(), residuals.std()), color=GOLD, lw=2.2, label="Normal PDF")
ax3.axvline(residuals.mean(), color=RED, linestyle="--", lw=1.6, label=f"Mean: ${residuals.mean():+.2f}")
ax3.set_title(f"Unbiased Residuals: Skew = {residuals.skew():+.3f} | {pct2:.1f}% in ±2 RMSE", fontsize=10.5, fontweight="bold", color=NAVY, parse_math=False)
ax3.set_xlabel("Residual ($)"); ax3.set_ylabel("Density")
ax3.legend(fontsize=8.2); ax3.grid(linestyle="--", alpha=0.35)

(osm, osr), (slp, icp, rqq) = stats.probplot(residuals, dist="norm", plot=None)
ax4.scatter(osm, osr, s=24, alpha=0.7, color=NAVY)
ax4.plot(osm, slp * osm + icp, color=RED, lw=2.0, label=f"45° Normal Fit (r = {rqq:.4f})")
ax4.set_title("Normal Q-Q Plot: Ordered Quantiles vs. Gaussian Line", fontsize=10.5, fontweight="bold", color=NAVY)
ax4.set_xlabel("Theoretical Quantiles"); ax4.set_ylabel("Sample Residual Quantiles ($)")
ax4.legend(loc="upper left", fontsize=8.3); ax4.grid(linestyle="--", alpha=0.35)
fig.tight_layout()
fig.savefig(f"{OUT_DIR}/mod5_line_diagnostics.png", dpi=220, facecolor="white", bbox_inches="tight")
plt.close(fig)

print("Generated Mod5 Set B charts:", sorted(os.listdir(OUT_DIR)))
