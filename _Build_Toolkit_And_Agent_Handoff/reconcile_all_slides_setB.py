import os, sys, json, re, time, subprocess, importlib.util

WORK = "/home/antigravity/work"
CACHE = f"{WORK}/gslides_cache"
BATCH_DIR = f"{WORK}/batches"
os.makedirs(BATCH_DIR, exist_ok=True)

DECKS = {
    1: "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8",
    2: "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM",
    3: "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18",
    4: "1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000",
    5: "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0",
    6: "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE",
    7: "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0",
}

def transform_common(text, mod_num=None, slide_num=None):
    t = text

    # 1. Visa -> NovaPay (only really hits notes.py or stray mentions)
    for a, b in [
        ("load_visa_apex_data", "load_novapay_apex_data"),
        ("calculate_visa_interchange", "calculate_novapay_interchange"),
        ("visa_interchange_rev", "novapay_interchange_rev"),
        ("Visa Classic", "NovaPay Classic"),
        ("Visa Platinum", "NovaPay Platinum"),
        ("Visa Signature", "NovaPay Signature"),
        ("Visa Infinite", "NovaPay Infinite"),
        ("Visa and Apex", "NovaPay and Apex"),
        ("Visa & Apex", "NovaPay & Apex"),
        ("Visa × Apex", "NovaPay × Apex"),
        ("Visa x Apex", "NovaPay x Apex"),
        ("Visa", "NovaPay"),
    ]:
        t = t.replace(a, b)

    # 2. Remove stale SAY / SHOW / ASK mention
    t = t.replace("Every slide includes structured SAY / SHOW / ASK cues.",
                  "Every slide includes 4-paragraph solution-architect narrative notes.")

    # 3. Mod 5 Set A -> Set B (Order longest/most-specific first!)
    mod5_reps = [
        ("Collinear OLS: Assigns huge +2,150 to Spend & paradoxical -1,420 to Avg Monthly!",
         "Collinear OLS: Splits twin weights arbitrarily (+12.4 Prev vs +2,147 Avg Mo)!"),
        ("Lasso L1 Cure: Zeros avg_monthly_spend (0) cleanly & stabilizes weight cleanly!",
         "Lasso L1 Cure: Zeros tenure/age/util cleanly & isolates avg_monthly_spend!"),
        ("unnecessarily assigns a paradoxical -$1,420 slope to avg_monthly_spend",
         "inflates twin variance (VIF=15.19) and splits spend weights erratically"),
        ("assigns a HUGE NEGATIVE weight (-$1,420) to avg_monthly_spend",
         "splits nearly identical weights arbitrarily across collinear twins"),
        ("assigns a nonsensical -$1,420 slope to avg_monthly_spend in committee.",
         "triggers severe VIF=15.19 standard-error inflation across spend twins."),
        ("inverted negative weights (-$1,420) on drivers!",
         "unstable split coefficients & 3.9× inflated SEs on twins!"),
                        ("Collinear OLS shoots spend_capped wildly positive (+2,150) while slamming avg_monthly_spend sharply negative (-1,420) so two gigantic opposing weights largely cancel each other out!",
         "Collinear OLS splits spend weight unpredictably (+12.39 Prev vs +2,146.95 Avg Mo) while standard errors inflate 3.90x so correlated slopes destabilize!"),
        ("Imagine presenting a Finance committee model claiming higher average monthly spending actually decreases future quarterly spend! Even minor data updates of five new customers flip those giant cancelling signs wildly.",
         "Imagine explaining to a Finance committee why trailing quarter spend barely moves (+12.39) while monthly spend absorbs +$2,147—minor five-card updates whip collinear coefficients wildly!"),
        ("(+2,150 vs -1,420)", "(+12.4 vs +2,147)"),
        ("+2,150 vs -1,420", "+12.4 vs +2,147"),
        ("+$2,150 vs -$1,420", "+$12.4 vs +$2,147"),
        ("actually decreases future quarterly spend! Even minor data updates of five new customers flip those giant cancelling signs wildly.",
         "splits nearly identical signal arbitrarily (+12.4 Prev vs +2,147 Avg Mo)! Even minor five-card updates whip those correlated slopes wildly."),
        ("Adding +10 lifts every near-zero eigenvalue cleanly up to lambda_min + 10",
         "Adding +alpha lifts every near-zero eigenvalue cleanly up to lambda_min + alpha"),
        ("slashes RMSE 41.3% lower ($761 down to $447)", "slashes RMSE 44.7% lower ($809 down to $447)"),
        ("cuts worst single-card budget surprise 77% ($5,180 down to $1,178)", "cuts worst single-card budget surprise 81.8% ($6,566 down to $1,195)"),
        ("(+10·Prev - 27·AvgMo vs -100·Prev + 303·AvgMo)",
         "(+12·Prev + 2,147·AvgMo vs +2,150·Prev - 0·AvgMo)"),
        ("dropping avg_monthly_spend cleanly to achieve",
         "excluding collinear avg_monthly_spend & demographic noise to achieve"),
        ("Clean OLS drops it cleanly (R² = 0.9452) and Lasso L1 zeros redundant weights.",
         "Clean 6-feature OLS omits it (R² = 0.9380) and LassoCV (α=11.94) zeros noisy clutter."),
        ("Destabilizes OLS weights (+$2,150 / -$1,420) & ruins p-value inference",
         "Triggers 3.9× standard-error inflation & erratic weight splits across spend twins"),
        ("swings opposing slopes wildly (+2,150 vs -1,420).",
         "splits correlated weights unpredictably across twin predictors."),
        ("turning avg_monthly_spend sharply negative (-1,420) so two gigantic opposing weights largely cancel out",
         "splitting coefficient weight capriciously (+12.39 vs +2,146.95) across collinear twins"),
        ("Zeroing avg_monthly_spend (0) cleanly & stabilizes", "Zeroing noise clutter & stabilizing"),
        ("avg_monthly_spend (0) cleanly", "tenure, age, and util cleanly"),
        ("Lasso's zeroed coefficients", "Lasso's zeroed predictors (tenure, age, util)"),
        ("Clean drop restores interpretability; Lasso (α=25) zeroes twin cleanly!",
         "Clean drop restores p-values; LassoCV (α=11.94) zeroes tenure, age & util cleanly!"),
        ("sqrt(14.17) = 3.76×", "sqrt(15.19) = 3.90×"),
        ("1 / (1 - 0.9294) = 14.17", "1 / (1 - 0.9342) = 15.19"),
        ("1 / (1 - 0.929) = 14.17!", "1 / (1 - 0.934) = 15.19!"),
        ("VIF = 14.17", "VIF = 15.19"),
        ("VIF=14.17", "VIF=15.19"),
        ("VIF 14.17", "VIF 15.19"),
        ("VIF audit (14.17)", "VIF audit (15.19)"),
        ("VIF collinearity audit (14.17)", "VIF collinearity audit (15.19)"),
        ("14.17", "15.19"),
        # VIF individual feature numbers on Mod5 S14 / notes
        ("Tenure (1.05), Late (1.18), XB (1.34), Income (4.12)", "Tenure (1.54), Late (1.51), Age (1.20), Util (2.86)"),
        ("Credit Limit (6.20, tied to income)", "Credit Limit (8.90), Prev Spend (8.30), XB (8.12), Inc (5.80)"),
        ("tenure (1.05), trailing late payments (1.18), cross-border spend share (1.34), and household income (4.12) sit safely below 5.0, credit_limit rests reasonably at 6.20",
         "age (1.20), trailing late payments (1.51), tenure (1.54), and utilization (2.86) sit below 5.0, income (5.80), cross-border (8.12), prev spend (8.30), and credit_limit (8.90) sit below 10"),
        # Mod5 Model Leaderboard & Metrics
        ("1 - (1 - 0.9452)*(200 - 1)/(200 - 10 - 1)", "1 - (1 - 0.9380)*(200 - 1)/(200 - 6 - 1)"),
        ("0.9423 exact match (0.0029 complexity adjustment vs 0.9452 R²)", "0.9361 exact match (0.0019 complexity adjustment vs 0.9380 R²)"),
        ("(R²=0.9452, n=200, p=10 features)", "(R²=0.9380, n=200, p=6 features)"),
        ("(Adj R² = 0.9423)", "(Adj R² = 0.9361)"),
        ("Verified exact match (p=10)", "Verified exact match (p=6)"),
        ("Clean Multiple OLS (p=10): R² = 0.9452 | Adj R² = 0.9423 (-0.0029 diff)",
         "Clean Multiple OLS (p=6): R² = 0.9380 | Adj R² = 0.9361 (-0.0019 diff)"),
        ("Clean Multiple OLS (no avg_monthly) || 0.9452 || 0.9423 || $761 || $534 || 15.88% || $5,180",
         "Clean Multiple OLS (6 feats) || 0.9380 || 0.9361 || $809 || $532 || 16.92% || $6,566"),
        ("Collinear OLS (incl. avg_mo, VIF=15.19) || 0.9807 || 0.9796 || $451 || $360 || 10.76% || $1,281",
         "Collinear OLS (incl. avg_mo, VIF=15.19) || 0.9809 || 0.9799 || $450 || $359 || 10.78% || $1,192"),
        ("Ridge Regression (L2, alpha=10, scaled) || 0.9799 || 0.9788 || $460 || $360 || 10.96% || $1,524",
         "RidgeCV (L2, alpha=0.01, scaled) || 0.9809 || 0.9799 || $450 || $359 || 10.78% || $1,192"),
        ("Lasso Regression (L1, alpha=25, scaled) ★ || 0.9811 || 0.9799 || $447 || $358 || 10.81% || $1,178",
         "LassoCV (L1, alpha=11.94, scaled) ★ || 0.9811 || 0.9802 || $447 || $358 || 10.76% || $1,195"),
        ("ElasticNet (L1+L2, alpha=0.1, l1=0.5) || 0.9765 || 0.9751 || $499 || $382 || 11.81% || $2,476",
         "ElasticNetCV (L1+L2, a=0.01, l1=.95) || 0.9808 || 0.9799 || $450 || $359 || 10.79% || $1,197"),
        ("0.9452", "0.9380"),
        ("0.9423", "0.9361"),
        ("$761", "$809"),
        ("15.88%", "16.92%"),
        ("5,180", "6,566"),
        ("0.9807", "0.9809"),
        ("0.9796", "0.9799"),
        ("1,281", "1,192"),
        ("$451", "$450"),
        ("Ridge L2 (α=10, R²=0.9799)", "RidgeCV L2 (α=0.01, R²=0.9809)"),
        ("Ridge (L2 α=10)", "RidgeCV (L2 α=0.01)"),
        ("Ridge α=10 (0.9799)", "RidgeCV α=0.01 (0.9809)"),
        ("Ridge (α=10, scaled): R² = 0.9799, RMSE = $460", "RidgeCV (α=0.01, scaled): R² = 0.9809, RMSE = $450"),
        ("Ridge (α=10)", "RidgeCV (α=0.01)"),
        ("Ridge(alpha=10)", "RidgeCV(alpha=0.01)"),
        ("alpha=10", "alpha=0.01"),
        ("α=10", "α=0.01"),
        ("0.9799) & ElasticNet (0.9765)", "0.9809) & ElasticNet (0.9808)"),
        ("Ridge (0.9799) & ElasticNet (0.9765)", "RidgeCV (0.9809) & ElasticNetCV (0.9808)"),
        ("Ridge ($460), & ElasticNet ($499)", "RidgeCV ($450), & ElasticNetCV ($450)"),
        ("($447 vs $460/$499)", "($447 vs $450/$450)"),
        ("0.9765", "0.9808"),
        ("$460", "$450"),
        ("1,524", "1,192"),
        ("10.96%", "10.78%"),
        ("11.81%", "10.79%"),
        ("2,476", "1,197"),
        ("$499", "$450"),
        ("alpha=25", "alpha=11.94"),
        ("alpha = 25", "alpha = 11.94"),
        ("α=25", "α=11.94"),
        ("Α=25", "α=11.94"),
        ("a=25", "a=11.94"),
        ("Lasso (0.9811 → 0.9799 Adj)", "Lasso (0.9811 → 0.9802 Adj)"),
        ("Adj R² 0.9799", "Adj R² 0.9802"),
        ("Adj R² = 0.9799", "Adj R² = 0.9802"),
        ("Adjusted R² (0.9799)", "Adjusted R² (0.9802)"),
        ("Adjusted R² = 0.9799", "Adjusted R² = 0.9802"),
        ("| 0.9799 |", "| 0.9802 |"),
        ("1,178", "1,195"),
        ("10.81%", "10.76%"),
        ("~7.0% WAPE", "7.31% WAPE"),
        ("(~7.0%)", "(7.31%)"),
        ("(~7%)", "(7.31%)"),
        ("$534", "$532"),
        ("0.1809", "0.1737"),
        ("-51.8%", "-48.7%"),
        ("+3.6 pts R²", "+4.3 pts R²"),
        ("+3.5 pts", "+4.3 pts"),
        ("-41% vs Clean OLS ($809 → $447)", "-44.7% vs Clean OLS ($809 → $447)"),
        ("-77% ($6,566 → $1,195)", "-81.8% ($6,566 → $1,195)"),
    ]
    for a, b in mod5_reps:
        t = t.replace(a, b)
    # Catch remaining 0.9799 when referencing Ridge ONLY in Mod5 R2 comparisons
    if mod_num == 5 or (slide_num and mod_num != 5):
        t = t.replace("0.9799 R²", "0.9809 R²").replace("R² = 0.9799", "R² = 0.9809").replace("R²=0.9799", "R²=0.9809")

    # 4. Mod 6 Set A -> Set B
    mod6_reps = [
        # Protect Mod 1 tier default 81.2% BEFORE touching classification 81.2%!!
        ("drives 81.2% of defaults", "__KEEP_MOD1_812__"),
        ("81.2% of all defaults", "__KEEP_MOD1_812_ALL__"),
        ("81.2% of credit losses", "__KEEP_MOD1_812_LOSS__"),
        ("81.2% / 36.2%", "__KEEP_MOD1_812_RATIO__"),
        ("100.0% Train → 70.8% Test", "100.0% Train → 68.8% Test"),
        ("100% Train → 70.8% Test", "100% Train → 68.8% Test"),
        ("100%→70.8%", "100%→68.8%"),
        ("100% -> 70.8%", "100% -> 68.8%"),
        ("Drops 29.2 Pts!", "Drops 31.2 Pts!"),
        ("29.2 percentage points", "31.2 percentage points"),
        ("29.2 pts", "31.2 pts"),
        ("29-pt chasm", "31.2-pt chasm"),
        ("0.8463", "0.8478"),
        ("0.846", "0.848"),
        ("84.63%", "84.78%"),
        ("133,150", "132,850"),
        ("133.2K", "132.8K"),
        ("$133K", "$132.8K"),
        ("67,650", "62,500"),
        ("67.7K", "62.5K"),
        ("$67.6K", "$62.5K"),
        ("$68K", "$62.5K"),
        ("65,500", "70,350"),
        ("49.2%", "53.0%"),
        ("-49%", "-53.0%"),
        ("−49%", "−53.0%"),
        ("49%", "53.0%"),
        ("84.4%", "85.7%"),
        ("65/77", "66/77"),
        ("65 TN", "66 TN"),
        ("12 FP", "11 FP"),
        ("26→12 FP", "26→11 FP"),
        ("26 → 12 FP", "26 → 11 FP"),
        ("26 -> 12", "26 -> 11"),
        ("12 Bad approved", "11 Bad approved"),
        ("60,000", "55,000"),
        ("$60K", "$55K"),
        ("21 FN", "19 FN"),
        ("3,150", "2,850"),
        ("51 FN", "50 FN"),
        ("7,650", "7,500"),
        ("152 TP", "154 TP"),
        ("122 TP", "123 TP"),
        ("74.8%", "75.6%"),
        ("81.2%", "82.0%"),
        ("87.9%", "89.0%"),
        ("83.5%", "83.1%"),
        ("70.8%", "68.8%"),
        ("67.73%", "65.93%"),
        ("0.6773", "0.6593"),
        ("0.677", "0.659"),
        ("120 leaves", "129 leaves"),
        ("120 Leaves", "129 Leaves"),
        ("120 lvs", "129 lvs"),
        ("120 tiny", "129 tiny"),
        ("120 ultra-narrow", "129 ultra-narrow"),
        ("120 terminal", "129 terminal"),
        ("31  (-$155K FP)", "32  (-$160K FP)"),
        ("31 defaults ($155,000 FP loss)", "32 defaults ($160,000 FP loss)"),
        ("31 Bad approved", "32 Bad approved"),
        ("59.7%", "58.4%"),
        ("75.7%", "73.4%"),
        ("76.4%", "76.0%"),
        ("81.5%", "82.7%"),
        ("64.9%", "61.0%"),
        ("0.7908", "0.7859"),
        ("0.791", "0.786"),
        ("+0.1135", "+0.1266"),
        ("+5.6 pts", "+7.2 pts"),
        ("+5.6 pt", "+7.2 pt"),
        ("86.4%", "84.4%"),
        ("4.4 pt", "2.4 pt"),
        ("4.4 pts", "2.4 pts"),
        ("0.8161", "0.8180"),
        ("0.816", "0.818"),
        ("200 trees, d=8", "200 trees, d=6"),
        ("200 depth-8", "200 depth-6"),
        ("depth-8", "depth-6"),
        ("262,000", "281,400"),
        ("$262K", "$281K"),
        ("14.16 Million", "15.21 Million"),
        ("beats Random Forest on ROC-AUC (0.8478 vs 0.8180) while Random Forest edges Test Accuracy (82.0% vs 82.0%)",
         "wins higher ROC-AUC (0.8478 vs 0.8180) and ties on Test Accuracy (82.0%)"),
        ("Top Accuracy: RF (82.0%)", "Tied 82.0% Acc (lower FPs LR)"),
        ("top Test Accuracy (82.0%)", "82.0% Test Acc (matching LR)"),
        ("82.0% vs 82.0%", "82.0% tie"),
        ("While RF Leads Accuracy (82.0%)", "And Ties RF on 82.0% Base Accuracy"),
        ("0.5940", "0.6309"),
        ("0.594 < 0.60", "0.6309 compact"),
    ]
    for a, b in mod6_reps:
        t = t.replace(a, b)
    t = t.replace("__KEEP_MOD1_812__", "drives 81.2% of defaults")
    t = t.replace("__KEEP_MOD1_812_ALL__", "81.2% of all defaults")
    t = t.replace("__KEEP_MOD1_812_LOSS__", "81.2% of credit losses")
    t = t.replace("__KEEP_MOD1_812_RATIO__", "81.2% / 36.2%")

    # 5. Mod 7 Set A -> Set B
    mod7_reps = [
        ("1,828.3", "1,718.4"),
        ("1,828", "1,718"),
        ("1,024.2", "863.9"),
        ("1,024", "864"),
        ("673.2", "602.1"),
        ("673", "602"),
        ("566.2", "495.9"),
        ("566", "496"),
        ("481.9", "449.2"),
        ("447.3", "416.8"),
        ("415.9", "385.6"),
        ("-63.2%", "-65.0%"),
        ("63.2%", "65.0%"),
        ("-44.0%", "-49.7%"),
        ("44.0%", "49.7%"),
        ("-34.3%", "-30.3%"),
        ("34.3%", "30.3%"),
        ("-34%", "-30.3%"),
        ("-15.9%", "-17.6%"),
        ("15.9%", "17.6%"),
        ("-14.9%", "-9.4%"),
        ("-7.2%", "-7.2%"),
        ("-7.0%", "-7.5%"),
        ("0.5794", "0.5672"),
        ("0.579", "0.567"),
        ("0.6230", "0.6398"),
        ("0.623", "0.6398"),
        ("0.5412", "0.5778"),
        ("0.541", "0.578"),
        ("0.5933", "0.5816"),
        ("0.593", "0.582"),
        ("0.5180", "0.4824"),
        ("0.5060", "0.4840"),
        ("0.4084", "0.3976"),
        ("0.5610", "0.5236"),
        ("0.6423", "0.5820"),
        ("0.5658", "0.5925"),
        ("0.8580", "1.0498"),
        ("0.9739", "1.0466"),
        ("1.2251", "1.2447"),
        ("2,133.9", "2,424.8"),
        ("1,731.3", "1,905.8"),
        ("1,935.1", "2,386.7"),
        ("1,947.9", "2,259.3"),
        ("1,863.7", "2,013.8"),
        ("1,684.4", "1,819.8"),
        ("1,561.9", "1,696.0"),
        ("0.9915", "0.9946"),
        ("0.992", "0.995"),
        ("0.9794", "0.9854"),
        ("0.9819", "0.9909"),
        ("0.5482", "0.5404"),
        ("ARI 0.548 → 0.995", "ARI 0.540 → 0.995"),
        ("0.548", "0.540"),
        ("91.7%", "92.08%"),
        ("330", "329"),
        ("33%", "32.9%"),
        ("257", "258"),
        ("25.7%", "25.8%"),
        ("74.7%", "74.4%"),
        ("23.3%", "23.4%"),
        ("78.1%", "78.0%"),
        ("30.3%", "30.2%"),
        ("1.15M", "1.14M"),
        ("1.15 million", "1.14 million"),
        ("3,472", "3,473"),
        ("2,590", "2,592"),
        ("41.3", "41.2"),
        ("30.9", "31.0"),
        ("7.3% def", "7.34% def"),
        ("11.8% def", "11.79% def"),
        ("n_init=10", "n_init=25"),
        # Preserve +23.3% sensitivity jump from Mod1 S44
        # Features used in NB07 X_scaled
        ('features = ["spend_cap", "credit_utilization_pct", "cross_border_pct",\n            "annual_income_k", "total_txn_count_qtr"]',
         'features = ["annual_income_k", "credit_limit", "credit_utilization_pct",\n            "prev_quarter_spend_clean", "cross_border_pct"]'),
        ("scaling spend_cap, util%, XB%, income & txns",
         "scaling income, credit limit, util%, clean spend & XB%"),
        ("PSI Creep (0.03 → 0.31!)", "NB07 PSI Creep (0.0072 → 1.7190!)"),
        ("(0.31 Red Trigger in Month 4)", "(1.7190 Red Trigger in Month 6)"),
        ("0.2396 → ~0.31* Red!", "0.2396 (≈ 0.25 Red! Live NB07 M6 = 1.7190)"),
        ("Monthly PSI reads `0.31`", "Monthly PSI reads `1.7190`"),
        ("Monthly PSI = 0.31", "Monthly PSI = 1.7190"),
        ("`PSI = 0.31`", "`PSI = 1.7190`"),
        ("PSI = 0.31", "PSI = 1.7190"),
        ("= 0.31", "= 1.7190"),
        ("Month 1 and 0.07 (Month 2)", "Month 1 (0.0072) and escalates to 1.7190"),
        ("at 0.03 (Month 1) and 0.07 (Month 2), macro utilization shifts to 0.16 in Month 3 before breaching 0.25 Red Alert to 0.31 in Month 4!",
         "inside Green stability at 0.0072 in Month 1, macro utilization stress drives Month 6 PSI cleanly past the 0.25 Red Alert threshold to 1.7190!"),
        ("The instant 0.31 breaches", "The instant 1.7190 breaches"),
        ("reaching 0.31 in Month 4", "reaching 1.7190 in Month 6"),
    ]
    # Note: Protect +23.3% in Mod1 S44
    t = t.replace("+23.3%", "__KEEP_MOD1_233__")
    t = t.replace("+23%", "__KEEP_MOD1_23__")
    for a, b in mod7_reps:
        t = t.replace(a, b)
    t = t.replace("__KEEP_MOD1_233__", "+23.3%")
    t = t.replace("__KEEP_MOD1_23__", "+23%")
    # Restore any legitimate Mod1 Avg Spend/Default numbers that accidentally got touched? Check: 7.3% was NOT touched! Only '7.3% def' -> '7.34% def' which is Mod7 Affluent default (and Mod1 Infinite is 6.87%)!
    return t

# Load live slides, compute page-scoped replaceAllText + full 4-para notes updates, and verify locally!
SET_A_CHECK = re.compile(
    r"(0\.8463|133,150|67,650|65,500|49%|49\.2%|84\.4%|70\.8%|67\.73%|0\.7908|0\.8161|76\.4%|14\.17|0\.9452|0\.9423|\$761|1,178|10\.81%|0\.5794|0\.9915|0\.9794|0\.9819|1,828|673|74\.7%|alpha\s*=?\s*25|α\s*=?\s*25|\-1,420|15\.88%|5,180|120 leaves|0\.5482|1\.15M|257\b|330\b|\bvisa\b)",
    re.I
)

total_note_failures = 0
total_body_leaks = 0

for m in range(1, 8):
    data = json.load(open(f"{CACHE}/Mod{m}.json"))
    spec = importlib.util.spec_from_file_location(f"m{m}", f"{WORK}/mod{m}_notes.py")
    mod_notes = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod_notes)

    requests = []
    # Build slide body element-exact replacements using page-scoped replaceAllText OR exact full-text if unambiguous
    seen_pairs_per_page = {}
    for idx, s in enumerate(data["slides"], 1):
        sid = s["objectId"]
        pairs = []
        def scan_txt(raw_t):
            new_t = transform_common(raw_t, mod_num=m, slide_num=idx)
            if new_t != raw_t:
                # Split by newline runs so replaceAllText matches single paragraph chunks without cross-run span failures!
                for r_line, n_line in zip(raw_t.splitlines(), new_t.splitlines()):
                    if r_line != n_line and r_line.strip():
                        # If multiple chunks exist on one line, find exact differing substring words or whole line
                        pairs.append((r_line, n_line))
                # Also verify whole-string diff if line counts differed
                if len(raw_t.splitlines()) != len(new_t.splitlines()):
                    pairs.append((raw_t, new_t))
        for el in s.get("pageElements", []):
            if "shape" in el:
                raw_t = "".join(te["textRun"].get("content", "") for te in el["shape"].get("text", {}).get("textElements", []) if "textRun" in te)
                scan_txt(raw_t)
            if "table" in el:
                for row in el["table"].get("tableRows", []):
                    for cell in row.get("tableCells", []):
                        raw_t = "".join(te["textRun"].get("content", "") for te in cell.get("text", {}).get("textElements", []) if "textRun" in te)
                        scan_txt(raw_t)
        seen = set()
        for old_s, new_s in pairs:
            if (old_s, new_s) in seen: continue
            seen.add((old_s, new_s))
            requests.append({
                "replaceAllText": {
                    "containsText": {"text": old_s, "matchCase": True},
                    "replaceText": new_s,
                    "pageObjectIds": [sid]
                }
            })

        # Update speaker notes with clean Set B 4-paragraph spoken notes from mod{m}_notes.py
        noid = s["slideProperties"]["notesPage"]["notesProperties"]["speakerNotesObjectId"]
        raw_cur_note = ""
        for nel in s["slideProperties"]["notesPage"]["pageElements"]:
            if nel["objectId"] == noid:
                raw_cur_note = "".join(te["textRun"]["content"] for te in nel.get("shape", {}).get("text", {}).get("textElements", []) if "textRun" in te)
        src_note = mod_notes.NOTES[idx][1] if isinstance(mod_notes.NOTES[idx], tuple) else mod_notes.NOTES[idx]
        clean_note = transform_common(src_note, mod_num=m, slide_num=idx).strip()
        paras = [p.strip() for p in re.split(r"\n\s*\n", clean_note) if p.strip()]
        if len(paras) < 4:
            total_note_failures += 1
            print(f"FAIL Mod{m} S{idx:02d} note paras={len(paras)}")
        leaks = SET_A_CHECK.findall(clean_note)
        # Allow valid Mod1 tier 81.2% share in Mod1 notes
        if m == 1:
            leaks = [x for x in leaks if "81.2" not in x]
        if m == 6:
            leaks = [x for x in leaks if not (x == "84.4%" and ("82.0" in clean_note or "2.4" in clean_note or "RF" in clean_note or "Forest" in clean_note or "RandomForest" in clean_note))]
        if leaks:
            total_note_failures += 1
            print(f"FAIL Mod{m} S{idx:02d} note leaks={leaks}")
        if raw_cur_note.strip():
            requests.append({"deleteText": {"objectId": noid, "textRange": {"type": "ALL"}}})
        requests.append({"insertText": {"objectId": noid, "insertionIndex": 0, "text": clean_note}})

    # Also test simulated body replacements locally on all shapes
    for idx, s in enumerate(data["slides"], 1):
        for el in s.get("pageElements", []):
            blocks = []
            if "shape" in el:
                blocks.append("".join(te["textRun"].get("content", "") for te in el["shape"].get("text", {}).get("textElements", []) if "textRun" in te))
            if "table" in el:
                for row in el["table"].get("tableRows", []):
                    for cell in row.get("tableCells", []):
                        blocks.append("".join(te["textRun"].get("content", "") for te in cell.get("text", {}).get("textElements", []) if "textRun" in te))
            for b in blocks:
                nb = transform_common(b, mod_num=m, slide_num=idx)
                leaks = SET_A_CHECK.findall(nb)
                if m == 6:
                    leaks = [x for x in leaks if not (x == "84.4%" and ("82.0" in nb or "84.4%" in nb.strip()))]
                if leaks:
                    total_body_leaks += 1
                    print(f"BODY LEAK Mod{m} S{idx:02d}: {leaks} in {nb[:120]!r}")

    batch_path = f"{BATCH_DIR}/mod{m}_batch.json"
    with open(batch_path, "w") as f:
        json.dump({"requests": requests}, f)
    print(f"Mod{m}: built {batch_path} ({len(requests)} requests)")

print(f"\nDRY-RUN SUMMARY: total_note_failures={total_note_failures}, total_body_leaks={total_body_leaks}")

assert total_note_failures == 0 and total_body_leaks == 0, f"Preflight failed: notes={total_note_failures}, body={total_body_leaks}"
print("\n=== EXECUTING gslides mutate raw-batch ACROSS MOD1-MOD7 ===")
for m in range(1, 8):
    pid = DECKS[m]
    bf = f"{BATCH_DIR}/mod{m}_batch.json"
    for wait in [0, 15, 35, 65]:
        if wait: time.sleep(wait)
        r = subprocess.run(["gslides", "mutate", "raw-batch", pid, "-f", bf], capture_output=True, text=True)
        if r.returncode == 0:
            print(f"Mod{m} raw-batch OK")
            break
        print(f"Mod{m} retry after {wait}s: {r.stderr.strip()[:140]}")
    else:
        raise RuntimeError(f"Mod{m} raw-batch FAILED")
    time.sleep(2.0)

print("\n=== REFRESHING gslides_cache AND VERIFYING LIVE SLIDES ===")
for m in range(1, 8):
    pid = DECKS[m]
    for wait in [0, 15, 35]:
        if wait: time.sleep(wait)
        r = subprocess.run(["gslides", "readonly", "info", pid, "--json"], capture_output=True, text=True)
        if r.returncode == 0:
            with open(f"{CACHE}/Mod{m}.json", "w") as f:
                f.write(r.stdout)
            d = json.loads(r.stdout)
            min_p = 99; bad_n = 0; body_leaks = 0; note_leaks = 0; cue_hits = 0
            for idx, s in enumerate(d["slides"], 1):
                noid = s["slideProperties"]["notesPage"]["notesProperties"]["speakerNotesObjectId"]
                nt = ""
                for nel in s["slideProperties"]["notesPage"]["pageElements"]:
                    if nel["objectId"] == noid:
                        nt = "".join(te["textRun"]["content"] for te in nel.get("shape",{}).get("text",{}).get("textElements",[]) if "textRun" in te).strip()
                paras = [p.strip() for p in re.split(r"\n\s*\n", nt) if p.strip()]
                min_p = min(min_p, len(paras))
                if len(paras) < 4: bad_n += 1
                if re.search(r"\b(SAY|SHOW|ASK):", nt): cue_hits += 1
                nl = SET_A_CHECK.findall(nt)
                if m == 1: nl = [x for x in nl if "81.2" not in x]
                if m == 6: nl = [x for x in nl if not (x == "84.4%" and ("82.0" in nt or "2.4" in nt or "RF" in nt or "Forest" in nt or "RandomForest" in nt))]
                if nl:
                    note_leaks += 1
                    print(f"  LIVE NOTE LEAK Mod{m} S{idx:02d}: {nl}")
                for el in s.get("pageElements", []):
                    for blk in (["".join(te["textRun"].get("content","") for te in el["shape"].get("text",{}).get("textElements",[]) if "textRun" in te)] if "shape" in el else []) + (["".join(te["textRun"].get("content","") for te in c.get("text",{}).get("textElements",[]) if "textRun" in te) for r_ in el["table"].get("tableRows",[]) for c in r_.get("tableCells",[])] if "table" in el else []):
                        bl = SET_A_CHECK.findall(blk)
                        if m == 6: bl = [x for x in bl if not (x == "84.4%" and ("82.0" in blk or "84.4%" in blk.strip()))]
                        if bl:
                            body_leaks += 1
                            print(f"  LIVE BODY LEAK Mod{m} S{idx:02d}: {bl} -> {blk[:90]!r}")
            print(f"LIVE CHECK Mod{m}: slides={len(d['slides'])} min_paras={min_p} <4_notes={bad_n} cue_hits={cue_hits} note_leaks={note_leaks} body_leaks={body_leaks}")
            break
    time.sleep(1.0)
