from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.xmlchemy import OxmlElement

# Official Visa x Apex National Bank Palette
NAVY = RGBColor(0x1A, 0x1F, 0x71)        # #1A1F71
NAVY_DARK = RGBColor(0x11, 0x15, 0x52)   # #111552
NAVY_MID = RGBColor(0x2B, 0x39, 0x90)    # #2B3990
GOLD = RGBColor(0xF7, 0xB6, 0x00)        # #F7B600
TEAL = RGBColor(0x00, 0x80, 0x80)        # #008080
RED = RGBColor(0xC0, 0x39, 0x2B)         # #C0392B
NEUTRAL_BG = RGBColor(0xF4, 0xF6, 0xF9)  # #F4F6F9
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SLATE = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x64, 0x74, 0x8B)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
DARK_TERM = RGBColor(0x0F, 0x17, 0x2A)
TERM_GREEN = RGBColor(0x34, 0xD3, 0x99)
TERM_CYAN = RGBColor(0x38, 0xBD, 0xF8)

CALLOUT_STYLES = {
    "gold": (RGBColor(0xFF, 0xFB, 0xEB), GOLD, RGBColor(0x92, 0x40, 0x0E)),
    "red":  (RGBColor(0xFE, 0xF2, 0xF2), RED,  RED),
    "teal": (RGBColor(0xF0, 0xFD, 0xFA), TEAL, TEAL),
    "navy": (RGBColor(0xEE, 0xF2, 0xFF), NAVY, NAVY),
}

FONT_MAIN = "DejaVu Sans"
FONT_MONO = "DejaVu Sans Mono"


def new_widescreen_prs():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.500)
    return prs


def add_blank_slide(prs):
    return prs.slides.add_slide(prs.slide_layouts[6])


def _no_border(shape):
    shape.line.fill.background()


def _set_border(shape, color=BORDER, width_pt=0.8):
    shape.line.color.rgb = color
    shape.line.width = Pt(width_pt)


def add_header(slide, kicker, title, badge_text="CORE", badge_bg=GOLD, badge_fg=NAVY_DARK):
    # Top Navy Banner
    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(0.95))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = NAVY
    _no_border(hdr)

    # Gold bottom accent line
    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0.95), Inches(13.333), Inches(0.055))
    bar.fill.solid()
    bar.fill.fore_color.rgb = GOLD
    _no_border(bar)

    # Kicker + Title
    tb = slide.shapes.add_textbox(Inches(0.50), Inches(0.08), Inches(10.30), Inches(0.82))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p1 = tf.paragraphs[0]
    p1.text = kicker.upper()
    p1.font.name = FONT_MAIN
    p1.font.size = Pt(9.5)
    p1.font.bold = True
    p1.font.color.rgb = GOLD
    p1.space_after = Pt(2)

    p2 = tf.add_paragraph()
    p2.text = title
    p2.font.name = FONT_MAIN
    p2.font.size = Pt(18.5 if len(title) < 68 else 16.5)
    p2.font.bold = True
    p2.font.color.rgb = WHITE

    # Right Badge Pill
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(10.95), Inches(0.24), Inches(1.88), Inches(0.44))
    pill.fill.solid()
    pill.fill.fore_color.rgb = badge_bg
    _no_border(pill)
    ptf = pill.text_frame
    ptf.word_wrap = True
    ptf.vertical_anchor = MSO_ANCHOR.MIDDLE
    ptf.margin_left = ptf.margin_right = Inches(0.06)
    ptf.margin_top = ptf.margin_bottom = 0
    pp = ptf.paragraphs[0]
    pp.alignment = PP_ALIGN.CENTER
    pp.text = badge_text
    pp.font.name = FONT_MAIN
    pp.font.size = Pt(9.5)
    pp.font.bold = True
    pp.font.color.rgb = badge_fg


def add_footer(slide, slide_num, total=50, right_tag="Module 1: Intro to Analytics & CRISP-DM"):
    line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.50), Inches(7.13), Inches(12.333), Inches(0.015))
    line.fill.solid()
    line.fill.fore_color.rgb = BORDER
    _no_border(line)

    tb_l = slide.shapes.add_textbox(Inches(0.50), Inches(7.16), Inches(8.5), Inches(0.26))
    tfl = tb_l.text_frame
    tfl.margin_left = tfl.margin_top = tfl.margin_bottom = 0
    pl = tfl.paragraphs[0]
    pl.text = f"Visa × Apex National Bank  |  16-Hour Enterprise Analytics Program  •  {right_tag}"
    pl.font.name = FONT_MAIN
    pl.font.size = Pt(8.5)
    pl.font.color.rgb = MUTED

    tb_r = slide.shapes.add_textbox(Inches(10.8), Inches(7.16), Inches(2.033), Inches(0.26))
    tfr = tb_r.text_frame
    tfr.margin_right = tfr.margin_top = tfr.margin_bottom = 0
    pr = tfr.paragraphs[0]
    pr.alignment = PP_ALIGN.RIGHT
    pr.text = f"Slide {slide_num} of {total}"
    pr.font.name = FONT_MAIN
    pr.font.size = Pt(8.5)
    pr.font.bold = True
    pr.font.color.rgb = NAVY


def add_callout(slide, tag, body, style="gold", left=0.50, top=6.16, width=12.333, height=0.84):
    bg, accent, tag_color = CALLOUT_STYLES.get(style, CALLOUT_STYLES["gold"])
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = bg
    _set_border(box, accent, 0.75)

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.11), Inches(height))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    _no_border(strip)

    tb = slide.shapes.add_textbox(Inches(left + 0.22), Inches(top + 0.06), Inches(width - 0.34), Inches(height - 0.12))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p = tf.paragraphs[0]
    r1 = p.add_run()
    r1.text = f"{tag}:  "
    r1.font.name = FONT_MAIN
    r1.font.size = Pt(10.5)
    r1.font.bold = True
    r1.font.color.rgb = tag_color

    r2 = p.add_run()
    r2.text = body
    r2.font.name = FONT_MAIN
    r2.font.size = Pt(10.2 if len(body) < 220 else 9.5)
    r2.font.color.rgb = SLATE


def add_kpi_card(slide, left, top, width, height, label, value, sublabel, accent=NAVY, bg=NEUTRAL_BG, val_color=None):
    card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    _set_border(card, BORDER, 0.75)

    top_bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.08))
    top_bar.fill.solid()
    top_bar.fill.fore_color.rgb = accent
    _no_border(top_bar)

    tb = slide.shapes.add_textbox(Inches(left + 0.14), Inches(top + 0.14), Inches(width - 0.28), Inches(height - 0.20))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p0 = tf.paragraphs[0]
    p0.text = label.upper()
    p0.font.name = FONT_MAIN
    p0.font.size = Pt(8.5)
    p0.font.bold = True
    p0.font.color.rgb = MUTED
    p0.space_after = Pt(3)

    p1 = tf.add_paragraph()
    p1.text = value
    p1.font.name = FONT_MAIN
    p1.font.size = Pt(21 if len(value) <= 12 else (17 if len(value) <= 18 else 14.5))
    p1.font.bold = True
    p1.font.color.rgb = val_color if val_color else accent
    p1.space_after = Pt(3)

    p2 = tf.add_paragraph()
    p2.text = sublabel
    p2.font.name = FONT_MAIN
    p2.font.size = Pt(9.2)
    p2.font.color.rgb = SLATE


def add_panel_card(slide, left, top, width, height, title, items, accent=NAVY, bg=NEUTRAL_BG, title_color=None, body_size=10.5):
    card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = bg
    _set_border(card, BORDER, 0.75)

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(0.09), Inches(height))
    strip.fill.solid()
    strip.fill.fore_color.rgb = accent
    _no_border(strip)

    tb = slide.shapes.add_textbox(Inches(left + 0.18), Inches(top + 0.10), Inches(width - 0.28), Inches(height - 0.18))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

    p0 = tf.paragraphs[0]
    p0.text = str(title).replace("`", "")
    p0.font.name = FONT_MAIN
    p0.font.size = Pt(11.8)
    p0.font.bold = True
    p0.font.color.rgb = title_color if title_color else accent
    p0.space_after = Pt(5)

    for idx, item in enumerate(items):
        p = tf.add_paragraph()
        p.space_after = Pt(5)
        p.line_spacing = 1.12
        if isinstance(item, tuple):
            lead, rest = item
            r1 = p.add_run()
            r1.text = f"{str(lead).replace('`', '')} "
            r1.font.name = FONT_MAIN
            r1.font.size = Pt(body_size)
            r1.font.bold = True
            r1.font.color.rgb = NAVY_DARK if bg != RGBColor(0x22, 0x29, 0x7A) else GOLD
            r2 = p.add_run()
            r2.text = str(rest).replace("`", "")
            r2.font.name = FONT_MAIN
            r2.font.size = Pt(body_size)
            r2.font.color.rgb = SLATE if bg != RGBColor(0x22, 0x29, 0x7A) else WHITE
        else:
            p.text = str(item).replace("`", "")
            p.font.name = FONT_MAIN
            p.font.size = Pt(body_size)
            p.font.color.rgb = SLATE if bg != RGBColor(0x22, 0x29, 0x7A) else WHITE


def add_chevron_flow(slide, steps, left=0.50, top=1.20, total_w=12.333, height=1.55, gap=0.06):
    """steps: list of (step_tag, title, subtext, bg_rgb, text_rgb)"""
    n = len(steps)
    w = (total_w - gap * (n - 1)) / n
    for i, (tag, title, sub, bg_rgb, fg_rgb) in enumerate(steps):
        x = left + i * (w + gap)
        shp_type = MSO_SHAPE.PENTAGON if i == 0 else MSO_SHAPE.CHEVRON
        shp = slide.shapes.add_shape(shp_type, Inches(x), Inches(top), Inches(w), Inches(height))
        shp.fill.solid()
        shp.fill.fore_color.rgb = bg_rgb
        _no_border(shp)
        # Keep arrow tip compact (~14% of height-scaled width) so text sits safely on solid fill
        try:
            shp.adjustments[0] = 0.14
        except Exception:
            pass

        tip_in = height * 0.14 * (w / height) if i > 0 else 0.0
        pad_l = 0.14 if i == 0 else max(0.32, 0.14 + height * 0.16)
        pad_r = max(0.22, 0.12 + height * 0.14)
        tb = slide.shapes.add_textbox(Inches(x + pad_l), Inches(top + 0.10), Inches(w - pad_l - pad_r), Inches(height - 0.20))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0

        p0 = tf.paragraphs[0]
        p0.text = tag
        p0.font.name = FONT_MAIN
        p0.font.size = Pt(8.2)
        p0.font.bold = True
        p0.font.color.rgb = GOLD if bg_rgb == NAVY else fg_rgb
        p0.space_after = Pt(2)

        p1 = tf.add_paragraph()
        p1.text = title
        p1.font.name = FONT_MAIN
        p1.font.size = Pt(11.0 if n <= 5 else 9.8)
        p1.font.bold = True
        p1.font.color.rgb = fg_rgb
        p1.space_after = Pt(3)

        p2 = tf.add_paragraph()
        p2.text = sub
        p2.font.name = FONT_MAIN
        p2.font.size = Pt(8.6 if n <= 5 else 7.9)
        p2.font.color.rgb = fg_rgb


def add_fitted_picture(slide, img_path, left, top, box_w, box_h):
    from PIL import Image
    frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(box_w), Inches(box_h))
    frame.fill.solid()
    frame.fill.fore_color.rgb = WHITE
    _set_border(frame, BORDER, 0.85)

    pad = 0.08
    avail_w = box_w - 2 * pad
    avail_h = box_h - 2 * pad
    with Image.open(img_path) as im:
        iw, ih = im.size
    ratio = iw / ih
    if avail_w / avail_h > ratio:
        ph = avail_h
        pw = ph * ratio
    else:
        pw = avail_w
        ph = pw / ratio
    px = left + (box_w - pw) / 2
    py = top + (box_h - ph) / 2
    slide.shapes.add_picture(img_path, Inches(px), Inches(py), width=Inches(pw), height=Inches(ph))


def add_five_part_grid(slide, concept_name, what_txt, why_txt, how_txt, when_txt, visa_txt, top=1.16):
    w_box = 6.06
    h_box = 1.60
    gap_x = 0.21
    gap_y = 0.12
    specs = [
        ("1. PLAIN-ENGLISH DEFINITION (WHAT IT IS)", what_txt, NAVY, NEUTRAL_BG, 0.50, top),
        ("2. WHY IT MATTERS IN BANKING", why_txt, TEAL, NEUTRAL_BG, 0.50 + w_box + gap_x, top),
        ("3. STEP-BY-STEP MECHANICS & FORMULA", how_txt, NAVY_MID, NEUTRAL_BG, 0.50, top + h_box + gap_y),
        ("4. WHEN TO USE vs. WATCH OUT", when_txt, RED, RGBColor(0xFE, 0xF7, 0xF7), 0.50 + w_box + gap_x, top + h_box + gap_y),
    ]
    for hdr, content, acc, bg, lx, ty in specs:
        items = content if isinstance(content, list) else [content]
        add_panel_card(slide, lx, ty, w_box, h_box, hdr, items, accent=acc, bg=bg, body_size=9.7)

    y5 = top + 2 * h_box + 2 * gap_y
    h5 = 1.46
    card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.50), Inches(y5), Inches(12.333), Inches(h5))
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(0xEE, 0xF2, 0xFF)
    _set_border(card, NAVY, 1.0)

    strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.50), Inches(y5), Inches(0.14), Inches(h5))
    strip.fill.solid()
    strip.fill.fore_color.rgb = GOLD
    _no_border(strip)

    tb = slide.shapes.add_textbox(Inches(0.76), Inches(y5 + 0.08), Inches(11.95), Inches(h5 - 0.14))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p0 = tf.paragraphs[0]
    p0.text = f"5. WORKED VISA × APEX USE CASE — {concept_name.upper()}"
    p0.font.name = FONT_MAIN
    p0.font.size = Pt(10.5)
    p0.font.bold = True
    p0.font.color.rgb = NAVY
    p0.space_after = Pt(4)

    v_items = visa_txt if isinstance(visa_txt, list) else [visa_txt]
    for vi in v_items:
        p1 = tf.add_paragraph()
        p1.space_after = Pt(3)
        p1.line_spacing = 1.12
        if isinstance(vi, tuple):
            lead, rest = vi
            r1 = p1.add_run(); r1.text = f"{str(lead).replace('`', '')} "
            r1.font.name = FONT_MAIN; r1.font.size = Pt(9.8); r1.font.bold = True; r1.font.color.rgb = NAVY_DARK
            r2 = p1.add_run(); r2.text = str(rest).replace("`", "")
            r2.font.name = FONT_MAIN; r2.font.size = Pt(9.8); r2.font.color.rgb = SLATE
        else:
            p1.text = str(vi).replace("`", "")
            p1.font.name = FONT_MAIN; p1.font.size = Pt(9.8); p1.font.color.rgb = SLATE



def _set_cell_border(cell, border_color="CBD5E1", border_width="6350"):
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("a:lnL", "a:lnR", "a:lnT", "a:lnB"):
        for old in tcPr.findall(f"{{{tcPr.nsmap['a']}}}{tag.split(':')[1]}"):
            tcPr.remove(old)
        ln = OxmlElement(tag)
        ln.set("w", border_width)
        ln.set("cap", "flat")
        ln.set("cmpd", "sng")
        ln.set("algn", "ctr")
        solidFill = OxmlElement("a:solidFill")
        srgbClr = OxmlElement("a:srgbClr")
        srgbClr.set("val", border_color)
        solidFill.append(srgbClr)
        ln.append(solidFill)
        tcPr.append(ln)


def add_styled_table(slide, headers, rows, left=0.50, top=1.20, width=12.333, height=4.70,
                     col_widths=None, cell_fills=None, bold_rows=None, font_size=9.8, col_aligns=None):
    n_rows = len(rows) + 1
    n_cols = len(headers)
    table_shape = slide.shapes.add_table(n_rows, n_cols, Inches(left), Inches(top), Inches(width), Inches(height))
    table = table_shape.table

    if col_widths:
        for i, cw in enumerate(col_widths):
            table.columns[i].width = Inches(cw)

    for c_idx, h_text in enumerate(headers):
        cell = table.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = NAVY
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = cell.margin_right = Inches(0.08)
        cell.margin_top = cell.margin_bottom = Inches(0.05)
        _set_cell_border(cell, "1A1F71")
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = h_text
        p.alignment = col_aligns[c_idx] if col_aligns else PP_ALIGN.LEFT
        p.font.name = FONT_MAIN
        p.font.size = Pt(font_size)
        p.font.bold = True
        p.font.color.rgb = WHITE

    bold_rows = set(bold_rows or [])
    cell_fills = cell_fills or {}

    for r_idx, row in enumerate(rows):
        is_bold_row = r_idx in bold_rows
        default_bg = RGBColor(0xE2, 0xE8, 0xF0) if is_bold_row else (WHITE if r_idx % 2 == 0 else NEUTRAL_BG)
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx + 1, c_idx)
            bg_rgb, txt_rgb, force_bold = cell_fills.get((r_idx, c_idx), (default_bg, SLATE, is_bold_row))
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg_rgb
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = cell.margin_right = Inches(0.08)
            cell.margin_top = cell.margin_bottom = Inches(0.04)
            _set_cell_border(cell, "CBD5E1")
            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.text = str(val)
            p.alignment = col_aligns[c_idx] if col_aligns else PP_ALIGN.LEFT
            p.font.name = FONT_MAIN
            p.font.size = Pt(font_size)
            p.font.bold = bool(force_bold or c_idx == 0)
            p.font.color.rgb = txt_rgb
    return table_shape


def add_code_panel(slide, title, code_text, left, top, width, height, code_size=8.8):
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    box.fill.solid()
    box.fill.fore_color.rgb = DARK_TERM
    _set_border(box, NAVY_MID, 1.0)

    hdr = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(0.34))
    hdr.fill.solid()
    hdr.fill.fore_color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    _no_border(hdr)

    htb = slide.shapes.add_textbox(Inches(left + 0.14), Inches(top + 0.05), Inches(width - 0.28), Inches(0.28))
    htf = htb.text_frame
    htf.margin_left = htf.margin_top = 0
    hp = htf.paragraphs[0]
    hp.text = title
    hp.font.name = FONT_MAIN
    hp.font.size = Pt(9.0)
    hp.font.bold = True
    hp.font.color.rgb = GOLD

    tb = slide.shapes.add_textbox(Inches(left + 0.14), Inches(top + 0.42), Inches(width - 0.28), Inches(height - 0.50))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]
    p.text = code_text
    p.font.name = FONT_MONO
    p.font.size = Pt(code_size)
    p.font.color.rgb = RGBColor(0xE2, 0xE8, 0xF0)


def set_notes(slide, *parts):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    clean = lambda s: str(s).replace("`", "").strip()
    if len(parts) == 1:
        tf.text = clean(parts[0])
    else:
        tf.text = "\n\n".join(clean(p) for p in parts if str(p).strip())


def apply_notes(prs, notes_map):
    assert len(prs.slides) == 50, f"Expected 50 slides, got {len(prs.slides)}"
    assert set(notes_map.keys()) == set(range(1, 51)), "notes_map must map all slides 1..50"
    for idx, sl in enumerate(prs.slides, 1):
        entry = notes_map[idx]
        if isinstance(entry, tuple):
            title_hint, note_txt = entry
            all_txt = " ".join(shp.text_frame.text for shp in sl.shapes if shp.has_text_frame).lower()
            assert title_hint.lower() in all_txt, (
                f"Slide {idx} title hint '{title_hint}' not found in slide text: {all_txt[:180]}"
            )
        else:
            note_txt = entry
        set_notes(sl, note_txt)


def audit_speaker_note(txt, slide_idx=0):
    import re
    s = (txt or "").strip()
    if len(s) < 1000:
        return f"too short ({len(s)} < 1000 chars)"
    paras = [p.strip() for p in re.split(r"\n\s*\n", s) if p.strip()]
    if len(paras) < 4:
        return f"too few paragraphs ({len(paras)} < 4)"
    short_paras = [(i + 1, len(p)) for i, p in enumerate(paras) if len(p) < 150]
    if short_paras:
        return f"paragraph(s) too brief (<150 chars): {short_paras}"
    if s.startswith("["):
        return "starts with bracketed commentary header"
    bad_patterns = [
        r"\bSAY:", r"\bSHOW:", r"\bASK:",
        r"\bAsk:", r"\bAsk the\b", r"\bAsk learners\b", r"\bTell the room\b",
        r"\bPoint to\b", r"\bPoint directly\b", r"\bPoint straight\b", r"\bPoint out\b",
        r"\bHighlight\b", r"\bDisplay Figure\b", r"\bProject this\b", r"\bProject the\b",
        r"\bStop and project\b", r"\bWalk learners\b", r"\bWalk the room\b", r"\bWalk the 5-Part\b",
        r"\bWalk every team\b", r"\bDeliver the\b", r"\bRead the rules\b", r"\bHave two volunteers\b",
        r"\bHave learners\b", r"\bGive learners\b", r"\bSplit the room\b", r"\bCirculate\b",
        r"\bEnforce hard stops\b", r"\bKeep Slides\b", r"\bFacilitate a\b", r"\bUse Slides\b",
        r"\bNotice Motion\b", r"\.png\b", r"\bmslide\d+",
    ]
    for pat in bad_patterns:
        if re.search(pat, s):
            return f"contains forbidden stage-direction/asset marker matching {pat}"
    return None


def sanitize_and_audit_prs(prs):
    import re
    def _clean_str(s):
        if not s:
            return s
        s = s.replace("`", "")
        s = re.sub(r"\*\*([^\s*][^*]*?[^\s*]|[^\s*])\*\*", r"\1", s)
        return s

    for sl in prs.slides:
        for shp in sl.shapes:
            if shp.has_text_frame:
                for p in shp.text_frame.paragraphs:
                    for r in p.runs:
                        r.text = _clean_str(r.text)
            if shp.has_table:
                for row in shp.table.rows:
                    for cell in row.cells:
                        for p in cell.text_frame.paragraphs:
                            for r in p.runs:
                                r.text = _clean_str(r.text)
    assert len(prs.slides) == 50, f"Expected 50 slides, got {len(prs.slides)}"
    failures = []
    for i, sl in enumerate(prs.slides, 1):
        txt = sl.notes_slide.notes_text_frame.text.strip()
        err = audit_speaker_note(txt, i)
        if err:
            failures.append((i, err))
    assert not failures, f"Speaker notes failed quality audit: {failures[:5]}"


