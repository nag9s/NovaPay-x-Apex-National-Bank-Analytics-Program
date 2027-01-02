# -*- coding: utf-8 -*-
"""Remove the remaining 15 minor imperative cues across Mod1-7 slide notes, sync to Google Slides, and refresh cache."""

import json
import re
import subprocess
import sys
import time

WORK = "/home/antigravity/work"
CACHE_DIR = f"{WORK}/gslides_cache"
sys.path.insert(0, WORK)

DECKS = {
    1: "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8",
    2: "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM",
    3: "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18",
    4: "1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000",
    5: "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0",
    6: "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE",
    7: "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0",
}

PATCHES = {
    (1, 27): [
        ("Walking through Apex National Bank's Problem Framing Workshop gives us a crisp", "Apex National Bank's Problem Framing Workshop establishes a crisp"),
        ("Notice why we reject relying on raw R^2 alone", "Specifically, we reject relying on raw R^2 alone"),
    ],
    (2, 28): [
        ("Notice how those 4 unmatched dormant NaNs automatically upcast", "Because of those 4 unmatched dormant NaNs, Pandas automatically upcasts"),
    ],
    (3, 38): [
        ("Notice why Scikit-Learn's StandardScaler gets a pass", "Understanding why Scikit-Learn's StandardScaler gets a pass explains the contrast:"),
        ("StandardScaler scales training and test columns", "StandardScaler scales training and test columns"),
    ],
    (5, 11): [
        ("Inspecting the RMSE-to-MAE ratio acts as", "Tracking the RMSE-to-MAE ratio acts as"),
    ],
    (5, 21): [
        ("Walking through all four live diagnostic charts", "All four live diagnostic charts"),
    ],
    (6, 3): [
        ("probabilities, notice how threshold optimization decouples", "probabilities, showing clearly how threshold optimization decouples"),
    ],
    (6, 10): [
        ("Walking across approval cutoffs from 0.50 through 0.80 bridges", "Evaluating approval cutoffs from 0.50 through 0.80 bridges"),
    ],
    (6, 17): [
        ("Compare the generalization drift across models directly.", "Comparing generalization drift directly across models clarifies the tradeoff."),
        ("Directly comparing generalization drift across models clarifies the tradeoff.", "Comparing generalization drift directly across models clarifies the tradeoff."),
    ],
    (6, 31): [
        ("Stepping across our five Workbook Synthesis Questions, Q6.1 through Q6.5, ties", "All five Workbook Synthesis Questions, Q6.1 through Q6.5, tie"),
        ("Start with Q6.1 on the model leaderboard:", "Beginning with Q6.1 on the model leaderboard,"),
    ],
    (7, 10): [
        ("Stepping from K=2 at 1,718.4 Inertia down to K=3", "Moving from K=2 at 1,718.4 Inertia down to K=3"),
    ],
    (7, 30): [
        ("Stepping across the entire 16-hour curriculum roadmap illustrates how all seven modules build sequentially", "Across the entire 16-hour curriculum roadmap, all seven modules build sequentially"),
    ],
    (7, 42): [
        ("Walking through an illustrative step-by-step Population Stability Index calculation demystifies", "An illustrative step-by-step Population Stability Index calculation clarifies"),
    ],
    (7, 44): [
        ("Walking through this realistic CMO-versus-Lead-Data-Scientist boardroom showdown shows how analytics leaders defeat", "In this realistic CMO-versus-Lead-Data-Scientist boardroom dialogue, analytics leaders show how to defeat"),
    ],
}

# Handle Mod3 S38 exact grammar cleanly: "explains the contrast: StandardScaler scales" -> already clean if no duplicate colon
PATCHES[(3, 38)] = [
    ("Notice why Scikit-Learn's StandardScaler gets a pass despite using ddof=0 internally:", "By contrast, Scikit-Learn's StandardScaler works cleanly despite using ddof=0 internally because"),
]


def check_slide_cues(mod_notes: dict, m: int) -> list[str]:
    cue = re.compile(
        r"(?:^|[.!?]\s+|\n\n)(Read\s+|Study\s+|Compare\s+|Start\s+|Walk(?:ing)?\s+|Look(?:ing)?\b|Watch\b|Scan\b|Notice\b|Verify\b|Check\b|Inspect(?:ing)?\b|Observe\b|Examine\b|Examining\b|Review(?:ing)?\b|Stepping\b|Visualizing\b|Trace\b|Remember\b|Keep\s+(?:in\s+mind|these|two|three|one)|Consider\b|Ask\b|Tell\s+participants|Point\s+out|Remind\b|Have\s+learners|Be\s+careful|Do\s+not\s+|Don't\s+|Think\s+carefully|Compute\b|SAY:|SHOW:|ASK:)",
        re.M,
    )
    comma_cue = re.compile(r"(?:,\s*|—\s*)(look|notice|watch|check|inspect|examine|scan|trace|let's inspect|let's check|let's step)\b", re.I)
    errs = []
    for s_idx, (tag, txt) in sorted(mod_notes.items()):
        for match in cue.finditer(txt):
            errs.append(f"Mod{m} S{s_idx:02d} CUE: {txt[match.start():match.end()+40]!r}")
        for match in comma_cue.finditer(txt):
            errs.append(f"Mod{m} S{s_idx:02d} COMMA: {txt[match.start():match.end()+40]!r}")
        if "`" in txt or "**" in txt:
            errs.append(f"Mod{m} S{s_idx:02d} markdown found")
        if len([p for p in txt.split("\n\n") if p.strip()]) < 4 or len(txt.split()) < 150 or len(txt) < 1180:
            errs.append(f"Mod{m} S{s_idx:02d} length/para check failed")
    return errs


def main():
    touched_mods = set()
    all_notes = {}
    for m in range(1, 8):
        mod = __import__(f"mod{m}_notes")
        notes = dict(mod.NOTES)
        for (mm, s_idx), pairs in PATCHES.items():
            if mm != m:
                continue
            tag, txt = notes[s_idx]
            new_txt = txt
            for old, new in pairs:
                if old in new_txt:
                    new_txt = new_txt.replace(old, new)
                elif new not in new_txt:
                    pass
            assert any(new in new_txt for _, new in pairs), f"No target applied on Mod{m} S{s_idx}"
            if new_txt != txt:
                notes[s_idx] = (tag, new_txt)
                touched_mods.add(m)
        errs = check_slide_cues(notes, m)
        if errs:
            raise RuntimeError("\n".join(errs))
        all_notes[m] = notes

        if m in touched_mods:
            lines = [
                "# -*- coding: utf-8 -*-",
                f'"""Four-paragraph, pure read-aloud spoken speaker notes for Module {m} (Slides 1-50)."""',
                "",
                "NOTES = {",
            ]
            for s_idx in range(1, 51):
                tag, text = notes[s_idx]
                paras = text.split("\n\n")
                lines.append(f"    {s_idx}: (")
                lines.append(f"        {tag!r},")
                for pi, p in enumerate(paras):
                    lines.append(f"        {repr(p + (chr(10)*2 if pi < len(paras) - 1 else ''))}")
                lines.append("    ),")
            lines.append("}")
            lines.append("")
            with open(f"{WORK}/mod{m}_notes.py", "w", encoding="utf-8") as f:
                f.write("\n".join(lines))
            print(f"Updated mod{m}_notes.py")

    # Sync every module that differs from live Google Slides cache
    for m in range(1, 8):
        with open(f"{CACHE_DIR}/Mod{m}.json", encoding="utf-8") as f:
            slides = json.load(f)["slides"]
        reqs = []
        for s_idx, slide in enumerate(slides, 1):
            desired = all_notes[m][s_idx][1]
            np = slide["slideProperties"]["notesPage"]
            sp_id = np["notesProperties"]["speakerNotesObjectId"]
            sp_el = next(el for el in np["pageElements"] if el["objectId"] == sp_id)
            cur = "".join(te.get("textRun", {}).get("content", "") for te in (sp_el["shape"].get("text") or {}).get("textElements", []))
            if cur.rstrip("\n") != desired.rstrip("\n"):
                if cur:
                    reqs.append({"deleteText": {"objectId": sp_id, "textRange": {"type": "ALL"}}})
                reqs.append({"insertText": {"objectId": sp_id, "insertionIndex": 0, "text": desired}})
        if reqs:
            bf = f"{WORK}/batches_cross_slide/mod{m}_polish_notes.json"
            with open(bf, "w", encoding="utf-8") as f:
                json.dump({"requests": reqs}, f, ensure_ascii=False)
            for attempt, delay in enumerate([0, 20, 40, 65], 1):
                if delay:
                    time.sleep(delay)
                p = subprocess.run(["gslides", "mutate", "raw-batch", DECKS[m], "-f", bf], capture_output=True, text=True)
                if p.returncode == 0:
                    print(f"Mod{m}: patched {len(reqs)//2} slide note(s) on Google Slides")
                    break
            else:
                raise RuntimeError(p.stderr)
            time.sleep(3.0)
            info = subprocess.run(["gslides", "readonly", "info", DECKS[m], "--json"], capture_output=True, text=True, check=True)
            with open(f"{CACHE_DIR}/Mod{m}.json", "w", encoding="utf-8") as f:
                f.write(info.stdout)
            time.sleep(2.5)
    print("ALL 350 SLIDE NOTES ZERO-COMMENTARY VERIFIED & SYNCED!")


if __name__ == "__main__":
    main()
