#!/usr/bin/env python3
"""
Sync all 28 updated .ipynb files (in-place gdrive mutate update) and upload/update
the 8 new Notebook Speaker Notes .docx guides to their exact Google Drive module folders
with rate-limit spacing and automatic retry backoff.
"""
import json
import os
import subprocess
import time

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
WORK = "/home/antigravity/work"

NOTEBOOK_UPDATES = [
    # Pre-Read Notebooks (7)
    ("01_Mod1_Foundations_And_Economics/00_PreRead_Mod1_Python_DataStructures_Foundations.ipynb", "1B7JFfDMyU-Eakaf4G6vr0HWPDkx9eROO"),
    ("02_Mod2_Python_NumPy_Pandas_Viz/00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb", "1u0KKnGsWxn54vGVPvMOxv2Ojcr2BRSJN"),
    ("03_Mod3_Descriptive_Stats_Portfolio/00_PreRead_Mod3_Statistics_Correlation_Constructs.ipynb", "1oTd_dCh22FpQMIQO9VfMpJZQRuNhAoZq"),
    ("04_Mod4_Diagnostic_EDA_FeatureEng/00_PreRead_Mod4_EDA_Preprocessing_Constructs.ipynb", "1W1PPmJ4awYCWOTI3yg0Du-rKQGjfqdOR"),
    ("05_Mod5_Spend_Forecasting_Regression/00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb", "161VVgI0qgIMfYmJqy1T1-V9Bs-Veeq2p"),
    ("06_Mod6_Default_Risk_Classification/00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb", "12C_8PhLmNI0GfAGZJWg6lIe5I50naVUe"),
    ("07_Mod7_Cardholder_Segmentation/00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb", "1hG13BFxHiwsqfFR7-Dw4QldIT5h5o26E"),
    # Main Notebooks (7)
    ("01_Mod1_Foundations_And_Economics/01_Intro_NovaPay_Apex_Blueprint.ipynb", "1LA1WyZ7iS1tqN6HtnIqiTtUFgJ6Bai_U"),
    ("02_Mod2_Python_NumPy_Pandas_Viz/02_Python_NumPy_Pandas_Viz.ipynb", "1KFoRDmFzUomUwyQhHDFpvHqRTsImDnH9"),
    ("03_Mod3_Descriptive_Stats_Portfolio/03_Descriptive_Stats_Portfolio.ipynb", "1YTohItb47s--sjaJywbsplCYJHrOztJS"),
    ("04_Mod4_Diagnostic_EDA_FeatureEng/04_Diagnostic_EDA_FeatureEng.ipynb", "1ZJnzo70A9wCynAFghsHT4f_2nDmCqNdW"),
    ("05_Mod5_Spend_Forecasting_Regression/05_Spend_Forecasting_Regression.ipynb", "1RQK64UpR_-TVHRHGNRnIdY6oVVIeu1Ul"),
    ("06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb", "1Eqlzh37-Y08__vaQiHW3v1-qf2hpGpA6"),
    ("07_Mod7_Cardholder_Segmentation/07_Cardholder_Segmentation.ipynb", "1Gecu-GEeez1uV-QBH0HEiF-mVzxyaGvr"),
    # CrestPay Practice Notebooks (7)
    ("09_Practice_And_Solutions_CrestPay/Practice_Notebooks/01_Practice_CrestPay_Horizon_Blueprint.ipynb", "1wi1A_vBGg5eLXKvaNcDMkwP4NudWg5pt"),
    ("09_Practice_And_Solutions_CrestPay/Practice_Notebooks/02_Practice_Python_NumPy_Pandas_Viz.ipynb", "1MagZ4gjmdrlxlaIp87EdiiALDumLAwX1"),
    ("09_Practice_And_Solutions_CrestPay/Practice_Notebooks/03_Practice_Descriptive_Stats_Portfolio.ipynb", "1FT32k7D12sLPCeNQgs2zDhKpTTiLF-aR"),
    ("09_Practice_And_Solutions_CrestPay/Practice_Notebooks/04_Practice_Diagnostic_EDA_FeatureEng.ipynb", "1ykOfnLLhN04gf9yG02ZniBojfW2tQpFY"),
    ("09_Practice_And_Solutions_CrestPay/Practice_Notebooks/05_Practice_GMV_Forecasting_Regression.ipynb", "194qskETZUhX-D9ENCnLOsX3teSa91aOD"),
    ("09_Practice_And_Solutions_CrestPay/Practice_Notebooks/06_Practice_Merchant_Default_Classification.ipynb", "1Vr0VlHdti4binFBFznGfHvEd11KZcLY8"),
    ("09_Practice_And_Solutions_CrestPay/Practice_Notebooks/07_Practice_Merchant_Segmentation.ipynb", "1NlKkx3MxWcvT6CK5ztfMaPI0pBUo7HAB"),
    # CrestPay Solutions Notebooks (7)
    ("09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/01_Solutions_CrestPay_Horizon_Blueprint.ipynb", "1DP9Oc4VCYoglhT-z_DmBcuD_U6xKaJDs"),
    ("09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/02_Solutions_Python_NumPy_Pandas_Viz.ipynb", "1qBv47rQ1zdIIIj_QtJUu213GNANhUhDx"),
    ("09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/03_Solutions_Descriptive_Stats_Portfolio.ipynb", "11ryyRw8qmLgYrPDnUMmw_3rHUb-hMSGt"),
    ("09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/04_Solutions_Diagnostic_EDA_FeatureEng.ipynb", "149WyOhYsy-h39Y9ypKJXLYwzuhhxReiG"),
    ("09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/05_Solutions_GMV_Forecasting_Regression.ipynb", "15yfrOaRUlVvmoJOX96eqYe37EPcYiEvH"),
    ("09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/06_Solutions_Merchant_Default_Classification.ipynb", "1tR37DHgk2NpE1SLhCVnqwVySxl7a56dd"),
    ("09_Practice_And_Solutions_CrestPay/Solutions_Notebooks/07_Solutions_Merchant_Segmentation.ipynb", "14GuJh9T-SEtA_1jr8MM9h-dqQ5HJ40D7"),
]

DOCX_UPLOADS = [
    ("01_Mod1_Foundations_And_Economics/Mod1_Notebook_Speaker_Notes.docx", "1kXMWy4msNTA2QARodHDasziaOlzefURb"),
    ("02_Mod2_Python_NumPy_Pandas_Viz/Mod2_Notebook_Speaker_Notes.docx", "1_N4-QDfXCovVeXgHBPeivN0GqvQEtl5K"),
    ("03_Mod3_Descriptive_Stats_Portfolio/Mod3_Notebook_Speaker_Notes.docx", "1mIxYY6FmygCXZEdIyn9V9WxFwqjRMJRU"),
    ("04_Mod4_Diagnostic_EDA_FeatureEng/Mod4_Notebook_Speaker_Notes.docx", "1tPSGFmcNeliHEbu7mHE_jiy3m_f-HgIq"),
    ("05_Mod5_Spend_Forecasting_Regression/Mod5_Notebook_Speaker_Notes.docx", "1xDww-31AgYotq09JuuFmeke5wl-DxCyN"),
    ("06_Mod6_Default_Risk_Classification/Mod6_Notebook_Speaker_Notes.docx", "1oZWyVvyJhdDJrnNMdIYFeXgIxpn0agur"),
    ("07_Mod7_Cardholder_Segmentation/Mod7_Notebook_Speaker_Notes.docx", "17tdcimCW8Rj4rIZl1vyZzXXqqxQtJ5TS"),
    ("09_Practice_And_Solutions_CrestPay/CrestPay_Notebooks_Speaker_Notes.docx", "1vd3INMYPIBbbtwqHNgQV-sobQbluSjqV"),
]


def run_gdrive(args):
    backoffs = [0, 35, 65, 95]
    for attempt, wait_s in enumerate(backoffs, 1):
        if wait_s:
            print(f"  [backoff {wait_s}s before retry {attempt}]", flush=True)
            time.sleep(wait_s)
        res = subprocess.run(["gdrive"] + args, capture_output=True, text=True)
        if res.returncode == 0:
            return res.stdout
        err = res.stderr.strip() or res.stdout.strip()
        if any(k in err.lower() for k in ["quota", "rate", "403", "429", "503", "timeout"]):
            print(f"  Retryable Drive API msg ({attempt}): {err[:160]}", flush=True)
            continue
        raise RuntimeError(f"gdrive {' '.join(args)} failed: {err}")
    raise RuntimeError(f"gdrive {' '.join(args)} exhausted retries")


def main():
    uploaded_docx_ids = {}
    print("=== STEP A: Upload/Update 8 Notebook Speaker Notes .docx Manuals ===", flush=True)
    for idx, (rel_path, parent_id) in enumerate(DOCX_UPLOADS, 1):
        local_path = f"{REPO}/{rel_path}"
        fname = os.path.basename(rel_path)
        existing_raw = run_gdrive(["readonly", "ls", parent_id, "--json"])
        existing_items = json.loads(existing_raw)
        match = next((x for x in existing_items if x.get("name") == fname), None)
        if match:
            fid = match["id"]
            out = run_gdrive(["mutate", "update", fid, local_path, "--json"])
            action = "UPDATED"
        else:
            out = run_gdrive(["mutate", "upload", local_path, "--parent", parent_id, "--json"])
            info = json.loads(out)
            fid = info.get("id") or (info.get("file") or {}).get("id")
            assert fid, f"Could not parse id from upload output: {out}"
            action = "UPLOADED"
        uploaded_docx_ids[rel_path] = fid
        print(f"  [{idx}/8] {action} {fname} -> {fid}", flush=True)
        time.sleep(3.6)

    with open(f"{WORK}/drive_speaker_notes_ids.json", "w") as f:
        json.dump(uploaded_docx_ids, f, indent=2)

    print("\n=== STEP B: Update all 28 .ipynb Files In-Place ===", flush=True)
    for idx, (rel_path, fid) in enumerate(NOTEBOOK_UPDATES, 1):
        local_path = f"{REPO}/{rel_path}"
        assert os.path.exists(local_path), f"Missing {local_path}"
        run_gdrive(["mutate", "update", fid, local_path, "--json"])
        print(f"  [{idx}/28] UPDATED {os.path.basename(rel_path)} ({fid})", flush=True)
        time.sleep(3.6)

    print("\nALL 36 DRIVE SYNC OPERATIONS COMPLETED CLEANLY!", flush=True)


if __name__ == "__main__":
    main()
