#!/usr/bin/env python3
"""Verify every relative link and GitHub/Colab blob path in .md and .ipynb files resolves cleanly."""

import json
import re
from pathlib import Path
from urllib.parse import unquote

REPO = Path("/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program")
GITHUB_PREFIX = "https://github.com/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/blob/main/"
COLAB_PREFIX = "https://colab.research.google.com/github/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program/blob/main/"

errors = []

def check_target(src_file: Path, target: str):
    if target.startswith("#"):
        return
    for pref in (GITHUB_PREFIX, COLAB_PREFIX):
        if target.startswith(pref):
            rel = unquote(target[len(pref):].split("#")[0].split("?")[0])
            if not (REPO / rel).exists():
                errors.append(f"{src_file.relative_to(REPO)} -> broken GitHub/Colab target: {target}")
            return
    if target.startswith("http://") or target.startswith("https://"):
        return
    rel_clean = unquote(target.split("#")[0].split("?")[0])
    resolved = (src_file.parent / rel_clean).resolve()
    if not resolved.exists():
        errors.append(f"{src_file.relative_to(REPO)} -> missing local target: {target}")

for md in sorted(REPO.glob("*.md")):
    txt = md.read_text(encoding="utf-8")
    for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", txt):
        check_target(md, target)

for nb in sorted(REPO.rglob("*.ipynb")):
    if any(x in str(nb) for x in [".git", "Archive"]):
        continue
    data = json.loads(nb.read_text(encoding="utf-8"))
    for cell in data.get("cells", []):
        src = "".join(cell.get("source", []))
        for label, target in re.findall(r"\[([^\]]+)\]\(([^)]+)\)", src):
            check_target(nb, target)

if errors:
    print("BROKEN LINKS FOUND:")
    for e in errors:
        print(" ", e)
    raise SystemExit(1)

print("ALL links across all .md and active .ipynb files verified valid (0 broken).")
