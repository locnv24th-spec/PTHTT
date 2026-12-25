"""
Academic Word (.docx) formatting & XML helpers matching Vietnamese University
Thesis Standards (Times New Roman 13pt, line spacing 1.5, margins Left 3cm,
Top/Bottom/Right 2cm, formal double-border cover page, clickable internal TOC /
LOF / LOT bookmarks, AND 2-way clickable citation links <-> References!).
"""
from pathlib import Path
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
BACKUP_IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\3d07d984-d138-4128-ae3e-445b11e8600f\scratch\report_staging\images")

_bm_counter = 100

def reset_bookmarks():
    global _bm_counter
    _bm_counter = 100

def enable_update_fields_on_open(doc):
    """Tell Microsoft Word to automatically update all PAGEREF/TOC fields when opened."""
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings.append(uf)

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

def add_toc_entry(doc, text: str, bm_name: str, level: int = 0):
    """Academic TOC/LOF/LOT entry with clickable title + dot leader + clickable PAGEREF page number."""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(0.6 * level)
    p.paragraph_format.space_before = Pt(3 if level == 0 else 1)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.25

    # Right-aligned tab stop at 15.8 cm with dot leader
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "right")
    tab.set(qn("w:leader"), "dot")
    tab.set(qn("w:pos"), str(int(15.8 * 567)))  # 1 cm ≈ 567 twips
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
    sz_pt = 12.5 if level == 0 else (12 if level == 1 else 11.5)
    col = "000000" if level == 0 else "1E3A8A"

    # Run 1 (ONLY run inside w:hyperlink — NO nested fldChar inside hyperlink!)
    r1 = OxmlElement("w:r")
    r1.append(_make_rPr(is_bold=is_bold, sz_pt=sz_pt, col=col, underline=False))
    t1 = OxmlElement("w:t")
    t1.set(qn("xml:space"), "preserve")
    t1.text = text
    r1.append(t1)
    hl.append(r1)
    p._p.append(hl)

    # Sibling Run 2: tab (dot leader) OUTSIDE hyperlink
    r_tab = OxmlElement("w:r")
    r_tab.append(_make_rPr(is_bold=False, sz_pt=sz_pt, col="475569"))
    r_tab.append(OxmlElement("w:tab"))
    p._p.append(r_tab)

    # Sibling Run 3: PAGEREF \h field OUTSIDE hyperlink (natively clickable in Word/WPS)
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
    t_val = OxmlElement("w:t"); t_val.text = "•"
    r_val.append(t_val); p._p.append(r_val)

    r_fe = OxmlElement("w:r")
    r_fe.append(_make_rPr(is_bold=is_bold, sz_pt=sz_pt, col=col))
    fe = OxmlElement("w:fldChar"); fe.set(qn("w:fldCharType"), "end")
    r_fe.append(fe); p._p.append(r_fe)

    return p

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
    """Add formal academic double-line border around the cover page (matching university standard)."""
    sectPr = section._sectPr
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        '<w:top w:val="double" w:sz="12" w:space="24" w:color="000000"/>'
        '<w:bottom w:val="double" w:sz="12" w:space="24" w:color="000000"/>'
        '<w:left w:val="double" w:sz="12" w:space="24" w:color="000000"/>'
        '<w:right w:val="double" w:sz="12" w:space="24" w:color="000000"/>'
        '</w:pgBorders>'
    )
    sectPr.append(pgBorders)

def configure_header_footer(section):
    """Academic running header & footer with crisp thin rule matching BaoCaoPTTK_Mau_V2.pdf."""
    header = section.header
    hp = header.paragraphs[0]
    hp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    pPr = hp._p.get_or_add_pPr()
    pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="6" w:space="4" w:color="475569"/></w:pBdr>')
    pPr.append(pBdr)
    tabs = parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:pos="{int(16.0 * 567)}"/></w:tabs>')
    pPr.append(tabs)
    r1 = hp.add_run("Hệ sinh thái AutoVerse Atelier & Autonomous DMS")
    r1.font.name = "Times New Roman"; r1.font.size = Pt(10.5); r1.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    r2 = hp.add_run("\tGVHD: ThS. Ngô Văn Linh")
    r2.font.name = "Times New Roman"; r2.font.size = Pt(10.5); r2.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    fpPr = fp._p.get_or_add_pPr()
    fpBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:top w:val="single" w:sz="6" w:space="4" w:color="475569"/></w:pBdr>')
    fpPr.append(fpBdr)
    ftabs = parse_xml(f'<w:tabs {nsdecls("w")}><w:tab w:val="right" w:pos="{int(16.0 * 567)}"/></w:tabs>')
    fpPr.append(ftabs)
    rf1 = fp.add_run("SVTH: Nguyễn Võ Phước Lộc (MSSV: 2452010004 – Lớp 24TH)\t")
    rf1.font.name = "Times New Roman"; rf1.font.size = Pt(10.5); rf1.font.color.rgb = RGBColor(0x1E, 0x29, 0x3B)
    rf2 = fp.add_run()
    rf2.font.name = "Times New Roman"; rf2.font.size = Pt(10.5)
    f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin")
    ins = OxmlElement("w:instrText"); ins.set(qn("xml:space"), "preserve"); ins.text = " PAGE "
    fs = OxmlElement("w:fldChar"); fs.set(qn("w:fldCharType"), "separate")
    f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "end")
    rf2._r.append(f1); rf2._r.append(ins); rf2._r.append(fs); rf2._r.append(f2)

def add_word_toc_field(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("(Mẹo sử dụng: Giữ phím Ctrl + Click chuột trái vào bất kỳ dòng nào trong Mục lục để nhảy trực tiếp tới nội dung. Khi mở file trên Word, chọn Yes để tự động cập nhật số trang chính xác.)")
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
    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_before = Pt(8)
    p_cap.paragraph_format.space_after = Pt(4)
    add_bookmark(p_cap, bm_name)
    rc = p_cap.add_run(caption)
    rc.bold = True
    rc.italic = True
    rc.font.name = "Times New Roman"
    rc.font.size = Pt(11.5)
    rc.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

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
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(3)
    add_bookmark(p_img, bm_name)
    img_path = IMG_DIR / filename
    if not img_path.exists():
        img_path = BACKUP_IMG_DIR / filename
    p_img.add_run().add_picture(str(img_path), width=Inches(width_inches))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(10)
    rc = p_cap.add_run(caption + "\n")
    rc.bold = True
    rc.font.name = "Times New Roman"
    rc.font.size = Pt(11)
    rc.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    rs = p_cap.add_run(f"Nguồn: {source_text}")
    rs.italic = True
    rs.font.name = "Times New Roman"
    rs.font.size = Pt(10)
    rs.font.color.rgb = RGBColor(0x47, 0x55, 0x69)
    if cite_ref:
        p_cap.add_run(" ")
        add_internal_link(p_cap, f"[{cite_ref}]", f"ref_{cite_ref:02d}", bold=True, color="0369A1", size=10, underline=False)
