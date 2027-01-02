#!/usr/bin/env python3
"""Reorganize GitHub repo into folders 00..09 matching Google Drive and rewrite all cross-links."""

import json
import re
import subprocess
from pathlib import Path

REPO = Path("/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program")
DRIVE_FOLDERS = json.loads(Path("/home/antigravity/work/drive_folder_ids.json").read_text())

FILE_DEST = {
    # 00_Masters_And_Onboarding
    "Onboarding_Troubleshooting_Kit.docx": "00_Masters_And_Onboarding",
    "Master_Coursebook_Ch0_Ch7_Unified.docx": "00_Masters_And_Onboarding",
    "Master_Instructor_Binder_Mod1_Mod7.docx": "00_Masters_And_Onboarding",
    # 01_Mod1
    "00_PreRead_Mod1_Python_DataStructures_Foundations.ipynb": "01_Mod1_Foundations_And_Economics",
    "01_Intro_NovaPay_Apex_Blueprint.ipynb": "01_Mod1_Foundations_And_Economics",
    "Mod1_50Slides.gslides": "01_Mod1_Foundations_And_Economics",
    "Mod1_50Slides.pdf": "01_Mod1_Foundations_And_Economics",
    "Mod1_50Slides.pptx": "01_Mod1_Foundations_And_Economics",
    "Phase1_Ch0_Ch1_NovaPay_Apex_Textbook.docx": "01_Mod1_Foundations_And_Economics",
    "Phase1_Module1_Facilitator_Playbook.docx": "01_Mod1_Foundations_And_Economics",
    # 02_Mod2
    "00_PreRead_Mod2_NumPy_Pandas_Visualization_Constructs.ipynb": "02_Mod2_Python_NumPy_Pandas_Viz",
    "02_Python_NumPy_Pandas_Viz.ipynb": "02_Mod2_Python_NumPy_Pandas_Viz",
    "Mod2_50Slides.gslides": "02_Mod2_Python_NumPy_Pandas_Viz",
    "Mod2_50Slides.pdf": "02_Mod2_Python_NumPy_Pandas_Viz",
    "Mod2_50Slides.pptx": "02_Mod2_Python_NumPy_Pandas_Viz",
    "Phase2_Ch2_NovaPay_Apex_Textbook.docx": "02_Mod2_Python_NumPy_Pandas_Viz",
    "Phase2_Module2_Facilitator_Playbook.docx": "02_Mod2_Python_NumPy_Pandas_Viz",
    # 03_Mod3
    "00_PreRead_Mod3_Statistics_Correlation_Constructs.ipynb": "03_Mod3_Descriptive_Stats_Portfolio",
    "03_Descriptive_Stats_Portfolio.ipynb": "03_Mod3_Descriptive_Stats_Portfolio",
    "Mod3_50Slides.gslides": "03_Mod3_Descriptive_Stats_Portfolio",
    "Mod3_50Slides.pdf": "03_Mod3_Descriptive_Stats_Portfolio",
    "Mod3_50Slides.pptx": "03_Mod3_Descriptive_Stats_Portfolio",
    "Phase3_Ch3_NovaPay_Apex_Textbook_v2.docx": "03_Mod3_Descriptive_Stats_Portfolio",
    "Phase3_Module3_Facilitator_Playbook.docx": "03_Mod3_Descriptive_Stats_Portfolio",
    # 04_Mod4
    "00_PreRead_Mod4_EDA_Preprocessing_Constructs.ipynb": "04_Mod4_Diagnostic_EDA_FeatureEng",
    "04_Diagnostic_EDA_FeatureEng.ipynb": "04_Mod4_Diagnostic_EDA_FeatureEng",
    "Mod4_50Slides.gslides": "04_Mod4_Diagnostic_EDA_FeatureEng",
    "Mod4_50Slides.pdf": "04_Mod4_Diagnostic_EDA_FeatureEng",
    "Mod4_50Slides.pptx": "04_Mod4_Diagnostic_EDA_FeatureEng",
    "Phase4_Module4_Facilitator_Playbook.docx": "04_Mod4_Diagnostic_EDA_FeatureEng",
    # 05_Mod5
    "00_PreRead_Mod5_Regression_Regularization_Constructs.ipynb": "05_Mod5_Spend_Forecasting_Regression",
    "05_Spend_Forecasting_Regression.ipynb": "05_Mod5_Spend_Forecasting_Regression",
    "Mod5_50Slides.gslides": "05_Mod5_Spend_Forecasting_Regression",
    "Mod5_50Slides.pdf": "05_Mod5_Spend_Forecasting_Regression",
    "Mod5_50Slides.pptx": "05_Mod5_Spend_Forecasting_Regression",
    "Phase5_Module5_Facilitator_Playbook.docx": "05_Mod5_Spend_Forecasting_Regression",
    # 06_Mod6
    "00_PreRead_Mod6_Classification_Ensembles_Constructs.ipynb": "06_Mod6_Default_Risk_Classification",
    "06_Default_Risk_Classification.ipynb": "06_Mod6_Default_Risk_Classification",
    "Mod6_50Slides.gslides": "06_Mod6_Default_Risk_Classification",
    "Mod6_50Slides.pdf": "06_Mod6_Default_Risk_Classification",
    "Mod6_50Slides.pptx": "06_Mod6_Default_Risk_Classification",
    "Phase6_Module6_Facilitator_Playbook.docx": "06_Mod6_Default_Risk_Classification",
    # 07_Mod7
    "00_PreRead_Mod7_Unsupervised_Clustering_Constructs.ipynb": "07_Mod7_Cardholder_Segmentation",
    "07_Cardholder_Segmentation.ipynb": "07_Mod7_Cardholder_Segmentation",
    "Mod7_50Slides.gslides": "07_Mod7_Cardholder_Segmentation",
    "Mod7_50Slides.pdf": "07_Mod7_Cardholder_Segmentation",
    "Mod7_50Slides.pptx": "07_Mod7_Cardholder_Segmentation",
    "Phase7_Module7_Facilitator_Playbook.docx": "07_Mod7_Cardholder_Segmentation",
    # 08_Certification_And_Capstone
    "29Q_Certification_Bank.docx": "08_Certification_And_Capstone",
    "29Q_Certification_Bank_LMS.csv": "08_Certification_And_Capstone",
    "29Q_Certification_Bank_LMS.xlsx": "08_Certification_And_Capstone",
    "Mod7_Capstone_Brief_Rubric.docx": "08_Certification_And_Capstone",
}

DIR_DEST = {
    "Practice_Notebooks": "09_Practice_And_Solutions_CrestPay/Practice_Notebooks",
    "Solutions_Notebooks": "09_Practice_And_Solutions_CrestPay/Solutions_Notebooks",
}

def git(*args):
    subprocess.run(["git", "-C", str(REPO), *args], check=True)

# 1. Move files and directories cleanly with git mv
for d in sorted(set(FILE_DEST.values()) | {"09_Practice_And_Solutions_CrestPay"}):
    (REPO / d).mkdir(parents=True, exist_ok=True)

moved_count = 0
for fname, dest_dir in FILE_DEST.items():
    src = REPO / fname
    dst = REPO / dest_dir / fname
    if src.exists():
        git("mv", str(src.relative_to(REPO)), str(dst.relative_to(REPO)))
        moved_count += 1

for dname, dest_rel in DIR_DEST.items():
    src = REPO / dname
    dst = REPO / dest_rel
    if src.exists():
        git("mv", str(src.relative_to(REPO)), str(dst.relative_to(REPO)))
        moved_count += 1

print(f"git mv completed for {moved_count} files/directories.")

# 2. Build old_rel -> new_rel mapping for link rewriting
OLD_TO_NEW = {k: f"{v}/{k}" for k, v in FILE_DEST.items()}
for sub_old, sub_new in DIR_DEST.items():
    for nb in sorted((REPO / sub_new).glob("*.ipynb")):
        OLD_TO_NEW[f"{sub_old}/{nb.name}"] = f"{sub_new}/{nb.name}"

BASE_COLAB = "https://colab.research.google.com/github/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/blob/main/"

# 3. Rewrite internal links inside active notebooks (01..07 and Practice_Notebooks)
changed_nbs = []
for old_rel, new_rel in sorted(OLD_TO_NEW.items()):
    if not new_rel.endswith(".ipynb"):
        continue
    nb_path = REPO / new_rel
    raw = nb_path.read_text(encoding="utf-8")
    nb = json.loads(raw)
    dirty = False

    def rewrite_str(s: str) -> str:
        # First rewrite Colab GitHub URLs
        for o_path, n_path in OLD_TO_NEW.items():
            s = s.replace(BASE_COLAB + o_path, BASE_COLAB + n_path)
        # Then rewrite relative markdown targets inside links ](...)
        def repl_link(m):
            label, target = m.group(1), m.group(2)
            if target.startswith("http") or target.startswith("#"):
                return m.group(0)
            clean = target.lstrip("./")
            if target.startswith("../"):
                clean = target[3:]
            # Resolve old root-relative path if present in OLD_TO_NEW
            if clean in OLD_TO_NEW:
                target_new_path = REPO / OLD_TO_NEW[clean]
                rel_from_here = Path(
                    subprocess.check_output(
                        ["realpath", "--relative-to", str(nb_path.parent), str(target_new_path)],
                        text=True,
                    ).strip()
                ).as_posix()
                if not rel_from_here.startswith("."):
                    rel_from_here = "./" + rel_from_here
                return f"[{label}]({rel_from_here})"
            return m.group(0)

        return re.sub(r"\[([^\]]+)\]\(([^)]+)\)", repl_link, s)

    for cell in nb.get("cells", []):
        src = cell.get("source", [])
        if isinstance(src, list):
            new_src = [rewrite_str(line) for line in src]
        else:
            new_src = rewrite_str(src)
        if new_src != src:
            cell["source"] = new_src
            dirty = True

    if dirty:
        # Preserve nbformat formatting closely
        nb_path.write_text(json.dumps(nb, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        changed_nbs.append(new_rel)

print(f"Updated internal links in {len(changed_nbs)} notebooks:")
for p in changed_nbs:
    print(" ", p)

# 4. Update README.md & SLIDES_URLS.md paths cleanly
for md_name in ["README.md", "SLIDES_URLS.md"]:
    md_path = REPO / md_name
    txt = md_path.read_text(encoding="utf-8")
    # Replace longest keys first to prevent partial prefix collisions
    for o_path in sorted(OLD_TO_NEW.keys(), key=len, reverse=True):
        n_path = OLD_TO_NEW[o_path]
        txt = txt.replace(BASE_COLAB + o_path, BASE_COLAB + n_path)
        txt = txt.replace(f"]({o_path})", f"]({n_path})")
        txt = txt.replace(f"](./{o_path})", f"](./{n_path})")
    # Also update directory shortcut links in README for Practice_Notebooks/ and Solutions_Notebooks/
    if md_name == "README.md" and "00_START_HERE_Program_Roadmap.md" not in txt:
        banner = (
            "> **Start Here:** Open [`00_START_HERE_Program_Roadmap.md`](./00_START_HERE_Program_Roadmap.md) "
            "for the synchronized `00`–`09` folder navigation guide, or jump to the synced Google Drive root "
            "[**00_START_HERE_Program_Roadmap**](https://docs.google.com/document/d/1sNOS0H45TGHXhwbZElRAujF1CdiamE_hNla1vgkTqj0/edit).\n\n"
        )
        txt = re.sub(r"^(# .*\n\n)", r"\1" + banner, txt, count=1)
    md_path.write_text(txt, encoding="utf-8")
    print(f"Updated {md_name}")
