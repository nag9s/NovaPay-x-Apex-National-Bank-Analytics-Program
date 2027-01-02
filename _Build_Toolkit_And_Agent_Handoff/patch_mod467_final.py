#!/usr/bin/env python3
"""
Surgical final patch on NB06 (Drive), Mod4 (scaling chart image + export),
Mod6 (31.2 pts, 2.4 points, max_depth=6, 63.2% bootstrap + export), and
Mod7 (Dormant $67.6K, Everyday $78.0K + export).
Uses replaceAllText with exact slide/notesPage IDs to preserve 100% formatting.
"""
import json
import os
import subprocess
import time

REPO = "/home/antigravity/nag9s/NovaPay-x-Apex-National-Bank-Analytics-Program"
WORK = "/home/antigravity/work"

IDS = {
    4: ("1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000", "04_Mod4_Diagnostic_EDA_FeatureEng/Mod4_50Slides"),
    6: ("10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE", "06_Mod6_Default_Risk_Classification/Mod6_50Slides"),
    7: ("1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0", "07_Mod7_Cardholder_Segmentation/Mod7_50Slides"),
}


def run_with_backoff(cmd, label):
    waits = [0, 25, 45, 70]
    for i, w in enumerate(waits):
        if w:
            print(f"  [Rate limit sleep {w}s] {label}", flush=True)
            time.sleep(w)
        r = subprocess.run(cmd, capture_output=True, text=True)
        if r.returncode == 0:
            print(f"OK: {label}", flush=True)
            return r
        msg = (r.stderr or "") + (r.stdout or "")
        if any(k in msg for k in ("rateLimitExceeded", "Quota exceeded", "403", "429")):
            continue
        raise RuntimeError(f"Failed ({label}): {msg}")
    raise RuntimeError(f"Exhausted retries ({label})")


def get_page_and_notes_ids(m, slide_nums):
    d = json.load(open(f"{WORK}/gslides_cache/Mod{m}.json"))
    out = []
    for sn in slide_nums:
        sl = d["slides"][sn - 1]
        out.append(sl["objectId"])
        np_id = sl.get("slideProperties", {}).get("notesPage", {}).get("objectId")
        if np_id:
            out.append(np_id)
    return out


def make_rep(old, new, page_ids):
    return {
        "replaceAllText": {
            "containsText": {"text": old, "matchCase": True},
            "replaceText": new,
            "pageObjectIds": page_ids,
        }
    }


def main():
    # 1. Regenerate Mod4 scaling matrix chart
    run_with_backoff(["/home/antigravity/.venv/bin/python", f"{WORK}/generate_mod4_charts.py"], "Regenerate Mod4 charts")

    # 2. Push fixed NB06 to Drive
    run_with_backoff(
        ["gdrive", "mutate", "update", "1Eqlzh37-Y08__vaQiHW3v1-qf2hpGpA6",
         f"{REPO}/06_Mod6_Default_Risk_Classification/06_Default_Risk_Classification.ipynb", "--json"],
        "Update NB06 in Drive",
    )
    time.sleep(3)

    # 3. Replace Mod4 S20 image (mod4_scaling_matrix.png -> p20_i7)
    run_with_backoff(
        ["gslides", "mutate", "replace-image", IDS[4][0],
         "--element", "p20_i7", "--file", f"{WORK}/charts_mod4/mod4_scaling_matrix.png",
         "--method", "CENTER_INSIDE"],
        "Replace Mod4 S20 scaling matrix image",
    )
    time.sleep(3)

    # 4. Patch Mod6 slides & notes
    all_mod6_pages = get_page_and_notes_ids(6, [16, 17, 19, 24, 26, 29, 30, 41, 50])
    m6_reqs = [
        make_rep("29.2", "31.2", all_mod6_pages),
        make_rep("4.4 points", "2.4 points", get_page_and_notes_ids(6, [17, 30])),
        make_rep("max_depth=8", "max_depth=6", all_mod6_pages),
        make_rep("65.0%", "63.2%", get_page_and_notes_ids(6, [16, 17, 30, 50])),
    ]
    json.dump({"requests": m6_reqs}, open(f"{WORK}/mod6_patch3.json", "w"), indent=2)
    run_with_backoff(
        ["gslides", "mutate", "raw-batch", IDS[6][0], "-f", f"{WORK}/mod6_patch3.json"],
        "Patch Mod6 final metrics",
    )
    time.sleep(3)

    # 5. Patch Mod7 slides & notes (ONLY S18, S19, S21, S23 — NOT S33!)
    m7_reqs = [
        make_rep("$62.5K", "$67.6K", get_page_and_notes_ids(7, [18, 19, 23])),
        make_rep("$77.9K", "$78.0K", get_page_and_notes_ids(7, [19, 21])),
    ]
    json.dump({"requests": m7_reqs}, open(f"{WORK}/mod7_patch2.json", "w"), indent=2)
    run_with_backoff(
        ["gslides", "mutate", "raw-batch", IDS[7][0], "-f", f"{WORK}/mod7_patch2.json"],
        "Patch Mod7 Dormant ($67.6K) & Everyday ($78.0K)",
    )
    time.sleep(3)

    # 6. Export Mod4, Mod6, Mod7 .pptx & .pdf + refresh cache JSON
    for m in (4, 6, 7):
        sid, base_rel = IDS[m]
        for fmt in ("pptx", "pdf"):
            out = f"{REPO}/{base_rel}.{fmt}"
            run_with_backoff(["gslides", "readonly", "export", sid, out, "--format", fmt], f"Export Mod{m}.{fmt}")
            time.sleep(3)
        res = run_with_backoff(["gslides", "readonly", "info", sid, "--json"], f"Cache Mod{m}.json")
        with open(f"{WORK}/gslides_cache/Mod{m}.json", "w") as f:
            f.write(res.stdout)
        time.sleep(3)

    print("FINAL MOD4/6/7 SLIDE & NB06 PATCHES COMPLETE!")


if __name__ == "__main__":
    main()
