#!/usr/bin/env python3
"""
Idempotently upload or update Mod1..Mod7_Slides_Speaker_Notes.docx
in their respective Google Drive module folders, and save File IDs to
drive_slide_speaker_notes_ids.json.
"""
import json
import os
import subprocess
import time

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"

SLIDE_DOCX_TARGETS = [
    ("1kXMWy4msNTA2QARodHDasziaOlzefURb", "01_Mod1_Foundations_And_Economics/Mod1_Slides_Speaker_Notes.docx"),
    ("1_N4-QDfXCovVeXgHBPeivN0GqvQEtl5K", "02_Mod2_Python_NumPy_Pandas_Viz/Mod2_Slides_Speaker_Notes.docx"),
    ("1mIxYY6FmygCXZEdIyn9V9WxFwqjRMJRU", "03_Mod3_Descriptive_Stats_Portfolio/Mod3_Slides_Speaker_Notes.docx"),
    ("1tPSGFmcNeliHEbu7mHE_jiy3m_f-HgIq", "04_Mod4_Diagnostic_EDA_FeatureEng/Mod4_Slides_Speaker_Notes.docx"),
    ("1xDww-31AgYotq09JuuFmeke5wl-DxCyN", "05_Mod5_Spend_Forecasting_Regression/Mod5_Slides_Speaker_Notes.docx"),
    ("1oZWyVvyJhdDJrnNMdIYFeXgIxpn0agur", "06_Mod6_Default_Risk_Classification/Mod6_Slides_Speaker_Notes.docx"),
    ("17tdcimCW8Rj4rIZl1vyZzXXqqxQtJ5TS", "07_Mod7_Cardholder_Segmentation/Mod7_Slides_Speaker_Notes.docx"),
]


def run_with_backoff(cmd, label):
    for idx, wait_s in enumerate([0, 25, 45, 70, 95]):
        if wait_s:
            print(f"  [backoff {wait_s}s retry {idx}] {label}", flush=True)
            time.sleep(wait_s)
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0:
            return res
        msg = (res.stderr or "") + (res.stdout or "")
        if any(k in msg for k in ["403", "429", "rateLimit", "Quota"]):
            continue
        raise RuntimeError(f"Failed ({label}): {msg}")
    raise RuntimeError(f"Exhausted retries ({label})")


def main():
    saved_ids = {}
    for parent_id, rel_path in SLIDE_DOCX_TARGETS:
        full_path = os.path.join(REPO, rel_path)
        assert os.path.exists(full_path), f"Missing {full_path}"
        fname = os.path.basename(rel_path)
        ls_res = run_with_backoff(["gdrive", "readonly", "ls", parent_id, "--json"], f"ls {fname}")
        items = json.loads(ls_res.stdout or "[]")
        existing = next((it for it in items if it.get("name") == fname), None)
        time.sleep(2.0)
        if existing:
            fid = existing["id"]
            run_with_backoff(["gdrive", "mutate", "update", fid, full_path, "--json"], f"update {fname}")
            print(f"Updated {fname} -> {fid}", flush=True)
        else:
            up_res = run_with_backoff(
                ["gdrive", "mutate", "upload", full_path, "--parent", parent_id, "--json"],
                f"upload {fname}",
            )
            data = json.loads(up_res.stdout or "{}")
            fid = data["id"]
            print(f"Uploaded {fname} -> {fid}", flush=True)
        saved_ids[fname] = fid
        time.sleep(3.5)

    out_json = "/home/antigravity/work/drive_slide_speaker_notes_ids.json"
    with open(out_json, "w") as f:
        json.dump(saved_ids, f, indent=2)
    print(f"Saved {out_json}: {saved_ids}", flush=True)


if __name__ == "__main__":
    main()
