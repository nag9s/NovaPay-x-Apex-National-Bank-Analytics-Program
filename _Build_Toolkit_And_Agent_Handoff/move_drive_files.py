#!/usr/bin/env python3
"""Move all top-level curriculum assets cleanly into organized Drive subfolders."""

import json
import subprocess
import time
from pathlib import Path

ROOT = "1KfJunVVWa-6wJPAa3RjnKdTtuyodM2sM"
FOLDER_IDS = json.loads(Path("/home/antigravity/work/drive_folder_ids.json").read_text())

MOVES = [
    ("00_Masters_And_Onboarding", "Onboarding_Troubleshooting_Kit.docx", "15P5IjiCZSyEBbznfA34xx7mtSb0ibpQT"),
    ("00_Masters_And_Onboarding", "Master_Coursebook_Ch0_Ch7_Unified.docx", "1c5utNmsIYYw_FtT94coDNEorGA-3dhX8"),
    ("00_Masters_And_Onboarding", "Master_Instructor_Binder_Mod1_Mod7.docx", "1ys035dvM8CLr0XsO0rIfkB9oKfzEWCJO"),

    ("01_Mod1_Foundations_And_Economics", "00_PreRead_Mod1_Python_DataStructures_Foundations.ipynb", "1B7JFfDMyU-Eakaf4G6vr0HWPDkx9eROO"),
    ("01_Mod1_Foundations_And_Economics", "01_Intro_NovaPay_Apex_Blueprint.ipynb", "1LA1WyZ7iS1tqN6HtnIqiTtUFgJ6Bai_U"),
    ("01_Mod1_Foundations_And_Economics", "Mod1_50Slides", "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8"),
    ("01_Mod1_Foundations_And_Economics", "Phase1_Module1_Facilitator_Playbook.docx", "1AurKy9qqENFKu3KyqJjMfJrGpRbvxD6U"),
    ("01_Mod1_Foundations_And_Economics", "Phase1_Ch0_Ch1_NovaPay_Apex_Textbook.docx", "11Nr8LGiM-tZMJm_A2HK_WZEUdl9WcEYx"),

    ("02_Mod2_Python_NumPy_Pandas_Viz", "00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb", "1u0KKnGsWxn54vGVPvMOxv2Ojcr2BRSJN"),
    ("02_Mod2_Python_NumPy_Pandas_Viz", "02_Python_NumPy_Pandas_Viz.ipynb", "1KFoRDmFzUomUwyQhHDFpvHqRTsImDnH9"),
    ("02_Mod2_Python_NumPy_Pandas_Viz", "Mod2_50Slides", "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM"),
    ("02_Mod2_Python_NumPy_Pandas_Viz", "Phase2_Module2_Facilitator_Playbook.docx", "1LAXprlVcSEEi-CQl7MZZ_WdYVbnZWevh"),
    ("02_Mod2_Python_NumPy_Pandas_Viz", "Phase2_Ch2_NovaPay_Apex_Textbook.docx", "15kzC0Fl1DMgESTJAoONZcglo8JHaJFGe"),

    ("03_Mod3_Descriptive_Stats_Portfolio", "00_PreRead_Mod3_Statistics_Correlation_Constructs.ipynb", "1oTd_dCh22FpQMIQO9VfMpJZQRuNhAoZq"),
    ("03_Mod3_Descriptive_Stats_Portfolio", "03_Descriptive_Stats_Portfolio.ipynb", "1YTohItb47s--sjaJywbsplCYJHrOztJS"),
    ("03_Mod3_Descriptive_Stats_Portfolio", "Mod3_50Slides", "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18"),
    ("03_Mod3_Descriptive_Stats_Portfolio", "Phase3_Module3_Facilitator_Playbook.docx", "1gAIj7bkJi5waKJ68k1NBbGRGXwh9_yCq"),
    ("03_Mod3_Descriptive_Stats_Portfolio", "Phase3_Ch3_NovaPay_Apex_Textbook_v2.docx", "1ehpmXI2vbp3KBxC5lEGGGT0IS1uq8ABE"),

    ("04_Mod4_Diagnostic_EDA_FeatureEng", "00_PreRead_Mod4_EDA_Preprocessing_Constructs.ipynb", "1W1PPmJ4awYCWOTI3yg0Du-rKQGjfqdOR"),
    ("04_Mod4_Diagnostic_EDA_FeatureEng", "04_Diagnostic_EDA_FeatureEng.ipynb", "1ZJnzo70A9wCynAFghsHT4f_2nDmCqNdW"),
    ("04_Mod4_Diagnostic_EDA_FeatureEng", "Mod4_50Slides", "1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000"),
    ("04_Mod4_Diagnostic_EDA_FeatureEng", "Phase4_Module4_Facilitator_Playbook.docx", "1XHvr-RsHtZFbnKVKpI5ZkEv42IDqd7wh"),

    ("05_Mod5_Spend_Forecasting_Regression", "00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb", "161VVgI0qgIMfYmJqy1T1-V9Bs-Veeq2p"),
    ("05_Mod5_Spend_Forecasting_Regression", "05_Spend_Forecasting_Regression.ipynb", "1RQK64UpR_-TVHRHGNRnIdY6oVVIeu1Ul"),
    ("05_Mod5_Spend_Forecasting_Regression", "Mod5_50Slides", "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0"),
    ("05_Mod5_Spend_Forecasting_Regression", "Phase5_Module5_Facilitator_Playbook.docx", "177urs7sGqqaL6toIoG6Vf40v7sCuTuP5"),

    ("06_Mod6_Default_Risk_Classification", "00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb", "12C_8PhLmNI0GfAGZJWg6lIe5I50naVUe"),
    ("06_Mod6_Default_Risk_Classification", "06_Default_Risk_Classification.ipynb", "1Eqlzh37-Y08__vaQiHW3v1-qf2hpGpA6"),
    ("06_Mod6_Default_Risk_Classification", "Mod6_50Slides", "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE"),
    ("06_Mod6_Default_Risk_Classification", "Phase6_Module6_Facilitator_Playbook.docx", "1fTDZwyvalamwjd9gZ4mxcPY_uOjgGdKS"),

    ("07_Mod7_Cardholder_Segmentation", "00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb", "1hG13BFxHiwsqfFR7-Dw4QldIT5h5o26E"),
    ("07_Mod7_Cardholder_Segmentation", "07_Cardholder_Segmentation.ipynb", "1Gecu-GEeez1uV-QBH0HEiF-mVzxyaGvr"),
    ("07_Mod7_Cardholder_Segmentation", "Mod7_50Slides", "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0"),
    ("07_Mod7_Cardholder_Segmentation", "Phase7_Module7_Facilitator_Playbook.docx", "1yTJWYNzZA6n_X1pN6hw8S-d8FunzksmG"),

    ("08_Certification_And_Capstone", "29Q_Certification_Bank.docx", "182NGn3nvAe_o5ooQ4ZC-dGKrJbLE5TZP"),
    ("08_Certification_And_Capstone", "29Q_Certification_Bank_LMS.xlsx", "1CrmAKoBrwxFIpopOMBbpco1gccLzGahd"),
    ("08_Certification_And_Capstone", "29Q_Certification_Bank_LMS.csv", "18fuBzBQOvJaBrrpehf0Zy7aKt3y41ueD"),
    ("08_Certification_And_Capstone", "Mod7_Capstone_Brief_Rubric.docx", "10f2uoqpkSfW-cmQA4vKySJr-5VVokw4G"),

    ("09_Practice_And_Solutions_CrestPay", "Practice_Notebooks", "1fLkmZhuTmD9XRpP5TX_QrtIqMwbh1Dg5"),
    ("09_Practice_And_Solutions_CrestPay", "Solutions_Notebooks", "1zmIu1kvZSOZx4w_Vl4r0yE_KzlTzlJcR"),
]


def run_gdrive(args, tries=6):
    delay = 15
    for attempt in range(tries):
        p = subprocess.run(["gdrive"] + args, capture_output=True, text=True)
        if p.returncode == 0:
            return p.stdout
        err = (p.stderr or "") + (p.stdout or "")
        if "rateLimitExceeded" in err or "Quota exceeded" in err or "403" in err:
            print(f"[Attempt {attempt+1}] Rate limit on {args[:2]}, sleeping {delay}s...", flush=True)
            time.sleep(delay)
            delay = min(65, delay * 2)
            continue
        raise RuntimeError(f"gdrive {args} failed: {err}")
    raise RuntimeError(f"gdrive {args} exhausted retries")


root_items = json.loads(run_gdrive(["readonly", "ls", ROOT, "--max", "200", "--json"]))
root_ids = {it["id"] for it in root_items}

moved = 0
skipped = 0
for folder_name, item_name, item_id in MOVES:
    if item_id not in root_ids:
        skipped += 1
        print(f"Already moved (not at root): {item_name}")
        continue
    dest_id = FOLDER_IDS[folder_name]
    run_gdrive(["mutate", "mv", item_id, dest_id])
    moved += 1
    print(f"[{moved}] Moved {item_name} -> {folder_name}", flush=True)
    time.sleep(0.4)

print(f"Done: moved={moved}, already_moved={skipped}")

