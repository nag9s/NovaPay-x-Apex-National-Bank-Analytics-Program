import os
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

NAVY_HEX = "1A1F71"
NAVY_DARK_HEX = "111552"
TEAL_HEX = "008080"
GOLD_HEX = "D97706"
VISA_GOLD_HEX = "F7B600"
RED_HEX = "C0392B"
SLATE_HEX = "334155"
MUTED_HEX = "64748B"
BORDER_HEX = "CBD5E1"
ZEBRA_HEX = "F4F6F9"

RGB_NAVY = RGBColor(0x1A, 0x1F, 0x71)
RGB_NAVY_DARK = RGBColor(0x11, 0x15, 0x52)
RGB_TEAL = RGBColor(0x00, 0x80, 0x80)
RGB_GOLD_DARK = RGBColor(0x9A, 0x5B, 0x00)
RGB_RED = RGBColor(0xC0, 0x39, 0x2B)
RGB_SLATE = RGBColor(0x33, 0x41, 0x55)
RGB_MUTED = RGBColor(0x64, 0x74, 0x8B)
RGB_WHITE = RGBColor(0xFF, 0xFF, 0xFF)

FONT_FAMILY = "Calibri"


def set_page_margins(doc, top=0.65, bottom=0.65, left=0.68, right=0.68):
    for sec in doc.sections:
        sec.top_margin = Inches(top)
        sec.bottom_margin = Inches(bottom)
        sec.left_margin = Inches(left)
        sec.right_margin = Inches(right)


_TCPR_ORDER = [
    "tcW", "gridSpan", "hMerge", "vMerge", "tcBorders", "shd",
    "noWrap", "tcMar", "textDirection", "tcFitText", "vAlign",
]


def _insert_tcpr_ordered(tcPr, elem):
    tag_name = elem.tag.split("}")[-1]
    for old in tcPr.xpath(f"./w:{tag_name}"):
        tcPr.remove(old)
    idx = _TCPR_ORDER.index(tag_name) if tag_name in _TCPR_ORDER else len(_TCPR_ORDER)
    for child in list(tcPr):
        c_tag = child.tag.split("}")[-1]
        c_idx = _TCPR_ORDER.index(c_tag) if c_tag in _TCPR_ORDER else len(_TCPR_ORDER)
        if c_idx > idx:
            child.addprevious(elem)
            return
    tcPr.append(elem)


def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    _insert_tcpr_ordered(tcPr, shd)


def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for side, val in [("top", top), ("left", left), ("bottom", bottom), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    _insert_tcpr_ordered(tcPr, tcMar)


def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = OxmlElement("w:tcBorders")
    for side, spec in [("top", top), ("left", left), ("bottom", bottom), ("right", right)]:
        node = OxmlElement(f"w:{side}")
        if spec is None:
            node.set(qn("w:val"), "nil")
        else:
            sz, color_hex = spec
            node.set(qn("w:val"), "single")
            node.set(qn("w:sz"), str(sz))
            node.set(qn("w:space"), "0")
            node.set(qn("w:color"), color_hex)
        tcBorders.append(node)
    _insert_tcpr_ordered(tcPr, tcBorders)


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    if not trPr.xpath("./w:cantSplit"):
        trPr.append(OxmlElement("w:cantSplit"))


def set_row_header(row):
    trPr = row._tr.get_or_add_trPr()
    if not trPr.xpath("./w:tblHeader"):
        trPr.append(OxmlElement("w:tblHeader"))


def format_run(run, font_name=FONT_FAMILY, size=10.0, bold=False, italic=False, color=RGB_SLATE):
    run.font.name = font_name
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color


def add_section_heading(doc, text, space_before=14, space_after=4, size=13.5, color=RGB_NAVY):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text)
    format_run(r, size=size, bold=True, color=color)
    # Subtle thin bottom rule on headings
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="2" w:color="CBD5E1"/></w:pBdr>')
    p._p.get_or_add_pPr().append(pBdr)
    return p


def add_chapter_banner(doc, kicker, title, subtitle=None, bg_hex=NAVY_HEX):
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(7.14)
    set_cell_shading(cell, bg_hex)
    set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
    set_cell_borders(cell, bottom=(18, VISA_GOLD_HEX))
    set_row_cant_split(tbl.rows[0])

    p0 = cell.paragraphs[0]
    p0.paragraph_format.space_before = Pt(0)
    p0.paragraph_format.space_after = Pt(2)
    rk = p0.add_run(kicker.upper())
    format_run(rk, size=8.5, bold=True, color=RGBColor(0xF7, 0xB6, 0x00))

    p1 = cell.add_paragraph()
    p1.paragraph_format.space_before = Pt(0)
    p1.paragraph_format.space_after = Pt(2 if subtitle else 0)
    rt = p1.add_run(title)
    format_run(rt, size=14.0, bold=True, color=RGB_WHITE)

    if subtitle:
        p2 = cell.add_paragraph()
        p2.paragraph_format.space_before = Pt(0)
        p2.paragraph_format.space_after = Pt(0)
        rs = p2.add_run(subtitle)
        format_run(rs, size=9.5, color=RGBColor(0xE2, 0xE8, 0xF0))

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)
    return tbl


def add_body_para(doc, text, bold_prefix=None, space_before=2, space_after=5, size=10.0, color=RGB_SLATE):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.15
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        format_run(rb, size=size, bold=True, color=RGB_NAVY_DARK)
    r = p.add_run(text)
    format_run(r, size=size, color=color)
    return p


def add_bullet(doc, lead, body, size=9.8):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.22)
    p.paragraph_format.first_line_indent = Inches(-0.14)
    p.paragraph_format.space_before = Pt(1.5)
    p.paragraph_format.space_after = Pt(3.5)
    p.paragraph_format.line_spacing = 1.14
    rb = p.add_run("▪  " + (lead + " " if lead else ""))
    format_run(rb, size=size, bold=True, color=RGB_NAVY)
    rt = p.add_run(body)
    format_run(rt, size=size, color=RGB_SLATE)
    return p


def add_callout_box(doc, label, body_text, style="navy"):
    styles = {
        "navy": ("EFF6FF", NAVY_HEX, RGB_NAVY),
        "gold": ("FFFBEB", GOLD_HEX, RGB_GOLD_DARK),
        "red": ("FEF2F2", RED_HEX, RGB_RED),
        "teal": ("F0FDFA", TEAL_HEX, RGB_TEAL),
    }
    bg_hex, accent_hex, lbl_rgb = styles.get(style, styles["navy"])
    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = tbl.cell(0, 0)
    cell.width = Inches(7.14)
    set_cell_shading(cell, bg_hex)
    set_cell_margins(cell, top=115, bottom=115, left=180, right=160)
    set_cell_borders(
        cell,
        top=(4, BORDER_HEX),
        bottom=(4, BORDER_HEX),
        right=(4, BORDER_HEX),
        left=(24, accent_hex),
    )
    set_row_cant_split(tbl.rows[0])

    p = cell.paragraphs[0]
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.15
    rl = p.add_run(label.upper())
    format_run(rl, size=9.0, bold=True, color=lbl_rgb)

    p2 = cell.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)
    p2.paragraph_format.line_spacing = 1.16
    rb = p2.add_run(body_text)
    format_run(rb, size=9.6, color=RGB_SLATE)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)
    return tbl


def add_styled_table(doc, headers, rows, col_widths=None, highlights=None, font_size=9.0):
    """
    highlights: dict of (row_idx, col_idx) -> (bg_hex, text_rgb, is_bold)
    """
    highlights = highlights or {}
    tbl = doc.add_table(rows=len(rows) + 1, cols=len(headers))
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Header row
    hdr_row = tbl.rows[0]
    set_row_header(hdr_row)
    set_row_cant_split(hdr_row)
    for c_i, h_txt in enumerate(headers):
        cell = hdr_row.cells[c_i]
        if col_widths and c_i < len(col_widths):
            cell.width = Inches(col_widths[c_i])
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        set_cell_shading(cell, NAVY_HEX)
        set_cell_margins(cell, top=95, bottom=95, left=110, right=110)
        set_cell_borders(cell, top=(8, NAVY_HEX), bottom=(12, VISA_GOLD_HEX), left=None, right=None)
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_txt)
        format_run(r, size=font_size, bold=True, color=RGB_WHITE)

    # Data rows
    for r_i, r_vals in enumerate(rows):
        row = tbl.rows[r_i + 1]
        set_row_cant_split(row)
        default_bg = "FFFFFF" if r_i % 2 == 0 else ZEBRA_HEX
        for c_i, val in enumerate(r_vals):
            cell = row.cells[c_i]
            if col_widths and c_i < len(col_widths):
                cell.width = Inches(col_widths[c_i])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            bg_hex, txt_rgb, is_bold = highlights.get((r_i, c_i), (default_bg, RGB_SLATE, c_i == 0))
            set_cell_shading(cell, bg_hex)
            set_cell_margins(cell, top=80, bottom=80, left=110, right=110)
            b_bot = (8, NAVY_HEX) if r_i == len(rows) - 1 else (4, "E2E8F0")
            set_cell_borders(cell, top=(4, "E2E8F0"), bottom=b_bot, left=None, right=None)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.12
            r = p.add_run(str(val))
            format_run(r, size=font_size, bold=is_bold, color=txt_rgb)

    sp = doc.add_paragraph()
    sp.paragraph_format.space_before = Pt(0)
    sp.paragraph_format.space_after = Pt(4)
    return tbl


def add_figure(doc, img_path, caption, width_in=6.85):
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(4)
    p_img.paragraph_format.space_after = Pt(2)
    p_img.paragraph_format.keep_with_next = True
    run = p_img.add_run()
    run.add_picture(img_path, width=Inches(width_in))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(0)
    p_cap.paragraph_format.space_after = Pt(7)
    rc = p_cap.add_run(caption)
    format_run(rc, size=8.8, italic=True, color=RGB_MUTED)


def restyle_existing_callout_table(tbl, style="navy"):
    styles = {
        "navy": ("EFF6FF", NAVY_HEX, RGB_NAVY),
        "gold": ("FFFBEB", GOLD_HEX, RGB_GOLD_DARK),
        "red": ("FEF2F2", RED_HEX, RGB_RED),
        "teal": ("F0FDFA", TEAL_HEX, RGB_TEAL),
    }
    bg_hex, accent_hex, lbl_rgb = styles.get(style, styles["navy"])
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_row_cant_split(tbl.rows[0])
    cell = tbl.cell(0, 0)
    cell.width = Inches(7.14)
    set_cell_shading(cell, bg_hex)
    set_cell_margins(cell, top=115, bottom=115, left=180, right=160)
    set_cell_borders(
        cell,
        top=(4, BORDER_HEX),
        bottom=(4, BORDER_HEX),
        right=(4, BORDER_HEX),
        left=(24, accent_hex),
    )
    if cell.paragraphs and cell.paragraphs[0].runs:
        for r in cell.paragraphs[0].runs:
            r.font.color.rgb = lbl_rgb
            r.bold = True


def restyle_existing_data_table(tbl, header_bg=NAVY_HEX, highlights=None):
    highlights = highlights or {}
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    n_rows = len(tbl.rows)
    for r_i, row in enumerate(tbl.rows):
        set_row_cant_split(row)
        if r_i == 0:
            set_row_header(row)
        for c_i, cell in enumerate(row.cells):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            set_cell_margins(cell, top=80, bottom=80, left=105, right=105)
            if r_i == 0:
                set_cell_shading(cell, header_bg)
                set_cell_borders(cell, top=(8, header_bg), bottom=(12, VISA_GOLD_HEX), left=None, right=None)
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.name = FONT_FAMILY
                        r.font.color.rgb = RGB_WHITE
                        r.bold = True
            else:
                default_bg = "FFFFFF" if (r_i - 1) % 2 == 0 else ZEBRA_HEX
                b_bot = (8, NAVY_HEX) if r_i == n_rows - 1 else (4, "E2E8F0")
                set_cell_borders(cell, top=(4, "E2E8F0"), bottom=b_bot, left=None, right=None)
                if (r_i - 1, c_i) in highlights:
                    bg_h, txt_rgb, is_b = highlights[(r_i - 1, c_i)]
                    set_cell_shading(cell, bg_h)
                    for p in cell.paragraphs:
                        for r in p.runs:
                            r.font.name = FONT_FAMILY
                            r.font.color.rgb = txt_rgb
                            r.bold = is_b
                else:
                    set_cell_shading(cell, default_bg)
                    for p in cell.paragraphs:
                        for r in p.runs:
                            r.font.name = FONT_FAMILY


def set_header_footer(doc, left_header, footer_text):
    for sec in doc.sections:
        if sec.header.paragraphs:
            hp = sec.header.paragraphs[0]
            hp.text = left_header
            for r in hp.runs:
                format_run(r, size=8.0, bold=False, color=RGB_MUTED)
        if sec.footer.paragraphs:
            fp = sec.footer.paragraphs[0]
            fp.text = footer_text
            for r in fp.runs:
                format_run(r, size=8.0, bold=False, color=RGB_MUTED)
