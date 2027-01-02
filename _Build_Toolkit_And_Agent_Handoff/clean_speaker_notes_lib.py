# -*- coding: utf-8 -*-
"""Clean all facilitator commentary & stage imperatives out of speaker_notes_lib/*.py while preserving 4-paragraph first-person read-aloud prose and canonical metrics."""

import argparse
import pprint
import re
import sys

WORK = "/home/antigravity/work"
sys.path.insert(0, WORK)

from speaker_notes_lib import notes_mod1_2, notes_mod3_4, notes_mod5_7, notes_crestpay_practice, notes_crestpay_solutions

FILES = [
    ("notes_mod1_2.py", "Detailed Instructor Speaker Notes for Modules 1 & 2 (Pre-Read + Main Live Labs).", "NOTES_MOD1_2", notes_mod1_2.NOTES_MOD1_2),
    ("notes_mod3_4.py", "Detailed Instructor Speaker Notes for Modules 3 & 4 (Pre-Read + Main Live Labs).", "NOTES_MOD3_4", notes_mod3_4.NOTES_MOD3_4),
    ("notes_mod5_7.py", "Detailed Instructor Speaker Notes for Modules 5, 6 & 7 (Pre-Read + Main Live Labs).", "NOTES_MOD5_7", notes_mod5_7.NOTES_MOD5_7),
    ("notes_crestpay_practice.py", "Read-Aloud Coaching Scripts for CrestPay 01-07 Practice Notebooks.", "NOTES_CRESTPAY_PRACTICE", notes_crestpay_practice.NOTES_CRESTPAY_PRACTICE),
    ("notes_crestpay_solutions.py", "Read-Aloud Speaker Notes for CrestPay 01-07 Solutions Notebooks.", "NOTES_CRESTPAY_SOLUTIONS", notes_crestpay_solutions.NOTES_CRESTPAY_SOLUTIONS),
]

UNIFIED_CUE = re.compile(
    r"(?:^|[.!?]\s+|\n\n)(Read\s+|Study\s+|Compare\s+|Start\s+|Walk(?:ing)?\s+|Look(?:ing)?\b|Watch\b|Scan\b|Notice\b|Verify\b|Check\b|Inspect(?:ing)?\b|Observe\b|Examine\b|Examining\b|Review(?:ing)?\b|Stepping\b|Visualizing\b|Trace\b|Remember\b|Keep\s+(?:in\s+mind|these|two|three|one|a\s+close)|Consider\b|Ask\b|Tell\s+participants|Point\s+out|Remind\b|Have\s+learners|Be\s+careful|Do\s+not\s+|Don't\s+|Think\s+carefully|Compute\b|SAY:|SHOW:|ASK:)",
    re.M,
)

# Ordered phrase replacements (matching sentence starts after start-of-string, '\n\n', or '. '/'! '/'? ')
SENTENCE_REPLACEMENTS = [
    # Look variants
    ("Look at the dependency probe at the top:", "At the top of this cell, the dependency probe"),
    ("Look first at `assign_util_bucket(util_pct: float) -> str`: notice we test", "In `assign_util_bucket(util_pct: float) -> str`, we deliberately test"),
    ("Look closely at that final output:", "In that final printed output,"),
    ("Look closely at the executed numbers:", "Across the executed output,"),
    ("Look closely at the first two operations:", "Across the first two operations,"),
    ("Look closely at the `seed=42` benchmark and Standardized Coefficients tables.", "Across the `seed=42` benchmark and Standardized Coefficients tables, clear separation emerges."),
    ("Look closely at the `seed=42` benchmark numbers—two crucial lessons emerge immediately.", "From the `seed=42` benchmark numbers, two critical lessons emerge immediately."),
    ("Look closely at the executed separation across `B10–B14`:", "Across `B10–B14`, the executed separation shows strong monotonic signal:"),
    ("Look closely at the printed numbers:", "In the printed results,"),
    ("Look closely at the executed numbers in our console output.", "In the executed console metrics, clear skew emerges."),
    ("Look closely at lines 13–15:", "On lines 13–15,"),
    ("Look closely at lines 8–9:", "On lines 8–9,"),
    ("Look closely at the printed diagnostics:", "In the printed diagnostics,"),
    ("Look closely at the printed comparison:", "In the printed comparison,"),
    ("Look closely at every line of code.", "Line by line through the code, the full pipeline unfolds cleanly:"),
    ("Walking line by line through the code reveals the full pipeline:", "Line by line through the code, the full pipeline unfolds cleanly:"),
    ("Look closely at the comparison output!", "In the comparison output, the overfitting gap stands out clearly!"),
    ("Look closely at the execution flow from line 1.", "From line 1 onward, the setup execution flows cleanly."),
    ("Look closely as the confirmation line prints", "Upon completion, the confirmation line prints"),
    ("Look closely across the lower-triangle `RdBu_r` heatmap (`mod3_crestpay_heatmap.png`).", "Across the lower-triangle `RdBu_r` heatmap (`mod3_crestpay_heatmap.png`), correlation structure stands out clearly."),
    ("Look carefully at that < 400 slice on Panel 3:", "On Panel 3, that `< 400` transaction slice highlights an important scale detail:"),
    ("Look across both panels visually:", "Comparing both panels side by side,"),
    ("Look across both panels on screen.", "Comparing both rendered panels on screen highlights the contrast."),
    ("Look across both boxplots on screen.", "Comparing both boxplots side by side clarifies the capping effect."),
    ("Look across the rendered figure:", "Across the rendered figure,"),
    ("Look right below at Random Forest:", "Right below, Random Forest tells a similar story:"),
    ("Look at Table 1 first:", "In Table 1,"),
    ("Look at line 19:", "On line 19,"),
    ("Look at line 16:", "On line 16,"),
    ("Look at how concisely the code builds this architectural blueprint:", "Concise pandas code builds this architectural blueprint cleanly:"),
    ("Look at how this Setup cell safeguards reliability across Google Colab, JupyterLab, and JupyterLite.", "This Setup cell safeguards reliability across Google Colab, JupyterLab, and JupyterLite."),
    ("Look at how this Setup cell guarantees identical environments across Google Colab, JupyterLab, and JupyterLite.", "This Setup cell guarantees identical environments across Google Colab, JupyterLab, and JupyterLite."),
    ("Look at how the diagnostic code pairs visualization with numeric thresholds across our `200` test accounts.", "Here, our diagnostic code pairs residual plots with numeric checks across `200` test accounts."),
    ("Look at those dramatic console figures:", "In those console results,"),
    ("Look at those two headline numbers:", "Two headline validation metrics confirm alignment:"),
    ("Look at `axes[0]`:", "On `axes[0]`,"),
    ("Look at both panels on screen.", "Across both rendered panels on screen,"),
    ("Look at both `.fit()` calls:", "Across both `.fit()` calls,"),
    ("Look at why `RMSE`", "Mathematically, `RMSE`"),
    ("Look line by line at our preparation and estimator syntax.", "Each line of preparation and estimator syntax plays a specific role."),
    ("Look line by line at how `pipe_lr` enforces sound engineering.", "Line by line, `pipe_lr` enforces leak-free pipeline engineering."),
    ("Look at the executed output for `APEX-10001`:", "In the executed output for `APEX-10001`,"),
    ("Look at the executed output:", "In the executed output,"),
    ("Look at the exact printed output:", "In the printed output,"),
    ("Look at the four synchronized DataFrames printed upon execution:", "Four synchronized DataFrames print upon execution:"),
    ("Look at the two statements executing here:", "Two statements execute here cleanly:"),
    ("Look at the executed numbers:", "In the executed numbers,"),
    ("Look at the rendered scatter plot:", "On the rendered scatter plot,"),
    ("Look at the two remaining combiners below:", "For the two remaining combiners below,"),
    ("Look at the executed runtime audit printout:", "In the executed runtime audit printout,"),
    ("Look at the executed 2025 quarterly totals:", "The executed 2025 quarterly totals confirm steady growth:"),
    ("Look at the stratified WAPE table below to see why:", "The stratified WAPE table below reveals why:"),
    ("Look at the `seed=42` results:", "In our `seed=42` results,"),
    ("Look at the exact `seed=42` numbers:", "In our `seed=42` outputs,"),
    ("Look at the zero-friction Setup mechanics below.", "The zero-friction Setup block handles dependencies cleanly."),
    ("Look at the six printed merchants:", "Across the six printed merchants,"),
    ("Look at the startling printed numbers:", "In the resulting printout,"),
    ("Look at the P&L impact across 250 test merchants!", "Across all 250 test merchants, the P&L shift is decisive:"),
    ("Look at the executed table—it is the cleanest K-selection diagnostic in the entire curriculum!", "The executed table delivers our clearest K-selection diagnostic across the curriculum:"),
    ("Look at the executed drift diagnostics:", "In the executed drift diagnostics,"),
    ("Look at the printed table:", "In the printed table,"),
    ("Look for Full Portfolio (`n=1,000`) to print", "Executing this block prints Full Portfolio (`n=1,000`) results showing"),
    ("Look for Ground Truth (`Mean 40.522%, Median 36.745%, Std 26.707`) compared against", "Executing this comparison prints Ground Truth (`Mean 40.522%, Median 36.745%, Std 26.707`) alongside"),
    ("Look for **`TN=50, FP=23, FN=13, TP=164`**", "Evaluating that baseline yields **`TN=50, FP=23, FN=13, TP=164`**"),
    ("Look for **`Cross-Algorithm ARI = 1.0000`**", "Executing this validation yields **`Cross-Algorithm ARI = 1.0000`**"),
    ("Looking at the top of the cell,", "At the top of the cell,"),
    ("Look at ", "Across "),

    # Watch / Walk / Scan
    ("Watch the confirmation line confirm `cardholders_df: (1000, 16)` in memory.", "Upon completion, the confirmation line verifies `cardholders_df: (1000, 16)` in memory."),
    ("Watch out for forgetting `1 -`:", "Avoiding a common sign error is vital here:"),
    ("Watch the `try / except TypeError as err:` block prove why parentheses break attributes:", "The `try / except TypeError as err:` block demonstrates why parentheses break attributes:"),
    ("Watch carefully for three subtle traps before hitting Run.", "Three subtle pitfalls matter before executing this cell."),
    ("Watch closely for two classic pitfalls before executing.", "Two classic pitfalls require care before executing this cell."),
    ("Watch closely for two classic Python bugs before testing.", "Two classic Python bugs require attention before testing."),
    ("Watch closely for three traps before running.", "Three data-wrangling traps require care before execution."),
    ("Watch closely for three common errors here.", "Three common imputation errors require care here."),
    ("Watch closely for the single deadliest bug in contingency testing:", "One critical pitfall governs contingency testing:"),
    ("Watch closely for two classic Scikit-Learn traps before hitting Run.", "Two classic Scikit-Learn pitfalls deserve attention before execution."),
    ("Watch closely for three common mistakes here.", "Three common scaling mistakes require attention here."),
    ("Watch closely for three classic classification traps before hitting Run.", "Three classic classification traps deserve caution before execution."),
    ("Watch closely for three classic unsupervised mistakes before executing.", "Three classic unsupervised pitfalls require care before execution."),
    ("Watch out for three common traps here.", "Three common plotting pitfalls arise here."),
    ("Watch out for three rendering traps here.", "Three heatmap rendering traps require caution here."),
    ("Watch out for two common mistakes in this cell.", "Two frequent slicing mistakes arise in this exercise."),
    ("Watch for two subtle pitfalls before running.", "Two subtle pitfalls apply here before execution."),
    ("Walk down the first six lines in execution order:", "Following the first six lines in execution order,"),
    ("Scan the Coefficient of Variation column (CV_Pct) in our console table:", "Across the Coefficient of Variation column (`CV_Pct`) in our console table,"),

    # Inspect variants
    ("Inspect the signature line by line:", "Following the function signature line by line,"),
    ("Inspect the rendered figure on screen:", "Across the rendered figure,"),
    ("Inspect all three rendered panels:", "Across all three rendered panels,"),
    ("Inspect the exact executed results:", "In the exact executed results,"),
    ("Inspect both panels on screen.", "Across both rendered panels on screen,"),
    ("Inspect both panels of `preread7_clusters.png` left to right.", "Across both panels of `preread7_clusters.png` from left to right,"),
    ("Inspect both panels of `mod5_crestpay_residuals.png`.", "Across both panels of `mod5_crestpay_residuals.png`,"),
    ("Inspect both panels of `mod7_crestpay_pca_dendro.png`.", "Across both panels of `mod7_crestpay_pca_dendro.png`,"),
    ("Inspecting metadata properties requires NO parentheses:", "Reading metadata properties requires NO parentheses:"),
    ("Inspect the three printed outputs carefully:", "Across the three printed outputs, critical hygiene gaps appear immediately:"),
    ("Inspect every printed output:", "Across every printed output,"),
    ("Inspect the exact `seed=42` output numbers closely.", "Our `seed=42` output confirms the VIF distortion quantitatively."),
    ("Inspect the exact `seed=42` scorecard metrics closely.", "Our `seed=42` scorecard highlights the cost tradeoff cleanly."),
    ("Inspect the `seed=42` numbers across all six blocks.", "Our `seed=42` outputs quantify all six policy blocks cleanly."),
    ("Inspect the sweep loop and diagnostics carefully.", "Our sweep loop logs every K-Means metric across `k=2..8`."),
    ("Inspect cleanly across all four blocks of code.", "All four validation blocks execute cleanly in sequence."),
    ("Inspect all four completed subplots:", "Across all four completed subplots,"),
    ("Inspect your rendered three-panel dashboard:", "In the completed three-panel dashboard,"),
    ("Inspect the holdout results across 250 test merchants:", "Across 250 holdout test merchants,"),

    # Examine / Trace / Verify / Check / Stepping / Remember / Keep / Do not
    ("Examine the 6x6 lower-triangle heatmap titled", "On the 6x6 lower-triangle heatmap titled"),
    ("Examine the three output blocks closely.", "The three printed blocks highlight sharp divergence."),
    ("Examine the two printed thresholds carefully:", "Two printed outlier thresholds expose the split:"),
    ("Examine both panels on screen.", "Across both rendered panels,"),
    ("Examine both panels of `mod4_crestpay_winsorize.png`.", "Across both panels of `mod4_crestpay_winsorize.png`,"),
    ("Examine the printed `seed=42` console figures carefully.", "In the printed `seed=42` figures,"),
    ("Examine the printed `seed=42` target diagnostics right below:", "Right below, the `seed=42` target diagnostics print cleanly:"),
    ("Examine the `seed=42` holdout results directly.", "In the `seed=42` holdout evaluation,"),
    ("Examine the exact `seed=42` output across both tables.", "Both `seed=42` diagnostic tables expose the collinearity trap."),
    ("Examine the exact `seed=42` numbers: across `200` holdout cards,", "In the exact `seed=42` numbers across `200` holdout cards,"),
    ("Examine the exact `seed=42` numbers—every check confirms", "Across our `seed=42` checks, every metric confirms"),
    ("Examine the `seed=42` benchmark results closely:", "In our `seed=42` benchmark outputs,"),
    ("Examine the `seed=42` console readout:", "In the `seed=42` console readout,"),
    ("Examine the three tree builders alongside our `eval_clf` auditing helper.", "Our three tree builders evaluate cleanly through the `eval_clf` helper."),
    ("Examine the `seed=42` numbers across all four iterations:", "Across all four K iterations at `seed=42`,"),
    ("Examine the `seed=42` readout:", "In the `seed=42` readout,"),
    ("Examine the `seed=42` seven-row table closely.", "Our `seed=42` seven-row sweep table resolves the K choice clearly."),
    ("Examine the executed output:", "In the executed output,"),
    ("Examine every statement in execution order.", "In execution order, each statement builds the B2B pricing engine:"),
    ("Examine the printed comparison:", "In the printed comparison,"),
    ("Examine the Setup cell top to bottom.", "From top to bottom, the Setup cell initializes the workspace cleanly."),
    ("Examine both tables carefully.", "Across both diagnostic tables,"),
    ("Trace the three constructs in execution order:", "In execution order, three constructs build the calculation:"),
    ("Trace `qtr_matrix = spend_2025.reshape(4, 3)` first:", "First, `qtr_matrix = spend_2025.reshape(4, 3)`"),
    ("Trace each line inside the benchmark carefully.", "Step by step through the benchmark,"),
    ("Trace cleanly through the four-model `Pipeline` benchmark.", "Across the four-model `Pipeline` benchmark,"),
    ("Trace both financial rollups inside Cell 9.", "Inside Cell 9, two financial rollups verify portfolio accuracy."),
    ("Trace each line in execution order.", "Each statement executes in clear logical sequence."),
    ("Trace each line inside this Setup cell carefully.", "Inside this Setup cell, dependencies resolve deterministically."),
    ("Trace each panel inside `plt.subplots(1, 3, figsize=(15.0, 4.6))`.", "Each panel inside `plt.subplots(1, 3, figsize=(15.0, 4.6))` surfaces a distinct diagnostic."),
    ("Trace each statement across these lines carefully.", "Across these statements, clustering metrics compute step by step."),
    ("Trace the concise six-line translation workflow cleanly.", "Six concise lines translate volatile cluster IDs into durable personas."),
    ("Trace the plotting script cell by cell.", "Throughout the plotting script, formatting locks consistency."),
    ("Trace the code line by line.", "Line by line through this script,"),
    ("Trace every statement in execution order.", "In execution order, each statement computes exact contingency counts."),
    ("Trace the Setup cell in execution order.", "From top to bottom, the Setup cell locks reproducibility."),
    ("Trace the code step by step.", "Step by step, the diagnostic workflow extracts Lasso residuals."),
    ("Trace every statement from top to bottom.", "From top to bottom, the Logistic Regression pipeline stays leak-free."),
    ("Trace the code across all three panels.", "Across all three panels, interpretability meets performance."),
    ("Trace every line cleanly.", "Line by line, threshold optimization turns probabilities into P&L."),
    ("Stepping from single-column shape into pairwise relationships,", "Moving from single-column shape into pairwise relationships,"),
    ("Stepping to `k=3` cuts WCSS by", "Moving to `k=3` cuts WCSS by"),
    ("Verify the executed console output:", "In the executed console output,"),
    ("Verify the printed checks using axis=0", "Our printed `axis=0` checks verify zero leakage"),
    ("Verify the printed diagnostics:", "The printed diagnostics verify exact matrix alignment:"),
    ("Verify these striking numbers in your printout:", "Executing this comparison prints stark numbers:"),
    ("Check the exact console output:", "In the executed console output,"),
    ("Check the printed tables:", "In the printed tables,"),
    ("Check the output metrics:", "The output metrics confirm predictive lift:"),
    ("Remember that correlation strictly measures co-movement rather than", "Crucially, correlation strictly measures linear co-movement rather than"),
    ("Remember this operational rule:", "As an operational standard,"),
    ("Remember `Horizon Enterprise` accounts generate", "Importantly, `Horizon Enterprise` accounts generate"),
    ("Remember Gini measures split magnitude, not sign—now let's inspect Task 2", "Because Gini measures split importance rather than direction, we turn next to Task 2"),
    ("Keep that division of labor in mind:", "That division of labor guides our reporting:"),
    ("Keep in mind one critical distinction on `axes[2]`:", "One critical distinction governs `axes[2]`:"),
    ("Keep in mind one vital production engineering rule we apply inside `map_centroids_by_stats`:", "One vital production engineering rule governs `map_centroids_by_stats`:"),
    ("Keep these raw source tables untouched in place as you build derived tables", "Leaving these raw source tables untouched in place keeps all derived summaries repeatable"),
    ("Keep two statistical nuances top of mind before hitting Run.", "Two statistical nuances govern this cell before execution."),
    ("Keep three crucial details in view before executing.", "Three crucial calibration details apply before executing."),
    ("Do not clip or filter out the 10 high-GMV anomalies permanently inside `merchants_df`", "We keep the 10 high-GMV anomalies intact inside `merchants_df` rather than filtering them permanently"),
    ("Do not re-split `reg_df` inside later cells so all models compete on", "Keeping the single `reg_df` split frozen ensures all models compete on"),

    # Notice variants (ordered longest to shortest)
    ("Notice why Principal Architects never choose `k=2` blindly:", "In practice, Principal Architects never select `k=2` blindly:"),
    ("Notice why `GoodBad` stays integer `1` or `0` inside `cardholders_df` rather than string labels:", "By design, `GoodBad` remains integer `1` or `0` inside `cardholders_df` rather than string labels:"),
    ("Notice why `add_indicator=True` protects credit underwriting:", "Critically, `add_indicator=True` protects credit underwriting:"),
    ("Notice why One-Hot Encoding is mandatory here:", "Quantitatively, One-Hot Encoding is mandatory here:"),
    ("Notice why `stratify=y` is mandatory:", "Crucially, `stratify=y` is mandatory:"),
    ("Notice why our modeling dataset oversamples historical defaults", "By design, our modeling dataset oversamples historical defaults"),
    ("Notice why Infinite's gap sits near zero while Classic and Signature jump sharply:", "Between segments, Infinite's gap sits near zero while Classic and Signature jump sharply:"),
    ("Notice two deliberate formatting safeguards on `axes[1]`:", "Two deliberate formatting safeguards protect `axes[1]`:"),
    ("Notice two critical syntax differences in `statsmodels.api` (`sm`).", "Two critical syntax differences govern `statsmodels.api` (`sm`)."),
    ("Notice two essential coding habits here:", "Two essential coding habits safeguard this merge:"),
    ("Notice the dynamic f-string title computes core correlation", "Dynamically, the f-string title computes core correlation"),
    ("Notice the printed proof:", "As printed proof,"),
    ("Notice the confirmation line printing", "Upon execution, the confirmation line prints"),
    ("Notice the critical safety rule demonstrated here:", "This calculation demonstrates a vital safety rule:"),
    ("Notice this critical parameter difference:", "Here, a critical parameter distinction applies:"),
    ("Notice a key nuance in Task 3:", "In Task 3, one key nuance stands out:"),
    ("Notice also how `df_imp.isnull().sum().sum()`", "Similarly, `df_imp.isnull().sum().sum()`"),
    ("Notice we use Winsorized `prev_quarter_spend_clean` rather than raw outlier spend", "Deliberately, we supply Winsorized `prev_quarter_spend_clean` rather than raw outlier spend"),
    ("Notice we pass **`ct_counts`**—never percentage-normalized `ct_rates`", "Critically, we pass **`ct_counts`**—never percentage-normalized `ct_rates`"),
    ("Notice that `total_orders_qtr` belongs inside", "Importantly, `total_orders_qtr` belongs inside"),
    ("Notice that tuning threshold `t` moves CrestPay", "Mathematically, tuning threshold `t` moves CrestPay"),
    ("Notice how `Horizon Starter` accounts make up", "Proportionally, `Horizon Starter` accounts make up"),
    ("Notice how `enumerate(..., start=1)` eliminates", "Cleanly, `enumerate(..., start=1)` eliminates"),
    ("Notice how `owner_age` (`VIF = 1.01`)", "Clearly, `owner_age` (`VIF = 1.01`)"),
    ("Notice how clean linear log-odds give", "By linearity, standardized log-odds provide"),
    ("Notice how unsupervised K-Means uncovered", "Purely from features, unsupervised K-Means isolated"),
    ("Notice how `credit_utilization_pct` vs", "Crucially, `credit_utilization_pct` vs"),
    ("Notice one subtle modeling caution before leaving Module 4:", "One subtle modeling caution closes Module 4:"),
    ("Notice ", "Importantly, "),

    # Remaining 36 hits across all 150 cells
    ("Remember these four zero-swipe cards—we will uncover how inner joins silently", "Importantly, these four zero-swipe cards reveal how inner joins silently"),
    ("Trace the code top to bottom:", "Following the code top to bottom,"),
    ("Walking sequentially through the code,", "Following the code top to bottom,"),
    ("Trace the printed table using the 3-Question ML Litmus Test:", "Across the printed table via the 3-Question ML Litmus Test,"),
    ("Trace the reference solution line by line:", "Line by line in the reference solution:"),
    ("Inspect `Scores = pd.DataFrame(exam_data, index=labels)`:", "In `Scores = pd.DataFrame(exam_data, index=labels)`,"),
    ("Remember `.isnull()` is a method requiring `()`;", "Syntactically, `.isnull()` is a method requiring `()`;"),
    ("Trace `fig, axes = plt.subplots(1, 3, figsize=(15.2, 4.0))` left to right:", "From left to right across `fig, axes = plt.subplots(1, 3, figsize=(15.2, 4.0))`:"),
    ("Inspect both panels on screen:", "Across both rendered panels on screen,"),
    ("Check every exact executed output:", "Across every executed output,"),
    ("Review all six rows printed in the audit table:", "Across all six rows printed in the audit table,"),
    ("Check every printed verification line:", "Across every printed verification line,"),
    ("Review the exact `seed=42` L.I.N.E. audit numbers:", "Our `seed=42` L.I.N.E. audit numbers confirm calibration:"),
    ("Review the exact numeric hierarchy across all three panels:", "Across all three panels, a clear numeric hierarchy emerges:"),
    ("Review the exact `seed=42` outputs:", "Across our `seed=42` outputs,"),
    ("Review the Setup cell execution flow line by line.", "From line 1 onward, the Setup cell executes deterministically."),
    ("Keep in mind one vital production engineering rule we apply inside the main lab:", "One vital production engineering rule carries directly into the main lab:"),
    ("Keep these raw source tables untouched in place as you build derived summaries.", "By leaving these raw source tables untouched in place while building derived summaries, outputs remain repeatable."),
    ("Verify your console prints exact dimensions:", "Execution prints exact table dimensions:"),
    ("Verify your console outputs **`+34.64%` 24-month GMV growth**", "Upon running cleanly, the console reports **`+34.64%` 24-month GMV growth**"),
    ("Check that your console prints exact table shapes:", "Successful execution prints exact table shapes:"),
    ("Verify your sample call for `$10,000` `'Horizon Pro'` international GMV prints", "Running that sample call for `$10,000` `'Horizon Pro'` international GMV outputs"),
    ("Check your output for Inner Join **`996`** rows versus Left Join **`1,000`**", "Executing the comparison prints Inner Join **`996`** rows versus Left Join **`1,000`**"),
    ("Do not clip or filter out the 10 high-GMV anomalies permanently inside Setup", "Leaving the 10 high-GMV anomalies intact inside Setup keeps raw tails observable until Module 4"),
    ("Verify this Setup cell finishes with a green checkmark and keeps `seed=42` fixed", "Running this Setup cell locks `seed=42` cleanly before proceeding."),
    ("Compute `.mean()`, `.median()`, dollar gap, and percentage gap on both slices", "Calculating `.mean()`, `.median()`, dollar gap, and percentage gap on both slices quantifies skew"),
    ("Compute `corr_mat` via `.corr(method='pearson')` on `merchants_df[corr_cols]`", "Evaluating `corr_mat` via `.corr(method='pearson')` on `merchants_df[corr_cols]` exposes linear relationships"),
    ("Verify Setup completes cleanly before running Task 1, and notice how", "Running Setup cleanly precedes Task 1, where"),
    ("Verify your output prints Pooled Tukey Fence **`$18,286.85`**", "Executing this step produces Pooled Tukey Fence **`$18,286.85`**"),
    ("Check your cross-tab readout for an extraordinary survival gradient:", "Executing the cross-tab readout uncovers an extraordinary survival gradient:"),
    ("Verify your Clean 6-Feature OLS table shows all six predictors significant at", "Executing the Clean 6-Feature OLS model yields all six predictors significant at"),
    ("Verify your console prints `X=(1000, 15) | Train=750 | Test=250 | Healthy=70.90%`", "Running the split prints `X=(1000, 15) | Train=750 | Test=250 | Healthy=70.90%`"),
    ("Check your console benchmarks: on Logistic Regression,", "In the resulting holdout benchmarks, Logistic Regression"),
    ("Verify your diagnostic table and plots converge unambiguously:", "Evaluating the sweep produces clear diagnostic convergence:"),
    ("Scan `mod1_crestpay_exec.png` left to right.", "Across `mod1_crestpay_exec.png` from left to right,"),
    ("Remember Gini measures split magnitude, not sign—now let's inspect Task 4", "Because Gini measures split importance rather than sign, we proceed next to Task 4"),

    # Mid-sentence comma imperatives
    (", notice we instantiate ", ", we instantiate "),
    ("Next, look at the inspection loop", "Next, the inspection loop"),
    ("let's step into Cell 6", "we advance to Cell 6"),
    ("Start with lists and tuples:", "Beginning with lists and tuples,"),
    (", check the three framing classifications:", ", three framing classifications clarify the choice:"),
    ("Next, look at `yoy_growth_pct", "Next, `yoy_growth_pct"),
    ("Second, look at `high_risk_platinum", "Second, `high_risk_platinum"),
    (", notice why we write `cardholders_df['card_tier'`", ", highlighting why we write `cardholders_df['card_tier'`"),
    (", notice why we write cardholders_df['card_tier'", ", highlighting why we write cardholders_df['card_tier'"),
    (", notice why we write p_mat[\"GoodBad\"].drop(\"GoodBad\")", ", clarifying why we write p_mat[\"GoodBad\"].drop(\"GoodBad\")"),
    (", notice why we write `p_mat[\"GoodBad\"].drop(\"GoodBad\")`", ", clarifying why we write `p_mat[\"GoodBad\"].drop(\"GoodBad\")`"),
    ("printed output, look at prev_quarter_spend versus", "printed output highlights `prev_quarter_spend` versus"),
    ("Second, look at the reversed argument order in `sm.OLS", "Second, the reversed argument order in `sm.OLS"),
    ("Even better, look at the coefficient column:", "Even more clearly, the coefficient column shows the contrast:"),
    (", check `residuals.mean()` and `residuals.skew()`", ", evaluating `residuals.mean()` and `residuals.skew()`"),
    ("Next, let's step into Cell 6", "Next, we move into Cell 6"),
    ("Next, let's check in Cell 5", "Next, we evaluate in Cell 5"),
    ("initialized, let's step into Cell 4", "initialized, we step into Cell 4"),
    ("`—notice zero `y` target argument enters", "`—with zero `y` target argument entering"),
    ("four dimensions—inspect `.explained_variance_ratio_`, plot", "four dimensions—evaluating `.explained_variance_ratio_`, plotting"),
    (", verify the unscaled failure ablation, and establish", ", quantifying the unscaled failure ablation, and establishing"),
    ("Next, examine the `forbidden_cols` Python set already", "Next, the `forbidden_cols` Python set already"),
    ("your code runs, verify that all four table shapes print cleanly", "executed cleanly, all four table shapes print deterministically"),
    ("runs cleanly, look for Break-Even GMV equal to", "runs cleanly, Break-Even GMV prints equal to"),
    ("Visually, look for the Indigo GMV curve rising from", "Visually, the Indigo GMV curve rises from"),
    ("code finishes, look for **`21.03%` cross-border order share**", "code finishes, the printout yields **`21.03%` cross-border order share**"),
    ("`gmv_2025` array, inspect its `.shape`, `.ndim`, `.dtype`, and `.size`", "`gmv_2025` array prints its `.shape`, `.ndim`, `.dtype`, and `.size`"),
    ("totals, verify `gmv_2025.shape` remains `(12,)`, and compare", "totals, confirming `gmv_2025.shape` remains `(12,)`, and comparing"),
    ("Third, inspect column-wise `.isnull().sum()` alongside", "Third, computing column-wise `.isnull().sum()` alongside"),
    ("Second, notice why Core Median (`$8,616.50`) still sits", "Second, Core Median (`$8,616.50`) still sits"),
    ("dramatic, inspect standardized weights: unregularized `OLS", "dramatic, standardized weights tell the full story: unregularized `OLS"),
    ("Second, inspect residual symmetry across both the", "Second, residual symmetry spans both the"),
    ("synchronized, let's inspect Task 1", "synchronized, we turn to Task 1"),
    ("capped at P99, let's inspect Task 1", "capped at P99, we evaluate Task 1"),
    ("Random Forest, let's inspect Task 1's", "Random Forest, we examine Task 1's"),
    ("in memory, let's inspect Task 1 to sweep", "in memory, we evaluate Task 1 to sweep"),

    # Read / Study / Compare / Start / Walk imperatives
    ("Compare `tier_rates[\"NovaPay Signature\"]`", "Contrasting `tier_rates[\"NovaPay Signature\"]`"),
    ("Read across the five printed accounts closely:", "Across the five printed accounts,"),
    ("Walk through both subplots on `fig, axes =", "Across both subplots on `fig, axes ="),
    ("Read the executed `seed=42` output carefully:", "In the executed `seed=42` output,"),
    ("Read both executed audits side-by-side:", "Side-by-side in the executed audits,"),
    ("Compare the first two prints carefully:", "Contrasting the first two prints clarifies indexing:"),
    ("Start by slicing `spend_2025 =", "First, slicing `spend_2025 ="),
    ("Read the executed 2026-versus-2025 YoY growth array across all 12", "Across all 12 months, the executed 2026-versus-2025 YoY growth array prints cleanly:"),
    ("Read both executed missingness audits carefully:", "In both executed missingness audits,"),
    ("Walk through `fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.0))`", "Across `fig, axes = plt.subplots(1, 2, figsize=(13.5, 5.0))`,"),
    ("Walk through `axes[0]`: unlike Cell 13's filtered scatter, here", "On `axes[0]`, unlike Cell 13's filtered scatter,"),
    ("Read both rendered panels horizontally:", "Across both rendered panels horizontally,"),
    ("Walk through each task in order:", "In sequence across the four tasks:"),
    ("Read all three panels from left to right.", "Across all three panels from left to right,"),
    ("Read the console audit numbers:", "In the console audit numbers,"),
    ("Compare both panels in mod4_outlier_treatment.png.", "Across both panels in `mod4_outlier_treatment.png`,"),
    ("Read both panels of `preread6_roc_cm.png` left to right.", "Across both panels of `preread6_roc_cm.png` from left to right,"),
    ("Read the exact `seed=42` unscaled averages row by row:", "Row by row, the exact `seed=42` unscaled averages reveal the distortion:"),
    ("Read both panels of `mod7_elbow_silhouette.png` left to right.", "Across both panels of `mod7_elbow_silhouette.png` from left to right,"),
    ("Read both panels of `mod7_clusters_dendrogram.png` closely.", "Across both panels of `mod7_clusters_dendrogram.png`,"),
    ("Read the exact `seed=42` Persona Matrix across all four tribes:", "Across all four tribes, the `seed=42` Persona Matrix reports:"),
    ("Start by grouping `orders_df` on `'merchant_id'` (`as_index=False`)", "First, grouping `orders_df` on `'merchant_id'` (`as_index=False`)"),
    ("Compare both tables side by side:", "Side by side across both tables,"),
    ("Compare this B2B schema directly with NovaPay x Apex National Bank:", "Parallel to NovaPay x Apex National Bank's B2C schema,"),
    ("Compare this directly with NovaPay consumer cards:", "Parallel to NovaPay consumer cards,"),
    ("Compare this directly with NovaPay's", "Parallel to NovaPay's"),
    ("Compare directly with NovaPay's", "Parallel to NovaPay's"),
    ("Compare directly with NovaPay consumer cards:", "Parallel to NovaPay consumer cards,"),
    ("Compare directly with NovaPay:", "Parallel to NovaPay:"),
    ("Compare this with NovaPay consumer cards", "Parallel to NovaPay consumer cards"),
    ("Compare this with NovaPay's", "Parallel to NovaPay's"),
    ("Compare with NovaPay consumer cards", "Parallel to NovaPay consumer cards"),
    ("Compare with NovaPay:", "Compared with NovaPay:"),
    ("Compare with NovaPay's", "Parallel to NovaPay's"),
    ("Compare this with NovaPay:", "Compared with NovaPay:"),
    ("Compare the separation dynamics with NovaPay consumer banking:", "Parallel to NovaPay consumer banking,"),
    ("Compare these magnitudes directly with NovaPay consumer cards:", "Parallel to NovaPay consumer cards,"),
    ("Read the exact output:", "In the exact output:"),
    ("Read the printed driver rankings:", "In the printed driver rankings,"),
    ("Study the printed table carefully:", "In the printed table,"),
    ("Read the two-row benchmark:", "In the two-row benchmark,"),
    ("Read all three panels of `mod6_crestpay_dashboard.png` left to right.", "Across all three panels of `mod6_crestpay_dashboard.png` from left to right,"),
    ("Read both panels of `mod7_crestpay_k_select.png`.", "Across both panels of `mod7_crestpay_k_select.png`,"),
    ("Read `compute_psi(expected, actual, bins=10)` line by line.", "Line by line inside `compute_psi(expected, actual, bins=10)`,"),
]


def clean_spoken_text(txt: str) -> str:
    out = txt
    for old, new in SENTENCE_REPLACEMENTS:
        out = out.replace(old, new)
    # Catch any case where `Notice we use Winsorized prev_quarter_spend_clean` didn't have backticks or had slight spacing
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out


def format_dict_module(docstring: str, var_name: str, data: dict) -> str:
    lines = [f'"""{docstring}"""', "", f"{var_name} = {{"]
    for rel_path, entries in data.items():
        lines.append(f"    {rel_path!r}: [")
        for e in entries:
            lines.append("        {")
            lines.append(f"            'target_md_idx': {e['target_md_idx']!r}, 'code_idx': {e['code_idx']!r},")
            if e.get("is_practice"):
                lines.append(f"            'is_practice': True,")
            lines.append(f"            'title': {e['title']!r},")
            lines.append(f"            'timing': {e['timing']!r},")
            lines.append("            'spoken': (")
            paras = [p.strip() for p in re.split(r"\n\s*\n", e["spoken"].strip()) if p.strip()]
            for pi, p in enumerate(paras):
                sep = "\\n\\n" if pi < len(paras) - 1 else ""
                lines.append(f"                {repr(p + (chr(10)*2 if pi < len(paras) - 1 else ''))}")
            lines.append("            ),")
            lines.append("            'statements': [")
            for row in e["statements"]:
                lines.append(f"                {tuple(row)!r},")
            lines.append("            ],")
            lines.append(f"            'output_interp': {e['output_interp']!r},")
            lines.append(f"            'diagram_interp': {e['diagram_interp']!r},")
            lines.append(f"            'room_check': {e['room_check']!r},")
            lines.append(f"            'plot_file': {e['plot_file']!r},")
            lines.append("        },")
        lines.append("    ],")
    lines.append("}")
    lines.append("")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()

    remaining_hits = []
    diffs = []
    word_counts = []
    para_errors = []

    for fname, docstr, var_name, data in FILES:
        new_data = {}
        for rel, entries in data.items():
            new_entries = []
            for e in entries:
                ne = dict(e)
                orig = e["spoken"]
                cleaned = clean_spoken_text(orig)
                ne["spoken"] = cleaned
                paras = [p.strip() for p in re.split(r"\n\s*\n", cleaned.strip()) if p.strip()]
                if len(paras) != 4:
                    para_errors.append((fname, rel, e["code_idx"], len(paras)))
                word_counts.append(len(cleaned.split()))
                for m in UNIFIED_CUE.finditer(cleaned):
                    remaining_hits.append((rel, e["code_idx"], m.group(1), cleaned[max(0, m.start()-5):m.end()+65].replace("\n", " ")))
                if orig != cleaned:
                    diffs.append((rel, e["code_idx"], orig, cleaned))
                new_entries.append(ne)
            new_data[rel] = new_entries

        if args.write and not remaining_hits and not para_errors:
            out_fp = f"{WORK}/speaker_notes_lib/{fname}"
            with open(out_fp, "w", encoding="utf-8") as f:
                f.write(format_dict_module(docstr, var_name, new_data))

    print(f"Processed {len(word_counts)} notebook entries: min_words={min(word_counts)}, avg={sum(word_counts)/len(word_counts):.1f}")
    print(f"Changed entries: {len(diffs)} | Para errors: {len(para_errors)} | Remaining UNIFIED_CUE hits: {len(remaining_hits)}")
    if para_errors:
        print("PARA ERRORS:", para_errors)
    for h in remaining_hits[:25]:
        print(" REMAINING HIT:", h)
    if args.write and (remaining_hits or para_errors):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
