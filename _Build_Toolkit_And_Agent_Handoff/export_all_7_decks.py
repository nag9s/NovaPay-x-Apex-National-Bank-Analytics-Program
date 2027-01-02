#!/usr/bin/env python3
import os, subprocess, time

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
DECKS = {
    1: ("11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8", "01_Mod1_Foundations_And_Economics/Mod1_50Slides"),
    2: ("1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM", "02_Mod2_Python_NumPy_Pandas_Viz/Mod2_50Slides"),
    3: ("1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18", "03_Mod3_Descriptive_Stats_Portfolio/Mod3_50Slides"),
    4: ("1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000", "04_Mod4_Diagnostic_EDA_FeatureEng/Mod4_50Slides"),
    5: ("1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0", "05_Mod5_Spend_Forecasting_Regression/Mod5_50Slides"),
    6: ("10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "06_Mod6_Default_Risk_Classification/Mod6_50Slides"),
    7: ("1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "07_Mod7_Cardholder_Segmentation/Mod7_50Slides"),
}

def run_with_backoff(cmd, label):
    for i, w in enumerate([0, 20, 40, 65, 90]):
        if w:
            print(f"  [backoff {w}s retry {i}] {label}", flush=True)
            time.sleep(w)
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            return r
        msg = (r.stderr or "") + (r.stdout or "")
        if any(k in msg for k in ["403", "429", "Quota", "rateLimit"]):
            continue
        raise RuntimeError(f"Failed ({label}): {msg}")
    raise RuntimeError(f"Exhausted retries: {label}")

for m, (pid, rel_base) in DECKS.items():
    for fmt in ["pptx", "pdf"]:
        out = os.path.join(REPO, f"{rel_base}.{fmt}")
        run_with_backoff(["gslides", "readonly", "export", pid, out, "--format", fmt], f"Export Mod{m}.{fmt}")
        print(f"Exported {rel_base}.{fmt} ({os.path.getsize(out)//1024} KB)", flush=True)
        time.sleep(2.5)

print("ALL 14 PPTX & PDF EXPORTS COMPLETE!")
