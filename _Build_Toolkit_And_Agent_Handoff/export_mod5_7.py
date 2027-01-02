#!/usr/bin/env python3
import os, subprocess, time

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
DECKS = {
    5: ("1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0", "05_Mod5_Spend_Forecasting_Regression/Mod5_50Slides"),
    6: ("10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "06_Mod6_Default_Risk_Classification/Mod6_50Slides"),
    7: ("1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "07_Mod7_Cardholder_Segmentation/Mod7_50Slides"),
}

def run_with_backoff(cmd, label):
    for i, w in enumerate([0, 45, 75, 105]):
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
        time.sleep(32)

print("MOD5-MOD7 EXPORTS COMPLETE!")
