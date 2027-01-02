import os
import re
from pptx import Presentation
import pptx_theme as T
import mod7_slides_core as core
import mod7_slides_buffer as buf
import mod7_notes

OUT_PPTX = "/home/antigravity/work/Mod7_50Slides.pptx"


def strip_literal_bold(path):
    with open(path, "r", encoding="utf-8") as f:
        txt = f.read()
    # Replace **text** markdown bold markers while keeping arithmetic like **2
    cleaned = re.sub(r"\*\*([^\s*][^*]*?[^\s*]|[^\s*])\*\*", r"\1", txt)
    if cleaned != txt:
        with open(path, "w", encoding="utf-8") as f:
            f.write(cleaned)
        print(f"Stripped ** from {os.path.basename(path)}")


def main():
    strip_literal_bold("/home/antigravity/work/mod7_slides_core.py")
    strip_literal_bold("/home/antigravity/work/mod7_slides_buffer.py")

    import importlib
    importlib.reload(core)
    importlib.reload(buf)

    prs = T.new_widescreen_prs()
    core.build_core_slides(prs)
    buf.build_buffer_slides(prs)

    assert len(prs.slides) == 50, f"Expected 50 slides, got {len(prs.slides)}"
    T.apply_notes(prs, mod7_notes.NOTES)
    missing = []
    min_len = 999999
    for idx, sl in enumerate(prs.slides, 1):
        txt = sl.notes_slide.notes_text_frame.text.strip() if sl.has_notes_slide else ""
        if T.audit_speaker_note(txt, idx):
            missing.append(idx)
        min_len = min(min_len, len(txt))
    T.sanitize_and_audit_prs(prs)
    prs.save(OUT_PPTX)
    sz_kb = os.path.getsize(OUT_PPTX) / 1024.0
    print(f"Saved {OUT_PPTX}: {len(prs.slides)} slides, {sz_kb:.1f} KB, min_note_len={min_len} chars")


if __name__ == "__main__":
    main()
