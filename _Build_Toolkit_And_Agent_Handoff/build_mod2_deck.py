import os
import sys
sys.path.insert(0, "/home/antigravity/work")

import pptx_theme as T
import mod2_slides_core as core
import mod2_slides_buffer as buf
from mod2_notes import NOTES

OUT_PPTX = "/home/antigravity/work/Mod2_50Slides.pptx"

def main():
    prs = T.new_widescreen_prs()
    core.build_core_slides(prs)
    buf.build_buffer_slides(prs)

    T.apply_notes(prs, NOTES)
    T.sanitize_and_audit_prs(prs)
    prs.save(OUT_PPTX)
    sz_kb = os.path.getsize(OUT_PPTX) / 1024
    min_note_len = min(len(sl.notes_slide.notes_text_frame.text.strip()) for sl in prs.slides)
    print(f"Saved {OUT_PPTX}: {len(prs.slides)} slides, {sz_kb:.1f} KB, min_note_len={min_note_len} chars")


if __name__ == "__main__":
    main()
