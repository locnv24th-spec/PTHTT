"""
Academic Word (.docx) formatting & XML helpers matching Vietnamese University
Thesis Standards (Times New Roman 13pt, line spacing 1.5, margins Left 3cm,
Top/Bottom/Right 2cm, formal double-border cover page, clickable internal TOC /
LOF / LOT bookmarks, AND 2-way clickable citation links <-> References!).
"""
import re
from pathlib import Path
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
BACKUP_IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\3d07d984-d138-4128-ae3e-445b11e8600f\scratch\report_staging\images")

_bm_counter = 100
_fig_seq = 0
_tbl_seq = 0

def reset_bookmarks():
    global _bm_counter, _fig_seq, _tbl_seq
    _bm_counter = 100
    _fig_seq = 0
    _tbl_seq = 0

def _to_roman(n: int) -> str:
    vals = [(1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
            (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
            (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]
    res = []
    for v, sym in vals:
        while n >= v:
            res.append(sym)
            n -= v
    return "".join(res)

def _append_seq_field(paragraph, seq_name: str, cached_num: int, bold=True, italic=False, size=11.5, color="000000"):
    """Insert a genuine Microsoft Word automatic SEQ field (e.g. { SEQ Hình \\* ARABIC })."""
    def _mk_rPr():
        rPr = OxmlElement("w:rPr")
        rf = OxmlElement("w:rFonts")
        rf.set(qn("w:ascii"), "Times New Roman")
        rf.set(qn("w:hAnsi"), "Times New Roman")
        rf.set(qn("w:cs"), "Times New Roman")
        rPr.append(rf)
        c = OxmlElement("w:color"); c.set(qn("w:val"), color); rPr.append(c)
        if bold: rPr.append(OxmlElement("w:b"))
        if italic: rPr.append(OxmlElement("w:i"))
        sz = OxmlElement("w:sz"); sz.set(qn("w:val"), str(int(size * 2))); rPr.append(sz)
        szCs = OxmlElement("w:szCs"); szCs.set(qn("w:val"), str(int(size * 2))); rPr.append(szCs)
        return rPr

    for kind, val in [
        ("fld", "begin"),
        ("ins", f" SEQ {seq_name} \\* ARABIC "),
        ("fld", "separate"),
        ("txt", str(cached_num)),
        ("fld", "end"),
    ]:
        r = OxmlElement("w:r")
        r.append(_mk_rPr())
        if kind == "fld":
            fc = OxmlElement("w:fldChar"); fc.set(qn("w:fldCharType"), val); r.append(fc)
        elif kind == "ins":
            ins = OxmlElement("w:instrText"); ins.set(qn("xml:space"), "preserve"); ins.text = val; r.append(ins)
        else:
            t = OxmlElement("w:t"); t.text = val; r.append(t)
        paragraph._p.append(r)

def enable_update_fields_on_open(doc):
    """Set modern Word format (exit Compatibility Mode). Do NOT set updateFields=true
    so Word keeps pre-calculated exact page numbers instead of prompting or resetting to 1."""
    settings = doc.settings.element
    for old_uf in list(settings.findall(qn("w:updateFields"))):
        settings.remove(old_uf)
    compat = settings.find(qn("w:compat"))
    if compat is None:
        compat = OxmlElement("w:compat")
        settings.append(compat)
    # Remove old compatibilityMode if any, set to 15 (Word 2013+/365)
    for cs in list(compat.findall(qn("w:compatSetting"))):
        if cs.get(qn("w:name")) == "compatibilityMode":
            compat.remove(cs)
    cs = OxmlElement("w:compatSetting")
    cs.set(qn("w:name"), "compatibilityMode")
    cs.set(qn("w:uri"), "http://schemas.microsoft.com/office/word")
    cs.set(qn("w:val"), "15")
    compat.append(cs)

def add_bookmark(paragraph, bm_name: str):
    """Insert valid OOXML bookmarkStart strictly AFTER w:pPr so Word/WPS jumps reliably."""
    global _bm_counter
    bid = str(_bm_counter)
    _bm_counter += 1
    s = OxmlElement("w:bookmarkStart")
    s.set(qn("w:id"), bid)
    s.set(qn("w:name"), bm_name)
    e = OxmlElement("w:bookmarkEnd")
    e.set(qn("w:id"), bid)
    p = paragraph._p
    pPr = p.find(qn("w:pPr"))
    if pPr is not None:
        insert_idx = list(p).index(pPr) + 1
    else:
        insert_idx = 0
    p.insert(insert_idx, s)
    p.append(e)

def add_toc_entry(doc, text: str, bm_name: str, level: int = 0, page_num: str = ""):
    """Academic TOC/LOF/LOT entry with clickable title + clean dot leader + PAGEREF page number."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.55 * level)
    p.paragraph_format.right_indent = Cm(0.2)
    p.paragraph_format.space_before = Pt(2.5 if level == 0 else 1)
    p.paragraph_format.space_after = Pt(1.5)
    p.paragraph_format.line_spacing = 1.2

    # Right-aligned tab stop at 15.8 cm (A4 21cm - 3cm left - 2cm right = 16.0cm printable width)
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "right")
    tab.set(qn("w:leader"), "dot")
    tab.set(qn("w:pos"), str(int(15.8 * 567)))
    tabs.append(tab)
    pPr.append(tabs)

    hl = OxmlElement("w:hyperlink")
    hl.set(qn("w:anchor"), bm_name)
    hl.set(qn("w:history"), "1")
    hl.set(qn("w:tooltip"), "Giữ Ctrl + Click để chuyển tới nội dung")

    def _make_rPr(is_bold=False, sz_pt=12, col="000000", underline=False):
        rPr = OxmlElement("w:rPr")
        rf = OxmlElement("w:rFonts")
        rf.set(qn("w:ascii"), "Times New Roman")
        rf.set(qn("w:hAnsi"), "Times New Roman")
        rf.set(qn("w:cs"), "Times New Roman")
        rPr.append(rf)
        c = OxmlElement("w:color")
        c.set(qn("w:val"), col)
        rPr.append(c)
        if is_bold:
            rPr.append(OxmlElement("w:b"))
        if underline:
            u = OxmlElement("w:u")
            u.set(qn("w:val"), "single")
            rPr.append(u)
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(int(sz_pt * 2)))
        rPr.append(sz)
        szCs = OxmlElement("w:szCs")
        szCs.set(qn("w:val"), str(int(sz_pt * 2)))
        rPr.append(szCs)
        return rPr

    is_bold = (level == 0)
    sz_pt = 12 if level == 0 else (11.5 if level == 1 else 11)
    col = "000000" if level == 0 else "1E3A8A"

    # Full untruncated title (never abbreviate with ...)
    display_text = text

    # Run 1 (ONLY run inside w:hyperlink — NO nested fldChar inside hyperlink!)
    r1 = OxmlElement("w:r")
    r1.append(_make_rPr(is_bold=is_bold, sz_pt=sz_pt, col=col, underline=False))
    t1 = OxmlElement("w:t")
    t1.set(qn("xml:space"), "preserve")
    t1.text = display_text
    r1.append(t1)
    hl.append(r1)
    p._p.append(hl)

    # Sibling Run 2: tab (dot leader) OUTSIDE hyperlink
    r_tab = OxmlElement("w:r")
    r_tab.append(_make_rPr(is_bold=False, sz_pt=sz_pt, col="475569"))
    r_tab.append(OxmlElement("w:tab"))
    p._p.append(r_tab)

    # Sibling Run 3: PAGEREF \h field OUTSIDE hyperlink (natively clickable in Word)
    r_fb = OxmlElement("w:r")
    r_fb.append(_make_rPr(is_bold=is_bold, sz_pt=sz_pt, col=col))
    fb = OxmlElement("w:fldChar"); fb.set(qn("w:fldCharType"), "begin")
    r_fb.append(fb); p._p.append(r_fb)

    r_ins = OxmlElement("w:r")
    r_ins.append(_make_rPr(is_bold=is_bold, sz_pt=sz_pt, col=col))
    ins = OxmlElement("w:instrText"); ins.set(qn("xml:space"), "preserve")
    ins.text = f" PAGEREF {bm_name} \\h "
    r_ins.append(ins); p._p.append(r_ins)

    r_fs = OxmlElement("w:r")
    r_fs.append(_make_rPr(is_bold=is_bold, sz_pt=sz_pt, col=col))
    fs = OxmlElement("w:fldChar"); fs.set(qn("w:fldCharType"), "separate")
    r_fs.append(fs); p._p.append(r_fs)

    r_val = OxmlElement("w:r")
    r_val.append(_make_rPr(is_bold=is_bold, sz_pt=sz_pt, col=col))
    t_val = OxmlElement("w:t")
    t_val.text = str(page_num) if page_num else "1"
    r_val.append(t_val); p._p.append(r_val)

    r_fe = OxmlElement("w:r")
    r_fe.append(_make_rPr(is_bold=is_bold, sz_pt=sz_pt, col=col))
    fe = OxmlElement("w:fldChar"); fe.set(qn("w:fldCharType"), "end")
    r_fe.append(fe); p._p.append(r_fe)

    return p


def populate_estimated_pagerefs(doc):
    """Walk body XML elements to compute accurate A4 page numbers for every bookmark
    and patch the cached PAGEREF display text in-place so TOC/LOF/LOT show real page numbers immediately."""
    W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
    WP = "{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}"
    body = doc.element.body

    # A4 printable height: 29.7cm - 4.0cm = 25.7cm (~728 pt)
    # Track 3 sections:
    #   sect_idx == 0: Cover + Inner Cover (unnumbered)
    #   sect_idx == 1: Loi cam on .. Loi mo dau (lowerRoman starting at i)
    #   sect_idx == 2+: Chuong 1 .. Tai lieu tham khao (decimal starting at 1)
    PAGE_H_PT = 720.0
    sect_idx = 0
    cur_page = 1
    cur_y = 0.0
    bm_pages = {}

    def _fmt_page(s_idx: int, p_num: int) -> str:
        if s_idx == 1:
            return _to_roman(p_num)
        return str(p_num)

    for child in body:
        tag = child.tag
        if tag == W + "p":
            # Check section break inside pPr -> starts new section & resets page numbering
            pPr = child.find(W + "pPr")
            has_sect_break = pPr is not None and pPr.find(W + "sectPr") is not None
            has_page_break = any(
                br.get(W + "type") == "page" for br in child.iter(W + "br")
            )
            if has_page_break:
                cur_page += 1
                cur_y = 0.0

            # Estimate height of this paragraph
            txt = "".join(t.text or "" for t in child.iter(W + "t"))
            img_h = 0.0
            for ext in child.iter(WP + "extent"):
                cy = ext.get("cy")
                if cy and cy.isdigit():
                    img_h += int(cy) / 12700.0 + 18.0

            if img_h > 0:
                h_pt = img_h
            else:
                pStyle = pPr.find(W + "pStyle") if pPr is not None else None
                style_val = pStyle.get(W + "val") if pStyle is not None else ""
                if style_val == "Heading1":
                    lines = max(1, (len(txt) + 54) // 55)
                    h_pt = lines * 22.0 + 24.0
                elif style_val == "Heading2":
                    lines = max(1, (len(txt) + 64) // 65)
                    h_pt = lines * 20.0 + 18.0
                elif style_val in ("Heading3", "Heading4"):
                    lines = max(1, (len(txt) + 74) // 75)
                    h_pt = lines * 18.5 + 13.0
                else:
                    lines = max(1, (len(txt) + 84) // 85)
                    h_pt = lines * 19.5 + 6.0

            if cur_y + h_pt > PAGE_H_PT and cur_y > 40.0:
                cur_page += 1
                cur_y = 0.0

            for bm in child.findall(W + "bookmarkStart"):
                name = bm.get(W + "name")
                if name and name not in bm_pages:
                    bm_pages[name] = _fmt_page(sect_idx, cur_page)

            cur_y += h_pt

            if has_sect_break:
                sect_idx += 1
                cur_page = 1
                cur_y = 0.0

        elif tag == W + "tbl":
            rows = child.findall(W + "tr")
            for tr in rows:
                max_lines = 1
                for tc in tr.findall(W + "tc"):
                    cell_txt = "".join(t.text or "" for t in tc.iter(W + "t"))
                    max_lines = max(max_lines, max(1, (len(cell_txt) + 34) // 35))
                row_h = max_lines * 14.5 + 8.0
                if cur_y + row_h > PAGE_H_PT and cur_y > 40.0:
                    cur_page += 1
                    cur_y = 0.0
                cur_y += row_h
            cur_y += 10.0

    # Patch every PAGEREF cached display value with the computed page number
    patched = 0
    for p in body.iter(W + "p"):
        runs = list(p.findall(W + "r"))
        for idx, r in enumerate(runs):
            ins = r.find(W + "instrText")
            if ins is not None and ins.text and "PAGEREF" in ins.text:
                parts = ins.text.strip().split()
                if len(parts) >= 2:
                    bm = parts[1]
                    if bm in bm_pages:
                        # Find the text run right after separate fldChar
                        for j in range(idx + 1, min(idx + 5, len(runs))):
                            t_el = runs[j].find(W + "t")
                            if t_el is not None:
                                t_el.text = str(bm_pages[bm])
                                patched += 1
                                break
    return cur_page, patched

def add_internal_link(paragraph, text: str, bm_name: str, bold=False, italic=False, color="1D4ED8", size=12, underline=True):
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("w:anchor"), bm_name)
    hl.set(qn("w:history"), "1")
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rf = OxmlElement("w:rFonts")
    rf.set(qn("w:ascii"), "Times New Roman")
    rf.set(qn("w:hAnsi"), "Times New Roman")
    rPr.append(rf)
    c = OxmlElement("w:color")
    c.set(qn("w:val"), color)
    rPr.append(c)
    if bold:
        rPr.append(OxmlElement("w:b"))
    if italic:
        rPr.append(OxmlElement("w:i"))
    if underline:
        u = OxmlElement("w:u")
        u.set(qn("w:val"), "single")
        rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rPr.append(sz)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hl.append(run)
    paragraph._p.append(hl)

def add_external_link(paragraph, text: str, url: str, color="0369A1", size=12):
    r_id = paragraph.part.relate_to(
        url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True
    )
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rf = OxmlElement("w:rFonts")
    rf.set(qn("w:ascii"), "Times New Roman")
    rf.set(qn("w:hAnsi"), "Times New Roman")
    rPr.append(rf)
    c = OxmlElement("w:color")
    c.set(qn("w:val"), color)
    rPr.append(c)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size * 2)))
    rPr.append(sz)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hl.append(run)
    paragraph._p.append(hl)

def add_page_border_to_section(section):
    """Add exact DLA cover page border (single solid black 18/8 pt, firstPage ONLY)."""
    sectPr = section._sectPr
    for old in list(sectPr.findall(qn("w:pgBorders"))):
        sectPr.remove(old)
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:display="firstPage" w:offsetFrom="page">'
        '<w:top w:val="single" w:sz="18" w:space="24" w:color="000000"/>'
        '<w:bottom w:val="single" w:sz="18" w:space="24" w:color="000000"/>'
        '<w:left w:val="single" w:sz="18" w:space="24" w:color="000000"/>'
        '<w:right w:val="single" w:sz="18" w:space="24" w:color="000000"/>'
        '</w:pgBorders>'
    )
    sectPr.append(pgBorders)

def remove_page_border_from_section(section):
    """Ensure body sections NEVER inherit the cover page border."""
    sectPr = section._sectPr
    for old in list(sectPr.findall(qn("w:pgBorders"))):
        sectPr.remove(old)

def clear_header_footer(section):
    """Completely empty header and footer (for Cover Page & Inner Cover Page)."""
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    section.header.paragraphs[0].text = ""
    section.footer.paragraphs[0].text = ""

def configure_header_footer(section, num_fmt: str = "decimal", start_at: int = 1):
    """Clean academic layout: EMPTY header, ONLY centered page number in footer,
    supporting lowerRoman (i, ii, iii...) for front matter and decimal (1, 2, 3...) from Ch 1."""
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    header = section.header
    hp = header.paragraphs[0]
    hp.text = ""

    # Set w:pgNumType on this section (lowerRoman or decimal, restarting at start_at)
    sectPr = section._sectPr
    for old in list(sectPr.findall(qn("w:pgNumType"))):
        sectPr.remove(old)
    pgNumType = OxmlElement("w:pgNumType")
    pgNumType.set(qn("w:fmt"), num_fmt)
    pgNumType.set(qn("w:start"), str(start_at))
    sectPr.append(pgNumType)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.text = ""
    fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rf = fp.add_run()
    rf.font.name = "Times New Roman"
    rf.font.size = Pt(11.5)
    rf.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    ins = OxmlElement("w:instrText"); ins.set(qn("xml:space"), "preserve"); ins.text = " PAGE "
    fs = OxmlElement("w:fldChar"); fs.set(qn("w:fldCharType"), "separate")
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    rf._r.append(f1); rf._r.append(ins); rf._r.append(fs); rf._r.append(f2)

def add_word_toc_field(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("(Mẹo sử dụng: Giữ phím Ctrl + Click chuột trái vào bất kỳ dòng nào trong Mục lục để nhảy trực tiếp tới nội dung.)")
    r.italic = True
    r.font.name = "Times New Roman"
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(0x47, 0x55, 0x69)

def add_h1(doc, text, bm_name):
    p = doc.add_heading(text, level=1)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(14)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.35
    add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p

def add_h2(doc, text, bm_name):
    p = doc.add_heading(text, level=2)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.35
    add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p

def add_h3(doc, text, bm_name):
    p = doc.add_heading(text, level=3)
    p.paragraph_format.space_before = Pt(9)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.3
    add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p

def add_h4(doc, text, bm_name=None):
    p = doc.add_heading(text, level=4)
    p.paragraph_format.space_before = Pt(7)
    p.paragraph_format.space_after = Pt(3)
    if bm_name:
        add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.italic = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p

def add_para(doc, text, bold_prefix=None, bullet=False, citations=None, first_line_indent=True):
    """Academic body paragraph (Times New Roman 13pt, pure black, 1.5 line spacing) with clickable [n] citations."""
    p = doc.add_paragraph(style="List Bullet" if bullet else None)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(6)
    if not bullet:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        if first_line_indent:
            p.paragraph_format.first_line_indent = Cm(1.0)
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(13)
        rb.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    if citations:
        for cid in citations:
            sp = p.add_run(" ")
            sp.font.name = "Times New Roman"; sp.font.size = Pt(13)
            add_internal_link(p, f"[{cid}]", f"ref_{cid:02d}", bold=True, color="0369A1", size=11.5, underline=False)
    return p

def style_academic_table(table, col_widths=None, header_bg="1E3A8A"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="94A3B8"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="94A3B8"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders>'
    )
    table._tbl.tblPr.append(borders)
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if col_widths and c_idx < len(col_widths):
                cell.width = Inches(col_widths[c_idx])
            tcPr = cell._tc.get_or_add_tcPr()
            if r_idx == 0:
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{header_bg}"/>'))
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(4)
                    p.paragraph_format.space_after = Pt(4)
                    p.paragraph_format.line_spacing = 1.15
                    for r in p.runs:
                        r.bold = True
                        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(11)
            else:
                if r_idx % 2 == 0:
                    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>'))
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(3)
                    p.paragraph_format.space_after = Pt(3)
                    p.paragraph_format.line_spacing = 1.15
                    for r in p.runs:
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(10.5)

def add_table(doc, headers, rows, caption, bm_name, col_widths=None):
    """Add academic table with automatic Word SEQ numbering: Bảng { SEQ Bảng \\* ARABIC }: ..."""
    global _tbl_seq
    _tbl_seq += 1
    clean_cap = re.sub(r"^Bảng\s+[\d\.]+\s*:\s*", "", caption.strip())

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(8)
    p_cap.paragraph_format.space_after = Pt(4)
    p_cap.paragraph_format.keep_with_next = True
    add_bookmark(p_cap, bm_name)

    r_pre = p_cap.add_run("Bảng ")
    r_pre.bold = True; r_pre.italic = True; r_pre.font.name = "Times New Roman"; r_pre.font.size = Pt(11.5)
    r_pre.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    _append_seq_field(p_cap, "Bảng", _tbl_seq, bold=True, italic=True, size=11.5, color="000000")
    rc = p_cap.add_run(f": {clean_cap}")
    rc.bold = True; rc.italic = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(11.5)
    rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    for i, h in enumerate(headers):
        tbl.rows[0].cells[i].text = h
    for r_i, row_data in enumerate(rows, start=1):
        for c_i, val in enumerate(row_data):
            tbl.rows[r_i].cells[c_i].text = str(val)
    style_academic_table(tbl, col_widths=col_widths)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)

def add_figure(doc, filename, caption, source_text, bm_name, width_inches=6.2, cite_ref=None):
    """Add academic figure with automatic Word SEQ numbering: Hình { SEQ Hình \\* ARABIC }: ..."""
    global _fig_seq
    _fig_seq += 1
    clean_cap = re.sub(r"^Hình\s+[\d\.]+\s*:\s*", "", caption.strip())

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    add_bookmark(p_img, bm_name)
    img_path = IMG_DIR / filename
    if not img_path.exists():
        img_path = BACKUP_IMG_DIR / filename
    p_img.add_run().add_picture(str(img_path), width=Inches(width_inches))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(10)

    r_pre = p_cap.add_run("Hình ")
    r_pre.bold = True; r_pre.font.name = "Times New Roman"; r_pre.font.size = Pt(11)
    r_pre.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    _append_seq_field(p_cap, "Hình", _fig_seq, bold=True, italic=False, size=11, color="000000")
    rc = p_cap.add_run(f": {clean_cap}\n")
    rc.bold = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(11)
    rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    rs = p_cap.add_run(f"Nguồn: {source_text}")
    rs.italic = True; rs.font.name = "Times New Roman"; rs.font.size = Pt(10)
    rs.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    if cite_ref:
        p_cap.add_run(" ")
        add_internal_link(p_cap, f"[{cite_ref}]", f"ref_{cite_ref:02d}", bold=True, color="0369A1", size=10, underline=False)
