#!/usr/bin/env python3
"""
Reconcile all remaining .docx files onto canonical Set B + NovaPay branding:
- Regenerate crisp 220-DPI NovaPay diagrams for Phase1_Ch0_Ch1 (Figs 0.1, 0.2, 1.1, 1.2)
  and Phase2_Ch2 (Fig 2.3), and swap all stale/Visa media blobs across Phase1/2 Textbooks,
  Phase1/2 Playbooks, Master Instructor Binder, and Mod7 Capstone Brief & Rubric.
- Update text/metrics across Master_Instructor_Binder, Onboarding_Troubleshooting_Kit,
  Mod7_Capstone_Brief_Rubric, and Phase1..7 Facilitator Playbooks.
- Embed 2 module visual anchors into Phase3..7 Facilitator Playbooks if not already embedded.
"""

import os
import re
import sys
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from docx import Document

sys.path.insert(0, "/home/antigravity/work")
import docx_theme as T

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
WORK = "/home/antigravity/work"
CHARTS_P12 = os.path.join(WORK, "charts_p12")
os.makedirs(CHARTS_P12, exist_ok=True)

NAVY = "#1E2761"
BLUE = "#2B3A8C"
GOLD = "#E5A100"
TEAL = "#008080"
RED = "#C0392B"
PURPLE = "#6A329F"
SLATE = "#3B4A5A"
MUTED = "#5F6B7A"
BG_LIGHT = "#F4F6FA"
CREAM = "#FFFBEB"

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "#CBD5E1"


def load_seed42():
    nb01_dir = os.path.join(REPO, "01_Mod1_Foundations_And_Economics")
    sys.path.insert(0, nb01_dir)
    import nbformat
    nb = nbformat.read(os.path.join(nb01_dir, "01_Intro_NovaPay_Apex_Blueprint.ipynb"), as_version=4)
    ns = {}
    for cell in nb.cells:
        if cell.cell_type == "code" and "def load_novapay_apex_data" in cell.source:
            exec(cell.source, ns)
            break
    return ns["load_novapay_apex_data"](seed=42)


def draw_rounded_box(ax, x, y, w, h, fc, ec, lw=2.0, radius=0.018):
    box = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw,
    )
    ax.add_patch(box)


def build_p12_diagrams():
    ch, _, _, mp = load_seed42()

    # 1. Fig 0.1 Four-Party Payment Ecosystem (NovaPay)
    fig, ax = plt.subplots(figsize=(11.5, 5.1), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.text(0.5, 0.94, "NovaPay × Apex National Bank: Four-Party Payment Ecosystem & Analytics Touchpoints",
            ha="center", va="center", fontsize=14, fontweight="bold", color=NAVY)

    # Top row: Cardholder, NovaPay Network, Apex Bank
    draw_rounded_box(ax, 0.02, 0.44, 0.24, 0.40, BG_LIGHT, NAVY, lw=2.0)
    ax.text(0.14, 0.77, "1. CARDHOLDER", ha="center", va="center", fontsize=11.5, fontweight="bold", color=NAVY)
    ax.text(0.14, 0.60, "1,000 Apex–NovaPay Accounts\n4 Behavioral Personas\nSpend, Utilization & Pay\nBehavior (Modules 3, 7)",
            ha="center", va="center", fontsize=9.8, color="#1F2937", linespacing=1.45)

    draw_rounded_box(ax, 0.36, 0.44, 0.29, 0.40, NAVY, GOLD, lw=2.2)
    ax.text(0.505, 0.77, "NOVAPAY PAYMENT NETWORK", ha="center", va="center", fontsize=11.5, fontweight="bold", color="#FFD147")
    ax.text(0.505, 0.60, "Global Routing, Tokenization\n& Network Analytics Hub\nInterchange Pool (~1.85%)\nCross-Border & Spend Trends",
            ha="center", va="center", fontsize=9.8, color="white", linespacing=1.45)

    draw_rounded_box(ax, 0.75, 0.44, 0.23, 0.40, TEAL, "#005E5E", lw=2.0)
    ax.text(0.865, 0.77, "3. APEX NATIONAL BANK", ha="center", va="center", fontsize=11.5, fontweight="bold", color="white")
    ax.text(0.865, 0.60, "Single Issuing Bank Partner\nCredit Limit & Underwriting\nDefault Risk (GoodBad)\nBalances & Retention (Mod 4–6)",
            ha="center", va="center", fontsize=9.8, color="white", linespacing=1.45)

    # Bottom row: Merchants & Value Engine
    draw_rounded_box(ax, 0.02, 0.04, 0.41, 0.32, CREAM, GOLD, lw=2.0)
    ax.text(0.225, 0.29, "2. MERCHANTS & ACQUIRING BANKS", ha="center", va="center", fontsize=11.2, fontweight="bold", color=NAVY)
    ax.text(0.225, 0.16, "6,000 Transactions Across 6 Categories:\nGroceries • Dining • E-Commerce • Travel • Fuel • Luxury\nAuth Channels: Contactless (48%), E-Com Token (30%), Chip (22%)",
            ha="center", va="center", fontsize=9.5, color="#1F2937", linespacing=1.45)

    draw_rounded_box(ax, 0.52, 0.04, 0.46, 0.32, "#EFF6FF", NAVY, lw=2.0)
    ax.text(0.75, 0.29, "JOINT ANALYTICS & AI VALUE ENGINE (MODULES 1–7)", ha="center", va="center", fontsize=11.2, fontweight="bold", color=NAVY)
    ax.text(0.75, 0.16, "• Pillar 1 (Spend Growth): Predict next_quarter_spend (Regression)\n• Pillar 2 (Loss Prevention): Predict GoodBad default risk (Classification)\n• Pillar 3 (Personalization): Discover Cardholder Personas (Clustering)",
            ha="center", va="center", fontsize=9.5, color="#1F2937", linespacing=1.45)

    # Arrows
    ax.annotate("", xy=(0.36, 0.65), xytext=(0.26, 0.65), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.2))
    ax.text(0.31, 0.69, "Auth & Spend", ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY)
    ax.annotate("", xy=(0.75, 0.65), xytext=(0.65, 0.65), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.2))
    ax.text(0.70, 0.69, "Settlement &\nRisk Signals", ha="center", va="bottom", fontsize=9, fontweight="bold", color=TEAL)
    ax.annotate("", xy=(0.14, 0.44), xytext=(0.14, 0.36), arrowprops=dict(arrowstyle="-|>", color="#B48300", lw=2.0))
    ax.annotate("", xy=(0.38, 0.44), xytext=(0.30, 0.36), arrowprops=dict(arrowstyle="-|>", color="#B48300", lw=2.0))
    ax.annotate("", xy=(0.70, 0.36), xytext=(0.56, 0.44), arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=2.0, ls="--"))
    ax.annotate("", xy=(0.81, 0.36), xytext=(0.84, 0.44), arrowprops=dict(arrowstyle="-|>", color=TEAL, lw=2.0, ls="--"))

    fig.tight_layout(pad=0.3)
    p01 = os.path.join(CHARTS_P12, "fig0_1_four_party.png")
    fig.savefig(p01, dpi=220, facecolor="white")
    plt.close(fig)

    # 2. Fig 0.2 Cloud Lab Architecture
    fig, ax = plt.subplots(figsize=(11.8, 4.7), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.text(0.5, 0.94, "End-to-End 7-Module Cloud Lab Architecture (16 Hours | Zero-Install Browser Execution)",
            ha="center", va="center", fontsize=13.8, fontweight="bold", color=NAVY)
    draw_rounded_box(ax, 0.02, 0.72, 0.96, 0.17, NAVY, GOLD, lw=2.0, radius=0.015)
    ax.text(0.5, 0.805, "SHARED DETERMINISTIC CLOUD DATA ENGINE: load_novapay_apex_data(seed=42)\ncardholders_df (1,000×16) | bureau_snapshot_df (1,000×6, 9 NaNs) | transactions_df (6,000×7) | monthly_portfolio_df (24×5)",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color="white", linespacing=1.4)

    mods = [
        ("MOD 01\n(1 Hr)", "Intro &\nCRISP-DM", "KPIs & Problem\nFraming", NAVY),
        ("MOD 02\n(4 Hrs)", "Python Stack\n& Viz", "NumPy, Pandas,\nMatplotlib/SNS", BLUE),
        ("MOD 03\n(1 Hr)", "Descriptive\nStatistics", "Central Tendency\nSpread & r", "#00695C"),
        ("MOD 04\n(2 Hrs)", "Diagnostic\nEDA & Prep", "NaN, Outliers,\nCross-Tab, Scale", TEAL),
        ("MOD 05\n(2 Hrs)", "Predictive:\nRegression", "OLS, WAPE,\nLasso/Ridge/EN", "#B38600"),
        ("MOD 06\n(4 Hrs)", "Predictive:\nClassification", "LogReg, Trees,\nRandom Forest", RED),
        ("MOD 07\n(2 Hrs)", "Clustering &\nProfiling", "K-Means, Ward,\nPersonas & PSI", PURPLE),
    ]
    w_box = 0.125
    gap = 0.012
    x0 = 0.022
    for idx, (hdr, title, sub, col) in enumerate(mods):
        x = x0 + idx * (w_box + gap)
        draw_rounded_box(ax, x, 0.24, w_box, 0.42, "white", col, lw=1.8, radius=0.014)
        draw_rounded_box(ax, x, 0.54, w_box, 0.12, col, col, lw=1.0, radius=0.014)
        ax.text(x + w_box / 2, 0.60, hdr, ha="center", va="center", fontsize=9.3, fontweight="bold", color="white")
        ax.text(x + w_box / 2, 0.44, title, ha="center", va="center", fontsize=9.2, fontweight="bold", color=col)
        ax.text(x + w_box / 2, 0.31, sub, ha="center", va="center", fontsize=8.4, color=SLATE)
        ax.annotate("", xy=(x + w_box / 2, 0.665), xytext=(x + w_box / 2, 0.72),
                    arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.5))

    draw_rounded_box(ax, 0.02, 0.04, 0.96, 0.15, CREAM, GOLD, lw=1.8, radius=0.015)
    ax.text(0.5, 0.115, "COMMERCIAL OUTCOMES FOR NOVAPAY & APEX NATIONAL BANK\nInterchange Spend Forecast (Mod 5)  •  Credit Default Early-Warning Engine (Mod 6)  •  4-Persona Targeted Rewards Strategy (Mod 7)",
            ha="center", va="center", fontsize=9.8, fontweight="bold", color=NAVY, linespacing=1.4)
    fig.tight_layout(pad=0.3)
    p02 = os.path.join(CHARTS_P12, "fig0_2_lab_arch.png")
    fig.savefig(p02, dpi=220, facecolor="white")
    plt.close(fig)

    # 3. Fig 1.1 Analytics Maturity Ladder & CRISP-DM
    fig, ax = plt.subplots(figsize=(11.8, 4.4), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.text(0.24, 0.94, "Analytics Maturity Ladder (NovaPay × Apex Bank)", ha="center", va="center", fontsize=12.5, fontweight="bold", color=NAVY)
    ax.text(0.75, 0.94, "CRISP-DM Iterative Methodology", ha="center", va="center", fontsize=12.5, fontweight="bold", color=NAVY)
    ax.text(0.11, 0.82, "Increasing Business Value\n& Analytical Complexity ↗", ha="center", va="center", fontsize=9, fontweight="bold", color=SLATE)

    ladder = [
        (0.02, 0.06, "1. DESCRIPTIVE", "'What happened?'\nPortfolio KPIs & Spend Trends\n(Modules 1–3)", "#5E6D7E"),
        (0.10, 0.28, "2. DIAGNOSTIC", "'Why did it happen?'\nEDA, Outliers & A34 Cross-Tab\n(Module 4)", TEAL),
        (0.18, 0.50, "3. PREDICTIVE", "'What will likely happen?'\nSpend Forecast & Default Risk\n(Modules 5–6)", NAVY),
        (0.26, 0.72, "4. PRESCRIPTIVE", "'What action should we take?'\nLimit Increases & Rewards\n(Module 7 + Business Policy)", "#B38600"),
    ]
    for lx, ly, ttl, desc, col in ladder:
        draw_rounded_box(ax, lx, ly, 0.21, 0.19, col, col, lw=1.2, radius=0.014)
        ax.text(lx + 0.105, ly + 0.145, ttl, ha="center", va="center", fontsize=9.2, fontweight="bold", color="white")
        ax.text(lx + 0.105, ly + 0.065, desc, ha="center", va="center", fontsize=8.0, color="white", linespacing=1.25)

    # Right side: CRISP-DM
    draw_rounded_box(ax, 0.67, 0.37, 0.16, 0.22, CREAM, GOLD, lw=2.0, radius=0.014)
    ax.text(0.75, 0.48, "NOVAPAY × APEX\nCARD DATA\n(Core Asset)", ha="center", va="center", fontsize=9.2, fontweight="bold", color=NAVY)
    crisp = [
        (0.675, 0.70, "1. Business\nUnderstanding\n(Mod 1)", NAVY),
        (0.84, 0.53, "2. Data\nUnderstanding\n(Mod 2–3)", BLUE),
        (0.84, 0.21, "3. Data\nPreparation\n(Mod 4)", TEAL),
        (0.675, 0.03, "4. Modeling\n(Mod 5–7)", "#B38600"),
        (0.515, 0.21, "5. Evaluation\n(WAPE/Recall/Sil.)", RED),
        (0.515, 0.53, "6. Deployment\n& Monitoring\n(Bank Ops)", PURPLE),
    ]
    for cx, cy, txt, col in crisp:
        draw_rounded_box(ax, cx, cy, 0.145, 0.19, col, col, lw=1.2, radius=0.014)
        ax.text(cx + 0.0725, cy + 0.095, txt, ha="center", va="center", fontsize=8.4, fontweight="bold", color="white")

    arrows = [
        ((0.82, 0.79), (0.87, 0.72)),
        ((0.91, 0.53), (0.91, 0.40)),
        ((0.87, 0.21), (0.82, 0.13)),
        ((0.675, 0.13), (0.63, 0.21)),
        ((0.588, 0.40), (0.588, 0.53)),
        ((0.63, 0.72), (0.675, 0.79)),
    ]
    for p_start, p_end in arrows:
        ax.annotate("", xy=p_end, xytext=p_start, arrowprops=dict(arrowstyle="-|>", color=SLATE, lw=1.8))

    fig.tight_layout(pad=0.3)
    p11 = os.path.join(CHARTS_P12, "fig1_1_maturity_crispdm.png")
    fig.savefig(p11, dpi=220, facecolor="white")
    plt.close(fig)

    # 4. Fig 1.2 24-Month Trend + Tier Spend vs Default Risk (live seed=42)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.2), dpi=220)
    dates = pd.to_datetime(mp["month"])
    ax1.plot(dates, mp["total_portfolio_spend"] / 1e6, marker="o", color=NAVY, linewidth=2.2, label="Monthly Spend ($M)")
    ax1.fill_between(dates, mp["total_portfolio_spend"] / 1e6, alpha=0.08, color=NAVY)
    ax1.set_title("Apex–NovaPay 24-Month Portfolio Spend Trend (Descriptive)", fontsize=10.8, fontweight="bold", color=NAVY)
    ax1.set_ylabel("Total Spend ($ Millions)", fontsize=9.5, color=SLATE)
    ax1.set_xlabel("Month", fontsize=9.5, color=SLATE)
    ax1.set_ylim(0, 4.5)
    ax1.grid(True, alpha=0.35)
    ax1.tick_params(axis="x", rotation=40, labelsize=8.5)
    ax1.legend(loc="upper left", fontsize=8.8)

    tiers = ["Classic", "Platinum", "Signature", "Infinite"]
    spend_vals = [ch[ch["card_tier"] == t]["prev_quarter_spend"].mean() for t in tiers]
    def_vals = [(1 - ch[ch["card_tier"] == t]["GoodBad"].mean()) * 100 for t in tiers]
    colors = ["#7B8794", TEAL, NAVY, "#F7B600"]
    bars = ax2.bar(tiers, spend_vals, color=colors, width=0.58)
    ax2.set_title("Average Quarterly Spend & Default Risk by Card Tier", fontsize=10.8, fontweight="bold", color=NAVY)
    ax2.set_ylabel("Avg Quarterly Spend ($)", fontsize=9.5, color=NAVY)
    ax2.set_ylim(0, 10200)
    ax2.grid(axis="y", alpha=0.3)
    for b, sv in zip(bars, spend_vals):
        ax2.text(b.get_x() + b.get_width() / 2, sv + 240, f"${sv:,.0f}", ha="center", va="bottom", fontsize=9, fontweight="bold", color="#111827")
    ax2r = ax2.twinx()
    ax2r.plot(range(4), def_vals, color=RED, marker="D", linewidth=2.2, markersize=6)
    ax2r.set_ylabel("Default Rate (%)", fontsize=9.5, color=RED)
    ax2r.set_ylim(0, 56)
    ax2r.grid(False)
    for idx, dv in enumerate(def_vals):
        offset = 3.2 if idx != 2 else 3.8
        ax2r.text(idx, dv + offset, f"{dv:.1f}%", ha="center", va="bottom", fontsize=9, fontweight="bold", color=RED)

    fig.tight_layout(pad=0.8)
    p12 = os.path.join(CHARTS_P12, "fig1_2_trend_tier_dual.png")
    fig.savefig(p12, dpi=220, facecolor="white")
    plt.close(fig)

    # 5. Fig 2.3 Executive Visualization Selection Matrix (NovaPay)
    fig, ax = plt.subplots(figsize=(11.8, 4.15), dpi=220)
    ax.set_xlim(0, 1); ax.set_ylim(0, 1); ax.axis("off")
    ax.text(0.5, 0.94, "Executive Visualization Selection Matrix (Matplotlib & Seaborn)", ha="center", va="center", fontsize=13.2, fontweight="bold", color=NAVY)
    cards = [
        ("LINE CHART", "plt.plot()", "Points connected by\nstraight line segments\n\nUse For:\nContinuous trends\nover ordered time\n\nNovaPay × Apex:\n24-Mo Interchange Rev", NAVY),
        ("SCATTER PLOT", "sns.scatterplot()", "Dots on X–Y plane\n(2 numeric axes)\n\nUse For:\nRelationship between\n2 quantitative vars\n\nNovaPay × Apex:\nIncome vs. Qtr Spend", TEAL),
        ("BOXPLOT", "sns.boxplot()", "Q1–Median–Q3 box,\nwhiskers & flier dots\n\nUse For:\nDETECTING OUTLIERS\n& comparing spread\n\nNovaPay × Apex:\n10 Spend Anomalies", RED),
        ("HISTOGRAM + KDE", "sns.histplot()", "Binned frequency\nbars + density curve\n\nUse For:\nSingle-variable shape,\nskew & modality\n\nNovaPay × Apex:\nUtil % by GoodBad", "#B38600"),
        ("BAR & HEATMAP", "sns.barplot / heatmap", "Ranked bars or\ncolor-encoded matrix\n\nUse For:\nCategory totals &\n2D share cross-tabs\n\nNovaPay × Apex:\nMerchant × Channel", PURPLE),
    ]
    cw = 0.184; cgap = 0.014; cx0 = 0.012
    for i, (hdr, cmd, body, col) in enumerate(cards):
        cx = cx0 + i * (cw + cgap)
        draw_rounded_box(ax, cx, 0.05, cw, 0.81, "white", col, lw=1.8, radius=0.015)
        draw_rounded_box(ax, cx, 0.68, cw, 0.18, col, col, lw=1.0, radius=0.015)
        ax.text(cx + cw / 2, 0.79, hdr, ha="center", va="center", fontsize=9.8, fontweight="bold", color="white")
        ax.text(cx + cw / 2, 0.72, cmd, ha="center", va="center", fontsize=8.3, color="#E5E7EB")
        ax.text(cx + cw / 2, 0.365, body, ha="center", va="center", fontsize=8.3, color="#1F2937", linespacing=1.32)
    fig.tight_layout(pad=0.3)
    p23 = os.path.join(CHARTS_P12, "fig2_3_viz_matrix.png")
    fig.savefig(p23, dpi=220, facecolor="white")
    plt.close(fig)

    return {"0.1": p01, "0.2": p02, "1.1": p11, "1.2": p12, "2.3": p23}


def swap_image_blobs(doc, rel_map):
    replaced = 0
    for rId, img_path in rel_map.items():
        if rId in doc.part.related_parts:
            with open(img_path, "rb") as f:
                doc.part.related_parts[rId]._blob = f.read()
            replaced += 1
    return replaced


def replace_para_or_cell_text(container_list, replacements):
    changes = 0
    for p in container_list:
        txt = p.text
        new_txt = txt
        for old, new in replacements:
            new_txt = new_txt.replace(old, new)
        # Fix Practice_Notebooks/ only if not already preceded by CrestPay/
        new_txt = re.sub(r'(?<!CrestPay/)Practice_Notebooks/', '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/', new_txt)
        new_txt = re.sub(r'(?<!CrestPay/)Solutions_Notebooks/', '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/', new_txt)
        if new_txt != txt and p.runs:
            # Try per-run first if matches exact
            for r in p.runs:
                rt = r.text
                for old, new in replacements:
                    rt = rt.replace(old, new)
                rt = re.sub(r'(?<!CrestPay/)Practice_Notebooks/', '09_Practice_And_Solutions_CrestPay/Practice_Notebooks/', rt)
                rt = re.sub(r'(?<!CrestPay/)Solutions_Notebooks/', '09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/', rt)
                r.text = rt
            if p.text != new_txt:
                p.runs[0].text = new_txt
                for r in p.runs[1:]:
                    r.text = ""
            changes += 1
    return changes


def apply_replacements_to_doc(doc, replacements):
    n = replace_para_or_cell_text(doc.paragraphs, replacements)
    for tbl in doc.tables:
        for row in tbl.rows:
            for cell in row.cells:
                n += replace_para_or_cell_text(cell.paragraphs, replacements)
    return n


BINDER_REPLACEMENTS = [
    ("Cutoff 0.50 → 0.80 cuts expected credit losses 49% ($65,500 saved on n=250 holdout).",
     "Cutoff 0.50 → 0.80 cuts expected credit losses 53.0% ($70,350 saved on n=250 holdout: $132,850 → $62,500)."),
    ("Simple R²=0.764 → Multi R²=0.945 ($761) → Lasso R²=0.981 ($447 RMSE, VIF=14.17 cured)",
     "Simple R²=0.764 → Clean MLR R²=0.938 ($809) → LassoCV R²=0.981 ($447 RMSE, VIF=15.19 cured)"),
    ("LogReg AUC=0.846  |  p≥0.80 cuts loss 49% ($133K→$67.7K)  |  DT 100%→70.8%  |  RF 82.0% Acc",
     "LogReg AUC=0.848  |  p≥0.80 cuts loss 53.0% ($132.9K→$62.5K)  |  DT 100%→68.8%  |  RF 82.0% Acc"),
    ("K=4 Sil=0.579, ARI=0.992  |  Ward ARI=0.979  |  Revolvers 74.7% vs Affluent 7.3% def  |  PSI >0.25",
     "K=4 Sil=0.567, ARI=0.995  |  Ward ARI=0.985  |  Revolvers 74.4% vs Affluent 7.3% def  |  PSI >0.25"),
    ("Simple OLS ($1,578 RMSE) → Multiple OLS ($761 RMSE) → scaled Lasso α=25 ($447 RMSE, R²=0.981). Call out VIF=14.17 on avg_monthly_spend and explain why WAPE replaces MAPE whenever real books carry $0 dormant months.",
     "Simple OLS ($1,578 RMSE) → Clean Multiple OLS ($809 RMSE) → LassoCV α=11.94 ($447 RMSE, R²=0.9811, 7.31% WAPE). Call out VIF=15.19 on avg_monthly_spend and explain why WAPE replaces MAPE whenever real books carry $0 dormant months."),
    ("0.50 → 0.80 cuts holdout loss 49% ($133K→$67.7K), and contrast Unpruned DT (100%→70.8%) against Random Forest (82%).",
     "0.50 → 0.80 cuts holdout loss 53.0% ($132.9K→$62.5K), and contrast Unpruned DT (100%→68.8%, 129 leaves) against Random Forest (82.0%)."),
    ("Prove unscaled spend wrecks ARI (0.548→0.992), explain why K=2 (Sil=0.623)",
     "Prove unscaled spend wrecks ARI (0.540→0.995), explain why K=2 (Sil=0.640)"),
    ("your cluster spends $2,590—why would pitching a 5x points bonus get rejected immediately by CRO?' (74.7% default risk!)",
     "your cluster spends $2,592—why would pitching a 5x points bonus get rejected immediately by CRO?' (74.4% default risk!)"),
]

ONBOARD_REPLACEMENTS = [
    ("Sigmoid, Odds Ratios, FP=$5K cutoff ($133K->$68K) | 60m Lunch @ 13:15",
     "Sigmoid, Odds Ratios, FP=$5K cutoff ($132.9K->$62.5K) | 60m Lunch @ 13:15"),
    ("Overfit shock (100% vs 70.8%), GridSearch, RF (82%) | 15m break @ 16:15",
     "Overfit shock (100% vs 68.8%), GridSearch, RF (82%) | 15m break @ 16:15"),
    ("K-Means (Sil=0.579, ARI=0.992), CMO Pitch, 29Q Exam | Graduation!",
     "K-Means (Sil=0.567, ARI=0.995), CMO Pitch, 29Q Exam | Graduation!"),
]

CAPSTONE_REPLACEMENTS = [
    ("Silhouette = 0.5794, ARI = 0.9915 vs. latent segments — independently confirmed by Ward Agglomerative Clustering at ARI = 0.9794",
     "Silhouette = 0.5672, ARI = 0.9946 vs. latent segments — independently confirmed by Ward Agglomerative Clustering at ARI = 0.9854 (KM–Ward agreement ARI = 0.9909)"),
    ("XB 32.8% | Def* 7.3%", "XB 32.9% | Def* 7.3%"),
    ("n=330 | Inc $77.9K", "n=329 | Inc $78.0K"),
    ("Spend $3,472 | Util 30.3%", "Spend $3,473 | Util 30.2%"),
    ("XB 6.7% | Def* 23.3%", "XB 6.7% | Def* 23.4%"),
    ("Pool: $1.15M", "Pool: $1.14M"),
    ("n=257 | Inc $52.3K", "n=258 | Inc $52.3K"),
    ("Spend $2,590 | Util 78.1%", "Spend $2,592 | Util 78.0%"),
    ("XB 3.1% | Def* 74.7%", "XB 3.1% | Def* 74.4%"),
    ("74.7% default", "74.4% default"),
]

PLAYBOOK_EXTRA_FIGURES = {
    "03_Mod3_Descriptive_Stats_Portfolio/Phase3_Module3_Facilitator_Playbook.docx": [
        (os.path.join(WORK, "charts_mod3/mod3_tier_mean_vs_median.png"),
         "Figure P3.1: Canonical Mean ($3,850.91) vs. Median ($2,963.57) Divergence Across Right-Skewed Portfolios (seed=42)."),
        (os.path.join(WORK, "charts_mod3/mod3_pearson_vs_spearman.png"),
         "Figure P3.2: Correlation Bounds & Monotonicity Reference — Utilization r = -0.559 vs. Redundant Spend Twin r = 0.999."),
    ],
    "04_Mod4_Diagnostic_EDA_FeatureEng/Phase4_Module4_Facilitator_Playbook.docx": [
        (os.path.join(WORK, "charts_master_fixed/mslide07_img4.png"),
         "Figure P4.1: Global IQR ($7,763) Falsely Flags 73.8% of Infinite VIPs vs. Tier-Aware P99 Winsorization ($13,899)."),
        (os.path.join(WORK, "charts_mod4/mod4_pipeline_leakage.png"),
         "Figure P4.2: Leakage-Free Preprocessing Pipeline — Fit Imputer/Scaler Strictly on Train Fold."),
    ],
    "05_Mod5_Spend_Forecasting_Regression/Phase5_Module5_Facilitator_Playbook.docx": [
        (os.path.join(WORK, "charts_mod5/mod5_model_leaderboard.png"),
         "Figure P5.1: Canonical Holdout Regression Leaderboard — Clean MLR (R² = 0.9380) vs. LassoCV α = 11.94 (R² = 0.9811, RMSE = $447)."),
        (os.path.join(WORK, "charts_mod5/mod5_vif_and_weights.png"),
         "Figure P5.2: Multicollinearity Audit (avg_monthly_spend VIF = 15.19) & Lasso Feature Consolidation."),
    ],
    "06_Mod6_Default_Risk_Classification/Phase6_Module6_Facilitator_Playbook.docx": [
        (os.path.join(WORK, "charts_mod6/mod6_confusion_matrices.png"),
         "Figure P6.1: Asymmetric Loss Confusion Matrix Sweep (0.50 → 0.80 Cuts Expected Losses 53.0%: $132,850 → $62,500)."),
        (os.path.join(WORK, "charts_mod6/mod6_overfitting_shock.png"),
         "Figure P6.2: Overfitting Shock (Unpruned DT d=15: 100.0% Train → 68.8% Test) vs. Tuned Tree & Random Forest."),
    ],
    "07_Mod7_Cardholder_Segmentation/Phase7_Module7_Facilitator_Playbook.docx": [
        (os.path.join(WORK, "charts_mod7/mod7_elbow_and_silhouette.png"),
         "Figure P7.1: Elbow Knee & Silhouette Audit (K = 4, Sil = 0.5672, CH = 2,424.8, Post-Hoc ARI = 0.9946)."),
        (os.path.join(WORK, "charts_mod7/mod7_psi_and_ab_mlops.png"),
         "Figure P7.2: CRISP-DM Phase 6 Governance — Monthly PSI Drift Trigger (Month 6 PSI = 1.7190) & 10% Holdout Lift."),
    ],
}


def main():
    p12 = build_p12_diagrams()
    print("Generated Phase 1 & 2 NovaPay diagrams:", list(p12.values()))

    # 1. Master Instructor Binder
    p = os.path.join(REPO, "00_Masters_And_Onboarding/Master_Instructor_Binder_Mod1_Mod7.docx")
    doc = Document(p)
    c = apply_replacements_to_doc(doc, BINDER_REPLACEMENTS)
    r = swap_image_blobs(doc, {"rId12": os.path.join(WORK, "charts_mod6/mod6_sigmoid_and_pnl.png")})
    doc.save(p)
    print(f"Updated Master_Instructor_Binder: text_changes={c}, imgs_swapped={r}")

    # 2. Onboarding Kit
    p = os.path.join(REPO, "00_Masters_And_Onboarding/Onboarding_Troubleshooting_Kit.docx")
    doc = Document(p)
    c = apply_replacements_to_doc(doc, ONBOARD_REPLACEMENTS)
    doc.save(p)
    print(f"Updated Onboarding_Troubleshooting_Kit: text_changes={c}")

    # 3. Mod7 Capstone Brief & Rubric
    p = os.path.join(REPO, "08_Certification_And_Capstone/Mod7_Capstone_Brief_Rubric.docx")
    doc = Document(p)
    c = apply_replacements_to_doc(doc, CAPSTONE_REPLACEMENTS)
    r = swap_image_blobs(doc, {
        "rId11": os.path.join(WORK, "charts_master_fixed/mslide14_img4.png"),
        "rId12": os.path.join(WORK, "charts_mod7/mod7_psi_and_ab_mlops.png"),
    })
    doc.save(p)
    print(f"Updated Mod7_Capstone_Brief_Rubric: text_changes={c}, imgs_swapped={r}")

    # 4. Phase1_Ch0_Ch1 Textbook
    p = os.path.join(REPO, "01_Mod1_Foundations_And_Economics/Phase1_Ch0_Ch1_NovaPay_Apex_Textbook.docx")
    doc = Document(p)
    r = swap_image_blobs(doc, {
        "rId11": p12["0.1"],
        "rId12": p12["0.2"],
        "rId13": p12["1.1"],
        "rId14": p12["1.2"],
    })
    doc.save(p)
    print(f"Updated Phase1_Ch0_Ch1 Textbook: imgs_swapped={r}")

    # 5. Phase2_Ch2 Textbook
    p = os.path.join(REPO, "02_Mod2_Python_NumPy_Pandas_Viz/Phase2_Ch2_NovaPay_Apex_Textbook.docx")
    doc = Document(p)
    r = swap_image_blobs(doc, {
        "rId11": os.path.join(WORK, "charts_mod2/mod2_5lib_stack.png"),
        "rId12": os.path.join(WORK, "charts_mod2/mod2_merge_join_concat.png"),
        "rId13": p12["2.3"],
        "rId14": os.path.join(WORK, "charts_mod2/mod2_line_and_scatter.png"),
        "rId15": os.path.join(WORK, "charts_mod2/mod2_boxplot_and_hist.png"),
        "rId16": os.path.join(WORK, "charts_mod2/mod2_merchant_dashboard.png"),
    })
    doc.save(p)
    print(f"Updated Phase2_Ch2 Textbook: imgs_swapped={r}")

    # 6. Phase1 & Phase2 Playbooks
    p = os.path.join(REPO, "01_Mod1_Foundations_And_Economics/Phase1_Module1_Facilitator_Playbook.docx")
    doc = Document(p)
    c = apply_replacements_to_doc(doc, [])
    r = swap_image_blobs(doc, {"rId11": os.path.join(WORK, "charts_mod1/m1_chart_tier_dual.png")})
    doc.save(p)
    print(f"Updated Phase1_Playbook: text_changes={c}, imgs_swapped={r}")

    p = os.path.join(REPO, "02_Mod2_Python_NumPy_Pandas_Viz/Phase2_Module2_Facilitator_Playbook.docx")
    doc = Document(p)
    c = apply_replacements_to_doc(doc, [])
    r = swap_image_blobs(doc, {"rId11": os.path.join(WORK, "charts_mod2/mod2_5lib_stack.png")})
    doc.save(p)
    print(f"Updated Phase2_Playbook: text_changes={c}, imgs_swapped={r}")

    # 7. Phase3..7 Playbooks (+ embed 2 figures if absent)
    for rel, figs in PLAYBOOK_EXTRA_FIGURES.items():
        p = os.path.join(REPO, rel)
        doc = Document(p)
        c = apply_replacements_to_doc(doc, [])
        existing_imgs = sum(1 for k, v in doc.part.related_parts.items() if "image" in getattr(v, "content_type", ""))
        added = 0
        if existing_imgs == 0:
            T.add_section_heading(doc, "Visual Room Anchors & Canonical Figures (seed=42)")
            for img_path, cap in figs:
                T.add_figure(doc, img_path, cap, width_in=6.3)
                added += 1
        doc.save(p)
        print(f"Updated {os.path.basename(p)}: text_changes={c}, figs_added={added}")


if __name__ == "__main__":
    main()
