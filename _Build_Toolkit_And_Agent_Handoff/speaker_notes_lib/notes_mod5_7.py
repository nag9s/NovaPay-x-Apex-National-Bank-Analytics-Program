"""Detailed Instructor Speaker Notes for Modules 5, 6 & 7 (Pre-Read + Main Live Labs)."""

NOTES_MOD5_7 = {
    # =========================================================================
    # MODULE 5 PRE-READ
    # =========================================================================
    "05_Mod5_Spend_Forecasting_Regression/00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Module 5 Pre-Read Setup & Deterministic Banking Schema",
            "timing": "Pre-Class / Min 0–2",
            "spoken": (
                "Here we step from diagnostic data cleaning into the Module 5 Pre-Read, establishing the foundational toolkit behind Apex National Bank CFO's quarterly spend forecasting mandate. Because our target `next_quarter_spend` spans continuous positive dollar amounts rather than binary pass-or-fail flags, we frame this business challenge strictly under Supervised Regression before entering the live modeling lab.\n\n"
                "Look at how this Setup cell safeguards reliability across Google Colab, JupyterLab, and JupyterLite. We list seven core dependencies inside `_REQUIRED_PKGS`—pairing module import names such as `sklearn` and `statsmodels` with their pip package names—and probe each entry using `importlib.util.find_spec(mod) is None`. Only missing libraries trigger a quiet `%pip install -q` magic call or a `subprocess.check_call` fallback, skipping slow redundant installs. Next, `sns.set_theme(style=\"whitegrid\")` and our five shared NovaPay and Apex hex constants lock in consistent chart styling. Defining `load_novapay_apex_data(seed=42)` around `np.random.default_rng(seed)` builds an isolated PCG64 random stream rather than legacy global `np.random.seed`, preventing outside packages from altering random draws.\n\n"
                "Executing `load_novapay_apex_data(seed=42)` constructs all four relational tables deterministically in memory: `cardholders_df` at shape `(1000, 16)`, `bureau_snapshot_df` (`1,000` by `6`), `transactions_df` (`6,000` by `7`), and `monthly_portfolio_df` (`24` by `5`), including `10` extreme spending spikes (`$19,500` to `$32,000`) inside `prev_quarter_spend`. Every ordinary least squares `t`-statistic, Variance Inflation Factor, and cross-validated `alpha` across every laptop will match identically to four decimal places.\n\n"
                "Notice the confirmation line printing `(cardholders_df: (1000, 16) )`. With our deterministic banking portfolio ready, let's advance directly into Cell 4 to master Scikit-Learn's `.fit()` and `.predict()` two-dimensional input contract alongside five complementary regression accuracy metrics."
            ),
            "statements": [
                ("importlib.util.find_spec(...) & load_novapay_apex_data(seed=42)", "Confirms statsmodels + sklearn dependencies and loads all 4 NovaPay x Apex DataFrames deterministically.", "Prevents package mismatches between learners on Colab vs. local JupyterLab."),
            ],
            "output_interp": "Confirms cardholders_df (1,000 x 16) is initialized and ready.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why is next_quarter_spend suited for Regression rather than Classification?' -> Strictly positive continuous dollars ($570–$15,954), unlike binary GoodBad.",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "2D Feature Bracket Trap, Simple LinearRegression & Five CFO Error Metrics",
            "timing": "Pre-Class / Min 2–6",
            "spoken": (
                "Now let's examine how Scikit-Learn handles single-predictor forecasting on Apex's portfolio and why evaluating a CFO spend forecast demands five complementary metrics rather than relying on `R2` alone. Our mission in Cell 4 is twofold: prevent the top shape bug in `scikit-learn` and establish an honest baseline predicting `next_quarter_spend` from cleaned prior spend on `200` unseen holdout accounts.\n\n"
                "Look line by line at our preparation and estimator syntax. First, we copy `cardholders_df` and cap the ten extreme spikes using `df[\"prev_quarter_spend\"].clip(upper=df[\"prev_quarter_spend\"].quantile(0.99))` into `prev_spend_clean`. Next, `train_test_split(..., test_size=0.20, random_state=42)` creates an `800`-row training slice and a `200`-row holdout slice deterministically. Notice `lr.fit(X_tr[[\"prev_spend_clean\"]], y_tr)` and `lr.predict(X_te[[\"prev_spend_clean\"]])`: those double square brackets pass a two-dimensional `(800, 1)` DataFrame rather than a one-dimensional `(800,)` Series, because single brackets trigger an immediate `ValueError: Expected 2D array, got 1D array instead`. We then score predictions with `r2_score` (variance captured), `mean_absolute_error` (typical dollar miss), `np.sqrt(mean_squared_error(...))`—taking the explicit square root because modern `scikit-learn` dropped `squared=False`—alongside `mean_absolute_percentage_error(...) * 100` (safe only because `next_quarter_spend` remains strictly positive above `$90`) and `max_error` (worst single-card miss).\n\n"
                "Examine the printed `seed=42` console figures carefully. Reading `lr.intercept_` (`$1,298.84`) and `lr.coef_[0]` (`1.0198`) forms our fitted line `$1,298.84 + 1.0198 * prev_spend_clean`, producing holdout `R2 = 0.7643`, `MAE = $817.42`, `RMSE = $1,578.21`, `MAPE = 24.18%`, and `Max Error = $13,900.79`. Look at why `RMSE` (`$1,578.21`) nearly doubles `MAE` (`$817.42`): squaring residuals prior to averaging heavily amplifies giant individual errors such as that `$13,900.79` worst-case gap, leaving `23.6%` of spend variance uncaptured while household income and credit limits stay absent.\n\n"
                "One-feature linear regression clearly falls short of the precision Treasury requires for quarterly budgeting. Let's move to Cell 6 to switch into `statsmodels` OLS, audit exact parameter `p`-values, and see what happens when redundant spending columns collide."
            ),
            "statements": [
                ("X_tr[['prev_spend_clean']]", "Uses double square brackets to pass a 2D (800, 1) DataFrame rather than a 1D (800,) Series.", "Top beginner bug in Scikit-Learn; single brackets crash fit() immediately."),
                ("r2_score / mae / sqrt(mse) / mape*100 / max_error", "Evaluates variance explained alongside typical ($), tail-penalized ($), percentage (%), and worst-single-account ($) misses.", "Remember modern Scikit-Learn dropped squared=False in MSE—always take np.sqrt(mean_squared_error(...))."),
            ],
            "output_interp": "Prints Simple LR equation (1298.84 + 1.0198*x), Holdout R2=0.7643, MAE=$817.42, RMSE=$1,578.21, MAPE=24.18%, and Max Error=$13,900.79.",
            "diagram_interp": None,
            "room_check": "Ask: 'Look at Max Error = $13,900.79 when MAE = $817.42. How can RMSE ($1,578) be almost double MAE?' -> RMSE squares residuals before averaging, heavily amplifying extreme single-account prediction failures.",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "statsmodels OLS Explicit Intercept Trap (add_constant) & Collinearity VIF",
            "timing": "Pre-Class / Min 6–10",
            "spoken": (
                "While `scikit-learn` focuses on out-of-sample predictions, CFO governance reviews and model risk committees demand formal statistical inference: verifying which drivers genuinely move quarterly spend (`p < 0.05`) and whether near-duplicate inputs destabilize slope weights. In Cell 6, we tackle two essential `statsmodels` traps—explicit intercept insertion and the Variance Inflation Factor (`VIF`)—using a collinear sandbox of `prev_spend_clean`, `avg_monthly_spend`, and `annual_income_k`.\n\n"
                "Notice two critical syntax differences in `statsmodels.api` (`sm`). First, unlike `scikit-learn`, `sm.OLS()` never adds a Y-intercept automatically; omitting `X_sm = sm.add_constant(df[cols_collinear])` forces the fitted hyperplane straight through the origin `(0, 0)`, biasing slopes and inflating uncentered `R2`. Second, look at the reversed argument order in `sm.OLS(df[\"next_quarter_spend\"], X_sm).fit()`: the target vector `y` comes first and feature matrix `X_sm` comes second. We assemble `ols.params`, `ols.tvalues`, and `ols.pvalues` into a clean DataFrame alongside `ols.rsquared_adj` and `ols.f_pvalue`. Finally, our audit loop passes `X_sm.values` into `variance_inflation_factor(X_sm.values, i + 1)`—implementing `1 / (1 - R2_j)` while adding `+ 1` so we skip column index `0` (`const`) instead of measuring the constant intercept column itself.\n\n"
                "Inspect the exact `seed=42` output numbers closely. Even though `Adjusted R2` reaches `0.9750` (`F-test p-value = 0.00e+00`) and both `avg_monthly_spend` (`coef = 2.5453`, `t = 46.6577`, `p = 0.0000`) and `annual_income_k` (`coef = 27.2123`, `t = 36.3714`, `p = 0.0000`) appear decisively significant, `prev_spend_clean` collapses to a tiny `0.0029` slope (`t = 0.1913`, `p = 0.8483`). Prior quarterly spend looks useless solely because `prev_spend_clean` (`VIF = 7.58`) and `avg_monthly_spend` (`VIF = 9.49`, meaning nearly `90%` of its variance is linearly predictable from sibling inputs) compete with `annual_income_k` (`VIF = 2.86`), inflating standard errors and splitting signal between twins.\n\n"
                "Dropping `prev_spend_clean` purely from an inflated `p`-value would be a costly modeling mistake whenever collinearity masks real signal. Let's advance to Cell 8 to tame correlated predictors safely inside scaled `Pipeline` estimators with `RidgeCV`, `LassoCV`, `ElasticNetCV`, and residual plots."
            ),
            "statements": [
                ("sm.add_constant(df[cols_collinear])", "Prepends a column of 1.0s named 'const' so OLS fits a non-zero Y-intercept.", "Forgetting add_constant biases slopes and artificially inflates R2 in statsmodels."),
                ("variance_inflation_factor(X_sm.values, i + 1)", "Computes VIF = 1/(1 - R2_j) for feature j while skipping column 0 ('const').", "Passing i=0 inspects constant intercept VIF instead of feature 1—always check col names carefully!"),
            ],
            "output_interp": "Demonstrates prev_spend_clean p=0.8483 false insignificance alongside avg_monthly_spend p=0.0000 and VIFs (9.49 vs 7.58).",
            "diagram_interp": None,
            "room_check": "Ask: 'In a redundant pair with r=0.999, if prev_spend_clean shows OLS p-value = 0.85, should an analyst delete it as unimportant?' -> Not before checking VIF! Collinearity explodes standard errors, masking true signal.",
            "plot_file": None,
        },
        {
            "target_md_idx": 7, "code_idx": 8,
            "title": "Pipeline Scaling + Cross-Validated Regularization & L.I.N.E. Residual Plots",
            "timing": "Pre-Class / Min 10–15",
            "spoken": (
                "Now let's resolve collinearity with regularized regression while enforcing two essential production safeguards: zero cross-validation leakage and visual residual validation before trusting any model's `R2`. Our objective in Cell 8 is to put every predictor onto identical standardized units inside a `Pipeline` and inspect how `RidgeCV`, `LassoCV`, and `ElasticNetCV` stabilize correlated coefficients.\n\n"
                "Trace each line inside the benchmark carefully. First, `train_test_split(..., test_size=0.20, random_state=42)` reserves `200` unseen holdout accounts. Next, `alphas = np.logspace(-2, 3, 25)` sweeps `25` logarithmically spaced penalties from `0.01` to `1,000`, probing small and giant shrinkage strengths smoothly across orders of magnitude. Wrapping each estimator inside `Pipeline([(\"scaler\", StandardScaler()), (\"model\", est)])` forces 5-fold CV to fit `StandardScaler` separately inside each training fold—preventing data leakage and putting `$30,000` credit capacity on equal z-score footing before `alpha` penalties shrink weights. Inside `LassoCV` and `ElasticNetCV` (`l1_ratio=[0.2, 0.5, 0.9]`), setting `max_iter=10000` prevents `ConvergenceWarning` on correlated banking columns. After `.fit(X_tr_c, y_tr_c)`, we pull `.named_steps[\"model\"].alpha_` and `.coef_`, then compute `residuals = y_te_c - y_hat` from `RidgeCV`.\n\n"
                "Look at the `seed=42` results: `RidgeCV (L2)` selects `alpha = 0.01` (`scaled coefs = [25.78, 2427.25, 1074.9]`), `LassoCV (L1)` selects `alpha = 1.21` (`[26.67, 2425.79, 1074.2]`), and `ElasticNetCV` picks `alpha = 0.01` (`[43.98, 2405.61, 1077.58]`). All three penalized pipelines confirm `avg_monthly_spend` (`~2,427`) and `annual_income_k` (`~1,075`) drive the largest standardized spend effects while smoothly stabilizing `prev_spend_clean`.\n\n"
                "Now read both panels of `preread5_residuals.png` from left to right. In the left panel, \"Actual vs. Predicted (RidgeCV)\", navy holdout dots track the dashed red `45-deg Perfect Line` closely across both the `~$1,000` to `$6,000` spender group and the `~$7,600` to `$14,000` affluent band. In the right panel, \"Residuals vs. Predicted (Zero-Mean Check)\", teal errors scatter evenly above and below the red dashed `0` line from roughly `-$1,700` to `+$1,400` across both predicted bands, confirming linear fit with zero outward megaphone bias. Let's now open `05_Spend_Forecasting_Regression.ipynb` for the full 9-feature CFO spend forecasting lab."
            ),
            "statements": [
                ("Pipeline([('scaler', StandardScaler()), ('model', RidgeCV/LassoCV/ElasticNetCV)])", "Couples per-fold train-only feature standardization directly with 5-fold cross-validation penalty tuning.", "Stops data leakage during CV folds and puts every predictor on identical z-score units before L1/L2 shrinkage."),
                ("LassoCV(..., max_iter=10000) & ElasticNetCV(l1_ratio=[0.2, 0.5, 0.9])", "Sweeps 25 log-spaced alphas (0.01 to 1000) via coordinate descent with safe iteration budget.", "Default max_iter=1000 often fires ConvergenceWarning on correlated banking columns—setting 10,000 ensures clean convergence."),
            ],
            "output_interp": "Reports selected CV alphas (RidgeCV 0.01, LassoCV 1.21, ElasticNetCV 0.01) and scaled feature weights across the 3-feature sandbox.",
            "diagram_interp": "Left ('Actual vs. Predicted RidgeCV'): Navy test dots trace the dashed red 45-degree perfect-fit line from ~$1,000 to $15,500 with narrow scatter. Right ('Residuals vs. Predicted'): Teal forecast errors scatter evenly above and below the red y=0.0 line across all spend levels—confirming linear fit without severe megaphone bias.",
            "room_check": "Ask: 'What key structural difference separates Ridge (L2) from Lasso (L1) when given noisy features?' -> Ridge shrinks correlated coefficients proportionally toward zero without dropping them; Lasso's L1 diamond constraint snaps weak/redundant weights to exact 0.00.",
            "plot_file": "00_PreRead_Mod5_Regression_Regularization_Constructs__C8_0.png",
        },
    ],

    # =========================================================================
    # MODULE 5 MAIN NOTEBOOK
    # =========================================================================
    "05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb": [
        {
            "target_md_idx": 0, "code_idx": 1,
            "title": "Module 5 Setup: CFO Spend Target Verification & Packages",
            "timing": "Hour 7 (Min 15–18)",
            "spoken": (
                "Welcome to Module 5 Live Execution, where we solve Apex National Bank CFO's quarterly spend forecasting mandate inside CRISP-DM Phases 4 and 5. Treasury relies on accurate individual projections of `next_quarter_spend` across active cardholders to budget NovaPay's `1.85%` interchange revenue pool and plan disciplined credit-line expansions across tiers.\n\n"
                "Let's trace what this Setup cell initializes before we split accounts or train models. First, `_REQUIRED_PKGS` checks six libraries—including `statsmodels` and `sklearn`—via `importlib.util.find_spec(mod) is None` so any absent package installs quietly without delaying Colab or JupyterLab startup. We import `sm` and `variance_inflation_factor` for statistical inference alongside `Pipeline`, `StandardScaler`, `LinearRegression`, `RidgeCV`, `LassoCV`, `ElasticNetCV`, and all five regression metrics, then register our NovaPay Navy, Gold, Apex Teal, and Alert Red visual palette. After running `load_novapay_apex_data(seed=42)`, we reproduce Module 4's P99 Winsorization directly: computing `p99_spend = reg_df[\"prev_quarter_spend\"].quantile(0.99)` and applying `.clip(upper=p99_spend)` into `prev_quarter_spend_clean` so the ten extreme `$19.5K–$32K` spend anomalies cannot tilt squared-error slopes.\n\n"
                "Examine the printed `seed=42` target diagnostics right below: `next_quarter_spend` spans from a minimum of `$570.39` to a mean of `$5,121.74` and a maximum of `$15,954.48`. Because every single account spends strictly above `$570` next quarter, our continuous target carries zero division-by-zero hazards inside percentage metrics like `MAPE`.\n\n"
                "With our target bounds verified and P99-cleaned spend ready, let's advance to Cell 3 to partition our `800 / 200` holdout vault and benchmark Simple Linear Regression against Multiple Linear Regression."
            ),
            "statements": [
                ("load_novapay_apex_data(seed=42) & statsmodels/sklearn imports", "Initializes all modeling engines and verifies continuous target positive domain.", "Confirms zero division-by-zero risks in MAPE percentage KPIs before modeling starts."),
            ],
            "output_interp": "Confirms next_quarter_spend ranges from $570.39 to $15,954.48 (Mean $5,121.74).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why would MAPE break if next_quarter_spend contained $0 accounts?' -> Division by $0 yields infinity/NaN; always pair Dollar-Weighted WAPE or MAE alongside MAPE in dormant retail portfolios.",
            "plot_file": None,
        },
        {
            "target_md_idx": 2, "code_idx": 3,
            "title": "Baseline Benchmark: Simple LR (1 Feature) vs. Clean Multiple LR (6 Features)",
            "timing": "Hour 7 (Min 18–29)",
            "spoken": (
                "Can prior spend alone support CFO interchange budgeting, or do household income, credit capacity, international activity, and delinquency history carry indispensable predictive signal? In Cell 3, we run an `80/20` holdout benchmark comparing single-predictor Simple Linear Regression against a clean six-feature Multiple Linear Regression baseline across identical `200` unseen accounts.\n\n"
                "Follow the evaluation scaffold from top to bottom. We wrap all five diagnostics inside `eval_regression(y_true, y_pred, name)`—returning `R2`, `MAE ($)`, `RMSE ($)` via `np.sqrt(mean_squared_error(y_true, y_pred))`, `MAPE (%)`, and `Max_Error ($)`—so every model competes under identical definitions with zero formula drift. Next, `train_test_split(reg_df, test_size=0.20, random_state=42)` freezes an aligned `800`-account training set and `200`-account holdout vault shared across every section of Module 5. Look at both `.fit()` calls: `slr.fit(train_df[[\"prev_quarter_spend_clean\"]], y_train)` uses double brackets to pass a two-dimensional `(800, 1)` DataFrame, whereas `mlr.fit(train_df[multi_features], y_train)` pairs prior spend with `annual_income_k` (purchasing power), `credit_limit` (open-to-buy capacity), `cross_border_pct` (affluent travel share), `late_payments_12m` (liquidity stress), and `tenure_months` (account maturity).\n\n"
                "Examine the `seed=42` holdout results directly. Simple Linear Regression fits `next_quarter_spend = 1298.84 + 1.0198 * prev_quarter_spend_clean`, producing `R2 = 0.7643`, `MAE = $817.42`, `RMSE = $1,578.21`, `MAPE = 24.18%`, and an unacceptable `$13,900.79` worst single-account miss because one variable cannot separate high-income VIPs from temporary Q1 spend fluctuations, causing quadratic error penalties to swell `RMSE` nearly double `MAE`. Expanding to six clean predictors lifts `R2` by nearly `17.4` percentage points to `0.9380`, cuts `MAE` down to `$532.45`, slashes `RMSE` almost in half from `$1,578.21` to `$809.16`, lowers `MAPE` to `16.92%`, and shrinks `Max_Error` by more than `$7,300` down to `$6,565.75`.\n\n"
                "Scikit-Learn's `LinearRegression` yields sharp error drops, yet omits `t`-statistics, `p`-values, and multicollinearity checks. Let's step into Cell 5 to run `statsmodels` OLS inference on these six features before auditing what happens when collinear `avg_monthly_spend` enters."
            ),
            "statements": [
                ("train_test_split(reg_df, test_size=0.20, random_state=42)", "Constructs an aligned 800 Train / 200 Holdout split sharing identical indices across experiments.", "Fixing random_state=42 guarantees Simple LR, MLR, OLS, Ridge, and Lasso compete fairly on the exact same 200 holdout accounts."),
                ("eval_regression(y_test, pred, name)", "Standardizes 5 holdout diagnostics (R2, MAE, RMSE, MAPE%, Max Error) in one reusable helper.", "Eliminates copy-paste formula drift across benchmark tables."),
            ],
            "output_interp": "Logs Simple LR (R2=0.7643, MAE=$817.42, RMSE=$1,578.21, MAPE=24.18%) vs. 6-Feature MLR (R2=0.9380, MAE=$532.45, RMSE=$809.16, MAPE=16.92%).",
            "diagram_interp": None,
            "room_check": "Ask: 'Notice MLR added 5 features and cut RMSE from $1,578 down to $809. Why don't we check feature importance yet before inspecting statsmodels?' -> Wait for OLS p-values AND VIF audit next!",
            "plot_file": None,
        },
        {
            "target_md_idx": 4, "code_idx": 5,
            "title": "OLS Statistical Inference & Exposing Severe Multicollinearity (VIF = 15.19)",
            "timing": "Hour 7 (Min 29–40)",
            "spoken": (
                "Before introducing finer-grained spend cadence features to push errors even lower, our Solution Architect playbook demands classical statistical accountability: confirming which drivers earn real partial slopes (`p < 0.05`) and checking Variance Inflation Factors (`VIF`) so near-duplicate columns cannot destabilize unregularized OLS weights.\n\n"
                "Follow both blocks in execution order. In Block 1, we wrap `train_df[multi_features]` inside `sm.add_constant(...)` so `statsmodels` estimates an explicit Y-intercept (`const`) rather than forcing the hyperplane through zero, then call `sm.OLS(y_train, X_ols_clean).fit()`. Organizing `ols_model.params`, `.bse`, `.tvalues`, and `.pvalues` into `ols_tbl` alongside `.rsquared`, `.rsquared_adj`, and `.f_pvalue` yields a complete econometric audit table. In Block 2, we build `collinear_features` by appending `avg_monthly_spend`, `age`, and `credit_utilization_pct`, wrap with `sm.add_constant`, and iterate `variance_inflation_factor(X_vif.values, i + 1)`—skipping column `0` (`const`) and flagging any predictor with `VIF > 10` as `\"HIGH COLLINEARITY!\"`.\n\n"
                "Examine the exact `seed=42` output across both tables. On the clean 6-feature OLS model (`Train R2 = 0.9549`, `Adjusted R2 = 0.9546`, `F-stat p-value = 0.00e+00`), every single predictor achieves statistical significance (`p <= 0.0463`): each `$1` of prior clean spend adds `+$0.4136` (`t = 25.4695`, `p = 0.0000`), each `$1K` in income adds `+$18.6147` (`p = 0.0000`), each `$1` of credit limit adds `+$0.0988` (`p = 0.0000`), each `1%` cross-border share adds `+$57.6807` (`p = 0.0000`), each late payment reduces spend by `-$65.0000` (`p = 0.0463`), and each month of tenure shifts spend by `-$2.8152` (`p = 0.0176`). Yet in Table 2, `avg_monthly_spend` triggers **`VIF = 15.19` (`HIGH COLLINEARITY!`)**, sitting above `credit_limit` (`8.90`), `prev_quarter_spend_clean` (`8.30`), and `cross_border_pct` (`8.12`), while `age` (`1.20`), `late_payments_12m` (`1.51`), and `tenure_months` (`1.54`) remain low.\n\n"
                "Because `avg_monthly_spend` carries valuable monthly cadence alongside severe collinearity (`VIF > 10`), let's move to Cell 7 and compare unregularized OLS against `RidgeCV`, `LassoCV`, and `ElasticNetCV` across all `9` standardized features."
            ),
            "statements": [
                ("sm.OLS(y_train, sm.add_constant(train_df[multi_features])).fit()", "Fits exact classical OLS returning analytical Standard Errors, t-Statistics, p-Values, and Adjusted R2 (0.9546).", "Scikit-Learn LinearRegression intentionally omits p-values; statsmodels provides inferential accountability."),
                ("variance_inflation_factor(X_vif.values, i + 1)", "Quantifies variance inflation for each feature against all remaining predictors in the 9-feature set.", "VIF > 10 proves severe collinearity (tolerance < 0.10) requiring dropping redundant features or switching to regularized shrinkage."),
            ],
            "output_interp": "Verifies all 6 clean features have p <= 0.0463 (Train R2=0.9549, Adj R2=0.9546), while adding avg_monthly_spend triggers VIF=15.19 (credit_limit=8.90, prev_quarter_spend_clean=8.30).",
            "diagram_interp": None,
            "room_check": "Ask: 'What threshold flags severe multicollinearity in banking VIF audits, and what two remedies fix it?' -> VIF > 10; drop the redundant twin feature OR apply L1/L2 regularization.",
            "plot_file": None,
        },
        {
            "target_md_idx": 6, "code_idx": 7,
            "title": "Regularization Champion Bake-Off: OLS vs. Ridge vs. Lasso vs. Elastic-Net",
            "timing": "Hour 7 (Min 40–52)",
            "spoken": (
                "Here is our CFO Champion showdown across all `9` predictors, testing whether penalized shrinkage captures finer cadence signal from `avg_monthly_spend` while taming collinearity and pruning noisy inputs such as `age` and `credit_utilization_pct`.\n\n"
                "Trace cleanly through the four-model `Pipeline` benchmark. First, `alphas_grid = np.logspace(-2, 3, 40)` creates `40` logarithmically spaced penalties spanning `0.01` up to `1,000.0`. Every estimator—`LinearRegression()`, `RidgeCV(alphas=alphas_grid, cv=5)`, `LassoCV(alphas=alphas_grid, cv=5, random_state=42, max_iter=10000)`, and `ElasticNetCV(l1_ratio=[0.2, 0.5, 0.8, 0.95], alphas=alphas_grid, cv=5, random_state=42, max_iter=10000)`—runs inside `Pipeline([(\"scaler\", StandardScaler()), (\"model\", ...)])`. Scaling inside the pipeline prevents CV fold leakage and ensures `$50,000` credit limits and smaller integer counts receive fair penalty treatment; `max_iter=10000` ensures smooth coordinate-descent convergence. Looping across `models`, we log `eval_regression` holdout scores, collect weights via `pipe.named_steps[\"model\"].coef_`, print tuned `.alpha_` values, and compute holdout Adjusted `R2` (`1 - (1 - r2_v) * (n_te - 1) / (n_te - p_used - 1)`) plus dollar-weighted `WAPE` (`sum(|y_test - pred|) / sum(|y_test|) * 100`).\n\n"
                "Look closely at the `seed=42` benchmark and Standardized Coefficients tables. Once `avg_monthly_spend` enters, all four `9`-feature models jump past `0.98` `R2`, yet **Lasso Regression (L1)**—selecting `alpha = 11.9378` via 5-fold CV—wins every top-line accuracy metric: `Test R2 = 0.9811`, `Adj_R2 = 0.9802`, `MAE = $357.55`, `RMSE = $447.43`, `MAPE = 10.76%`, `WAPE = 7.31%`, and `Max_Error = $1,195.27`, edging past `OLS` (`RMSE = $449.80`, `WAPE = 7.34%`), `RidgeCV` (`alpha = 0.01`, `RMSE = $449.81`), and `ElasticNetCV` (`alpha = 0.01`, `l1_ratio = 0.95`, `RMSE = $449.96`). Even better, look at the coefficient column: while OLS, Ridge, and Elastic-Net keep small noisy weights on `age` (`5.00` to `5.13`) and `credit_utilization_pct` (`0.78` to `2.21`), Lasso's L1 penalty zeroes `tenure_months` (`-0.00`), `age` (`0.00`), and `credit_utilization_pct` (`-0.00`), keeping six active standardized drivers led by `avg_monthly_spend` (`+$2,148.10`), `annual_income_k` (`+$620.32`), `credit_limit` (`+$544.76`), `cross_border_pct` (`+$176.50`), `late_payments_12m` (`-$143.49`), and `prev_quarter_spend_clean` (`+$7.74`).\n\n"
                "Before clearing Champion Lasso for CFO Treasury planning, let's verify all four L.I.N.E. residual assumptions in Cell 8."
            ),
            "statements": [
                ("np.logspace(-2, 3, 40)", "Searches 40 logarithmically spaced penalty strengths from alpha=0.01 up to alpha=1000.0.", "Log spacing tests tiny and giant orders of magnitude smoothly instead of wasting grid points uniformly."),
                ("LassoCV(alphas=alphas_grid, cv=5, random_state=42, max_iter=10000)", "Selects optimal L1 regularization via 5-fold CV (winning alpha=11.9378).", "Enforces exact sparsity (9 -> 6 active predictors) yielding best holdout generalization (RMSE $447.43)."),
                ("ElasticNetCV(l1_ratio=[0.2, 0.5, 0.8, 0.95], ...)", "Blends L1 sparsity and L2 grouping across 4 mixing ratios via internal CV.", "Ideal backup when correlated twin predictors must shrink together rather than dropping one arbitrarily."),
            ],
            "output_interp": "Proves Lasso (L1, alpha=11.9378) leads all models: Test R2=0.9811, Adj R2=0.9802, MAE=$357.55, RMSE=$447.43, MAPE=10.76%, Max Error=$1,195.27, WAPE=7.31% with 3 features shrunk cleanly to zero.",
            "diagram_interp": None,
            "room_check": "Ask: 'Notice credit_limit carries coefficient +544.76 inside the Lasso table, while raw OLS had ~0.0988. Why did the number jump 5,500x?' -> Pipeline ran StandardScaler first! +544.76 means a +1 Standard Deviation boost in credit limit lifts next-quarter spend by +$545—letting executives compare feature impacts apples-to-apples.",
            "plot_file": None,
        },
        {
            "target_md_idx": 6, "code_idx": 8,
            "title": "L.I.N.E. Residual Diagnostics & Heteroscedasticity Check (0.90x SD Ratio)",
            "timing": "Hour 7 (Min 52–Hour 8 Min 00)",
            "spoken": (
                "A `0.9811` headline `R2` never earns executive sign-off on its own under Federal Reserve SR 11-7 governance. In Cell 8, we audit Champion Lasso errors visually and numerically against the four L.I.N.E. assumptions—Linearity, Independence, Normality, and Equal Variance (Homoscedasticity)—to confirm unbiased, steady behavior from dormant cards up to top spenders.\n\n"
                "Look at how the diagnostic code pairs visualization with numeric thresholds across our `200` test accounts. First, `best_pred = preds_map[\"Lasso Regression (L1)\"]` and `residuals = y_test - best_pred` capture exact forecast errors (`actual - predicted`). On `axes[0]`, we scatter `y_test` against `best_pred` over a dashed `Perfect Forecast (y = y_hat)` diagonal spanning `[0, max * 1.05]`; on `axes[1]`, we place `best_pred` on the X-axis against `residuals` on Y around `axhline(0)`—deliberately plotting predicted rather than actual spend on X to prevent spurious positive tilt. After `plt.savefig(\"mod5_regression_diagnostics.png\", dpi=180)`, we split predictions at `med_split = np.median(best_pred)` to calculate `sd_high / sd_low`, check `residuals.mean()` and `residuals.skew()`, and count empirical Gaussian coverage inside `+/-1 RMSE` and `+/-2 RMSE`.\n\n"
                "Review the exact `seed=42` L.I.N.E. audit numbers: `Residual Mean = -$3.66` (virtually zero systematic bias), `Residual Skew = -0.017` (near-zero asymmetry), and `Equal Variance Ratio = 0.90x` (`$471.29` SD on the lower half versus `$424.58` SD on the upper half—zero megaphone error blowout on VIP spenders!). Moreover, `67.5%` of holdout residuals land within `+/-1 RMSE ($447.43)` and `95.5%` fall within `+/-2 RMSE`, matching textbook `68% / 95%` Gaussian theory almost identically.\n\n"
                "Now read both panels of `mod5_regression_diagnostics.png` from left to right. In the left panel, \"Lasso Regression: Actual vs. Predicted Next-Quarter Spend\", teal dots hug the dashed navy identity line tightly from `~$1,100` to `$13,900`, cleanly spanning the `~$1,100–$6,000` core group and the `~$7,700–$13,900` affluent band without curved drift. In the right panel, \"Residual Diagnostics: Predicted Spend vs. Forecast Error\", navy residuals form an even horizontal band centered along the red dashed `Zero Error Line`—spanning roughly `-$1,195` to `+$1,050` with uniform vertical thickness across both spend clusters. Next, let's advance to Cell 9 to roll these unbiased projections into the CFO's interchange revenue pool."
            ),
            "statements": [
                ("residuals = y_test - best_pred", "Computes exact dollar prediction errors (actual minus predicted) across the 200 holdout accounts.", "Positive residuals mean the model under-predicted actual Q2 spend; negative mean it over-predicted."),
                ("sd_high / sd_low & Empirical +/-1/+2 RMSE counts", "Tests Homoscedasticity numerically (0.90x variance ratio) and checks Gaussian error spread (67.5% / 95.5%).", "Proves residual noise satisfies linear regression modeling assumptions rather than exhibiting curvature or variance blowout."),
            ],
            "output_interp": "Verifies Mean residual=-$3.66, Skew=-0.017, SD ratio=0.90x, and empirical Gaussian coverage (67.5% / 95.5%), saving mod5_regression_diagnostics.png.",
            "diagram_interp": "Left ('Lasso Regression: Actual vs. Predicted Next-Quarter Spend'): Teal dots hug the dashed 45-degree red identity line tightly across the full $500–$16,000 spend domain (Test R2 = 0.9811, MAPE = 10.76%). Right ('Residual Diagnostics: Predicted Spend vs. Forecast Error'): Navy forecast errors form a clean, symmetric horizontal rectangle centered along the red Zero Error Line with constant vertical thickness (~+/-$900), visually confirming homoscedasticity.",
            "room_check": "Ask: 'What visual pattern on the right plot would signal Homoscedasticity failure (Heteroscedasticity)?' -> A widening triangle or megaphone fan where errors swell huge on high-spend VIP accounts.",
            "plot_file": "05_Spend_Forecasting_Regression__C8_0.png",
        },
        {
            "target_md_idx": 6, "code_idx": 9,
            "title": "Module 5 CFO Capstone: 0.07% Portfolio Rollup vs. 7.31% WAPE vs. 10.76% MAPE",
            "timing": "Hour 8 (Min 00–08)",
            "spoken": (
                "Here is the financial insight separating production analytics architects from junior coders: translating account-level `RMSE` and `MAPE` into aggregate `1.85%` interchange revenue certainty for Apex National Bank's CFO. Because our `-$3.66` mean residual is unbiased, positive and negative account errors cancel across the portfolio via the square-root-of-`n` cancellation effect.\n\n"
                "Trace both financial rollups inside Cell 9. First, we multiply `y_test.sum()` and `best_pred.sum()` by `0.0185` to compare actual versus predicted top-line interchange revenue (`actual_pool` vs `pred_pool`), measuring `pool_err_pct = abs(pred_pool - actual_pool) / actual_pool * 100` directly against account-level `acct_mape`. Second, we build `wape_df` and assign spend tiers with `pd.cut(wape_df[\"actual\"], [0, 1500, 5000, 999999], labels=[\"Low (<$1.5K)\", \"Core ($1.5K-$5K)\", \"High (>$5K)\"])`, then iterate `.groupby(\"Spend_Tier\", observed=False)`—preserving every categorical band cleanly—to compare unweighted `MAPE` against dollar-weighted `WAPE` (`grp[\"abs_err\"].sum() / grp[\"actual\"].sum() * 100`).\n\n"
                "Examine the exact `seed=42` numbers: across `200` holdout cards, actual Q2 spend totals `$978,685.22` (`$18,105.68` interchange pool) versus our Lasso forecast of `$979,417.53` (`$18,119.22` pool)—a microscopic **`0.07%` portfolio error**, **`143.8x` tighter** than the `10.76%` individual `MAPE`! Look at the stratified WAPE table below to see why: `Low (<$1.5K)` accounts (`n=7`, mean `$1,268`) hit `46.92%` `MAPE` (`45.24%` `WAPE`) despite a `$573.63` `MAE` purely because dividing by tiny `$1,268` denominators inflates percentages; meanwhile `Core ($1.5K-$5K)` (`n=133`, mean `$3,205`) achieves `$332.63` `MAE` (`11.44%` `MAPE`, `10.38%` `WAPE`), and `High (>$5K)` VIPs (`n=60`, mean `$9,059`) hit `$387.57` `MAE` with `5.04%` `MAPE` and an ultra-tight `4.28%` `WAPE`, pulling overall portfolio `WAPE` down to **`7.31%`**.\n\n"
                "That completes the CFO's Spend Forecasting Engine: we advanced from `0.7643` Simple LR to `0.9811` scaled Lasso, verified homoscedastic residuals, and hit `0.07%` interchange pool precision. Let's now pivot to Module 6 (`06_Default_Risk_Classification.ipynb`) to defend Apex's balance sheet against `$5,000` charge-offs using Supervised Binary Classification (`GoodBad`)."
            ),
            "statements": [
                ("actual_pool = y_test.sum() * 0.0185 vs. pred_pool", "Translates forecasted spend volume into CFO top-line interchange revenue at 1.85% blend.", "Demonstrates how unbiased zero-centered errors cancel across aggregated financial portfolios (0.07% net drift)."),
                ("wape_t = grp['abs_err'].sum() / grp['actual'].sum() * 100", "Computes Volume-Weighted Absolute Percentage Error stratified across Low/Core/High spend bands.", "Prevents small dormant accounts from distorting executive assessment of high-dollar revenue accuracy."),
            ],
            "output_interp": "Documents Actual $18,105.68 vs. Predicted $18,119.22 interchange pool (0.07% error, 143.8x tighter than 10.76% MAPE), and prints WAPE=7.31% vs. Low (<$1.5K) 46.92% MAPE.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why did Low-spend (<$1.5K) accounts suffer 46.9% MAPE while High-spend (>$5K) hit 5.0% MAPE despite smaller absolute MAE on Low accounts ($574 vs $388)?' -> Denominator math: a $574 error over a $1,268 base equals 45%+, whereas $388 over $9,059 equals barely 4.3%!",
            "plot_file": None,
        },
    ],

    # =========================================================================
    # MODULE 6 PRE-READ
    # =========================================================================
    "06_Mod6_Default_Risk_Classification/00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Module 6 Pre-Read Setup & Banking Classification Schema",
            "timing": "Pre-Class / Min 0–2",
            "spoken": (
                "Welcome to the Module 6 Pre-Read, where our modeling focus pivots from CFO spend dollars to Apex National Bank CRO's credit default defense. Here our target column `GoodBad` tracks a binary outcome—`1` for healthy repayers and `0` for charge-off defaulters—where underwriting errors carry a severe `33.3x` cost asymmetry (`$5,000` per missed default versus `$150` per missed annual interchange margin).\n\n"
                "Look at how this Setup cell guarantees identical environments across Google Colab, JupyterLab, and JupyterLite. `_REQUIRED_PKGS` inspects seven foundational libraries (`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `sklearn`, and `statsmodels`) using `importlib.util.find_spec(mod) is None`, quietly installing only missing packages before configuring `sns.set_theme(style=\"whitegrid\")` and our five shared hex constants (`NOVAPAY_NAVY`, `NOVAPAY_GOLD`, `APEX_TEAL`, `ALERT_RED`, and `SLATE_GRAY`). Inside `load_novapay_apex_data(seed=42)`, an isolated `np.random.default_rng(seed)` stream transforms `CreditHistory` (`A30` through `A34`), `credit_utilization_pct`, `late_payments_12m`, `annual_income_k`, and `tenure_months` through a logistic sigmoid function (`1.0 / (1.0 + np.exp(-logit_good))`) to generate binary `GoodBad` flags alongside `bureau_snapshot_df` (`9` missing entries), `transactions_df` (`6,000` card swipes), and `monthly_portfolio_df` (`24` monthly observations).\n\n"
                "Running `load_novapay_apex_data(seed=42)` prints `cardholders_df: (1000, 16)`, instantiating the exact `692` Good (`69.2%`) and `308` Bad (`30.8%`) portfolio cohort across every screen. Unlike continuous `next_quarter_spend`, unbounded `LinearRegression` fails on binary targets because linear outputs spill below `0.0` and above `1.0`, breaking valid probability bounds.\n\n"
                "With our deterministic risk dataset ready in memory, let's advance to Cell 4 to master categorical One-Hot Encoding, `.predict_proba()[:, 1]` slicing, Odds Ratios, and `$5,000` versus `$150` threshold sweeps."
            ),
            "statements": [
                ("load_novapay_apex_data(seed=42)", "Reproduces the 1,000-account risk cohort (692 Good / 308 Bad) identically across runs.", "Guarantees parity across Logistic Regression probability scores and tree splits."),
            ],
            "output_interp": "Confirms cardholders_df (1,000 x 16) initialized for Module 6.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why can't we use R2 or LinearRegression() directly to output default probability?' -> Linear lines shoot below 0% and above 100%, breaking valid probability bounds.",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "Logistic Regression Odds Ratios, predict_proba[:, 1] & $5K vs. $150 Loss Sweep",
            "timing": "Pre-Class / Min 2–8",
            "spoken": (
                "Default accuracy treats every prediction mistake equally, yet at Apex National Bank approving one defaulter writes off `$5,000` while turning away a healthy spender foregoes just `$150`. In Cell 4, we combine categorical encoding, continuous probability slicing (`.predict_proba()[:, 1]`), and Odds Ratio interpretation (`np.exp`) to cut expected dollar loss dramatically without retraining.\n\n"
                "Trace each line in execution order. First, we pull five key risk variables (`credit_utilization_pct`, `late_payments_12m`, `annual_income_k`, `tenure_months`, `CreditHistory`) and apply `pd.get_dummies(raw_sub, columns=[\"CreditHistory\"], drop_first=True, dtype=int)`—dropping `A30` as the baseline reference to avoid dummy-variable collinearity while ensuring `0/1` numeric integers. Next, `train_test_split(..., test_size=0.25, random_state=42, stratify=y_gb)` reserves `250` test accounts while locking exact `69.2% / 30.8%` prevalence across train and test. After fitting `Pipeline([(\"scaler\", StandardScaler()), (\"clf\", LogisticRegression(max_iter=1000, random_state=42))])`, we slice `probs = pipe_lr.predict_proba(X_te)[:, 1]` specifically grabbing column index `1` (`P(Good = 1)`), because `.predict()` locks cutoff at `0.50` and column `[:, 0]` would invert scores to `P(Default)`. Looping `cutoff in [0.50, 0.80]`, `(probs >= cutoff).astype(int)` generates business decisions unpacked via `confusion_matrix(y_te, preds).ravel()` into `(tn, fp, fn, tp)` to calculate `fp * 5000 + fn * 150` alongside `np.exp(coef_[0])`.\n\n"
                "Look at the exact `seed=42` numbers: at `Cutoff 0.50`, Apex records `TN = 52`, `FP = 25` missed defaulters, `FN = 19`, and `TP = 154`, incurring **`$127,850`** in expected loss. Moving our human decision threshold to `Cutoff 0.80` cuts `FP` more than in half from `25` down to `12` (`TN = 65`, `FN = 53`, `TP = 120`), slashing expected loss by `$59,900` down to **`$67,950`** while `ROC-AUC` stays fixed at `0.8468`. Meanwhile, Odds Ratios quantify exact driver magnitudes: `CreditHistory_A34` lifts healthy odds **`2.9092x`** (`+1.0679` log-odds) relative to `A30`, whereas `+1 SD` in `credit_utilization_pct` compresses Good odds to **`0.3562x`** (`-1.0322` log-odds) and `late_payments_12m` lowers odds to `0.6212x`.\n\n"
                "Next, let's step into Cell 6 to contrast this smooth linear scorecard against an unpruned Decision Tree, `GridSearchCV` pruning, and a 100-tree Random Forest alongside ROC and matrix plots."
            ),
            "statements": [
                ("train_test_split(..., test_size=0.25, random_state=42, stratify=y_gb)", "Reserves 250 test accounts keeping exact 69.2% / 30.8% Good/Bad prevalence across train and test.", "Stratification stops holdout risk prevalence from drifting randomly."),
                ("probs = pipe_lr.predict_proba(X_te)[:, 1]", "Slices column index 1 representing P(y=1 = Non-Default) cleanly in [0, 1].", "Using column [:, 0] flips probabilities upside down to P(Default)—always double-check .classes_ ordering!"),
                ("np.exp(pipe_lr.named_steps['clf'].coef_[0])", "Exponentiates standardized log-odds coefficients into multiplicative Odds Ratios.", "OR > 1 drives survival (Good); OR < 1 escalates default risk (Bad); OR = 1.0 means zero impact."),
            ],
            "output_interp": "Demonstrates ROC-AUC = 0.8468, Expected Loss dropping $127,850 -> $67,950 across cutoffs 0.50 -> 0.80, and exact OR leaderboard (A34=2.91x vs Util=0.36x).",
            "diagram_interp": None,
            "room_check": "Ask: 'If you raise approval cutoff P(Good) from 0.50 to 0.80, does ROC-AUC change?' -> Zero change! ROC-AUC integrates across ALL thresholds simultaneously; shifting cutoff only trades FP against FN along the same fixed curve.",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "Overfitting Tree (100% Train!) vs. GridSearchCV vs. Random Forest + ROC/CM",
            "timing": "Pre-Class / Min 8–15",
            "spoken": (
                "Tree models promise flexible nonlinear decision boundaries, yet unconstrained splits memorize training noise—a critical failure mode under Federal Reserve SR 11-7 out-of-sample testing. In Cell 6, we expose unpruned tree overfitting, rescue generalization with `GridSearchCV`, benchmark a `100`-tree `RandomForestClassifier`, and inspect paired ROC and Confusion Matrix visuals.\n\n"
                "Follow every model constructor and plotting call closely. First, `dt_raw = DecisionTreeClassifier(random_state=42)` fits without depth constraints, splitting down until leaves turn pure. Next, `GridSearchCV(DecisionTreeClassifier(random_state=42), param_grid={\"criterion\": [\"gini\", \"entropy\"], \"max_depth\": [3, 4], \"min_samples_leaf\": [10, 20]}, scoring=\"roc_auc\", cv=5)` evaluates `8` parameter combinations across `5` folds—explicitly selecting `scoring=\"roc_auc\"` for ranking power rather than `0.50` accuracy—to save `.best_estimator_`. Third, `rf = RandomForestClassifier(n_estimators=100, max_depth=4, min_samples_leaf=10, random_state=42)` averages `100` bootstrap-sampled, regularized depth-4 trees. Finally, we loop `roc_curve(y_te, y_score)` over `Logistic Reg` and `Random Forest` on `axes[0]`, render `sns.heatmap(cm_rf, annot=True, fmt=\"d\", cmap=\"Blues\")` on `axes[1]`—passing `fmt=\"d\"` so exact integers render cleanly instead of scientific floats—and save `preread6_roc_cm.png`.\n\n"
                "Examine the `seed=42` benchmark results closely: `Unpruned Tree` memorizes `1.000` Train Accuracy yet collapses to `0.720` Test Accuracy and `0.672` Test AUC (`0.280` generalization collapse). `GridSearchCV` selects `{'criterion': 'entropy', 'max_depth': 4, 'min_samples_leaf': 20}`, recovering Test Accuracy to `0.764` and Test AUC to `0.783` (`0.839` Train). `Random Forest` stabilizes variance further (`0.828` Train, `0.812` Test Accuracy, `0.817` Test AUC), while Logistic Regression (`0.847` rounded AUC) still holds top ranking separation on this smooth credit surface.\n\n"
                "Read both panels of `preread6_roc_cm.png` left to right. In the left panel, \"roc_curve(): Multi-Model Comparison\", the navy Logistic Regression curve bows higher toward the upper-left frontier (`AUC = 0.847`) above the teal Random Forest curve (`AUC = 0.817`), both far above the dashed black `Random Chance` line. In the right panel, \"Random Forest Confusion Matrix (Cutoff=0.50)\", the annotated blue 2x2 heatmap displays `TN = 49` caught defaulters top-left, **`FP = 28` missed `$5,000` defaults top-right**, `FN = 19` declined good accounts bottom-left, and `TP = 154` approved good accounts bottom-right. Let's now open `06_Default_Risk_Classification.ipynb` to run our full 15-feature CRO risk engine."
            ),
            "statements": [
                ("DecisionTreeClassifier(random_state=42) vs. GridSearchCV(..., cv=5, scoring='roc_auc')", "Contrasts unpruned leaf memorization against cross-validated max_depth & min_samples_leaf pruning.", "Remember GridSearchCV optimizes ranking quality (scoring='roc_auc') rather than default-cutoff accuracy."),
                ("RandomForestClassifier(n_estimators=100, max_depth=4, min_samples_leaf=10)", "Averages 100 bootstrap/feature-subsampled trees with regularized depth=4 leaves.", "Bagging + random feature selection stabilizes tree variance without memorizing single noisy accounts."),
            ],
            "output_interp": "Documents Unpruned DT (1.000 -> 0.720, AUC 0.672), Tuned DT (AUC 0.783), Random Forest (Test 0.812, AUC 0.817), plus side-by-side ROC & Confusion Matrix plot.",
            "diagram_interp": "Left ('roc_curve(): Multi-Model Comparison'): Deep navy Logistic Regression curve tracks higher toward the top-left corner (AUC=0.847) than Teal Random Forest (AUC=0.817), far above the black diagonal random coin-flip (AUC=0.50). Right ('Random Forest Confusion Matrix Cutoff=0.50'): Blue annotated 2x2 grid shows True Negatives (49 caught defaulters top-left), **Top-Right False Positives = 28 (missed $5,000 defaults!)**, Bottom-Left False Negatives = 19, and True Positives = 154 approved healthy accounts.",
            "room_check": "Ask: 'On the 2x2 Confusion Matrix, why does Top-Right (Pred Good, Actual Bad) bankrupt Apex Bank 33x faster than Bottom-Left?' -> Top-Right writes off a $5,000 credit balance, whereas Bottom-Left merely foregoes $150 Q2 interchange.",
            "plot_file": "00_PreRead_Mod6_Classification_Ensembles_Constructs__C6_0.png",
        },
    ],

    # =========================================================================
    # MODULE 6 MAIN NOTEBOOK
    # =========================================================================
    "06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb": [
        {
            "target_md_idx": 0, "code_idx": 1,
            "title": "Module 6 Live Lab Setup & Stratified 750 / 250 Underwriting Split",
            "timing": "Hour 8 (Min 08–12)",
            "spoken": (
                "Welcome to Module 6 Live Execution, where we architect Apex National Bank CRO's credit default classification engine under CRISP-DM Phases 4 and 5. In card underwriting, one missed `$5,000` charge-off erases the interchange earned on `$270,270` of healthy card spend (`33.3x` penalty asymmetry against `$150` of missed annual margin), while Federal Reserve SR 11-7 and ECOA / Regulation B require calibrated probabilities and clear adverse-action reasons.\n\n"
                "Trace each line inside this Setup cell carefully. `_REQUIRED_PKGS` checks five libraries (`numpy`, `pandas`, `matplotlib`, `seaborn`, `sklearn`) via `importlib.util.find_spec`, importing `GridSearchCV`, `Pipeline`, `StandardScaler`, `LogisticRegression`, `DecisionTreeClassifier`, `RandomForestClassifier`, and seven classification metrics alongside our brand hex palette. After executing `load_novapay_apex_data(seed=42)`, we apply P99 Winsorization (`quantile(0.99)`) on `prev_quarter_spend` into `prev_quarter_spend_clean` and build feature matrix `X` using `pd.get_dummies(clf_df[num_features + cat_features], columns=cat_features, drop_first=True, dtype=int)`. Combining `8` numeric predictors, `3` `card_tier` dummies (`Classic` reference), and `4` `CreditHistory` dummies (`A30` reference) constructs an exact `15`-column underwriting matrix while excluding `customer_id`, `avg_monthly_spend`, `total_txn_count_qtr`, `next_quarter_spend`, `GoodBad`, and `true_persona` to seal target leakage. Finally, `train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)` preserves identical class ratios across training and test sets.\n\n"
                "Examine the `seed=42` console readout: `X` holds shape `(1000, 15)`, split into `750` training records and `250` holdout applications at `69.20%` Good (`1`) and `30.80%` Bad (`0`) prevalence—placing `77` real defaulters and `173` healthy cardholders inside `X_test`. Notice why our modeling dataset oversamples historical defaults to `30.80%` versus a `3.2%–5%` live production portfolio, setting up our algebraic Bayes prior-odds recalibration at the close of Cell 7.\n\n"
                "With our leak-free stratified vault initialized, let's advance to Cell 3 to fit Apex's SR 11-7 Logistic Regression scorecard and decode its Confusion Matrix and Odds Ratios."
            ),
            "statements": [
                ("pd.get_dummies(clf_df[num + cat], columns=cat, drop_first=True, dtype=int)", "Produces clean 15-feature underwriting matrix (1,000 x 15) excluding leakage targets and unmodeled raw IDs.", "8 numeric predictors + 3 card_tier dummies (Classic baseline) + 4 CreditHistory dummies (A30 baseline) = exact 15 columns."),
                ("train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)", "Holds out exact 250 test applications preserving exact 69.20% Good / 30.80% Bad proportion.", "Ensures exactly 77 Actual Defaulters and 173 Actual Good customers sit inside X_test."),
            ],
            "output_interp": "Confirms X=(1000, 15), Train=750, Test=250, Good=69.20% / Bad=30.80%.",
            "diagram_interp": None,
            "room_check": "Ask: 'Inside X_test (n=250) with 30.80% default rate, how many actual defaulters are we guarding against?' -> 0.308 * 250 = 77 Bad accounts (and 173 Good accounts).",
            "plot_file": None,
        },
        {
            "target_md_idx": 2, "code_idx": 3,
            "title": "SR 11-7 Champion Scorecard: Logistic Regression, Matrix & Odds Ratios",
            "timing": "Hour 8 (Min 12–24)",
            "spoken": (
                "Under Federal Reserve SR 11-7 model risk governance, every production credit scorecard requires a transparent, calibrated baseline before testing complex ensembles. In Cell 3, we fit Apex National Bank's primary Logistic Regression scorecard across all `15` underwriting columns, unpack its default `0.50` Confusion Matrix, and convert standardized log-odds weights into multiplicative Odds Ratios.\n\n"
                "Look line by line at how `pipe_lr` enforces sound engineering. Wrapping `(\"scaler\", StandardScaler())` ahead of `(\"clf\", LogisticRegression(max_iter=1000, random_state=42))` inside a `Pipeline` fits column means and standard deviations strictly on the `750` training applications—eliminating holdout leakage and scaling `$50,000` credit limits onto equal footing with binary bureau flags while granting `1,000` optimization iterations. After `.fit(X_train, y_train)`, we generate hard `0.50`-threshold calls via `pipe_lr.predict(X_test)` alongside calibrated survival scores via `pipe_lr.predict_proba(X_test)[:, 1]`. Unpacking `confusion_matrix(y_test, y_pred_lr).ravel()` assigns `[0, 1]` row-major counts directly into `tn, fp, fn, tp`, placing `Actual Bad (0) / Pred Good (1)` (`fp`) in the costly top-right cell. We then pull `pipe_lr.named_steps[\"clf\"].coef_[0]` and exponentiate via `np.exp(...)` inside `lr_coefs`.\n\n"
                "Inspect the exact `seed=42` scorecard metrics closely. At default cutoff `0.50`, Logistic Regression blocks `TN = 51` defaulters, approves `TP = 154` healthy customers, declines `FN = 19` good applicants, and approves **`FP = 26` missed defaulters** out of `180` total approvals—yielding `Accuracy = 0.8200`, `Precision = 0.8556`, `Recall = 0.8902`, `F1 = 0.8725`, and threshold-free **`ROC-AUC = 0.8478`**. Across the Odds Ratio table, `CreditHistory_A34` (`LogOdds = +1.0620`, `OR = 2.8920`) nearly triples healthy repayment odds versus baseline `A30`, aided by `CreditHistory_A32` (`OR = 1.6191`), `annual_income_k` (`OR = 1.2058`), and `credit_limit` (`OR = 1.1865`), whereas `+1 SD` rises in `credit_utilization_pct` (`LogOdds = -1.0493`, `OR = 0.3502`) and `late_payments_12m` (`-0.4851`, `OR = 0.6156`) pull survival odds sharply lower.\n\n"
                "Letting `26` defaulters slip through at `$5,000` each proves why `82.00%` accuracy still hides steep balance-sheet risk. Next, let's check in Cell 5 whether Decision Trees or a 200-tree Random Forest surpass `0.8478` ROC-AUC."
            ),
            "statements": [
                ("Pipeline([('scaler', StandardScaler()), ('clf', LogisticRegression(max_iter=1000, random_state=42))])", "Standardizes inputs strictly inside training fit before solving L2-regularized maximum-likelihood log-odds.", "Meets Federal Reserve SR 11-7 explainability expectations natively via additive feature log-odds."),
                ("confusion_matrix(y_test, y_pred_lr).ravel()", "Unpacks TN=51, FP=26, FN=19, TP=154 cleanly into Python variables.", "Note scikit-learn orders classes ascending [0, 1], putting Actual Bad / Pred Good (FP=26) in row 0, col 1 (top-right!)."),
            ],
            "output_interp": "Documents TN=51, FP=26, FN=19, TP=154 | Acc=0.8200 | Prec=0.8556 | Recall=0.8902 | F1=0.8725 | ROC-AUC=0.8478 and top Odds Ratios.",
            "diagram_interp": None,
            "room_check": "Ask: 'If CreditHistory_A34 carries Odds Ratio = 2.8920, what happens to predicted odds of repayment compared to reference A30 holding utilization and income constant?' -> Healthy repayment odds nearly triple (2.89x higher) relative to A30!",
            "plot_file": None,
        },
        {
            "target_md_idx": 4, "code_idx": 5,
            "title": "Decision Tree Memorization Shock, GridSearchCV Rescue & 200-Tree Random Forest",
            "timing": "Hour 8 (Min 24–38)",
            "spoken": (
                "Can nonlinear Decision Trees or a 200-tree Random Forest uncover hidden credit interactions missed by additive log-odds, or will axis-aligned splits degrade calibration and generalization? In Cell 5, we run a controlled four-model competition pitting Logistic Regression against an unconstrained Decision Tree, a 5-fold `GridSearchCV`-pruned Decision Tree, and a `200`-tree `RandomForestClassifier`.\n\n"
                "Examine the three tree builders alongside our `eval_clf` auditing helper. First, `dt_overfit = DecisionTreeClassifier(random_state=42)` splits without depth or leaf limits. Second, `dt_grid = GridSearchCV(DecisionTreeClassifier(random_state=42), param_grid={\"criterion\": [\"gini\", \"entropy\"], \"max_depth\": [3, 4, 5, 6], \"min_samples_leaf\": [5, 10, 20]}, scoring=\"roc_auc\", cv=5)` sweeps `24` hyperparameter configurations across `5` folds (`120` tree fits) optimizing ranking power (`scoring=\"roc_auc\"`) rather than `0.50` accuracy, returning `dt_tuned = dt_grid.best_estimator_`. Third, `rf_model = RandomForestClassifier(n_estimators=200, max_depth=6, min_samples_leaf=5, random_state=42)` averages `200` bootstrap and feature-subsampled trees capped at depth `6`. Inside `eval_clf`, we compute Train vs Test Accuracy (`Overfit_Gap`), Precision, Recall, F1, `ROC_AUC`, `FP_BadAsGood`, and `brier_score_loss(y_te, te_prob)`—quantifying probability calibration error essential for threshold policy math.\n\n"
                "Look closely at the `seed=42` benchmark numbers—two crucial lessons emerge immediately. First, `Unpruned DT` grows `depth = 15` with `129` fragile leaves, memorizing `1.0000` Train Accuracy yet collapsing to `0.688` (`68.8%`) Test Accuracy (`Overfit_Gap = 0.3120`, `ROC_AUC = 0.6593`, `Brier = 0.3120`, `FP = 32`). Pruning via `GridSearchCV` selects `{'criterion': 'entropy', 'max_depth': 4, 'min_samples_leaf': 20}`, simplifying complexity down to `depth = 4` and `12` leaves while lifting Test Accuracy to `0.760` (`Gap = 0.0787`, `ROC_AUC = 0.7859`, `Brier = 0.1741`, `FP = 30`). Second, `Random Forest (200 Trees)` controls variance cleanly (`0.8440` Train Accuracy, `0.820` Test, `Gap = 0.0240`, `ROC_AUC = 0.8180`, `Brier = 0.1476`, `FP = 27`), yet **Logistic Regression remains Champion** (`ROC_AUC = 0.8478`, `Gap = 0.0107`, lowest `Brier = 0.1367`, and fewest `FP = 26`) because credit risk follows smooth monotonic utilization and delinquency slopes rather than jagged rectangles.\n\n"
                "Next, let's advance to Cell 6 to visualize all four ROC curves, the Random Forest Confusion Matrix, and top Gini risk drivers side by side."
            ),
            "statements": [
                ("GridSearchCV(..., param_grid={'criterion':['gini','entropy'], 'max_depth':[3,4,5,6], 'min_samples_leaf':[5,10,20]}, scoring='roc_auc', cv=5)", "Sweeps 24 depth/leaf combinations selecting (`entropy, max_depth=4, min_samples_leaf=20`), shrinking leaves from 129 down to 12.", "Lifts Decision Tree test performance from 68.8% (AUC 0.659) up to 76.0% (AUC 0.786), erasing the 31.2% overfit gap."),
                ("RandomForestClassifier(n_estimators=200, max_depth=6, min_samples_leaf=5, random_state=42)", "Builds 200 depth-constrained decorrelated trees achieving 82.0% Test Acc and 0.8180 AUC (84.4% Train vs 82.0% Test).", "Proves strong ensemble stability (gap just 2.4%) while showcasing why linear LogReg remains Champion on monotonic additive credit scores."),
            ],
            "output_interp": "Reports Champion LogReg (AUC=0.8478, Brier=0.1367), Overfit DT (1.000->0.688, depth=15, 129 leaves), Tuned DT (depth=4, 12 leaves, AUC=0.7859), and 200-Tree RF (82.0% Test, AUC=0.8180).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why is Brier score (`0.1367` LogReg vs `0.1476` RF) so critical when you plan to move approval thresholds above 0.50?' -> Brier measures probability calibration accuracy! If P(Good)=0.80 actually pays back 65% of the time, threshold policy math breaks.",
            "plot_file": None,
        },
        {
            "target_md_idx": 4, "code_idx": 6,
            "title": "Visual Dashboard: 4-Model ROC Overlay, RF Confusion Matrix & Gini Risk Drivers",
            "timing": "Hour 8 (Min 38–46)",
            "spoken": (
                "Executive risk committees evaluate model ranking, dollar-cost errors, and top risk drivers fastest in a unified dashboard. In Cell 6, we assemble a three-panel graphic pairing threshold-free ROC curves across all four classifiers alongside Random Forest's `0.50` confusion matrix and Gini split importances.\n\n"
                "Trace each panel inside `plt.subplots(1, 3, figsize=(15.0, 4.6))`. On `axes[0]`, a loop extracts `model.predict_proba(X_test)[:, 1]`, computes `roc_curve(y_test, probs)` and `roc_auc_score(y_test, probs)`, and plots all four curves over the dashed `k--` chance diagonal (`AUC = 0.50`). On `axes[1]`, `sns.heatmap(cm_rf, annot=True, fmt=\"d\", cmap=\"Blues\", cbar=False, ...)` renders integer holdout counts for `Random Forest` at cutoff `0.50`, labeling the top-right cell explicitly as costly False Positives. On `axes[2]`, `pd.Series(rf_model.feature_importances_, index=X.columns).sort_values(ascending=True).tail(8)` sorts the top eight drivers ascending so the strongest predictor lands at the top of `axes[2].barh(...)` before saving `mod6_classification_dashboard.png` (`dpi=180`). Keep in mind one critical distinction on `axes[2]`: Gini impurity reduction stays strictly non-negative (`>= 0`), measuring importance magnitude without indicating whether higher values raise or lower default risk.\n\n"
                "Review the exact numeric hierarchy across all three panels: Logistic Regression holds `AUC = 0.848` (`0.8478`), ahead of Random Forest at `0.818` (`0.8180`), Tuned Tree at `0.786` (`0.7859`), and Unpruned Tree dragging at `0.659` (`0.6593`). Inside Random Forest's default `0.50` matrix, `TN = 50` defaulters are blocked while **`FP = 27` slip through** (`$135,000` in potential charge-offs), alongside `FN = 18` and `TP = 155`. On the Gini ranking, `credit_utilization_pct` (`~0.30`) leads `credit_limit` (`~0.17`), `annual_income_k` (`~0.12`), and `late_payments_12m` (`~0.10`).\n\n"
                "Now read `mod6_classification_dashboard.png` left to right. Panel 1 (`\"ROC Curve Comparison (Holdout Set)\"`) places the navy Logistic Regression frontier highest across nearly every false-positive rate above teal Random Forest and gold Tuned Tree, while red Unpruned Tree sags near the gray dashed diagonal. Panel 2 (`\"Random Forest Confusion Matrix (Top-Right = Costly FP!)\"`) renders the 2x2 blue matrix with `50` and `27` across the top row and `18` and `155` across the bottom row. Panel 3 (`\"Random Forest Top 8 Risk Drivers\"`) presents eight teal horizontal bars stepping down from `credit_utilization_pct` through `credit_limit`, `annual_income_k`, `late_payments_12m`, `prev_quarter_spend_clean`, `tenure_months`, `cross_border_pct`, and `age`. Let's enter Cell 7 for our CRO Capstone Policy, Three-Lane Routing, ECOA Reasons, and Bayes Recalibration."
            ),
            "statements": [
                ("roc_curve(y_test, probs) loop across 4 classifiers", "Traces True Positive Rate vs. False Positive Rate across every probability cutoff [0, 1].", "Makes performance gaps immediately unmistakable compared to reading summary decimals alone."),
                ("sns.heatmap(cm_rf, annot=True, fmt='d', cmap='Blues')", "Displays exact integer test-account counts cleanly inside a 2x2 blue matrix.", "Explicit title warns analysts: Top-Right (27) drives asymmetric $5,000 charge-offs."),
                ("pd.Series(rf_model.feature_importances_, index=X.columns).tail(8)", "Ranks top 8 features by weighted Gini impurity decrease across 200 trees.", "Reminds room that RF Gini importance shows variable influence magnitude—unlike LogReg Odds Ratios, it does NOT show positive/negative direction!"),
            ],
            "output_interp": "Generates and saves mod6_classification_dashboard.png (1500 x 460).",
            "diagram_interp": "Left ('ROC Curve Comparison'): Navy Logistic Regression (0.848) stays highest across nearly every FPR, followed by Teal RF (0.818) and Gold Tuned DT (0.786), while Red Unpruned DT (0.659) drops close to the diagonal random dashed line. Center ('RF Confusion Matrix'): 2x2 grid reads TN=50 (caught Bad), **FP=27 (Top-Right Costly Defaulters!)**, FN=18 (Bottom-Left Declined Good), TP=155 (Approved Good). Right ('RF Top 8 Risk Drivers'): Teal horizontal bars show `credit_utilization_pct` (~0.30) leading clearly ahead of `credit_limit` (~0.17), `annual_income_k` (~0.12), `late_payments_12m` (~0.10), `prev_quarter_spend_clean` (~0.09), `tenure_months` (~0.07), `cross_border_pct` (~0.05), and `age` (~0.04).",
            "room_check": "Ask: 'Can you tell from Panel 3 (RF Gini Bar Chart) alone whether higher `credit_utilization_pct` INCREASES or DECREASES default?' -> No! Gini importance is always >=0; you need LogReg coefficients or SHAP values for sign direction.",
            "plot_file": "06_Default_Risk_Classification__C6_0.png",
        },
        {
            "target_md_idx": 4, "code_idx": 7,
            "title": "CRO Capstone: Asymmetric Cutoff Policy (-53% Loss), Three-Lane Rules, ECOA Reasons & Bayes Prior Recalibration",
            "timing": "Hour 8 (Min 46–60)",
            "spoken": (
                "Now let's execute the Module 6 CRO Capstone, converting Champion Logistic Regression probabilities into four live underwriting safeguards: cost-minimizing threshold policy (`$5,000` FP vs `$150` FN), Three-Lane routing, ECOA / Regulation B adverse-action codes, and Bayesian prior-odds recalibration for production base rates.\n\n"
                "Follow each of the six sections cleanly. First, `build_cutoff_table(y_true, probs, cutoffs=(0.50, 0.60, 0.70, 0.80))` evaluates `(probs >= t).astype(int)` without retraining, calculating `Bad_Recall`, `Precision_Good`, `Default_Rate_Pct`, and `Expected_Loss_USD = fp_t * 5000 + fn_t * 150` across both `Logistic Regression` and `Random Forest`. Section 3 adds `average_precision_score` (`PR-AUC`), essential under rare production defaults. Section 4 slices `y_prob_lr` via `pd.cut(..., bins=[-0.01, 0.50, 0.80, 1.01])` into three operational queues. Section 5 locates the lowest-scoring test applicant (`worst_pos = int(np.argmin(y_prob_lr))`) and multiplies `pipe_lr.named_steps[\"clf\"].coef_[0]` by `scaler.transform(X_test.iloc[[worst_pos]])[0]` to isolate exact negative log-odds drivers for Reg B compliance. Section 6 computes Bayes breakeven `COST_FN / (COST_FP + COST_FN)` and `delta_log_odds = np.log((p_prod / (1 - p_prod)) / (p_lab_good / (1 - p_lab_good)))`, shifting `lo_raw` (clipped via `1e-9` bounds) to live `5.0%` and `3.2%` default targets.\n\n"
                "Inspect the `seed=42` numbers across all six blocks. Sweeping Logistic Regression from `0.50` to `0.80` cuts `FP_Missed_Bad` from `26` down to `11` (`Bad_Recall` climbs `0.6623` to `0.8571`; approved default rate drops `14.44%` to `8.21%`), saving **`$70,350` (`-53.0%`: `$132,850 -> $62,500`)** and beating Random Forest (`$84,900` loss at `0.80`; `ROC-AUC = 0.8180` / `PR-AUC = 0.9064` vs LogReg `0.8478` / `0.9123`). Three-Lane routing separates `70` `Auto-Decline (<0.50)` applicants (`51` defaults, `72.86%` default rate) from `46` `Manual / Starter [0.50, 0.80)` reviews (`15` defaults, `32.61%` default—two-thirds are healthy future spenders!) and `134` `Instant Approve (>=0.80)` cards (`11` defaults, `8.21%`). For lowest-scoring applicant Index `769` (`P(Good) = 0.0149`, `Actual GoodBad = 0`), ECOA prints exact top-4 negative log-odds drivers: `late_payments_12m = 4.00` (`-2.0319`), `credit_utilization_pct = 83.32` (`-1.8671`), `CreditHistory_A34 = 0.00` (`-0.6886`), and `CreditHistory_A32 = 0.00` (`-0.5083`). Finally, Bayes breakeven sets `P(Bad) <= 0.0291` (`P(Good) >= 0.9709`), while prior-odds shifts (`+2.1350` at `5.0%` default; `+2.6000` at `3.2%`) shift median `P(Good)` from `0.8297` to `0.9763` and `0.9850` (`29.6%` flagged at `P(Def) >= 5%`).\n\n"
                "With CFO regression and CRO classification governed end to end, let's pivot to Module 7 (`07_Cardholder_Segmentation.ipynb`) to discover behavioral cardholder personas through Unsupervised Learning for Apex's Chief Marketing Officer."
            ),
            "statements": [
                ("build_cutoff_table(..., cutoffs=(0.50, 0.60, 0.70, 0.80))", "Sweeps decision thresholds computing FP*$5,000 + FN*$150 asymmetric loss at each business gate.", "Proves threshold tuning beats complex algorithms whenever asymmetric dollars dominate."),
                ("average_precision_score(y_test, y_prob_lr)", "Calculates Precision-Recall AUC (0.9123 LR vs 0.9064 RF) complementing ROC-AUC under imbalance.", "Important when defaulters are rare in live production portfolios."),
                ("Top 4 Negative LogOdds Contributions for Applicant #769", "Multiplies standardized applicant feature values by linear model log-odds weights for Reg B compliance.", "Generates legally required human-readable denial reasons under Equal Credit Opportunity Act (ECOA)."),
                ("delta_log_odds = np.log((p_prod/(1-p_prod)) / (p_lab_good/(1-p_lab_good)))", "Applies exact Bayesian prior-odds intercept correction (+2.1350 for 5% bank; +2.6000 for 3.2% bank).", "Restores true calibrated probabilities when lab training prevalence (30.8% def) differs from live production rate (3.2% def)."),
            ],
            "output_interp": "Verifies -53.0% loss drop ($132,850 -> $62,500), 3-Lane approval breakdown, Applicant #769 ECOA top-4 denial drivers, Bayes breakeven P(Bad)<=0.0291, and prior-odds recalibration deltas (+2.135 / +2.600).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why shouldn't Apex Bank simply turn away everyone in Lane 2 ([0.50, 0.80)) permanently?' -> Two-thirds (67.4%) of Lane 2 applicants are actually healthy future spenders! Routing them to manual underwriting or low-limit secured cards captures interchange safely.",
            "plot_file": None,
        },
    ],

    # =========================================================================
    # MODULE 7 PRE-READ
    # =========================================================================
    "07_Mod7_Cardholder_Segmentation/00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb": [
        {
            "target_md_idx": 1, "code_idx": 2,
            "title": "Module 7 Pre-Read Setup: Zero-Label Unsupervised Workspace",
            "timing": "Pre-Class / Min 0–2",
            "spoken": (
                "Welcome to the Module 7 Pre-Read, marking a foundational paradigm shift across our curriculum. Throughout Modules 5 and 6, every estimator relied on supervised outcome targets (`next_quarter_spend` or `GoodBad`). Now we serve Apex National Bank's Chief Marketing Officer under Unsupervised Learning, discovering whether natural cardholder tribes emerge strictly from behavioral geometry without ever inspecting historical outcome labels.\n\n"
                "Look at the zero-friction Setup mechanics below. `_REQUIRED_PKGS` probes all seven libraries (`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `sklearn`, `statsmodels`) via `importlib.util.find_spec(mod) is None`, quietly installing only missing dependencies so Colab and JupyterLab sessions boot cleanly without redundant downloads, equipping `scipy` and `sklearn` for K-Means, Ward linkages, Silhouette evaluation, and PCA visualization. Next, `sns.set_theme(style=\"whitegrid\")` and our five shared hex constants (`NOVAPAY_NAVY`, `NOVAPAY_GOLD`, `APEX_TEAL`, `ALERT_RED`, and `SLATE_GRAY`) lock in visual consistency, while `load_novapay_apex_data(seed=42)` creates our isolated `np.random.default_rng(seed)` data generator. Inside that generator, `persona_ids` samples four latent groups (`[0.20, 0.35, 0.25, 0.20]`) spanning distinct income, credit limit, utilization, and cross-border profiles—yet we keep `true_persona`, `GoodBad`, and `next_quarter_spend` completely outside clustering inputs.\n\n"
                "Executing `load_novapay_apex_data(seed=42)` prints `cardholders_df: (1000, 16)`, building an identical `1,000`-account portfolio alongside `bureau_snapshot_df`, `transactions_df`, and `monthly_portfolio_df` so every K-Means inertia curve, Ward dendrogram, Adjusted Rand Index, and PCA projection matches identically across every screen.\n\n"
                "With our unlabeled workspace initialized, let's step into Cell 4 to standardize four behavioral dimensions and practice Scikit-Learn's target-free `.fit_predict(X_scaled)` contract alongside Elbow WCSS and Silhouette diagnostics."
            ),
            "statements": [
                ("load_novapay_apex_data(seed=42)", "Initializes the cardholder table while strictly withholding target labels during clustering.", "Trains unsupervised algorithm hygiene before computing K-Means and Ward linkages."),
            ],
            "output_interp": "Confirms cardholders_df (1,000 x 16) is loaded.",
            "diagram_interp": None,
            "room_check": "Ask: 'What single argument disappears inside `fit_predict()` in Module 7 compared to Modules 5 and 6?' -> Target vector `y`!",
            "plot_file": None,
        },
        {
            "target_md_idx": 3, "code_idx": 4,
            "title": "KMeans(n_init=25), WCSS .inertia_ Drop & Silhouette Sweep",
            "timing": "Pre-Class / Min 2–6",
            "spoken": (
                "Unsupervised clustering assigns groups using Euclidean distance across feature coordinates, meaning raw unit magnitudes directly dictate which cardholder behaviors control cluster boundaries. In Cell 4, we apply mandatory `StandardScaler` scaling before sweeping `KMeans` across `k = 2` to `5` and contrasting two core internal validation metrics: Within-Cluster Sum of Squares (`WCSS`) and `silhouette_score`.\n\n"
                "Trace each statement across these lines carefully. First, we pull four operational columns—`annual_income_k`, `credit_limit`, `credit_utilization_pct`, and `cross_border_pct`—and compute `X_scaled = StandardScaler().fit_transform(cardholders_df[cluster_cols])`, centering every axis at mean `0` and unit variance so `$30,000` credit limits cannot crush `0–65%` cross-border share. Inside `for k in [2, 3, 4, 5]`, we instantiate `KMeans(n_clusters=k, n_init=25, random_state=42)` and run `lbls = km.fit_predict(X_scaled)`—notice zero `y` target argument enters anywhere! Passing `n_init=25` launches `25` independent centroid restarts and retains the lowest-inertia partition, protecting non-convex centroid search from poor local traps. We record both `km.inertia_` (`WCSS`, which declines monotonically toward `0.0` as `k` climbs toward `1,000` individual accounts, making raw inertia minimization alone useless) and `silhouette_score(X_scaled, lbls)`—evaluating `(b - a) / max(a, b)` inside `[-1, +1]` where `a` measures within-cluster tightness and `b` measures distance to the nearest neighboring cluster.\n\n"
                "Examine the `seed=42` numbers across all four iterations: `k=2` prints `WCSS = 1,411.1` with `Silhouette = 0.6346`; `k=3` cuts inertia sharply to `559.7` (`Silhouette = 0.6234`); `k=4` bends cleanly down to `WCSS = 416.3` (`Silhouette = 0.5349`); and `k=5` nudges lower to `370.3` while Silhouette plunges to `0.4450`. Chasing raw `k=2` Silhouette blindly would lump distressed revolvers together with dormant accounts, whereas `k=4` captures the structural elbow clearly while maintaining coherent marketing granularity.\n\n"
                "Next, let's advance to Cell 6 to cross-validate `k=4` against hierarchical Ward clustering, compute `adjusted_rand_score`, project clusters onto 2D PCA axes, and render a truncated dendrogram."
            ),
            "statements": [
                ("StandardScaler().fit_transform(cardholders_df[cluster_cols])", "Scales income ($K), limits ($), util (%), and cross-border (%) onto mean 0, variance 1 before computing Euclidean distance.", "Without scaling, $30,000 credit limits crush percentage features 1,000-to-1."),
                ("KMeans(n_clusters=k, n_init=25, random_state=42).fit_predict(X_scaled)", "Runs 25 centroid initializations on unlabeled X_scaled and picks lowest inertia solution.", "Passes NO y target anywhere!"),
            ],
            "output_interp": "Prints k=2..5 sweep showing steep WCSS decline from 1,411.1 (k=2) -> 559.7 (k=3) -> 416.3 (k=4, Sil=0.5349) -> 370.3 (k=5).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why can't we simply pick K=50 where WCSS_Inertia is super tiny compared to K=4?' -> WCSS always drops toward zero as K approaches n; tiny micro-fragments lose business coherence and Silhouette drops.",
            "plot_file": None,
        },
        {
            "target_md_idx": 5, "code_idx": 6,
            "title": "Cross-Algorithm Validation (KMeans vs. Ward ARI), PCA 2D Projection & Dendrogram",
            "timing": "Pre-Class / Min 6–11",
            "spoken": (
                "How do analytics architects confirm clusters represent real cardholder structure rather than centroid randomness when no target labels exist during training? In Cell 6, we verify our `k=4` K-Means solution through three independent checks: cross-algorithm consensus against bottom-up `AgglomerativeClustering`, 2D `PCA` visualization, and a truncated hierarchical Ward dendrogram.\n\n"
                "Follow every construct in execution order. First, `km4 = KMeans(n_clusters=4, n_init=25, random_state=42).fit_predict(X_scaled)` and `agg4 = AgglomerativeClustering(n_clusters=4, linkage=\"ward\").fit_predict(X_scaled)` apply two distinct mathematical families—centroid partitioning versus bottom-up variance-minimizing merges—on identical standardized inputs. Passing both vectors into `adjusted_rand_score(km4, agg4)` quantifies partition consensus in `[-1, +1]` accurately even when K-Means assigns integer `\"0\"` to the group Ward labels `\"2\"`. Next, we fit `PCA(n_components=2, random_state=42)` onto `X_scaled`—strictly for 2D plotting AFTER clustering across all four dimensions—inspect `.explained_variance_ratio_`, plot `sns.scatterplot(..., hue=\"Cluster\", palette=\"Set2\")`, and call `dendrogram(linkage(X_scaled, method=\"ward\"), truncate_mode=\"lastp\", p=16, leaf_rotation=90)` (displaying only the top `16` merged nodes rather than `1,000` unreadable leaves) before saving `preread7_clusters.png`.\n\n"
                "Review the exact `seed=42` outputs: `Cross-algorithm ARI` achieves **`0.9519`** (`~95%` chance-corrected agreement between K-Means and Ward), while `PCA` captures **`94.36%`** (`0.9436`) of total 4D variance (`PC1 = 0.7462`, `PC2 = 0.1974`), guaranteeing our 2D map reflects actual cluster separation faithfully.\n\n"
                "Inspect both panels of `preread7_clusters.png` left to right. Left (`\"sns.scatterplot(): PCA 2D Projection of K=4 Clusters\"`): the `Set2` palette reveals four distinct islands—mint green `Cluster 0` at upper-left (`PC1 ~ -2.3` to `-1.3`, `PC2 ~ +0.1` to `+1.8`), peach-orange `Cluster 1` in center-left (`PC1 ~ -1.0` to `+0.5`, `PC2 ~ -0.9` to `+0.6`), periwinkle blue `Cluster 3` at bottom-left (`PC1 ~ -1.2` to `-0.1`, `PC2 ~ -1.7` to `-0.7`), and pink `Cluster 2` isolated far right (`PC1 ~ +1.5` to `+4.5`, `PC2 ~ -0.4` to `+1.3`). Right (`\"Truncated Ward Dendrogram (lastp=16)\"`): `16` parenthesized leaf sub-nodes coalesce through orange and green branches (`y = 4` to `17`) into two main trunks (`y ~ 9` and `y ~ 41`) before the top blue merge near `y ~ 72`. Now let's move to Cell 8 to profile clusters in original dollar units."
            ),
            "statements": [
                ("adjusted_rand_score(km4, agg4)", "Computes permutation-invariant cluster agreement (ARI = 0.9519) even if K-Means calls a group 'Cluster 0' and Ward calls it 'Cluster 2'.", "Naive raw percentage overlap fails when cluster integer IDs permute randomly; ARI handles label permutation cleanly."),
                ("PCA(n_components=2, random_state=42).fit_transform(X_scaled)", "Projects standardized features onto two orthogonal principal components preserving 94.36% total variance (PC1=74.62%, PC2=19.74%).", "Strictly a visualization lens—cluster fitting happened cleanly in full standardized space first!"),
                ("dendrogram(linkage(X_scaled, method='ward'), truncate_mode='lastp', p=16)", "Visualizes the top 16 bottom-up hierarchical cluster merges by Ward within-cluster variance increase.", "Truncation prevents unreadable 1,000-leaf barcode clutter along the horizontal axis."),
            ],
            "output_interp": "Verifies K-Means vs. Ward ARI = 0.9519, PCA explained variance sum = 94.36%, and renders preread7_clusters.png.",
            "diagram_interp": "Left ('PCA 2D Projection of K=4 Clusters'): Set2 palette shows 4 crisp, isolated islands across PC1/PC2—Green Cluster 0 (far top-left PC1 ~ -1.8, PC2 ~ +1.1), Orange Cluster 1 (center-left PC1 ~ -0.3, PC2 ~ -0.2), Blue Cluster 3 (bottom-left PC1 ~ -0.6, PC2 ~ -1.3), and Pink Cluster 2 (far right PC1 ~ +3.0, PC2 ~ +0.4). Right ('Truncated Ward Dendrogram'): Deep vertical blue legs jump sharply from y=9..41 up to the top ~72 merge, leaving four crystal-clear main cluster trunks below y=18.",
            "room_check": "Ask: 'Why did we run `linkage(X_scaled, method='ward')` BEFORE calling `PCA(2)` instead of clustering on PC1/PC2 alone?' -> Keep 100% behavioral information during clustering; use PCA only afterward to render the 2D chart.",
            "plot_file": "00_PreRead_Mod7_Unsupervised_Clustering_Constructs__C6_0.png",
        },
        {
            "target_md_idx": 7, "code_idx": 8,
            "title": "Unscaled Original-Dollar Profiling & Cluster-to-Persona Mapping",
            "timing": "Pre-Class / Min 11–15",
            "spoken": (
                "One frequent pipeline bug in unsupervised modeling appears right after calling `.fit_predict(X_scaled)`: analysts accidentally execute `.groupby(\"cluster\").mean()` on standardized z-scores instead of the original DataFrame. Reporting to Apex's Chief Marketing Officer that `\"Segment 2 sits at +1.72 standard deviations of income\"` blocks commercial decision-making because marketing teams budget campaigns in real dollars and utilization percentages; Cell 8 establishes the clean unscaled profiling pattern.\n\n"
                "Trace the concise six-line translation workflow cleanly. We copy original dollar and percentage columns via `demo = cardholders_df[cluster_cols].copy()`, attach cluster assignments with `demo[\"cluster\"] = km4`, aggregate unscaled segment means using `prof = demo.groupby(\"cluster\").mean().round(1)`, construct `name_map`, map readable labels via `prof.index.map(name_map)` into a `\"Label\"` column, and print `prof.to_string()`. Keep in mind one vital production engineering rule we apply inside the main lab: while this Pre-Read assigns generic `\"Segment_0\"` through `\"Segment_3\"` tags by integer key (`0` through `3`), production code maps persona names dynamically from centroid business rules (`avg_spend`, `avg_util_pct`) so arbitrary K-Means integer permutations across retraining batches never misroute card offers or credit risk limits.\n\n"
                "Read the exact `seed=42` unscaled averages row by row: `Segment_0` averages `$52.3K` income, `$5,419.4` credit limit, `78.0%` utilization, and `3.1%` cross-border share—immediately flagging liquidity stress unsuitable for credit-line promos. `Segment_1` averages `$78.5K` income, `$11,498.7` limit, `30.9%` utilization, and `6.9%` cross-border activity—healthy domestic everyday cardholders. `Segment_2` commands `$148.8K` income, `$28,486.6` limit, `19.4%` utilization, and `32.9%` cross-border share—distinct affluent travelers suited for lounge perks. Meanwhile, `Segment_3` holds `$67.8K` income and `$8,705.7` limit with just `6.8%` utilization and `1.3%` cross-border share—inactive dormant accounts needing low-friction wallet activation.\n\n"
                "With every Unsupervised Pre-Read construct verified, let's open `07_Cardholder_Segmentation.ipynb` to cluster all five behavioral axes (including Winsorized spend), verify the unscaled failure ablation, and establish Phase 6 MLOps monitoring."
            ),
            "statements": [
                ("demo = cardholders_df[cluster_cols].copy(); demo['cluster'] = km4", "Joins cluster IDs onto human-readable original dollar and percent units.", "Always translate cluster centroids back to original units before executive persona naming."),
            ],
            "output_interp": "Prints clear unscaled persona table: Seg 0 (78% util high risk), Seg 1 ($78.5K everyday), Seg 2 ($148.8K / 32.9% xborder), Seg 3 (6.8% util dormant).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why should persona naming logic inspect centroids (e.g., avg util > 55%) dynamically rather than hardcoding `0: Affluent`?' -> Across re-runs or new data batches, K-Means cluster integer labels can swap order cleanly while cluster traits stay constant!",
            "plot_file": None,
        },
    ],

    # =========================================================================
    # MODULE 7 MAIN NOTEBOOK
    # =========================================================================
    "07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb": [
        {
            "target_md_idx": 0, "code_idx": 1,
            "title": "Module 7 Setup: Standardized 5-Feature Behavioral Matrix (Zero Target Labels)",
            "timing": "Hour 9 (Min 00–05)",
            "spoken": (
                "Welcome to Module 7 Live Execution, concluding our 16-hour NovaPay and Apex National Bank program by answering the Chief Marketing Officer's segmentation mandate. Blanket `2%` cashback campaigns waste reward margin on affluent travelers who swipe heavily regardless while pushing debt-stressed revolvers closer to charge-off; here we uncover natural cardholder personas strictly from behavioral dimensions with zero label leakage.\n\n"
                "Follow cleanly through every engineering guardrail baked into this Setup cell. `_REQUIRED_PKGS` checks six core packages (`numpy`, `pandas`, `matplotlib`, `seaborn`, `scipy`, `sklearn`) via `importlib.util.find_spec`, importing `dendrogram`, `linkage`, `StandardScaler`, `KMeans`, `AgglomerativeClustering`, `silhouette_score`, `adjusted_rand_score`, and `PCA` alongside our five shared hex constants. After calling `load_novapay_apex_data(seed=42)`, we create `seg_df` and apply Module 4's P99 Winsorization (`quantile(0.99)` clip) onto `prev_quarter_spend` to build `prev_quarter_spend_clean`, stopping the `10` `$19.5K–$32K` flash spend spikes from pulling artificial one-account clusters. Next, `cluster_features` selects five purely behavioral inputs—`annual_income_k`, `credit_limit`, `credit_utilization_pct`, `prev_quarter_spend_clean`, and `cross_border_pct`—withholding `next_quarter_spend`, `GoodBad`, and `true_persona` completely before fitting `scaler = StandardScaler()` and calling `scaler.fit_transform(seg_df[cluster_features])` so learned means and scales stay available for production scoring.\n\n"
                "Examine the `seed=42` readout: `X_scaled` confirms exact shape `(1000, 5)` with zero target labels passed and every dollar, percentage, and capacity axis standardized to zero mean and unit variance so Euclidean distances weigh international activity equally against `$50,000` credit limits.\n\n"
                "With our leak-free five-dimensional behavioral matrix initialized, let's advance to Cell 3 to sweep `k = 2` through `8` via Elbow inertia reduction and Silhouette separation."
            ),
            "statements": [
                ("cluster_features = ['annual_income_k', 'credit_limit', 'credit_utilization_pct', 'prev_quarter_spend_clean', 'cross_border_pct']", "Selects 5 purely behavioral/capacity variables with Winsorized spend cleanly replacing noisy raw spend.", "Prevents the 10 flash spend spikes from forming artificial 1-account micro-clusters."),
                ("StandardScaler().fit_transform(seg_df[cluster_features])", "Zero-centers and scales all 5 clustering axes onto unit variance shape=(1000, 5).", "Prerequisite so Euclidean distances weigh utilization %, dollars, and cross-border share equally."),
            ],
            "output_interp": "Confirms X_scaled (1,000 x 5) initialized cleanly with zero target leakage.",
            "diagram_interp": None,
            "room_check": "Ask: 'Why wasn't `GoodBad` or `next_quarter_spend` included inside `cluster_features`?' -> Segmenting on targets leaks downstream credit outcomes; personas must discover purely behavioral tribes first.",
            "plot_file": None,
        },
        {
            "target_md_idx": 2, "code_idx": 3,
            "title": "Cluster Selection Diagnostics: Elbow Drop vs. Silhouette (k=2..8)",
            "timing": "Hour 9 (Min 05–18)",
            "spoken": (
                "Choosing cluster count `k` in enterprise banking requires balancing geometric tightness against marketing actionability rather than blindly maximizing a single metric. In Cell 3, we sweep `k = 2` through `8` across our `1,000 x 5` standardized matrix, pairing Elbow `WCSS` step reductions with average `silhouette_score` to justify selecting `k = 4` cardholder segments.\n\n"
                "Inspect the sweep loop and diagnostics carefully. Iterating `k_range = range(2, 9)`, we fit `KMeans(n_clusters=k, n_init=25, random_state=42)` via `.fit_predict(X_scaled)`—running `25` centroid restarts per `k` to avoid suboptimal splits—and record `km.inertia_` (`WCSS`) alongside `silhouette_score(X_scaled, labels_k)`. Inside `eval_k_df`, we compute marginal compactness gains via `round((1 - wcss_list[i] / wcss_list[i-1]) * 100, 1)`, then plot a `1x2` diagnostic figure (`figsize=(13.5, 4.6)`) placing vertical red dashed reference lines (`axvline(4)`) onto both curves before saving `mod7_elbow_silhouette.png` (`dpi=180`).\n\n"
                "Examine the `seed=42` seven-row table closely. Notice why Principal Architects never choose `k=2` blindly: although `k=2` posts the numerically highest raw Silhouette (`0.6398`, `WCSS = 1,718.4`), splitting cards into just two buckets merges high-utilization revolvers with dormant accounts! Stepping to `k=3` cuts WCSS by `49.7` points down to `863.9` (`Silhouette = 0.5778`), and stepping to our structural elbow at **`k=4` achieves a sharp `30.3`-point WCSS reduction down to `602.1` while maintaining strong separation (`Silhouette = 0.5672`)**. Past `k=4`, marginal WCSS gains flatten sharply—`17.6` points at `k=5` (`495.9`, `Sil = 0.5816`), `9.4` points at `k=6` (`449.2`, `Sil = 0.4824`), `7.2` points at `k=7` (`416.8`, `Sil = 0.4840`), and `7.5` points at `k=8` (`385.6`, `Sil = 0.3976`).\n\n"
                "Read both panels of `mod7_elbow_silhouette.png` left to right. Left (`\"Elbow Method: Within-Cluster Sum of Squares (WCSS)\"`): the navy line plunges steeply from `1,718.4` (`k=2`) through `863.9` (`k=3`) to the clear elbow bend at `602.1` right on the red dashed `Selected Elbow: k = 4` marker, then flattens steadily toward `385.6`. Right (`\"Silhouette Score Across Cluster Counts (Higher = Better)\"`): the teal curve starts at `0.6398` (`k=2`), holds a solid plateau across `k=3..5` (`0.5672` on the dashed `k=4` line; `0.5816` at `k=5`), and tumbles sharply to `0.4824` (`k=6`) and `0.3976` (`k=8`). Next, let's verify `k=4` in Cell 5 via Ward consensus, PCA projection, dendrogram cut, and scaling ablation."
            ),
            "statements": [
                ("KMeans(n_clusters=k, n_init=25, random_state=42) for k in range(2, 9)", "Sweeps K=2..8 computing both inertia (`WCSS`) and `silhouette_score` cleanly.", "Computes exact percentage WCSS reduction per added cluster to spot the elbow objectively."),
                ("axes[0].axvline(4) & axes[1].axvline(4)", "Marks chosen k=4 directly onto both WCSS and Silhouette curves simultaneously.", "Bridges statistical diagnostics directly with business actionability (4 card personas)."),
            ],
            "output_interp": "Prints 7-row K=2..8 diagnostic table (WCSS=602.1, -30.3 pts drop, Sil=0.5672 at k=4) and renders mod7_elbow_silhouette.png.",
            "diagram_interp": "Left ('Elbow Method: WCSS'): Steep navy drop from k=2 (1,718.4) to k=3 (863.9) and k=4 (602.1) right at the red dashed marker, then flattens smoothly from k=4..8. Right ('Silhouette Score'): Teal curve peaks at k=2 (0.64), holds strong elevated plateau across k=4..5 (~0.57–0.58) before collapsing sharply to 0.398 by k=8—justifying k=4 as the clean joint sweet spot.",
            "room_check": "Ask: 'Notice Silhouette at k=5 (`0.5816`) ticks slightly above k=4 (`0.5672`), yet k=2 sits highest (`0.6398`). Why choose k=4?' -> k=2 is too coarse (lumps Dormant with High-Util Revolvers!), while k=5 adds complexity for barely marginal WCSS improvement (-17.6 vs -30.3 pts).",
            "plot_file": "07_Cardholder_Segmentation__C3_0.png",
        },
        {
            "target_md_idx": 4, "code_idx": 5,
            "title": "Cross-Algorithm Consensus (ARI=0.9909), PCA + Ward Dendrogram & Scaling Ablation",
            "timing": "Hour 9 (Min 18–35)",
            "spoken": (
                "Before committing marketing budgets around four clusters, Cell 5 establishes three decisive validation proofs: cross-algorithm consensus between centroid K-Means and hierarchical Ward clustering, visual verification in 2D PCA space alongside a Ward dendrogram cut line, and a controlled feature-scaling ablation exposing what collapses when `StandardScaler` is omitted.\n\n"
                "Inspect cleanly across all four blocks of code. First, we fit `KMeans(n_clusters=4, n_init=25, random_state=42)` and `AgglomerativeClustering(n_clusters=4, linkage=\"ward\")` separately on `X_scaled`, evaluating `silhouette_score` on both plus `adjusted_rand_score` (`ari_agreement` between algorithms and `ari_vs_true` computed strictly post-hoc against `seg_df[\"true_persona\"]`). Second, `PCA(n_components=2, random_state=42).fit_transform(X_scaled)` projects all `1,000` accounts onto orthogonal axes (`PC1`, `PC2`) and renders `sns.scatterplot` with `[NOVAPAY_NAVY, APEX_TEAL, ALERT_RED, NOVAPAY_GOLD]`. Third, `dendrogram(linkage(X_scaled, method=\"ward\"), truncate_mode=\"lastp\", p=24, color_threshold=20)` pairs with `axes[1].axhline(20, linestyle=\"--\")` before saving `mod7_clusters_dendrogram.png`. Fourth, our ablation runs `KMeans(n_clusters=4, n_init=25, random_state=42).fit_predict(X_raw_unscaled)` directly on unstandardized dollars and percentages.\n\n"
                "Examine the exact `seed=42` numbers—every check confirms genuine behavioral structure! K-Means (`Sil = 0.5672`) and Ward Agglomerative (`Sil = 0.5671`) achieve **`ARI = 0.9909`** cross-algorithm consensus, while post-hoc recovery against latent personas reaches **`ARI = 0.9946`** (`PCA` preserves **`92.1%`** total variance: `PC1 = 73.3%`, `PC2 = 18.8%`). Now inspect the Feature Scaling Ablation below: removing `StandardScaler` collapses `ARI` versus ground truth from **`0.9946` down to `0.5404`** (`0.5406` versus scaled), scrambling segment counts from `{0: 218, 1: 329, 2: 258, 3: 195}` into `{0: 127, 1: 373, 2: 90, 3: 410}` because `$2,000–$50,000` credit-limit magnitudes hijack `99%+` of squared Euclidean distance and erase `0–100%` utilization signal.\n\n"
                "Read both panels of `mod7_clusters_dendrogram.png` closely. Left (`\"K-Means (k=4) Cardholder Segments in PCA Space (Explained Variance = 92.1%)\"`): four crisp islands separate cleanly—Navy Cluster `0` isolated far right (`PC1 > +1.7` up to `+4.9`), Teal Cluster `1` centered (`PC1 ~ -1.3` to `+0.5`, `PC2 ~ -1.0` to `+0.7`), Red Cluster `2` upper-left (`PC1 ~ -2.3` to `-1.1`, `PC2 ~ +0.3` to `+2.0` with three outlier markers near `+2.4..+2.8`), and Gold Cluster `3` compact at bottom-left (`PC2 ~ -1.8` to `-1.1`). Right (`\"Agglomerative Clustering Dendrogram (Ward Linkage)\"`): the red dashed `Cut Line (k = 4 Segments)` at `y = 20` cleanly intersects **four exact colored trunks** (orange, green, crimson, purple) well below higher blue merges near `y ~ 23.5`, `~41`, and the `~81` top split. Next, let's profile all four personas in original units and establish Phase 6 MLOps governance in Cell 7."
            ),
            "statements": [
                ("AgglomerativeClustering(n_clusters=4, linkage='ward')", "Fits bottom-up variance-minimizing hierarchical clustering independently on standardized data.", "Matches K-Means at ARI=0.9909—proving clusters are genuine geometry in data, not artifact of centroid initialization."),
                ("adjusted_rand_score(seg_df['true_persona'], seg_df['kmeans_cluster'])", "Conducts post-hoc ground-truth check (ARI=0.9946) AFTER fitting purely unsupervised models.", "Validates clustering recovery without ever exposing ground truth during training."),
                ("dendrogram(linkage(X_scaled, method='ward'), truncate_mode='lastp', p=24, color_threshold=20)", "Renders last 24 merges and colors the 4 structural branches cleanly below horizontal cut y=20.", "Gives risk executives transparent visual hierarchy of how personas coalesce."),
                ("km_unscaled = KMeans(4).fit_predict(X_raw_unscaled)", "Deliberately fits K-Means on unscaled raw dollars/percentages (collapsing ARI from 0.9946 to 0.5404).", "Unforgettable live proof of why Euclidean clustering strictly mandates feature scaling."),
            ],
            "output_interp": "Documents KMeans Sil=0.5672, Ward Sil=0.5671, Cross-Alg ARI=0.9909, Post-Hoc ARI=0.9946, PCA Variance 92.1% (PC1=73.3%, PC2=18.8%), and Unscaled Failure ARI=0.5404; saves mod7_clusters_dendrogram.png.",
            "diagram_interp": "Left ('K-Means k=4 Cardholder Segments in PCA Space'): Four distinct color islands—Gold Cluster 3 (far bottom-left Dormants), Teal Cluster 1 (center Everyday Prime), Red Cluster 2 (upper-left/top High-Util Revolvers), and Navy Cluster 0 (far right Affluent Travelers spanning PC1 > +1.5). Right ('Agglomerative Dendrogram - Ward Linkage'): Horizontal dashed red Cut Line at y=20 neatly severs 4 colored cluster trunks rising up from merged sub-nodes below y=10 up to y~33, y~38, and top merge ~78.",
            "room_check": "Ask: 'Why did unscaled K-Means scramble cluster sizes from {218, 329, 258, 195} to {127, 373, 90, 410} (ARI=0.5404)?' -> Because credit_limit varies by +/-$8,883 while credit_utilization_pct varies by +/-27—so Euclidean distance squared became 99.99% dollar limit magnitude!",
            "plot_file": "07_Cardholder_Segmentation__C5_0.png",
        },
        {
            "target_md_idx": 6, "code_idx": 7,
            "title": "CMO Commercial Action Matrix, Monthly PSI Drift Monitor & 90/10 Champion–Challenger",
            "timing": "Hour 9 (Min 35–55)",
            "spoken": (
                "Here we conclude the entire 16-hour NovaPay and Apex National Bank program—translating geometric cluster IDs into unscaled C-Suite unit economics, uniting CMO campaigns with CRO credit guardrails, and establishing CRISP-DM Phase 6 MLOps governance through monthly Population Stability Index (`PSI`) checks and `90/10` randomized holdouts.\n\n"
                "Follow the four production patterns in execution order. First, `seg_df.groupby(\"kmeans_cluster\").agg(...)` aggregates unscaled means (`annual_income_k`, `credit_limit`, `credit_utilization_pct`, `prev_quarter_spend_clean`, `cross_border_pct`) alongside post-hoc `default_rate_pct = (1 - s.mean()) * 100`. Second, rather than hardcoding fragile integer indices that permute across retraining batches, our dynamic centroid rule assigns `avg_spend > 6500` to `\"Affluent Global Travelers\"`, `avg_util_pct > 55` to `\"High-Utilization Revolvers\"`, `avg_spend < 1200` to `\"Dormant / Low-Engagement\"`, and remaining accounts to `\"Everyday Prime Transactors\"`, then maps `action_map`. Third, `compute_psi(expected, actual, bins=10)` builds training decile edges with `np.quantile`, replaces `edges[0], edges[-1]` with `-np.inf, np.inf` so extreme production shocks never fall outside bins, clips bin fractions via `np.clip(..., 1e-4, 1.0)` to prevent `np.log(0)` singularities, and sums `(a_pct - e_pct) * np.log(a_pct / e_pct)`. Fourth, `np.where(rng_ops.random(len(seg_df)) < 0.90, \"90% Treated (Offer)\", \"10% Control Holdout\")` assigns causal experiment groups per segment.\n\n"
                "Read the exact `seed=42` Persona Matrix across all four tribes: `Cluster 0` (**Affluent Global Travelers**, `218` accounts) averages `$148.64K` income, `$28,442.20` limit, `19.40%` utilization, `$8,532.12` spend, `32.85%` cross-border share, and just **`7.34%` default**—earning `NovaPay Infinite` concierge, FX-waived lounges, and limit expansion. `Cluster 1` (**Everyday Prime Transactors**, `329` accounts) posts `$77.96K` income, `$11,426.75` limit, `30.20%` utilization, `~$3,473` spend, `6.68%` cross-border share, and `23.40%` default—earning dining/grocery cashback and `Signature` upgrades. `Cluster 2` (**High-Utilization Revolvers**, `258` accounts) averages `$52.28K` income, `$5,419.38` limit, **`78.01%` utilization**, `$2,592.48` spend, and a **`74.42%` default hotspot**—receiving proactive risk monitoring, payment-plan nudges, and credit cap controls with zero promo line hikes! `Cluster 3` (**Dormant / Low-Engagement**, `195` accounts) holds `$67.60K` income, `$8,574.87` limit, `6.09%` utilization, `$386.80` spend, and `11.79%` default—receiving zero-fee mobile wallet tokenization and 90-day activation rewards. Under MLOps monitoring, Month 1 normal drift checks at **`PSI = 0.0072` (`GREEN <0.10 Stable`)**, whereas Month 6 macro stress spikes to **`PSI = 1.7190` (`RED >=0.25 RETRAIN REQUIRED`)**, while `90/10` holdouts lock causal baselines (`202/16` Affluent, `303/26` Everyday, `237/21` Revolvers, `178/17` Dormant).\n\n"
                "Across Modules 5, 6, and 7, we progressed cleanly from CFO Spend Forecasting (`0.9811` `R2`, `0.07%` interchange error) through CRO Charge-Off Defense (`-53.0%` loss cut, ECOA, Bayes calibration) to CMO Unsupervised Segmentation (`ARI = 0.9946`, PSI, `90/10` experimentation)—uniting data engineering, statistical rigor, and regulatory governance into one cohesive banking blueprint."
            ),
            "statements": [
                ("profile_df = seg_df.groupby('kmeans_cluster').agg(...)", "Summarizes cluster traits on unscaled original seg_df columns alongside discovered default_rate_pct.", "Translates geometric cluster assignments directly into bank unit economics and commercial risk actions."),
                ("dynamic centroid persona_labels + action_map", "Maps cluster IDs using trait rules (avg_spend > 6500, avg_util_pct > 55, etc.) instead of fragile integer lookup.", "Safe against cluster ID permutation during production retraining."),
                ("compute_psi(expected, actual, bins=10)", "Bins training baseline deciles and sums (a_pct - e_pct)*ln(a_pct/e_pct) with np.clip(1e-4) zero-bin safety.", "Monitors production drift objectively (<0.10 GREEN, 0.10-0.25 AMBER, >=0.25 RED Retrain)."),
                ("np.where(rng_ops.random(...) < 0.90, '90% Treated', '10% Control Holdout')", "Splits every persona proportionally via 90/10 randomized assignment.", "Proves incremental campaign lift causally vs. organic baseline spend before scaling marketing budgets."),
            ],
            "output_interp": "Prints the complete 4-Persona Matrix, Commercial Playbook, PSI drift gates (Month 1=0.0072 GREEN vs. Month 6=1.7190 RED), and 90/10 Holdout counts (Affluent 202/16, Dormant 178/17, Everyday 303/26, High-Util 237/21).",
            "diagram_interp": None,
            "room_check": "Ask: 'Why hold back a 10% Control Group inside each persona even when a model scores 99% confidence?' -> Only randomized holdouts isolate true causal incremental revenue lift from macro seasonality.",
            "plot_file": None,
        },
    ],
}
