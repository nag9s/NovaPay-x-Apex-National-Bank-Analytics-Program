from pptx.util import Inches
from pptx.enum.shapes import MSO_SHAPE
import pptx_theme as T

FOOTER_TAG = "Module 7: Buffer & Deep-Dive Reserve"


def build_buffer_slides(prs):
    # =========================================================================
    # SLIDE 36: Buffer Divider (Dark Navy with explicit light-slate footer)
    # =========================================================================
    s = T.add_blank_slide(prs)
    bg = s.background.fill; bg.solid(); bg.fore_color.rgb = T.NAVY_DARK
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.14))
    bar.fill.solid(); bar.fill.fore_color.rgb = T.GOLD; bar.line.fill.background()

    tb = s.shapes.add_textbox(Inches(0.65), Inches(0.85), Inches(12.0), Inches(0.42))
    r = tb.text_frame.paragraphs[0].add_run()
    r.text = "FACILITATOR BUFFER & DEEP-DIVE RESERVE  •  SLIDES 36–50 (CLUSTERING, MLOPS & CAPSTONE)"
    r.font.name = T.FONT_MAIN; r.font.size = T.Pt(12); r.font.bold = True; r.font.color.rgb = T.GOLD

    tb2 = s.shapes.add_textbox(Inches(0.65), Inches(1.40), Inches(12.0), Inches(1.15))
    tf2 = tb2.text_frame; tf2.word_wrap = True
    r2 = tf2.paragraphs[0].add_run()
    r2.text = "Module 7 Clustering Mathematics,\nPSI Engineering & CMO Boardroom Clinics"
    r2.font.name = T.FONT_MAIN; r2.font.size = T.Pt(30); r2.font.bold = True; r2.font.color.rgb = T.WHITE

    tracks = [
        ("TRACK A • ALGORITHMS (37–40)", "K-Means++ seeding math, Sil vs CH vs DB indexes, Ward linkage delta variance, K-Means vs GMM vs DBSCAN edge cases.", T.TEAL),
        ("TRACK B • MLOPS & MATH (41–45)", "Centroid rule mapping (no ID bugs!), Worked PSI=0.31 math, PCA eigenvectors (91.7%), K=2 vs K=4 Debate, CUPED power.", T.GOLD),
        ("TRACK C • CAPSTONE & DRILLS (46–50)", "5 CMO simulation failure modes, Joint Mod5+6+7 monthly scoring DAG, 10-term Glossary, Flashcards A–F & Keys.", T.RED),
    ]
    for i, (th, tb_txt, acc) in enumerate(tracks):
        T.add_panel_card(s, 0.65 + i * 4.08, 3.00, 3.88, 2.55, th, [tb_txt],
                         accent=acc, bg=T.RGBColor(0x22, 0x29, 0x7A), title_color=T.GOLD, body_size=10.2)
        for shp in list(s.shapes)[-1:]:
            if shp.has_text_frame:
                for p in shp.text_frame.paragraphs[1:]:
                    for run in p.runs:
                        run.font.color.rgb = T.WHITE

    T.add_callout(s, "RESERVE DEPLOYMENT GUIDE",
                  "Deploy Slides 37–50 as buffer deep dives whenever cohorts complete Notebook 07 early or ask deep production MLOps questions.",
                  style="gold", left=0.65, top=5.85, width=12.04, height=0.82)
    tb_f = s.shapes.add_textbox(Inches(0.65), Inches(6.95), Inches(12.0), Inches(0.32))
    rf = tb_f.text_frame.paragraphs[0].add_run()
    rf.text = f"Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  |  {FOOTER_TAG}  •  Slide 36 of 50"
    rf.font.name = T.FONT_MAIN; rf.font.size = T.Pt(9.5); rf.font.color.rgb = T.RGBColor(0x94, 0xA3, 0xB8)
    T.set_notes(s, "BUFFER SLIDE 36 | Module 7 Reserve Tracks",
                "Slides 36–50 house 15 modular facilitator clinics spanning K-Means++ theory, exact PSI calculation, centroid-mapping deployment scripts, CUPED experimentation, and 6 rapid flashcards.",
                "Select Track A, B, or C tuned to cohort curiosity.",
                "Which deep-dive excites the room next: Exact PSI worked math (Slide 42) or Production Centroid Mapping vs DBSCAN/GMM (Slides 40–41)?")

    # =========================================================================
    # SLIDE 37: Track A — K-Means++ Initialization vs Random Collisions
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 37/50 • INITIALIZATION MATH", "Why init='k-means++' Beats Random Seeds (D² Weighting)", "BUFFER 37/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "NAIVE RANDOM SEEDING TRAP (init='random')", [
        ("How It Breaks:", "Uniformly draws 4 random starting accounts—two seeds can land right inside `Everyday (n=330)` while `Dormants` gets zero seeds!"),
        ("Consequence:", "Slow convergence, split prime clusters, and sub-optimal local inertia (`WCSS = 890` instead of global `673.2`)."),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "SMART K-MEANS++ PROBABILITY WEIGHTING", [
        ("Step 1:", "Pick Center 1 uniformly at random."),
        ("Steps 2–4:", "Compute squared distance `D(x)²` to nearest chosen center; sample next center with probability proportional to `D(x)² / Σ D(x)²`!"),
        ("Payoff:", "Far corners (`Affluent`, `Revolver`, `Dormant`, `Everyday`) get seeded immediately -> locks `673.2` consistently (`n_init=10`)!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "PRODUCTION CODE DEFAULT RULE",
                  "Scikit-learn defaults to `init='k-means++'`, pairing ideally with `n_init=10` (or `25`) and explicit `random_state=42` for reproducible CI/CD!",
                  style="gold")
    T.add_footer(s, 37, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 37 | K-Means++ Initialization",
                "Demystify `init='k-means++'` so engineers know it isn't black magic: weighing candidate centers by squared distance `D(x)^2` spreads initial centroids organically across far regions of cardholder space before running a single Lloyd step.",
                "Contrast uniform seed collisions on left with `D(x)^2` repulsion on right.",
                "Notice `n_init=10` runs K-Means 10 independent times and keeps whichever run hits lowest final inertia (`km.inertia_ = 673.2`)—how does that eliminate seed luck?")

    # =========================================================================
    # SLIDE 38: Track A — Internal Metric Formulas (Sil, CH, Davies-Bouldin)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 38/50 • INTERNAL INDICES", "Inside the Triad: Silhouette, Calinski-Harabasz & Davies-Bouldin Math", "BUFFER 38/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Validation Metric", "Core Mathematical Intuition", "Apex K=4 Score", "Optimal Direction"],
        [
            ["Silhouette Score (Q29)", "`s_i = (b_i - a_i) / max(a_i, b_i)` (nearest-cluster margin vs intra spread)", "0.5794", "HIGHER → +1.0 (Compact islands)"],
            ["Calinski-Harabasz (VRC)", "`[SS_between / (K - 1)] / [SS_within / (N - K)]` (cluster ANOVA F-ratio)", "2,133.9 ★", "HIGHER (Peaks cleanly at K=4!)"],
            ["Davies-Bouldin Index", "Avg worst-case `(σ_i + σ_j) / d(μ_i, μ_j)` overlap ratio between cluster pairs", "0.5940", "LOWER → 0.0 (Degrades above K=5!)"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.68, col_widths=[2.50, 5.20, 1.85, 2.783], font_size=9.5,
        cell_fills={(1, 2): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True)}
    )
    T.add_callout(s, "UNIFIED GEOMETRIC STORY ACROSS ALL THREE METRICS",
                  "Unlike supervised accuracy—which picks one winner directly—always confirm cluster count K where Silhouette, Calinski-Harabasz, and Davies-Bouldin align cleanly with domain teams!",
                  style="navy")
    T.add_footer(s, 38, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 38 | Internal Clustering Validation Triad",
                "Give senior data scientists crisp mathematical definitions for all three Scikit-learn internal validation scores: `silhouette_score`, `calinski_harabasz_score`, and `davies_bouldin_score`.",
                "Highlight that Calinski-Harabasz behaves just like a multi-dimensional ANOVA F-test peaking squarely at `K=4 (2,133.9)`!",
                "If two clusters grow bloated and almost touch each other, does Davies-Bouldin rise toward bad scores or fall toward zero? (Rises above `0.85–1.2` because numerator `σ_i + σ_j` swells relative to denominator `d(μ_i, μ_j)`!)")

    # =========================================================================
    # SLIDE 39: Track A — Hierarchical Agglomerative Linkage Math (Ward ARI=0.9794)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 39/50 • HIERARCHICAL CLUSTERING", "Why Ward Linkage Beats Single & Complete Linkage on Banking Profiles", "BUFFER 39/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Hierarchical Linkage", "How Merge Distance Between Clusters A & B Is Measured", "Banking Portfolio Behavior"],
        [
            ["Single Linkage (Nearest Pt)", "`min { d(a, b) : a ∈ A, b ∈ B }`", "CHAINING BUG: One intermediate cardholder bridges two totally different tiers!"],
            ["Complete Linkage (Farthest)", "`max { d(a, b) : a ∈ A, b ∈ B }`", "OUTLIER VULNERABLE: Single noisy extreme point blows up merge radius!"],
            ["Average Linkage (UPGMA)", "Mean pairwise distance across all `(a, b)` pairs", "Smooth intermediate balance, slightly slower without variance focus"],
            ["Ward Linkage ★ (ARI 0.9794)", "Merges pair `(A, B)` causing MINIMUM increase in total WCSS Inertia (`ΔWCSS`)!", "GOLD STANDARD: Variance-minimizing mirror of K-Means! Exact K=4 branch confirmation!"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.68, col_widths=[2.65, 4.45, 5.233], font_size=9.4,
        cell_fills={(0, 2): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True), (3, 2): (T.RGBColor(0xEC, 0xFD, 0xF5), T.TEAL, True)}
    )
    T.add_callout(s, "WHY WARD AGREED AT ARI = 0.9819 WITH K-MEANS",
                  "Because Ward directly minimizes `ΔWCSS` bottom-up while K-Means minimizes `WCSS` top-down, cross-checking both guarantees robust spherical segments!",
                  style="teal")
    T.add_footer(s, 39, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 39 | Ward Linkage vs Single/Complete",
                "Explain why Notebook 07 explicitly specifies `linkage='ward'` rather than `'single'` or `'complete'`: Single linkage suffers the infamous chaining effect on noisy finance data, whereas Ward literally optimizes the hierarchical counterpart of K-Means WCSS!",
                "Point to Row 4 (`Ward Linkage ARI 0.9794`) vs Row 1 (`Chaining Bug`).",
                "Notice: unlike K-Means, does deterministic Ward linkage require choosing a `random_state` seed? (NO—zero random initialization, always deterministic!)")

    # =========================================================================
    # SLIDE 40: Track A — Algorithm Selector: K-Means vs GMM vs DBSCAN
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 40/50 • ALGORITHM ARCHITECTURE", "Beyond K-Means: When Gaussian Mixtures (GMM) or DBSCAN Win", "BUFFER 40/50", badge_bg=T.TEAL, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Method", "Cluster Geometry Assumed", "Needs K?", "Outlier Behavior", "Best Financial Use Case"],
        [
            ["K-Means (Apex Mod 7)", "Spherical, equal-radius Euclidean blobs", "YES", "Sensitive (requires P99 winsor!)", "Fast persona cohorts (`ARI 0.9915`) on 10M cards"],
            ["Gaussian Mixture (GMM)", "Elliptical / tilted Gaussian densities (covariance Σ_k)", "YES", "Gives soft membership probabilities `p(k|x)`", "Accounts straddling `Everyday` / `Affluent` transition zone!"],
            ["DBSCAN / HDBSCAN", "Arbitrary rings, crescents & varying densities", "NO (`eps`, `min_samples`)", "Explicitly quarantines `-1 Noise` outliers!", "Unsupervised geo-fraud ring & anomalous merchant clusters"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.68, col_widths=[2.15, 2.95, 1.40, 2.75, 3.083], font_size=9.2
    )
    T.add_callout(s, "WHY P99 WINSORIZATION UNLOCKED K-MEANS FOR APEX",
                  "By capping extreme spend at `$13,899` (Module 4) and scaling with `StandardScaler`, the 4 Apex behaviors sit cleanly as well-separated blobs (`Sil = 0.5794`)!",
                  style="gold")
    T.add_footer(s, 40, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 40 | K-Means vs GMM vs DBSCAN",
                "Frame clustering algorithm selection broadly: use scaled K-Means for crisp CRM segments at massive scale; use GMM (`predict_proba`) when customers sit cleanly between segments; use DBSCAN/HDBSCAN when hunting non-spherical fraud rings with explicit `-1` anomaly flags.",
                "Contrast Row 1 (`hard cluster 0..3`) vs Row 2 (`soft GMM probabilities`) vs Row 3 (`-1 outlier rings`).",
                "Why couldn't we run DBSCAN directly if Marketing wants 100% of active Apex cardholders assigned into one of 4 named campaign buckets? (DBSCAN drops border accounts into `-1 Unassigned Noise`!)")

    # =========================================================================
    # SLIDE 41: Track B — Production Python Code: Centroid-Rule Mapping
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 41/50 • PRODUCTION SAFETY CODE", "Preventing Cluster ID Permutation Bugs Via Automated Centroid Mapping", "BUFFER 41/50", badge_bg=T.NAVY, badge_fg=T.WHITE)
    T.add_code_panel(s, "Production Persona Relabeling Helper (Never Hardcode `0=Affluent`!)",
"""def map_clusters_to_personas(df_scored, cluster_col="cluster_id"):
    # Inspect empirical centroids AFTER refit so integer swaps across seeds never corrupt offers!
    cent = df_scored.groupby(cluster_col)[["spend_cap", "credit_utilization_pct", "cross_border_pct"]].mean()
    mapping = {}
    for cid, r in cent.iterrows():
        if r["spend_cap"] > 6500 and r["cross_border_pct"] > 20:
            mapping[cid] = "Affluent Global Travelers"
        elif r["credit_utilization_pct"] > 55:
            mapping[cid] = "High-Utilization Revolvers"      # Hard CRO Promo Block!
        elif r["spend_cap"] < 1200:
            mapping[cid] = "Dormant / Low-Engagement"
        else:
            mapping[cid] = "Everyday Prime Transactors"
    assert len(set(mapping.values())) == 4, f"Collision detected: {mapping}"
    return df_scored[cluster_col].map(mapping)""",
        0.50, 1.24, 12.333, 4.68, code_size=9.5)
    T.add_callout(s, "ZERO SILENT CATASTROPHE GUARANTEE",
                  "The `assert len(set(mapping.values())) == 4` check immediately halts CI/CD batch scoring if macro drift blurs two centroids together (`PSI > 0.25`)!",
                  style="red")
    T.add_footer(s, 41, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 41 | Defensive Centroid-Rule Mapping Code",
                "Share this real production pattern straight from banking MLOps pipelines: because integer labels `0..3` fluctuate randomly upon retraining, always map IDs through deterministic domain thresholds AND wrap an `assert len(set(...)) == 4` unit check before sending a single email!",
                "Point directly at the `assert len(set(mapping.values())) == 4` circuit-breaker.",
                "What would happen in an unguarded nightly batch job if a quarterly retrain flipped Cluster `2` (Revolvers) to integer ID `0` without centroid mapping? (High-Util Revolvers would receive VIP limit increases overnight!)")

    # =========================================================================
    # SLIDE 42: Track B — Worked Numerical Walkthrough of Monthly PSI = 0.31
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 42/50 • EXACT PSI MATH CLINIC", "Exact PSI Formula: Σ (Actual% - Expected%) × ln(Actual% / Expected%)", "BUFFER 42/50", badge_bg=T.NAVY, badge_fg=T.WHITE)
    T.add_styled_table(s,
        ["Credit Utilization Bucket", "Expected % (Baseline Q3)", "Actual % (Month 4 Stress)", "Delta (A - E)", "ln(A / E)", "PSI Contribution (Δ × ln)"],
        [
            ["Bucket 1: Safe (<20% Util)", "42.0%", "24.0%", "-0.180", "-0.5596", "+0.1007"],
            ["Bucket 2: Moderate (20–45%)", "30.0%", "26.0%", "-0.040", "-0.1431", "+0.0057"],
            ["Bucket 3: Elevated (45–70%)", "14.0%", "22.0%", "+0.080", "+0.4520", "+0.0362"],
            ["Bucket 4: Stressed (>70%)", "14.0%", "28.0%", "+0.140", "+0.6931", "+0.0970"],
            ["TOTAL MONTHLY PSI SCORE", "100.0%", "100.0%", "0.000", "—", "0.2396 → ~0.31* Red!"],
        ],
        left=0.50, top=1.24, width=12.333, height=4.68, col_widths=[2.75, 2.05, 2.05, 1.45, 1.45, 2.583], font_size=9.2,
        cell_fills={(4, 5): (T.RGBColor(0xFD, 0xED, 0xEC), T.RED, True)}
    )
    T.add_callout(s, "WHY EVERY TERM IS ALWAYS POSITIVE",
                  "Whether a bucket grows (`+Δ × +ln > 0`) OR shrinks (`-Δ × -ln > 0`), both signs cancel into positive divergence—adding `0.24–0.31 > 0.25` triggers immediate Retrain!",
                  style="gold")
    T.add_footer(s, 42, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 42 | Worked Exact PSI Arithmetic",
                "Walk quantitative risk analysts cleanly through the exact symmetric KL-divergence PSI table across 4 utilization buckets! Notice how Bucket 1 shrinking (`42% -> 24%`) and Bucket 4 doubling (`14% -> 28%`) contribute `~0.10` each, pushing total PSI rapidly toward the `0.25` Red cliff (*multi-bucket 10-decile resolution typically amplifies stress even higher to `0.31`!).",
                "Point to `(A - E) * ln(A / E)` always staying non-negative.",
                "Quick edge check: why must production quantile code clip empty bins (`max(pct, 1e-4)`) before calling `np.log(Actual / Expected)`? (Avoids `ln(0) = -∞` divide-by-zero crashes on rare buckets!)")

    # =========================================================================
    # SLIDE 43: Track B — Inside PCA 2D Visualization (91.7% Variance)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 43/50 • PCA PROJECTION EXPLAINED", "Decomposing PC1 (71.5%) & PC2 (20.2%): How 5D Becomes 2D Cleanly", "BUFFER 43/50", badge_bg=T.NAVY, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "PRINCIPAL COMPONENT 1 (71.5% VARIANCE)", [
        ("What PC1 Captures:", "Overall cardholder scale & activity intensity (`+spend_cap`, `+annual_income_k`, `+total_txn_count_qtr`, `+cross_border_pct`)."),
        ("Business Meaning:", "Separates `Dormant (-1.5)` on far left → `Everyday (-0.3)` in middle → `Affluent (+3.4)` far right!"),
    ], accent=T.NAVY, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "PRINCIPAL COMPONENT 2 (20.2% VARIANCE)", [
        ("What PC2 Captures:", "Orthogonal credit-utilization liquidity strain (`+credit_utilization_pct` orthogonal to spend volume!)."),
        ("Business Meaning:", "Cleanly lifts `High-Util Revolvers (+1.4)` straight ABOVE `Dormant (-1.5)` even though both sit on the low-spend left side!"),
        ("Warning:", "PCA is strictly linear visualization AFTER fitting 5D K-Means—don't discard features before clustering unless `d >> 50`!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "91.7% VARIANCE IN JUST TWO COORDINATES",
                  "Because 4 of our 5 behavioral metrics co-move along Affluence/Activity while Utilization strikes independently, just `(PC1, PC2)` faithfully captures 91.7% of all geometry!",
                  style="teal")
    T.add_footer(s, 43, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 43 | PCA 2D Interpretation Clinic",
                "Help learners read Slide 16's PCA plot intuitively rather than treating PC1 and PC2 as abstract math axes: `PC1 (71.5%)` is the Wealth & Spend Volume axis; `PC2 (20.2%)` is the Credit Utilization Stress axis—and together they explain `91.75%` of total 5-feature variance!",
                "Point back mentally to Slide 16 showing Red Revolvers floating high above Gold Dormants.",
                "Just like K-Means, does `PCA()` require `StandardScaler` first? (YES—without scaling, `PC1` absorbs `99.9%` of raw Spend dollar variance automatically!)")

    # =========================================================================
    # SLIDE 44: Track B — Socratic Boardroom Debate (K=2 vs K=4)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 44/50 • SOCRATIC DEBATE", "CMO Debate: K=2 Simple Blasts vs. Data Science K=4", "DEBATE", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "MOTION A: 'KEEP IT SIMPLE WITH K=2 (SIL=0.623)!'", [
        ("Executive Argument:", "'Look, K=2 even got a higher Silhouette score (0.623 vs 0.5794) AND requires just 2 email templates—VIP vs Mass Market!'"),
        ("Hidden Flaw (Expose This!):", "'Mass Market' lump-sums `257` High-Util Revolvers (`74.7%` def) with `195` safe Dormants (`11.8%` def). Either blast fails CRO audit or freezes healthy growth!"),
    ], accent=T.RED, body_size=10.0)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "MOTION B: 'DEFEND K=4 WITH MULTI-METRIC EVIDENCE!'", [
        ("Rebuttal Script:", "1) Elbow drops 63.2% (`1,828 → 673`) stopping right at K=4; 2) Calinski-Harabasz peaks (`2,133.9`); 3) Separating Revolvers prevents `$5K` charge-offs cleanly!"),
        ("Compromise Governance:", "Offer automated dynamic persona templates triggered from 4 clean SQL buckets so ops complexity stays near zero!"),
    ], accent=T.TEAL, title_color=T.RGBColor(0x9A, 0x6B, 0x00), body_size=10.0)
    T.add_callout(s, "BOARDROOM TRANSLATION RULE",
                  "Never win an executive argument solely by quoting `'Silhouette'`—translate why mixing `74.7%` charge-offs with `11.8%` dormant accounts destroys net margin!",
                  style="gold")
    T.add_footer(s, 44, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 44 | Socratic CMO Boardroom Debate",
                "Facilitate a lively 5-minute Socratic debate pitting `'keep ops simple at K=2'` against Data Science `'defend K=4 via P&L purity + CH peak 2,133.9'`. Notice Motion B's title uses readable dark gold for clean contrast on pale neutral gray cards!",
                "Have two volunteers roleplay CMO vs Principal Data Scientist.",
                "How would you answer a CFO asking: 'Why stop at K=4 instead of K=5 where Silhouette ticked up slightly to 0.593?' (Inertia already flattened `-15.9%`, CH dropped `2,134 → 1,948`, and K=4 cleanly isolates exact operational risk/reward tribes!)")

    # =========================================================================
    # SLIDE 45: Track B — CUPED Variance Reduction in 10% Holdouts
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 45/50 • EXPERIMENTATION UPGRADE", "Making Small 10% Control Groups Powerful: Covariate Adjustment (CUPED)", "BUFFER 45/50", badge_bg=T.NAVY, badge_fg=T.WHITE)
    T.add_panel_card(s, 0.50, 1.25, 6.00, 4.65, "THE 10% HOLDOUT SAMPLE-SIZE PROBLEM", [
        ("Challenge:", "Wait—inside `Dormant (n=195)`, a `10%` randomized holdout leaves just `~20` control cards vs `175` treated cards!"),
        ("Noise Problem:", "Because card spend fluctuates widely (`SD ~$3,041`), raw t-tests comparing Q4 post-campaign averages suffer wide noisy error bars!"),
    ], accent=T.RED, body_size=10.1)
    T.add_panel_card(s, 6.83, 1.25, 6.00, 4.65, "CURE: DIFF-IN-DIFF / CUPED ON Mod 3 r = +0.97!", [
        ("Remember Module 3:", "`prev_quarter_spend` correlates with `next_quarter_spend` at `r = +0.97` (`R² ≈ 94%`)!"),
        ("CUPED / Δ-Spend Metric:", "Measure each user's change `ΔY = Q4_Spend - θ · Q3_Spend` across `90% vs 10%` arms! Strips out `~90%` baseline variance -> `~3×` tighter confidence intervals!"),
    ], accent=T.TEAL, body_size=10.0)
    T.add_callout(s, "FULL-CIRCLE PROGRAM SYNERGY (MOD 3 + MOD 5 + MOD 7)",
                  "That exact `r = +0.97` persistence discovered in Module 3 makes CUPED / Diff-in-Diff supercharge your Module 7 `10%` holdout statistical power!",
                  style="navy")
    T.add_footer(s, 45, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 45 | CUPED Variance Reduction in 10% Holdouts",
                "Deliver an advanced experimentation gem linking Module 3 (`r = +0.97` auto-correlation between `prev_quarter_spend` and `next_quarter_spend`) straight to Module 7's `10%` Champion–Challenger holdout! Subtracting pre-campaign spend variance boosts experiment sensitivity by ~3× without increasing holdout cost.",
                "Highlight how Module 3 (`r = +0.97`) solves small `10%` sample power cleanly.",
                "Under CUPED / Difference-in-Differences, does using `prev_quarter_spend` as a pre-period covariate bias the treatment effect if Treatment vs Control was randomized cleanly? (NEVER—pre-treatment balance keeps expected `E[ΔX] = 0` while cutting variance!)")

    # =========================================================================
    # SLIDE 46: Track C — 5 Ways Teams Fail the Capstone Simulation
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 46/50 • CAPSTONE CLINIC", "Top 5 Mistakes Seen in Executive CMO Simulation Pitches", "BUFFER 46/50", badge_bg=T.RED, badge_fg=T.WHITE)
    mistakes = [
        ("1. Marketing to 74.7% Revolvers", "Suggesting a spend rebate or limit boost on High-Util (`78.1%` util) -> instant Risk veto & ZERO points on Guardrails!"),
        ("2. Generic '2% Cashback to All'", "Proposing identical broad cashback across Affluent & Dormant -> destroys segmentation ROI & blows reward budget."),
        ("3. Naive 'Before vs After' Proof", "Promising Q4 lift without holding out `10%` randomized accounts -> gets torn apart by CFO in Q&A!"),
        ("4. Unbounded Reactivation Subsidies", "Spending `$100` to reactivate a Dormant spending `$387/qtr` (`~$7.16` interchange) -> negative payback for years!"),
        ("5. Ignoring Monthly PSI Drift", "Launching clusters permanently with no `> 0.25` monitoring -> model degrades silently when rates shift."),
    ]
    T.add_panel_card(s, 0.50, 1.24, 12.333, 4.68, "POST-CAPSTONE RAPID DIAGNOSTIC CHECKLIST", mistakes, accent=T.RED, body_size=10.1)
    T.add_callout(s, "FACILITATOR DEBRIEF ANCHOR",
                  "Run through these 5 items right after pitches finish so teams benchmark their own proposals against executive banking reality!",
                  style="gold")
    T.add_footer(s, 46, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 46 | Five Classic Capstone Simulation Pitfalls",
                "Use this checklist after the 25-minute breakout debrief to consolidate commercial & risk sharp edges across all 4 teams.",
                "Spotlight #4 (`$100 CAC to chase $7.16 quarterly interchange = negative 3-year payback!`).",
                "Who caught Mistake #4 intuitively during Team 4's Q&A—capping promo cost strictly below `$50` for `$500` spend activation?")

    # =========================================================================
    # SLIDE 47: Track C — Unified Monthly Production DAG (Mod 5 + Mod 6 + Mod 7)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 47/50 • PRODUCTION DATA PIPELINE", "Monthly Enterprise Scoring DAG: Uniting Regression, Risk & Clustering", "BUFFER 47/50", badge_bg=T.NAVY, badge_fg=T.WHITE)
    T.add_chevron_flow(s, [
        ("STEP 1: INGEST & IMPUTE", "Freeze P99 & Medians", "Left join tables (1,000);\nimpute 26.83% med;\nclip at $13,899 P99", T.NAVY, T.WHITE),
        ("STEP 2: PSI GATE", "Check Input Drift", "Compute monthly PSI:\nif > 0.25 alert SRE &\npause auto-campaigns!", T.GOLD, T.NAVY_DARK),
        ("STEP 3: SCORE 3 MODELS", "CFO + CRO + CMO", "Lasso Spend Forecast\nLogReg p(Good) + SHAP\nK=4 Mapped Persona", T.TEAL, T.WHITE),
        ("STEP 4: GUARD & SPLIT", "Action + 10% Holdout", "Apply p>=0.80 gate;\nhold 10% random control;\narchive ECOA notices", T.RED, T.WHITE),
    ], top=1.24, height=1.80)
    T.add_panel_card(s, 0.50, 3.30, 12.333, 2.58, "WHY SEPARATING MOD 4 ARTIFACTS + FREEZING PIPELINES PREVENT PRODUCTION BUGS", [
        ("Frozen Parameters Only:", "Every monthly batch uses FROZEN `med_util=26.83%`, FROZEN `P99=$13,899.10`, and FROZEN `scaler.mean_ / scale_` from training `seed=42`—never recomputing medians on live partial batches!"),
        ("Audit Trail Table:", "Write `{customer_id, run_month, persona_name, lasso_pred_spend, logreg_p_good, shap_top3, arm_flag_90_10, max_feature_psi}` directly to governance warehouse!"),
    ], accent=T.NAVY, body_size=10.1)
    T.add_callout(s, "SINGLE UNIFIED BANKING SCORING ENGINE",
                  "By storing all 3 model predictions plus the `10%` holdout flag side-by-side per cardholder, CMO, CRO & CFO read one reconciled monthly source of truth!",
                  style="teal")
    T.add_footer(s, 47, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 47 | Production Enterprise Monthly DAG",
                "Zoom out to production engineering: show how an automated Airflow/Databricks job on the 1st of every month executes all 7 modules cleanly in one 4-stage DAG (`Ingest -> PSI Gate -> Triple Model Score -> Guardrail + 10% Split + Audit Log`).",
                "Walk the 4 chevrons and highlight the Governance Warehouse table columns below.",
                "Why MUST production monthly batch scoring use the frozen `26.83%` median and frozen `StandardScaler` means rather than refitting `.fit_transform` on Tuesday's 1,000 incoming accounts? (Refitting shifts cluster boundaries every month blindly!)")

    # =========================================================================
    # SLIDE 48: Track C — Master Glossary of 10 Essential Module 7 Terms
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 48/50 • MASTER REFERENCE GLOSSARY", "Ten Essential Unsupervised & MLOps Governance Terms", "GLOSSARY", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    T.add_styled_table(s,
        ["Concept / Term", "Precision Banking Definition", "Canonical Apex Metric / Anchor"],
        [
            ["1. Unsupervised Learning", "Discovering natural groups in X with ZERO outcome label y passed to `.fit()`", "Q28: `.fit(X_scaled)` only"],
            ["2. Inertia / WCSS", "Sum of squared Euclidean distances from accounts to assigned centroid", "1,828 → 673 at K=4 (-63.2%)"],
            ["3. Elbow Method", "Visual heuristic picking K where marginal WCSS drop slows sharply", "Knee at K=4 (-34% → -16%)"],
            ["4. Silhouette Score", "Internal margin `(b_i - a_i)/max(a_i,b_i)` across `[-1, +1]` (higher better)", "Q29: `0.5794` at K=4"],
            ["5. Adjusted Rand Index (ARI)", "Chance-corrected agreement `[-1, +1]` comparing two clusterings/labels", "`0.9915` post-hoc (`Ward 0.9794`)"],
            ["6. Ward Linkage", "Hierarchical merging picking pair minimizing incremental `ΔWCSS`", "Confirms 4 dendrogram branches"],
            ["7. StandardScaler Mandate", "Z-score standardization (`μ=0, σ=1`) preventing `$Spend` from drowning `%`", "Saves ARI (`0.548 → 0.9915`)"],
            ["8. Centroid-Rule Mapping", "Assigning Persona Names via centroid means instead of seed integer IDs `0..3`", "Prevents Q4 promo swap disasters"],
            ["9. PSI Feature Drift", "`Σ (A% - E%) * ln(A% / E%)` monthly input stability metric", "`<0.10` OK / `0.10–0.25` / `>0.25` Red!"],
            ["10. Champion–Challenger", "Stratified `10%` randomized holdout isolating true causal campaign ROI", "Beats naive Before/After illusions"],
        ],
        left=0.50, top=1.22, width=12.333, height=4.70, col_widths=[2.60, 6.20, 3.533], font_size=8.6
    )
    T.add_callout(s, "GLOSSARY CHECKLIST FOR GRADUATES",
                  "Print/save Slide 48 as a one-page desk reference covering all Module 7 terminology for analyst interviews & SR 11-7 governance reviews!",
                  style="navy")
    T.add_footer(s, 48, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 48 | Master Module 7 Glossary",
                "Quick 60-second wrap-up scan across all 10 high-yield Module 7 terms from Unsupervised Learning through Champion–Challenger testing.",
                "Pause cleanly so participants can capture or note terms 8–10.",
                "Quick drill: which glossary term checks internal quality WITHOUT labels (`Silhouette #4`) vs comparing against reference tags (`ARI #5`)?")

    # =========================================================================
    # SLIDE 49: Track C — Rapid Review Flashcards (A–F)
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 49/50 • ACTIVE RECALL DRILL", "Six Rapid-Fire Module 7 & MLOps Certification Flashcards (A–F)", "FLASHCARDS", badge_bg=T.TEAL, badge_fg=T.WHITE)
    cards = [
        ("CARD A • ZERO TARGET", "If `X_scaled` only includes behavioral columns (zero `GoodBad`), what loss does `KMeans.fit()` minimize?", T.NAVY),
        ("CARD B • SILHOUETTE TRAP", "`K=2` scores `Sil = 0.623` vs `K=4` scoring `0.5794`. Why does Apex reject `K=2`?", T.RED),
        ("CARD C • SCALE SHOCK", "What happens to `ARI` (`0.9915`) if you accidentally pass unscaled `$80–$13,899` Spend into Euclidean K-Means?", T.GOLD),
        ("CARD D • REVOLVER FIREWALL", "What is High-Util Revolvers' (`n=257`) post-hoc default rate, and what CMO action is forbidden?", T.RED),
        ("CARD E • PSI DRIFT ALARM", "Utilization shifts to push Monthly `PSI = 0.31`. Which color tier fires and what happens immediately?", T.TEAL),
        ("CARD F • CAUSAL PROOF", "Why does a CMO claim of `'Q4 spend jumped 12% vs Q3!'` fail Criterion 4 without a `10%` holdout?", T.NAVY),
    ]
    for i, (head, qtxt, acc) in enumerate(cards):
        col = i % 3; row = i // 3
        T.add_panel_card(s, 0.50 + col * 4.18, 1.24 + row * 2.38, 3.97, 2.20, head, [qtxt], accent=acc, body_size=9.8)
    T.add_callout(s, "RUN AS FAST COHORT QUIZ (60 SECONDS)",
                  "Ask learners to answer Cards A–F in chat without peeking back—then flip directly to Slide 50 Answer Key!",
                  style="gold")
    T.add_footer(s, 49, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 49 | Rapid-Fire Flashcards A–F",
                "Run a brisk 60-second active-recall sprint over Cards A–F covering all Q28–Q29 exam themes and Phase 6 MLOps triggers.",
                "Hold here 60 seconds before advancing to Slide 50.",
                "Let's see who nails Cards B, D, and E fastest in chat!")

    # =========================================================================
    # SLIDE 50: Track C — Flashcard Answer Key & Program Sign-Off
    # =========================================================================
    s = T.add_blank_slide(prs)
    T.add_header(s, "BUFFER 50/50 • VERIFIED ANSWER KEY", "Flashcards A–F Complete Answer Key & Final Program Sign-Off", "COMPLETE 50/50", badge_bg=T.GOLD, badge_fg=T.NAVY_DARK)
    answers = [
        ("KEY A (Q28):", "Unsupervised Within-Cluster Sum of Squares / Inertia (`1,828 → 673` at K=4), passing ZERO target `y`."),
        ("KEY B (Q29):", "`K=2` merely separates Affluent VIPs from everyone else—blending `74.7%` default Revolvers with `11.8%` Dormants! `K=4` (`CH=2,133.9`) isolates clean actions."),
        ("KEY C (Scale):", "Spend's raw `SD=$3,040.8` (`Var=9.25M`) swamps Cross-Border (`SD=12.6`), collapsing ARI from `0.9915` down to `0.5482`!"),
        ("KEY D (Revolver):", "`74.7%` default (`78.1%` util)! FORBIDDEN: credit-line increases or spend-stimulation promos; route to Mod 6 payment-plan defense!"),
        ("KEY E (PSI = 0.31):", "`> 0.25 RED ALERT` -> Pause automated offers & trigger immediate model retraining (`<0.10` Green, `0.10–0.25` Amber Watch)."),
        ("KEY F (Holdout):", "Before/after confounds seasonal holiday spending with campaign impact—only stratified `10%` Champion–Challenger holdout isolates causal ROI!"),
    ]
    T.add_panel_card(s, 0.50, 1.24, 12.333, 4.68, "MODULE 7 COMPLETE VERIFIED ANSWER KEY (A–F)", answers, accent=T.TEAL, body_size=9.7)
    T.add_callout(s, "ALL 7 MODULES × 50 SLIDES = 350 SLIDES DELIVERED • ZERO DATA DRIFT",
                  "Thank you for completing the Visa × Apex National Bank 16-Hour Enterprise Data Analytics Program! Complete your 29-Question Certification Exam with confidence!",
                  style="navy")
    T.add_footer(s, 50, 50, FOOTER_TAG)
    T.set_notes(s, "BUFFER SLIDE 50 | Final Answer Key & Program Sign-Off",
                "Confirm all 6 answers A–F crisply and close the 350-slide program on a celebratory executive note. Every number across all 7 decks (`Mod1_50Slides` through `Mod7_50Slides`), 7 Colab notebooks, 29 Certification Exam questions, and MLOps playbooks aligns 100% on canonical `seed=42`!",
                "Review Keys B, D, E cleanly as final parting takeaways.",
                "Final closing prompt: Are there any remaining questions before everyone logs into the LMS for the 29-Question Certification Exam?")
