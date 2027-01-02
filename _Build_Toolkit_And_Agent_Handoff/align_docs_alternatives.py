# -*- coding: utf-8 -*-
"""Idempotently append cross-slide 'Why Chosen vs. Rejected Alternatives' sections to Phase 1, Phase 2 & Master Instructor Binder."""

import glob
import sys
import docx

sys.path.insert(0, "/home/antigravity/work")
import docx_theme as T

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
SENTINEL_P1 = "1.7 Chapter 1 Method & Metric Selection Contract"
SENTINEL_P2 = "2.10 Chapter 2 Method & Metric Selection Contract"
SENTINEL_BINDER = "3. Cross-Module Why Chosen vs. Rejected Alternatives Guide"


def already_present(doc, sentinel: str) -> bool:
    return any(sentinel in p.text for p in doc.paragraphs)


def update_phase1():
    fp = glob.glob(f"{REPO}/**/Phase1_Ch0_Ch1_NovaPay_Apex_Textbook.docx", recursive=True)[0]
    doc = docx.Document(fp)
    if already_present(doc, SENTINEL_P1):
        print(f"SKIP (already aligned): {fp}")
        return fp
    T.add_section_heading(doc, f"{SENTINEL_P1} (Chosen vs. Rejected Alternatives)")
    T.add_body_para(
        doc,
        "Every quantitative design rule in Chapter 1 pairs our chosen banking method against the naive shortcut it replaces so analysts can defend financial, sampling, and CRISP-DM framing decisions to Executive Committees.",
    )
    T.add_styled_table(
        doc,
        ["Decision Point", "Chosen Apex Standard", "Rejected Alternative", "Why Alternative Fails in Enterprise Banking"],
        [
            [
                "Unit Economics Anchor",
                "Expected Loss vs. 1.85% Margin ($5,000 FP vs $150 FN; $270,270 break-even)",
                "Unweighted Portfolio Default Rate (30.80%) or Approval Volume",
                "Single averages conceal 33.3x cost asymmetry and Platinum's 41.57% default concentration vs. Infinite's 12.16% safe spend.",
            ],
            [
                "Target Stratification",
                "Card Tier + Pareto Default Curves (81.2% of defaults in 38.4% cards)",
                "Blanket portfolio cashback or tier-blind credit caps",
                "Uniform promos over-subsidize low-risk VIPs while fueling delinquencies among high-utilization balances.",
            ],
            [
                "Relational Snapshot Join",
                "Left Join preserving all 1,000 accounts (+ 0-swipe flag)",
                "Inner Join on transaction history (drops to 996 cards)",
                "Silent inner joins delete 4 dormant cards (81.25% of their spend history missing), biasing churn and activation models.",
            ],
            [
                "Workflow & Uncertainty",
                "6-Phase CRISP-DM + Reproducible seed=42 + Prediction Intervals",
                "Jumping straight to sklearn .fit() without Phase 1–3 audit",
                "Unframed models optimize wrong targets (Accuracy instead of P&L) and break out-of-sample under hidden data leakage.",
            ],
        ],
        col_widths=[1.30, 1.85, 1.80, 2.19],
    )
    T.add_callout_box(
        doc,
        "CHAPTER 1 GOVERNANCE TAKEAWAY",
        "Strong analytics begins long before importing Scikit-Learn: left joins preserve dormant signal, 33.3x cost asymmetry governs target framing, and CRISP-DM keeps business P&L ahead of raw algorithm hype.",
        style="navy",
    )
    doc.save(fp)
    print(f"Updated -> {fp}")
    return fp


def update_phase2():
    fp = glob.glob(f"{REPO}/**/Phase2_Ch2_NovaPay_Apex_Textbook.docx", recursive=True)[0]
    doc = docx.Document(fp)
    if already_present(doc, SENTINEL_P2):
        print(f"SKIP (already aligned): {fp}")
        return fp
    T.add_section_heading(doc, f"{SENTINEL_P2} (Chosen vs. Rejected Alternatives)")
    T.add_body_para(
        doc,
        "Python, NumPy, and Pandas engineering choices in Module 2 prioritize vectorized speed, relational completeness, and honest distribution visuals over brittle shortcuts.",
    )
    T.add_styled_table(
        doc,
        ["Engineering Choice", "Chosen Apex Standard", "Rejected Alternative", "Why Alternative Breaks or Misleads"],
        [
            [
                "Vector Computation",
                "NumPy C-level vectorized ndarray operations",
                "Row-by-row Python for-loops / .iterrows()",
                "Interpreted loops stall across millions of card authorizations, whereas contiguous NumPy C buffers execute in microseconds.",
            ],
            [
                "Attribute vs. Method Trap",
                "arr.size for count; df.groupby(...).size() for group counts",
                "Confusing .size attribute with .size() or omitting missing audit",
                "Misusing .size vs len/count misreads matrix dimensions or ignores 9 NaN bureau rows; df.isna().sum() catches missingness immediately.",
            ],
            [
                "Account + Txn Aggregation",
                "pd.merge(..., how='left').fillna(0) on 1,000 accounts",
                "pd.merge(..., how='inner') dropping 4 quiet accounts (996)",
                "Inner joins erase zero-activity accounts, inflating engagement averages and blinding CMO dormant-reactivation targeting.",
            ],
            [
                "Skewed Spend Visuals",
                "Boxplots + Histograms side by side (Q08)",
                "Bar charts of means or Histograms without quantile bounds",
                "Means hide the 10-card VIP tail skewing +2.515, whereas Boxplots display median, Q1-Q3 IQR ($3,190), whiskers, and exact upper outliers at once.",
            ],
        ],
        col_widths=[1.30, 1.85, 1.80, 2.19],
    )
    T.add_callout_box(
        doc,
        "CHAPTER 2 ENGINEERING RULE",
        "Check .shape == (1000, 16) and df.isna().sum() after every merge, use Left Joins so zero-transaction accounts stay visible, and pair Boxplots with Histograms before modeling.",
        style="teal",
    )
    doc.save(fp)
    print(f"Updated -> {fp}")
    return fp


def update_binder():
    fp = glob.glob(f"{REPO}/**/Master_Instructor_Binder_Mod1_Mod7.docx", recursive=True)[0]
    doc = docx.Document(fp)
    if already_present(doc, SENTINEL_BINDER):
        print(f"SKIP (already aligned): {fp}")
        return fp
    T.add_section_heading(doc, SENTINEL_BINDER)
    T.add_body_para(
        doc,
        "Facilitators across Hours 1–16 should weave explicit method comparisons into every debrief—reinforcing not only what each module picks on seed=42, but why tempting naive shortcuts fail in real banking production.",
    )
    T.add_styled_table(
        doc,
        ["Module & Mandate", "Room Champion Choice", "Rejected Shortcut", "Signature Instructor Debrief Line"],
        [
            [
                "Mod 1 • Economics & CRISP-DM",
                "33.3x P&L Matrix + Left Join (1,000)",
                "Unweighted 30.8% Mean / Inner Join (996)",
                "One $5K Bad wipes out $270,270 in spend—always check who an inner join drops.",
            ],
            [
                "Mod 2 • Python & Pandas",
                "NumPy Vectorized Ops + Left Merge + Boxplot",
                "Python Loops / Inner Merge / Mean Bar Charts",
                "Left merge keeps all 1,000 cards; Boxplots reveal VIP skew that mean bars erase.",
            ],
            [
                "Mod 3 • Descriptive Stats",
                "Median ($2,964) + IQR ($3,190) + VIF Check",
                "Mean ($3,851) Alone / Range / Raw Correlation",
                "Range jumps +120% from 10 outliers while IQR moves +3.5%; correlation != causation.",
            ],
            [
                "Mod 4 • Diagnostic EDA & Prep",
                "Split-First + Median 26.83% + Tier-P99 ($13,899)",
                "Full-Set Fit Leakage / Global IQR ($7,763) / Ordinal A30-A34",
                "Global IQR clips 73.8% of Infinite VIPs; fit imputers/scalers strictly on X_train.",
            ],
            [
                "Mod 5 • CFO Regression",
                "LassoCV (α=11.94, R²=0.9811, $447) + WAPE (7.31%)",
                "Simple OLS ($1,578) / Collinear OLS (VIF=15.19) / MAPE",
                "Lasso L1 diamond snaps clutter to 0.0; WAPE avoids infinite MAPE on $0 accounts.",
            ],
            [
                "Mod 6 • CRO Classification",
                "LogReg (0.8478 AUC) + 0.80 Cutoff (-53.0% loss)",
                "0.50 Accuracy ($132.8K) / Depth-15 Tree (100%->68.8%)",
                "0.80 lowers raw Accuracy 82.0%->75.6% yet saves $70,350 with native ECOA slopes.",
            ],
            [
                "Mod 7 • CMO Clustering",
                "StandardScaler + K=4 (Sil=0.5672, CH=2,424.8, ARI=0.9946)",
                "Unscaled K-Means (0.5404) / Argmax K=2 / Naive Pre-Post",
                "K=2 maxes Silhouette (0.6398) by mixing 74.4% Revolvers with 11.8% Dormants; PSI + 10% holdouts lock ROI.",
            ],
        ],
        col_widths=[1.40, 1.85, 1.85, 2.04],
    )
    T.add_callout_box(
        doc,
        "FACILITATOR SYNC RULE ACROSS ALL 350 SLIDES",
        "Every core and buffer slide now embeds both the canonical seed=42 winner and the exact rejected alternative inside the bottom banner and 4-paragraph speaker script.",
        style="gold",
    )
    doc.save(fp)
    print(f"Updated -> {fp}")
    return fp


if __name__ == "__main__":
    update_phase1()
    update_phase2()
    update_binder()
