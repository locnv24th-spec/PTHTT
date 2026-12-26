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
from docx.enum.section import WD_SECTION, WD_ORIENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
BACKUP_IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\3d07d984-d138-4128-ae3e-445b11e8600f\scratch\report_staging\images")

_bm_counter = 100
_cur_chapter = 1
_fig_ch_seq = {1: 0, 2: 0}
_tbl_ch_seq = {1: 0, 2: 0}

def reset_bookmarks():
    global _bm_counter, _cur_chapter, _fig_ch_seq, _tbl_ch_seq
    _bm_counter = 100
    _cur_chapter = 1
    _fig_ch_seq = {1: 0, 2: 0}
    _tbl_ch_seq = {1: 0, 2: 0}

def set_chapter(ch: int):
    global _cur_chapter
    _cur_chapter = ch
    _fig_ch_seq.setdefault(ch, 0)
    _tbl_ch_seq.setdefault(ch, 0)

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
    if compat.find(qn("w:doNotExpandShiftReturn")) is None:
        compat.append(OxmlElement("w:doNotExpandShiftReturn"))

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

def add_toc_entry(doc, text: str, bm_name: str, level: int = 0, page_num: str = "", is_list: bool = False):
    """Publication-grade TOC/LOF/LOT entry with wide right gutter (1.30cm) so wrapped lines
    NEVER collide with page numbers or drop lone dot-leaders onto extra lines."""
    p = doc.add_paragraph()
    if is_list:
        # Hanging indent for Danh muc Hinh anh / Danh muc Bang bieu so 2nd line aligns cleanly
        p.paragraph_format.left_indent = Cm(1.95)
        p.paragraph_format.first_line_indent = Cm(-1.95)
        p.paragraph_format.right_indent = Cm(1.30)
        p.paragraph_format.space_before = Pt(2.0)
        p.paragraph_format.space_after = Pt(3.5)
        p.paragraph_format.line_spacing = 1.25
    else:
        p.paragraph_format.left_indent = Cm(0.0 if level == 0 else (0.50 if level == 1 else (1.05 if level == 2 else 1.60)))
        p.paragraph_format.right_indent = Cm(1.30)
        p.paragraph_format.space_before = Pt(6.5 if level == 0 else (3.5 if level == 1 else (1.5 if level == 2 else 0.8)))
        p.paragraph_format.space_after = Pt(2.5 if level == 0 else (2.0 if level == 1 else (1.5 if level == 2 else 1.0)))
        p.paragraph_format.line_spacing = 1.25 if level <= 2 else 1.18

    # Right-aligned tab stop at 15.4 cm (printable A4 width = 15.5 cm with L=3.5cm, R=2.0cm)
    pPr = p._p.get_or_add_pPr()
    tabs = OxmlElement("w:tabs")
    tab = OxmlElement("w:tab")
    tab.set(qn("w:val"), "right")
    tab.set(qn("w:leader"), "dot")
    tab.set(qn("w:pos"), str(int(15.4 * 567)))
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

    is_bold = (level == 0) if not is_list else False
    sz_pt = 11.5 if is_list else (12.5 if level == 0 else (12.0 if level == 1 else (11.5 if level == 2 else 10.5)))
    col = "1E293B" if is_list else ("000000" if level == 0 else ("1E3A8A" if level == 1 else ("1E293B" if level == 2 else "334155")))
    if not is_list and level == 1:
        is_bold = True

    # Run(s) inside w:hyperlink (NO nested fldChar inside hyperlink!)
    if is_list and ":" in text:
        prefix, rest = text.split(":", 1)
        r_pre = OxmlElement("w:r")
        r_pre.append(_make_rPr(is_bold=True, sz_pt=sz_pt, col="1E3A8A", underline=False))
        t_pre = OxmlElement("w:t")
        t_pre.set(qn("xml:space"), "preserve")
        t_pre.text = prefix + ":"
        r_pre.append(t_pre)
        hl.append(r_pre)

        r1 = OxmlElement("w:r")
        r1.append(_make_rPr(is_bold=False, sz_pt=sz_pt, col=col, underline=False))
        t1 = OxmlElement("w:t")
        t1.set(qn("xml:space"), "preserve")
        t1.text = rest
        r1.append(t1)
        hl.append(r1)
    else:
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

    # Track sections and honor explicit w:start on w:pgNumType (so Landscape sections inside Ch2
    # continue decimal page numbering seamlessly instead of resetting to page 1!).
    sect_props = []
    for p_el in body.iter(W + "p"):
        pPr_s = p_el.find(W + "pPr")
        if pPr_s is not None:
            sp = pPr_s.find(W + "sectPr")
            if sp is not None:
                sect_props.append(sp)
    last_sp = body.find(W + "sectPr")
    if last_sp is not None:
        sect_props.append(last_sp)

    def _sect_meta(s_idx: int):
        if s_idx < len(sect_props):
            sp = sect_props[s_idx]
            pgN = sp.find(W + "pgNumType")
            fmt = pgN.get(W + "fmt") if pgN is not None else "none"
            st = pgN.get(W + "start") if pgN is not None else None
            pgSz = sp.find(W + "pgSz")
            is_land = (pgSz is not None and pgSz.get(W + "orient") == "landscape")
            return fmt, (int(st) if (st and st.isdigit()) else None), is_land
        return "decimal", None, False

    PAGE_H_PT = 725.0
    sect_idx = 0
    cur_page = 1
    cur_y = 0.0
    bm_pages = {}

    def _fmt_page(s_idx: int, p_num: int) -> str:
        fmt, _, _ = _sect_meta(s_idx)
        if fmt == "lowerRoman":
            return _to_roman(p_num)
        return str(p_num)

    # Walk elements with lookahead so whole keep-together tables + their captions
    # accurately move to the next page when remaining height is insufficient!
    elems = list(body)
    idx_el = 0
    while idx_el < len(elems):
        child = elems[idx_el]
        tag = child.tag
        if tag == W + "p":
            pPr = child.find(W + "pPr")
            has_sect_break = pPr is not None and pPr.find(W + "sectPr") is not None
            has_page_break = (
                any(br.get(W + "type") == "page" for br in child.iter(W + "br"))
                or (pPr is not None and pPr.find(W + "pageBreakBefore") is not None)
            )
            if has_page_break and cur_y > 10.0:
                cur_page += 1
                cur_y = 0.0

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
                    lines = max(1, (len(txt) + 80) // 81)
                    h_pt = lines * 20.5 + 7.5

            # Lookahead: if this paragraph has keepNext and is immediately followed by a
            # whole-page table (all 44 tables keep intact on 1 page!), check combined height!
            combined_h = h_pt
            if pPr is not None and pPr.find(W + "keepNext") is not None and idx_el + 1 < len(elems):
                nxt = elems[idx_el + 1]
                if nxt.tag == W + "tbl":
                    t_rows = nxt.findall(W + "tr")
                    if len(t_rows) <= 26:
                        is_uc = (len(t_rows) >= 16)
                        lh = 11.2 if is_uc else 13.5
                        pd = 4.2 if is_uc else 6.5
                        tbl_h = 10.0
                        for tr in t_rows:
                            ml = 1
                            for tc in tr.findall(W + "tc"):
                                tcW = tc.find(W + "tcPr/" + W + "tcW")
                                w_in = int(tcW.get(W + "w")) / 1440.0 if (tcW is not None and tcW.get(W + "w", "").isdigit()) else 1.5
                                cpl = max(8, int(w_in * (16.5 if is_uc else 14.0)))
                                ct = "".join(t.text or "" for t in tc.iter(W + "t"))
                                ml = max(ml, max(1, (len(ct) + cpl - 1) // cpl))
                            tbl_h += ml * lh + pd
                        combined_h = h_pt + tbl_h

            cur_page_h = 482.0 if _sect_meta(sect_idx)[2] else PAGE_H_PT
            if cur_y + combined_h > cur_page_h and cur_y > 40.0:
                cur_page += 1
                cur_y = 0.0

            for bm in child.findall(W + "bookmarkStart"):
                name = bm.get(W + "name")
                if name and name not in bm_pages:
                    bm_pages[name] = _fmt_page(sect_idx, cur_page)

            cur_y += h_pt

            if has_sect_break:
                sect_idx += 1
                _, next_start, _ = _sect_meta(sect_idx)
                if next_start is not None:
                    cur_page = next_start
                else:
                    cur_page += 1
                cur_y = 0.0

        elif tag == W + "tbl":
            rows = child.findall(W + "tr")
            is_uc = (len(rows) >= 16)
            lh = 11.2 if is_uc else 13.5
            pd = 4.2 if is_uc else 6.5
            row_heights = []
            for tr in rows:
                max_lines = 1
                for tc in tr.findall(W + "tc"):
                    tcW = tc.find(W + "tcPr/" + W + "tcW")
                    w_in = int(tcW.get(W + "w")) / 1440.0 if (tcW is not None and tcW.get(W + "w", "").isdigit()) else 1.5
                    cpl = max(8, int(w_in * (16.5 if is_uc else 14.0)))
                    cell_txt = "".join(t.text or "" for t in tc.iter(W + "t"))
                    max_lines = max(max_lines, max(1, (len(cell_txt) + cpl - 1) // cpl))
                row_heights.append(max_lines * lh + pd)

            total_tbl_h = sum(row_heights) + 10.0
            cur_page_h = 482.0 if _sect_meta(sect_idx)[2] else PAGE_H_PT
            if len(rows) <= 26 and cur_y + total_tbl_h > cur_page_h and cur_y > 40.0:
                cur_page += 1
                cur_y = 0.0
                cur_y += total_tbl_h
            else:
                for rh in row_heights:
                    if cur_y + rh > cur_page_h and cur_y > 40.0:
                        cur_page += 1
                        cur_y = 0.0
                    cur_y += rh
                cur_y += 10.0
        idx_el += 1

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
    """Add clickable external hyperlink; insert zero-width wrap breaks in display text ONLY
    (leaving target URL intact) so long URLs wrap neatly without awkward spacing."""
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
    t.text = re.sub(r"([/\-?&])", lambda m: m.group(1) + "\u200b", text)
    run.append(t)
    hl.append(run)
    paragraph._p.append(hl)

def add_page_border_to_section(section):
    """Academic double-line cover border applied to THIS SECTION (both Cover Page 1 & Inner Cover Page 2),
    measured from TEXT (w:offsetFrom="text") so left margin 3.5cm binding aligns perfectly with border!"""
    sectPr = section._sectPr
    for old in list(sectPr.findall(qn("w:pgBorders"))):
        sectPr.remove(old)
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:display="allPages" w:offsetFrom="text">'
        '<w:top w:val="double" w:sz="12" w:space="16" w:color="000000"/>'
        '<w:bottom w:val="double" w:sz="12" w:space="16" w:color="000000"/>'
        '<w:left w:val="double" w:sz="12" w:space="16" w:color="000000"/>'
        '<w:right w:val="double" w:sz="12" w:space="16" w:color="000000"/>'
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

def configure_header_footer(section, num_fmt: str = "decimal", start_at=1):
    """Clean academic layout: EMPTY header, ONLY centered page number in footer.
    Pass start_at=None to continue page numbering seamlessly across Portrait/Landscape breaks."""
    section.header.is_linked_to_previous = False
    section.footer.is_linked_to_previous = False
    header = section.header
    hp = header.paragraphs[0]
    hp.text = ""

    sectPr = section._sectPr
    for old in list(sectPr.findall(qn("w:pgNumType"))):
        sectPr.remove(old)
    pgNumType = OxmlElement("w:pgNumType")
    pgNumType.set(qn("w:fmt"), num_fmt)
    if start_at is not None:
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
    # Clean formal thesis TOC without informal hint banners
    pass

def add_h1(doc, text, bm_name, page_break_before=False):
    p = doc.add_heading(text, level=1)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(10 if page_break_before else 14)
    p.paragraph_format.space_after = Pt(10)
    p.paragraph_format.line_spacing = 1.35
    p.paragraph_format.keep_with_next = True
    if page_break_before:
        p.paragraph_format.page_break_before = True
    add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p

def add_h2(doc, text, bm_name, page_break_before=False):
    p = doc.add_heading(text, level=2)
    p.paragraph_format.space_before = Pt(8 if page_break_before else 12)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.35
    p.paragraph_format.keep_with_next = True
    if page_break_before:
        p.paragraph_format.page_break_before = True
    add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(14)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p

def add_h3(doc, text, bm_name, page_break_before=False):
    p = doc.add_heading(text, level=3)
    p.paragraph_format.space_before = Pt(6 if page_break_before else 9)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.3
    p.paragraph_format.keep_with_next = True
    if page_break_before:
        p.paragraph_format.page_break_before = True
    add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p

def add_h4(doc, text, bm_name=None):
    p = doc.add_heading(text, level=4)
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.keep_with_next = True
    if bm_name:
        add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.italic = True
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    return p

def _soft_wrap_long_tokens(text: str) -> str:
    """Insert invisible zero-width break opportunities (\u200b) inside long technical, legal,
    or compound tokens (>= 10 chars) so JUSTIFY paragraphs NEVER stretch huge white gaps
    between Vietnamese words, and narrow table cells wrap cleanly (never leaving a dangling '(')."""
    def _repl(m):
        tok = m.group(0)
        if len(tok) < 10:
            return tok
        # Break cleanly after /, _, - and at camelCase / PascalCase boundaries (NEVER right after '('!)
        tok = re.sub(r"([/_\-])", lambda mm: mm.group(1) + "\u200b", tok)
        tok = re.sub(r"([a-z0-9])([A-Z])", lambda mm: mm.group(1) + "\u200b" + mm.group(2), tok)
        return tok
    return re.sub(r"\S{10,}", _repl, text)


def add_para(doc, text, bold_prefix=None, bullet=False, citations=None, first_line_indent=True):
    """Academic body paragraph (Times New Roman 13pt, pure black, 1.5 line spacing, 10pt after) with clickable [n] citations.
    No bullet dots (List Bullet) at paragraph starts per user requirement; uses clean justified academic paragraphs
    with soft-wrap on long technical identifiers to prevent abnormal word stretching."""
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(10)
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if first_line_indent:
        p.paragraph_format.first_line_indent = Cm(1.0)
    if bold_prefix:
        rb = p.add_run(_soft_wrap_long_tokens(bold_prefix))
        rb.bold = True
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(13)
        rb.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    r = p.add_run(_soft_wrap_long_tokens(text))
    r.font.name = "Times New Roman"
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    if citations:
        for cid in citations:
            sp = p.add_run(" ")
            sp.font.name = "Times New Roman"; sp.font.size = Pt(13)
            add_internal_link(p, f"[{cid}]", f"ref_{cid:02d}", bold=True, color="0369A1", size=11.5, underline=False)
    return p

def style_academic_table(table, col_widths=None, header_bg="DCE8F5", compact=False, ultra_compact=False):
    """9.5/10 Vietnamese University academic table style:
    Soft pastel ice-blue header (#DCE8F5) with bold black Times New Roman text,
    crisp thin charcoal gridlines (#334155), clean padding, never splits across pages."""
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="334155"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="64748B"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="64748B"/>'
        '</w:tblBorders>'
    )
    table._tbl.tblPr.append(borders)
    num_rows = len(table.rows)
    keep_whole_table = (num_rows <= 26)
    is_ultra_compact = ultra_compact or (num_rows >= 17)
    is_compact = compact or (num_rows >= 8)
    hdr_sz = 9.5 if is_ultra_compact else (10.5 if is_compact else 11.5)
    body_sz = 8.4 if ultra_compact else (8.6 if is_ultra_compact else (9.5 if is_compact else 11.0))
    pad_v = 0.8 if ultra_compact else (1.0 if is_ultra_compact else (1.8 if is_compact else 2.8))
    ls_val = 1.01 if ultra_compact else (1.03 if is_ultra_compact else (1.08 if is_compact else 1.15))

    cm_v = 14 if is_ultra_compact else (28 if is_compact else 48)
    cm_h = 55 if ultra_compact else (62 if is_ultra_compact else (72 if is_compact else 90))
    cell_mar = parse_xml(
        f'<w:tblCellMar {nsdecls("w")}>'
        f'<w:top w:w="{cm_v}" w:type="dxa"/>'
        f'<w:bottom w:w="{cm_v}" w:type="dxa"/>'
        f'<w:left w:w="{cm_h}" w:type="dxa"/>'
        f'<w:right w:w="{cm_h}" w:type="dxa"/>'
        '</w:tblCellMar>'
    )
    table._tbl.tblPr.append(cell_mar)

    scaled_widths = col_widths
    if col_widths and sum(col_widths) > 6.00:
        factor = 6.00 / sum(col_widths)
        scaled_widths = [round(w * factor, 3) for w in col_widths]

    for r_idx, row in enumerate(table.rows):
        trPr = row._tr.get_or_add_trPr()
        if trPr.find(qn("w:cantSplit")) is None:
            trPr.append(OxmlElement("w:cantSplit"))
        if r_idx == 0 and trPr.find(qn("w:tblHeader")) is None:
            trPr.append(OxmlElement("w:tblHeader"))

        for c_idx, cell in enumerate(row.cells):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if scaled_widths and c_idx < len(scaled_widths):
                cell.width = Inches(scaled_widths[c_idx])
            tcPr = cell._tc.get_or_add_tcPr()
            if r_idx == 0:
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{header_bg}"/>'))
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                    p.paragraph_format.space_before = Pt(pad_v + 1.0)
                    p.paragraph_format.space_after = Pt(pad_v + 1.0)
                    p.paragraph_format.line_spacing = ls_val
                    p.paragraph_format.keep_with_next = True
                    for r in p.runs:
                        r.bold = True
                        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(hdr_sz)
            else:
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    p.paragraph_format.space_before = Pt(pad_v)
                    p.paragraph_format.space_after = Pt(pad_v)
                    p.paragraph_format.line_spacing = ls_val
                    if keep_whole_table and r_idx < num_rows - 1:
                        p.paragraph_format.keep_with_next = True
                    for r in p.runs:
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(body_sz)


def add_form_mockup_box(doc, title: str, fields: list, left_sig: str = "Khách hàng / Đại diện", right_sig: str = "Đại diện Showroom 5S"):
    """Render a crisp boxed business form mockup (matching 9.5/10 sample Section 2.1.4!)."""
    p_sp = doc.add_paragraph()
    p_sp.paragraph_format.space_before = Pt(4); p_sp.paragraph_format.space_after = Pt(2)
    p_sp.paragraph_format.keep_with_next = True

    tbl = doc.add_table(rows=1, cols=1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
        '<w:left w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
        '<w:right w:val="single" w:sz="6" w:space="0" w:color="334155"/>'
        '</w:tblBorders>'
    ))
    tbl._tbl.tblPr.append(parse_xml(
        f'<w:tblCellMar {nsdecls("w")}>'
        '<w:top w:w="90" w:type="dxa"/><w:bottom w:w="100" w:type="dxa"/>'
        '<w:left w:w="150" w:type="dxa"/><w:right w:w="150" w:type="dxa"/>'
        '</w:tblCellMar>'
    ))
    tbl.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    cell = tbl.rows[0].cells[0]
    cell.width = Inches(6.00)
    cell._tc.get_or_add_tcPr().append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>'))

    p0 = cell.paragraphs[0]
    p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p0.paragraph_format.space_before = Pt(2); p0.paragraph_format.space_after = Pt(5)
    rt = p0.add_run(title)
    rt.bold = True; rt.font.name = "Times New Roman"; rt.font.size = Pt(11.5); rt.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    for fld in fields:
        pf = cell.add_paragraph()
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.paragraph_format.space_before = Pt(1); pf.paragraph_format.space_after = Pt(2)
        pf.paragraph_format.line_spacing = 1.16
        if isinstance(fld, tuple):
            rk = pf.add_run(f"{fld[0]} ")
            rk.bold = True; rk.font.name = "Times New Roman"; rk.font.size = Pt(10.5); rk.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
            rv = pf.add_run(_soft_wrap_long_tokens(str(fld[1])))
            rv.font.name = "Times New Roman"; rv.font.size = Pt(10.5); rv.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        else:
            rf = pf.add_run(_soft_wrap_long_tokens(str(fld)))
            rf.font.name = "Times New Roman"; rf.font.size = Pt(10.5); rf.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    ps = cell.add_paragraph()
    ps.alignment = WD_ALIGN_PARAGRAPH.CENTER
    ps.paragraph_format.space_before = Pt(6); ps.paragraph_format.space_after = Pt(4)
    rs = ps.add_run(f"{left_sig}                                        {right_sig}")
    rs.bold = True; rs.font.name = "Times New Roman"; rs.font.size = Pt(10.5); rs.font.color.rgb = RGBColor(0x00, 0x00, 0x00)


def add_uc_spec_card(doc, caption: str, bm_name: str, rows: list):
    """Render a crisp 2-column vertical Use Case Specification Card (matching 9.5/10 pages 57-63!)."""
    add_table(
        doc,
        ["Mục", "Nội dung đặc tả"],
        rows,
        caption,
        bm_name,
        [1.45, 4.85],
        compact=True
    )

def add_table(doc, headers, rows, caption, bm_name, col_widths=None, compact=False, page_break_before=False, ultra_compact=False):
    """Add academic table with per-chapter automatic Word SEQ numbering:
    Bảng {ch}.{ SEQ BangCh{ch} \\* ARABIC }: ... (or Bảng PL.1: ... for Appendix)."""
    is_pl = caption.strip().startswith("Bảng PL.")
    if is_pl:
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(4)
        p_cap.paragraph_format.keep_with_next = True
        if page_break_before:
            p_cap.paragraph_format.page_break_before = True
        add_bookmark(p_cap, bm_name)
        rc = p_cap.add_run(caption.strip())
        rc.bold = True; rc.italic = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(11.5)
        rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    else:
        ch = _cur_chapter
        _tbl_ch_seq[ch] = _tbl_ch_seq.get(ch, 0) + 1
        seq_val = _tbl_ch_seq[ch]
        clean_cap = re.sub(r"^Bảng\s+[\d\.]+\s*:\s*", "", caption.strip())

        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_before = Pt(8)
        p_cap.paragraph_format.space_after = Pt(4)
        p_cap.paragraph_format.keep_with_next = True
        if page_break_before:
            p_cap.paragraph_format.page_break_before = True
        add_bookmark(p_cap, bm_name)

        r_pre = p_cap.add_run(f"Bảng {ch}.")
        r_pre.bold = True; r_pre.italic = True; r_pre.font.name = "Times New Roman"; r_pre.font.size = Pt(11.5)
        r_pre.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        _append_seq_field(p_cap, f"BangCh{ch}", seq_val, bold=True, italic=True, size=11.5, color="000000")
        rc = p_cap.add_run(f": {clean_cap}")
        rc.bold = True; rc.italic = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(11.5)
        rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    for i, h in enumerate(headers):
        tbl.rows[0].cells[i].text = h
    for r_i, row_data in enumerate(rows, start=1):
        for c_i, val in enumerate(row_data):
            tbl.rows[r_i].cells[c_i].text = _soft_wrap_long_tokens(str(val))
    style_academic_table(tbl, col_widths=col_widths, compact=compact, ultra_compact=ultra_compact)

def add_figure(doc, filename, caption, source_text, bm_name, width_inches=6.2, cite_ref=None, page_break_before=False):
    """Add academic figure with per-chapter automatic Word SEQ numbering:
    Hình {ch}.{ SEQ HinhCh{ch} \\* ARABIC }: ..."""
    ch = _cur_chapter
    _fig_ch_seq[ch] = _fig_ch_seq.get(ch, 0) + 1
    seq_val = _fig_ch_seq[ch]
    clean_cap = re.sub(r"^Hình\s+[\d\.]+\s*:\s*", "", caption.strip())

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6 if page_break_before else 8)
    p_img.paragraph_format.space_after = Pt(3)
    p_img.paragraph_format.keep_with_next = True
    if page_break_before:
        p_img.paragraph_format.page_break_before = True
    add_bookmark(p_img, bm_name)
    img_path = IMG_DIR / filename
    if not img_path.exists():
        img_path = BACKUP_IMG_DIR / filename
    safe_w = min(width_inches, 5.95)
    p_img.add_run().add_picture(str(img_path), width=Inches(safe_w))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(8 if page_break_before else 10)
    p_cap.paragraph_format.keep_together = True

    r_pre = p_cap.add_run(f"Hình {ch}.")
    r_pre.italic = True; r_pre.font.name = "Times New Roman"; r_pre.font.size = Pt(11.5)
    r_pre.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    _append_seq_field(p_cap, f"HinhCh{ch}", seq_val, bold=False, italic=True, size=11.5, color="000000")
    rc = p_cap.add_run(f": {clean_cap}")
    rc.italic = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(11.5)
    rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    if cite_ref:
        p_cap.add_run(" ")
        add_internal_link(p_cap, f"[{cite_ref}]", f"ref_{cite_ref:02d}", bold=True, color="0369A1", size=10.5, underline=False)


def add_landscape_figure_page(doc, filename, caption, source_text, bm_name, width_inches=9.85, cite_ref=None):
    """Render a dedicated Landscape A4 page (29.7 x 21.0 cm) for wide high-detail schemas (Physical 28-Table ERD),
    then seamlessly restore Portrait A4 (21.0 x 29.7 cm) while continuing decimal page numbering uninterrupted."""
    s_land = doc.add_section(WD_SECTION.NEW_PAGE)
    s_land.orientation = WD_ORIENT.LANDSCAPE
    s_land.page_width = Cm(29.7)
    s_land.page_height = Cm(21.0)
    s_land.top_margin = Cm(2.0); s_land.bottom_margin = Cm(2.0)
    s_land.left_margin = Cm(3.5); s_land.right_margin = Cm(2.0)
    s_land.different_first_page_header_footer = False
    remove_page_border_from_section(s_land)
    configure_header_footer(s_land, num_fmt="decimal", start_at=None)

    ch = _cur_chapter
    _fig_ch_seq[ch] = _fig_ch_seq.get(ch, 0) + 1
    seq_val = _fig_ch_seq[ch]
    clean_cap = re.sub(r"^Hình\s+[\d\.]+\s*:\s*", "", caption.strip())

    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(2)
    p_img.paragraph_format.space_after = Pt(4)
    p_img.paragraph_format.keep_with_next = True
    add_bookmark(p_img, bm_name)
    img_path = IMG_DIR / filename
    if not img_path.exists():
        img_path = BACKUP_IMG_DIR / filename
    p_img.add_run().add_picture(str(img_path), width=Inches(min(width_inches, 9.0)))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(2)
    p_cap.paragraph_format.keep_together = True
    r_pre = p_cap.add_run(f"Hình {ch}.")
    r_pre.italic = True; r_pre.font.name = "Times New Roman"; r_pre.font.size = Pt(11.5)
    r_pre.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    _append_seq_field(p_cap, f"HinhCh{ch}", seq_val, bold=False, italic=True, size=11.5, color="000000")
    rc = p_cap.add_run(f": {clean_cap}")
    rc.italic = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(11.5)
    rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    if cite_ref:
        p_cap.add_run(" ")
        add_internal_link(p_cap, f"[{cite_ref}]", f"ref_{cite_ref:02d}", bold=True, color="0369A1", size=10.5, underline=False)

    # Restore Portrait A4 cleanly, continuing decimal page numbering seamlessly!
    s_port = doc.add_section(WD_SECTION.NEW_PAGE)
    s_port.orientation = WD_ORIENT.PORTRAIT
    s_port.page_width = Cm(21.0)
    s_port.page_height = Cm(29.7)
    s_port.top_margin = Cm(2.0); s_port.bottom_margin = Cm(2.0)
    s_port.left_margin = Cm(3.5); s_port.right_margin = Cm(2.0)
    s_port.different_first_page_header_footer = False
    remove_page_border_from_section(s_port)
    configure_header_footer(s_port, num_fmt="decimal", start_at=None)
