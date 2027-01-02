# -*- coding: utf-8 -*-
"""Validate, generate, apply, and verify cross-slide 'Why This Choice vs. Rejected Alternatives' upgrades across Mod 1-7."""

import argparse
import json
import os
import re
import subprocess
import sys
import time

WORK = "/home/antigravity/work"
CACHE_DIR = f"{WORK}/gslides_cache"
BATCH_DIR = f"{WORK}/batches_cross_slide"

sys.path.insert(0, WORK)
import cross_slide_mod1 as cm1
import cross_slide_mod2_4 as cm24
import cross_slide_mod5_7 as cm57

DECKS = {
    1: "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8",
    2: "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM",
    3: "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18",
    4: "1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000",
    5: "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0",
    6: "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE",
    7: "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0",
}

BAD_PAT = re.compile(
    r"0\.7984|0\.8023|0\.7615|0\.5364|496\.7|396\.1|39\.6%|"
    r"89,?450|59,?600|75,?650|232,?600|2,?809|3\.784M|2\.89\b|\$152\b|"
    r"0\.7945|\$456\b|\$363\b|\bVisa\b|56\.4%\s+Acc|\b662\b.*?\b338\b",
    re.I,
)

STRICT_STAGE = re.compile(
    r"^(Notice|Verify|Check|Inspect|Observe|Examine|Examining|Review|Reviewing|"
    r"Stepping back|Visualizing|Scan down|Trace|Compute|Think carefully|Remember|"
    r"Keep |Look |Consider |Directly |This \d+|Here on Slide|Using our|Ask the room|"
    r"Have learners|Tell participants|Point out|Walk learners|Highlight|SAY:|SHOW:|ASK:)\b"
)

ALT_KW = [
    "instead of", "rather than", "unlike", "whereas", "beats", "outperforms",
    "reject", "fails", "why not", "compared against", "compared with", "versus",
    "over ", "mislead", "trap",
]


def utf16_len(text: str) -> int:
    return len(text.encode("utf-16-le")) // 2


def extract_element_text(el: dict) -> list[str]:
    out = []
    if el.get("shape"):
        tes = (el["shape"].get("text") or {}).get("textElements", [])
        out.append("".join(te.get("textRun", {}).get("content", "") for te in tes))
    elif el.get("table"):
        for r in el["table"].get("tableRows", []):
            for c in r.get("tableCells", []):
                tes = (c.get("text") or {}).get("textElements", [])
                out.append("".join(te.get("textRun", {}).get("content", "") for te in tes))
    return out


def validate_note(mod: int, slide_idx: int, tag: str, text: str, require_alt: bool) -> list[str]:
    errs = []
    if "`" in text or "**" in text:
        errs.append(f"Mod{mod} S{slide_idx:02d}: contains markdown (` or **)")
    if BAD_PAT.search(text):
        errs.append(f"Mod{mod} S{slide_idx:02d}: BAD_PAT match -> {BAD_PAT.findall(text)}")
    paras = [p.strip() for p in text.split("\n\n") if p.strip()]
    if len(paras) < 4:
        errs.append(f"Mod{mod} S{slide_idx:02d}: only {len(paras)} paragraphs (<4)")
    for pi, p in enumerate(paras, 1):
        if STRICT_STAGE.match(p):
            errs.append(f"Mod{mod} S{slide_idx:02d} P{pi}: STRICT_STAGE opener -> {p[:45]!r}")
    words = len(text.split())
    if words < 150:
        errs.append(f"Mod{mod} S{slide_idx:02d}: only {words} words (<150)")
    if len(text) < 1180:
        errs.append(f"Mod{mod} S{slide_idx:02d}: only {len(text)} chars (<1180)")
    if require_alt and not any(k in text.lower() for k in ALT_KW):
        errs.append(f"Mod{mod} S{slide_idx:02d}: missing comparative alternative contrast keyword")
    if "\\n" in text:
        errs.append(f"Mod{mod} S{slide_idx:02d}: literal backslash-n found")
    return errs


def update_and_validate_notes(write_files: bool) -> dict[int, dict[int, tuple[str, str]]]:
    updates_by_mod = {
        1: cm1.MOD1_NOTES_UPDATES,
        2: cm24.MOD2_NOTES_UPDATES,
        3: cm24.MOD3_NOTES_UPDATES,
        4: cm24.MOD4_NOTES_UPDATES,
        5: cm57.MOD5_NOTES_UPDATES,
        6: cm57.MOD6_NOTES_UPDATES,
        7: cm57.MOD7_NOTES_UPDATES,
    }
    all_notes = {}
    errors = []
    for m in range(1, 8):
        mod_obj = __import__(f"mod{m}_notes")
        notes = dict(mod_obj.NOTES)
        upd = updates_by_mod[m]
        for s_idx, (new_tag, new_text) in upd.items():
            old_tag = notes[s_idx][0]
            if new_tag != old_tag:
                errors.append(f"Mod{m} S{s_idx:02d}: tag mismatch {new_tag!r} != {old_tag!r}")
            notes[s_idx] = (new_tag, new_text)

        if sorted(notes.keys()) != list(range(1, 51)):
            errors.append(f"Mod{m}: keys not 1..50")
        for s_idx in range(1, 51):
            tag, text = notes[s_idx]
            errors.extend(validate_note(m, s_idx, tag, text, require_alt=(s_idx in upd)))
        all_notes[m] = notes

        if write_files and not errors:
            out_path = f"{WORK}/mod{m}_notes.py"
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
                    suffix = "\\n\\n" if pi < len(paras) - 1 else ""
                    # repr with double newlines explicitly preserved between paragraph string literals
                    lines.append(f"        {repr(p + ('\n\n' if pi < len(paras) - 1 else ''))}")
                lines.append("    ),")
            lines.append("}")
            lines.append("")
            with open(out_path, "w", encoding="utf-8") as f:
                f.write("\n".join(lines))

    if errors:
        raise ValueError("Note validation errors:\n  " + "\n  ".join(errors))
    return all_notes


def build_batches(all_notes: dict[int, dict[int, tuple[str, str]]]) -> dict[int, dict]:
    os.makedirs(BATCH_DIR, exist_ok=True)
    body_specs = {
        1: cm1.MOD1_BODY_PATCHES,
        2: cm24.MOD2_BODY_PATCHES,
        3: cm24.MOD3_BODY_PATCHES,
        4: cm24.MOD4_BODY_PATCHES,
        5: cm57.MOD5_BODY_PATCHES,
        6: cm57.MOD6_BODY_PATCHES,
        7: cm57.MOD7_BODY_PATCHES,
    }
    summaries = {}
    preflight_errors = []

    for m in range(1, 8):
        with open(f"{CACHE_DIR}/Mod{m}.json", encoding="utf-8") as f:
            pres = json.load(f)
        slides = pres["slides"]
        assert len(slides) == 50, f"Mod{m} has {len(slides)} slides != 50"
        requests = []
        body_ops = 0
        special_ops = 0
        note_ops = 0

        # 1. Body text replacements per slide (sequential simulation for exact preflight)
        for s_idx, pairs in sorted(body_specs[m].items()):
            slide = slides[s_idx - 1]
            slide_id = slide["objectId"]
            elem_texts = []
            for el in slide.get("pageElements", []):
                elem_texts.extend(extract_element_text(el))

            for old, new in pairs:
                if BAD_PAT.search(new):
                    preflight_errors.append(f"Mod{m} S{s_idx:02d}: BAD_PAT in new body -> {new!r}")
                hits_old = sum(t.count(old) for t in elem_texts)
                hits_new = sum(t.count(new) for t in elem_texts)
                if hits_old > 0:
                    requests.append(
                        {
                            "replaceAllText": {
                                "containsText": {"text": old, "matchCase": True},
                                "pageObjectIds": [slide_id],
                                "replaceText": new,
                            }
                        }
                    )
                    elem_texts = [t.replace(old, new) for t in elem_texts]
                    body_ops += 1
                elif hits_new > 0:
                    # Already applied cleanly (idempotent)
                    continue
                else:
                    preflight_errors.append(
                        f"Mod{m} S{s_idx:02d}: target text missing -> {old[:80]!r}"
                    )

        # 2. Mod 1 S02 mandate cards styled append
        if m == 1:
            s2 = slides[1]
            elem_map = {el["objectId"]: el for el in s2.get("pageElements", []) if el.get("shape")}
            for obj_id, label, body in cm1.MOD1_S02_APPEND_CARDS:
                el = elem_map[obj_id]
                tes = (el["shape"].get("text") or {}).get("textElements", [])
                raw_txt = "".join(te.get("textRun", {}).get("content", "") for te in tes)
                if label.strip() in raw_txt:
                    continue
                end_idx = tes[-1]["endIndex"]
                ins_idx = end_idx - 1
                add_text = "\n" + label + body
                start_label = ins_idx + 1  # after '\n'
                end_label = start_label + utf16_len(label)
                end_body = end_label + utf16_len(body)
                requests.extend(
                    [
                        {
                            "insertText": {
                                "objectId": obj_id,
                                "insertionIndex": ins_idx,
                                "text": add_text,
                            }
                        },
                        {
                            "updateTextStyle": {
                                "objectId": obj_id,
                                "textRange": {
                                    "type": "FIXED_RANGE",
                                    "startIndex": start_label,
                                    "endIndex": end_label,
                                },
                                "style": {
                                    "bold": True,
                                    "fontFamily": "Verdana",
                                    "fontSize": {"magnitude": 10, "unit": "PT"},
                                    "foregroundColor": {
                                        "opaqueColor": {
                                            "rgbColor": {
                                                "red": 0.06666667,
                                                "green": 0.08235294,
                                                "blue": 0.32156864,
                                            }
                                        }
                                    },
                                },
                                "fields": "bold,fontFamily,fontSize,foregroundColor",
                            }
                        },
                        {
                            "updateTextStyle": {
                                "objectId": obj_id,
                                "textRange": {
                                    "type": "FIXED_RANGE",
                                    "startIndex": end_label,
                                    "endIndex": end_body,
                                },
                                "style": {
                                    "bold": False,
                                    "fontFamily": "Verdana",
                                    "fontSize": {"magnitude": 10, "unit": "PT"},
                                    "foregroundColor": {
                                        "opaqueColor": {
                                            "rgbColor": {
                                                "red": 0.11764706,
                                                "green": 0.16078432,
                                                "blue": 0.23137255,
                                            }
                                        }
                                    },
                                },
                                "fields": "bold,fontFamily,fontSize,foregroundColor",
                            }
                        },
                    ]
                )
                special_ops += 1

        # 3. Mod 5 S05 surgical table cell fixes
        if m == 5:
            s5 = slides[4]
            tbl_el = next(el for el in s5.get("pageElements", []) if el.get("table"))
            tbl_id = tbl_el["objectId"]
            rows = tbl_el["table"]["tableRows"]
            for r_i, c_i, old, new in cm57.MOD5_S05_TABLE_CELL_FIXES:
                cell = rows[r_i]["tableCells"][c_i]
                tes = (cell.get("text") or {}).get("textElements", [])
                cur = "".join(te.get("textRun", {}).get("content", "") for te in tes).strip()
                if cur == new:
                    continue
                if cur != old:
                    preflight_errors.append(
                        f"Mod5 S05 table ({r_i},{c_i}): expected {old!r}, got {cur!r}"
                    )
                    continue
                first_style = next(
                    (te["textRun"].get("style", {}) for te in tes if te.get("textRun")),
                    {},
                )
                font_family = first_style.get("fontFamily", "Calibri")
                font_size = first_style.get("fontSize", {"magnitude": 9.3, "unit": "PT"})
                is_bold = bool(first_style.get("bold", r_i == 5 or c_i == 0))
                fg = first_style.get("foregroundColor")
                style_obj = {
                    "fontFamily": font_family,
                    "fontSize": font_size,
                    "bold": is_bold,
                }
                fields = "fontFamily,fontSize,bold"
                if fg:
                    style_obj["foregroundColor"] = fg
                    fields += ",foregroundColor"
                loc = {"rowIndex": r_i, "columnIndex": c_i}
                requests.extend(
                    [
                        {
                            "deleteText": {
                                "objectId": tbl_id,
                                "cellLocation": loc,
                                "textRange": {"type": "ALL"},
                            }
                        },
                        {
                            "insertText": {
                                "objectId": tbl_id,
                                "cellLocation": loc,
                                "insertionIndex": 0,
                                "text": new,
                            }
                        },
                        {
                            "updateTextStyle": {
                                "objectId": tbl_id,
                                "cellLocation": loc,
                                "textRange": {"type": "ALL"},
                                "style": style_obj,
                                "fields": fields,
                            }
                        },
                    ]
                )
                special_ops += 1

        # 4. Speaker notes updates for every slide whose live note differs from canonical
        for s_idx, slide in enumerate(slides, 1):
            desired = all_notes[m][s_idx][1]
            np = slide["slideProperties"]["notesPage"]
            sp_id = np["notesProperties"]["speakerNotesObjectId"]
            sp_el = next(el for el in np["pageElements"] if el["objectId"] == sp_id)
            cur = "".join(
                te.get("textRun", {}).get("content", "")
                for te in (sp_el["shape"].get("text") or {}).get("textElements", [])
            )
            if cur.rstrip("\n") == desired.rstrip("\n"):
                continue
            if cur:
                requests.append({"deleteText": {"objectId": sp_id, "textRange": {"type": "ALL"}}})
            requests.append({"insertText": {"objectId": sp_id, "insertionIndex": 0, "text": desired}})
            note_ops += 1

        batch_path = f"{BATCH_DIR}/mod{m}_batch.json"
        with open(batch_path, "w", encoding="utf-8") as f:
            json.dump({"requests": requests}, f, ensure_ascii=False, indent=2)
        summaries[m] = {
            "requests": len(requests),
            "body_ops": body_ops,
            "special_ops": special_ops,
            "note_ops": note_ops,
            "batch_path": batch_path,
        }

    if preflight_errors:
        raise ValueError("Slide preflight errors:\n  " + "\n  ".join(preflight_errors))
    return summaries


def run_with_retry(cmd: list[str], label: str) -> str:
    delays = [0, 20, 40, 65, 90]
    for attempt, delay in enumerate(delays, 1):
        if delay:
            print(f"  [{label}] rate-limit/retry sleep {delay}s (attempt {attempt}/{len(delays)})...")
            time.sleep(delay)
        res = subprocess.run(cmd, capture_output=True, text=True)
        if res.returncode == 0:
            return res.stdout
        print(f"  [{label}] rc={res.returncode}: {res.stderr.strip()[:220]}")
    raise RuntimeError(f"{label} failed after {len(delays)} attempts")


def apply_and_refresh(summaries: dict[int, dict]) -> None:
    for m in range(1, 8):
        pres_id = DECKS[m]
        reqs = json.load(open(summaries[m]["batch_path"], encoding="utf-8"))["requests"]
        if not reqs:
            print(f"Mod{m}: 0 requests needed (already synchronized)")
            continue
        # Chunk safely at 300 requests per batchUpdate call
        chunk_size = 300
        for ci in range(0, len(reqs), chunk_size):
            chunk = reqs[ci : ci + chunk_size]
            chunk_file = f"{BATCH_DIR}/mod{m}_chunk_{ci // chunk_size}.json"
            with open(chunk_file, "w", encoding="utf-8") as f:
                json.dump({"requests": chunk}, f, ensure_ascii=False)
            run_with_retry(
                ["gslides", "mutate", "raw-batch", pres_id, "-f", chunk_file],
                f"Mod{m} chunk {ci // chunk_size}",
            )
            print(f"Mod{m}: applied {len(chunk)} requests (chunk {ci // chunk_size})")
            time.sleep(3.5)

        raw_json = run_with_retry(
            ["gslides", "readonly", "info", pres_id, "--json"],
            f"Refresh Mod{m}.json",
        )
        json.loads(raw_json)  # verify valid JSON
        with open(f"{CACHE_DIR}/Mod{m}.json", "w", encoding="utf-8") as f:
            f.write(raw_json)
        print(f"Mod{m}: refreshed cache {CACHE_DIR}/Mod{m}.json")
        time.sleep(3.0)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--apply", action="store_true", help="Write mod*_notes.py, execute Google Slides batches, and refresh cache.")
    args = parser.parse_args()

    print("Step 1: Validating all 350 speaker notes...")
    all_notes = update_and_validate_notes(write_files=args.apply)
    print("  -> All 350 notes validated cleanly (0 errors)!")

    print("Step 2: Preflighting slide body, table, card, and notes batches against gslides_cache...")
    summaries = build_batches(all_notes)
    for m, info in summaries.items():
        print(
            f"  Mod{m}: {info['requests']} requests "
            f"(body={info['body_ops']}, special={info['special_ops']}, notes={info['note_ops']})"
        )

    if args.apply:
        print("Step 3: Applying batches to live Google Slides & refreshing gslides_cache...")
        apply_and_refresh(summaries)
        # Re-run preflight against refreshed cache to prove 0 remaining diffs
        print("Step 4: Verifying idempotency post-patch...")
        post = build_batches(all_notes)
        leftover = {m: v["requests"] for m, v in post.items() if v["requests"] > 0}
        if leftover:
            raise RuntimeError(f"Post-patch verification still has diffs: {leftover}")
        print("  -> Post-patch verification: 0 remaining diffs across all 7 decks (350 slides)!")
    else:
        print("Dry-run preflight succeeded cleanly. Pass --apply to execute.")


if __name__ == "__main__":
    main()
