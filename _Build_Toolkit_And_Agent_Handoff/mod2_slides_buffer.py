import json
from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

FOOTER_TAG = "Module 2: Buffer & Deep-Dive Reserve"

with open("/home/antigravity/work/mod2_metrics.json") as f:
    M = json.load(f)


def build_buffer_slides(prs):
    # =========================================================================
    # SLIDE 36: Buffer Divider
    # =========================================================================
    s = T.add_blank_slide(prs)
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = T.NAVY_DARK
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    bar.fill.solid(); bar.fill.fore_color.rgb = T.GOLD; bar.line.fill.background()

    tb = s.shapes.add_textbox(Inches(0.65), Inches(0.85), Inches(12.0), Inches(0.42))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "FACILITATOR BUFFER & DEEP-DIVE RESERVE  •  SLIDES 36–50 (FLEXIBLE PADDING / COACHING CLINICS)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.65), Inches(1.40), Inches(12.0), Inches(1.15))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.text_frame.paragraphs[0].add_run() if hasattr(tf2, 'text_frame') else tf2.paragraphs[0].add_run()
    r2.text = "Module 2 Deep-Dive Clinics,\nSyntax Traps & Socratic Boardroom Debates"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(32); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tracks = [
        ("TRACK A • INTERNALS (37–41)", "Memory layout (Python vs NumPy), axis=0/1 mental model, np.resize cyclic trap, SettingWithCopyWarning, Nullable Int64.", T.TEAL),
        ("TRACK B • SQL & VIZ CLINIC (42–45)", "Merge cardinality validate='1:1', Boxplot outlier debate (APEX-10642), Pie/dual-axis anti-patterns, Colab troubleshooting.", T.GOLD),
        ("TRACK C • SCALE & DRILLS (46–50)", "np.select vectorized fees, named groupby flattening, 10-term Glossary, 6 Rapid Flashcards & Keys.", T.RED),
    ]
    for i, (th, tb_txt, acc) in enumerate(tracks):
        T.add_panel_card(s, 0.65 + i * 4.08, 3.00, 3.88, 2.55, th, [tb_txt],
                         accent=acc, bg=T.RGBColor(0x22, 0x29, 0x7A), title_color=T.GOLD, body_size=10.5)
        for shp in list(s.shapes)[-1:]:
            if shp.has_text_frame:
                for p in shp.text_frame.paragraphs[1:]:
                    for run in p.runs:
                        run.font.color.rgb = T.WHITE

    T.add_callout(s, "WHEN TO DEPLOY RESERVE SLIDES",
                  "Deploy Slides 37–50 if your engineering cohort completes Cell 11 early or if learners ask deep architectural questions during Q&A.",
                  style="gold", left=0.65, top=5.85, width=12.04, height=0.82)
    tb_f = s.shapes.add_textbox(Inches(0.65), Inches(6.95), Inches(12.0), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = f"Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  {FOOTER_TAG}  •  Slide 36 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "BUFFER SLIDE 36 | Deep-Dive Reserve Directory",
                "Slides 36–50 give you 15 high-value technical clinics, live debugging patterns, Socratic debates, and flashcards if your cohort finishes the 4-hour core curriculum early.",
                "Pick the exact track matching your room's questions—e.g. Track A for engineering depth or Track C for exam readiness.",
                "Which area would give your team the biggest immediate boost right now: Pandas memory/axis mastery, SQL merge integrity, or syntax speed drills?")

    # =========================================================================
    # SLIDE 37: Deep-Dive Memory Layout (Python Lists vs NumPy ndarray)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 37/50 • INTERNALS CLINIC", "Under the Hood: Why Python Lists Crawl vs. Contiguous NumPy C-Arrays", "BUFFER 37/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.22, 5.95, 4.72, "PYTHON LIST = POINTER CHASING (SLOW)", [
        ("Memory Layout:", "Each element is a 28-byte PyObject boxed separately on the heap; list holds 8-byte pointers scattered across RAM."),
        ("Loop Penalty:", "Every `+` or `*` checks `isinstance(x, float)` at runtime inside bytecode!"),
        ("Visa Impact:", "Scanning 10M daily authorizations in pure Python lists burns seconds per feature and stalls batch SLAs."),
    ], accent=T.RED, body_size=10.2)
    T.add_panel_card(s, 6.88, 1.22, 5.95, 4.72, "NUMPY ndarray = CONTIGUOUS 8-BYTE BLOCKS (FAST)", [
        ("Memory Layout:", "Single metadata header (`dtype=float64`, `shape=(1000,)`, `strides=(8,)`) + raw packed binary vector in L1/L2 CPU cache."),
        ("SIMD Vectorization:", "C/AVX2 CPU instructions multiply 4–8 balances in a single hardware clock cycle!"),
        ("Zero-Copy Views:", "`.reshape(4, 3)` changes only the `shape`/`strides` header—zero bytes duplicated in RAM!"),
    ], accent=T.TEAL, body_size=10.2)
    T.add_callout(s, "WHY THIS EXPLAINS ALL THREE MOD 2 RULES",
                  "Because NumPy arrays pack uniform bytes contiguously: (1) homogeneous `dtype` is mandatory, (2) `.size`/`.shape` are fast C-struct attributes, and (3) `reshape()` returns an instant view!",
                  style="gold")
    T.add_footer(s, 37, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 37 | Memory Architecture Deep-Dive",
                "If engineers ask why Pandas cannot store strings and ints inside the same float64 column efficiently, show Slide 37: NumPy gains its 50–100x throughput from packing homogeneous 8-byte numbers side by side for CPU cache and SIMD instructions.",
                "Contrast scattered Python PyObject pointers on the left with contiguous L1-cached bytes on the right.",
                "How much extra RAM does Python burn storing 1M boxed floats vs one contiguous float64 NumPy vector? (Roughly 4x–5x more RAM due to 28-byte object headers + pointers!)")

    # =========================================================================
    # SLIDE 38: Clinic — axis=0 vs axis=1 Mental Model
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 38/50 • MENTAL MODEL CLINIC", "Ending the Confusion Forever: axis=0 (Down Rows) vs. axis=1 (Across Cols)", "BUFFER 38/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Expression", "Axis Collapses...", "Input Shape", "Output Meaning at Visa × Apex"],
        [
            ["qtr_matrix.sum(axis=1)", "Axis 1 (3 months ACROSS)", "(4 Quarters, 3 Months)", "(4,) → Q1–Q4 total portfolio spend ($9.64M → $10.48M)"],
            ["qtr_matrix.mean(axis=0)", "Axis 0 (4 quarters DOWN)", "(4 Quarters, 3 Months)", "(3,) → Average spend in Month 1 vs 2 vs 3 of every quarter"],
            ["cards_2y.mean(axis=1)", "Axis 1 (12 months ACROSS)", "(2 Years, 12 Months)", "(2,) → Capstone Task 1 avg active cards (2025: 800.4, 2026: 842.3)"],
            ["bureau_df.isnull().sum(axis=0)", "Axis 0 (1,000 rows DOWN)", "(1,000 Accts, 6 Cols)", "(6,) → Default! Returns 9 missing in `credit_utilization_pct`"],
            ["bureau_df.isnull().sum(axis=1)", "Axis 1 (6 cols ACROSS)", "(1,000 Accts, 6 Cols)", "(1,000,) → Missing columns PER CUSTOMER (identifies the 9 rows!)"],
            ["pd.concat([Jan, Feb, Mar], axis=0)", "Stacked vertically DOWN", "3 × (2,000, 7)", "(6,000, 7) → Full Q1 transactions table"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68,
        col_widths=[3.10, 2.35, 2.15, 4.733], font_size=9.1
    )
    T.add_callout(s, "UNBREAKABLE MNEMONIC RULE",
                  "`axis=0` ALWAYS walks DOWN index 0 (the rows), collapsing/stacking vertically. `axis=1` ALWAYS walks ACROSS index 1 (the columns), collapsing/joining horizontally!",
                  style="navy")
    T.add_footer(s, 38, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 38 | axis=0 vs axis=1 Clinic",
                "Walk learners through the Golden Rule of NumPy/Pandas axes: `axis=i` specifies WHICH dimension gets collapsed (for reductions like `.sum()`) or grown (for `pd.concat`). Notice how `bureau_df.isnull().sum(axis=1) > 0` lets you pull the exact 9 customer rows missing credit utilization!",
                "Highlight rows 3 and 5 (`sum(axis=0)` vs `sum(axis=1)`) side by side.",
                "What does `bureau_df[bureau_df.isnull().sum(axis=1) > 0]` return? (The exact 9 customer rows with missing bureau values!)")

    # =========================================================================
    # SLIDE 39: Deep-Dive — arr.resize() vs. np.resize()
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 39/50 • NUMPY EDGE CASE", "Hidden Edge Case: ndarray.resize() Zero-Pads vs. np.resize() Cyclic Fill", "BUFFER 39/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "SIDE-BY-SIDE EXECUTION DIFFERENCE IN PYTHON 3.12 / NUMPY",
"""import numpy as np
# Case A: Method a.resize(new_shape) -> IN-PLACE, returns None, ZERO-PADS extras
a = np.array([10, 20, 30, 40])
ret = a.resize((2, 3))
print(ret)   # -> None! (mutates 'a' directly!)
print(a)     # -> [[10, 20, 30], [40,  0,  0]]   <-- PADDED WITH ZEROS!

# Case B: Top-level np.resize(b, new_shape) -> RETURNS NEW ARRAY, CYCLES elements!
b = np.array([10, 20, 30, 40])
c = np.resize(b, (2, 3))
print(b.shape)  # -> (4,)  (Original untouched!)
print(c)        # -> [[10, 20, 30], [40, 10, 20]] <-- CYCLIC REPEAT WARNING!""",
        0.50, 1.22, 7.60, 4.72, code_size=8.8)
    T.add_panel_card(s, 8.30, 1.22, 4.53, 4.72, "WHY RISKS ENGINEERS AUDIT THIS", [
        ("1. Silent Zero Padding:", "Growing a spend vector with `a.resize((15,))` injects artificial `$0` months—dragging average spend down silently!"),
        ("2. Silent Data Recycling:", "Growing with `np.resize(b, (15,))` clones Q1 months cyclically (`Jan, Feb, Mar...`)—fabricating phantom revenue!"),
        ("3. Memory Aliasing Crash:", "`a.resize()` fails with `ValueError: cannot resize an array that references or is referenced by another array` if another view exists!"),
        ("Recommendation:", "ONLY use `.reshape()` for dimension changes; pad missing months explicitly via `np.pad(..., constant_values=np.nan)`."),
    ], accent=T.RED, body_size=9.7)
    T.add_callout(s, "PRODUCTION CODE SAFETY",
                  "In code reviews, always flag unguarded `.resize()` calls when element count changes—`ValueError` on mismatch in `.reshape()` is a feature, not a bug!",
                  style="red")
    T.add_footer(s, 39, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 39 | In-Place vs Functional Resize Edge Case",
                "Even seasoned Python analysts rarely know that `a.resize()` zero-pads new slots while `np.resize(b)` repeats earlier values cyclically! Both corrupt financial metrics if invoked carelessly when dimensions don't match—which is why `.reshape()` strict conservation is our production standard.",
                "Walk line by line through Case A (`[40, 0, 0]`) vs Case B (`[40, 10, 20]`).",
                "If a Visa portfolio has 11 months of actuals, why should you NEVER use `np.resize(rev, 12)` to forecast December? (It blindly copies January spend into December!)")

    # =========================================================================
    # SLIDE 40: Clinic — SettingWithCopyWarning & Chained Indexing
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 40/50 • PANDAS DEBUGGING CLINIC", "Eliminating SettingWithCopyWarning: Single-Step .loc Assignment", "BUFFER 40/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "ANTI-PATTERN (CHAINED INDEXING) VS. SAFE PANDAS 2.x/3.x SYNTAX",
"""# DANGEROUS ANTI-PATTERN (May silently fail to modify cardholders_df!):
df_bad = cardholders_df[cardholders_df['card_tier'] == 'Visa Classic']
df_bad['risk_flag'] = 1   # SettingWithCopyWarning: value set on a copy of a slice!

# ALSO DANGEROUS (Two sequential bracket lookups):
cardholders_df[cardholders_df['prev_quarter_spend'] > 13899]['spend_capped'] = 13899

# MANDATORY PRODUCTION FIX (Single-step .loc OR explicit .copy()):
# Pattern 1: Explicit independent subset copy
classic_df = cardholders_df.loc[cardholders_df['card_tier'] == 'Visa Classic'].copy()
classic_df['risk_flag'] = 1

# Pattern 2: In-place mutation via single .loc[row_mask, col_name]
cardholders_df.loc[cardholders_df['prev_quarter_spend'] > 13899, 'spend_capped'] = 13899""",
        0.50, 1.22, 8.15, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.85, 1.22, 3.98, 4.72, "PANDAS COPY-ON-WRITE REALITY", [
        ("Why Chaining Breaks:", "Sequential `df[mask][col] = val` evaluates `__getitem__` first (returning an ambiguous view or copy), then tries `__setitem__` on a temporary object!"),
        ("Pandas 3.0 Notice:", "Pandas 3.0+ enables Copy-on-Write by default—chained writes NEVER mutate the original DataFrame and fail completely!"),
        ("2 Golden Rules:", "(1) Always add `.copy()` when slicing out cohorts (`txns_clean = transactions_df.copy()`); (2) Always write back with single-step `df.loc[mask, col] = val`."),
    ], accent=T.NAVY, body_size=9.6)
    T.add_callout(s, "NOTEBOOK HYGIENE CHECK",
                  "Notice every notebook (`01` through `07`) starts downstream feature engineering with `df_prep = cardholders_df.copy()` and edits columns cleanly via `.loc` or vector assignment.",
                  style="gold")
    T.add_footer(s, 40, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 40 | SettingWithCopyWarning & Copy-on-Write",
                "Show learners why `df[mask][col] = val` triggers the dreaded `SettingWithCopyWarning` (and breaks outright in Pandas 3.0+). Teach two non-negotiable habits: `.copy()` whenever extracting a working cohort, and single-step `df.loc[row_mask, col] = val` whenever mutating values.",
                "Highlight line 10 (`txns_clean` pattern) and Pattern 2 (`.loc` cap assignment that anticipates Module 4 Winsorization).",
                "Spot the exact bug in `cardholders_df[cardholders_df['age'] < 25]['tier'] = 'Starter'`—how do you rewrite it in one safe statement?")

    # =========================================================================
    # SLIDE 41: Clinic — Why 5 Became 5.0 (Classic NumPy int64 vs Nullable Int64)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 41/50 • SCHEMA DRIFT CLINIC", "Why Integer Transaction Counts Turned Into '5.0' Floats After pd.merge()", "BUFFER 41/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.22, 6.00, 4.72, "ROOT CAUSE (PHASE 2 PLAYBOOK FAQ #3)", [
        ("What Happened in Cell 7:", "Before merging, `cust_txn_summary['q1_txn_count']` had dtype `int64` (`[5, 6, 8...]`)."),
        ("After how='left' Merge:", "4 dormant accounts had no Q1 rows, inserting `NaN` into `q1_txn_count`!"),
        ("IEEE-754 Upcast:", "Classic NumPy `int64` has NO bit representation for `NaN`—only `float64` does! Pandas silently upcast all 1,000 rows (`5 → 5.0`)!"),
        ("Downstream Risk:", "Downstream APIs or JSON serializers expecting integers (`\"txn_count\": 5`) choke on `5.0` or `NaN`."),
    ], accent=T.RED, body_size=9.9)
    T.add_code_panel(s, "TWO PRODUCTION FIXES AFTER LEFT MERGE",
"""# Fix A (When Missing Means Literally Zero Transactions — Preferred for Counts):
enriched = cardholders_df.merge(cust_txn_summary, on="customer_id", how="left")
enriched["q1_txn_count"] = enriched["q1_txn_count"].fillna(0).astype("int64")
# Now dormant accounts have clean integer 0 (5.0 -> 5)!

# Fix B (When Missingness MUST Stay Distinct From Zero — Nullable Pandas Int64):
enriched["q1_txn_count_nullsafe"] = enriched["q1_txn_count"].astype("Int64")  # Capital 'I'!
# Holds [5, 6, <NA>, 4] cleanly without degrading into float64!""",
        6.72, 1.22, 6.11, 4.72, code_size=8.7)
    T.add_callout(s, "DOMAIN SEMANTICS RULE (ZERO VS MISSING)",
                  "In transaction logs (`q1_txn_count`), no match in a left join genuinely means **0 transactions** (`fillna(0)`). In bureau feeds (`credit_utilization_pct`), missing does NOT mean 0% debt—NEVER zero-fill!",
                  style="teal")
    T.add_footer(s, 41, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 41 | FAQ #3: Float Upcast from NaNs",
                "Whenever a sharp learner asks 'Wait—why did `q1_txn_count` print `5.0` instead of `5` in Cell 7?', pull up Slide 41 immediately! Because 4 dormant cardholders had zero Q1 swipes, `how='left'` inserted `NaN`, forcing NumPy's `int64` column to upcast to `float64`. Contrast when `fillna(0).astype('int64')` is valid (activity counts) vs dangerous (bureau credit utilization!).",
                "Point out capital `'Int64'` (Pandas nullable integer) vs lowercase `'int64'` (NumPy C integer).",
                "Why is `.fillna(0)` safe for `q1_txn_count` after a transaction merge, yet catastrophic for `credit_utilization_pct` in `bureau_snapshot_df`?")

    # =========================================================================
    # SLIDE 42: Deep-Dive — SQL Merge Cardinality & validate=
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 42/50 • RELATIONAL INTEGRITY CLINIC", "Preventing Cartesian Row Explosions with pd.merge(..., validate=)", "BUFFER 42/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Cardinality", "Scenario at Visa × Apex Bank", "Silent Risk Without Validation", "Mandatory validate= Flag"],
        [
            ["one_to_one (1:1)", "`cardholders_df` + `bureau_snapshot_df` on `customer_id`", "Duplicate customer rows multiply portfolio spend $3.85M → $7.7M!", "validate='one_to_one'"],
            ["many_to_one (m:1)", "`transactions_df` (6K) + `cardholders_df` (1K) on `customer_id`", "Duplicate CRM key explodes 6K txns into 12K fake swipes!", "validate='many_to_one'"],
            ["one_to_many (1:m)", "`cardholders_df` (1K) + monthly statements", "Row count expected to grow; must verify sum before/after", "validate='one_to_many'"],
            ["many_to_many (m:m)", "Both tables contain duplicate join keys", "Cartesian product multiplies N × M rows (`1,000 × 6,000 = 6M`!) — OOM crash!", "NEVER accidental; block with validate"],
        ],
        left=0.50, top=1.22, width=12.333, height=3.15,
        col_widths=[1.85, 3.30, 4.70, 2.483], font_size=9.2
    )
    T.add_code_panel(s, "DEFENSIVE BANKING JOIN PATTERN",
"""merged_bureau = pd.merge(
    cardholders_df, bureau_snapshot_df, on="customer_id",
    how="left", validate="one_to_one", indicator=True
)
assert merged_bureau["_merge"].eq("both").all(), "Unexpected missing bureau key!" """,
        0.50, 4.52, 12.333, 1.42, code_size=8.9)
    T.add_callout(s, "SQL TO PANDAS EQUIVALENCE RULE",
                  "Passing `validate='one_to_one'` and `indicator=True` in `pd.merge()` transforms silent SQL fan-out bugs into instant unit-test assertions.",
                  style="gold")
    T.add_footer(s, 42, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 42 | Join Cardinality & Fan-Out Protection",
                "In enterprise data engineering, silent Cartesian joins (`many_to_many`) double-count revenue in executive reports more often than any other bug. Show how adding `validate='one_to_one'` guarantees our $3.85M quarterly spend stays exactly $3,850,911.53.",
                "Point to the `indicator=True` column `_merge` proving 100% key reconciliation.",
                "If `cardholders_df` somehow had 2 duplicate rows for `APEX-10642`, how fast would `pd.merge(..., how='left')` turn $30,335 into $60,670 without `validate=`?")

    # =========================================================================
    # SLIDE 43: Socratic Boardroom Debate — APEX-10642 ($30,335 Classic Anomaly)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 43/50 • SOCRATIC BOARDROOM DEBATE", "Debate: Delete, Cap, or Investigate APEX-10642 ($30,335 Visa Classic)?", "DEBATE 43/50", badge_bg=T.RED, badge_fg=T.WHITE)
    stances = [
        ("STANCE 1: DELETE ROWS > $18K (NAIVE ANALYST)", [
            ("Claim:", "'It's an obvious data-entry typo—just drop all 10 red boxplot points before training!'"),
            ("Fatal Flaw:", "Throwing away rows shrinks training coverage, hides fraud/money-laundering velocity, and fails if real VIP spend surges in production!"),
        ], T.RED),
        ("STANCE 2: KEEP RAW $30,335 UNCHANGED (DO NOTHING)", [
            ("Claim:", "'Never alter ground-truth accounting ledger dollars—keep raw $30,335 in regression!'"),
            ("Fatal Flaw:", "Least-squares OLS minimizes SQUARED errors (`($30k-$4k)^2`); just 10 anomalies hijack regression slopes and stretch Range +120%!"),
        ], T.GOLD),
        ("STANCE 3: WINSORIZE + BINARY AUDIT FLAG (PRO STANDARD)", [
            ("Claim:", "'Cap at Tier-Aware P99 ($13,899) into `spend_capped` AND preserve `spend_outlier_flag=1`!'"),
            ("Why It Wins:", "Protects OLS coefficients & scaling stability while passing an explicit audit alert to fraud teams and tree models (Module 4)!"),
        ], T.TEAL),
    ]
    for i, (st_h, st_items, acc) in enumerate(stances):
        tc = T.RGBColor(0x9A, 0x6B, 0x00) if acc == T.GOLD else acc
        T.add_panel_card(s, 0.50 + i * 4.18, 1.25, 3.98, 4.65, st_h, st_items, accent=acc, title_color=tc, body_size=9.9)
    T.add_callout(s, "BRIDGE TO MODULES 3 & 4 DEBATE PROTOCOL",
                  "Divide the room into 3 tables (3 mins debate): defend Stance 1, 2, or 3 in front of Apex's Chief Risk Officer—then preview how Module 4 proves Stance 3 wins.",
                  style="navy")
    T.add_footer(s, 43, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 43 | Socratic Debate on APEX-10642 Outlier",
                "Pose the exact Cell 9 question as a boardroom role-play: Classic account APEX-10642 shows $30,335.30 trailing spend (more than triple Visa Classic averages!). Split the cohort into three teams to argue Delete vs Keep Raw vs Cap+Flag—setting up Module 3 Skewness and Module 4 P99 Winsorization cleanly.",
                "Highlight how squared errors in Module 5 Regression amplify outliers exponentially.",
                "Ask a fraud ops lead in the room: could $30,335 on an $80K Classic account represent compromised credentials or commercial reselling—meaning deleting the row destroys signal?")

    # =========================================================================
    # SLIDE 44: Visualization Clinic — Executive Visual Anti-Patterns
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 44/50 • VISUALIZATION ETHICS CLINIC", "Boardroom Chart Anti-Patterns: Truncated Y-Axes, Pies & Rainbow Scales", "BUFFER 44/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Visual Anti-Pattern", "How It Deceives Banking Executives", "Visa × Apex Corrected Design"],
        [
            ["Exploded 3D Pie Charts", "Human eyes misjudge wedge angles/area—Classic vs Platinum shares look distorted.", "Clean sorted horizontal `sns.barplot` with exact dollar/pct labels (`$131.6K`)."],
            ["Truncated Bar Y-Axis", "Starting bar charts at 30% default instead of 0% exaggerates a 2% swing into panic.", "Bar heights MUST start at 0; line trends may zoom y-axis ONLY with clear ticks."],
            ["Unannotated Heatmap", "Pure color squares force CFOs to squint at a colorbar instead of reading numbers.", "Always pass `annot=True, fmt='.1f'` + perceptually uniform `YlGnBu` palette."],
            ["Raw Count Category Bars", "Comparing E-Com vs Luxury swipe counts hides that Contactless share is ~50% across both.", "Cross-tab normalize (`normalize='index' * 100`) before heatmap plotting."],
            ["Rainbow ('jet') Colormap", "Non-linear luminance creates false edges at cyan/yellow that don't exist in data.", "Use sequential `YlGnBu`/`Blues` or diverging `RdBu_r` centered cleanly at 0."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68,
        col_widths=[2.65, 4.75, 4.933], font_size=9.3
    )
    T.add_callout(s, "EDWARD TUFTE DATA-INK RATIO PRINCIPLE",
                  "Every chart inside an executive slide deck should maximize signal (annotations, direct data labels, benchmark reference lines) and eliminate 3D/grid chartjunk.",
                  style="gold")
    T.add_footer(s, 44, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 44 | Boardroom Visualization Anti-Patterns",
                "Remind analysts that charts in banking committees drive capital allocation and credit policy. Walk through these 5 executive chart rules—especially zero-baseline bars, annotated heatmaps, and avoiding rainbow colormaps.",
                "Connect row 4 back to Slide 25's merchant × channel heatmap (`normalize='index'`).",
                "When IS it acceptable NOT to start the Y-axis at zero? (Line charts of macro stock/spend trends—like Slide 21 starting at $55K—where relative slope matters, whereas bar lengths encode zero-based magnitude!)")

    # =========================================================================
    # SLIDE 45: Live Classroom Colab & JupyterLite Troubleshooting Playbook
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 45/50 • LAB TROUBLESHOOTING KIT", "Rapid Room Rescue: Top 5 Live Notebook Errors & 10-Second Fixes", "BUFFER 45/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Error / Symptom in Colab or JupyterLite", "Root Cause", "10-Second Facilitator Fix"],
        [
            ["`NameError: name 'cardholders_df' is not defined`", "Learner jumped to Cell 5+ without running Cell 1, or Colab idle runtime reset.", "Tell learner: Click `Runtime → Run before` (or re-run Cell 1 `seed=42`)."],
            ["`TypeError: 'int' object is not callable`", "Wrote `arr.size()`, `df.shape()`, or `arr.ndim()` with trailing `()`.", "Celebrate it! Remove `()` on attributes, or switch to `np.size(arr)`."],
            ["`KeyError: 'customer_id'` during merge/loc", "Learner previously ran `set_index('customer_id')` and overwrote `df`.", "Call `df.reset_index()` or re-create fresh cohort via `.copy()`."],
            ["`FutureWarning: Passing palette without hue`", "Seaborn v0.14+ deprecates `palette=` without `hue=` assignment.", "Add `hue='card_tier', legend=False` inside `sns.boxplot(...)`."],
            ["Plots overlap / clipped X-tick dates", "Rotated datetime ticks overlap subplot borders in PNG/screen render.", "Always call `fig.tight_layout()` at the end of plotting cells."],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68,
        col_widths=[3.85, 4.15, 4.333], font_size=9.2
    )
    T.add_callout(s, "ZERO-FRICTION FACILITATION RULE",
                  "Cross-reference `Onboarding_Troubleshooting_Kit.docx` during live labs—90% of classroom slowdowns resolve cleanly from Cell 1 re-runs or parentheses hygiene.",
                  style="navy")
    T.add_footer(s, 45, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 45 | Classroom Troubleshooting Reference",
                "Keep this quick reference handy whenever co-instructors float through breakouts in Hours 2–4. Notice that all 4 errors happen within the first 90 minutes of Python analytics.",
                "Highlight the Seaborn `hue='card_tier', legend=False` update for modern Seaborn 0.13/0.14 environments.",
                "Has anyone run into any other warning or path hiccup in Google Colab today?")

    # =========================================================================
    # SLIDE 46: Banking Code Clinic — Vectorizing Interchange with np.select
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 46/50 • PRODUCTION VECTORIZATION CLINIC", "Scaling Row-by-Row Functions (`def`) to Millions Using np.select()", "BUFFER 46/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "REPLACING SLOW .apply(axis=1) WITH C-SPEED np.select() & VECTOR MATH",
"""import numpy as np

# Step 1: Vectorize Tier Base Rates without slow .apply(lambda row: ...)
tier_conds = [
    transactions_df["card_tier"] == "Visa Classic",
    transactions_df["card_tier"] == "Visa Platinum",
    transactions_df["card_tier"] == "Visa Signature",
    transactions_df["card_tier"] == "Visa Infinite",
]
tier_rates = [0.0145, 0.0175, 0.0195, 0.02145]
base_rate  = np.select(tier_conds, tier_rates, default=0.0185)

# Step 2: Vectorize Cross-Border FX Bonus using np.where()
fx_bonus = np.where(transactions_df["is_cross_border"] == 1, 0.00807, 0.0)

# Step 3: Exact Interchange across 6,000 rows in <1 millisecond!
transactions_df["exact_fee_usd"] = np.round(transactions_df["txn_amount"] * (base_rate + fx_bonus), 2)""",
        0.50, 1.22, 8.25, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.95, 1.22, 3.88, 4.72, "SPEEDUP BENCHMARK", [
        ("Row-wise .apply(axis=1):", "Loops over Python Series objects row-by-row (~60–250ms on 6K rows; ~45s on 1M rows)."),
        ("np.select + np.where:", "Pure C-masking (<0.5ms on 6K rows; ~18ms on 1M rows) — **50–100x faster**!"),
        ("Map Bonus Tip:", "For exact dict lookups without ranges, `df['tier'].map(tier_dict)` is equally fast and concise."),
    ], accent=T.TEAL, body_size=9.7)
    T.add_callout(s, "ENGINEERING UPGRADE BRIDGE",
                  "Write domain logic in readable `def` functions first (Slide 6) to verify unit tests, then translate hot loops to `np.where` / `np.select` before scaling to millions of Visa records.",
                  style="gold")
    T.add_footer(s, 46, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 46 | Scaling def Functions with np.select & np.where",
                "Bridge Hour 1 (`calculate_visa_interchange`) to Hour 2 (`NumPy`): show engineers how `np.select()` and `np.where()` apply conditional business tier pricing across millions of rows with zero slow `.apply(axis=1)` row loops.",
                "Highlight `.map(tier_dict)` as a crisp alternative for 1-to-1 categorical mappings.",
                "Between `df.apply(..., axis=1)` and `np.select()`, which allocates Python objects per transaction?")

    # =========================================================================
    # SLIDE 47: Code Clinic — Named Groupby Aggregations & MultiIndex Flattening
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 47/50 • PANDAS SCHEMA CLINIC", "Avoiding MultiIndex Header Hell in .groupby().agg()", "BUFFER 47/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_code_panel(s, "WHY LEGACY DICT-STYLE .agg() CREATES TUPLES VS. MODERN NAMED .agg()",
"""# LEGACY ANTI-PATTERN -> Creates 2-level MultiIndex columns ('txn_amount', 'sum')!
bad_agg = transactions_df.groupby("customer_id").agg({"txn_amount": ["sum", "mean"], "txn_id": "count"})
# Trying bad_agg.merge(...) with single-level cardholders_df triggers MergeError!

# PRODUCTION STANDARD (Used in Cell 6) -> Clean flat column names + single-level index!
cust_txn_summary = transactions_df.groupby("customer_id", as_index=False).agg(
    q1_txn_count=("txn_id", "count"),
    q1_txn_total_usd=("txn_amount", "sum"),
    q1_avg_ticket_usd=("txn_amount", "mean"),
    q1_xb_txns=("is_cross_border", "sum")
)

# Quick Rescue if someone already created MultiIndex columns:
bad_agg.columns = ["_".join(col).strip() for col in bad_agg.columns.to_flat_index()]""",
        0.50, 1.22, 8.20, 4.72, code_size=8.6)
    T.add_panel_card(s, 8.90, 1.22, 3.93, 4.72, "TWO REASONS NAMED AGG WINS", [
        ("1. Self-Documenting Columns:", "`q1_avg_ticket_usd` beats ambiguous `('txn_amount', 'mean')` in every executive dashboard."),
        ("2. Instant Merge Compatibility:", "`as_index=False` keeps `'customer_id'` as a normal column ready immediately for `pd.merge(..., on='customer_id')`!"),
        ("Bonus Aggregate Note:", "Want unique merchant categories visited? Add `unique_cats=('merchant_category', 'nunique')` cleanly right inside `.agg()`!"),
    ], accent=T.NAVY, body_size=9.7)
    T.add_callout(s, "LIVE LAB GUARDRAIL",
                  "If you ever hit `MergeError: Merging between levels can give unintended results`, inspect `.columns` for tuple MultiIndex headers—named `.agg()` prevents it permanently.",
                  style="navy")
    T.add_footer(s, 47, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 47 | Named Aggregations Clinic",
                "Explain why Cell 6 used `groupby(..., as_index=False).agg(new_col=('old_col', 'op'))` rather than nested lists inside a dict: flat single-level string column names integrate straight into `pd.merge()` without causing `MergeError`!",
                "Point to the `.to_flat_index()` one-liner as an emergency rescue when working with inherited code.",
                "What does `as_index=False` prevent right after `.groupby('customer_id')`?")

    # =========================================================================
    # SLIDE 48: Module 2 Executive Glossary (10 Must-Know Terms)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 48/50 • EXECUTIVE GLOSSARY", "Module 2 Reference Lexicon: 10 Core Data Engineering Concepts", "BUFFER 48/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Term", "Crisp Banking & Code Definition"],
        [
            ["Vectorization", "Executing C-speed arithmetic over entire arrays simultaneously without Python `for` loops (+18.48% YoY in 1 line)."],
            ["ndarray", "NumPy's homogeneous, contiguous N-dimensional memory array sitting beneath Pandas & Scikit-Learn."],
            ["Attribute vs Method", "Metadata property read without `()` (`arr.size`, `.shape`, `.dtype`) vs callable action with `()` (`.reshape()`, `.astype()`)."],
            ["NaN (Not a Number)", "Standard IEEE-754 / Pandas missing-data token (`Scores` = 2, `bureau_snapshot_df` = 9). Triggers `float64` upcasts."],
            ["Left Join vs Inner Join", "`how='left'` keeps all base rows (1,000); `how='inner'` drops non-matching dormant accounts (996)."],
        ],
        left=0.50, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_styled_table(s,
        ["Term", "Crisp Banking & Code Definition"],
        [
            ["pd.concat()", "Stacks structurally aligned DataFrames vertically (`axis=0`: Jan+Feb+Mar → 6,000) or horizontally (`axis=1`)."],
            [".loc vs .iloc", "Label-based stop-inclusive indexing (`.loc['d':'f']`) vs 0-based integer positional stop-exclusive (`.iloc[3:6]`)."],
            ["Cohort", "A filtered segment sharing a rule (`card_tier == 'Visa Platinum'` & `util > 75%` → 79 high-risk accounts)."],
            ["Boxplot / Whiskers", "#1 outlier detector; box spans IQR (`Q1–Q3`), red fliers expose points beyond `1.5 × IQR` (`$30,335`)."],
            ["KDE (Kernel Density)", "Smooth curve estimating probability density atop a Histogram—revealed bimodal Good (20%) vs Bad (78%) modes."],
        ],
        left=6.78, top=1.22, width=6.05, height=4.68, col_widths=[1.85, 4.20], font_size=9.0
    )
    T.add_callout(s, "CROSS-TEAM COMMUNICATION ASSET",
                  "Share Slide 48 with mixed-background business & engineering cohorts so analysts and risk managers use identical vocabulary.",
                  style="gold")
    T.add_footer(s, 48, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 48 | Module 2 Executive Glossary",
                "Use Slide 48 as a self-study reference card or quick vocabulary review for business analysts transitioning from Excel/SQL into Python.",
                "Spot-check 2–3 pairs like Vectorization, Attribute vs Method, and Left vs Inner Join.",
                "Which glossary concept do non-technical stakeholders misunderstand most often? (Often `NaN` vs Zero, and Inner Joins quietly hiding dormant accounts!)")

    # =========================================================================
    # SLIDE 49: Bonus Lightning Flashcards A–F
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 49/50 • LIGHTNING FLASHCARDS", "Six 15-Second Rapid Drills: Predict Output or Exact Term (No Laptops!)", "DRILL 49/50", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    drills = [
        ("FLASHCARD A", "I want total elements in NumPy array `rev`.\n`rev.size()` OR `rev.size`?", T.NAVY),
        ("FLASHCARD B", "I have 12 monthly figures and call `rev.resize((4, 3))`.\nDoes it return a new array or mutate `rev` & return `None`?", T.RED),
        ("FLASHCARD C", "`cardholders` (1,000) + `txns_summary` (996 IDs).\nWhich join keeps all 1,000 accounts: `how='left'` or `'inner'`?", T.TEAL),
        ("FLASHCARD D", "Convert float column `credit_limit` (`5500.9`) to whole integers:\n`.dtype('int64')` OR `.astype('int64')`?", T.NAVY_MID),
        ("FLASHCARD E", "Detect extreme `$30,335` outliers vs visualize `Income` vs `Spend`:\nName Chart #1 and Chart #2.", T.GOLD),
        ("FLASHCARD F", "How many `NaN` values exist in `Scores` (`a..j`) vs `bureau_snapshot_df`?\nGive BOTH exact counts!", T.RED),
    ]
    for i, (fh, fb, acc) in enumerate(drills):
        col_i = i % 3
        row_i = i // 3
        T.add_panel_card(s, 0.50 + col_i * 4.18, 1.25 + row_i * 2.38, 3.98, 2.20,
                         fh, [fb], accent=acc, body_size=10.1)
    T.add_callout(s, "FACILITATOR DRILL RULE",
                  "Read A through F rapidly—give participants 15 seconds per card to lock their mental answers before flipping to Slide 50!",
                  style="navy")
    T.add_footer(s, 49, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 49 | Rapid-Fire Syntax & Concept Flashcards",
                "Run Flashcards A–F right before closing Module 2 (or coming back from lunch). Keep notebooks closed—these 6 checks cement the exact muscle memory tested across Q03–Q14.",
                "Pause 15 seconds per card; take raised hands or poll answers before showing Slide 50.",
                "Who nailed all 6 mental drills without pausing on Flashcard B or D?")

    # =========================================================================
    # SLIDE 50: Flashcard Answer Key & Readiness Gate
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 50/50 • FLASHCARD SOLUTIONS & LAUNCH GATE", "Flashcard Key A–F & Ready-to-Advance Verification to Module 3", "DONE 50/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Card", "Exact Verified Answer", "Why It Matters at Visa × Apex Bank"],
        [
            ["A", "`rev.size` (NO parentheses!) — or `np.size(rev)`", "Avoids `TypeError: 'int' object is not callable` (Exam Q13)"],
            ["B", "Mutates `rev` IN-PLACE and returns `None`!", "Use `.reshape(4, 3)` when building non-destructive quarterly matrices (Exam Q04)"],
            ["C", "`how='left'` preserves all 1,000 cardholders!", "`how='inner'` silently deletes the 4 dormant zero-txn accounts (996 rows) (Exam Q06)"],
            ["D", "`.astype('int64')` → truncates `5500.9` cleanly to `5500`", "`.dtype` only inspects; `.astype()` converts (Exam Q11)"],
            ["E", "Chart #1: **Boxplot** (outliers) | Chart #2: **Scatter Plot** (2 quant vars)", "Separates Q08 outlier flagging ($30,335) from Q05 bivariate trend visualization"],
            ["F", "`Scores` = **2 NaNs** (James, Laura) | `bureau_snapshot_df` = **9 NaNs**", "Distinguishes Exam Q09 (`Scores = 2`) from Apex portfolio audit (`9 NaNs = 0.9%`)"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.68,
        col_widths=[0.65, 5.10, 6.583], font_size=9.5,
        cell_fills={(r, 1): (T.RGBColor(0xE8, 0xF8, 0xF5), T.TEAL, True) for r in range(6)}
    )
    T.add_callout(s, "MODULE 2 COMPLETE — PROCEED TO MODULE 3 (DESCRIPTIVE STATISTICS)",
                  "All 50 slides (35 Core + 15 Reserve), 9 canonical seed=42 charts, 4 Capstone Lab outputs, and 12/12 Certification Checkpoints verified. Next: 03_Descriptive_Stats_Portfolio.ipynb!",
                  style="gold")
    T.add_footer(s, 50, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER CLOSEOUT 50/50 | Flashcard Key & Module 3 Launch",
                "Walk crisply through Cards A–F: `rev.size`, in-place `resize()` returning `None`, `how='left'` retaining all 1,000 accounts, `.astype('int64')`, Boxplot vs Scatter Plot, and `Scores = 2` vs `Bureau = 9` NaNs. You are officially cleared to launch Module 3: Descriptive Statistics (`03_Descriptive_Stats_Portfolio.ipynb`)!",
                "Confirm 100% green light across the room and open Module 3 Slide 1.",
                "Any last syntax questions before we leave Python syntax behind and enter statistical distributions, Skewness 2.515, and Correlation bounds (-1 to +1)?")
