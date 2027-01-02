#!/usr/bin/env python3
"""Sync modified .ipynb notebooks back to Drive in-place (preserving file IDs)."""

import subprocess
import time
from pathlib import Path

REPO = Path("/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program")

UPDATES = [
    ("1LA1WyZ7iS1tqN6HtnIqiTtUFgJ6Bai_U", REPO / "01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb"),
    ("1KFoRDmFzUomUwyQhHDFpvHqRTsImDnH9", REPO / "02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb"),
    ("1YTohItb47s--sjaJywbsplCYJHrOztJS", REPO / "03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb"),
    ("1ZJnzo70A9wCynAFghsHT4f_2nDmCqNdW", REPO / "04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb"),
    ("1RQK64UpR_-TVHRHGNRnIdY6oVVIeu1Ul", REPO / "05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb"),
    ("1Eqlzh37-Y08__vaQiHW3v1-qf2hpGpA6", REPO / "06_Default_Risk_Classification/06_Default_Risk_Classification.ipynb"),
    ("1Gecu-GEeez1uV-QBH0HEiF-mVzxyaGvr", REPO / "07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb"),
    ("1wi1A_vBGg5eLXKvaNcDMkwP4NudWg5pt", REPO / "09_Practice_And_Solutions_CrestPay/Practice_Notebooks/01_Practice_CrestPay_Horizon_Blueprint.ipynb"),
    ("1MagZ4gjmdrlxlaIp87EdiiALDumLAwX1", REPO / "09_Practice_And_Solutions_CrestPay/Practice_Notebooks/02_Practice_Python_NumPy_Pandas_Viz.ipynb"),
    ("1FT32k7D12sLPCeNQgs2zDhKpTTiLF-aR", REPO / "09_Practice_And_Solutions_CrestPay/Practice_Notebooks/03_Practice_Descriptive_Stats_Portfolio.ipynb"),
    ("1ykOfnLLhN04gf9yG02ZniBojfW2tQpFY", REPO / "09_Practice_And_Solutions_CrestPay/Practice_Notebooks/04_Practice_Diagnostic_EDA_FeatureEng.ipynb"),
    ("194qskETZUhX-D9ENCnLOsX3teSa91aOD", REPO / "09_Practice_And_Solutions_CrestPay/Practice_Notebooks/05_Practice_GMV_Forecasting_Regression.ipynb"),
    ("1Vr0VlHdti4binFBFznGfHvEd11KZcLY8", REPO / "09_Practice_And_Solutions_CrestPay/Practice_Notebooks/06_Practice_Merchant_Default_Classification.ipynb"),
    ("1NlKkx3MxWcvT6CK5ztfMaPI0pBUo7HAB", REPO / "09_Practice_And_Solutions_CrestPay/Practice_Notebooks/07_Practice_Merchant_Segmentation.ipynb"),
]

# Verify path typo caught in advance
UPDATES = [
    (fid, Path(str(p).replace("/06_Default_Risk_Classification/06_", "/06_Mod6_Default_Risk_Classification/06_")))
    for fid, p in UPDATES
]

for fid, path in UPDATES:
    assert path.exists(), f"Missing: {path}"
    for delay in [15, 30, 45, 65]:
        res = subprocess.run(["gdrive", "mutate", "update", fid, str(path)], capture_output=True, text=True)
        if res.returncode == 0:
            print(f"Synced to Drive: {path.name} ({fid})", flush=True)
            break
        err = (res.stderr or "") + (res.stdout or "")
        if "rateLimitExceeded" in err or "Quota" in err or "403" in err:
            print(f"Rate limit updating {path.name}, sleeping {delay}s...", flush=True)
            time.sleep(delay)
            continue
        raise RuntimeError(f"Failed updating {path.name}: {err}")
    else:
        raise RuntimeError(f"Exhausted retries on {path.name}")
    time.sleep(1.0)
print("All 14 notebooks synced cleanly to Drive.")
