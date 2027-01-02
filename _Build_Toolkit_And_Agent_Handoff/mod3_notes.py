# -*- coding: utf-8 -*-
"""Spoken presenter speaker notes for Module 3 (Slides 1-50)."""

NOTES = {
    1: (
        "Descriptive Statistics",
        "Welcome to Hour 6, Module 3 of our NovaPay and Apex National Bank analytics program. "
        "Earlier in Module 2, our visual exploration in Tukey boxplots surfaced ten sharp outlier spenders above eighteen thousand dollars, and our conditional heatmaps pointed toward credit utilization as a separator between healthy cardholders and defaults. "
        "Now we move from visual intuition to rigorous mathematical proof inside the 03_Descriptive_Stats_Portfolio notebook using our reproducible seed=42 portfolio of 1,000 Apex cardholders.\n\n"
        "Over the next hour, we will prove numerically why those ten extreme spend tails pull the arithmetic mean quarterly spend up to $3,850.91 while the median stays anchored at $2,963.57. "
        "That $887.34 gap between mean and median comes directly from a right-skewed distribution with a sample skewness statistic of +2.515, and we will see how that single distortion ripples through finance budgets and marketing campaigns.\n\n"
        "We are also going to stress-test measures of spread and bivariate association across the entire bank. "
        "Removing those ten high-spend anomalies cuts total portfolio range by more than half while moving the interquartile range by barely 3.5%, credit utilization emerges as our strongest linear default signal at Pearson r = -0.559, and trailing quarterly spend sits at r = +0.999 against average monthly spend in the core portfolio.\n\n"
        "Every calculation in this session builds toward a clear engineering purpose: handing Module 4 exact, audited quantitative evidence for three production hazards—extreme positive spend skew, nine missing bureau utilization values, and +0.999 collinearity—while preparing you directly for Certification Questions Q15 through Q17."
    ),
    2: (
        "1-Hour Statistical",
        "Our one-hour Module 3 roadmap divides into four tightly structured blocks so we balance theoretical mathematical foundations with immediate notebook reconciliation on our seed=42 dataset. "
        "In the first fifteen minutes, Block 1 establishes central tendency, contrasting the $3,851 arithmetic mean against the $2,964 median across all four NovaPay card tiers from Classic up to Infinite.\n\n"
        "From minute 15 to minute 32, Block 2 tackles dispersion and outlier resistance across all six continuous portfolio features. "
        "We will prove why range surges +120.0% when ten extreme outliers stay in the sample—directly anchoring Certification Question Q15—why Pandas defaults to sample ddof=1 while NumPy defaults to population ddof=0, and how the coefficient of variation puts dollars and percentages onto a single scale-free yardstick.\n\n"
        "Between minutes 32 and 46, Block 3 covers distribution symmetry, third-moment skewness, and fat-tail kurtosis. "
        "We will compare +2.515 portfolio spend skewness against +3.617 transaction ticket skewness and +0.296 NovaPay Infinite spend, locking down the directional rules tested by Certification Question Q16.\n\n"
        "Finally, minutes 46 through 60 complete Block 4 on covariance, Cauchy-Schwarz bounds keeping Pearson r strictly inside -1 to +1 for Question Q17, Spearman rank immunity, confounding versus causation, Phase 3 textbook questions Q3.1 through Q3.5, and our formal three-hazard handoff into Module 4 feature engineering."
    ),
    3: (
        "Canonical Descriptive",
        "Right here is our canonical Module 3 portfolio telemetry dashboard, which establishes the benchmark numbers carried throughout the Master Coursebook and our capstone model governance binders. "
        "On the left-hand distribution panel, quarterly spend appears as a histogram with a smooth density curve, and the asymmetry stands out immediately: the vertical dashed mean line at $3,851 sits $887 to the right of the solid gold median line at $2,964.\n\n"
        "That horizontal gap happens for a straightforward mathematical reason. "
        "The arithmetic mean acts like a physical center of mass that adds every dollar across all 1,000 cardholders before dividing by 1,000, giving our ten extreme outliers between $20,386 and $30,335 full dollar leverage. "
        "By contrast, the median only cares about sorted rank positions 500 and 501 in the middle of the deck.\n\n"
        "Turning to the Pearson correlation heatmap on the right, three coefficients anchor every downstream modeling decision we make later in the program. "
        "Credit utilization versus GoodBad posts r = -0.559 as Apex's strongest single-feature default signal, trailing spend versus next quarter spend reaches +0.97 in the healthy core for CFO revenue forecasting, and trailing spend versus average monthly spend hits r = +0.999.\n\n"
        "Together, those figures form our statistical manifest for Module 4: Hazard 1 is ten spend anomalies inflating mean and range, Hazard 2 is nine missing bureau utilization records totaling 0.9%, and Hazard 3 is +0.999 spend collinearity."
    ),
    4: (
        "Central Tendency",
        "Block 1 begins with central tendency—summarizing a distribution's center through mean, median, and mode—and shows why finance and marketing teams constantly talk past one another when they rely on a single average. "
        "Mathematically, the arithmetic mean adds every value and divides by n, weighting each account proportionally by its dollars, whereas the median sits at the 50th percentile rank midpoint and the mode captures the most frequent category or peak density.\n\n"
        "Understanding that mathematical distinction settles a critical tension inside Apex National Bank. "
        "Because multiplying sample size N by the arithmetic mean identically recovers total spend, only the arithmetic mean scales across all 1,000 cardholders to reconcile the CFO's $3,850,911.53 quarterly volume and $71,241.86 interchange fee pool at 1.85%.\n\n"
        "Now contrast that with our NovaPay and Apex Classic cashback campaign dilemma. "
        "Marketing proposes setting a Q2 portfolio cashback bonus threshold at the $3,850.91 mean, or $1,564 inside NovaPay Classic. "
        "Because ten extreme accounts pull the portfolio mean $887 past the $2,963.57 median, well over 55% of cardholders across the bank—and over 70% inside Classic where the median is just $656—sit nowhere near that target and simply ignore the promotion.\n\n"
        "Anchoring the bonus trigger just above the median at $3,200 portfolio-wide or $800 in Classic activates everyday spenders while fraud teams audit the ten spikes separately. "
        "That gives us a practical banking standard: whenever mean exceeds median by more than 15%, extreme high spenders are pulling the headline average upward."
    ),
    5: (
        "Tier Breakdown",
        "Breaking central tendency down across our four NovaPay product tiers exposes a dramatic structural pattern that portfolio-wide averages completely hide. "
        "Moving from NovaPay Classic with 278 accounts, through Platinum with 332 and Signature with 230, up to NovaPay Infinite with 160 accounts, distribution skewness drops steadily from 8.48 all the way down to 0.30.\n\n"
        "Inside NovaPay Classic, the arithmetic mean sits at $1,564, or $1,563.82 precisely, which is more than double the typical Classic median of $656. "
        "That massive +138% skew gap happens from both sides at once: near-zero dormant accounts pull the center downward, while extreme anomalies led by account APEX-10642 at $30,335.30 stretch the upper tail outward.\n\n"
        "Moving up into Platinum, mean spend is $2,894 versus a $2,750 median with 5.98 skewness, and in Signature the mean sits at $4,735 against a $3,520 median with 3.14 skewness. "
        "Then we arrive at NovaPay Infinite, where something remarkable emerges in the actual data: mean spend of $8,540 and median spend of $8,543 sit within three dollars of each other, with skewness at just 0.30—virtually a symmetric bell curve.\n\n"
        "That sharp tier contrast explains why one global statistical rule fails across a diverse banking book. "
        "Classic and Platinum demand outlier-resistant medians and P99 capping, whereas Infinite operates as a calm, symmetric margin engine generating 35.5% of total bank spend."
    ),
    6: (
        "Classic Retention",
        "Here is a concrete boardroom case study showing how reporting a mean without its companion median can derail a NovaPay Classic retention campaign right out of the gate. "
        "In Scenario A, a marketing lead pulls a summary card showing average Classic quarterly spend of $1,563.82 and launches a Q2 cashback bonus promotion requiring $1,600 in quarterly spend.\n\n"
        "Within weeks, Scenario A stalls mathematically. "
        "Because the true NovaPay Classic median sits at $655.56, half of all 278 Classic cardholders spend less than $656 per quarter, and over 70% sit well below $1,600. "
        "Asking an everyday customer spending $500 a quarter to triple their volume overnight produces almost zero behavioral lift and pushes cardholders toward competing debit or credit cards.\n\n"
        "Scenario B fixes that disconnect through our dual-metric reporting contract. "
        "Analytics delivers total Classic volume of $434.7K—278 accounts times $1,563.82—directly to the CFO's finance team for interchange revenue accruals, while simultaneously handing Marketing the Classic median of $656 and interquartile range of $2,090.\n\n"
        "Grounded in that realistic $656 baseline, Marketing sets an achievable $800 quarterly activation challenge that motivates middle-mass velocity, while high-dollar spikes between $21,000 and $30,335 go straight to fraud and commercial upgrade queues. "
        "No single number should ever be forced to handle both financial accrual and customer targeting."
    ),
    7: (
        "Measures of Dispersion",
        "Moving into Block 2, knowing a portfolio's center only gives half the picture, because two segments with the exact same $2,900 median can carry ten-fold differences in spend volatility and fraud exposure. "
        "We measure spread through four core lenses ordered strictly by outlier sensitivity: range as maximum minus minimum, sample variance dividing squared deviations by n minus 1, standard deviation as the square root of variance, and interquartile range as Q3 minus Q1.\n\n"
        "The algebra explains why those four metrics behave so differently under extreme spikes. "
        "Range ignores all 998 interior accounts and depends 100% on the two endpoints; variance and standard deviation square every distance from the mean, giving an outlier ten standard deviations out one hundred times the quadratic weight; and IQR discards the top and bottom 25% tails altogether to track only the middle 50%.\n\n"
        "In Pandas, we calculate sample standard deviation with df.std(ddof=1) and IQR with quantile(0.75) minus quantile(0.25), pairing mean plus or minus standard deviation only on symmetric tiers like Infinite at 15.4% CV while pairing median and IQR on skewed tiers like Classic at 152.6% CV. "
        "We also pass ddof=1 explicitly inside NumPy because np.std() defaults to population ddof=0.\n\n"
        "In our NovaPay portfolio, ten outliers between $20.4K and $30.3K push range up +120.0% from $13,754 to $30,255 and lift standard deviation +23.1% from $2,879 to $3,545, while IQR nudges up just +3.5% from $2,238 to $2,316—establishing the exact sensitivity ladder tested in Exam Question Q15."
    ),
    8: (
        "Dispersion",
        "This complete dispersion matrix audits all six continuous features across Apex National Bank's 1,000 seed=42 cardholders side by side, giving us clean ground truth prior to any transformation. "
        "Starting at the top row, prev_quarter_spend posts a mean of $3,851, median of $2,964, sample standard deviation of $3,545, IQR of $2,316, range of $30,255, coefficient of variation of 92.1%, and skewness of +2.515.\n\n"
        "On the next row, next_quarter_spend softens sharply to a mean of $5,122, median of $4,094, standard deviation of $3,395, IQR of $2,912, range of $15,384, CV of 66.3%, and skewness of +1.101 because Q1 outlier spikes naturally cool back toward normal run-rates in Q2. "
        "Meanwhile, annual_income_k stands out as our most stable economic pillar at 45.4% CV, with an $84.7K mean, $73.6K median, $38.4K standard deviation, $41.0K IQR, and $182.6K range.\n\n"
        "Credit limit sits at a $13,030 mean and $10,300 median with 68.2% CV, while tenure averages 48.9 months against a 46.0 median and 52.6% CV. "
        "On credit_utilization_pct, one subtle precision detail helps prevent confusion later: across all 1,000 cardholders the mean is 35.5% and the median is 26.7%, whereas across the 991 non-null rows in bureau_snapshot_df the median is 26.83%, which serves as our exact Module 4 imputation value.\n\n"
        "Because prev_quarter_spend leads the entire portfolio in range distortion, relative spread at 92.1% CV, and skewness at +2.515, it formally takes the number one hazard slot entering Module 4."
    ),
    9: (
        "Stress Test",
        "Running our live outlier stress test on prev_quarter_spend brings Certification Question Q15 to life through exact before-and-after arithmetic. "
        "When we compare the clean core cohort below $18,000 containing 990 cardholders against the full 1,000-account portfolio containing all ten extreme anomalies between $20,386 and $30,335, the breakdown points separate sharply.\n\n"
        "Fragile spread metrics react violently. "
        "Range explodes by +120.0%, more than doubling from $13,754 all the way up to $30,255, purely because maximum minus minimum has a zero percent breakdown point—a single corrupted feed or extreme luxury purchase pushes range arbitrarily high without retaining any memory of the 998 middle accounts. "
        "Standard deviation also climbs substantially, jumping +23.1% from $2,879 to $3,545 as squared deviations from those ten points outweigh the rest of the book.\n\n"
        "Order-based statistics tell the opposite story. "
        "The median edges up by just +0.7% from $2,943 to $2,964, and the interquartile range shifts only +3.5% from $2,238 to $2,316. "
        "Because IQR enjoys a 25% statistical breakdown point, up to a quarter of the upper tail could surge without budging the 75th percentile appreciably.\n\n"
        "Seeing +120.0% range inflation right beside +23.1% standard deviation and +3.5% IQR movement settles Exam Question Q15 conclusively: range is always the dispersion metric most heavily distorted by extreme outliers, while median and IQR shield executive reporting."
    ),
    10: (
        "Bessel",
        "Every financial audit in Python needs to catch a subtle default mismatch between Pandas .std() and NumPy np.std() rooted in Bessel's correction. "
        "When estimating unknown population variance from a finite sample, squared deviations around the sample mean are systematically slightly smaller than deviations around the true population mean, because the sample mean minimizes the in-sample sum of squares and consumes one degree of freedom.\n\n"
        "Dividing by n minus 1 instead of n—known as setting Delta Degrees of Freedom to ddof=1—removes that downward bias and gives an unbiased sample variance estimate. "
        "Pandas Series.std() and DataFrame.std() default to ddof=1, matching Excel's STDEV.S and R's sd(), whereas NumPy's np.std() and np.var() default silently to population ddof=0, matching Excel's STDEV.P.\n\n"
        "The size of that discrepancy depends heavily on sample size. "
        "Across our 1,000-account portfolio, prev_quarter_spend prints $3,545.12 under Pandas ddof=1 versus $3,543.35 under NumPy ddof=0, a tiny $1.77 gap. "
        "Across a 12-month macro matrix where n equals 12, however, omitting ddof=1 understates portfolio volatility by roughly 4.4%, or -4.26% precisely.\n\n"
        "One helpful nuance for modeling pipelines: Scikit-Learn's StandardScaler uses ddof=0 internally, which scales features uniformly and leaves ML predictions unaffected, while statistical risk reports, confidence intervals, and NumPy volatility audits must always specify ddof=1 explicitly."
    ),
    11: (
        "Coefficient of Variation",
        "Risk teams regularly need to rank whether Apex cardholders are more volatile in credit limits, quarterly spend, annual income, or utilization, yet raw standard deviations carry incompatible units that make direct comparison impossible. "
        "A credit limit standard deviation of $8,883 cannot sit alongside a utilization standard deviation of 27.5% or an age standard deviation of 10.6 years because dollars, percentage points, and years live on completely different scales.\n\n"
        "The coefficient of variation eliminates unit mismatch by dividing the sample standard deviation by the arithmetic mean and multiplying by 100. "
        "Because numerator and denominator share the same measurement unit, those units cancel cleanly, leaving a dimensionless percentage measuring volatility per unit of mean.\n\n"
        "Ranking Apex's six continuous pillars by CV% immediately clarifies relative portfolio instability. "
        "Trailing quarterly spend leads the bank at 92.1% CV driven by extreme tier heterogeneity and right skew, credit utilization takes second place at 77.4% CV due to its sharp bimodal split around 20% and 78%, credit limit follows at 68.2%, next quarter spend sits at 66.3%, tenure sits at 52.6%, and annual income stands as our calmest anchor at just 45.4% CV.\n\n"
        "There is one strict boundary rule on coefficient of variation: CV% only applies to strictly positive ratio-scale features like spend, income, or tenure, and must never be calculated on net returns or profit-and-loss series whose mean sits near zero."
    ),
    12: (
        "Symmetry & Skewness",
        "Block 3 moves from second-moment spread into third-moment distribution asymmetry—skewness—directly preparing us for Certification Question Q16. "
        "Mathematically, skewness standardizes the third central moment by cubing each deviation from the mean and dividing by the cubed standard deviation, with Pandas df['col'].skew() applying the adjusted Fisher-Pearson sample formula that matches scipy.stats.skew(bias=False).\n\n"
        "Cubing deviations creates a decisive geometric effect that squaring misses. "
        "While squared terms erase sign, cubed deviations preserve positive and negative direction while magnifying extreme tail gaps exponentially, so just ten accounts between $20,386 and $30,335 generate huge positive cubed terms that lift portfolio spend skewness to +2.515 and Q1 transaction ticket skewness to +3.617.\n\n"
        "That geometry yields the unbreakable mean-versus-median ordering rule tested on Exam Question Q16: whichever direction carries the thin stretched tail pulls the center-of-mass mean away from the rank-order median. "
        "When mean exceeds median—such as $3,851 versus $2,964—the distribution is positive or right-skewed; when mean sits below median, it is negative or left-skewed; and when they sit close together, as in NovaPay Infinite at +0.296, the curve is nearly symmetric.\n\n"
        "Because positive skew breaks standard +/- 3 SD rules on raw spending, Module 4 replaces symmetric z-score cutoffs with tier-aware P99 Winsorization at $13,899."
    ),
    13: (
        "Negative vs.",
        "Placing negative skewness, near-symmetry, and positive skewness side by side turns third-moment algebra into clear visual intuition across banking distributions. "
        "Across all three shapes, the directional ordering law holds without exception: the long thin tail pulls the arithmetic mean farther out toward the tail than the median.\n\n"
        "On the left panel sits a negative, or left-skewed, distribution modeling on-time bill payment rates with a skewness of -1.69. "
        "Because healthy accounts pack tightly between 95% and 100% while distressed delinquencies stretch a long tail down toward lower percentages, the arithmetic mean drops to 88.0%, sitting clearly to the left of the 91.9% median.\n\n"
        "In the center panel is real seed=42 data from NovaPay Infinite quarterly spend, posting a near-symmetric skewness of +0.296. "
        "Here the dashed mean line at $8,540 and the solid median line at $8,543 sit virtually on top of one another, showing that parametric bell-curve assumptions work cleanly across our affluent Infinite VIP cohort.\n\n"
        "On the right panel sits the full 1,000-account Apex quarterly spend distribution at +2.515 skewness, where the $3,851 mean sits far right of the $2,964 median. "
        "Individual Q1 transaction swipes behave even more asymmetrically at +3.617 skewness, with an $87.73 mean ticket well above the $60.46 median ticket—requiring percentile rules instead of Gaussian z-scores."
    ),
    14: (
        "Kurtosis",
        "Even when analysts track skewness closely, credit capital and fraud teams also measure the fourth standardized moment—kurtosis—to quantify extreme tail weight. "
        "A true Gaussian normal curve carries a raw kurtosis of 3, and Pandas .kurt() reports Fisher excess kurtosis by subtracting 3 so a normal bell curve sits cleanly at zero.\n\n"
        "Fourth-power deviations shatter textbook bell-curve odds in consumer banking. "
        "Under an exact Gaussian distribution, an event sitting more than four standard deviations above the mean happens roughly once in 15,787 cases, or about 0.0063% of the time. "
        "Inside Apex's actual Q1 card telemetry, however, trailing spend carries +2.515 skewness and excess kurtosis above 9—reaching 11.594—placing ten entire accounts, or 1.0% of the portfolio, beyond four standard deviations between $20.4K and $30.3K.\n\n"
        "That is more than 150 times as frequent as normal theory predicts, and individual authorization swipes across 6,000 Q1 transactions totaling $526.4K at an $87.73 mean ticket climb even steeper to +3.617 skewness. "
        "Applying naive Mean +/- 3 SD alert rules to transaction swipes would drown fraud investigators in false positives.\n\n"
        "By contrast, cardholder age at +0.286 skewness and NovaPay Infinite spend at +0.296 behave like thin-tailed normal cohorts, while skewed portfolio spend requires non-parametric percentile fences such as P99 at $13,899 in Module 4."
    ),
    15: (
        "Covariance vs.",
        "Block 4 shifts from single-column shape to bivariate association—contrasting raw covariance against normalized Pearson correlation r and rank-based Spearman rho. "
        "Sample covariance averages the products of centered deviations, turning positive when two variables rise together and negative when one rises while the other falls.\n\n"
        "The fatal flaw of covariance in banking analytics is unit sensitivity. "
        "Because covariance multiplies the raw units of X and Y together, converting annual income from thousands of dollars into pennies scales covariance with spend into massive figures like +2.4e7 without changing real customer behavior by a single cent. "
        "Cross-feature comparison for the Chief Risk Officer is impossible on raw covariance.\n\n"
        "Pearson correlation r eliminates units by dividing covariance by both sample standard deviations, turning r into the average product of paired z-scores. "
        "By the Cauchy-Schwarz inequality, r is mathematically guaranteed to stay inside -1.0 to +1.0, where +1.0 marks a perfect upward line, -1.0 marks a perfect downward line, and 0.0 signals zero linear link—though curved U-shaped patterns can still show r = 0.\n\n"
        "In Apex telemetry, credit_utilization_pct versus GoodBad posts r = -0.559 as our top default predictor powering Module 6 Logistic Regression to 0.8478 ROC-AUC, core prev_quarter_spend versus avg_monthly_spend hits r = +0.999 to trigger Module 5 VIF pruning and Lasso at alpha=11.94, and ten outliers drag Prev/Next r from +0.97 down to +0.77—motivating Spearman rank rho."
    ),
    16: (
        "Cauchy",
        "Certification Question Q17 tests one of the cleanest universal guarantees in statistics and linear algebra: what are the exact minimum and maximum possible values of Pearson's correlation coefficient r? "
        "The answer is always -1 to +1, with zero exceptions regardless of sample size, currency units, or scaling.\n\n"
        "That strict bound flows directly from the Cauchy-Schwarz inequality. "
        "When we center both columns around their means as vectors u and v in 1,000-dimensional space, the absolute value of their inner dot product can never exceed the product of their Euclidean lengths. "
        "Dividing by the product of those lengths proves immediately that Pearson r can only touch +1.0 when both vectors point along the exact same positive line, or -1.0 when they point in exact opposite directions.\n\n"
        "Placing Apex National Bank's key relationships along that -1.0 to +1.0 number line illuminates both sign and strength at once. "
        "Credit utilization versus GoodBad anchors the negative risk side at -0.559, 12-month late payments sit at -0.440, age sits near zero linear independence around +0.036 on our reference spectrum, income versus next quarter spend climbs to +0.89, and core trailing versus monthly spend brushes the +1.0 ceiling at +0.999.\n\n"
        "Two exam traps deserve special attention on Question Q17: a negative sign indicates inverse direction rather than weak magnitude, and Pearson r bounds from -1 to +1 must never be confused with regression R-squared bounds from 0 to +1 or probability bounds from 0 to 1."
    ),
    17: (
        "CRO Risk Signal",
        "Putting our top negative correlation at r = -0.559 right next to our top positive correlation at r = +0.999 reveals a critical modeling distinction that separates seasoned credit scientists from beginners. "
        "Strong correlation is gold between an input feature X and a target outcome Y, yet dangerous redundancy between two input features X1 and X2.\n\n"
        "On the risk side, credit_utilization_pct correlates with binary GoodBad standing at r = -0.5590. "
        "Because healthy Good accounts—692 cardholders coded as 1—average roughly 24.6% utilization while Bad defaults—308 cardholders coded as 0—surge to roughly 59.8%, rising utilization pushes account standing strongly downward toward default. "
        "That negative r = -0.559 signal becomes the workhorse driver taking Module 6 Logistic Regression to 0.8478 ROC-AUC.\n\n"
        "On the forecasting side, correlation between two predictors—prev_quarter_spend and avg_monthly_spend—hits r = +0.9990 across the 990 core accounts simply because monthly spend is roughly quarterly spend divided by three. "
        "Leaving both nearly identical columns inside standard Ordinary Least Squares produces near-singular matrix inversions.\n\n"
        "That exact r = +0.999 pair triggers a severe Variance Inflation Factor of 15.19 in Module 5, inflating coefficient standard errors by 3.90 times and destabilizing linear slopes until Clean OLS removes the redundant twin or L1 Lasso shrinks noise cleanly."
    ),
    18: (
        "Pearson (r) vs.",
        "Plotting prev_quarter_spend against next_quarter_spend alongside both correlation metrics demonstrates how easily ten extreme accounts can hijack Pearson r while leaving Spearman rank correlation steady. "
        "Across the 990 core cardholders spending below $18,000, trailing spend and next quarter spend hug a remarkably tight upward diagonal at Pearson r = +0.97, making lagged spend a powerhouse revenue predictor for Finance.\n\n"
        "Once those ten red-X anomalies between $20,386 and $30,335 enter the calculation, their Q2 spending naturally regresses downward toward normal $4K to $14K levels. "
        "Because Pearson r multiplies standardized z-scores directly, those ten far-right points inject massive leverage that pulls raw Pearson down twenty full points from +0.97 to +0.77—just as they pull income versus trailing spend down from +0.81 core to +0.63 full.\n\n"
        "Spearman rank correlation rho neutralizes that distortion completely. "
        "Before calculating Pearson's formula, Spearman converts every dollar amount into its sorted ordinal rank from 1 to 1,000, so whether APEX-10642 spends $30,335 or $300,000, its rank simply sits at 1,000, keeping full-portfolio Spearman at +0.92.\n\n"
        "Because Spearman rho also captures curved monotonic trends cleanly, pairing scatterplots with Spearman rho prevents analysts from mistakenly dropping strong predictors whose raw Pearson initially appeared noisy."
    ),
    19: (
        "Causation",
        "Even seasoned analysts occasionally walk into a costly strategic trap when presenting correlation tables to Credit Committee: treating historical correlation as causal policy leverage. "
        "In Apex's portfolio data, credit_limit correlates positively with GoodBad repayment standing at r = +0.36, or +0.3625 precisely.\n\n"
        "Imagine an executive misreading r = +0.36 as causal proof and proposing that Apex double every NovaPay Classic customer's credit line from $5,000 to $25,000 to cut defaults by 36%. "
        "In reality, that policy would inflict catastrophic credit losses, because handing larger credit limits to financially stressed borrowers simply gives them five times more runway to draw down right before charging off—turning a $5,000 false-positive loss into a $25,000 exposure-at-default hit.\n\n"
        "The true causal directed graph explains why +0.36 appears in historical tables without any magic default-reducing power from bigger credit limits. "
        "Hidden confounder annual_income_k—alongside credit seasoning—drives both higher granted credit limits at r = +0.87 and healthier repayment capacity at r = +0.36.\n\n"
        "That establishes a firm analytical boundary across our entire program: predictive correlations power static risk scoring across Modules 5 and 6, while actual credit-line interventions require confounder stratification or Module 7's 10% randomized Champion-Challenger A/B tests."
    ),
    20: (
        "Tier Means",
        "Cells 2 through 4 of Notebook 03 translate every descriptive formula into clean, vectorized Pandas commands that match our portfolio tables down to the exact cent. "
        "Using .agg(['mean', 'median']) prints the full $3,850.91 mean versus $2,963.57 median in one expression, and grouping by card_tier with .agg(['count', 'mean', 'median', 'skew']) produces the complete four-tier table across Classic 278, Platinum 332, Signature 230, and Infinite 160 accounts.\n\n"
        "In Cell 3's outlier stress test, boolean filtering for prev_quarter_spend below $18,000 isolates the exact 990 clean core accounts, proving that all ten red boxplot outliers sit strictly above $18,000 between $20,386 and $30,335. "
        "Calling NumPy and Pandas shorthand .ptp() for peak-to-peak range returns $30,255.30 across the full sample versus $13,753.57 across the clean core, confirming the exact +120.0% range explosion.\n\n"
        "Meanwhile, s.std() applies sample ddof=1 by default to print $3,545.12, and subtracting s.quantile(0.25) from s.quantile(0.75) outputs an exact interquartile range of $2,315.75 full versus $2,238.22 core—only +3.5% movement.\n\n"
        "Dividing s.std(ddof=1) by s.mean() times 100 prints the full CV% vector across all six continuous columns, while calling s.quantile(0.50) reproduces the $2,963.57 median identically as a clean reconciliation test."
    ),
    21: (
        "Computing Skewness",
        "Cells 5 through 7 of Notebook 03 cover SciPy skewness, correlation calculations, and the visual configuration rules that keep Seaborn heatmaps mathematically honest. "
        "Pandas df['col'].skew() applies the unbiased adjusted Fisher-Pearson formula matching scipy.stats.skew(bias=False), outputting exact values of +2.515 on quarterly spend and +3.617 on Q1 transaction amounts.\n\n"
        "One subtle missing-data difference between Pandas and SciPy prevents silent runtime surprises in production notebooks. "
        "Calling df.corr(numeric_only=True) automatically performs pairwise deletion so the nine missing rows in credit_utilization_pct drop cleanly per pair, whereas scipy.stats.pearsonr(x, y) returns nan for both correlation and p-value unless .dropna() clears those nine incomplete records first. "
        "Once filtered cleanly, pearsonr outputs +0.97 on core Prev/Next spend, +0.999 on core Prev/AvgMo spend, and -0.559 on utilization versus GoodBad.\n\n"
        "When rendering our 8-by-8 correlation heatmap via sns.heatmap, three settings are mandatory: a diverging palette like RdBu_r or coolwarm, annot=True with fmt='.2f' for crisp cell labels, and explicit symmetric bounds vmin=-1, vmax=1, and center=0.\n\n"
        "Leaving out vmin=-1 and vmax=1 allows Matplotlib to stretch the darkest color onto -0.56 instead of -1.0, visually misleading executives into thinking a moderate inverse relationship hit absolute perfection."
    ),
    22: (
        "Three Audited Hazards",
        "Right here sits the central structural spine connecting all seven modules of our enterprise analytics curriculum. "
        "Nothing inside CRISP-DM Phase 3 in Module 4 or Phase 4 in Modules 5 through 7 is isolated textbook theory—every single pipeline transformation directly cures a quantitative defect proven right here in Module 3.\n\n"
        "Hazard 1 captures extreme outliers and positive skew: ten anomalies between $20.4K and $30.3K, led by APEX-10642 at $30,335, drive +2.515 skewness, pull the mean $887 past the median, and inflate range +120.0%. "
        "Because naive global IQR at $7,763 harms healthy NovaPay Infinite accounts, Module 4 deploys Tier-Aware P99 Winsorization at $13,899 alongside a binary spend_outlier_flag.\n\n"
        "Hazard 2 captures bureau missingness: bureau_snapshot_df contains nine missing NaN cells—0.9% of the table—inside our top default driver, credit_utilization_pct at r = -0.559. "
        "That directly mandates zero-leakage Median Imputation at 26.83%, fit strictly on X_train so no phantom zero-debt distortion enters the risk model.\n\n"
        "Hazard 3 captures +0.9990 core multicollinearity between prev_quarter_spend and avg_monthly_spend, previewing Module 5's VIF = 15.19 instability and motivating Clean OLS pruning plus L1 Lasso regularization at alpha=11.94 and $447 RMSE."
    ),
    23: (
        "Quantitative Verification",
        "These four concise laboratory drills from Notebook 03 put our Module 3 statistics directly into live Python practice against the seed=42 portfolio arrays. "
        "Rather than taking summary figures on faith, each drill exercises a core calculation that mirrors everyday enterprise model validation work.\n\n"
        "In Drill 1, group prev_quarter_spend by card_tier to calculate the coefficient of variation—sample standard deviation divided by mean times 100—and measure how sharply relative volatility drops from NovaPay Classic up to NovaPay Infinite. "
        "In Drill 2, exclude the ten accounts at or above $18,000 so only the 990 core accounts remain, then quantify the exact percentage drop in range versus interquartile range.\n\n"
        "In Drill 3, run Pandas credit_limit.std(ddof=1) side by side with NumPy np.std(credit_limit, ddof=0) across all 1,000 cardholders to expose the exact dollar difference caused by Bessel's n minus 1 correction. "
        "In Drill 4, rank the top three predictors of next_quarter_spend by absolute Pearson |r| inside the clean core below $18,000.\n\n"
        "Working through all four quick exercises links univariate spread, Python defaults, and bivariate feature screening together—setting up immediate reconciliation against the canonical solutions ahead and previewing why Module 5 OLS reaches roughly 94% variance explained."
    ),
    24: (
        "Audit Drill",
        "Here are the exact reconciled seed=42 solutions from our Notebook 03 Cell 7 laboratory drills, locking in numerical precision across every metric. "
        "In Drill 1, dividing each tier's sample standard deviation by its mean reveals a dramatic ten-fold volatility gap: NovaPay Infinite runs at an ultra-consistent 15.4% CV—$1,316 divided by $8,540—whereas NovaPay Classic churns at 152.6% CV, or $2,387 divided by $1,564.\n\n"
        "In Drill 2, isolating the 990 clean accounts below $18,000 shows why robust spread metrics protect executive reporting. "
        "Restoring those ten extreme outliers explodes range by +120.0% from $13,754 all the way to $30,255, while interquartile range shifts by a calm +3.5% from $2,238 to $2,316.\n\n"
        "In Drill 3, credit_limit prints a sample standard deviation of $8,882.67 under Pandas ddof=1 versus a population value of $8,878.23 under NumPy ddof=0—an exact $4.44 Bessel offset on 1,000 accounts. "
        "In Drill 4, ranking clean core linear correlations against next_quarter_spend places prev_quarter_spend first at +0.97, credit_limit second at +0.92, and annual_income_k third at +0.89.\n\n"
        "Seeing those +0.97, +0.92, and +0.89 linear ties side by side makes it immediately transparent why Module 5 Clean Multiple OLS achieves R-squared = 0.9380 straight out of the gate."
    ),
    25: (
        "Statistical Charter",
        "Friction between Finance, Marketing, Risk, and Model Validation almost always stems from choosing the wrong descriptive statistic for a given executive mandate. "
        "This Stakeholder Statistical Charter matches each metric strictly to the business question it answers across Apex National Bank.\n\n"
        "When the CFO asks for total Q1 portfolio spend and reserve accruals across all 1,000 cards, only N times Mean—1,000 times $3,850.91, totaling $3,850,911.53 and $71,241.86 in interchange—reconciles the general ledger. "
        "Substituting N times Median at $2.96M would silently erase $887K of actual spent volume from bank financials.\n\n"
        "Conversely, when the CMO asks what a typical NovaPay Classic cardholder spends so cashback promotions motivate real behavior, only the $656 median and $2,090 IQR reflect middle-mass spending accurately without the outlier-inflated $1,564 Classic mean. "
        "When the CRO evaluates default risk, quoting the 35.48% global utilization mean hides the empty valley between 20% healthy payers and 78% distressed revolvers, so risk teams pair Pearson r = -0.559 with bimodal target distributions.\n\n"
        "Finally, Model Validation audits +2.515 skewness, Spearman rho, and the nine missing bureau records before training, preventing OLS from ever running blind on +120% range-distorted raw tables."
    ),
    26: (
        "Pitfalls",
        "Even clean Python scripts that execute with zero runtime errors can still deliver flawed executive conclusions if they fall into these five classic descriptive statistics pitfalls. "
        "Pitfall 1 is mixing ddof=0 and ddof=1: calling bare np.std() on a 12-month time series divides by 12 instead of 11, silently understating volatility by 4.26% compared to Pandas and Excel.\n\n"
        "Pitfall 2 is relying on raw Pearson r alone on skewed or curved data. "
        "As our portfolio proved, just ten outliers drag Prev/Next spend correlation from +0.97 down to +0.77, and U-shaped curves yield r near zero, so scatterplots and Spearman rho must always accompany Pearson r.\n\n"
        "Pitfall 3 is mistaking credit_limit's r = +0.36 correlation with GoodBad for a causal lever, ignoring income confounding at r = +0.87 that turns naive limit increases into severe charge-off losses. "
        "Control for income or validate changes through 10% randomized A/B experiments before rolling out policy shifts.\n\n"
        "Pitfall 4 is the bimodal mean fallacy—treating the 35.48% utilization average as typical when Good payers cluster near 20% and Bad defaulters cluster near 78%—which disappears once features are split by GoodBad status. "
        "Pitfall 5 is publishing unbounded raw covariance figures like +2.4e7 instead of normalized Pearson r strictly inside -1.0 to +1.0 before presenting to Credit Committee."
    ),
    27: (
        "Q15",
        "Certification Question Q15—matching Textbook Item Q3.1—tests outlier sensitivity across dispersion metrics cleanly: which measure of statistical spread is most heavily influenced by extreme outliers in a dataset? "
        "The exact answer is Range, defined as maximum minus minimum, with standard deviation and variance ranking second because squaring deviations amplifies extreme tail distances.\n\n"
        "Our reconciled seed=42 portfolio math provides clear quantitative proof on prev_quarter_spend. "
        "Without the ten anomalies above $18,000, the clean 990-account core has a Range of $13,754, a standard deviation of $2,879, and an IQR of $2,238. "
        "When those ten accounts between $20,386 and $30,335 are included across all 1,000 cardholders, Range explodes by +120.0% to $30,255 and standard deviation climbs +23.1% to $3,545.\n\n"
        "Meanwhile, rank-based order statistics barely move: IQR nudges up just +3.5% to $2,316, and the median moves only +0.7% from $2,943 to $2,964. "
        "Mathematically, Range relies 100% on just the single largest and single smallest accounts, giving it a zero percent breakdown point against tail spikes.\n\n"
        "Whenever a certification multiple-choice prompt asks which dispersion measure shifts most sharply under extreme outliers—whether paired against Mean, Median, Mode, or IQR—Range is the immediate, unambiguous choice."
    ),
    28: (
        "Q16",
        "Certification Question Q16—paired with Textbook Item Q3.2—asks you to diagnose distribution shape from center metrics alone: if the mean of a credit card spend dataset is significantly greater than the median, what is the distribution's skewness? "
        "The exact canonical answer is positive, or right-skewed, meaning skewness is strictly greater than zero and a long thin tail stretches rightward toward higher dollar values.\n\n"
        "A physical balance-beam picture makes that ordering impossible to mix up. "
        "Because the median only marks the 50% rank split while the arithmetic mean acts as the exact center of gravity balancing every dollar distance, even a small cluster of high-value right-tail accounts pulls the mean rightward past the median.\n\n"
        "Our seed=42 Apex portfolio demonstrates every case quantitatively. "
        "Across all 1,000 accounts, quarterly spend has a $3,850.91 mean well above its $2,963.57 median, confirming +2.515 positive skewness. "
        "Inside NovaPay Classic, the $1,563.82 mean towers over the $655.56 median with +8.482 skewness, whereas NovaPay Infinite's $8,539.91 mean and $8,542.94 median sit virtually equal at +0.296 near-symmetric skewness.\n\n"
        "The mirror rules complete the picture for Question Q16: when mean falls below median, the curve is negative or left-skewed, and when mean approximately equals median, the distribution is symmetric."
    ),
    29: (
        "Q17",
        "Certification Question Q17—aligned with Textbook Item Q3.3—locks down the exact valid range of Pearson's correlation coefficient r: what are the theoretical minimum and maximum bounds of r? "
        "By the Cauchy-Schwarz theorem, Pearson r is permanently bounded between -1 and +1, never exceeding +1.0 and never dropping below -1.0.\n\n"
        "Those boundary values carry clear geometric meaning across Apex National Bank telemetry. "
        "An r of -1.0 represents a perfect downward straight line, r = 0.0 indicates zero linear trend—seen near zero at +0.036 for the age anchor on our spectrum, though nonlinear curves can still show r = 0—and +1.0 marks a perfect upward straight line.\n\n"
        "Between those two walls sit all of our portfolio signals: credit utilization versus GoodBad sits on the left at -0.5590, core trailing versus next quarter spend reaches +0.97, and collinear trailing versus monthly spend brushes the upper +1.0 ceiling at +0.999.\n\n"
        "Two classic certification traps often catch analysts off guard on Question Q17. "
        "First, a negative sign signals inverse direction rather than weak strength, so -0.559 represents a stronger linear link than +0.440. "
        "Second, Pearson r bounds from -1 to +1 must never be confused with regression R-squared bounds from 0 to +1 in Module 5—where simple R-squared equals r-squared—or probability bounds from 0 to 1 in Module 6."
    ),
    30: (
        "Q3.1",
        "Bringing together all five Phase 3 Textbook Mastery Questions—Q3.1 through Q3.5—ties our foundational theory directly to reconciled seed=42 portfolio evidence and Module 4 preparation. "
        "The first three questions map straight onto our three Module 3 certification items.\n\n"
        "Question Q3.1 confirms that Range is the spread metric most distorted by outliers, surging +120.0% from $13,754 to $30,255 compared with a +23.1% standard deviation increase and just a +3.5% IQR shift. "
        "Question Q3.2 confirms that quarterly spend with a $3,850.91 mean exceeding a $2,963.57 median is positively right-skewed at +2.515 due to those ten high-spend anomalies.\n\n"
        "Question Q3.3 anchors Pearson correlation bounds at -1.0 to +1.0, illustrated by credit_utilization_pct versus GoodBad at -0.559. "
        "Question Q3.4 deepens practical judgment by explaining why a raw Credit Limit standard deviation of $8,883 cannot sit directly beside a Utilization standard deviation of 27.5% until converted into unitless CV%, giving 68.2% versus 77.4%.\n\n"
        "Finally, Question Q3.5 translates our statistical discoveries straight into Module 4 data engineering: pruning or regularizing the r = +0.999 collinear spend twin ahead of Module 5's VIF = 15.19 audit and applying train-only Median Imputation at 26.83% to repair the nine missing bureau utilization values."
    ),
    31: (
        "Decision Tree",
        "Turning formulas and exam concepts into daily practice, this four-step Statistical Decision Tree gives us a repeatable workflow for any new banking dataset. "
        "Step 1 always starts by plotting histograms and boxplots first—never trusting summary numbers blind before spotting multimodality and isolated outlier points.\n\n"
        "Step 2 evaluates symmetry using absolute skewness below 0.5. "
        "When symmetry holds, parametric mean plus or minus standard deviation describes the cohort cleanly; when skewness exceeds 0.5, median and IQR lead alongside scale-free CV% on positive ratio variables. "
        "Step 3 plots X against Y to select Pearson r for clean linear trends or Spearman rho whenever outliers or monotonic curves appear, and Step 4 logs Winsorization, imputation, and VIF flags.\n\n"
        "Applying that tree across Apex's two extreme tiers shows why one playbook never fits both. "
        "For skewed NovaPay Classic at +8.48 skewness and 152.6% CV, typical customer benchmarks use the $656 median and $2,090 IQR while reserving the $1,564 mean strictly for CFO revenue totals and capping $21K–$30K spikes via Module 4 P99 Winsorization at $13,899.\n\n"
        "For symmetric NovaPay Infinite at +0.30 skewness and 15.4% CV, Mean $8,540 plus or minus $1,316 aligns cleanly with the $8,543 median—and global IQR cutoffs at $7,763 must never touch healthy Infinite VIPs."
    ),
    32: (
        "Gaussian",
        "Textbook 68-95-99.7% empirical bell-curve rules work gracefully on some banking cohorts and collapse absurdly on others, and this side-by-side comparison gives us a one-second diagnostic shortcut. "
        "On near-symmetric NovaPay Infinite with +0.30 skewness, Mean $8,540 plus or minus one standard deviation of $1,316 gives $7,224 to $9,856—covering roughly 68% of VIPs—and two standard deviations span $5,908 to $11,172, tracking actual Infinite empirical quartiles closely.\n\n"
        "Now apply that exact same Gaussian arithmetic to skewed NovaPay Classic, where mean spend is $1,564, standard deviation is $2,387, and skewness reaches +8.48. "
        "Subtracting one standard deviation from the mean yields $1,564 minus $2,387, which equals minus $823. "
        "Claiming normal NovaPay Classic spend spans from minus $823 to $3,951 makes zero physical sense because quarterly card spend cannot fall below zero.\n\n"
        "When symmetry collapses, Chebyshev's inequality provides a distribution-free safety net, guaranteeing at least 1 minus 1 over k-squared—75% within two standard deviations—for any finite-variance distribution, though empirical [Q1, Median, Q3] percentiles deliver far tighter banking bounds.\n\n"
        "That delivers an instant red flag for any quantitative audit: whenever standard deviation exceeds the mean—pushing CV% above 100%, as in Classic's 152.6%—on a non-negative dollar metric, the distribution cannot be symmetric Gaussian."
    ),
    33: (
        "Cheat Sheet",
        "Here is our complete Module 3 formula and Pandas one-liner cheat sheet, pinning every mathematical definition and reconciled seed=42 portfolio anchor onto one quick-reference card. "
        "For central tendency on prev_quarter_spend, arithmetic mean equals the sum divided by n via s.mean() at $3,850.91, and order-statistic median P50 via s.median() locks cleanly at $2,963.57.\n\n"
        "For dispersion, sample standard deviation takes the square root of squared deviations divided by n minus 1 via s.std(ddof=1) at $3,545.12, serving as a steady safeguard that NumPy np.std() requires explicit ddof=1 to match Pandas and Excel. "
        "Resistant IQR subtracts s.quantile(0.25) from s.quantile(0.75) to yield $2,315.75—moving only +3.5% under outliers—while fragile range via s.max() minus s.min() or s.ptp() jumps to $30,255.30 after its +120.0% spike.\n\n"
        "Scale-free coefficient of variation divides s.std(ddof=1) by s.mean() times 100, printing 92.1% portfolio-wide alongside 15.4% for NovaPay Infinite and 152.6% for NovaPay Classic. "
        "Higher-moment sample skewness via s.skew() reads +2.515, confirming positive right-skew where mean sits well above median.\n\n"
        "Finally, df.corr(numeric_only=True) measures normalized Pearson correlation strictly inside -1 to +1, capturing credit utilization versus GoodBad at -0.559 and core spend collinearity at +0.999 right beside the 03_Descriptive_Stats_Portfolio notebook during team workshops."
    ),
    34: (
        "Dictates Module 4",
        "Every single statistical discovery from Module 3 converts directly into a concrete engineering ticket inside Module 4, marking the formal transition from CRISP-DM Phase 2 Data Understanding into Phase 3 Data Preparation. "
        "Nothing gets repaired blindly; every pipeline transformation cures an audited quantitative finding from our seed=42 portfolio.\n\n"
        "First, uncovering nine missing values—0.9%—inside bureau_snapshot_df triggers zero-leakage Median Imputation at 26.83% inside Module 4, preserving all 1,000 customer IDs for Logistic Regression and K-Means without silently dropping accounts down to 991. "
        "Second, documenting ten outliers driving +2.515 skewness and +120% range distortion motivates Tier-Aware P99 Winsorization at $13,899 plus spend_outlier_flag, protecting OLS and Lasso down to $447 RMSE and stabilizing K-Means clusters.\n\n"
        "Third, finding that credit_utilization_pct is our strongest default driver at r = -0.559 inspires engineered banking ratios—utilization_income_stress reaching r = -0.587 and -0.547 alongside spend_to_limit—lifting Module 6 Logistic Regression to 0.8478 ROC-AUC.\n\n"
        "Fourth, catching +0.999 core collinearity between prev_quarter_spend and avg_monthly_spend prompts our VIF = 15.19 audit in Module 5, comparing Clean Multiple OLS at R-squared = 0.9380 against L1 LassoCV at alpha=11.94, which achieves our program-best R-squared = 0.9811 and 10.76% MAPE."
    ),
    35: (
        "Bridge to Module 4",
        "As we close out Hour 6, all of CRISP-DM Phases 1 and 2 are complete, and our exact engineering roadmap for Module 4 inside 04_Diagnostic_EDA_FeatureEng.ipynb is ready to launch. "
        "Each of the four preview metrics waiting ahead builds directly on the statistical proofs we established in Module 3.\n\n"
        "First, we cure the nine missing bureau utilization values using train-only Median Imputation at exactly 26.83% and 27.39% SD, proving why naive zero-filling falsely turns stressed borrowers into phantom debt-free accounts. "
        "Second, we contrast textbook Global IQR at $7,763—which mistakenly clips healthy NovaPay Infinite VIPs—against Tier-Aware P99 Winsorization at $13,899 paired with spend_outlier_flag.\n\n"
        "Third, Module 4 reveals one of the program's biggest surprises inside CreditHistory using Contingency Chi-Square of 38.53 and Cramer's V of 0.196: bureau code A34 achieves 81.0% healthy standing compared with just 44.1% for A30! "
        "Because these bureau strings do not follow simple monotonic risk order, ordinal 0-to-4 numbering breaks linear assumptions and mandates OneHotEncoder with drop='first' for Exam Question Q18.\n\n"
        "Fourth, two or more late payments multiply defaults 4.17 times from 19.1% to 79.6%, while ColumnTransformer enforces strict zero-leakage train fitting ahead of Exam Questions Q19 and Q20."
    ),
    36: (
        "Statistical Clinics",
        "Welcome to the fifteen-part Buffer and Deep-Dive Reserve for Module 3, built for quantitative teams ready to explore mathematical derivations, executive budgeting debates, and extra fluency drills ahead of Module 4. "
        "These three modular reserve tracks deepen both theoretical rigor and Python production craft whenever teams wrap up early.\n\n"
        "Track A covers pure mathematical foundations and Python precision: proving why sample variance squares deviations for smooth calculus derivatives and variance additivity, introducing Median Absolute Deviation robust z-scores, quantifying the exact -4.26% small-sample Excel versus NumPy ddof mismatch, compressing +2.515 and +3.617 skew via np.log1p(), and separating Pearson, Spearman, and Kendall tau-b.\n\n"
        "Track B tackles executive judgment and visual honesty: mediating the CFO Mean versus CMO Median boardroom debate, demonstrating Anscombe's Quartet geometric pitfalls, stratifying conditional Good versus Bad risk signals alongside Simpson's Paradox, and mapping the decile quantile ladder straight to P99 = $13,899.\n\n"
        "Track C connects r = +0.999 algebraically to VIF = 15.19, establishes Federal Reserve SR 11-7 Population Stability Index drift baselines, eliminates Pandas FutureWarnings in grouped tier reports, consolidates a ten-term banking lexicon, and closes with six rapid flashcards."
    ),
    37: (
        "Square Deviations",
        "Analysts frequently ask a great foundational question when learning variance and standard deviation: why square every deviation from the mean and take a square root afterward instead of simply averaging absolute differences? "
        "Three mathematical properties make squaring essential across statistics and machine learning.\n\n"
        "First comes smooth calculus optimization: squared loss is strictly convex and smoothly differentiable everywhere with no sharp corner at zero. "
        "Setting its derivative to zero solves cleanly in one step to produce the arithmetic mean and the closed-form Ordinary Least Squares equations used in Module 5. "
        "Second is variance additivity: for independent risk shocks A and B, variances add linearly so Var(A + B) equals Var(A) plus Var(B)—a cornerstone of ANOVA and portfolio risk that fails for absolute deviations.\n\n"
        "Third is exponential tail sensitivity: a $26K residual error contributes 676 million squared versus only $26K linearly, explaining why sample standard deviation climbed +23.1% under our ten outliers. "
        "When fraud detection needs total immunity to tail spikes, we switch to Median Absolute Deviation—taking the median of absolute gaps from the median—and calculate a Robust Z-score equal to 0.6745 times value minus median divided by MAD.\n\n"
        "Just like IQR and standard deviation, MAD preserves clean dollar units and foreshadows Module 5's contrast between quadratic RMSE at $447 and linear MAE at $358."
    ),
    38: (
        "Volatility Trap",
        "Earlier we saw that Bessel's ddof=1 versus ddof=0 difference appeared tiny across 1,000 cardholders—just $3,545.12 versus $3,543.35, a $1.77 gap. "
        "Here is concrete proof from our actual 2025 monthly_portfolio_df slice showing exactly when omitting ddof=1 creates a material financial reporting error.\n\n"
        "When we slice the first twelve months of 2025 total_portfolio_spend—where sample size n equals 12—Pandas m25.std() divides squared deviations by n minus 1, or 11 degrees of freedom, returning $132,377.79 and matching Excel's =STDEV.S() identically. "
        "By contrast, default NumPy np.std(m25) divides by 12 and returns $126,742.20, understating monthly revenue volatility by exactly -4.26%, or $5,636 per month in missing risk sensitivity.\n\n"
        "Adding ddof=1 explicitly inside NumPy snaps the figure right back to $132,377.79. "
        "Understanding why Scikit-Learn's StandardScaler gets a pass is equally useful for production pipelines: StandardScaler uses ddof=0 under the hood, scaling training and test columns by the exact same constant ratio without altering model rankings or relative Euclidean distances.\n\n"
        "In Treasury reports, risk committee decks, and statistical t-tests, however, missing ddof=1 is almost always the exact culprit whenever Python disagrees with Excel's STDEV.S function—making explicit ddof=1 a strict engineering lint rule."
    ),
    39: (
        "Log Transformation",
        "Facing +2.515 spend skewness and +3.617 transaction ticket skewness leads directly to a critical modeling design decision: when should we apply a natural logarithm like np.log1p(x), and when should we keep raw dollars via P99 Winsorization? "
        "Consumer card spending skews right because spending scales multiplicatively across tiers—1.5 times, 3 times, 10 times—while sitting bounded at zero below.\n\n"
        "Taking logarithms converts multiplicative gaps into tidy additive steps, shrinking the distance between $30,335 and $8,540 from a $21.8K gulf down to a modest log difference between 10.32 and 9.05. "
        "Crucially, np.log1p(x)—which calculates log of 1 plus x—must replace bare np.log(x) in banking pipelines. "
        "Think back to our four zero-activity $0 accounts: passing zero into np.log() produces negative infinity and crashes Linear Regression instantly, whereas np.log1p(0) equals exact 0.0 cleanly.\n\n"
        "Our Module 4 pipeline resolves the interpretability tradeoff intentionally. "
        "Regressing on log-dollars requires exponentiating predictions back into dollars via np.expm1(), introducing retransformation bias from Jensen's inequality and obscuring direct dollar slopes from Finance executives.\n\n"
        "Therefore, Apex uses P99 Winsorization at $13,899 for CFO next_quarter_spend forecasts so every slope stays in intuitive dollars, reserving np.log1p() for multi-decade skewed wealth or balance datasets."
    ),
    40: (
        "Three Correlation",
        "Experienced risk modelers choose among three distinct correlation tools—Pearson r, Spearman rank rho, and Kendall's tau-b—depending on whether features are linear, skewed by outliers, or packed with discrete integer ties. "
        "All three measures stay strictly bounded inside -1.0 to +1.0, yet each responds to underlying data geometry differently.\n\n"
        "Pearson r measures standardized linear covariance and works best on clean continuous relationships like Credit Limit at +0.92 versus next quarter spend. "
        "Spearman rho runs Pearson over sorted rank integers from 1 to N, shielding the +0.97 Prev/Next relationship when ten extreme outliers pull raw Pearson down to +0.77, and scoring +1.0 on any smooth nonlinear monotonic curve.\n\n"
        "Discrete ordinal features with massive ties expose where Spearman's average-rank adjustment blurs slightly and Kendall's tau-b shines. "
        "In late_payments_12m, 712 out of 1,000 cardholders sit tied at exactly zero, alongside integer counts at 1 and 2+, and CreditHistory carries ordered bureau grades. "
        "Kendall's tau-b compares concordant versus discordant account pairs directly while normalizing explicitly for tied records in both X and Y.\n\n"
        "Calling pearsonr, spearmanr, and kendalltau together in SciPy gives complete analytical certainty across continuous dollar trends, heavy-tailed outliers, and tied delinquency counts."
    ),
    41: (
        "Boardroom Clash",
        "This executive scenario captures one of the most frequent clashes in corporate data science: Finance insists on publishing the $3,850.91 quarterly spend mean, while Marketing insists on benchmarking the $2,963.57 median. "
        "As Principal Data Scientist, the pivotal insight is that choosing one side creates serious damage because both teams are 100% right inside their own domain.\n\n"
        "Finance's math is airtight for P&L reconciliation: 1,000 cardholders multiplied by the $3,850.91 mean equals $3,850,911.53 in total quarterly spend, generating $71,241.86 in interchange fees at 1.85%. "
        "Replacing mean with the $2,963.57 median drops $887,341 of actual spent volume off the income statement, and inside NovaPay Classic with 278 accounts, using the $656 median loses over $252,000 of real Classic volume.\n\n"
        "Marketing's behavioral math is equally sound for cardholder activation. "
        "Setting cashback quotas off right-skewed means—like $3,851 portfolio-wide or $1,564 inside Classic—chases extreme $30K tail accounts while completely discouraging 50% to 70% of everyday Classic cardholders whose baseline sits at $655.56.\n\n"
        "The permanent cure is our Dual-Statistic Reporting Contract: every executive KPI card pairs Total Pool and Mean ($3.85M and $3,850.91) for Finance alongside Typical Cardholder Median and IQR ($2,963.57 and $2,316) for Marketing, mirroring Module 1."
    ),
    42: (
        "Anscombe",
        "Statistician Francis Anscombe proved in 1973 why visual charting in Module 2 and descriptive statistics in Module 3 must always travel as an inseparable pair. "
        "He constructed four tiny 11-point datasets whose summary statistics match almost identically: Mean X equals 9.0, Mean Y equals 7.50, X standard deviation equals 3.32, Y standard deviation equals 2.03, Pearson r equals +0.818, and every dataset produces the exact same OLS line, Y = 3 + 0.5X.\n\n"
        "The moment those four point clouds hit a scatter plot, four completely incompatible structures appear. "
        "Dataset I is a healthy linear trend where OLS fits naturally; Dataset II is a smooth curved parabola where a straight line misses the arc; Dataset III is a near-exact line hijacked by one vertical outlier; and Dataset IV sits stacked vertically at X = 8 except for one high-leverage point sitting at X = 19.\n\n"
        "Apex National Bank's actual portfolio mirrors Anscombe Dataset III right inside Notebook 03. "
        "Across our 990 clean core accounts, annual_income_k and prev_quarter_spend align tightly at r = +0.81, yet injecting our ten extreme spend anomalies drags raw portfolio Pearson r down to +0.63.\n\n"
        "Summary tables confirm numeric precision, while scatterplots and residual charts confirm structural truth—so any reported correlation or R-squared should always carry its underlying visual beside it."
    ),
    43: (
        "Conditional Signals",
        "Portfolio-wide averages across 1,000 accounts routinely conceal bimodal splits and subgroup reversals, making conditional stratification between Good accounts (692 cardholders coded 1) and Bad defaults (308 accounts coded 0) vital before modeling. "
        "Once split by repayment status, the portfolio separates sharply.\n\n"
        "Good accounts average roughly 24.6% credit utilization with a peak near 20%, whereas Bad defaults surge to roughly 59.8% utilization with a heavy cluster above 75%, driving our top global correlation of r = -0.559. "
        "Tier delinquency patterns reinforce that divide: NovaPay Infinite stands 93.1% Good and Signature 79.6% Good, while Platinum experiences 41.6% Bad and Classic 40.3% Bad.\n\n"
        "Delinquency history flips nonlinearly as well: accounts with zero late payments stand 80.9% Good across 576 healthy accounts, before flipping abruptly to 79.6% Bad—86 out of 108—when two or more late payments occur, a 4.17-fold jump. "
        "Even moderate-income accounts default quickly once utilization crosses 75%.\n\n"
        "That brings up Simpson's Paradox vigilance: globally, avg_monthly_spend correlates positively with Good standing near +0.20 (+0.15 for trailing spend) because high-earning Infinite VIPs spend more and rarely default, yet inside strained lower tiers heavy spend relative to income signals liquidity distress—inspiring Module 4's utilization_income_stress ratio and Module 6 tree splits."
    ),
    44: (
        "Percentiles",
        "Building a non-parametric quantile ladder across prev_quarter_spend using Pandas quantile() gives the exact numerical proof behind Module 4's outlier repair strategy. "
        "Because sample percentiles depend purely on sorted rank order rather than extreme dollar size, values sitting far above a rank cutoff never distort lower quantiles.\n\n"
        "Moving up the seed=42 quantile ladder across 1,000 cardholders, P10 ($388) and P25 ($1,974—or ~$450 to $650 inside Classic's low tail) pinpoint dormant and low-velocity accounts suited for reactivation offers, while P50 locks squarely on our $2,963.57 median and Q3 sits at $4,289.86. "
        "Right above Q3 is where textbook Global Tukey IQR upper fence (Q3 + 1.5 times IQR) lands: right at $7,763.\n\n"
        "Since NovaPay Infinite VIPs average $8,540 in normal quarterly spending with a healthy third quartile at $9,371, a global $7,763 fence would wrongly slice into 73.8%—118 out of 160—of Apex's most profitable, lowest-default customers. "
        "Jumping up to the 99th percentile lands P99 at exactly $13,899.10, clearing normal VIP spend cleanly.\n\n"
        "That $13,899 P99 ceiling sits right before the dramatic +$16,436 chasm leaping to our ten extreme outliers between $20,386 and P100 at $30,335.30—since 1% of 1,000 accounts isolates those exact ten spikes cleanly."
    ),
    45: (
        "Destabilizes",
        "Let us unpack the exact matrix algebra linking Module 3's core correlation alert—r = +0.9990 between prev_quarter_spend and avg_monthly_spend—directly to Module 5's Variance Inflation Factor of 15.19. "
        "For any predictor X_j, regressing it on all remaining inputs produces an auxiliary R-squared_j, and VIF equals 1 divided by (1 minus R-squared_j), directly scaling the variance of estimated regression slopes.\n\n"
        "Across our portfolio, R-squared_j reaches 0.9342—driven by that +0.9990 core twin relationship—meaning 1 minus 0.9342 shrinks to 0.0658, and 1 divided by 0.0658 equals an exact VIF of 15.19. "
        "That exceeds both the moderate amber warning at VIF > 5 and the serious regulatory violation threshold at VIF > 10, inflating coefficient standard errors by the square root of 15.19, or 3.90 times.\n\n"
        "That triggers the collinear coefficient paradox: because combinations like +12 times prev_quarter_spend plus 2,147 times avg_monthly_spend produce virtually the exact same predictions as +2,150 times prev_quarter_spend minus zero times avg_monthly_spend, slopes whip unpredictably under tiny sample updates even when overall R-squared stays high.\n\n"
        "Modules 4 and 5 fix this cleanly: dropping redundant avg_monthly_spend yields Clean Multiple OLS at R-squared = 0.9380 with stable weights, while L1 LassoCV at alpha=11.94 shrinks noisy clutter to reach program-best R-squared = 0.9811 and $447 RMSE."
    ),
    46: (
        "Baselines (PSI)",
        "Under Federal Reserve SR 11-7 Model Risk Management guidance, Module 3 descriptive statistics are far more than one-off exploratory metrics—they become the legally auditable training baseline used to catch live model drift after deployment. "
        "Silent upstream data issues, such as a bureau outage spiking missingness from 0.9% up to 12% or macro inflation shifting median utilization from 26.8% up to 44%, never raise Python exceptions while quietly corrupting live credit scores.\n\n"
        "To protect automated decisions, risk engineering archives Module 3 baseline medians like 26.83% utilization, decile bin edges from P10 through P90, +2.515 skewness, and missingness rates as the Expected distribution vector E_i for Module 7's Population Stability Index.\n\n"
        "Every month in production, PSI compares the actual live share A_i inside each of ten decile buckets against the expected training share E_i by summing (A_i minus E_i) times the natural log of A_i divided by E_i. "
        "Under standard bank governance, PSI below 0.10 sits Green for stable populations, 0.10 to 0.25 flashes Amber requiring a deep EDA audit, and PSI above 0.25 turns Red, halting automated credit approvals until recalibration finishes.\n\n"
        "Archiving exact Module 3 baselines—medians, decile bounds, and missingness snapshots—directly powers Module 7 drift monitoring across the complete SR 11-7 lifecycle, turning descriptive exploration into durable production risk control."
    ),
    47: (
        "FutureWarnings",
        "Writing clean grouped summary tables in Pandas often introduces silent sorting bugs or noisy deprecation warnings unless three defensive engineering patterns sit in place. "
        "This production helper snippet prevents all three failures cleanly across card_tier reports while preserving exact ddof=1 precision.\n\n"
        "First, inside custom helper function cv_pct_fn, wrapping (s.std(ddof=1) / s.mean()) * 100.0 inside a conditional guard—returning np.nan if s.mean() equals zero—prevents ZeroDivisionError or infinity values whenever a dormant cohort averages zero spend. "
        "Second, whenever card_tier is stored as a memory-efficient Pandas Categorical dtype, setting Pandas' active-category groupby parameter to True inside groupby('card_tier') eliminates modern FutureWarnings and stops empty unused categories from spawning phantom NaN rows.\n\n"
        "Third, here is the subtle boardroom readability fix on the final line: default Pandas groupby sorts category text alphabetically, scrambling Apex's credit ladder into Classic, Infinite, Platinum, and Signature! "
        "Chaining .loc with an explicit ordered list—NovaPay Classic, NovaPay Platinum, NovaPay Signature, NovaPay Infinite—restores true business hierarchy instantly.\n\n"
        "Finally, grouped sample statistics carry strict mathematical sample-size floors: unbiased sample standard deviation requires at least two accounts per group (n >= 2), and adjusted Fisher-Pearson skewness requires at least three accounts per group (n >= 3)."
    ),
    48: (
        "Lexicon",
        "Aligning Risk Officers, Finance directors, and Data Engineers around exact shared definitions prevents costly miscommunication before entering Module 4 feature engineering. "
        "Starting with centers, the Arithmetic Mean sums every record divided by N—$3,850.91—serving as the sole additive basis for CFO totals ($3.85M), while Median P50 ($2,963.57) marks the exact middle account immune to $30,335 outliers.\n\n"
        "Across dispersion, Range (Max minus Min, $30,255) is the most fragile spread metric, swelling +120.0% from ten spikes as tested in Question Q15, whereas IQR (Q3 minus Q1, $2,315.75) tracks the middle 50% and shifts only +3.5%. "
        "Bessel's Correction divides sample variance and standard deviation ($3,545.12) by n minus 1 via ddof=1 rather than NumPy's default ddof=0, and Coefficient of Variation (SD divided by Mean times 100) yields unitless relative volatility—15.4% for Infinite versus 152.6% for Classic.\n\n"
        "Across shape, Positive or Right Skew (+2.515 spend, +3.617 transactions) pulls Mean above Median (Q16), while Negative or Left Skew pulls Mean below Median on on-time bill payment rates clustering near 95% to 100%.\n\n"
        "Finally, across bivariate associations, Pearson r measures linear strength strictly within -1 to +1 (Q17, utilization = -0.559), while Spearman rank rho protects ordering against $30K fliers and VIF = 15.19 flags redundancy at r = +0.999."
    ),
    49: (
        "Intuition Checks",
        "Before revealing our answer key, let us put our statistical reflexes to a 90-second lightning test across six rapid-fire intuition prompts—with no calculators and no laptops needed. "
        "Flashcard A tests direction ordering for Exam Question Q16: with portfolio spend Mean sitting at $3,851 and Median at $2,964, is the distribution positive right-skewed or negative left-skewed?\n\n"
        "Flashcard B targets dispersion resistance for Exam Question Q15: removing ten extreme accounts drops Range from $30,255 down to $13,754—among Range, Standard Deviation, and IQR, which metric resists outliers best? "
        "Flashcard C challenges correlation bounds for Question Q17: can sample Pearson r ever equal +1.25 or -1.08, and what is the exact valid mathematical interval?\n\n"
        "Flashcard D tests Python default precision: between Pandas df['s'].std() and NumPy np.std(arr), which one automatically divides by N minus 1 (ddof=1) out of the box without extra arguments? "
        "Flashcard E tackles the classic negative-sign misconception: comparing r_1 = -0.559 against r_2 = +0.440, which pair demonstrates stronger linear correlation strength?\n\n"
        "Finally, Flashcard F connects descriptive telemetry straight into regression modeling: why can raw prev_quarter_spend and avg_monthly_spend at r = +0.999 not sit side by side safely inside standard Ordinary Least Squares?"
    ),
    50: (
        "Module 3 Solutions",
        "Here are the reconciled answers for all six lightning flashcards alongside our launch gate into Module 4. "
        "Card A confirms Positive or Right-Skewed for Question Q16, because ten extreme spenders pull the $3,851 Mean $887 above the $2,964 Median with +2.515 skewness. "
        "Card B confirms IQR (Q3 minus Q1) delivers peak outlier resistance for Question Q15, nudging only +3.5% compared with +23.1% for standard deviation and +120.0% for Range.\n\n"
        "Card C locks Pearson r—and Spearman rho—permanently inside -1.0 to +1.0 via the Cauchy-Schwarz inequality for Question Q17, ruling out +1.25 or -1.08 completely. "
        "Card D confirms Pandas .std() uses sample ddof=1 automatically, whereas NumPy requires explicit ddof=1 to match Pandas and Excel STDEV.S.\n\n"
        "Card E confirms r = -0.559 is strictly stronger than +0.440 because absolute magnitude |-0.559| exceeds |+0.440|; the minus sign simply tells us rising utilization pushes GoodBad standing downward. "
        "Card F links r = +0.999 directly to severe multicollinearity at VIF = 15.19, destabilizing OLS regression weights until resolved in Modules 4 and 5.\n\n"
        "With all 50 slides, six seed=42 plots, Textbook Items Q3.1–Q3.5, and Exam Questions Q15–Q17 reconciled cleanly, we now launch 04_Diagnostic_EDA_FeatureEng.ipynb to execute zero-leakage Median Imputation (26.83%), Tier P99 Winsorization ($13,899), and One-Hot Encoding on CreditHistory A34."
    ),
}
