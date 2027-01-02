import json
import os
import pptx
from pptx_theme import new_widescreen_prs, sanitize_and_audit_prs, apply_notes, audit_speaker_note
from mod1_slides_core import build_core_slides
from mod1_slides_buffer import build_buffer_slides
from mod1_notes import NOTES

OUT_PPTX = "/home/antigravity/work/Mod1_50Slides.pptx"


def main():
    with open("/home/antigravity/work/mod1_metrics.json") as f:
        metrics = json.load(f)

    prs = new_widescreen_prs()
    build_core_slides(prs, metrics)
    build_buffer_slides(prs, metrics)
    apply_notes(prs, NOTES)
    sanitize_and_audit_prs(prs)
    prs.save(OUT_PPTX)

    check = pptx.Presentation(OUT_PPTX)
    n_slides = len(check.slides)
    assert n_slides == 50, f"Expected 50 slides, got {n_slides}"
    failures = []
    min_len = 999999
    for i, s in enumerate(check.slides, 1):
        txt = s.notes_slide.notes_text_frame.text.strip() if s.has_notes_slide else ""
        min_len = min(min_len, len(txt))
        err = audit_speaker_note(txt, i)
        if err:
            failures.append((i, err))

    size_kb = os.path.getsize(OUT_PPTX) / 1024
    print(f"Saved {OUT_PPTX}: {n_slides} slides ({size_kb:,.1f} KB), min_note_len={min_len}")
    print(f"Slide dimensions: {check.slide_width.inches:.3f} x {check.slide_height.inches:.3f} in")
    print(f"Note audit failures: {failures}")
    assert not failures


if __name__ == "__main__":
    main()
