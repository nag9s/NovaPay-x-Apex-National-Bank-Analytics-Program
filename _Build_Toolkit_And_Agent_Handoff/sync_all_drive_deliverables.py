#!/usr/bin/env python3
"""
Sync all updated Word docs, Exam Bank files, Mod3 PPTX/PDF exports,
and the 00_START_HERE_Program_Roadmap Google Doc to Google Drive cleanly
with rate-limit backoff.
"""
import os
import subprocess
import time

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"

DRIVE_UPDATES = [
    ("15P5IjiCZSyEBbznfA34xx7mtSb0ibpQT", "00_Masters_And_Onboarding/Onboarding_Troubleshooting_Kit.docx"),
    ("1c5utNmsIYYw_FtT94coDNEorGA-3dhX8", "00_Masters_And_Onboarding/Master_Coursebook_Ch0_Ch7_Unified.docx"),
    ("1ys035dvM8CLr0XsO0rIfkB9oKfzEWCJO", "00_Masters_And_Onboarding/Master_Instructor_Binder_Mod1_Mod7.docx"),
    ("1AurKy9qqENFKu3KyqJjMfJrGpRbvxD6U", "01_Mod1_Foundations_And_Economics/Phase1_Module1_Facilitator_Playbook.docx"),
    ("11Nr8LGiM-tZMJm_A2HK_WZEUdl9WcEYx", "01_Mod1_Foundations_And_Economics/Phase1_Ch0_Ch1_NovaPay_Apex_Textbook.docx"),
    ("1LAXprlVcSEEi-CQl7MZZ_WdYVbnZWevh", "02_Mod2_Python_NumPy_Pandas_Viz/Phase2_Module2_Facilitator_Playbook.docx"),
    ("15kzC0Fl1DMgESTJAoONZcglo8JHaJFGe", "02_Mod2_Python_NumPy_Pandas_Viz/Phase2_Ch2_NovaPay_Apex_Textbook.docx"),
    ("1gAIj7bkJi5waKJ68k1NBbGRGXwh9_yCq", "03_Mod3_Descriptive_Stats_Portfolio/Phase3_Module3_Facilitator_Playbook.docx"),
    ("1ehpmXI2vbp3KBxC5lEGGGT0IS1uq8ABE", "03_Mod3_Descriptive_Stats_Portfolio/Phase3_Ch3_NovaPay_Apex_Textbook_v2.docx"),
    ("1XHvr-RsHtZFbnKVKpI5ZkEv42IDqd7wh", "04_Mod4_Diagnostic_EDA_FeatureEng/Phase4_Module4_Facilitator_Playbook.docx"),
    ("177urs7sGqqaL6toIoG6Vf40v7sCuTuP5", "05_Mod5_Spend_Forecasting_Regression/Phase5_Module5_Facilitator_Playbook.docx"),
    ("1fTDZwyvalamwjd9gZ4mxcPY_uOjgGdKS", "06_Mod6_Default_Risk_Classification/Phase6_Module6_Facilitator_Playbook.docx"),
    ("1yTJWYNzZA6n_X1pN6hw8S-d8FunzksmG", "07_Mod7_Cardholder_Segmentation/Phase7_Module7_Facilitator_Playbook.docx"),
    ("182NGn3nvAe_o5ooQ4ZC-dGKrJbLE5TZP", "08_Certification_And_Capstone/29Q_Certification_Bank.docx"),
    ("1CrmAKoBrwxFIpopOMBbpco1gccLzGahd", "08_Certification_And_Capstone/29Q_Certification_Bank_LMS.xlsx"),
    ("18fuBzBQOvJaBrrpehf0Zy7aKt3y41ueD", "08_Certification_And_Capstone/29Q_Certification_Bank_LMS.csv"),
    ("10f2uoqpkSfW-cmQA4vKySJr-5VVokw4G", "08_Certification_And_Capstone/Mod7_Capstone_Brief_Rubric.docx"),
]

MOD3_SLIDES_ID = "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18"
ROADMAP_DOC_ID = "1sNOS0H45TGHXhwbZElRAujF1CdiamE_hNla1vgkTqj0"


def run_with_backoff(cmd, label):
    waits = [0, 30, 50, 70, 75]
    for idx, w in enumerate(waits):
        if w:
            print(f"  [Rate limit backoff {w}s before retry {idx}] {label}", flush=True)
            time.sleep(w)
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            print(f"OK: {label}", flush=True)
            return r
        msg = (r.stderr or "") + (r.stdout or "")
        if "rateLimitExceeded" in msg or "Quota exceeded" in msg or "403" in msg or "429" in msg:
            continue
        raise RuntimeError(f"Command failed cleanly ({label}): {msg}")
    raise RuntimeError(f"Exhausted retries for {label}")


def main():
    # Give minute quota 10s breather first if needed
    for i, (fid, rel) in enumerate(DRIVE_UPDATES, 1):
        full = os.path.join(REPO, rel)
        assert os.path.exists(full), f"Missing {full}"
        run_with_backoff(["gdrive", "mutate", "update", fid, full, "--json"], f"[{i}/{len(DRIVE_UPDATES)}] {os.path.basename(rel)}")
        time.sleep(3.5)

    # Re-export Mod3 PPTX & PDF with fixed charts
    mod3_pptx = os.path.join(REPO, "03_Mod3_Descriptive_Stats_Portfolio/Mod3_50Slides.pptx")
    mod3_pdf = os.path.join(REPO, "03_Mod3_Descriptive_Stats_Portfolio/Mod3_50Slides.pdf")
    run_with_backoff(["gslides", "readonly", "export", MOD3_SLIDES_ID, mod3_pptx, "--format", "pptx"], "Export Mod3_50Slides.pptx")
    time.sleep(3.5)
    run_with_backoff(["gslides", "readonly", "export", MOD3_SLIDES_ID, mod3_pdf, "--format", "pdf"], "Export Mod3_50Slides.pdf")
    time.sleep(3.5)

    # Refresh Mod3 cache JSON for final verification
    res = run_with_backoff(["gslides", "readonly", "info", MOD3_SLIDES_ID, "--json"], "Cache Mod3.json")
    with open("/home/antigravity/work/gslides_cache/Mod3.json", "w") as f:
        f.write(res.stdout)
    time.sleep(3.5)

    # Update 00_START_HERE_Program_Roadmap Google Doc
    run_with_backoff(
        ["gdocs", "mutate", "batch", ROADMAP_DOC_ID, "-f", "/home/antigravity/work/start_here_batch.json", "--replace-all"],
        "Update 00_START_HERE_Program_Roadmap Google Doc",
    )
    print("ALL DRIVE SYNC DELIVERABLES COMPLETE!")


if __name__ == "__main__":
    main()
