import os
import sys
sys.path.insert(0, "/home/antigravity/work")

import pptx_theme as T
import mod6_slides_core as core
import mod6_slides_buffer as buf
import mod6_notes

OUT_PPTX = "/home/antigravity/work/Mod6_50Slides.pptx"


def main():
    for fn in ["mod6_slides_core.py", "mod6_slides_buffer.py"]:
        p = os.path.join("/home/antigravity/work", fn)
        with open(p) as f:
            txt = f.read()
        if "**" in txt:
            txt = txt.replace("**", "")
            with open(p, "w") as fw:
                fw.write(txt)
            print(f"Stripped ** from {fn}")

    prs = T.new_widescreen_prs()
    core.build_core_slides(prs)
    buf.build_buffer_slides(prs)

    assert len(prs.slides) == 50, f"Expected 50 slides, got {len(prs.slides)}"
    T.apply_notes(prs, mod6_notes.NOTES)
    missing_notes = []
    min_note_len = 999999
    for idx, sl in enumerate(prs.slides, 1):
        txt = sl.notes_slide.notes_text_frame.text.strip() if sl.has_notes_slide else ""
        if T.audit_speaker_note(txt, idx):
            missing_notes.append(idx)
        min_note_len = min(min_note_len, len(txt))

    T.sanitize_and_audit_prs(prs)
    prs.save(OUT_PPTX)
    sz_kb = os.path.getsize(OUT_PPTX) / 1024
    print(f"Saved {OUT_PPTX}: {len(prs.slides)} slides, {sz_kb:.1f} KB, min_note_len={min_note_len} chars")


if __name__ == "__main__":
    main()
