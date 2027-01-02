import sys
import json
import re
import subprocess

sys.path.insert(0, "/home/antigravity/work")
from pptx_theme import audit_speaker_note


def verify(pres_id):
    res = subprocess.run(["gslides", "readonly", "info", pres_id, "--json"], capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"gslides failed: {res.stderr}")
    data = json.loads(res.stdout)
    slides = data.get("slides", [])
    failures = []
    min_len = 999999
    min_paras = 999999
    for idx, sl in enumerate(slides, 1):
        np_obj = sl.get("slideProperties", {}).get("notesPage", {})
        nid = np_obj.get("notesProperties", {}).get("speakerNotesObjectId")
        txt = ""
        for pe in np_obj.get("pageElements", []):
            if pe.get("objectId") == nid:
                for te in pe.get("shape", {}).get("text", {}).get("textElements", []):
                    txt += te.get("textRun", {}).get("content", "")
        s = txt.strip()
        err = audit_speaker_note(s, idx)
        if err:
            failures.append((idx, err))
        min_len = min(min_len, len(s))
        paras = [p.strip() for p in re.split(r"\n\s*\n", s) if p.strip()]
        min_paras = min(min_paras, len(paras))
    print(f"VERIFIED Google Slides '{data.get('title')}' (id={pres_id}): slides={len(slides)}, note_failures={failures}, min_note_chars={min_len}, min_paragraphs={min_paras}")
    assert len(slides) == 50, f"Expected 50 slides, got {len(slides)}"
    assert not failures, f"Note quality failures on slides: {failures[:5]}"


if __name__ == "__main__":
    verify(sys.argv[1])
