import os
import subprocess
from docx import Document

DOCS = {
    "Master_Coursebook_Ch0_Ch7_Unified.docx": "1c5utNmsIYYw_FtT94coDNEorGA-3dhX8",
    "Master_Instructor_Binder_Mod1_Mod7.docx": "1ys035dvM8CLr0XsO0rIfkB9oKfzEWCJO",
    "Phase1_Ch0_Ch1_Visa_Apex_Textbook.docx": "11Nr8LGiM-tZMJm_A2HK_WZEUdl9WcEYx",
    "Phase1_Module1_Facilitator_Playbook.docx": "1AurKy9qqENFKu3KyqJjMfJrGpRbvxD6U",
    "Phase2_Ch2_Visa_Apex_Textbook.docx": "15kzC0Fl1DMgESTJAoONZcglo8JHaJFGe",
    "Phase2_Module2_Facilitator_Playbook.docx": "1LAXprlVcSEEi-CQl7MZZ_WdYVbnZWevh",
    "Phase3_Ch3_Visa_Apex_Textbook_v2.docx": "1ehpmXI2vbp3KBxC5lEGGGT0IS1uq8ABE",
    "Mod7_Capstone_Brief_Rubric.docx": "10f2uoqpkSfW-cmQA4vKySJr-5VVokw4G",
    "Onboarding_Troubleshooting_Kit.docx": "15P5IjiCZSyEBbznfA34xx7mtSb0ibpQT",
    "29Q_Certification_Bank.docx": "182NGn3nvAe_o5ooQ4ZC-dGKrJbLE5TZP",
}

OUT_DIR = "/home/antigravity/work/docx_out"


def main():
    for name, fid in DOCS.items():
        path = os.path.join(OUT_DIR, name)
        assert os.path.exists(path), f"Missing {path}"
        doc = Document(path)
        n_imgs = len(doc.inline_shapes)
        n_tbls = len(doc.tables)
        sz_kb = os.path.getsize(path) / 1024.0
        res = subprocess.run(
            ["gdrive", "mutate", "update", fid, path, "--json"],
            capture_output=True, text=True, check=True,
        )
        print(f"UPDATED {name:42s} | id={fid} | {sz_kb:7.1f} KB | tbls={n_tbls:2d} | imgs={n_imgs:2d}")


if __name__ == "__main__":
    main()
