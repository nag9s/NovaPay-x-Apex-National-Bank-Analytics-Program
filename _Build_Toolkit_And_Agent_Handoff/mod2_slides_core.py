import os
import json
from pptx.util import Inches
from pptx.enum.text import PP_ALIGN
import pptx_theme as T

CH = "/home/antigravity/work/charts_mod2"
FOOTER_TAG = "Module 2: Python, NumPy, Pandas & Visualization"

with open("/home/antigravity/work/mod2_metrics.json") as f:
    M = json.load(f)


def build_core_slides(prs):
    # =========================================================================
    # SLIDE 1: Hero Title
    # =========================================================================
    s = T.add_blank_slide(prs)
    bg = s.background.fill
    bg.solid()
    bg.fore_color.rgb = T.NAVY_DARK

    from pptx.enum.shapes import MSO_SHAPE
    bar_top = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    bar_top.fill.solid(); bar_top.fill.fore_color.rgb = T.GOLD; bar_top.line.fill.background()
    bar_left = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.14), Inches(0.18), Inches(7.36))
    bar_left.fill.solid(); bar_left.fill.fore_color.rgb = T.TEAL; bar_left.line.fill.background()

    tb = s.shapes.add_textbox(Inches(0.75), Inches(0.70), Inches(11.8), Inches(0.40))
    p = tb.text_frame.paragraphs[0]
    r = p.add_run(); r.text = "ENTERPRISE DATA ANALYTICS & PREDICTIVE MODELING  •  MODULE 2 OF 7 (HOURS 2–5)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.75), Inches(1.22), Inches(11.9), Inches(1.75))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    p2 = tf2.paragraphs[0]
    r2 = p2.add_run(); r2.text = "Python for Data Analytics:\nNumPy, Pandas & Executive Visualization"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(35); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tb3 = s.shapes.add_textbox(Inches(0.75), Inches(3.05), Inches(11.8), Inches(0.55))
    p3 = tb3.text_frame.paragraphs[0]
    r3 = p3.add_run()
    r3.text = "4-Hour Applied Engineering Lab  |  02_Python_NumPy_Pandas_Viz.ipynb (seed=42)  |  12 Certification Items"
    r3.font.name = T.FONT_MAIN; r3.font.size = T.Pt(14.5); r3.font.color.rgb = T.RGBColor(0xE2, 0xE8, 0xF0)

    kpis = [
        ("SESSION DURATION", "4 Hours", "240 mins across 4 blocks", T.GOLD),
        ("YOY PORTFOLIO GROWTH", "+18.48%", "Vectorized NumPy avg (25→26)", T.TEAL),
        ("DATA HYGIENE FINDINGS", "9 NaNs / 4 Drop", "0.9% bureau NaNs; 4 dormant", T.RED),
        ("CERTIFICATION WEIGHT", "12 / 29 Items", "41% of final exam (Q03–Q14)", T.GOLD),
    ]
    for i, (lbl, val, sub, acc) in enumerate(kpis):
        T.add_kpi_card(s, 0.75 + i * 3.00, 3.92, 2.82, 1.68, lbl, val, sub,
                       accent=acc, bg=T.RGBColor(0x22, 0x29, 0x7A), val_color=T.WHITE)
        for shp in list(s.shapes)[-3:]:
            if shp.has_text_frame:
                for par in shp.text_frame.paragraphs:
                    for run in par.runs:
                        if run.text == lbl:
                            run.font.color.rgb = T.GOLD
                        elif run.text == sub:
                            run.font.color.rgb = T.RGBColor(0xCB, 0xD5, 0xE1)

    T.add_callout(s, "PROGRAM BRIDGE",
                  "In Module 1 we quantified the $3.85M portfolio and $5,000 charge-off asymmetry. In Module 2 we open the Python engine to manipulate all 1,000 accounts and 6,000 transactions at C-speed.",
                  style="gold", left=0.75, top=5.88, width=11.82, height=0.86)

    tb_f = s.shapes.add_textbox(Inches(0.75), Inches(6.95), Inches(11.8), Inches(0.32))
    pf = tb_f.text_frame.paragraphs[0]
    rf = pf.add_run(); rf.text = "Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  Module 2 of 7  •  Slide 1 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)

    T.set_notes(s, "00:00–03:00 | Module 2 Cover & Program Framing",
                "Welcome back! In Hour 1 we established the Visa × Apex National Bank economics ($3.85M quarterly spend, 30.80% cohort default rate, $5,000 charge-off vs $150 FN). Over the next 4 hours, we master the Python analytics stack—Python core, NumPy, Pandas, and Seaborn/Matplotlib—that powers Modules 3–7. Critically, 12 of your 29 certification questions come directly from this module.",
                "Display Slide 1 cover metrics and confirm all learners have uploaded 02_Python_NumPy_Pandas_Viz.ipynb in Colab or Jupyter and executed Cell 1.",
                "Which two tables had data imperfections we previewed in Module 1—and how many NaNs vs dormant rows did we see?")

    # =========================================================================
    # SLIDE 2: 4-Hour Session Pacing Architecture
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "MODULE 2 • 240-MINUTE RUN OF SHOW", "4-Hour Session Pacing: Code Constructs to Executive Visuals", "CORE 02/35")
    steps = [
        ("HOUR 1 (0–55m)", "Python Stack\n& Business Logic", "5-Library stack;\nDicts, def functions,\nlist comprehensions", T.NAVY, T.WHITE),
        ("HOUR 2 (60–110m)", "NumPy Arrays\n& Reshaping", "Vectorized YoY +18.48%,\n.size vs .size(),\nreshape vs resize", T.NAVY_MID, T.WHITE),
        ("HOUR 3 (120–175m)", "Pandas Wrangling\n& Joins", "Scores (2 NaNs), Bureau\n(9 NaNs), merge/join/concat\n1,000 vs 996", T.TEAL, T.WHITE),
        ("HOUR 4 (180–240m)", "Viz, Capstone Lab\n& Exam Review", "Line, Scatter, Boxplot,\nHist, Heatmap + 12\nCert Checkpoints", T.GOLD, T.NAVY_DARK),
    ]
    T.add_chevron_flow(s, steps, top=1.22, height=1.75)

    T.add_styled_table(s,
        ["Hour Block", "Time Window", "Notebook Cells", "Core Visa × Apex Artifacts", "Exam Items Covered"],
        [
            ["Hour 1", "000–055 (+5m)", "Cells 1–2", "calculate_visa_interchange(), assign_risk_band()", "Stack / NumPy Base (Q09, Q14)"],
            ["Hour 2", "060–110 (+10m)", "Cells 3–4", "monthly_portfolio_df YoY (+18.48%), Qtr (4,3) matrix", "reshape/resize, astype, .size (Q04, Q11, Q13)"],
            ["Hour 3", "120–175 (+5m)", "Cells 5–7", "Scores lab (a–j, 2 NaNs), Bureau 9 NaNs, 79 Plat hotspot", "NaN, Scores, isnull, merge/join/concat (Q06–Q10, Q14)"],
            ["Hour 4", "180–240m", "Cells 8–11", "Line ($58.5K–$78.7K), Boxplot 10 fliers, Top-3 Infinite", "Line, Scatter, Boxplot (Q03, Q05, Q08)"],
        ],
        left=0.50, top=3.20, width=12.333, height=2.65,
        col_widths=[1.2, 1.8, 1.6, 4.733, 3.0], font_size=9.5
    )
    T.add_callout(s, "FACILITATOR PACING RULE",
                  "Enforce hard stops at 00:55, 01:50, and 02:55 so Hour 4 still preserves 28 full minutes for the hands-on Capstone Lab (Cell 11) and all 12 certification exam checkpoints.",
                  style="teal")
    T.add_footer(s, 2, 50, FOOTER_TAG)
    T.set_notes(s, "03:00–06:00 | 4-Hour Curriculum Architecture",
                "Here is our 4-hour roadmap. Hour 1 builds Python intuition on single Visa accounts. Hour 2 vectorizes across portfolio arrays with NumPy—where we will catch two notorious exam syntax traps (.size() and reshape vs resize). Hour 3 moves to relational Pandas tables and solves the 4-dormant-customer join shock. Hour 4 translates numbers into executive Matplotlib/Seaborn visuals and closes with our hands-on Capstone.",
                "Highlight how each hour maps cleanly to notebook cells 1 through 11 and to specific certification exam questions.",
                "Have you ever seen a join silently lose customers or a NumPy array throw a 'not callable' TypeError? Hold that thought—both happen live today.")

    # =========================================================================
    # SLIDE 3: 5-Library Stack Architecture
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • ARCHITECTURE", "The 5-Library Python Data Stack: Pandas Sits ON TOP of NumPy", "CORE 03/35")
    T.add_fitted_picture(s, f"{CH}/mod2_5lib_stack.png", 0.50, 1.22, 7.35, 4.72)
    T.add_panel_card(s, 8.05, 1.22, 4.78, 2.25, "THE ARCHITECTURAL RULE", [
        ("Dependency Fact:", "Pandas is NOT an isolated island—every Series & DataFrame stores data as NumPy arrays underneath."),
        ("Proof:", "type(cardholders_df['credit_limit'].values) -> <class 'numpy.ndarray'>."),
        ("Why It Matters:", "NumPy handles contiguous C-level math; Pandas wraps labels, dates, and missing-data logic around it."),
    ], accent=T.TEAL, body_size=9.8)
    T.add_panel_card(s, 8.05, 3.62, 4.78, 2.32, "WHAT EACH LIBRARY OWNS", [
        ("NumPy:", "N-dimensional arrays, linear algebra, vectorized arithmetic."),
        ("Pandas:", "Tabular Series/DataFrames, groupby(), SQL merges, NaN audits."),
        ("Matplotlib & Seaborn:", "Customizable subplots (plt/ax) + statistical plots."),
        ("Scikit-Learn:", "Train/test pipelines, regressions, classifiers, clustering (Mod 5–7)."),
    ], accent=T.NAVY, body_size=9.6)
    T.add_callout(s, "CERTIFICATION LOCK (Q09 & Q14)",
                  "Two separate certification questions test this architecture: (1) Pandas is built directly ON TOP of NumPy; (2) NumPy is the core numerical companion library alongside Pandas.",
                  style="gold")
    T.add_footer(s, 3, 50, FOOTER_TAG)
    T.set_notes(s, "06:00–12:00 | 5-Library Python Data Stack",
                "Display Figure 2.1 and stress one architectural truth you must burn into memory: Pandas is built directly ON TOP of NumPy! When you add two columns in Pandas, NumPy performs the C-level math underneath. Alongside Pandas and NumPy sit Matplotlib and Seaborn for visualization, and Scikit-Learn for our Models in Modules 5–7.",
                "Run Cell 1 in 02_Python_NumPy_Pandas_Viz.ipynb and confirm all 5 libraries import cleanly with seed=42 loaded.",
                "Which foundational library sits directly underneath Pandas and powers its C-level numerical speed?")

    # =========================================================================
    # SLIDE 4: 5-Part Concept Breakdown — 5-Library Stack
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • 5-PART CONCEPT BREAKDOWN", "Concept Deep-Dive: Why Enterprise Analytics Standardizes on Python", "CORE 04/35")
    T.add_five_part_grid(
        s, "THE 5-LIBRARY PYTHON DATA STACK",
        what_txt=[("Definition:", "An open-source analytics suite pairing C-speed array math (NumPy) and labeled tables (Pandas) with visuals (Matplotlib/Seaborn) and ML (Scikit-Learn)."),
                  ("Core Contrast:", "Replaces disconnected manual spreadsheets with a single scriptable pipeline from ingestion to modeling.")],
        why_txt=[("Banking Need:", "Excel stalls above 1M rows, hides copy-paste formula breaks, and leaves zero audit trail for Model Risk reviewers."),
                 ("Reproducibility:", "Deterministic seed=42 notebooks replay identical metrics and charts across every analyst laptop.")],
        how_txt=[("Import Stack:", "Standardize aliases (np, pd, plt, sns, sklearn) in Colab or JupyterLite with zero local IT setup."),
                 ("Data Flow:", "NumPy stores typed C-arrays -> Pandas adds SQL labels/joins -> Seaborn/Matplotlib plot -> Scikit-Learn fits models.")],
        when_txt=[("Best Fit:", "Every pipeline step after problem framing: data wrangling, EDA, regression, classification, and segmentation."),
                  ("Watch Out:", "Never loop row-by-row over Pandas Series in pure Python when vectorized NumPy arithmetic runs 100x faster.")],
        visa_txt=[("Business Problem:", "Apex tracks 1,000 cardholders, 1,000 bureau snapshots, 6,000 swipes, and 24-month totals across siloed extracts."),
                  ("Worked Walkthrough:", "Pandas reconciles all 4 tables on customer_id, catches 9 bureau NaNs and 4 dormant rows, and feeds NumPy arrays into Scikit-Learn."),
                  ("Action & Result:", "Runs end-to-end portfolio audits, Lasso forecasts ($447 RMSE), and LogReg cutoffs (-49% loss) on one reproducible stack.")]
    )
    T.add_callout(s, "ENTERPRISE MIGRATION PRINCIPLE",
                  "Excel formulas break silently when rows shift or sheets are copied. Python notebooks + Pandas DataFrames create repeatable, testable code every risk auditor can replay.",
                  style="navy")
    T.add_footer(s, 4, 50, FOOTER_TAG)
    T.set_notes(s, "12:00–16:00 | 5-Part Breakdown of Python Stack",
                "Whenever we introduce a major technical pillar in this course, we use our 5-Part Concept Breakdown: What, Why, How, When, and Visa × Apex. Notice that Python is not about replacing SQL or banking core systems—it connects them to reproducible analytics.",
                "Walk clockwise across the 4 outer tiles and finish with the bottom Visa × Apex Banking Reality box.",
                "At your bank today, where do manual Excel copy-pastes introduce the highest operational risk during month-end close?")

    # =========================================================================
    # SLIDE 5: Core Python Constructs (Dicts, Lists, Comprehensions)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • CORE PYTHON CONSTRUCTS", "Dictionaries, Lists & Comprehensions Mirror Live Visa Auth Payloads", "CORE 05/35")
    T.add_code_panel(s, "CELL 2A — DICTIONARIES & LIST COMPREHENSIONS (02_Python_NumPy_Pandas_Viz.ipynb)",
"""# 1. Dictionary = Key-Value Payment Payload (mirrors ISO-8583 / JSON network message)
sample_account = {
    "customer_id": "APEX-10001", "card_tier": "Visa Infinite",
    "annual_income_k": 148.6, "credit_limit": 25000,
    "utilization_pct": 18.4, "late_payments_12m": 0
}

# 2. List & List Comprehension = Vectorized-style Python Filter in 1 Line
txn_batch_usd = [42.50, 1280.00, 19.75, 2450.00, 310.00, 89.20, 3100.00]
high_ticket_txns = [amt for amt in txn_batch_usd if amt >= 1000]
interchange_185  = [round(amt * 0.0185, 2) for amt in high_ticket_txns]

# VERIFIED STDOUT:
# High-ticket txns (>= $1,000): [1280.0, 2450.0, 3100.0]
# Est. 1.85% interchange fees: [23.68, 45.32, 57.35]""",
        0.50, 1.22, 7.65, 4.72, code_size=8.7)
    T.add_panel_card(s, 8.35, 1.22, 4.48, 2.22, "CONSTRUCT MAPPING TO BANKING", [
        ("dict {key: val}:", "Represents one cardholder JSON message or config map with O(1) key lookup."),
        ("list [a, b, c]:", "Ordered mutable stream of transaction ticket amounts."),
        ("Comprehension:", "[expr for x in seq if cond] replaces 5-line for-append loops."),
    ], accent=T.NAVY, body_size=9.7)
    T.add_panel_card(s, 8.35, 3.60, 4.48, 2.34, "LIVE CELL 2 OUTPUT SUMMARY", [
        ("Sample Account:", "APEX-10001 | Visa Infinite | $25K limit | 18.4% util."),
        ("High-Ticket Filter:", "3 of 7 txns >= $1,000 ($1,280, $2,450, $3,100)."),
        ("Interchange Earned:", "$126.35 total pool across those 3 high-ticket swipes (1.85% blended / Python round-to-even)."),
    ], accent=T.TEAL, body_size=9.7)
    T.add_callout(s, "PYTHON PRECISION NOTE",
                  "Notice round(2450.00 * 0.0185, 2) yields 45.32 (banker's round-half-to-even in Python 3). Always test financial rounding rules before reconciling general ledger feeds!",
                  style="gold")
    T.add_footer(s, 5, 50, FOOTER_TAG)
    T.set_notes(s, "16:00–25:00 | Dictionaries & List Comprehensions",
                "Walk through Cell 2 line by line. Think of a Python dictionary (`sample_account`) as a single JSON authorization message coming across VisaNet—key-value pairs like card_tier and credit_limit. Then look at the list comprehension: in a single readable line `[amt for amt in txn_batch_usd if amt >= 1000]`, we isolate 3 high-ticket swipes and compute their interchange pool.",
                "Highlight `high_ticket_txns` and `interchange_185` stdout matching Cell 2 cleanly.",
                "Why is a dictionary keyed by `customer_id` faster than scanning a list of tuples when looking up one cardholder?")

    # =========================================================================
    # SLIDE 6: Reusable Banking Functions (def)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • MODULAR BUSINESS LOGIC", "Reusable Functions (def): Encoding Visa Interchange & Risk Policy", "CORE 06/35")
    T.add_code_panel(s, "CELL 2B — DOMAIN FUNCTIONS (calculate_visa_interchange & assign_risk_band)",
"""def calculate_visa_interchange(spend_usd, tier="Visa Platinum", is_cross_border=False):
    tier_rates = {"Visa Classic": 0.0145, "Visa Platinum": 0.0175,
                  "Visa Signature": 0.0195, "Visa Infinite": 0.02145}
    base_rate = tier_rates.get(tier, 0.0185)
    fx_bonus  = 0.00807 if is_cross_border else 0.0
    return round(spend_usd * (base_rate + fx_bonus), 2)

def assign_risk_band(utilization_pct, late_payments):
    if late_payments >= 2 or utilization_pct >= 80:
        return "High Risk"
    elif late_payments == 1 or utilization_pct >= 50:
        return "Medium Risk"
    return "Low Risk"

# VERIFIED CHECKS:
# calculate_visa_interchange(8510, "Visa Infinite", False) -> $182.54  | CrossBorder=True -> $251.49
# calculate_visa_interchange(5000, "Visa Classic", False)  -> $72.50
# assign_risk_band(79.0, 1) -> 'Medium Risk'  |  assign_risk_band(79.0, 2) -> 'High Risk'""",
        0.50, 1.22, 7.05, 4.72, code_size=8.1)
    T.add_styled_table(s,
        ["Function", "Inputs", "Output", "Meaning"],
        [
            ["calculate_visa_interchange", "$8,510 | Infinite | Dom", "$182.54", "2.15% base VIP rate"],
            ["calculate_visa_interchange", "$8,510 | Infinite | XB", "$251.49", "+80.7 bps FX (+$68.95)"],
            ["calculate_visa_interchange", "$5,000 | Classic | Dom", "$72.50", "1.45% Classic base"],
            ["assign_risk_band", "Util 79.0% | 1 Late", "Medium Risk", "Below 80% util & <2 late"],
            ["assign_risk_band", "Util 79.0% | 2 Late", "High Risk", "Late >= 2 escalates"],
        ],
        left=7.73, top=1.22, width=5.10, height=4.72,
        col_widths=[1.88, 1.12, 0.85, 1.25], font_size=8.0,
        cell_fills={(4, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (1, 2): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_callout(s, "DRY ENGINEERING PRINCIPLE (DON'T REPEAT YOURSELF)",
                  "Never copy-paste interchange rates across 12 scripts. Encapsulate card fee schedules and policy thresholds inside single documented def functions with default arguments.",
                  style="teal")
    T.add_footer(s, 6, 50, FOOTER_TAG)
    T.set_notes(s, "25:00–45:00 | Writing Reusable Banking Functions",
                "Demonstrate why writing a reusable `def` function beats copy-pasting formulas. Highlight how Visa Infinite domestic interchange ($182.54 on $8,510) jumps by $68.95 to $251.49 on cross-border spend due to the FX bonus. Live-edit Cell 2: flip `late_payments=1` to `2` in `assign_risk_band(79.0, 2)` and watch Medium Risk flip to High Risk.",
                "Run the mini-challenge live: call `calculate_visa_interchange(5000, 'Visa Classic', False)`.",
                "In Cell 2, test `calculate_visa_interchange(5000, 'Visa Classic', False)`—what fee pool does Apex National Bank earn? (Answer: $72.50!)")

    # =========================================================================
    # SLIDE 7: Conditionals, Iteration & Lambda Expressions
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 1 • CONTROL FLOW & LAMBDAS", "If/Elif Policy Trees vs. Inline Lambda Expressions", "CORE 07/35")
    T.add_panel_card(s, 0.50, 1.22, 6.00, 4.72, "EXPLICIT DECISION ROUTING (if / elif / else)", [
        ("Order Matters:", "Python stops at the FIRST True branch—place strict triggers (late >= 2 or util >= 80) first."),
        ("Edge Case Guard:", "Wait—what if util is 79% and late_payments=1? It skips 'High Risk' and lands cleanly in 'Medium Risk'."),
        ("Null Safety Alert:", "In raw Python `np.nan >= 80` returns False! Always check NaNs before running numerical conditionals in production."),
        ("Mod 6 Foresight:", "Hand-written `if/elif` rules are brittle; in Module 6 Decision Trees & Random Forests learn optimal splits automatically from data."),
    ], accent=T.NAVY, body_size=10.0)
    T.add_code_panel(s, "INLINE LAMBDA & APPLY SYNTAX (Concise One-Liners)",
"""# Anonymous inline lambda for quick Pandas column transforms
interchange_fn = lambda amt: round(amt * 0.0185, 2)
txns_preview = [interchange_fn(a) for a in [120.0, 850.0, 2400.0]]
# -> [2.22, 15.72, 44.40]

# Pandas Series.map / apply with lambda vs Vectorized math
# SLOWER (Python callback loop):
# df['est_fee'] = df['prev_quarter_spend'].apply(lambda x: x * 0.0185)

# 100x FASTER (Vectorized NumPy under the hood!):
df['est_fee'] = df['prev_quarter_spend'] * 0.0185""",
        6.75, 1.22, 6.08, 4.72, code_size=8.9)
    T.add_callout(s, "PERFORMANCE BEST PRACTICE",
                  "Use `def` for multi-line auditable business rules and `lambda` for quick throwaway callbacks—but whenever a formula is pure math across columns, vectorize in NumPy/Pandas!",
                  style="gold")
    T.add_footer(s, 7, 50, FOOTER_TAG)
    T.set_notes(s, "45:00–55:00 | Control Flow, Lambdas & Vectorization Bridge",
                "Highlight two huge practical lessons before our 5-minute break: (1) Python evaluates `if/elif/else` top-down and NaN comparisons silently return False; (2) while `lambda` inside `.apply()` is convenient, multiplying an entire column directly (`df['spend'] * 0.0185`) delegates to NumPy and runs up to 100x faster.",
                "Contrast the explicit `if/elif` rules on the left with vectorized column multiplication on the right.",
                "Before we take a 5-minute break: if `credit_utilization_pct` is `NaN`, what does `assign_risk_band(np.nan, 0)` return—and why is that dangerous? (It silently returns 'Low Risk'!)")

    # =========================================================================
    # SLIDE 8: 5-Part Concept Breakdown — NumPy ndarray Engine
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • 5-PART CONCEPT BREAKDOWN", "The NumPy Engine: C-Contiguous Vectorization for Portfolio Scale", "CORE 08/35")
    T.add_five_part_grid(
        s, "NUMPY N-DIMENSIONAL ARRAY (ndarray)",
        what_txt=[("Definition:", "A homogeneous, contiguous block of typed RAM (float64, int64, bool) running C-speed element math without Python loops."),
                  ("Core Contrast:", "Python lists store scattered object pointers; ndarray packs raw values side by side for CPU vectorization.")],
        why_txt=[("Banking Need:", "Looping over 1M Visa authorizations in Python wastes time checking variable types on every item."),
                 ("Vectorization:", "Broadcasting evaluates (arr_26 - arr_25) / arr_25 across all elements in one compiled pass.")],
        how_txt=[("Properties:", "Read .shape, .size, .ndim, .dtype with NO parentheses; convert types via .astype() and shapes via .reshape()."),
                 ("Mutation Rule:", "reshape() keeps the original vector safe, whereas resize() mutates in-place and returns None.")],
        when_txt=[("Best Fit:", "YoY growth telemetry, quarterly (4, 3) matrix sums, and numeric feature matrices entering Scikit-Learn."),
                  ("Watch Out:", "Calling arr.size() throws TypeError ('int' object not callable)—use arr.size or np.size(arr).")],
        visa_txt=[("Business Problem:", "Treasury wants 12-month YoY portfolio growth and Q1–Q4 2025 rollups without fragile spreadsheet links."),
                  ("Worked Walkthrough:", "Vectorized (s26 - s25)/s25 * 100 yields +18.48% avg YoY (+24.75% Feb peak); reshape(4, 3).sum(axis=1) rolls up 4 quarters."),
                  ("Action & Result:", "Delivers audited Q1–Q4 totals ($9.64M -> $10.48M) and underpins every Scikit-Learn model in Modules 5–7.")]
    )
    T.add_callout(s, "UNDER THE HOOD OF SCIKIT-LEARN",
                  "In Modules 5, 6, and 7, `.fit(X_train, y_train)` converts your Pandas DataFrame into a pure NumPy `ndarray` before solving OLS, gradient descent, or K-Means centroids.",
                  style="teal")
    T.add_footer(s, 8, 50, FOOTER_TAG)
    T.set_notes(s, "01:00–01:08 | Introduction to NumPy",
                "Welcome to Hour 2! Now we shift from Python lists of 7 transactions to NumPy arrays handling portfolio-wide numbers. Remember: Python lists hold arbitrary mixed objects, forcing slow per-item type checking. NumPy enforces one uniform dtype (`float64` or `int64`) in contiguous RAM so the CPU processes vectors in C.",
                "Walk through the 5-Part Grid focusing on how `.values` bridges Pandas back to raw NumPy.",
                "Why must all elements inside a single NumPy `ndarray` share the same data type?")

    # =========================================================================
    # SLIDE 9: Vectorized YoY Growth Case Study (+18.48%)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • VECTORIZED TELEMETRY", "No Loops Allowed: +18.48% YoY Portfolio Growth in One Line", "CORE 09/35")
    T.add_fitted_picture(s, f"{CH}/mod2_yoy_growth.png", 0.50, 1.22, 8.20, 4.72)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 2.35, "CELL 3 VECTORIZED CODE", [
        ("Formula:", "yoy_pct = (spend_2026 - spend_2025) / spend_2025 * 100"),
        ("Mean YoY:", "+18.48% across all 12 months (seed=42)"),
        ("Peak Month:", "Feb 2026 (+24.75%: $3.17M → $3.96M)"),
        ("Lowest Month:", "Aug 2026 (+13.53%: $3.42M → $3.89M)"),
    ], accent=T.NAVY, body_size=9.5)
    T.add_panel_card(s, 8.90, 3.72, 3.93, 2.22, "LOOP VS. VECTORIZATION", [
        ("For-Loop Anti-Pattern:", "for i in range(12): out.append((s26[i]-s25[i])/s25[i]*100) — verbose & slow."),
        ("NumPy Broadcasting:", "Element-wise subtraction & division execute simultaneously in compiled C."),
    ], accent=T.TEAL, body_size=9.5)
    T.add_callout(s, "EXECUTIVE INTERPRETATION",
                  "Portfolio volume accelerated into Q1 2026 (+24.75% YoY in Feb) and sustained double-digit expansion every single month—creating urgency for Module 5's spend forecasting model.",
                  style="gold")
    T.add_footer(s, 9, 50, FOOTER_TAG)
    T.set_notes(s, "01:08–01:18 | Vectorized YoY Growth (Cell 3)",
                "Run Cell 3 and show learners why banks use NumPy instead of Python loops across millions of card authorizations: `(spend_2026 - spend_2025) / spend_2025 * 100` calculates all 12 months in one C-speed operation—proving Apex Bank averaged +18.48% YoY growth, peaking at +24.75% in February!",
                "Point to the red dashed mean line (+18.48%) and the gold February peak bar on the right panel.",
                "How would this formula fail if `spend_2025` and `spend_2026` were plain Python lists instead of NumPy arrays? (Answer: `TypeError: unsupported operand type(s) for -: 'list' and 'list'`!)")

    # =========================================================================
    # SLIDE 10: Attributes vs. Functions — The .size() Syntax Trap
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • SYNTAX TRAP #1 (EXAM CRITICAL)", "Attributes vs. Functions: Why arr.size() Throws a TypeError!", "EXAM Q13", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.22, 6.00, 2.35, "THE CLASSIC EXAM TRAP (DO NOT CALL WITH ())", [
        ("Broken Code:", "spend_2025.size()   ← THROWS TypeError!"),
        ("Why It Fails:", "`.size` is a stored INTEGER ATTRIBUTE (12), not a method! Adding `()` tries to call an integer like a function."),
        ("Exact Error:", "TypeError: 'int' object is not callable"),
    ], accent=T.RED, bg=T.RGBColor(0xFD, 0xED, 0xEC), title_color=T.RED, body_size=10.2)
    T.add_panel_card(s, 0.50, 3.72, 6.00, 2.22, "TWO VALID WAYS TO GET TOTAL ELEMENTS", [
        ("1. Property / Attribute (Preferred):", "spend_2025.size  →  12   (NO parentheses!)"),
        ("2. Standalone NumPy Function:", "np.size(spend_2025)  →  12   (Parentheses pass array as argument)"),
        ("Same Rule Applies To:", ".shape  |  .ndim  |  .dtype  |  .T   (ALL attributes, NO parens!)"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_code_panel(s, "CELL 3 VERIFIED PROOF & METADATA TABLE",
"""# Live Catch in Notebook 02 Cell 3:
print(spend_2025.size)     # -> 12   (Attribute: NO ())
print(spend_2025.shape)    # -> (12,) (Attribute: NO ())
print(spend_2025.dtype)    # -> float64
try:
    spend_2025.size()
except TypeError as e:
    print("Caught:", e)    # -> Caught: 'int' object is not callable

# Pandas Bridge Check:
limits = cardholders_df['credit_limit'].values
print(type(limits), limits.shape, limits.size)
# -> <class 'numpy.ndarray'> (1000,) 1000""",
        6.72, 1.22, 6.11, 4.72, code_size=8.8)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q13)",
                  "Exam Rule: Which expression calculates the total number of elements in NumPy? `array_name.size` (or `np.size(array_name)`). Calling `array_name.size()` is ALWAYS wrong!",
                  style="red")
    T.add_footer(s, 10, 50, FOOTER_TAG)
    T.set_notes(s, "01:18–01:28 | The .size vs .size() Attribute Trap",
                "STOP AND SPOTLIGHT THE CLASSIC SYNTAX TRAP! Point directly at `spend_2025.size` vs `spend_2025.size()`. Highlight the caught `TypeError: 'int' object is not callable`. Teach the rule: In NumPy, `.size`, `.shape`, `.ndim`, and `.dtype` are ATTRIBUTES—NO parentheses! Only use parentheses if calling the top-level function `np.size(arr)`.",
                "Run Cell 3 live and show both the caught `TypeError` and the proof `type(cardholders_df['credit_limit'].values) -> numpy.ndarray`.",
                "Quick Check: If `qtr_matrix` is a 4 × 3 quarterly spend array, what does `qtr_matrix.shape` return vs `qtr_matrix.size`? (Answer: `(4, 3)` vs `12`!)")

    # =========================================================================
    # SLIDE 11: Reshaping Arrays — reshape() vs. resize()
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • MATRIX TRANSFORMATION (EXAM Q04)", "reshape() vs. resize(): Non-Destructive Views vs. In-Place Mutation", "EXAM Q04", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_fitted_picture(s, f"{CH}/mod2_reshape_vs_resize.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.30, "CELL 4 QUARTERLY ROLLUP", [
        ("Command:", "qtr_matrix = spend_2025.reshape(4, 3)"),
        ("Check Original:", "spend_2025.shape stays (12,)!"),
        ("Axis Sum:", "qtr_matrix.sum(axis=1) gives 4 quarters:"),
        ("2025 P&L:", "$9.64M → $10.28M → $10.20M → $10.48M"),
    ], accent=T.NAVY, body_size=9.4)
    T.add_panel_card(s, 9.05, 3.68, 3.78, 2.26, "SPELLING & MUTATION TRAP", [
        ("Spelling Alert:", "`resize()` uses 'z'—NOT `resise`!"),
        ("Element Rule:", "`reshape(4,4)` on 12 items raises `ValueError`."),
        ("In-Place Rule:", "`arr.resize((2,6))` returns `None` and overwrites `arr` forever."),
    ], accent=T.RED, body_size=9.4)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q04)",
                  "Which two functions reshape NumPy arrays? `reshape()` AND `resize()`! Know both spellings and remember `reshape()` preserves element count cleanly while `resize()` mutates in-place.",
                  style="gold")
    T.add_footer(s, 11, 50, FOOTER_TAG)
    T.set_notes(s, "01:28–01:40 | Reshaping Arrays: reshape() vs resize()",
                "Walk through Cell 4 converting 12 monthly totals into a 4 Quarters × 3 Months matrix (`spend_2025.reshape(4, 3)`), then summing across `axis=1` to get Q1–Q4 portfolio spend ($9.64M to $10.48M). Contrast `reshape()` vs `resize()` explicitly: BOTH reshape NumPy arrays—watch the 'z' spelling of `resize()`! `reshape()` is non-destructive and must preserve exact total elements (4 × 3 = 12), while `arr.resize()` mutates in-place and can shrink or zero-pad.",
                "Highlight how `spend_2025.shape` remains `(12,)` after `reshape(4, 3)` while `arr_demo.resize((2, 6))` alters `arr_demo` directly.",
                "What happens if I try `spend_2025.reshape(4, 4)` on a 12-element monthly vector? (Answer: `ValueError: cannot reshape array of size 12 into shape (4,4)`!)")

    # =========================================================================
    # SLIDE 12: Casting Types with .astype() vs. Inspecting .dtype
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • DATA TYPE CONVERSION (EXAM Q11)", "Inspecting Metadata (.dtype) vs. Casting Data Types (.astype())", "EXAM Q11", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_code_panel(s, "CELL 4 & 6 VERIFIED TYPE CONVERSION PATTERNS",
"""# 1. Inspecting Type (Read-Only Attribute) vs. Casting (Method)
spend_2025.dtype               # -> dtype('float64')  (READ ONLY)
spend_2025.astype(np.int64)    # -> array([3159521, 3172496, ...]) (CONVERTS!)

# 2. Pandas Memory & Semantics Conversion (Cell 6 on transactions_df)
txns_clean['is_xb_bool']   = txns_clean['is_cross_border'].astype(bool)
txns_clean['merch_cat']    = txns_clean['merchant_category'].astype('category')
txns_clean['amount_int']   = txns_clean['txn_amount'].astype('int64')  # truncates cents!

# 3. Capstone Task #2: Cast credit_limit to whole-dollar int64
limits_int = cardholders_df['credit_limit'].astype('int64')
print(limits_int.iloc[:3].tolist())  # -> [5500, 8400, 9200]""",
        0.50, 1.22, 6.95, 4.72, code_size=8.8)
    T.add_styled_table(s,
        ["Column / Target", "Before", "After .astype(...)", "Banking Benefit / Hazard"],
        [
            ["is_cross_border", "int64 (0/1)", "bool (True/False)", "Clean boolean masks & semantics"],
            ["merchant_category", "object (str)", "category", "~85% RAM reduction on 6,000+ rows"],
            ["credit_limit", "float64", "int64", "Clean whole-dollar display ([5500, 8400])"],
            ["txn_amount → int64", "float64", "int64", "WARNING: truncates cents ($42.99 → $42)!"],
            ["col with NaNs → int64", "float64", "ValueError!", "MUST fillna() before int64 or use 'Int64'!"],
        ],
        left=7.65, top=1.22, width=5.18, height=4.72,
        col_widths=[1.45, 0.90, 1.20, 1.63], font_size=8.3,
        cell_fills={(4, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q11)",
                  "Remember the pairing: `.dtype` ONLY reads the current type (attribute, no parentheses), whereas `.astype()` converts elements to a specified type (method, requires parentheses).",
                  style="teal")
    T.add_footer(s, 12, 50, FOOTER_TAG)
    T.set_notes(s, "01:40–01:50 | Inspecting .dtype vs Converting with .astype()",
                "Finish Hour 2 with `.astype(np.int64)`. Emphasize the exam distinction: `.dtype` only READS the data type, while `.astype()` CONVERTS it. Also flag two practical banking cautions: casting dollars to `int64` truncates cents rather than rounding, and classic NumPy `int64` cannot store `NaN`—if you have missing values you get an `IntCastingNaNError` unless you clean NaNs first or use Pandas nullable `'Int64'`.",
                "Walk through the Before/After conversion table and note the `category` memory savings on `merchant_category`.",
                "If a Visa cardholder has `credit_limit = 5500.99`, what does `.astype('int64')` produce—5501 or 5500? (Answer: 5500—it truncates toward zero!)")

    # =========================================================================
    # SLIDE 13: Hour 2 Quick-Check Gauntlet
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 2 • INTERACTIVE LAB GAUNTLET", "Pre-Break Sprint: Solve 4 NumPy Questions Before Running Code", "CORE 13/35")
    cards = [
        ("CHALLENGE A: METADATA", "shape vs. size", "Given `qtr = np.zeros((4, 3))`:\n• What is `qtr.shape`?\n• What is `qtr.size`?\nAnswer: `(4, 3)` and `12`!", T.NAVY),
        ("CHALLENGE B: CONSTRAINTS", "Invalid Reshape", "What happens when running:\n`spend_2025.reshape(4, 4)`\non a 12-month array?\nAnswer: `ValueError` (12 != 16).", T.RED),
        ("CHALLENGE C: MUTATION", "In-Place resize()", "After `a = np.arange(12)` and `res = a.resize((2, 6))`:\n• What is `res`?\n• What is `a.shape`?\nAnswer: `None` and `(2, 6)`!", T.TEAL),
        ("CHALLENGE D: ATTRIBUTE TRAP", "Callable Bug", "Why does `arr.size()` crash in Python while `np.size(arr)` succeeds?\nAnswer: `.size` is an `int` attribute, not a method!", T.GOLD),
    ]
    for idx, (lbl, title, body, col) in enumerate(cards):
        col_i = idx % 2
        row_i = idx // 2
        T.add_panel_card(s, 0.50 + col_i * 6.26, 1.22 + row_i * 2.44, 6.06, 2.26,
                         f"{lbl}  •  {title}", body.split("\n"), accent=col, body_size=10.2)
    T.add_callout(s, "10-MINUTE BREAK PROTOCOL",
                  "Debrief all 4 answers orally before breaking at 01:50. When we return at 02:00 for Hour 3, we move into Pandas DataFrames, NaNs, and relational joins.",
                  style="navy")
    T.add_footer(s, 13, 50, FOOTER_TAG)
    T.set_notes(s, "01:48–02:00 | Hour 2 Wrap & 10-Minute Break",
                "Run this rapid 2-minute cold-call gauntlet across the room before releasing for the 10-minute break. Have different tables answer Challenge A, B, C, and D without touching their keyboards.",
                "Display all four cards simultaneously and reveal answers one quadrant at a time.",
                "Everyone clear on why `res = a.resize((2,6))` sets `res` to `None`? Never write `a = a.resize(...)` in Python!")

    # =========================================================================
    # SLIDE 14: 5-Part Breakdown — Pandas DataFrames
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • 5-PART CONCEPT BREAKDOWN", "Pandas DataFrames: Labeled Relational Tables Built on NumPy", "CORE 14/35")
    T.add_five_part_grid(
        s, "PANDAS DATAFRAME & SERIES ENGINE",
        what_txt=[("Definition:", "A 2D labeled table holding heterogeneous typed columns (Series) with named row indices, native NaN tokens, and SQL merge/group logic."),
                  ("Core Contrast:", "NumPy handles uniform number blocks; Pandas adds column headers, mixed text/dates, and customer ID alignment.")],
        why_txt=[("Banking Need:", "Card portfolios blend strings (customer_id, card_tier), dates, floats, and missing bureau fields across multiple source tables."),
                 ("Auditability:", "Expressive column selection (.loc) stays safe even if an upstream engineer reorders columns.")],
        how_txt=[("Engine Mechanics:", "Each Pandas Series wraps a contiguous NumPy ndarray underneath (.values extracts raw arrays for Scikit-Learn)."),
                 ("Core Verbs:", "Slice with .loc[label, col] / .iloc[pos, col], aggregate with .groupby(), and audit nulls via .isnull().sum().")],
        when_txt=[("Best Fit:", "Structured ingestion, NaN audits, cohort slicing (79 stressed Platinum cards), and multi-table customer joins."),
                  ("Watch Out:", "Wrap multiple boolean filters in parentheses with & or |—never use Python 'and'/'or' inside Pandas masks.")],
        visa_txt=[("Business Problem:", "Risk needs to reconcile cardholders (1,000), bureau utilization (9 NaNs), and 6,000 Q1 swipes per account."),
                  ("Worked Walkthrough:", "isnull().sum() catches 9 missing utilizations (0.9%) while .loc filters 79 Platinum accounts >75% utilization."),
                  ("Action & Result:", "Hands clean, row-reconciled feature tables straight to Module 4 imputation and Module 6 risk scoring.")]
    )
    T.add_callout(s, "ARCHITECTURAL REMINDER (Q09 & Q14)",
                  "Pandas does NOT reinvent math in pure Python—it adds SQL relational labels and datetime indexing directly ON TOP of NumPy C-arrays.",
                  style="gold")
    T.add_footer(s, 14, 50, FOOTER_TAG)
    T.set_notes(s, "02:00–02:05 | Transition to Hour 3: Pandas Architecture",
                "Welcome back for Hour 3! We saw NumPy handles uniform numerical vectors. Now meet Pandas, which wraps column names, mixed types (strings, dates, booleans), and SQL join engines directly around NumPy arrays.",
                "Use the 5-Part Grid to connect NumPy (Hour 2) cleanly into Pandas DataFrames (Hour 3).",
                "What single attribute extracts the underlying raw NumPy array from a Pandas column `df['credit_limit']`? (Answer: `.values` or `.to_numpy()`!)")

    # =========================================================================
    # SLIDE 15: Creating DataFrames, Custom labels & NaN Audit (Scores Lab)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • DATAFRAME CREATION & NaN AUDITS", "Custom Index 'labels' & Exact Missing Count: Scores (2) vs. Bureau (9)", "EXAM Q07/Q09/Q14", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_fitted_picture(s, f"{CH}/mod2_null_audit.png", 0.50, 1.22, 8.20, 4.72)
    T.add_code_panel(s, "CELL 5 — EXACT SCORES & BUREAU AUDIT",
"""# Scores Lab (custom row index labels='a'..'j')
Scores = pd.DataFrame(exam_data, index=labels)
Scores.isnull().sum()
# -> name: 0, score: 2, attempts: 0, qualify: 0
Scores.isnull().sum().sum()   # -> 2 (Total NaNs)

# Apex National Bank Bureau Audit (1,000 x 6)
bureau_snapshot_df.isnull().sum()
# credit_utilization_pct -> 9  (0.9%, ALL others 0)""",
        8.88, 1.22, 3.95, 2.55, code_size=8.2)
    T.add_panel_card(s, 8.88, 3.90, 3.95, 2.04, "WHY df.isnull().sum() WORKS", [
        ("Boolean Matrix:", "`df.isnull()` returns `True/False` for every cell."),
        ("Math Trick:", "In Python, `True == 1` and `False == 0`."),
        ("Summing:", "`.sum()` totals `True` cells down each column (`axis=0`)."),
    ], accent=T.TEAL, body_size=9.2)
    T.add_callout(s, "MULTI-EXAM CHECKPOINT (Q07, Q09, Q14)",
                  "(1) Missing values appear as `NaN` (Not a Number); (2) In the `Scores` DataFrame with rows d & h empty, total missing = `2`; (3) Count missing per column via `df.isnull().sum()`.",
                  style="red")
    T.add_footer(s, 15, 50, FOOTER_TAG)
    T.set_notes(s, "02:05–02:22 | DataFrame Creation, NaNs & Scores Lab (Cell 5)",
                "Start with the clean 10-row `Scores` DataFrame lab indexed `'a'` through `'j'`. Point out two critical exam facts: (1) Pandas marks missing entries as `NaN`, and (2) `Scores.isnull().sum()` counts per-column nulls (`score: 2`), whereas adding `.sum()` gives grand total (`2`). Then pivot to `bureau_snapshot_df` (1,000 × 6): `bureau_snapshot_df.isnull().sum()` reveals exactly 9 missing `NaN` values (0.9%) inside `credit_utilization_pct`!",
                "Run Cell 5 live. Show `Scores` table highlighting rows `d` (James) and `h` (Laura), plus the 9-NaN red bar on `bureau_snapshot_df`.",
                "Why does `df.isnull().sum()` return integers even though `df.isnull()` returns booleans? (Answer: `True == 1` and `False == 0`!)")

    # =========================================================================
    # SLIDE 16: Selection Mastery — .loc vs. .iloc
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • INDEXING PRECISION", "Label Selection (.loc) vs. Positional Indexing (.iloc)", "CORE 16/35")
    T.add_styled_table(s,
        ["Dimension", "df.loc[row_spec, col_spec]", "df.iloc[row_pos, col_pos]", "Banking / Coding Rule"],
        [
            ["Lookup Basis", "Explicit row & column LABELS", "0-based INTEGER positions", "Never confuse integer ID with index label"],
            ["Slice Stop Bound", "INCLUSIVE (`'d':'f'` includes `'f'`!)", "EXCLUSIVE (`3:6` stops at pos 5!)", "Critical difference when slicing 'a'..'j' rows"],
            ["Boolean Masks", "YES: `.loc[df['tier']=='Platinum']`", "Limited (requires `.to_numpy()` bool)", "ALWAYS use `.loc[mask, cols]` for cohorts"],
            ["Column Selection", "Column strings (`['credit_limit']`)", "Column integer positions (`[:, 4]`)", "Column names resist schema reorder bugs"],
            ["Assignment Safety", "Safe single-step write (`df.loc[...] =`)", "Safe positional write", "Prevents Pandas `SettingWithCopyWarning`"],
        ],
        left=0.50, top=1.22, width=12.333, height=2.60,
        col_widths=[1.8, 3.4, 3.4, 3.733], font_size=9.2
    )
    T.add_code_panel(s, "CELL 5 & 6 LIVE INDEXING COMPARISON",
"""# Compare Label Slicing vs Integer Positional Slicing on Scores ('a'..'j')
Scores.loc['d':'f', ['name', 'score']]   # Returns 3 rows: d, e, f (INCLUSIVE!)
Scores.iloc[3:6, [0, 1]]                 # Returns 3 rows: pos 3, 4, 5 (stops BEFORE 6!)

# Production Filtering Pattern on Apex Bank Cardholders (Cell 6):
plat_high_util = cardholders_df.loc[
    (cardholders_df['card_tier'] == 'Visa Platinum') &
    (cardholders_df['credit_utilization_pct'] > 75),
    ['customer_id', 'annual_income_k', 'credit_limit', 'credit_utilization_pct', 'GoodBad']
]
print("Filtered High-Risk Platinum Cohort:", len(plat_high_util))  # -> 79 accounts""",
        0.50, 3.98, 12.333, 1.98, code_size=8.8)
    T.add_callout(s, "PANDAS OPERATOR SYNTAX TRAP",
                  "Inside boolean masks ALWAYS wrap each condition in parentheses `(cond1) & (cond2)` using `&` (bitwise AND) / `|` (OR)—NEVER Python's `and` / `or` keywords!",
                  style="red")
    T.add_footer(s, 16, 50, FOOTER_TAG)
    T.set_notes(s, "02:22–02:32 | .loc vs .iloc Selection & Boolean Masks",
                "Compare `.loc` (label-based, stop-inclusive) vs `.iloc` (0-based integer position, stop-exclusive). Point out why analysts prefer `.loc[mask, ['col1', 'col2']]` in banking code: if an upstream data engineer inserts a new column into `cardholders_df`, column positions like `.iloc[:, 4]` break silently whereas `'credit_limit'` never drifts.",
                "Highlight the `&` and parentheses requirement in the live `plat_high_util` filter.",
                "Why did `'d':'f'` return 3 rows in `.loc`, while `3:6` also returned 3 rows in `.iloc`?")

    # =========================================================================
    # SLIDE 17: Cohort Filtering & groupby().agg() Rollups
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • COHORT FILTERING & GROUPBY", "79 High-Risk Platinum Accounts & 6,000-Transaction Rollups", "CORE 17/35")
    T.add_fitted_picture(s, f"{CH}/mod2_platinum_hotspot.png", 0.50, 1.22, 8.15, 4.72)
    T.add_code_panel(s, "CELL 6 — GROUPBY AGGREGATION",
"""# Roll up 6,000 Q1 transactions -> customer level
cust_txn_summary = transactions_df.groupby(
    "customer_id", as_index=False
).agg(
    q1_txn_count=("txn_id", "count"),
    q1_txn_total_usd=("txn_amount", "sum"),
    q1_avg_ticket_usd=("txn_amount", "mean"),
    q1_xb_txns=("is_cross_border", "sum")
)
# Output shape: (996 rows x 5 cols) — 4 IDs absent!""",
        8.82, 1.22, 4.01, 2.50, code_size=8.2)
    T.add_panel_card(s, 8.82, 3.85, 4.01, 2.09, "KEY COHORT FINDINGS", [
        ("Platinum Hotspot:", "79 of 332 Platinum holders (23.8%) run >75% credit utilization!"),
        ("Top Infinite Ticket:", "APEX-10899 averages $344.84 per Q1 transaction (vs $87.73 portfolio avg)."),
        ("Schema Mystery:", "`transactions_df` has only 996 unique IDs—4 accounts had zero swipes!"),
    ], accent=T.NAVY, body_size=9.2)
    T.add_callout(s, "NAMED AGGREGATION BEST PRACTICE",
                  "Using `groupby('id', as_index=False).agg(new_col=('src_col', 'func'))` creates flat, clean columns ready for immediate SQL merging—no messy MultiIndex headers!",
                  style="teal")
    T.add_footer(s, 17, 50, FOOTER_TAG)
    T.set_notes(s, "02:32–02:42 | Filtering & groupby().agg() Cohort Discovery",
                "Walk through Cell 6: filter the 79 High-Risk Visa Platinum accounts exceeding 75% utilization (highlighted in Alert Red on the left chart), and aggregate all 6,000 Q1 transactions per `customer_id`. Notice a huge clue right in `cust_txn_summary`: it produces 996 rows, NOT 1,000!",
                "Point to the red >75% Platinum tail on the left and the Top-3 Visa Infinite avg tickets (`$344.84`, `$273.05`, `$212.98`) on the right.",
                "Why did aggregating 6,000 transactions across 1,000 customers return 996 rows instead of 1,000?")

    # =========================================================================
    # SLIDE 18: 5-Part Concept Breakdown — Combining DataFrames
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • 5-PART CONCEPT BREAKDOWN", "Combining Tables: Choosing merge(), join(), or concat()", "EXAM Q06", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_five_part_grid(
        s, "PANDAS DATA COMBINATION TRIO: merge(), join(), concat()",
        what_txt=[("Definition:", "Three relational operators uniting Pandas tables: pd.merge() (SQL key joins), df.join() (index alignment), and pd.concat() (stacking shards)."),
                  ("Core Contrast:", "merge/join align matching customer keys horizontally; concat glues identical monthly extracts top-to-bottom.")],
        why_txt=[("Banking Need:", "CRM demographics, bureau utilization feeds, and daily card swipes live in separate normalized database tables."),
                 ("Integrity Risk:", "Choosing the wrong join type silently deletes inactive accounts and skews average spend and churn KPIs.")],
        how_txt=[("Join Rules:", "Run pd.merge(left, right, on='customer_id', how='left') for 1:1/N:1 merges; pd.concat([jan, feb], ignore_index=True) for stacking."),
                 ("Deprecation Note:", "df.append() was removed in Pandas 2.0—always use pd.concat() instead.")],
        when_txt=[("Best Fit:", "Combining cardholders_df, bureau_snapshot_df, and customer-rolled transactions_df prior to EDA."),
                  ("Watch Out:", "Always assert len(after) == len(before)—an accidental inner join drops dormant customers without any error.")],
        visa_txt=[("Business Problem:", "Rolling 6,000 Q1 transactions up by customer_id produces only 996 active accounts—4 dormant cards had zero swipes."),
                  ("Worked Walkthrough:", "df.join(..., how='inner') silently shrinks the bank from 1,000 -> 996 rows; pd.merge(..., how='left') retains all 1,000 with 4 NaNs."),
                  ("Action & Result:", "Preserves the 4 inactive cardholders cleanly so Module 7 discovers the Dormant (n=195) persona accurately.")]
    )
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q06)",
                  "Exam Rule: What are the three official Pandas methods for combining DataFrames? `merge()`, `join()`, and `concat()`! (Note: `append()` was deprecated & removed in Pandas 2.0).",
                  style="gold")
    T.add_footer(s, 18, 50, FOOTER_TAG)
    T.set_notes(s, "02:42–02:47 | Combining DataFrames Architecture (Q06)",
                "Memorize the trio: `merge()`, `join()`, and `concat()`. Each serves a distinct architectural job: `merge()` is full SQL relational joining on shared columns, `join()` aligns by row index quickly, and `concat()` stacks identical tables vertically (`axis=0`) or side-by-side (`axis=1`).",
                "Walk the 5-Part Grid and note that `df.append()` was removed in modern Pandas 2.x—`pd.concat()` is the unified standard.",
                "If Apex Bank exports 12 monthly CSV files with identical columns, which of the three combines them vertically?")

    # =========================================================================
    # SLIDE 19: The 4 Dormant Customer Loss Shock (1,000 → 996)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 3 • JOIN INTEGRITY CASE STUDY", "Why Inner Joins Silently Drop 4 Dormant Customers (1,000 → 996)", "CORE 19/35")
    T.add_fitted_picture(s, f"{CH}/mod2_merge_join_concat.png", 0.50, 1.22, 7.80, 4.72)
    T.add_styled_table(s,
        ["Method", "Row Result", "What Happened & Why"],
        [
            ["pd.merge(..., how='left')", "1,000 rows", "KEEPS all cardholders! 4 zero-txn dormant accounts receive NaN in txn cols."],
            ["df.join(..., how='inner')", "996 rows", "SILENTLY DROPS 4 accounts with zero Q1 swipes (distorts attrition KPIs!)."],
            ["pd.concat([Jan,Feb,Mar])", "6,000 rows", "Stacks 3 monthly batches (`2,000 x 3`) cleanly with `ignore_index=True`."],
        ],
        left=8.48, top=1.22, width=4.35, height=2.95,
        col_widths=[1.45, 0.90, 2.00], font_size=8.6,
        cell_fills={(1, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True),
                    (0, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True)}
    )
    T.add_panel_card(s, 8.48, 4.30, 4.35, 1.64, "BANKING AUDIT TAKEAWAY", [
        ("Rule:", "ALWAYS check `len(df_after) == len(df_before)` after any merge/join."),
        ("Bridge:", "Those 4 zero-activity accounts preview the **Dormant (n=195)** persona in Module 7!"),
    ], accent=T.RED, body_size=9.3)
    T.add_callout(s, "PRODUCTION DEFENSIVE ASSERTION",
                  "Always embed `assert len(merged) == len(cardholders_df)` (with `how='left'`) in production scripts so silent inner-join data loss fails loudly instead of corrupting dashboards.",
                  style="red")
    T.add_footer(s, 19, 50, FOOTER_TAG)
    T.set_notes(s, "02:47–02:55 | merge/join/concat Row Reconciliation (Cell 7)",
                "Execute Cell 7 and pause for dramatic effect on `996 rows`! Ask the room: where did those 4 customers go?! They had ZERO Q1 transactions! `df.join(..., how='inner')` silently deleted dormant accounts from our portfolio—which would make average spend look artificially higher and blind CMO churn campaigns!",
                "Contrast the Teal/Navy full-retention bars against the Red 996 inner-join bar before taking the 5-minute break at 02:55.",
                "If left-merging creates `NaN` in `q1_txn_count` for those 4 dormant rows, why does Pandas automatically turn integers (`5`) into floats (`5.0`)?")

    # =========================================================================
    # SLIDE 20: 5-Part Concept Breakdown — Executive Chart Selection Matrix
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • EXECUTIVE CHART SELECTION", "Choosing the Right Visual: The 5-Chart Analytics Selection Matrix", "CORE 20/35")
    T.add_styled_table(s,
        ["Analytical Question", "Correct Chart Type", "Matplotlib / Seaborn API", "Visa × Apex Application & Output", "Exam Anchor"],
        [
            ["How did metric X trend over time?", "Line Chart", "ax.plot(x, y, marker='o') / sns.lineplot", "24M interchange climb: $58.5K → $78.7K", "Q03: Straight line segments"],
            ["Do TWO quantitative vars relate?", "Scatter Plot", "ax.scatter(x, y) / sns.scatterplot", "Annual Income ($K) vs Quarterly Spend ($)", "Q05: Two quantitative vars"],
            ["Are there OUTLIERS or group spread gaps?", "Boxplot", "sns.boxplot(x='tier', y='spend')", "Exposes 10 red anomalies >$18K ($30,335)", "Q08: Most useful for outliers"],
            ["What is a continuous variable's shape?", "Histogram + KDE", "sns.histplot(..., kde=True)", "Bimodal Utilization (~20% Good vs ~78% Bad)", "Mod 3 Skewness & Modes"],
            ["How do categories / mixes compare?", "Bar & Heatmap", "sns.barplot / sns.heatmap(annot=True)", "Groceries $131.6K; Contactless 46%–51%", "Correlation & Channel Mix"],
        ],
        left=0.50, top=1.25, width=12.333, height=4.55,
        col_widths=[2.50, 1.55, 2.55, 3.433, 2.30], font_size=9.2,
        cell_fills={(0, 4): (T.RGBColor(0xFE, 0xF9, 0xE7), T.NAVY_DARK, True),
                    (1, 4): (T.RGBColor(0xFE, 0xF9, 0xE7), T.NAVY_DARK, True),
                    (2, 4): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_callout(s, "VISUALIZATION DESIGN RULE (HOUR 4 OPENER)",
                  "Choosing the wrong chart misleads executives: NEVER use a bar chart for two continuous variables, and NEVER rely solely on a mean bar chart when a Boxplot reveals extreme tails!",
                  style="gold")
    T.add_footer(s, 20, 50, FOOTER_TAG)
    T.set_notes(s, "03:00–03:07 | Executive Chart Selection Matrix",
                "Welcome to Hour 4! Display this selection matrix BEFORE running a single plot in Cell 8 so learners internalize chart selection rules. Notice how three rows carry explicit certification checkpoints: Line Chart (`over time with straight line segments`), Scatter Plot (`relationship between two quantitative variables`), and Boxplot (`most useful technique to detect outliers`).",
                "Walk down all 5 rows slowly, connecting each chart type to its exact Visa × Apex metric.",
                "If your CRO asks 'Do high-income customers spend more—and how noisy is that link?', which chart do you build first?")

    # =========================================================================
    # SLIDE 21: Line Charts — Trends Over Time ($58.5K → $78.7K)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • LINE CHARTS (EXAM Q03)", "Line Charts: Connecting Time-Ordered Points with Straight Line Segments", "EXAM Q03", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_fitted_picture(s, f"{CH}/mod2_line_and_scatter.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.30, "LINE CHART MECHANICS (LEFT)", [
        ("Definition:", "Connects ordered time points with straight line segments (`ax.plot`)."),
        ("Telemetry:", "Interchange climbs from $58.45K (Jan 2025) to $78.70K (Dec 2026) — +34.63%."),
        ("Axis Rule:", "Always start time chronologically L→R; avoid non-chronological sorting."),
    ], accent=T.NAVY, body_size=9.5)
    T.add_panel_card(s, 9.05, 3.68, 3.78, 2.26, "CODE ANATOMY (CELL 8)", [
        ("Plot Call:", "`ax.plot(monthly['month'], monthly['visa_interchange_rev']/1e3, marker='o')`"),
        ("Storytelling:", "Always pair callout annotations (`Jan $58.5K` → `Dec Peak $78.7K`) so C-suite eyes lock onto change."),
    ], accent=T.TEAL, body_size=9.4)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q03)",
                  "Exact exam phrasing: A **Line Chart** displays data points connected by straight line segments—ideal for continuous revenue or spend trends across consecutive time periods.",
                  style="gold")
    T.add_footer(s, 21, 50, FOOTER_TAG)
    T.set_notes(s, "03:07–03:15 | Line Charts & Time-Series Telemetry (Cell 8 Left)",
                "Zoom into the left panel of Cell 8 (`Line Chart`). Emphasize the textbook definition tested on the exam: a Line Chart connects sequential data points with straight line segments to reveal trajectory over time. Here Apex's interchange revenue expands steadily from $58.45K to $78.70K.",
                "Highlight both callout boxes on the line chart and point out how scaling to `$K` keeps y-axis ticks clean.",
                "What visual distortion happens if you sort a time-series DataFrame alphabetically by month name (`Apr`, `Aug`, `Dec`) before calling `ax.plot()`?")

    # =========================================================================
    # SLIDE 22: Scatter Plots — Two Quantitative Variables (Exam Q05)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • SCATTER PLOTS (EXAM Q05)", "Scatter Plots: Examining Relationships Between Two Quantitative Variables", "EXAM Q05", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_fitted_picture(s, f"{CH}/mod2_line_and_scatter.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.35, "SCATTER INSIGHTS (RIGHT)", [
        ("Two Quant Vars:", "X = `annual_income_k` ($K), Y = `prev_quarter_spend` ($)."),
        ("Positive Slope:", "Higher income drives higher quarterly spend (`r = +0.81` core)."),
        ("Color Hue Bonus:", "Adding `hue='card_tier'` exposes tier stratification + **10 outliers (red rings >$18K)**!"),
    ], accent=T.TEAL, body_size=9.5)
    T.add_panel_card(s, 9.05, 3.72, 3.78, 2.22, "WHEN SCATTER BEATS TABLES", [
        ("Summary Failure:", "Simple averages cannot show nonlinear slopes, fanned variance (heteroscedasticity), or isolated VIP anomalies."),
        ("Next Step (Mod 3):", "We quantify scatter tightness mathematically with Pearson `r`."),
    ], accent=T.NAVY, body_size=9.4)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q05)",
                  "Exact exam phrasing: Which visualization examines the relationship between **two quantitative variables**? **Scatter Plot**! Use `hue=` only to layer a 3rd categorical variable cleanly.",
                  style="gold")
    T.add_footer(s, 22, 50, FOOTER_TAG)
    T.set_notes(s, "03:15–03:21 | Scatter Plots for Bivariate Relationships (Cell 8 Right)",
                "Now shift focus to the right panel of Cell 8 (`Scatter Plot`). Why does a Scatter Plot matter? Whenever you need to examine the relationship between TWO quantitative variables—like Annual Income and Quarterly Spend—a scatter plot exposes trend slope, spread, and anomalous clusters immediately. Notice the red rings hovering above $18,000 even at modest incomes!",
                "Point directly at the red-ringed outliers on the scatter plot above the Signature/Infinite bands.",
                "In this scatter plot, look at the points ringed in red near `$60K–$90K` income spending `$20K–$30K` per quarter—do they follow the main trend?")

    # =========================================================================
    # SLIDE 23: Boxplots — #1 Weapon for Outlier Detection (Exam Q08)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • BOXPLOTS FOR OUTLIER DETECTION (EXAM Q08)", "Boxplots: Isolating the 10 Extreme Anomalies (APEX-10642 at $30,335)", "EXAM Q08", badge_bg=T.RED, badge_fg=T.WHITE)
    T.add_fitted_picture(s, f"{CH}/mod2_boxplot_and_hist.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.35, "ANATOMY OF A BOXPLOT (LEFT)", [
        ("Box Bounds:", "25th pct (`Q1`) to 75th pct (`Q3`) = Interquartile Range (`IQR`)."),
        ("Center Bar:", "Median (`Q2`) — stays calm despite extreme spend!"),
        ("Whiskers:", "`1.5 × IQR` rule beyond `Q1`/`Q3`."),
        ("Red Fliers:", "Points outside whiskers flag **10 anomalies >$18K** (led by Classic `APEX-10642: $30,335`)!"),
    ], accent=T.RED, body_size=9.3)
    T.add_panel_card(s, 9.05, 3.72, 3.78, 2.22, "TIER MIX INSIGHT", [
        ("VIP Trap Preview:", "A global cutoff slices into normal Visa Infinite spend (~$8.5K median). Tier-grouped boxplots prove you need **Tier-Aware Winsorization** in Module 4!"),
    ], accent=T.NAVY, body_size=9.4)
    T.add_callout(s, "CERTIFICATION EXAM CHECKPOINT (Q08)",
                  "Exact exam phrasing: What is the **most useful visualization technique to detect outliers** in a dataset? **Boxplot**! Look specifically for extreme dots beyond the 1.5×IQR whiskers.",
                  style="red")
    T.add_footer(s, 23, 50, FOOTER_TAG)
    T.set_notes(s, "03:21–03:28 | Boxplots & Outlier Discovery (Cell 9 Left)",
                "Tell the room directly: if a stakeholder or certification exam asks 'What is the most useful visualization technique to detect outliers?'—the answer is ALWAYS **Boxplot**! Point right at the 10 glowing red dots above $18,000, especially `APEX-10642`, a Visa Classic cardholder spending $30,335.30 in one quarter!",
                "Highlight both the Classic outlier at $30,335 and the natural upward step of Visa Infinite boxes.",
                "Looking at the Boxplot in Cell 9, would you trust a simple average spend for Visa Classic without investigating that $30,335 outlier first?")

    # =========================================================================
    # SLIDE 24: Histograms + KDE — Bimodal Credit Risk Discovery
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • DISTRIBUTIONS & RISK MODES", "Histograms + KDE: Exposing Bimodal Utilization (~20% Good vs. ~78% Bad)", "CORE 24/35")
    T.add_fitted_picture(s, f"{CH}/mod2_boxplot_and_hist.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.35, "RIGHT PANEL DECONSTRUCTION", [
        ("Histogram:", "Groups continuous `credit_utilization_pct` into equal bins showing shape."),
        ("KDE Overlay:", "Smooth Kernel Density curve highlighting two distinct peaks (`bimodal`)."),
        ("Good Peak:", "Healthy `Good=1` (`n=692`) clusters sharply near **~20% utilization**."),
        ("Bad Peak:", "Distressed `Bad=0` (`n=308`) surges near **~78% utilization**!"),
    ], accent=T.TEAL, body_size=9.3)
    T.add_panel_card(s, 9.05, 3.72, 3.78, 2.22, "THE PORTFOLIO AVERAGE ILLUSION", [
        ("Mean = 35.48%:", "Virtually NO typical customer sits at 35%—the mean falls right into the hollow valley between healthy transactors and distressed revolvers!"),
    ], accent=T.GOLD, body_size=9.4)
    T.add_callout(s, "FEATURE SIGNAL PREVIEW (MODULES 3 & 6)",
                  "That bimodal chasm directly drives `r = -0.559` correlation (Module 3) and explains why Logistic Regression achieves `0.8463 ROC-AUC` using utilization as its #1 risk predictor (Module 6).",
                  style="teal")
    T.add_footer(s, 24, 50, FOOTER_TAG)
    T.set_notes(s, "03:28–03:32 | Histogram + KDE Bimodal Discovery (Cell 9 Right)",
                "Zoom into the right panel of Cell 9: overlaying Good (`n=692`) vs Bad (`n=308`) histograms with KDE reveals a dramatic truth invisible to summary tables. The average utilization is 35.48%, yet almost nobody sits at 35%! Good accounts peak near 20%, and Defaulted accounts surge around 78%—right past our 75% warning threshold!",
                "Point directly at the valley around 40–50% separating the two KDE peaks.",
                "If a single portfolio metric says 'Avg Utilization is a healthy 35.48%', why would a CRO still lose millions without seeing this histogram?")

    # =========================================================================
    # SLIDE 25: Seaborn Bar Charts & Heatmaps (6,000 Transactions)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • EXECUTIVE CATEGORY & CHANNEL MATRIX", "Seaborn Bar & Annotated Heatmap: $526.4K Q1 Swipe Telemetry", "CORE 25/35")
    T.add_fitted_picture(s, f"{CH}/mod2_merchant_dashboard.png", 0.50, 1.22, 8.35, 4.72)
    T.add_panel_card(s, 9.05, 1.22, 3.78, 2.35, "CATEGORY RANKING (LEFT)", [
        ("Groceries:", "$131,573 (#1 everyday staple anchor)"),
        ("Dining:", "$117,366 (#2 high-frequency discretionary)"),
        ("E-Commerce:", "$111,009 (#3 digital wallet spend)"),
        ("Travel / Fuel / Lux:", "$75.1K / $61.0K / $30.4K"),
    ], accent=T.NAVY, body_size=9.4)
    T.add_panel_card(s, 9.05, 3.72, 3.78, 2.22, "CHANNEL HEATMAP (RIGHT)", [
        ("Contactless Rules:", "45.5%–50.7% share across EVERY merchant category (50.7% peak at Luxury Retail)."),
        ("E-Com Token:", "Consistent 30.1%–31.9% digital tokenization footprint."),
    ], accent=T.TEAL, body_size=9.4)
    T.add_callout(s, "EXECUTIVE HEATMAP TIP",
                  "Whenever displaying percentages or correlations inside `sns.heatmap(...)`, ALWAYS set `annot=True, fmt='.1f'` so executives read exact numbers instead of guessing color gradients!",
                  style="navy")
    T.add_footer(s, 25, 50, FOOTER_TAG)
    T.set_notes(s, "03:32–03:36 | Seaborn Category Bar & Auth Heatmap (Cell 10)",
                "Run Cell 10 showing both category totals across all 6,000 Q1 transactions and an annotated channel-mix heatmap. Groceries ($131.6K), Dining ($117.4K), and E-Commerce ($111.0K) anchor everyday volume, while Contactless tap-to-pay dominates ~46% to 51% across every merchant vertical.",
                "Highlight `annot=True, fmt='.1f'` on the heatmap and explain why cross-tab percentages (`normalize='index'`) beat raw counts when comparing categories of different sizes.",
                "Why did we normalize across rows (`pd.crosstab(..., normalize='index')`) before plotting this heatmap instead of plotting raw transaction counts?")

    # =========================================================================
    # SLIDE 26: Matplotlib OOP (`fig, ax`) vs. pyplot State-Machine
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • VISUALIZATION ENGINEERING", "Matplotlib OOP (fig, ax) vs. pyplot: Building Executive Dashboards", "CORE 26/35")
    T.add_code_panel(s, "LEGACY PYPLOT STATE-MACHINE (Fragile on Subplots)",
"""import matplotlib.pyplot as plt
plt.plot(x, y)
plt.title("My Chart")
# Problem: Global active-axis state gets messy in 1x2 or 2x2 grids!""",
        0.50, 1.22, 6.00, 1.95, code_size=8.9)
    T.add_code_panel(s, "PRODUCTION OOP API (fig, axes = plt.subplots) — USED EVERYWHERE IN NB02",
"""fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.0), dpi=220)
sns.boxplot(data=df, x="card_tier", y="prev_quarter_spend", ax=axes[0])
axes[0].set_title("Boxplot: Outlier Detection")
axes[0].axhline(18000, color="#C0392B", linestyle="--")

sns.histplot(good_util, kde=True, ax=axes[1])
axes[1].set_title("Bimodal Utilization Distribution")
fig.tight_layout()""",
        0.50, 3.30, 6.00, 2.64, code_size=8.7)
    T.add_panel_card(s, 6.72, 1.22, 6.11, 4.72, "FAQ: MATPLOTLIB VS. SEABORN RULE OF THUMB", [
        ("Use Seaborn (`sns.*`) When:", "You want rich statistical graphics directly from a Pandas DataFrame in 1–3 lines (`boxplot`, `histplot`, `scatterplot`, `heatmap`)."),
        ("Use Matplotlib (`fig, ax`) When:", "You need side-by-side multi-panel layouts (`plt.subplots(1, 2)`), executive thresholds (`ax.axhline`), custom callouts (`ax.annotate`), or 220+ DPI exports for board decks."),
        ("The Magic Handshake:", "Pass `ax=axes[0]` directly inside any Seaborn call (`sns.boxplot(..., ax=axes[0])`) to combine Seaborn's concise syntax with Matplotlib's pixel-level control!"),
        ("Mandatory Export Hygiene:", "Always finish multi-panel dashboards with `fig.tight_layout()` so titles and rotated date labels never overlap."),
    ], accent=T.TEAL, body_size=9.9)
    T.add_callout(s, "EXECUTIVE REPORTING STANDARD",
                  "Every multi-chart figure in this entire 16-hour program (including your Module 7 CMO Capstone) uses `fig, axes = plt.subplots(...)` + Seaborn `ax=` injection + `dpi=220`.",
                  style="gold")
    T.add_footer(s, 26, 50, FOOTER_TAG)
    T.set_notes(s, "03:36–03:40 | Matplotlib OOP vs Seaborn Integration",
                "Address one of the most frequent learner questions: 'When do I use Matplotlib vs Seaborn?' Rule of thumb: use Seaborn to generate statistical charts from DataFrames in 1–3 lines, and pass `ax=axes[i]` inside a Matplotlib `fig, axes = plt.subplots()` grid to control layout, titles, thresholds, and executive annotations cleanly.",
                "Highlight `ax=axes[0]` and `fig.tight_layout()` in the production snippet.",
                "What happens if you omit `fig.tight_layout()` when plotting two side-by-side charts with rotated dates?")

    # =========================================================================
    # SLIDE 27: Module 2 Capstone Practice Lab Brief (Cell 11)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • HANDS-ON CAPSTONE LAB (CELL 11)", "12-Minute Engineering Sprint: Solve 4 Tasks for Apex Data Eng Lead", "LAB 27/35", badge_bg=T.TEAL, badge_fg=T.WHITE)
    tasks = [
        ("TASK 1 • NUMPY RESHAPE", "Reshape `active_cards` (first 24 months of `monthly_portfolio_df`) into a `(2, 12)` array (2 years × 12 months), verify `.shape` and `.size`, and compute each year's average active cards.", T.NAVY),
        ("TASK 2 • TYPE CASTING", "Cast `cardholders_df['credit_limit']` to whole-dollar `int64` using `.astype('int64')`, verify the new `.dtype`, and print the first 3 integer limits.", T.TEAL),
        ("TASK 3 • MERGE & TOP-3 LEADERBOARD", "Combine `cardholders_df` with `transactions_df` customer rollups via `pd.merge(..., how='left')`, filter to `Visa Infinite`, and rank the **Top 3 Cardholders** by average Q1 transaction ticket.", T.GOLD),
        ("TASK 4 • PRODUCTION NaN AUDIT", "Execute `bureau_snapshot_df.isnull().sum()` (and chained total) to prove exactly how many missing entries and what column we hand off to Module 4.", T.RED),
    ]
    for i, (t_head, t_body, acc) in enumerate(tasks):
        col_i = i % 2
        row_i = i // 2
        T.add_panel_card(s, 0.50 + col_i * 6.26, 1.22 + row_i * 2.44, 6.06, 2.26,
                         t_head, [t_body], accent=acc, body_size=10.2)
    T.add_callout(s, "LAB TIMER: 12 MINUTES INDEPENDENT CODING (03:32 – 03:44)",
                  "Attempt all 4 tasks in Cell 11 BEFORE scrolling to the reference solution. Remember: NO `.size()` parentheses, use `how='left'` so dormant accounts don't disappear!",
                  style="gold")
    T.add_footer(s, 27, 50, FOOTER_TAG)
    T.set_notes(s, "03:40–03:50 | Module 2 Capstone Practice Lab (Cell 11)",
                "Give learners 10–12 minutes to complete the 4 Capstone Engineering tasks in Cell 11 independently before walking through the verified output on the next slide. Circulate to catch `.size()` TypeError bugs and verify everyone uses `how='left'` on Task 3.",
                "Project the 4 task cards clearly while learners work in Colab/Jupyter.",
                "In Task 1, if we have 24 monthly `active_cards` counts across 2 years × 12 months, which axis do we average over (`axis=0` or `axis=1`) to get one mean per year?")

    # =========================================================================
    # SLIDE 28: Capstone Lab Verified Outputs (Zero Drift)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • VERIFIED LAB OUTPUTS", "Module 2 Capstone Solutions: Exact Reconciled seed=42 Results", "CORE 28/35")
    top3 = M["top_inf"]
    T.add_styled_table(s,
        ["Task", "Canonical Code Snippet", "Verified Exact Stdout (seed=42)"],
        [
            ["1. Reshape & Mean", "cards_2y = monthly_df['active_cards'].values.reshape(2, 12); cards_2y.mean(axis=1)", f"shape=(2, 12), size=24 | 2025 Avg={M['active_25_avg']}, 2026 Avg={M['active_26_avg']}"],
            ["2. Cast Limits", "limits_int = cardholders_df['credit_limit'].astype('int64')", "dtype: int64 | First 3: [5500, 8400, 9200]"],
            ["3. Top-3 Infinite", "m_left[m_left['card_tier']=='Visa Infinite'].nlargest(3, 'q1_avg_ticket')",
             f"#1 {top3[0]['customer_id']} (${top3[0]['q1_avg_ticket']:.2f}) | #2 {top3[1]['customer_id']} (${top3[1]['q1_avg_ticket']:.2f}) | #3 {top3[2]['customer_id']} (${top3[2]['q1_avg_ticket']:.2f})"],
            ["4. Bureau NaN Audit", "bureau_snapshot_df.isnull().sum()", "credit_utilization_pct: 9 NaNs (0.9%) | All other 5 cols: 0"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.10,
        col_widths=[1.85, 5.20, 5.283], font_size=9.5,
        cell_fills={(2, 2): (T.RGBColor(0xFE, 0xF9, 0xE7), T.NAVY_DARK, True),
                    (3, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_kpi_card(s, 0.50, 4.48, 3.00, 1.48, "ACTIVE CARDS 2025→26", f"{M['active_25_avg']} → {M['active_26_avg']}", "+41.9 active cards/mo (+5.2%)", accent=T.NAVY)
    T.add_kpi_card(s, 3.61, 4.48, 3.00, 1.48, "INTEGER LIMIT CAST", "[5500, 8400, 9200]", "dtype='int64' verified", accent=T.TEAL)
    T.add_kpi_card(s, 6.72, 4.48, 3.00, 1.48, "#1 INFINITE AVG TICKET", f"${top3[0]['q1_avg_ticket']:.2f}", f"{top3[0]['customer_id']} ($7,110 Qtr spend)", accent=T.GOLD)
    T.add_kpi_card(s, 9.83, 4.48, 3.00, 1.48, "BUREAU MISSINGNESS", "9 NaNs (0.9%)", "Handoff to Module 4 Imputer", accent=T.RED, val_color=T.RED)
    T.add_callout(s, "LAB DEBRIEF CHECKPOINT",
                  "Notice APEX-10899 earns $150.27K and spent $7,110.28 across very few high-value luxury/travel swipes ($344.84 avg ticket)—classic affluent travel profile!",
                  style="teal")
    T.add_footer(s, 28, 50, FOOTER_TAG)
    T.set_notes(s, "03:50–03:53 | Capstone Lab Solution Walkthrough",
                "Compare everyone's notebook output against these 4 verified KPIs: `(2, 12)` `.size == 24`, active cards climbing from 800.4 to 842.3, `[5500, 8400, 9200]` integer limits, APEX-10899 leading Visa Infinite at $344.84/swipe, and exact 9 NaNs in bureau_snapshot_df.",
                "Walk through the 4 rows of the reconciliation table slowly so learners debug any mismatch immediately.",
                "Did anyone notice `q1_txn_count` turned into `5.0` floats on Task 3—and can you explain why? (4 dormant NaNs forced float64 upcast!)")

    # =========================================================================
    # SLIDE 29: Top 6 Production Pitfalls in Module 2
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • DEFENSIVE ENGINEERING", "The 6 Module 2 Traps That Break Production Risk Pipelines", "CORE 29/35")
    T.add_styled_table(s,
        ["#", "Silent Trap / Bug", "What Goes Wrong", "Exact Production Fix"],
        [
            ["1", "Calling arr.size()", "Raises `TypeError: 'int' object is not callable`", "Use `arr.size` (no parens) or `np.size(arr)`"],
            ["2", "Confusing reshape() vs resize()", "`arr.resize()` mutates array in-place & returns `None`", "Use `arr.reshape()` cleanly; remember `'resize'` Z spelling"],
            ["3", "Silent Inner Joins", "`how='inner'` quietly deletes 4 dormant customers (1,000→996)", "Default to `how='left'` + assert `len` preservation"],
            ["4", "Trying to convert with .dtype", "`.dtype` is read-only metadata—cannot cast columns", "Use `series.astype('int64')` / `'category'` / `bool`"],
            ["5", "NaN Int-Column Crash", "Classic NumPy `int64` cannot store `NaN` (`5.0` float upcast)", "Impute `fillna()` first or cast to Pandas nullable `'Int64'`"],
            ["6", "Mean Bar Chart Without Boxplot", "Summary mean hides 10 extreme spend anomalies (`$30,335`)", "Always pair summary tables with `sns.boxplot` + `histplot`"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68,
        col_widths=[0.45, 2.75, 4.55, 4.583], font_size=9.5,
        cell_fills={(r, 1): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True) for r in range(6)}
    )
    T.add_callout(s, "QUIZ & CODE-REVIEW GUARDRAIL",
                  "Every single item on this 6-row table maps either to a real production banking outage or a direct certification exam trap!",
                  style="red")
    T.add_footer(s, 29, 50, FOOTER_TAG)
    T.set_notes(s, "03:53–03:55 | Top 6 Module 2 Production Pitfalls",
                "Project this 6-Pitfall table from Chapter 2 Section 2.8 as your daily coding checklist: `.size()`, `reshape/resize`, inner-join attrition, `.dtype` vs `.astype()`, NaN-to-float64 upcasting, and trusting means without boxplots.",
                "Walk row by row and ask learners which pitfall bit them today during the 4-hour build.",
                "Which of these 6 pitfalls silently changes business KPIs WITHOUT throwing an error? (Traps #3 Silent Inner Join and #6 Unchecked Outliers!)")

    # =========================================================================
    # SLIDE 30: Certification Checkpoints Q03–Q06
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • CERTIFICATION CHECKPOINTS (1 OF 3)", "Official Exam Drills: Q03 – Q06 (Visualization & Combining)", "EXAM Q03–06", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    qs1 = [
        ("Q03 • LINE CHART", "Which chart displays data points connected by straight line segments (e.g., 24-month interchange growth)?", "ANSWER: Line Chart (`ax.plot`), tracking continuous change over sequential time.", T.NAVY),
        ("Q04 • RESHAPING ARRAYS", "Which TWO functions reshape arrays in NumPy?", "ANSWER: `reshape()` (non-destructive view) AND `resize()` (in-place mutation — note the 'z'!).", T.TEAL),
        ("Q05 • SCATTER PLOT", "Which visualization examines the relationship between TWO quantitative variables?", "ANSWER: Scatter Plot (`sns.scatterplot(x='annual_income_k', y='prev_quarter_spend')`).", T.NAVY_MID),
        ("Q06 • COMBINING DATA", "Which THREE Pandas functions combine multiple DataFrames?", "ANSWER: `merge()`, `join()`, and `concat()` (`pd.merge` 1,000, `inner join` 996, `concat` 6,000).", T.RED),
    ]
    for i, (qh, qq, qa, acc) in enumerate(qs1):
        T.add_panel_card(s, 0.50 + (i % 2) * 6.26, 1.22 + (i // 2) * 2.44, 6.06, 2.26,
                         qh, [("Question:", f" {qq}"), ("Verified Key:", f" {qa.replace('ANSWER: ','')}")], accent=acc, body_size=9.9)
    T.add_callout(s, "CERTIFICATION BANK TRACEABILITY",
                  "All 12 Module 2 questions (Q03–Q14) in `29Q_Certification_Bank.docx` are answered verbatim across Slides 30–32.",
                  style="gold")
    T.add_footer(s, 30, 50, FOOTER_TAG)
    T.set_notes(s, "03:55–03:56 | Certification Review Q03–Q06",
                "Rapid-fire exam drill Part 1 covering Q03 through Q06: (Q03) straight line segments = Line Chart; (Q04) reshaping NumPy arrays = `reshape()` & `resize()`; (Q05) two quantitative variables = Scatter Plot; (Q06) combining Pandas tables = `merge()`, `join()`, `concat()`.",
                "Cover the bottom answer line mentally or ask the room to shout out each answer before revealing.",
                "Everyone crystal clear on both `reshape()` and `resize()` (with a 'z') for Q04?")

    # =========================================================================
    # SLIDE 31: Certification Checkpoints Q07–Q10
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • CERTIFICATION CHECKPOINTS (2 OF 3)", "Official Exam Drills: Q07 – Q10 (NaNs, Boxplots & Scores Lab)", "EXAM Q07–10", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    qs2 = [
        ("Q07 • MISSING TOKEN", "How does Pandas display missing values in numeric DataFrames (like row 'd' James & 'h' Laura)?", "ANSWER: `NaN` (Not a Number — detected by `.isnull()` / `.isna()`).", T.NAVY),
        ("Q08 • OUTLIER DETECTION", "What is the most useful visualization technique to detect outliers in a dataset?", "ANSWER: Boxplot (`sns.boxplot`), exposing all 10 spend anomalies >$18K beyond 1.5×IQR whiskers.", T.RED),
        ("Q09 • SCORES LAB AUDIT", "In the 10-row `Scores` DataFrame (`labels='a'..'j'`), how many total missing (`NaN`) values exist?", "ANSWER: `2` (`d: James` and `h: Laura`, verified via `Scores.isnull().sum().sum() == 2`).", T.TEAL),
        ("Q10 • PANDAS ARCHITECTURE", "True or False — and which library sits underneath: Is Pandas built directly ON TOP of NumPy?", "ANSWER: `NumPy`! Pandas DataFrames store typed columns on top of contiguous NumPy `ndarray` blocks.", T.NAVY_MID),
    ]
    for i, (qh, qq, qa, acc) in enumerate(qs2):
        T.add_panel_card(s, 0.50 + (i % 2) * 6.26, 1.22 + (i // 2) * 2.44, 6.06, 2.26,
                         qh, [("Question:", f" {qq}"), ("Verified Key:", f" {qa.replace('ANSWER: ','')}")], accent=acc, body_size=9.9)
    T.add_callout(s, "CERTIFICATION TRAP ALERT (Q08 vs Q09)",
                  "Remember Q08 (`Boxplot` for outliers) and Q09 (`2` missing values in `Scores`, NOT `9`—`9` is our Apex `bureau_snapshot_df` count!). Read the DataFrame name carefully!",
                  style="red")
    T.add_footer(s, 31, 50, FOOTER_TAG)
    T.set_notes(s, "03:56–03:57 | Certification Review Q07–Q10",
                "Rapid-fire exam drill Part 2 covering Q07 through Q10. Highlight the distinction between the 10-row `Scores` DataFrame (`2 NaNs`: James and Laura) and Apex's 1,000-row `bureau_snapshot_df` (`9 NaNs` in utilization).",
                "Read each question aloud and confirm unanimous agreement across Q07–Q10.",
                "In Q08, why does a Histogram NOT flag individual outlier accounts as clearly as a Boxplot? (Tiny single-count outlier bars near $30K are nearly invisible at y=1!)")

    # =========================================================================
    # SLIDE 32: Certification Checkpoints Q11–Q14
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • CERTIFICATION CHECKPOINTS (3 OF 3)", "Official Exam Drills: Q11 – Q14 (Types, NumPy & Attributes)", "EXAM Q11–14", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    qs3 = [
        ("Q11 • TYPE CONVERSION", "Which method converts array/column elements to a specific data type (e.g., `float64` → `int64`)?", "ANSWER: `.astype()` (`arr.astype(np.int64)`). Never confuse with read-only `.dtype`!", T.TEAL),
        ("Q12 • STACK COMPANION", "Which Python library works alongside Pandas for high-speed numerical arrays and mathematical operations?", "ANSWER: `NumPy` (`import numpy as np`).", T.NAVY),
        ("Q13 • ELEMENT COUNT", "Which attribute calculates the total number of elements in a NumPy array without throwing an error?", "ANSWER: `array_name.size` (or `np.size(arr)`). NEVER `array_name.size()`!", T.RED),
        ("Q14 • COUNTING NaNs", "Which Pandas expression counts missing values per column in a DataFrame?", "ANSWER: `df.isnull().sum()` (or `df.isna().sum()`).", T.NAVY_MID),
    ]
    for i, (qh, qq, qa, acc) in enumerate(qs3):
        T.add_panel_card(s, 0.50 + (i % 2) * 6.26, 1.22 + (i // 2) * 2.44, 6.06, 2.26,
                         qh, [("Question:", f" {qq}"), ("Verified Key:", f" {qa.replace('ANSWER: ','')}")], accent=acc, body_size=9.9)
    T.add_callout(s, "41% OF YOUR CERTIFICATION LOCKED IN",
                  "Congratulations! Mastering Q03–Q14 means you have conquered 12 of the 29 items on the final Visa × Apex National Bank Certification Exam.",
                  style="teal")
    T.add_footer(s, 32, 50, FOOTER_TAG)
    T.set_notes(s, "03:57–03:58 | Certification Review Q11–Q14",
                "Close out the 12-item exam check with Q11–Q14: `.astype()`, `NumPy`, `.size` (no parens!), and `df.isnull().sum()`. Remind learners that 12/29 exam points = 41% of their certification grade!",
                "Highlight `.size` (no parentheses) one final time.",
                "If I want BOTH column counts AND the grand total across all columns, what extra token do I chain onto `df.isnull().sum()`? (Answer: another `.sum()`!)")

    # =========================================================================
    # SLIDE 33: All-In-One 12-Item Rapid Exam Cheat Sheet
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • ONE-GLANCE REFERENCE", "Module 2 Certification Cheat Sheet: All 12 Exam Anchors (Q03–Q14)", "CORE 33/35")
    T.add_styled_table(s,
        ["Q#", "Topic Tested", "Verified Exact Answer", "Apex Proof"],
        [
            ["Q03", "Straight line segments over time", "Line Chart", "Interchange $58.5K→$78.7K"],
            ["Q04", "Two array reshaping functions", "reshape() & resize()", "Qtr (4, 3) sum $9.64M→$10.48M"],
            ["Q05", "Two quantitative variables", "Scatter Plot", "Income ($K) vs Spend ($) + 10 fliers"],
            ["Q06", "Three Pandas combine tools", "merge(), join(), concat()", "1,000 left vs 996 inner (-4)"],
            ["Q07", "Missing value marker", "NaN (Not a Number)", "d=James, h=Laura; Bureau 9 NaNs"],
            ["Q08", "Best outlier detector", "Boxplot", "Exposes 10 anomalies ($30,335)"],
        ],
        left=0.50, top=1.22, width=6.05, height=4.68, col_widths=[0.55, 2.00, 1.70, 1.80], font_size=8.8
    )
    T.add_styled_table(s,
        ["Q#", "Topic Tested", "Verified Exact Answer", "Apex Proof"],
        [
            ["Q09", "Missing values in Scores lab", "2", "Scores.isnull().sum().sum() == 2"],
            ["Q10", "Foundation beneath Pandas", "NumPy", ".values returns numpy.ndarray"],
            ["Q11", "Convert array element dtype", "astype()", "credit_limit.astype('int64')"],
            ["Q12", "Numerical companion to Pandas", "NumPy", "C-speed YoY +18.48% vectorized"],
            ["Q13", "Total elements in NumPy array", "arr.size (NO parens!)", "qtr.size == 12; .size() throws error"],
            ["Q14", "Count missing per column", "df.isnull().sum()", "credit_utilization_pct == 9"],
        ],
        left=6.78, top=1.22, width=6.05, height=4.68, col_widths=[0.55, 2.00, 1.70, 1.80], font_size=8.8
    )
    T.add_callout(s, "STUDY TIP FOR COHORT REVIEW",
                  "Print or bookmark Slide 33—every single syntax nuance (`resize` with Z, `astype()` vs `.dtype`, `arr.size` without parens) sits side by side.",
                  style="gold")
    T.add_footer(s, 33, 50, FOOTER_TAG)
    T.set_notes(s, "03:58–03:59 | One-Glance Exam Summary Sheet",
                "Give learners a 30-second scan of Slide 33 uniting all 12 Module 2 exam answers on one clean visual sheet.",
                "Pause for screenshots or notebook bookmarking.",
                "Any single item across Q03–Q14 that feels less than 100% automatic right now?")

    # =========================================================================
    # SLIDE 34: Program Synthesis — Code → Stats → ML
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • DAY 1 ARCHITECTURAL THREAD", "How Module 2 Engineering Connects Business Economics to ML Models", "CORE 34/35")
    T.add_chevron_flow(s, [
        ("MOD 1 (1h)", "Four-Party P&L\n& Mandates", "$3.85M Spend,\n$5K FP Loss,\nCRISP-DM", T.NAVY, T.WHITE),
        ("MOD 2 (4h)", "Python, NumPy,\nPandas & Viz", "9 NaNs, 4 Dormant,\n10 Outliers, 79 Plat", T.TEAL, T.WHITE),
        ("MOD 3 (1h)", "Descriptive\nStatistics", "Skew 2.515, Mean\nvs Med, r = -0.559", T.NAVY_MID, T.WHITE),
        ("MOD 4 (2h)", "EDA & Feature\nPipelines", "Med Impute, P99\nWinsor, A34 OHE", T.GOLD, T.NAVY_DARK),
        ("MOD 5–7 (8h)", "Regression, Classif.\n& Clustering", "Lasso R2 .981,\nLogReg AUC .846,\nK=4 Sil .579", T.RED, T.WHITE),
    ], top=1.28, height=1.78)
    T.add_panel_card(s, 0.50, 3.30, 6.00, 2.62, "THREE ARTIFACTS HANDED OFF FROM MOD 2", [
        ("1. The 9 Missing Bureau Values:", "Identified via `bureau_snapshot_df.isnull().sum()` — repaired in Mod 4 via Median Imputation."),
        ("2. The 10 Extreme Spend Outliers:", "Exposed via `sns.boxplot` (`$20.4K–$30.3K`) — quantified via Skewness `2.515` in Mod 3."),
        ("3. The 4 Dormant Zero-Txn Accounts:", "Caught via `inner` vs `left` join (`996 vs 1,000`) — profiled in Mod 7 segmentation."),
    ], accent=T.NAVY, body_size=9.8)
    T.add_panel_card(s, 6.75, 3.30, 6.08, 2.62, "COHORT READINESS METRICS ACHIEVED", [
        ("Code Confidence:", "Every learner can write clean Python functions, vectorized NumPy slices, and zero-loss left merges."),
        ("Visual Literacy:", "Knows when to reach for Line vs Scatter vs Boxplot vs Histogram vs Annotated Heatmap."),
        ("Hour Tally:", "5 of 16 program hours complete (31% done). Up next: Hour 6 Formal Descriptive Statistics!"),
    ], accent=T.TEAL, body_size=9.8)
    T.add_callout(s, "SINGLE-PARTNER CONTINUITY PAYOFF",
                  "Notice how the exact same `APEX-10642` anomaly ($30,335), 9 NaNs, and 4 dormant accounts evolve cleanly from visual detection in Mod 2 to statistical proof in Mod 3 and modeling in Mod 4–7!",
                  style="navy")
    T.add_footer(s, 34, 50, FOOTER_TAG)
    T.set_notes(s, "03:59–03:59 | Day 1 Architecture Thread",
                "Step back and show the big picture across Hours 1–5: Module 1 defined WHY we analyze, Module 2 built HOW we wrangle and plot in Python, and our three discoveries (9 NaNs, 10 outliers, 4 dormant rows) hand directly off into Module 3's formal statistics.",
                "Trace the 5-stage Chevron left to right showing Modules 1–7 on one continuous pipeline.",
                "What happened to those 4 dormant customers when someone mistakenly ran `.join(..., how='inner')`? (Quietly vanished—never again!)")

    # =========================================================================
    # SLIDE 35: Bridge to Module 3
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "HOUR 4 • CLOSEOUT & HANDOFF", "Bridge to Module 3: From Visual Intuition to Descriptive Statistics", "CORE 35/35")
    T.add_kpi_card(s, 0.50, 1.25, 2.95, 1.55, "MEAN VS. MEDIAN GAP", "$3,851 vs $2,964", "2.515 right skew (Mod 3)", accent=T.GOLD)
    T.add_kpi_card(s, 3.63, 1.25, 2.95, 1.55, "RANGE EXPLOSION", "+120.0% Spread", "Vs IQR +3.5% resistance", accent=T.RED, val_color=T.RED)
    T.add_kpi_card(s, 6.76, 1.25, 2.95, 1.55, "DEFAULT SIGNAL", "r = -0.559", "Util% vs GoodBad link", accent=T.TEAL)
    T.add_kpi_card(s, 9.89, 1.25, 2.94, 1.55, "COLLINEARITY ALERT", "r = +0.999", "PrevSpend vs AvgMoSpend", accent=T.NAVY)

    T.add_panel_card(s, 0.50, 3.05, 12.333, 2.82, "WHAT HAPPENS NEXT IN MODULE 3 (03_Descriptive_Stats_Portfolio.ipynb — 1 HOUR)", [
        ("Central Tendency & Outlier Pull:", "Prove mathematically why 10 Boxplot anomalies ($19.5K–$30.3K) yank Mean ($3,850.91) $887 above Median ($2,963.57)."),
        ("Dispersion & Symmetry Rules:", "Calculate sample Variance (`ddof=1`), Std Dev, IQR, and Pearson Skewness across all 4 Visa tiers."),
        ("Pearson vs. Spearman Correlation:", "Understand exact `[-1, +1]` bounds (`r = -0.559` credit risk, `r = +0.999` collinearity) and why outliers break Pearson on raw spend."),
        ("3 Certification Exam Questions:", "Module 3 covers Q15–Q17 (`Range vs IQR/SD`, `Skewness direction`, `Correlation bounds -1 to +1`)."),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "CLOSING FACILITATOR PROMPT",
                  "Reflection before Module 3: Which single Python/Pandas trap today (`.size()` vs `.size`, `inner` vs `left` join, or `.dtype` vs `.astype()`) saved your team the biggest future headache?",
                  style="gold")
    T.add_footer(s, 35, 50, FOOTER_TAG)
    T.set_notes(s, "03:59–04:00 | Module 2 Close & Bridge to Module 3",
                "Bridge cleanly into Module 3: 'Now that you command Python, NumPy, Pandas, and Seaborn, in Module 3 (1 Hour) we turn visual intuition into formal Descriptive Statistics—proving mathematically why Mean != Median when outliers strike, measuring spread via IQR vs Range, and quantifying risk via correlation bounds (-1 <= r <= 1).' Transition cleanly to `03_Descriptive_Stats_Portfolio.ipynb`.",
                "Highlight the 4 KPI preview cards showing the exact numbers waiting in Module 3.",
                "Which single trap today—`.size()`, silent `inner join`, or `.astype()` vs `.dtype`—saved you the biggest future production headache?")
