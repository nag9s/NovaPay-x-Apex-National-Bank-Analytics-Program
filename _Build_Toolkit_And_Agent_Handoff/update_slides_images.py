import subprocess, time

W = "/home/antigravity/work"
TASKS = [
    # Mod1
    ("Mod1", "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8", "p12_i7", f"{W}/charts_mod1/m1_chart_tier_dual.png"),
    ("Mod1", "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8", "p13_i7", f"{W}/charts_mod1/m1_chart_tier_share.png"),
    # Mod2
    ("Mod2", "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM", "p3_i7",  f"{W}/charts_mod2/mod2_5lib_stack.png"),
    ("Mod2", "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM", "p17_i7", f"{W}/charts_mod2/mod2_platinum_hotspot.png"),
    ("Mod2", "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM", "p19_i7", f"{W}/charts_mod2/mod2_merge_join_concat.png"),
    ("Mod2", "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM", "p21_i7", f"{W}/charts_mod2/mod2_line_and_scatter.png"),
    ("Mod2", "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM", "p22_i7", f"{W}/charts_mod2/mod2_line_and_scatter.png"),
    # Mod3
    ("Mod3", "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18", "p5_i7",  f"{W}/charts_mod3/mod3_tier_mean_vs_median.png"),
    ("Mod3", "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18", "p13_i7", f"{W}/charts_mod3/mod3_three_shapes_skewness.png"),
    # Mod4
    ("Mod4", "1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000", "p7_i7",  f"{W}/charts_master_fixed/mslide07_img4.png"),
    # Mod5
    ("Mod5", "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0", "p3_i7",  f"{W}/charts_master_fixed/mslide09_img4.png"),
    ("Mod5", "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0", "p6_i7",  f"{W}/charts_mod5/mod5_model_leaderboard.png"),
    ("Mod5", "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0", "p12_i7", f"{W}/charts_mod5/mod5_mape_vs_wape.png"),
    ("Mod5", "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0", "p14_i7", f"{W}/charts_mod5/mod5_vif_and_weights.png"),
    ("Mod5", "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0", "p17_i7", f"{W}/charts_mod5/mod5_l1_vs_l2_geometry.png"),
    ("Mod5", "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0", "p21_i7", f"{W}/charts_mod5/mod5_line_diagnostics.png"),
    # Mod6
    ("Mod6", "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "p3_i7",  f"{W}/charts_master_fixed/mslide11_img4.png"),
    ("Mod6", "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "p7_i7",  f"{W}/charts_mod6/mod6_sigmoid_and_pnl.png"),
    ("Mod6", "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "p9_i7",  f"{W}/charts_mod6/mod6_confusion_matrices.png"),
    ("Mod6", "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "p13_i7", f"{W}/charts_mod6/mod6_gini_and_rf_importance.png"),
    ("Mod6", "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "p14_i7", f"{W}/charts_mod6/mod6_overfitting_shock.png"),
    ("Mod6", "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "p21_i7", f"{W}/charts_mod6/mod6_prior_recalibration.png"),
    # Mod7
    ("Mod7", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "p7_i7",  f"{W}/charts_mod7/mod7_unscaled_explosion_trap.png"),
    ("Mod7", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "p12_i7", f"{W}/charts_master_fixed/mslide13_img4.png"),
    ("Mod7", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "p14_i7", f"{W}/charts_mod7/mod7_elbow_and_silhouette.png"),
    ("Mod7", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "p16_i7", f"{W}/charts_mod7/mod7_pca_and_ward_dendrogram.png"),
    ("Mod7", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "p17_i7", f"{W}/charts_master_fixed/mslide14_img4.png"),
    ("Mod7", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "p18_i7", f"{W}/charts_mod7/mod7_persona_profiles.png"),
    ("Mod7", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "p28_i7", f"{W}/charts_mod7/mod7_psi_and_ab_mlops.png"),
]

for idx, (m, pid, oid, fpath) in enumerate(TASKS, 1):
    for wait in [0, 15, 35, 65]:
        if wait: time.sleep(wait)
        r = subprocess.run(
            ["gslides", "mutate", "replace-image", pid, "--element", oid, "--file", fpath, "--method", "CENTER_INSIDE"],
            capture_output=True, text=True
        )
        if r.returncode == 0:
            print(f"[{idx:02d}/{len(TASKS)}] {m} {oid} OK")
            break
        print(f"[{idx:02d}/{len(TASKS)}] {m} {oid} retry after {wait}s: {r.stderr.strip()[:110]}")
    time.sleep(1.5)
