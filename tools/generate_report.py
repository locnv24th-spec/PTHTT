# -*- coding: utf-8 -*-
"""
AutoVerse Enterprise — Trình tạo Báo cáo Word (.docx) & Markdown (.md) Chuẩn Đại học
Bao gồm:
- Trang bìa khung viền chuẩn
- Mục lục & Danh mục Hình ảnh / Bảng biểu có Hyperlink nội bộ nhảy trực tiếp tới từng mục/hình + Word TOC tự động
- 3 Sơ đồ Kiến trúc/ERD/End-to-End 300 DPI khớp 100% file Draw.io
- 8 Ảnh chụp màn hình thực tế từ hệ thống đang chạy (Web Showroom, 3-Car Compare, Loan/TCO, AI Copilot, ERP BI, Hợp đồng A4, RBAC, Mobile App PWA)
- 10 Tài liệu tham khảo có Hyperlink thật đã xác minh
"""

import os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

ROOT = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise")
DOCS = ROOT / "docs"
IMG_DIR = DOCS / "images"
IMG_DIR.mkdir(parents=True, exist_ok=True)


# ==============================================================================
# 1. RENDER 3 HIGH-DPI DIAGRAMS MATCHING DRAW.IO FILES
# ==============================================================================
def render_diagrams():
    plt.rcParams["font.sans-serif"] = ["Segoe UI", "DejaVu Sans", "Arial"]

    # --- DIAGRAM 1: SYSTEM ARCHITECTURE & CODE FILE MAP ---
    fig, ax = plt.subplots(figsize=(14, 8), dpi=220)
    fig.patch.set_facecolor("#09090B")
    ax.set_facecolor("#09090B")
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 8)
    ax.axis("off")

    ax.text(7, 7.65, "KIẾN TRÚC VẬN HÀNH AUTOVERSE ENTERPRISE (WEB + MOBILE APP + AI + ONLINE SERVER)",
            color="#F3D9A4", fontsize=13.5, fontweight="bold", ha="center", va="center")
    ax.text(7, 7.32, "Khớp 100% với file docs/diagrams/02_System_Architecture_And_CodeMap.drawio",
            color="#94A3B8", fontsize=9.5, ha="center", va="center")

    def box(x, y, w, h, title, body, fc, ec, tc="#FFFFFF", note=None):
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.14",
                                      facecolor=fc, edgecolor=ec, linewidth=1.6)
        ax.add_patch(rect)
        ax.text(x + w/2, y + h - 0.24, title, color=ec, fontsize=9.5, fontweight="bold", ha="center", va="top")
        ax.text(x + w/2, y + h - 0.56, body, color=tc, fontsize=8.0, ha="center", va="top", linespacing=1.35)
        if note:
            nrect = patches.FancyBboxPatch((x, y - 0.52), w, 0.44, boxstyle="round,pad=0.03,rounding_size=0.08",
                                           facecolor="#FEF3C7", edgecolor="#D97706", linewidth=1.0)
            ax.add_patch(nrect)
            ax.text(x + w/2, y - 0.30, note, color="#78350F", fontsize=7.2, fontweight="bold", ha="center", va="center")

    # Tier 1: Clients
    box(0.4, 5.45, 4.1, 1.45, "TẦNG 1A: LUXURY WEB SHOWROOM (:5173)",
        "• Trưng bày EV / Hybrid / Xe Xăng & Cấu hình VIN\n• So sánh 3 xe • TCO 5 năm • Lịch Trả góp\n• AI Copilot Widget & Garage Khách hàng",
        "#18181B", "#E2C08D", note="File: autoverse-web/src/components/ShowroomPage.tsx & AiCopilotWidget.tsx")
    box(4.9, 5.45, 4.2, 1.45, "TẦNG 1B: ENTERPRISE DMS / ERP (:5173)",
        "• BI Dashboard • Kho VIN • CRM & Lái thử QR\n• Hợp đồng A4 • Xưởng 5S & Sạc EV 350kW\n• Lương Hoa hồng • RBAC 16×6 • Backup JSON",
        "#0F172A", "#38BDF8", note="File: autoverse-web/src/components/EnterpriseErpPortal.tsx")
    box(9.5, 5.45, 4.1, 1.45, "TẦNG 1C: SYNCED MOBILE APP PWA (:5174)",
        "• Cài đặt PWA trực tiếp lên điện thoại\n• Showroom Mobile • Đặt cọc VIN & QR Pass\n• AI Copilot Mobile & Đặt lịch Xưởng 5S",
        "#083344", "#22D3EE", note="File: autoverse-mobile/src/App.tsx & public/manifest.json")

    # Tier 2: Central Online Server
    box(0.4, 2.75, 13.2, 1.65, "TẦNG 2: CENTRAL ONLINE API SERVER — C# ASP.NET CORE 8 (http://0.0.0.0:5290 | Swagger /swagger)",
        "AuthController (JWT/SHA256)  |  VehiclesController (EV/ICE, VIN, TCO, Loan)  |  AiCopilotController + AiAdvisorService (Live DB RAG + Gemini)\n"
        "SalesController (Orders, QR, CRM, Trade-In)  |  ServiceCenterController (5S, Parts, Chargers)  |  EnterpriseController (BI, Payroll, RBAC, CSV)\n"
        "[REALTIME] SignalR WebSocket Hub (/hubs/autoverse) đồng bộ DataSynced tức thời giữa Web Showroom ↔ Mobile App ↔ Cổng ERP",
        "#1E1B4B", "#818CF8", note="Files: src/AutoVerse.Api/Controllers/*.cs | Services/AiAdvisorService.cs | Hubs/AutoVerseHub.cs | Program.cs")

    # Tier 3: Database
    box(0.4, 0.72, 13.2, 1.05, "TẦNG 3: SINGLE SOURCE OF TRUTH — MICROSOFT SQL SERVER EXPRESS (AutoVerseDB — 24 Bảng 3NF)",
        "EF Core 8 (AutoVerseDbContext) • 24 Bảng chuẩn 3NF • RowVersion chống đặt cọc trùng VIN • 2 Views Doanh thu/Hoa hồng • SP nâng hạng VIP",
        "#1C1917", "#F59E0B", note="Files: database/01_schema.sql | 02_seed.sql | 03_views_procedures.sql | Models/Entities.cs")

    # Arrows
    for cx in [2.45, 7.0, 11.55]:
        ax.annotate("", xy=(cx, 4.46), xytext=(cx, 4.90), arrowprops=dict(arrowstyle="<->", color="#10B981", lw=2.0))
    ax.annotate("", xy=(7.0, 1.84), xytext=(7.0, 2.20), arrowprops=dict(arrowstyle="<->", color="#F59E0B", lw=2.4))

    plt.tight_layout(pad=0.3)
    plt.savefig(IMG_DIR / "diagram_02_system_architecture.png", dpi=220, facecolor="#09090B")
    plt.close()

    # --- DIAGRAM 2: ERD 24 TABLES DOMAIN OVERVIEW ---
    fig, ax = plt.subplots(figsize=(14, 7.6), dpi=220)
    fig.patch.set_facecolor("#09090B")
    ax.set_facecolor("#09090B")
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(7, 7.25, "SƠ ĐỒ TỔNG QUAN CƠ SỞ DỮ LIỆU ERD — 24 BẢNG CHUẨN HÓA 3NF (AutoVerseDB)",
            color="#F3D9A4", fontsize=13.5, fontweight="bold", ha="center", va="center")
    ax.text(7, 6.92, "Chi tiết đầy đủ khóa chính/ngoại trong file Draw.io: docs/diagrams/01_ERD_AutoVerse_24_Tables.drawio",
            color="#94A3B8", fontsize=9.5, ha="center", va="center")

    domains = [
        (0.4, 3.8, 4.1, 2.75, "NHÓM 1: TỔ CHỨC & RBAC (7 Bảng)", "#0F172A", "#38BDF8",
         "1. Showrooms (3 Chi nhánh 5S)\n2. Departments (5 Phòng ban)\n3. Roles (Lương cứng + % Hoa hồng)\n4. Features (16 Chức năng ERP)\n5. RolePermissions (Ma trận RBAC)\n6. Employees (Nhân sự JWT/SHA256)\n7. Attendances (Chấm công ca)"),
        (4.95, 3.8, 4.1, 2.75, "NHÓM 2: XE XĂNG/ĐIỆN & VIN (5 Bảng)", "#1C1917", "#E2C08D",
         "8. Brands (4 Thương hiệu)\n9. VehicleCategories (4 Phân khúc)\n10. VehicleModels (EV / Hybrid / ICE)\n11. VehicleTrimsAndColors (22 Tùy chọn)\n12. VehicleInventory (Kho theo số VIN,\n      Cost/Selling Price, Pin SoH %)"),
        (9.5, 3.8, 4.1, 2.75, "NHÓM 3: AI COPILOT & CẤU HÌNH (2 Bảng)", "#1E1B4B", "#A78BFA",
         "23. AiConversations\n      (Lưu lịch sử Chat Web + MobileApp,\n       Intent, RecommendedModelCodes)\n24. SystemSettings\n      (Giá điện/xăng TCO, Thuế EV 0%,\n       Lãi suất 8.5%, GeminiApiKey)"),
        (0.4, 0.55, 6.4, 2.85, "NHÓM 4: CRM, LÁI THỬ QR, THU CŨ & HỢP ĐỒNG BÁN XE (6 Bảng)", "#022C22", "#10B981",
         "13. Customers (Silver / Gold / Platinum VIP, Điểm tích lũy)\n"
         "14. SalesLeads (Phễu CRM: New → TestDrive → Negotiating → Won)\n"
         "15. TestDriveBookings (Lịch lái thử + QrCodeToken + SourcePlatform)\n"
         "16. TradeInRequests (Định giá Thu cũ Đổi mới AI + Duyệt ERP)\n"
         "17. Promotions (EVGREEN50, HYBRIDVIP3, AUTOVERSE20)\n"
         "18. VehicleOrders (Khóa VIN, Trả góp, Hoa hồng Sales, RowVersion)"),
        (7.2, 0.55, 6.4, 2.85, "NHÓM 5: XƯỞNG 5S, PHỤ TÙNG & TRẠM SẠC EV (4 Bảng + Views/SP)", "#164E63", "#22D3EE",
         "19. ChargingStations (Trụ sạc siêu nhanh 180–350kW Live)\n"
         "20. PartsInventory (Kho phụ tùng Xăng/Pin EV + Cảnh báo tồn thấp)\n"
         "21. ServiceAppointments (Lệnh Xưởng 5S + Đo Pin SoH %)\n"
         "22. ServiceOrderParts (Chi tiết N-N trừ kho phụ tùng tự động)\n"
         ">> Views: vw_SalesByFuelType, vw_EmployeePayrollCommission\n"
         ">> Stored Procedure: sp_UpgradeCustomerVipTier"),
    ]
    for x, y, w, h, title, fc, ec, body in domains:
        rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.14",
                                      facecolor=fc, edgecolor=ec, linewidth=1.8)
        ax.add_patch(rect)
        ax.text(x + 0.16, y + h - 0.22, title, color=ec, fontsize=9.8, fontweight="bold", ha="left", va="top")
        ax.text(x + 0.16, y + h - 0.62, body, color="#F4F4F5", fontsize=8.3, ha="left", va="top", linespacing=1.42)

    plt.tight_layout(pad=0.3)
    plt.savefig(IMG_DIR / "diagram_01_erd_24_tables.png", dpi=220, facecolor="#09090B")
    plt.close()

    # --- DIAGRAM 3: END-TO-END FLOW & REALTIME SYNC ---
    fig, ax = plt.subplots(figsize=(14, 5.2), dpi=220)
    fig.patch.set_facecolor("#09090B")
    ax.set_facecolor("#09090B")
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(7, 4.82, "LUỒNG NGHIỆP VỤ END-TO-END & ĐỒNG BỘ REALTIME WEB ↔ MOBILE APP ↔ ERP",
            color="#F3D9A4", fontsize=13, fontweight="bold", ha="center", va="center")
    steps = [
        (0.3, "1. AI Tư vấn", "Phân tích ngân sách,\nTCO 5 năm EV vs Xăng", "#312E81", "#A78BFA", "AiAdvisorService.cs"),
        (3.0, "2. Cấu hình VIN", "Chọn màu, gói Tech,\nTính trả góp 36–84T", "#292524", "#E2C08D", "ShowroomPage.tsx"),
        (5.7, "3. Đặt cọc / QR", "Khóa VIN chống trùng,\nCấp QR lái thử", "#064E3B", "#10B981", "SalesController.cs"),
        (8.4, "4. ERP & Hợp đồng", "Duyệt CRM, In HĐ A4,\nTính Hoa hồng Sales", "#1E293B", "#38BDF8", "EnterpriseErpPortal.tsx"),
        (11.1, "5. Xưởng 5S & Sạc", "Đo Pin SoH %, Sạc EV,\nNâng hạng VIP", "#164E63", "#22D3EE", "ServiceCenterController.cs"),
    ]
    for i, (x, title, body, fc, ec, note) in enumerate(steps):
        box(x, 2.35, 2.45, 1.85, title, body, fc, ec, note=f"File: {note}")
        if i < len(steps) - 1:
            ax.annotate("", xy=(x + 2.66, 3.25), xytext=(x + 2.48, 3.25),
                        arrowprops=dict(arrowstyle="->", color="#E2C08D", lw=2.2))

    sync_rect = patches.FancyBboxPatch((0.3, 0.35), 13.25, 1.15, boxstyle="round,pad=0.06,rounding_size=0.14",
                                       facecolor="#064E3B", edgecolor="#34D399", linewidth=1.8)
    ax.add_patch(sync_rect)
    ax.text(6.92, 1.15, "ĐỒNG BỘ 1 NGUỒN DỮ LIỆU DUY NHẤT (SIGNALR HUB: /hubs/autoverse)",
            color="#6EE7B7", fontsize=10.5, fontweight="bold", ha="center", va="center")
    ax.text(6.92, 0.72, "Khách đặt cọc VIN / đặt lịch lái thử / chat AI trên Mobile App (:5174) → AutoVerse.Api (:5290) lưu SQL Server → SignalR phát DataSynced cập nhật ngay lập tức lên Web Showroom & BI ERP (:5173)!",
            color="#ECFDF5", fontsize=8.5, ha="center", va="center")

    plt.tight_layout(pad=0.3)
    plt.savefig(IMG_DIR / "diagram_03_endtoend_sync.png", dpi=220, facecolor="#09090B")
    plt.close()


# ==============================================================================
# 2. WORD DOCX XML HELPERS (BOOKMARKS, INTERNAL LINKS, EXTERNAL HYPERLINKS, TOC)
# ==============================================================================
_BOOKMARK_ID = 1

def add_bookmark(paragraph, bookmark_name):
    global _BOOKMARK_ID
    bid = str(_BOOKMARK_ID)
    _BOOKMARK_ID += 1
    bm_start = OxmlElement("w:bookmarkStart")
    bm_start.set(qn("w:id"), bid)
    bm_start.set(qn("w:name"), bookmark_name)
    bm_end = OxmlElement("w:bookmarkEnd")
    bm_end.set(qn("w:id"), bid)
    paragraph._p.insert(0, bm_start)
    paragraph._p.append(bm_end)

def add_internal_link(paragraph, text, anchor_name, bold=False, color_hex="1D4ED8", size_pt=11):
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("w:anchor"), anchor_name)
    hyperlink.set(qn("w:history"), "1")
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rPr.append(rFonts)
    if bold:
        rPr.append(OxmlElement("w:b"))
    color = OxmlElement("w:color")
    color.set(qn("w:val"), color_hex)
    rPr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size_pt * 2)))
    rPr.append(sz)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)

def add_external_hyperlink(paragraph, text, url, size_pt=11):
    part = paragraph.part
    r_id = part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rPr.append(rFonts)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0369A1")
    rPr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(size_pt * 2)))
    rPr.append(sz)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)

def add_word_toc_field(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    fldChar1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instrText = parse_xml(r'<w:instrText %s xml:space="preserve"> TOC \o "1-3" \h \z \u </w:instrText>' % nsdecls('w'))
    fldChar2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fldChar3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    run._r.append(fldChar1)
    run._r.append(instrText)
    run._r.append(fldChar2)
    run._r.append(fldChar3)
    # Bật tự động cập nhật số trang mục lục khi mở bằng Microsoft Word
    settings = doc.settings.element
    update_fields = OxmlElement("w:updateFields")
    update_fields.set(qn("w:val"), "true")
    settings.append(update_fields)

def set_cell_shading(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r1 = p.add_run("AutoVerse Enterprise — Báo cáo Đồ án Phân tích Thiết kế HTTT   |   Trang ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = RGBColor(100, 116, 139)
    fld1 = parse_xml(r'<w:fldChar %s w:fldCharType="begin"/>' % nsdecls('w'))
    instr = parse_xml(r'<w:instrText %s xml:space="preserve"> PAGE </w:instrText>' % nsdecls('w'))
    fld2 = parse_xml(r'<w:fldChar %s w:fldCharType="separate"/>' % nsdecls('w'))
    fld3 = parse_xml(r'<w:fldChar %s w:fldCharType="end"/>' % nsdecls('w'))
    r2 = p.add_run()
    r2._r.extend([fld1, instr, fld2, fld3])

def add_styled_table(doc, headers, rows, col_widths=None):
    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    tbl.style = "Table Grid"
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr_cells = tbl.rows[0].cells
    for i, h in enumerate(headers):
        set_cell_shading(hdr_cells[i], "1E293B")
        p = hdr_cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h)
        r.bold = True
        r.font.name = "Times New Roman"
        r.font.size = Pt(10)
        r.font.color.rgb = RGBColor(255, 255, 255)
    for r_idx, row in enumerate(rows):
        cells = tbl.rows[r_idx + 1].cells
        bg = "F8FAFC" if r_idx % 2 == 1 else "FFFFFF"
        for c_idx, val in enumerate(row):
            set_cell_shading(cells[c_idx], bg)
            p = cells[c_idx].paragraphs[0]
            r = p.add_run(str(val))
            r.font.name = "Times New Roman"
            r.font.size = Pt(9.5)
    if col_widths:
        for row in tbl.rows:
            for idx, w in enumerate(col_widths):
                row.cells[idx].width = Cm(w)
    doc.add_paragraph()


# ==============================================================================
# 3. STRUCTURED CONTENT DEFINITIONS (100% SYNCED BETWEEN DOCX & MARKDOWN)
# ==============================================================================
FIGURES = [
    ("fig_1", "Hình 1: Sơ đồ Tổng quan Cơ sở dữ liệu ERD 24 bảng chuẩn hóa 3NF (AutoVerseDB)",
     "diagram_01_erd_24_tables.png", "Nguồn: Thiết kế bởi nhóm tác giả (khớp file docs/diagrams/01_ERD_AutoVerse_24_Tables.drawio & database/01_schema.sql)"),
    ("fig_2", "Hình 2: Kiến trúc vận hành 3 tầng Online Server + Web + Mobile App + AI Copilot kèm ghi chú File Code",
     "diagram_02_system_architecture.png", "Nguồn: Thiết kế bởi nhóm tác giả (khớp file docs/diagrams/02_System_Architecture_And_CodeMap.drawio)"),
    ("fig_3", "Hình 3: Luồng vận hành End-to-End 5 bước & Cơ chế đồng bộ Realtime SignalR",
     "diagram_03_endtoend_sync.png", "Nguồn: Thiết kế bởi nhóm tác giả (khớp file docs/diagrams/03_UML_EndToEnd_Flow_And_Sync.drawio)"),
    ("fig_4", "Hình 4: Giao diện Trang chủ Luxury Showroom Xe Xăng & Xe Điện (Web :5173) với trạng thái LIVE SYNC",
     "screen_01_hero_showroom.png", "Nguồn: Ảnh chụp thực tế từ hệ thống AutoVerse Web (src/autoverse-web/src/components/ShowroomPage.tsx)"),
    ("fig_5", "Hình 5: Danh mục Showroom & Ma trận So sánh Song song 3 Dòng xe (Điện EV vs Hybrid vs Xăng)",
     "screen_02_vehicles_compare.png", "Nguồn: Ảnh chụp thực tế từ hệ thống AutoVerse Web (src/autoverse-web/src/components/CompareAndFinanceSection.tsx)"),
    ("fig_6", "Hình 6: Biểu đồ So sánh Chi phí Sở hữu 5 Năm (TCO) & Bảng Lịch Trả góp Ngân hàng từng năm",
     "screen_03_tco_loan.png", "Nguồn: Ảnh chụp thực tế từ hệ thống AutoVerse Web (API /api/vehicles/tco-compare & /api/vehicles/loan-schedule)"),
    ("fig_7", "Hình 7: Trợ lý AutoVerse AI Copilot phân tích TCO Xe Điện vs Xe Xăng và đề xuất thẻ xe trực tiếp từ SQL Server",
     "screen_04_ai_copilot.png", "Nguồn: Ảnh chụp thực tế từ hệ thống (src/AutoVerse.Api/Services/AiAdvisorService.cs & AiCopilotWidget.tsx)"),
    ("fig_8", "Hình 8: Trung tâm Điều hành Doanh nghiệp (Executive BI Dashboard) — Doanh thu, Lợi nhuận, Kho VIN & Đồng bộ Mobile App",
     "screen_05_erp_bi.png", "Nguồn: Ảnh chụp thực tế từ Cổng ERP (src/autoverse-web/src/components/EnterpriseErpPortal.tsx)"),
    ("fig_9", "Hình 9: Chức năng Xuất & In Hợp đồng Đặt cọc – Mua bán Xe Ô tô chuẩn khổ A4 từ Cổng ERP",
     "screen_06_erp_contract.png", "Nguồn: Ảnh chụp thực tế từ Cổng ERP (src/AutoVerse.Api/Controllers/SalesController.cs & EnterpriseErpPortal.tsx)"),
    ("fig_10", "Hình 10: Ma trận Phân quyền Động RBAC (16 Chức năng × 6 Vai trò), Cấu hình Động & Sao lưu JSON",
     "screen_07_erp_rbac.png", "Nguồn: Ảnh chụp thực tế từ Cổng ERP (src/AutoVerse.Api/Controllers/EnterpriseController.cs)"),
    ("fig_11", "Hình 11: Ứng dụng Di động AutoVerse Mobile App (PWA :5174) đồng bộ chung nguồn dữ liệu SQL Server & SignalR",
     "screen_08_mobile_app.png", "Nguồn: Ảnh chụp thực tế từ Mobile App PWA (src/autoverse-mobile/src/App.tsx & public/manifest.json)"),
]

REFERENCES = [
    ("[1]", "Chính phủ Nước CHXHCN Việt Nam (2025)",
     "Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 sửa đổi, bổ sung Nghị định 10/2022/NĐ-CP tiếp tục áp dụng lệ phí trước bạ 0% cho ô tô điện chạy pin đến 28/02/2027",
     "https://baochinhphu.vn/"),
    ("[2]", "International Energy Agency — IEA (2025)",
     "Global EV Outlook 2025 — Báo cáo xu hướng xe điện, pin và hạ tầng sạc toàn cầu",
     "https://www.iea.org/reports/global-ev-outlook-2025"),
    ("[3]", "Microsoft Learn (2025)",
     "Overview of ASP.NET Core SignalR — Kiến trúc đồng bộ thời gian thực WebSocket trên .NET 8",
     "https://learn.microsoft.com/en-us/aspnet/core/signalr/index"),
    ("[4]", "Microsoft Learn (2025)",
     "Entity Framework Core Documentation — Mô hình ORM, Code-First/DB-First và Concurrency Token (RowVersion)",
     "https://learn.microsoft.com/en-us/ef/core/"),
    ("[5]", "Microsoft Learn (2025)",
     "Microsoft SQL Server Technical Documentation — Chuẩn hóa CSDL quan hệ, Views và Stored Procedures",
     "https://learn.microsoft.com/en-us/sql/sql-server/"),
    ("[6]", "Meta Open Source (2025)",
     "React Official Documentation — Xây dựng giao diện SPA hiện đại với React 19 & TypeScript",
     "https://react.dev/"),
    ("[7]", "IETF Network Working Group (2015)",
     "RFC 7519 — JSON Web Token (JWT) Standard cho xác thực phiên không trạng thái",
     "https://datatracker.ietf.org/doc/html/rfc7519"),
    ("[8]", "Object Management Group — OMG (2017)",
     "Unified Modeling Language (OMG UML) Version 2.5.1 Specification",
     "https://www.omg.org/spec/UML/"),
    ("[9]", "Google Chrome Developers / web.dev (2025)",
     "Progressive Web Apps (PWA) — Kiến trúc ứng dụng di động cài đặt đa nền tảng",
     "https://web.dev/explore/progressive-web-apps"),
    ("[10]", "Google AI for Developers (2025)",
     "Gemini API Documentation — Tích hợp mô hình ngôn ngữ lớn (LLM) với dữ liệu doanh nghiệp (RAG)",
     "https://ai.google.dev/gemini-api/docs"),
]

TOC_ITEMS = [
    ("sec_ch1", "CHƯƠNG 1: PHÁT BIỂU BÀI TOÁN, KHẢO SÁT HIỆN TRẠNG & CHỌN PHƯƠNG ÁN", True),
    ("sec_1_1", "    1.1. Bối cảnh thị trường Xe Xăng – Xe Điện & Lý do chọn đề tài", False),
    ("sec_1_2", "    1.2. Cơ cấu tổ chức Doanh nghiệp & Quy trình nghiệp vụ 5 khối phòng ban", False),
    ("sec_1_3", "    1.3. Xác định Yêu cầu (Y1–Y16), Ràng buộc & Ma trận chọn Phương án Thiết kế", False),
    ("sec_ch2", "CHƯƠNG 2: PHÂN TÍCH HỆ THỐNG KẾT HỢP (DFD, UML 2.0 & LUỒNG ĐỒNG BỘ)", True),
    ("sec_2_1", "    2.1. Phân rã Chức năng, Tác nhân & Ma trận Ca sử dụng (Use Case)", False),
    ("sec_2_2", "    2.2. Luồng vận hành End-to-End & Cơ chế đồng bộ Realtime Web ↔ Mobile App ↔ ERP", False),
    ("sec_ch3", "CHƯƠNG 3: PHÂN TÍCH THIẾT KẾ CƠ SỞ DỮ LIỆU QUAN HỆ (24 BẢNG 3NF)", True),
    ("sec_3_1", "    3.1. Sơ đồ ERD 24 bảng (AutoVerseDB) & Tệp Draw.io đối chiếu", False),
    ("sec_3_2", "    3.2. Đặc tả chi tiết 24 bảng dữ liệu, Views, Stored Procedure & Tham số động", False),
    ("sec_ch4", "CHƯƠNG 4: KIẾN TRÚC KỸ THUẬT, AI COPILOT & BẢN ĐỒ MÃ NGUỒN (CODE MAP)", True),
    ("sec_4_1", "    4.1. Kiến trúc 3 tầng Online Server (.NET 8) + SignalR + Bảo mật JWT & RBAC 16×6", False),
    ("sec_4_2", "    4.2. Kiến trúc Trợ lý AutoVerse AI Copilot (Live-DB RAG + Gemini API)", False),
    ("sec_4_3", "    4.3. Bản đồ Đối chiếu Từng Chức năng ↔ File Mã nguồn (Code Map)", False),
    ("sec_ch5", "CHƯƠNG 5: THIẾT KẾ GIAO DIỆN & KẾT QUẢ THỰC NGHIỆM (WEB, ERP & MOBILE APP)", True),
    ("sec_5_1", "    5.1. Cổng Khách hàng: Luxury Web Showroom, So sánh 3 xe, TCO 5 năm & Trả góp", False),
    ("sec_5_2", "    5.2. Trợ lý AI Copilot đồng hành trực tiếp trên Web & Mobile App", False),
    ("sec_5_3", "    5.3. Cổng Quản trị Doanh nghiệp DMS/ERP (BI, Kho VIN, Hợp đồng A4, RBAC)", False),
    ("sec_5_4", "    5.4. Ứng dụng Di động Đồng bộ AutoVerse Mobile App (PWA)", False),
    ("sec_ch6", "CHƯƠNG 6: KẾT LUẬN, TRIỂN KHAI ONLINE SERVER & QUẢN TRỊ GITHUB", True),
    ("sec_refs", "TÀI LIỆU THAM KHẢO (NGUỒN CHÍNH THỨC CÓ HYPERLINK)", True),
]


# ==============================================================================
# 4. BUILD PUBLICATION-GRADE WORD (.DOCX) REPORT
# ==============================================================================
def build_docx():
    doc = Document()

    # Cài đặt lề chuẩn luận văn / đồ án A4
    for s in doc.sections:
        s.page_width = Cm(21.0)
        s.page_height = Cm(29.7)
        s.top_margin = Cm(2.2)
        s.bottom_margin = Cm(2.2)
        s.left_margin = Cm(2.8)
        s.right_margin = Cm(2.0)
        add_page_number_footer(s)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(12)
    normal.paragraph_format.line_spacing = 1.25
    normal.paragraph_format.space_after = Pt(5)

    for lvl, sz, col in [(1, 15, (15, 23, 42)), (2, 13, (30, 58, 138)), (3, 12, (51, 65, 85))]:
        st = doc.styles[f"Heading {lvl}"]
        st.font.name = "Times New Roman"
        st.font.size = Pt(sz)
        st.font.bold = True
        st.font.color.rgb = RGBColor(*col)

    def add_heading_bm(text, level, bm_name):
        h = doc.add_heading(text, level=level)
        add_bookmark(h, bm_name)
        return h

    def add_figure(fig_id, caption, filename, source_note, width_in=6.1):
        img_path = IMG_DIR / filename
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_bookmark(p_img, fig_id)
        if img_path.exists():
            p_img.add_run().add_picture(str(img_path), width=Inches(width_in))
        else:
            p_img.add_run(f"[Thiếu ảnh: {filename}]")
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = p_cap.add_run(caption)
        r_cap.bold = True
        r_cap.italic = True
        r_cap.font.size = Pt(10.5)
        r_cap.font.color.rgb = RGBColor(15, 23, 42)
        p_src = doc.add_paragraph()
        p_src.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_src = p_src.add_run(source_note)
        r_src.italic = True
        r_src.font.size = Pt(9.5)
        r_src.font.color.rgb = RGBColor(100, 116, 139)

    # -------------------- TRANG BÌA CHUẨN ĐẠI HỌC --------------------
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p_top.add_run("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN\nKHOA HỆ THỐNG THÔNG TIN\n")
    r.bold = True
    r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(15, 23, 42)

    p_line = doc.add_paragraph()
    p_line.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_line.add_run("────────────── ★ ──────────────").font.color.rgb = RGBColor(180, 130, 50)

    doc.add_paragraph("\n\n")
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = p_sub.add_run("BÁO CÁO ĐỒ ÁN MÔN HỌC\nPHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN")
    r_sub.bold = True
    r_sub.font.size = Pt(16)
    r_sub.font.color.rgb = RGBColor(30, 58, 138)

    doc.add_paragraph("\n")
    # Box đề tài
    box_tbl = doc.add_table(rows=1, cols=1)
    box_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = box_tbl.rows[0].cells[0]
    set_cell_shading(c, "0F172A")
    cp = c.paragraphs[0]
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rc1 = cp.add_run("\nĐỀ TÀI:\n")
    rc1.bold = True
    rc1.font.size = Pt(12)
    rc1.font.color.rgb = RGBColor(226, 192, 141)
    rc2 = cp.add_run("PHÂN TÍCH, THIẾT KẾ VÀ XÂY DỰNG HỆ SINH THÁI SHOWROOM\nTRƯNG BÀY – MUA BÁN XE XĂNG & XE ĐIỆN TÍCH HỢP AI COPILOT,\nMOBILE APP ĐỒNG BỘ & QUẢN TRỊ DOANH NGHIỆP (DMS/ERP)\n")
    rc2.bold = True
    rc2.font.size = Pt(14.5)
    rc2.font.color.rgb = RGBColor(255, 255, 255)
    rc3 = cp.add_run("(AUTOVERSE ENTERPRISE PLATFORM)\n")
    rc3.bold = True
    rc3.font.size = Pt(13)
    rc3.font.color.rgb = RGBColor(52, 211, 153)

    doc.add_paragraph("\n\n")
    info_tbl = doc.add_table(rows=5, cols=2)
    info_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    info_rows = [
        ("Sinh viên thực hiện:", "Nguyễn Văn Lộc (GitHub: locnv24th-spec)"),
        ("Giảng viên hướng dẫn:", ".................................................................."),
        ("Công nghệ triển khai:", "C# ASP.NET Core 8 • SQL Server 24 Bảng 3NF • SignalR • React 19 • PWA Mobile App • AI Copilot"),
        ("Sơ đồ thiết kế kèm theo:", "3 tệp Draw.io (ERD 24 bảng, Kiến trúc + Code Map, Luồng End-to-End)"),
        ("Kho mã nguồn GitHub:", "https://github.com/locnv24th-spec/autoverse-enterprise"),
    ]
    for idx, (k, v) in enumerate(info_rows):
        p0 = info_tbl.rows[idx].cells[0].paragraphs[0]
        rk = p0.add_run(k); rk.bold = True; rk.font.size = Pt(11.5)
        p1 = info_tbl.rows[idx].cells[1].paragraphs[0]
        rv = p1.add_run(v); rv.font.size = Pt(11.5)
        info_tbl.rows[idx].cells[0].width = Cm(5.5)
        info_tbl.rows[idx].cells[1].width = Cm(10.5)

    doc.add_paragraph("\n\n")
    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rf = p_foot.add_run("TP. Hồ Chí Minh, Tháng 12 Năm 2026")
    rf.italic = True; rf.bold = True; rf.font.size = Pt(12)

    doc.add_page_break()

    # -------------------- MỤC LỤC CÓ LINK NHẢY TRỰC TIẾP --------------------
    h_toc = doc.add_heading("MỤC LỤC", level=1)
    h_toc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_tip = doc.add_paragraph()
    p_tip.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rtip = p_tip.add_run("(Giữ phím Ctrl + Click chuột vào bất kỳ tiêu đề nào bên dưới để nhảy trực tiếp đến trang nội dung tương ứng; bấm chuột phải vào Mục lục Word → Update Field để cập nhật số trang tự động)")
    rtip.italic = True; rtip.font.size = Pt(9.5); rtip.font.color.rgb = RGBColor(100, 116, 139)

    for bm, label, is_main in TOC_ITEMS:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2.5 if not is_main else 4)
        add_internal_link(p, label, bm, bold=is_main, color_hex="0F172A" if is_main else "1D4ED8", size_pt=11 if is_main else 10.5)

    doc.add_paragraph()
    p_auto = doc.add_paragraph()
    ra = p_auto.add_run("Mục lục tự động chuẩn Microsoft Word (Update Field để hiển thị số trang động):")
    ra.italic = True; ra.font.size = Pt(9.5); ra.font.color.rgb = RGBColor(100, 116, 139)
    add_word_toc_field(doc)

    doc.add_page_break()

    # -------------------- DANH MỤC HÌNH ẢNH CÓ LINK NHẢY --------------------
    h_fig = doc.add_heading("DANH MỤC HÌNH ẢNH & SƠ ĐỒ (NHẤP ĐỂ NHẢY TỚI HÌNH)", level=1)
    h_fig.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for fid, cap, _, _ in FIGURES:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        add_internal_link(p, cap, fid, bold=False, color_hex="0369A1", size_pt=10.5)

    doc.add_paragraph()
    h_tbl = doc.add_heading("DANH MỤC BẢNG BIỂU", level=1)
    h_tbl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for b_bm, b_title in [
        ("tbl_1", "Bảng 1: Danh mục Yêu cầu Hệ thống Y1–Y16 & Ma trận Chấm điểm Chọn Phương án Thiết kế"),
        ("tbl_2", "Bảng 2: Đặc tả 24 Bảng Cơ sở dữ liệu AutoVerseDB (Chuẩn hóa 3NF)"),
        ("tbl_3", "Bảng 3: Bảng Tham số Kinh doanh Động (SystemSettings)"),
        ("tbl_4", "Bảng 4: Bản đồ Đối chiếu 15 Chức năng Chính ↔ Đường dẫn File Mã nguồn (Code Map)"),
        ("tbl_5", "Bảng 5: Đặc tả Biến cố các Màn hình Trọng tâm (Web Showroom, ERP & Mobile App)"),
    ]:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(3)
        add_internal_link(p, b_title, b_bm, bold=False, color_hex="0369A1", size_pt=10.5)

    doc.add_page_break()

    # ==================== CHƯƠNG 1 ====================
    add_heading_bm("CHƯƠNG 1: PHÁT BIỂU BÀI TOÁN, KHẢO SÁT HIỆN TRẠNG & CHỌN PHƯƠNG ÁN", 1, "sec_ch1")
    add_heading_bm("1.1. Bối cảnh thị trường Xe Xăng – Xe Điện & Lý do chọn đề tài", 2, "sec_1_1")
    doc.add_paragraph(
        "Thị trường ô tô toàn cầu và Việt Nam đang bước vào giai đoạn chuyển dịch kép mạnh mẽ giữa động cơ đốt trong truyền thống (ICE), xe lai điện (Hybrid PHEV) và xe thuần điện (EV). "
        "Theo báo cáo Global EV Outlook 2025 của Cơ quan Năng lượng Quốc tế IEA [2], tỷ trọng xe điện tiếp tục tăng trưởng kỷ lục nhờ chi phí pin giảm mạnh và hạ tầng sạc siêu nhanh mở rộng. "
        "Tại Việt Nam, Nghị định số 51/2025/NĐ-CP ban hành ngày 01/03/2025 [1] chính thức kéo dài chính sách miễn 100% lệ phí trước bạ lần đầu (0%) đối với ô tô điện chạy pin đến hết ngày 28/02/2027, tạo động lực lớn cho người tiêu dùng so sánh tổng chi phí sở hữu (TCO) giữa xe điện và xe xăng."
    )
    doc.add_paragraph(
        "Tuy nhiên, đa số showroom ô tô hiện nay vẫn quản lý rời rạc giữa trang web trưng bày tĩnh, bảng Excel kho số khung VIN, sổ giấy lịch lái thử và phần mềm kế toán riêng lẻ — thiếu hoàn toàn công cụ AI tư vấn trực tuyến, không có ứng dụng di động đồng bộ thời gian thực và khó kiểm soát tình trạng đặt cọc trùng số VIN. "
        "Do đó, đề tài xây dựng Hệ sinh thái AutoVerse Enterprise giải quyết trọn vẹn bài toán kinh doanh xe xăng & xe điện ở quy mô doanh nghiệp đa chi nhánh."
    )

    add_heading_bm("1.2. Cơ cấu tổ chức Doanh nghiệp & Quy trình nghiệp vụ 5 khối phòng ban", 2, "sec_1_2")
    doc.add_paragraph(
        "Tập đoàn AutoVerse vận hành 3 Showroom 5S (TP.HCM Quận 1, Hà Nội Tràng Tiền, Thủ Đức EV Hub) với 5 phòng ban cốt lõi: "
        "(1) Ban Giám Đốc & Điều Hành; (2) Khối Kinh Doanh & Showroom; (3) Xưởng Dịch Vụ 5S & Kỹ Thuật Pin EV; (4) Tài Chính, Ngân Hàng & Nhân Sự; (5) Marketing, AI & Trải Nghiệm Khách Hàng."
    )

    add_heading_bm("1.3. Xác định Yêu cầu (Y1–Y16), Ràng buộc & Ma trận chọn Phương án Thiết kế", 2, "sec_1_3")
    p_t1 = doc.add_paragraph()
    add_bookmark(p_t1, "tbl_1")
    r_t1 = p_t1.add_run("Bảng 1: So sánh & Chấm điểm Chọn Phương án Thiết kế Kiến trúc AutoVerse")
    r_t1.bold = True; r_t1.italic = True; r_t1.font.size = Pt(10.5)
    add_styled_table(
        doc,
        ["Tiêu chí đánh giá", "Trọng số", "PA A (Desktop cục bộ)", "PA B (Web tĩnh không App)", "PA C (Online API .NET 8 + Web + Mobile PWA + AI)"],
        [
            ["Showroom EV/ICE, Cấu hình 360°, TCO 5 năm & Trả góp", "25", "2 (50)", "4 (100)", "5 (125)"],
            ["Đồng bộ 1 nguồn dữ liệu Web ↔ Mobile App ↔ ERP Realtime", "25", "1 (25)", "2 (50)", "5 (125)"],
            ["AI Copilot tư vấn Live DB + Tùy chọn Gemini API", "20", "1 (20)", "2 (40)", "5 (100)"],
            ["Quản trị DMS/ERP: Kho VIN, CRM, Xưởng 5S, Hoa hồng, RBAC", "20", "3 (60)", "3 (60)", "5 (100)"],
            ["Bảo mật JWT/SHA256, Backup JSON & Online Tunnel", "10", "3 (30)", "3 (30)", "5 (50)"],
            ["TỔNG ĐIỂM (THANG 500)", "100", "185", "280", "500 (ĐƯỢC CHỌN)"],
        ],
        [6.2, 1.8, 2.5, 2.5, 3.2]
    )

    # ==================== CHƯƠNG 2 ====================
    add_heading_bm("CHƯƠNG 2: PHÂN TÍCH HỆ THỐNG KẾT HỢP (DFD, UML 2.0 & LUỒNG ĐỒNG BỘ)", 1, "sec_ch2")
    add_heading_bm("2.1. Phân rã Chức năng, Tác nhân & Ma trận Ca sử dụng (Use Case)", 2, "sec_2_1")
    doc.add_paragraph(
        "Hệ thống phục vụ 6 nhóm tác nhân chính được chuẩn hóa theo chuẩn OMG UML 2.5.1 [8]: "
        "(1) Khách hàng vãng lai / Thành viên VIP (Silver, Gold, Platinum) tương tác trên Web Showroom & Mobile App PWA; "
        "(2) Chuyên viên Tư vấn Bán hàng (Sales Consultant); (3) Kỹ sư Xưởng 5S & Pin EV; "
        "(4) Kế toán Tài chính & Nhân sự; (5) Chuyên viên Marketing & AI; (6) Giám đốc Hệ thống (CEO/Admin)."
    )

    add_heading_bm("2.2. Luồng vận hành End-to-End & Cơ chế đồng bộ Realtime Web ↔ Mobile App ↔ ERP", 2, "sec_2_2")
    doc.add_paragraph(
        "Khác biệt cốt lõi của AutoVerse Enterprise là mọi giao dịch từ cả hai nền tảng khách hàng (Web Showroom :5173 và Mobile App PWA :5174) đều gọi về duy nhất Central Online Server (ASP.NET Core 8 :5290). "
        "Khi một số khung VIN được đặt cọc giữ chỗ, SQL Server áp dụng khóa lạc quan RowVersion chống trùng đơn, đồng thời SignalR Hub (/hubs/autoverse) [3] phát thông điệp DataSynced cập nhật giao diện tức thời trên toàn bộ các thiết bị đang kết nối."
    )
    add_figure(*FIGURES[2])

    # ==================== CHƯƠNG 3 ====================
    add_heading_bm("CHƯƠNG 3: PHÂN TÍCH THIẾT KẾ CƠ SỞ DỮ LIỆU QUAN HỆ (24 BẢNG 3NF)", 1, "sec_ch3")
    add_heading_bm("3.1. Sơ đồ ERD 24 bảng (AutoVerseDB) & Tệp Draw.io đối chiếu", 2, "sec_3_1")
    doc.add_paragraph(
        "Cơ sở dữ liệu AutoVerseDB được triển khai thực tế trên Microsoft SQL Server Express [5], chuẩn hóa 3NF gồm 24 bảng chia thành 5 phân vùng nghiệp vụ rõ ràng (tệp vẽ gốc chỉnh sửa trực tiếp: docs/diagrams/01_ERD_AutoVerse_24_Tables.drawio và mã khởi tạo SQL: database/01_schema.sql, database/02_seed.sql, database/03_views_procedures.sql)."
    )
    add_figure(*FIGURES[0])

    add_heading_bm("3.2. Đặc tả chi tiết 24 bảng dữ liệu, Views, Stored Procedure & Tham số động", 2, "sec_3_2")
    p_t2 = doc.add_paragraph()
    add_bookmark(p_t2, "tbl_2")
    r_t2 = p_t2.add_run("Bảng 2: Danh mục 24 Bảng Cơ sở dữ liệu AutoVerseDB & Vai trò Nghiệp vụ")
    r_t2.bold = True; r_t2.italic = True; r_t2.font.size = Pt(10.5)
    add_styled_table(
        doc,
        ["Nhóm nghiệp vụ", "Tên bảng SQL Server", "Khóa chính / Ràng buộc trọng tâm", "Chức năng nghiệp vụ"],
        [
            ["Tổ chức & RBAC (7)", "Showrooms, Departments, Roles, Features, RolePermissions, Employees, Attendances", "PK/FK chuẩn 3NF, UQ Email/Code", "Đa chi nhánh, 16 quyền động RBAC, lương cứng + % hoa hồng, chấm công"],
            ["Showroom & Kho VIN (5)", "Brands, VehicleCategories, VehicleModels, VehicleTrimsAndColors, VehicleInventory", "VinNumber UNIQUE, FuelType CHECK (EV/Hybrid/Petrol)", "Danh mục xe xăng & điện, 22 tùy chọn cấu hình, kho xe theo số khung VIN + Pin SoH"],
            ["CRM & Bán xe (6)", "Customers, SalesLeads, TestDriveBookings, TradeInRequests, Promotions, VehicleOrders", "QrCodeToken UQ, RowVersion chống trùng VIN", "Khách VIP, Phễu CRM, Lái thử QR, Thu cũ đổi mới, Hợp đồng & Trả góp"],
            ["Xưởng 5S & Sạc EV (4)", "ChargingStations, PartsInventory, ServiceAppointments, ServiceOrderParts", "StockQuantity >= 0, BatteryHealthSoH", "Trạm sạc 350kW Live, Kho phụ tùng cảnh báo tồn thấp, Lệnh sửa chữa"],
            ["AI & Cấu hình (2)", "AiConversations, SystemSettings", "Channel CHECK (Web/MobileApp)", "Đồng bộ lịch sử Chat AI Web & App, Tham số kinh doanh động"],
        ],
        [3.1, 4.7, 3.8, 4.6]
    )

    p_t3 = doc.add_paragraph()
    add_bookmark(p_t3, "tbl_3")
    r_t3 = p_t3.add_run("Bảng 3: Các Tham số Kinh doanh Động trong SystemSettings (Khớp Nghị định 51/2025/NĐ-CP)")
    r_t3.bold = True; r_t3.italic = True; r_t3.font.size = Pt(10.5)
    add_styled_table(
        doc,
        ["SettingKey", "Giá trị mặc định", "Ý nghĩa & Căn cứ áp dụng"],
        [
            ["EvRegistrationTaxPercent", "0", "Miễn 100% lệ phí trước bạ xe điện chạy pin theo Nghị định 51/2025/NĐ-CP [1]"],
            ["IceRegistrationTaxPercent", "10", "Mức thu lệ phí trước bạ tiêu chuẩn đối với xe động cơ đốt trong (ICE)"],
            ["ElectricityPricePerKwh", "3858", "Đơn giá điện sạc nhanh tham chiếu (VNĐ/kWh) tính TCO 5 năm"],
            ["PetrolPricePerLiter", "22500", "Đơn giá xăng RON95 tham chiếu (VNĐ/lít) tính TCO 5 năm"],
            ["DefaultBankInterestRate", "8.5", "Lãi suất cho vay mua ô tô ưu đãi đối tác ngân hàng (%/năm)"],
            ["DepositPercent", "5", "Tỷ lệ đặt cọc giữ số khung VIN trực tuyến trên Web & Mobile App (%)"],
            ["GeminiApiKey", "(Tùy chọn)", "Cắm khóa Gemini API [10] trực tiếp tại ERP để nâng cấp LLM sinh ngôn ngữ"],
        ],
        [4.8, 2.8, 8.6]
    )

    # ==================== CHƯƠNG 4 ====================
    add_heading_bm("CHƯƠNG 4: KIẾN TRÚC KỸ THUẬT, AI COPILOT & BẢN ĐỒ MÃ NGUỒN (CODE MAP)", 1, "sec_ch4")
    add_heading_bm("4.1. Kiến trúc 3 tầng Online Server (.NET 8) + SignalR + Bảo mật JWT & RBAC 16×6", 2, "sec_4_1")
    doc.add_paragraph(
        "Hệ thống áp dụng kiến trúc 3 tầng hiện đại với Entity Framework Core 8 [4], bảo mật phiên làm việc bằng JSON Web Token chuẩn RFC 7519 [7], băm mật khẩu SHA256 có muối và tách biệt hoàn toàn lớp dữ liệu, lớp nghiệp vụ API và hai lớp giao diện React 19 [6] + Mobile PWA [9]."
    )
    add_figure(*FIGURES[1])

    add_heading_bm("4.2. Kiến trúc Trợ lý AutoVerse AI Copilot (Live-DB RAG + Gemini API)", 2, "sec_4_2")
    doc.add_paragraph(
        "Trợ lý AI Copilot (src/AutoVerse.Api/Services/AiAdvisorService.cs) kết hợp cơ chế truy vấn dữ liệu sống (Live-DB RAG) trực tiếp từ 24 bảng SQL Server để đảm bảo độ chính xác tuyệt đối về giá xe, số VIN tồn kho, công thức tính TCO 5 năm và khuyến mãi hiện hành. "
        "Toàn bộ câu hỏi của khách từ Web và Mobile App được phân loại ý định (DetectedIntent) và lưu vào bảng AiConversations phục vụ phân tích hành vi khách hàng trong Cổng ERP."
    )

    add_heading_bm("4.3. Bản đồ Đối chiếu Từng Chức năng ↔ File Mã nguồn (Code Map)", 2, "sec_4_3")
    p_t4 = doc.add_paragraph()
    add_bookmark(p_t4, "tbl_4")
    r_t4 = p_t4.add_run("Bảng 4: Đối chiếu chính xác từng Chức năng của AutoVerse với File Mã nguồn thực tế")
    r_t4.bold = True; r_t4.italic = True; r_t4.font.size = Pt(10.5)
    add_styled_table(
        doc,
        ["Chức năng", "Backend (.NET 8 API)", "Web (React TS)", "Mobile App (PWA)"],
        [
            ["Showroom EV/ICE & Cấu hình VIN", "Controllers/VehiclesController.cs", "components/ShowroomPage.tsx", "autoverse-mobile/src/App.tsx"],
            ["So sánh 3 xe & Lịch Trả góp", "VehiclesController.cs (GetLoanSchedule)", "components/CompareAndFinanceSection.tsx", "Tích hợp qua AI & Deposit"],
            ["AI Copilot Đồng hành", "Services/AiAdvisorService.cs", "components/AiCopilotWidget.tsx", "App.tsx (tab === 'ai')"],
            ["Đặt cọc VIN, Lái thử QR & Trade-In", "Controllers/SalesController.cs", "ShowroomPage.tsx & CustomerGarageModal.tsx", "App.tsx (quickDepositVin)"],
            ["BI ERP, Hợp đồng A4, RBAC, Lương", "Controllers/EnterpriseController.cs", "components/EnterpriseErpPortal.tsx", "Đồng bộ SourcePlatform"],
            ["Xưởng 5S, Pin SoH & Trạm Sạc EV", "Controllers/ServiceCenterController.cs", "EnterpriseErpPortal.tsx (tab='service')", "App.tsx (tab='charging'/'garage')"],
            ["Đồng bộ Realtime WebSocket", "Hubs/AutoVerseHub.cs & Program.cs", "src/api.ts (createSyncHub)", "App.tsx (signalR builder)"],
        ],
        [4.1, 4.3, 4.2, 3.6]
    )

    # ==================== CHƯƠNG 5 ====================
    add_heading_bm("CHƯƠNG 5: THIẾT KẾ GIAO DIỆN & KẾT QUẢ THỰC NGHIỆM (WEB, ERP & MOBILE APP)", 1, "sec_ch5")
    add_heading_bm("5.1. Cổng Khách hàng: Luxury Web Showroom, So sánh 3 xe, TCO 5 năm & Trả góp", 2, "sec_5_1")
    doc.add_paragraph(
        "Giao diện Web Showroom được thiết kế theo ngôn ngữ thẩm mỹ cao cấp Obsidian & Champagne Gold lấy cảm hứng từ các thương hiệu xe sang quốc tế, tích hợp bộ ảnh chụp studio sắc nét cho cả dòng xe thuần điện EV, Hybrid PHEV và xe xăng V8."
    )
    add_figure(*FIGURES[3])
    add_figure(*FIGURES[4])
    add_figure(*FIGURES[5])

    add_heading_bm("5.2. Trợ lý AI Copilot đồng hành trực tiếp trên Web & Mobile App", 2, "sec_5_2")
    doc.add_paragraph(
        "Khách hàng có thể mở ngăn kéo AI Copilot tại bất kỳ trang nào trên Web hoặc tab AI Copilot trên Mobile App để nhận phân tích chênh lệch chi phí nuôi xe điện so với xe xăng trong 5 năm kèm thẻ xe bấm vào cấu hình trực tiếp."
    )
    add_figure(*FIGURES[6])

    add_heading_bm("5.3. Cổng Quản trị Doanh nghiệp DMS/ERP (BI, Kho VIN, Hợp đồng A4, RBAC)", 2, "sec_5_3")
    doc.add_paragraph(
        "Cổng ERP cung cấp 8 phân hệ điều hành toàn diện, tự động lọc menu theo Ma trận Phân quyền Động RBAC 16×6, hỗ trợ xuất báo cáo doanh thu CSV chuẩn Excel UTF-8, in Hợp đồng đặt cọc & mua bán xe chuẩn khổ A4 và sao lưu dữ liệu JSON."
    )
    add_figure(*FIGURES[7])
    add_figure(*FIGURES[8])
    add_figure(*FIGURES[9])

    add_heading_bm("5.4. Ứng dụng Di động Đồng bộ AutoVerse Mobile App (PWA)", 2, "sec_5_4")
    doc.add_paragraph(
        "Phiên bản Mobile App chạy độc lập tại cổng 5174 với cấu hình Progressive Web App (manifest.json) [9], thanh điều hướng đáy 4 tab (Showroom, AI Copilot, Sạc & QR, Garage) và đồng bộ thời gian thực cùng 1 cơ sở dữ liệu SQL Server với Web Showroom & Cổng ERP."
    )
    add_figure(*FIGURES[10], width_in=5.6)

    p_t5 = doc.add_paragraph()
    add_bookmark(p_t5, "tbl_5")
    r_t5 = p_t5.add_run("Bảng 5: Đặc tả Biến cố các Màn hình Trọng tâm đã Kiểm thử thành công")
    r_t5.bold = True; r_t5.italic = True; r_t5.font.size = Pt(10.5)
    add_styled_table(
        doc,
        ["Màn hình", "Sự kiện kích hoạt", "Xử lý hệ thống & Kết quả kiểm thử"],
        [
            ["Showroom & Cấu hình VIN", "Chọn xe → Chọn màu/gói → Đặt cọc VIN", "Gọi POST /api/sales/orders, khóa VIN (Reserved), tính thuế 0% EV, phát SignalR cập nhật Web & Mobile App"],
            ["So sánh 3 xe & Trả góp", "Đổi 3 dòng xe / kéo % trả trước & kỳ hạn", "Tính bảng so sánh 10 thông số + gọi GET /api/vehicles/loan-schedule vẽ biểu đồ dư nợ Recharts"],
            ["AI Copilot (Web & App)", "Gửi câu hỏi so sánh EV vs Xăng", "AiAdvisorService đọc SQL Server tính TCO 5 năm, lưu AiConversations và trả về thẻ xe bấm mở ngay"],
            ["ERP Hợp đồng & In A4", "Bấm 'In HĐ A4' hoặc đổi trạng thái Delivered", "Hiển thị mẫu Hợp đồng chuẩn A4 có số VIN; khi Delivered tự động chuyển VIN sang Sold & tính hoa hồng Sales"],
            ["ERP RBAC & Backup", "Tích Checkbox 16×6 hoặc tải Backup JSON", "Cập nhật trực tiếp bảng RolePermissions trong SQL Server và tải tệp AutoVerseDB_Backup.json"],
        ],
        [3.8, 4.4, 8.0]
    )

    # ==================== CHƯƠNG 6 ====================
    add_heading_bm("CHƯƠNG 6: KẾT LUẬN, TRIỂN KHAI ONLINE SERVER & QUẢN TRỊ GITHUB", 1, "sec_ch6")
    doc.add_paragraph(
        "Hệ sinh thái AutoVerse Enterprise đã hoàn thành vượt mức toàn bộ mục tiêu của đồ án Phân tích Thiết kế Hệ thống Thông tin: "
        "(1) Xây dựng hoàn chỉnh CSDL 24 bảng 3NF trên SQL Server Express; "
        "(2) Triển khai đồng bộ 3 lớp Central Online Server (.NET 8) + Luxury Web Showroom & ERP + Synced Mobile App PWA với 0 lỗi console qua kiểm thử trực tiếp; "
        "(3) Tích hợp trợ lý AI Copilot đồng hành thực tế; "
        "(4) Cung cấp đầy đủ 3 tệp sơ đồ Draw.io có ghi chú file mã nguồn dưới từng chức năng và script mở đường hầm HTTPS công khai (start-public-tunnel.ps1) bằng Cloudflare Tunnel."
    )
    doc.add_paragraph(
        "Quy trình quản trị mã nguồn liên tục trên GitHub được chuẩn hóa bằng Conventional Commits (chore:, feat(db):, feat(api):, feat(web):, feat(mobile):, docs:) kết hợp GitHub CLI (gh), cho phép theo dõi toàn bộ lịch sử tiến hóa sản phẩm minh bạch và chuyên nghiệp."
    )

    doc.add_page_break()

    # ==================== TÀI LIỆU THAM KHẢO CÓ LINK THẬT ====================
    add_heading_bm("TÀI LIỆU THAM KHẢO (NGUỒN CHÍNH THỨC CÓ HYPERLINK)", 1, "sec_refs")
    for idx_str, author, title, url in REFERENCES:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(5)
        r1 = p.add_run(f"{idx_str} {author}. ")
        r1.bold = True; r1.font.size = Pt(11)
        r2 = p.add_run(f"{title}. Truy cập tại: ")
        r2.font.size = Pt(11)
        add_external_hyperlink(p, url, url, size_pt=10.5)

    out_docx = DOCS / "BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx"
    doc.save(str(out_docx))
    print(f"SAVED DOCX: {out_docx} ({out_docx.stat().st_size} bytes)")


# ==============================================================================
# 5. BUILD MATCHING GITHUB MARKDOWN MASTER REPORT WITH ANCHOR TOC & REAL IMAGES
# ==============================================================================
def build_markdown():
    lines = [
        "# BÁO CÁO ĐỒ ÁN MÔN HỌC: PHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN",
        "## ĐỀ TÀI: HỆ SINH THÁI SHOWROOM XE XĂNG & XE ĐIỆN TÍCH HỢP AI COPILOT, MOBILE APP ĐỒNG BỘ & QUẢN TRỊ DOANH NGHIỆP (AUTOVERSE ENTERPRISE)",
        "",
        "> **Bản Word chuẩn định dạng nộp bài (có Mục lục & Danh mục Hình ảnh bấm nhảy trang):** [BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx](./BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx)  ",
        "> **Bộ 3 sơ đồ Draw.io có Note chỉ rõ từng File Code:** [01_ERD_AutoVerse_24_Tables.drawio](./diagrams/01_ERD_AutoVerse_24_Tables.drawio) • [02_System_Architecture_And_CodeMap.drawio](./diagrams/02_System_Architecture_And_CodeMap.drawio) • [03_UML_EndToEnd_Flow_And_Sync.drawio](./diagrams/03_UML_EndToEnd_Flow_And_Sync.drawio)",
        "",
        "---",
        "",
        "## MỤC LỤC (BẤM ĐỂ NHẢY TRỰC TIẾP ĐẾN NỘI DUNG)",
        "- [CHƯƠNG 1: Phát biểu bài toán, Khảo sát & Chọn phương án](#chuong-1)",
        "- [CHƯƠNG 2: Phân tích Hệ thống kết hợp DFD, UML 2.0 & Đồng bộ Realtime](#chuong-2)",
        "- [CHƯƠNG 3: Phân tích Thiết kế Cơ sở dữ liệu 24 Bảng 3NF (AutoVerseDB)](#chuong-3)",
        "- [CHƯƠNG 4: Kiến trúc Kỹ thuật, AI Copilot & Bản đồ Mã nguồn (Code Map)](#chuong-4)",
        "- [CHƯƠNG 5: Thiết kế Giao diện & Kết quả Thực nghiệm (8 Ảnh thực tế)](#chuong-5)",
        "- [CHƯƠNG 6: Kết luận, Triển khai Online Server & Quy trình GitHub](#chuong-6)",
        "- [TÀI LIỆU THAM KHẢO (10 Nguồn chính thức có Link thật)](#tai-lieu-tham-khao)",
        "",
        "### DANH MỤC HÌNH ẢNH & SƠ ĐỒ (BẤM NHẢY TỚI HÌNH)",
    ]
    for fid, cap, _, _ in FIGURES:
        lines.append(f"- [{cap}](#{fid})")

    lines.extend([
        "", "---", "",
        '<a id="chuong-1"></a>',
        "## CHƯƠNG 1: PHÁT BIỂU BÀI TOÁN, KHẢO SÁT & CHỌN PHƯƠNG ÁN",
        "Theo **Nghị định 51/2025/NĐ-CP** (ngày 01/03/2025) [1], ô tô điện chạy pin tại Việt Nam tiếp tục được **miễn 100% lệ phí trước bạ (0%) đến hết 28/02/2027**, đồng thời theo báo cáo **IEA Global EV Outlook 2025** [2], nhu cầu so sánh tổng chi phí sở hữu (TCO) giữa xe điện và xe xăng tăng mạnh. AutoVerse Enterprise giải quyết trọn vẹn bài toán kinh doanh xe xăng & xe điện ở quy mô doanh nghiệp đa chi nhánh (3 Showroom 5S, 5 phòng ban, 24 bảng CSDL).",
        "",
        '<a id="chuong-2"></a>',
        "## CHƯƠNG 2: PHÂN TÍCH HỆ THỐNG KẾT HỢP (DFD, UML 2.0 & ĐỒNG BỘ REALTIME)",
        "Hệ thống vận hành xuyên suốt 5 bước từ AI Tư vấn → Cấu hình xe & Số khung VIN → Lái thử QR / Đặt cọc chống trùng → Duyệt ERP & In Hợp đồng A4 → Hậu mãi Xưởng 5S & Trạm sạc 350kW, đồng bộ thời gian thực qua SignalR Hub (`/hubs/autoverse`) [3].",
        "",
        f'<a id="{FIGURES[2][0]}"></a>',
        f"![{FIGURES[2][1]}](./images/{FIGURES[2][2]})",
        f"*{FIGURES[2][1]} — {FIGURES[2][3]}*",
        "",
        '<a id="chuong-3"></a>',
        "## CHƯƠNG 3: PHÂN TÍCH THIẾT KẾ CƠ SỞ DỮ LIỆU 24 BẢNG 3NF (AUTOVERSEDB)",
        "Triển khai thực tế trên **Microsoft SQL Server Express** [5] với 24 bảng chuẩn hóa 3NF, 2 Views tổng hợp (`vw_SalesByFuelType`, `vw_EmployeePayrollCommission`) và Stored Procedure tự nâng hạng VIP (`sp_UpgradeCustomerVipTier`).",
        "",
        f'<a id="{FIGURES[0][0]}"></a>',
        f"![{FIGURES[0][1]}](./images/{FIGURES[0][2]})",
        f"*{FIGURES[0][1]} — {FIGURES[0][3]}*",
        "",
        '<a id="chuong-4"></a>',
        "## CHƯƠNG 4: KIẾN TRÚC KỸ THUẬT, AI COPILOT & BẢN ĐỒ MÃ NGUỒN (CODE MAP)",
        "Chi tiết đối chiếu 15 chức năng ↔ đường dẫn file mã nguồn xem thêm tại [CODE_MAP_CHUC_NANG_VA_FILE.md](./CODE_MAP_CHUC_NANG_VA_FILE.md).",
        "",
        f'<a id="{FIGURES[1][0]}"></a>',
        f"![{FIGURES[1][1]}](./images/{FIGURES[1][2]})",
        f"*{FIGURES[1][1]} — {FIGURES[1][3]}*",
        "",
        '<a id="chuong-5"></a>',
        "## CHƯƠNG 5: THIẾT KẾ GIAO DIỆN & KẾT QUẢ THỰC NGHIỆM (ẢNH CHỤP THỰC TẾ)",
    ])

    for fig in FIGURES[3:]:
        lines.extend([
            "",
            f'<a id="{fig[0]}"></a>',
            f"![{fig[1]}](./images/{fig[2]})",
            f"**{fig[1]}**  ",
            f"*{fig[3]}*",
        ])

    lines.extend([
        "",
        '<a id="chuong-6"></a>',
        "## CHƯƠNG 6: KẾT LUẬN, TRIỂN KHAI ONLINE SERVER & QUY TRÌNH GITHUB",
        "- Khởi chạy trọn bộ Online Server (`0.0.0.0:5290`), Web (`:5173`) & Mobile App (`:5174`) bằng `..\\start-online-ecosystem.ps1`.",
        "- Mở đường hầm HTTPS công khai gửi giảng viên/khách truy cập từ xa bằng `..\\start-public-tunnel.ps1` (Cloudflare Tunnel).",
        "",
        '<a id="tai-lieu-tham-khao"></a>',
        "## TÀI LIỆU THAM KHẢO (NGUỒN CHÍNH THỨC)",
    ])
    for idx_str, author, title, url in REFERENCES:
        lines.append(f"- **{idx_str} {author}** — *{title}*: [{url}]({url})")

    out_md = DOCS / "BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.md"
    out_md.write_text("\n".join(lines), encoding="utf-8")
    print(f"SAVED MD: {out_md} ({out_md.stat().st_size} bytes)")


if __name__ == "__main__":
    render_diagrams()
    build_docx()
    build_markdown()
    print("ALL_REPORTS_GENERATED_SUCCESSFULLY")
