# -*- coding: utf-8 -*-
"""
Idempotently interweave compact, non-redundant 'QUICK REFERENCE (AT-A-GLANCE)'
bullets directly beneath the 4 read-aloud paragraphs inside mod1_notes.py..mod7_notes.py
and push cleanly to live Google Slides (Mod1_50Slides..Mod7_50Slides).
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time

WORK = "/home/antigravity/work"
CACHE_DIR = f"{WORK}/gslides_cache"
BATCH_DIR = f"{WORK}/batches_inline_notes"
os.makedirs(BATCH_DIR, exist_ok=True)
sys.path.insert(0, WORK)

from polish_slide_notes_zero_commentary import check_slide_cues

DECKS = {
    1: "11nPswPQJpDoPvlLuCZzhBxqhbg_dq1zuqtAtuAP4FX8",
    2: "1gO-N-ftTBHcfI7yFBMKwSACRN7sO0gY0pDy5erpTCYM",
    3: "1orxtkSrbHFQk6aSAOuxmnlI0fj-NOo8aqbOXfsGix18",
    4: "1Dss6yEFDLU2Ebia-y2kLw4VfFZL5ULVq8haTXvfi000",
    5: "1V0qBob3cAWbkQqyExygbCziS--sHyd_0JEYH9r9PQB0",
    6: "10bn3vc5Tj70BkpddNCLeJUUhn61JLRBWHqMHQAvFyKE",
    7: "1NCPQwZWeslgEc9XhUjXBWNHP9p9K65_HcadhPk66be0",
}

REF_HEADER = "--- QUICK REFERENCE (AT-A-GLANCE) ---"

ALT_KWS = [
    "instead of", "rather than", "unlike", "whereas", "beats", "outperforms",
    "reject", "fails", "why not", "compared with", "compared against",
    "versus", "vs.", "mislead", "trap", "collapses", "blind ",
]

BAD_PAT = re.compile(
    r"0\.8463|0\.846\b|133,150|133K\b|67,650|67\.7K\b|65,500|49%|49\.2%|70\.8%|67\.73%|"
    r"0\.7908|0\.8161|76\.4%|14\.17|0\.9452|0\.9423|\$761|1,178|10\.81%|0\.5794|0\.579\b|"
    r"0\.9915|0\.992\b|0\.9794|0\.979\b|0\.9819|1,828|673\b|74\.7%|78\.1%|257\b|330\b|"
    r"30\.3%|77\.9K|3,472|2,590|1\.15M|α=25|alpha=25|15\.88%|120 l|5,180|0\.5482|\bVisa\b|"
    r"29\.2\b|4\.4 points|max_depth=8|47\.32\.9%|"
    r"0\.7984|0\.8023|0\.7615|0\.5364|496\.7|396\.1|39\.6%|"
    r"89,?450|59,?600|75,?650|232,?600|2,?809|3\.784M|2\.89\b|\$152\b|"
    r"0\.7945|\$456\b|\$363\b|56\.4%\s+Acc",
    re.I,
)

CUE_START = re.compile(
    r"^(Read|Study|Compare|Start|Walk(?:ing)?|Look(?:ing)?|Watch|Scan|Notice|Verify|Check|"
    r"Inspect(?:ing)?|Observe|Examine|Examining|Review(?:ing)?|Stepping|Visualizing|Trace|"
    r"Remember|Keep|Consider|Ask|Tell|Point out|Remind|Have learners|Be careful|Do not|Don't|"
    r"Think carefully|Compute)\b",
    re.I,
)


def clean_str(s: str) -> str:
    s = s.replace("`", "").replace("**", "")
    return " ".join(s.split()).strip()


def sanitize_fragment(s: str) -> str:
    s = clean_str(s)
    s = re.sub(r"\.\s*$", "", s)
    parts = re.split(r"(?<=[.!?])\s+", s)
    fixed = []
    for p in parts:
        p = p.strip()
        if not p:
            continue
        m = CUE_START.match(p)
        if m:
            w = m.group(1)
            rest = p[len(w):].lstrip(" ,:")
            low = w.lower()
            if low.startswith("check") or low.startswith("verif"):
                p = "Confirming " + rest
            elif low.startswith("notice") or low.startswith("observ"):
                p = "Key insight: " + rest
            elif low.startswith("compar"):
                p = "Comparison: " + rest
            elif low.startswith("keep"):
                p = "Essential guard: " + rest
            elif low.startswith("do not") or low.startswith("don't"):
                p = "Avoid " + rest
            elif low.startswith("remember"):
                p = "Core rule: " + rest
            else:
                p = "Key detail: " + rest
        p = re.sub(r"(,\s*|—\s*)(look|notice|watch|check|inspect|examine|scan|trace)\b", r"\1see", p, flags=re.I)
        fixed.append(p)
    return " ".join(fixed)


def clip_clean(s: str, limit: int = 380) -> str:
    s = sanitize_fragment(s)
    if len(s) <= limit:
        return s
    sub = s[:limit]
    if sub.count("(") > sub.count(")"):
        last_open = sub.rfind("(")
        if last_open >= limit * 0.42:
            cand = sub[:last_open].rstrip(" ,;:-—")
            if len(cand) >= 40:
                return cand
    for sep in [" — ", "; ", " | ", ". "]:
        idx = sub.rfind(sep)
        if idx >= limit * 0.42:
            cand = sub[:idx].rstrip(" ,;:-—")
            if cand.count("(") <= cand.count(")"):
                return cand
    idx = sub.rfind(", ")
    if idx >= limit * 0.50:
        cand = sub[:idx].rstrip(" ,;:-—")
        if cand.count("(") <= cand.count(")"):
            return cand
    idx = sub.rfind(" ")
    cand = sub[:idx].rstrip(" ,;:-—") if idx > 0 else sub
    while cand.count("(") > cand.count(")"):
        cand = cand[:cand.rfind("(")].rstrip(" ,;:-—")
    # Strip dangling trailing connector/modifier words
    cand = re.sub(r"\s+(and|or|to|of|for|with|via|by|in|on|at|from|unpruned|blind|the|a|an)$", "", cand, flags=re.I)
    return cand.rstrip(" ,;:-—")


def split_sentences(text: str) -> list[str]:
    text = text.replace("\n\n", " ")
    raw = re.split(r"(?<!e\.g)(?<!i\.e)(?<!vs)(?<!Dr)(?<!Sr)(?<=[.!?])\s+(?=[A-Z0-9\"'])", text)
    return [clean_str(x) for x in raw if clean_str(x)]


def token_set(s: str) -> set[str]:
    return {w for w in re.findall(r"[a-z0-9]{3,}", s.lower()) if w not in {"the", "and", "for", "with", "that", "this", "from", "across", "into", "over"}}


def too_similar(cand: str, existing: list[str], thresh: float = 0.48) -> bool:
    ct = token_set(cand)
    if not ct:
        return False
    for ex in existing:
        et = token_set(ex)
        if not et:
            continue
        jac = len(ct & et) / min(len(ct), len(et))
        if jac >= thresh:
            return True
    return False


def strip_callout_prefix(text: str) -> str:
    return re.sub(r"^[A-Z0-9\s/•\-–&]+:\s*", "", text).strip()


def extract_slide_parts(slide: dict, s_idx: int) -> dict:
    shapes = []
    tables = []
    for el in slide.get("pageElements", []):
        if el.get("shape"):
            tes = (el["shape"].get("text") or {}).get("textElements", [])
            raw = "".join(te.get("textRun", {}).get("content", "") for te in tes)
            lns = [" ".join(ln.split()) for ln in raw.splitlines() if ln.strip()]
            if lns:
                y = (el.get("transform") or {}).get("translateY", 0.0)
                shapes.append((y, lns))
        elif el.get("table"):
            t_rows = []
            for r in el["table"].get("tableRows", []):
                row_vals = []
                for c in r.get("tableCells", []):
                    tes = (c.get("text") or {}).get("textElements", [])
                    val = " ".join("".join(te.get("textRun", {}).get("content", "") for te in tes).split())
                    row_vals.append(val)
                if any(row_vals):
                    t_rows.append(row_vals)
            if t_rows:
                tables.append(t_rows)

    shapes.sort(key=lambda x: x[0])
    callouts = []
    cards = []
    for y, lns in shapes:
        joined = " | ".join(lns)
        if "NovaPay × Apex National Bank" in joined and f"Slide {s_idx} of 50" in joined:
            continue
        if y < 1_350_000:
            continue
        if y > 5_200_000:
            callouts.append(joined)
        else:
            cards.append(joined)

    return {"tables": tables, "callouts": callouts, "cards": cards}


def summarize_table(t_rows: list[list[str]]) -> str:
    if len(t_rows) < 2:
        return ""
    hdr = t_rows[0]
    rows = t_rows[1:]
    valid_cols = [
        ci for ci, h in enumerate(hdr)
        if h.strip().lower() not in {"mod", "module", "#", "id"}
    ]
    if not valid_cols:
        valid_cols = list(range(len(hdr)))

    max_rows = 4 if len(rows) <= 5 else 3
    selected_rows = list(rows[:max_rows])
    for cr in rows:
        row_low = " ".join(cr).lower()
        if any(k in row_low for k in ["champion", "lasso", "logreg", "★", "p99", "0.80", "k = 4"]) and cr not in selected_rows:
            selected_rows.append(cr)
    if len(selected_rows) <= 3 and rows[-1] not in selected_rows:
        selected_rows.append(rows[-1])

    summaries = []
    for r in selected_rows[:5]:
        vals = [r[ci] for ci in valid_cols if ci < len(r) and r[ci].strip()]
        if not vals:
            continue
        first = vals[0]
        rest = vals[1:]
        if not rest:
            summaries.append(first)
        elif len(rest) >= 3:
            v1 = next((v for v in rest if any(ch.isdigit() for ch in v)), rest[0])
            vlast = rest[-1]
            entry = f"{first} ({v1} | {vlast})" if v1 != vlast else f"{first} ({vlast})"
            summaries.append(entry)
        else:
            summaries.append(f"{first}: {' | '.join(rest)}")
    return clip_clean("; ".join(summaries), 420)


def build_quick_reference(slide: dict, s_idx: int, tag: str, base_note: str) -> str:
    parts = extract_slide_parts(slide, s_idx)
    sents = split_sentences(base_note)
    chosen_lines = []
    raw_pool = []

    # 1. Matrix / Anchor Metrics line
    anchor_line = ""
    if parts["tables"]:
        tsum = summarize_table(parts["tables"][0])
        if tsum:
            anchor_line = f"• Matrix Summary: {tsum}"

    if not anchor_line:
        num_sents = []
        for idx, s in enumerate(sents):
            intro_penalty = 3 if re.match(r"^(Here we |Let's|Over the next|Welcome to|Our \d+-hour|In this|This \w+-\w+ )", s) else 0
            nums = len(re.findall(r"(\$[\d,\.]+[MK%]?|[\d\.]+\s*%|\b\d{1,3}(?:,\d{3})+\b|R\^?2\s*=|AUC\s*=|RMSE\s*=|MAE\s*=|WAPE|MAPE|ARI|PSI|VIF|Silhouette)", s))
            if nums >= 1:
                num_sents.append((nums - intro_penalty, -idx, s))
        if num_sents:
            num_sents.sort(reverse=True)
            anchor_line = f"• Key Metrics: {clip_clean(num_sents[0][2], 370)}"
        elif len(sents) >= 2:
            anchor_line = f"• Core Point: {clip_clean(sents[1], 320)}"
        elif sents:
            anchor_line = f"• Core Point: {clip_clean(sents[0], 320)}"

    if anchor_line:
        chosen_lines.append(anchor_line)
        raw_pool.append(anchor_line)

    # 2. Chosen vs. Rejected Alternative
    alt_line = ""
    best_callout = ""
    for c in parts["callouts"]:
        if any(k in c.lower() for k in ALT_KWS):
            best_callout = strip_callout_prefix(c)
            break
    if not best_callout and parts["callouts"]:
        best_callout = strip_callout_prefix(parts["callouts"][0])

    alt_sents = [
        s for s in sents
        if any(k in s.lower() for k in ALT_KWS)
        and not too_similar(s, raw_pool)
    ]
    if best_callout and any(k in best_callout.lower() for k in ALT_KWS) and not too_similar(best_callout, raw_pool):
        alt_line = f"• Chosen vs. Rejected: {clip_clean(best_callout, 350)}"
    elif alt_sents:
        alt_sents.sort(key=lambda x: (sum(1 for k in ALT_KWS if k in x.lower()), len(re.findall(r"\d", x))), reverse=True)
        alt_line = f"• Chosen vs. Rejected: {clip_clean(alt_sents[0], 350)}"
    elif best_callout and not too_similar(best_callout, raw_pool):
        alt_line = f"• Decision Rule: {clip_clean(best_callout, 320)}"

    if alt_line:
        chosen_lines.append(alt_line)
        raw_pool.append(alt_line)

    # 3. Formula / Exam Checkpoint / Actionable Next Anchor
    third_cands = [
        s for s in sents
        if not too_similar(s, raw_pool)
        and not re.match(r"^(Here we |Over the next|Welcome to|Our \d+-hour|This \w+-\w+ )", s)
    ]
    formula_cands = []
    for s in third_cands:
        score = 0
        if any(k in s for k in ["Option ", "Q0", "Q1", "Q2", "Exam", "Certification"]):
            score += 4
        if any(k in s for k in ["SR 11-7", "ECOA", "Regulation B"]):
            score += 3
        if any(k in s for k in ["Formula", "break-even", " = ", "times $", "divided by", "PSI >", "PSI <"]):
            score += 3
        if any(k in s for k in ["Cell ", "Notebook ", "Pipeline", "StandardScaler", "how='left'"]):
            score += 2
        if score > 0:
            formula_cands.append((score, s))

    third_line = ""
    if formula_cands:
        formula_cands.sort(key=lambda x: x[0], reverse=True)
        picked = formula_cands[0][1]
        lbl = "Exam / Governance" if any(k in picked for k in ["Option ", "Q0", "Q1", "Q2", "Exam", "Certification", "SR 11-7", "ECOA"]) else "Formula / Code Anchor"
        third_line = f"• {lbl}: {clip_clean(picked, 360)}"
    elif third_cands:
        third_line = f"• Takeaway & Bridge: {clip_clean(third_cands[-1], 330)}"

    if third_line and not too_similar(third_line, raw_pool):
        chosen_lines.append(third_line)

    return REF_HEADER + "\n" + "\n".join(chosen_lines)


def strip_existing_ref(txt: str) -> str:
    if REF_HEADER in txt:
        return txt.split(REF_HEADER)[0].rstrip()
    return txt.rstrip()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--push", action="store_true")
    args = parser.parse_args()

    updated_all = {}
    for m in range(1, 8):
        with open(f"{CACHE_DIR}/Mod{m}.json", encoding="utf-8") as f:
            slides = json.load(f)["slides"]
        mod = __import__(f"mod{m}_notes")
        new_mod_notes = {}
        for s_idx in range(1, 51):
            tag, raw_txt = mod.NOTES[s_idx]
            base_txt = strip_existing_ref(raw_txt)
            base_paras = [p.strip() for p in base_txt.split("\n\n") if p.strip()]
            assert len(base_paras) == 4, f"Mod{m} S{s_idx}: expected 4 base paras, got {len(base_paras)}"

            quick_ref = build_quick_reference(slides[s_idx - 1], s_idx, tag, base_txt)
            combined = base_txt + "\n\n" + quick_ref

            assert "`" not in combined and "**" not in combined, f"Mod{m} S{s_idx}: markdown found"
            assert not BAD_PAT.search(combined), f"Mod{m} S{s_idx}: BAD_PAT -> {BAD_PAT.findall(combined)}"
            new_mod_notes[s_idx] = (tag, combined)

        errs = check_slide_cues(new_mod_notes, m)
        if errs:
            raise RuntimeError("Cue validation errors:\n" + "\n".join(errs[:20]))
        updated_all[m] = new_mod_notes
        print(f"Validated Mod{m}: 50/50 inline notes + Quick Reference (0 errors)")

    if args.dry_run:
        samples = [(1, 1), (1, 2), (1, 11), (1, 27), (1, 34), (2, 19), (3, 18), (4, 9), (5, 5), (5, 12), (6, 10), (7, 15)]
        for m, s in samples:
            print(f"\n=== SAMPLE Mod{m} S{s:02d} ({updated_all[m][s][0]}) ===")
            print(REF_HEADER + updated_all[m][s][1].split(REF_HEADER)[1])
        return

    for m in range(1, 8):
        lines = [
            "# -*- coding: utf-8 -*-",
            f'"""Four-paragraph pure read-aloud spoken speaker notes + inline Quick Reference anchors for Module {m} (Slides 1-50)."""',
            "",
            "NOTES = {",
        ]
        for s_idx in range(1, 51):
            tag, text = updated_all[m][s_idx]
            paras = text.split("\n\n")
            lines.append(f"    {s_idx}: (")
            lines.append(f"        {tag!r},")
            for pi, p in enumerate(paras):
                lines.append(f"        {repr(p + (chr(10)*2 if pi < len(paras) - 1 else ''))}")
            lines.append("    ),")
        lines.append("}")
        lines.append("")
        out_py = f"{WORK}/mod{m}_notes.py"
        with open(out_py, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))
        print(f"Wrote {out_py}")

    if not args.push:
        return

    for m in range(1, 8):
        with open(f"{CACHE_DIR}/Mod{m}.json", encoding="utf-8") as f:
            slides = json.load(f)["slides"]
        reqs = []
        for s_idx, slide in enumerate(slides, 1):
            desired = updated_all[m][s_idx][1]
            np = slide["slideProperties"]["notesPage"]
            sp_id = np["notesProperties"]["speakerNotesObjectId"]
            sp_el = next(el for el in np["pageElements"] if el["objectId"] == sp_id)
            cur = "".join(te.get("textRun", {}).get("content", "") for te in (sp_el["shape"].get("text") or {}).get("textElements", []))
            if cur.rstrip("\n") != desired.rstrip("\n"):
                if cur:
                    reqs.append({"deleteText": {"objectId": sp_id, "textRange": {"type": "ALL"}}})
                reqs.append({"insertText": {"objectId": sp_id, "insertionIndex": 0, "text": desired}})
        if reqs:
            bf = f"{BATCH_DIR}/mod{m}_inline_notes.json"
            with open(bf, "w", encoding="utf-8") as f:
                json.dump({"requests": reqs}, f, ensure_ascii=False)
            for attempt, delay in enumerate([0, 20, 40, 65, 90], 1):
                if delay:
                    print(f"  [backoff {delay}s retry {attempt}] Mod{m}", flush=True)
                    time.sleep(delay)
                p = subprocess.run(["gslides", "mutate", "raw-batch", DECKS[m], "-f", bf], capture_output=True, text=True)
                if p.returncode == 0:
                    print(f"PUSHED Mod{m} ({DECKS[m]}): updated {len([r for r in reqs if 'insertText' in r])} slides", flush=True)
                    break
            else:
                raise RuntimeError(p.stderr)
            time.sleep(3.5)
            for attempt, delay in enumerate([0, 20, 40, 65], 1):
                if delay:
                    time.sleep(delay)
                info = subprocess.run(["gslides", "readonly", "info", DECKS[m], "--json"], capture_output=True, text=True)
                if info.returncode == 0:
                    with open(f"{CACHE_DIR}/Mod{m}.json", "w", encoding="utf-8") as f:
                        f.write(info.stdout)
                    print(f"REFRESHED cache Mod{m}.json", flush=True)
                    break
            else:
                raise RuntimeError(info.stderr)
            time.sleep(2.5)

    print("ALL 350 LIVE GOOGLE SLIDES INLINE SPEAKER NOTES + QUICK REFERENCES SYNCED!")


if __name__ == "__main__":
    main()
