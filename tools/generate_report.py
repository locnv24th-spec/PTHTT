import os
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from docx import Document
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls

ROOT = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise")
DOCS_DIR = ROOT / "docs"
IMG_DIR = DOCS_DIR / "images"
IMG_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

# ==============================================================================
# PART 1: RENDER 6 PUBLICATION-GRADE 240-DPI ARCHITECTURAL & FULL 28-TABLE ERD
# ==============================================================================
def draw_box(ax, x, y, w, h, title, body, fc="#FFFFFF", ec="#1E3A8A", header_fc="#1E3A8A",
             title_color="#FFFFFF", body_color="#111827", title_fs=8.5, body_fs=7.2, note=None):
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.10",
                                  facecolor=fc, edgecolor=ec, linewidth=1.5, zorder=2)
    ax.add_patch(rect)
    hh = min(0.42, h * 0.34)
    hrect = patches.FancyBboxPatch((x, y + h - hh), w, hh, boxstyle="round,pad=0.02,rounding_size=0.08",
                                   facecolor=header_fc, edgecolor=ec, linewidth=1.2, zorder=3)
    ax.add_patch(hrect)
    ax.text(x + w / 2, y + h - hh / 2, title, color=title_color, fontsize=title_fs,
            fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(x + 0.12, y + h - hh - 0.10, body, color=body_color, fontsize=body_fs,
            ha="left", va="top", linespacing=1.32, zorder=4)
    if note:
        nrect = patches.FancyBboxPatch((x, y - 0.44), w, 0.38, boxstyle="round,pad=0.02,rounding_size=0.06",
                                       facecolor="#FEF3C7", edgecolor="#D97706", linewidth=1.0, zorder=3)
        ax.add_patch(nrect)
        ax.text(x + w / 2, y - 0.25, note, color="#78350F", fontsize=6.6, fontweight="bold",
                ha="center", va="center", zorder=4)


def draw_erd_table(ax, x, y, w, h, title, cols, header_fc, ec):
    """Draw a crisp academic ERD entity table box with PK/FK formatting."""
    rect = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.015,rounding_size=0.07",
                                  facecolor="#FFFFFF", edgecolor=ec, linewidth=1.4, zorder=3)
    ax.add_patch(rect)
    hh = 0.34
    hrect = patches.Rectangle((x, y + h - hh), w, hh, facecolor=header_fc, edgecolor=ec, linewidth=1.0, zorder=4)
    ax.add_patch(hrect)
    ax.text(x + w / 2, y + h - hh / 2, title, color="#FFFFFF", fontsize=7.6, fontweight="bold",
            ha="center", va="center", zorder=5)

    avail = h - hh - 0.08
    step = avail / max(1, len(cols))
    for i, (key_tag, col_text) in enumerate(cols):
        cy = y + h - hh - 0.05 - (i + 0.5) * step
        if key_tag == "PK":
            ax.text(x + 0.07, cy, "PK", color="#B45309", fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=5)
            ax.text(x + 0.36, cy, col_text, color="#111827", fontsize=6.4, fontweight="bold", ha="left", va="center", zorder=5)
        elif key_tag == "PK,FK":
            ax.text(x + 0.06, cy, "PF", color="#7C3AED", fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=5)
            ax.text(x + 0.36, cy, col_text, color="#1F2937", fontsize=6.4, fontweight="bold", ha="left", va="center", zorder=5)
        elif key_tag == "FK":
            ax.text(x + 0.07, cy, "FK", color="#0369A1", fontsize=6.3, fontweight="bold", ha="left", va="center", zorder=5)
            ax.text(x + 0.36, cy, col_text, color="#0F172A", fontsize=6.3, style="italic", ha="left", va="center", zorder=5)
        elif key_tag == "UQ":
            ax.text(x + 0.07, cy, "UQ", color="#047857", fontsize=6.2, fontweight="bold", ha="left", va="center", zorder=5)
            ax.text(x + 0.36, cy, col_text, color="#1F2937", fontsize=6.3, ha="left", va="center", zorder=5)
        else:
            ax.text(x + 0.12, cy, col_text, color="#374151", fontsize=6.2, ha="left", va="center", zorder=5)


def connect_orth(ax, p1, p2, color="#475569", lw=1.2, ls="-", label=None, mid_x=None, mid_y=None):
    """Draw clean orthogonal relationship connector with cardinality markers."""
    x1, y1 = p1
    x2, y2 = p2
    if mid_x is not None:
        xs = [x1, mid_x, mid_x, x2]
        ys = [y1, y1, y2, y2]
    elif mid_y is not None:
        xs = [x1, x1, x2, x2]
        ys = [y1, mid_y, mid_y, y2]
    else:
        mx = (x1 + x2) / 2
        xs = [x1, mx, mx, x2]
        ys = [y1, y1, y2, y2]
    ax.plot(xs, ys, color=color, linewidth=lw, linestyle=ls, zorder=2)
    ax.scatter([x1], [y1], s=14, color=color, marker="o", zorder=6)
    ax.scatter([x2], [y2], s=22, color=color, marker="D", zorder=6)
    if label:
        lx = xs[1] if mid_x is not None else (x1 + x2) / 2
        ly = ys[1] if mid_y is not None else (y1 + y2) / 2
        ax.text(lx, ly + 0.09, label, fontsize=5.8, color=color, fontweight="bold",
                ha="center", va="center", bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=0.6), zorder=6)


def generate_all_diagrams():
    # --- FIG 1: ORG CHART + BFD FUNCTIONAL HIERARCHY ---
    fig, ax = plt.subplots(figsize=(14.5, 7.6), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(7.25, 7.28, "SƠ ĐỒ PHÂN CẤP CHỨC NĂNG (BFD) & CƠ CẤU TỔ CHỨC HỆ THỐNG AUTOVERSE ENTERPRISE",
            color="#0F172A", fontsize=12.5, fontweight="bold", ha="center", va="center")
    ax.text(7.25, 6.96, "Hợp nhất 5 Khối Nghiệp vụ: Showroom Hạng sang • Kinh doanh & Auto-Priority • Xưởng 5S & EV • AI Quản trị • Quản trị RBAC",
            color="#475569", fontsize=9.0, ha="center", va="center")

    draw_box(ax, 4.75, 5.75, 5.0, 0.90, "HỆ THỐNG AUTOVERSE ATELIER & AUTONOMOUS DMS",
             "Showroom Xe Điện EV / Hybrid / Xe Xăng • AI Copilot • Mobile PWA • SQL Server 28 Bảng",
             fc="#F8FAFC", ec="#B45309", header_fc="#1E293B", title_fs=9.0, body_fs=7.6)

    cols = [
        (0.25, "1. SHOWROOM & SẢN PHẨM", "#1D4ED8",
         "1.1 Trưng bày 8 xe EV/Hybrid/ICE\n1.2 Tìm kiếm, Lọc & Sort Auto-Priority\n1.3 Cấu hình Bespoke & Chọn VIN FIFO\n1.4 Tính lăn bánh Tỉnh/Thành & In A4\n1.5 So sánh 3 xe, TCO 5 năm & Trả góp"),
        (3.10, "2. KINH DOANH & CRM SLA", "#047857",
         "2.1 Đặt lịch Lái thử Riêng (QR Pass)\n2.2 Phễu CRM Auto-Priority (0–100đ)\n2.3 Đặt cọc khóa VIN (RowVersion)\n2.4 Thẩm định & Duyệt Thu cũ Trade-In\n2.5 Xuất Hợp đồng A4 & Hoa hồng"),
        (5.95, "3. HẬU MÃI 5S & SẠC EV", "#0E7490",
         "3.1 Đặt lịch Bảo dưỡng Xưởng 5S\n3.2 Chẩn đoán Sức khỏe Pin EV (SoH %)\n3.3 Quản lý Kho Phụ tùng & Pin EV\n3.4 Điều phối Trạm sạc Siêu nhanh 350kW\n3.5 Tự động cảnh báo & nhập vật tư"),
        (8.80, "4. AI & AUTO-ƯU TIÊN", "#6D28D9",
         "4.1 AI Concierge tư vấn khách (RAG)\n4.2 Auto-Priority Engine & SLA 15p\n4.3 Cân bằng tải Auto-Dispatch nhân sự\n4.4 AI Executive Copilot hỏi đáp quản trị\n4.5 Thực thi 1 chạm Chỉ thị AI Ops"),
        (11.65, "5. QUẢN TRỊ, HR & RBAC", "#B45309",
         "5.1 Báo cáo BI, Xuất CSV & In A4\n5.2 Quản lý Tài khoản Nhân sự & Admin\n5.3 Chấm công, KPI & Bảng lương\n5.4 Ma trận RBAC 2 cấp (18×6 Xem/Sửa)\n5.5 Nhật ký Kiểm toán & Backup JSON"),
    ]
    ax.plot([7.25, 7.25], [5.75, 5.35], color="#334155", lw=1.8)
    ax.plot([1.55, 12.95], [5.35, 5.35], color="#334155", lw=1.8)
    for x, title, color, body in cols:
        cx = x + 1.30
        ax.plot([cx, cx], [5.35, 4.95], color=color, lw=1.8)
        draw_box(ax, x, 1.85, 2.60, 3.10, title, body, fc="#FFFFFF", ec=color, header_fc=color, title_fs=7.8, body_fs=7.3)

    # Bottom Org Strip
    org_rect = patches.FancyBboxPatch((0.25, 0.35), 14.0, 1.10, boxstyle="round,pad=0.03,rounding_size=0.10",
                                      facecolor="#F1F5F9", edgecolor="#64748B", linewidth=1.2)
    ax.add_patch(org_rect)
    ax.text(7.25, 1.22, "CƠ CẤU PHÒNG BAN & 6 CHỨC DANH TRỰC TIẾP VẬN HÀNH HỆ THỐNG (ĐỐI CHIẾU BẢNG Departments & Roles)",
            color="#0F172A", fontsize=8.5, fontweight="bold", ha="center", va="center")
    ax.text(7.25, 0.72,
            "[1] Ban Giám đốc & Điều hành (CEO/Admin • Giám đốc Showroom)   |   [2] Khối Kinh doanh & Showroom (Chuyên viên Tư vấn Sales)\n"
            "[3] Xưởng Dịch vụ & Kỹ thuật EV (Kỹ sư 5S & Pin EV)   |   [4] Tài chính, Ngân hàng & Nhân sự (Finance/HR)   |   [5] Marketing, CRM & AI",
            color="#334155", fontsize=7.8, ha="center", va="center", linespacing=1.45)

    plt.tight_layout(pad=0.25)
    plt.savefig(IMG_DIR / "fig_01_org_and_bfd.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # --- FIG 2: USE CASE & DFD LEVEL 0 ---
    fig, ax = plt.subplots(figsize=(14.5, 7.6), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(7.25, 7.28, "BIỂU ĐỒ USE CASE TỔNG QUÁT & LUỒNG DỮ LIỆU MỨC ĐỈNH (DFD CONTEXT / LEVEL 0)",
            color="#0F172A", fontsize=12.5, fontweight="bold", ha="center", va="center")

    # System Boundary
    sb = patches.FancyBboxPatch((3.3, 0.55), 7.9, 6.25, boxstyle="round,pad=0.05,rounding_size=0.18",
                                facecolor="#F8FAFC", edgecolor="#1E293B", linewidth=1.8, linestyle="--")
    ax.add_patch(sb)
    ax.text(7.25, 6.55, "RANH GIỚI HỆ THỐNG AUTOVERSE ATELIER & AUTONOMOUS DMS (v3.0)",
            color="#1E293B", fontsize=9.2, fontweight="bold", ha="center", va="center")

    ucs = [
        (3.65, 5.25, 3.3, 0.92, "UC01: Xem Showroom 8 Xe, Lọc,\nSo sánh 3 Xe, TCO 5 Năm & Báo giá A4", "#FEF3C7", "#B45309"),
        (7.55, 5.25, 3.3, 0.92, "UC02: Chat AI Concierge (Live DB)\n& Đặt lịch Lái thử Riêng (QR Pass)", "#EDE9FE", "#6D28D9"),
        (3.65, 3.95, 3.3, 0.92, "UC03: Đặt cọc Khóa số VIN Online,\nTính Trả góp & Gửi Thu cũ Trade-In", "#D1FAE5", "#047857"),
        (7.55, 3.95, 3.3, 0.92, "UC04: Auto-Priority SLA (0–100đ),\nAuto-Dispatch & AI Quản trị 1 Chạm", "#FCE7F3", "#BE185D"),
        (3.65, 2.65, 3.3, 0.92, "UC05: Quản lý CRM, Quét QR Check-in,\nDuyệt Trade-In & In Hợp đồng A4", "#DBEAFE", "#1D4ED8"),
        (7.55, 2.65, 3.3, 0.92, "UC06: Xưởng 5S, Đo Pin SoH (%),\nKho Phụ tùng & Trạm Sạc 350kW", "#CFFAFE", "#0E7490"),
        (3.65, 1.15, 3.3, 1.05, "UC07: Báo cáo BI, Xuất CSV,\nChấm công & Tính Lương Hoa hồng", "#E0E7FF", "#4338CA"),
        (7.55, 1.15, 3.3, 1.05, "UC08: Quản trị Tài khoản Nhân sự,\nMa trận RBAC 18×6 (Xem/Sửa) & Audit", "#FEE2E2", "#B91C1C"),
    ]
    for x, y, w, h, txt, fc, ec in ucs:
        ell = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.03,rounding_size=0.35",
                                     facecolor=fc, edgecolor=ec, linewidth=1.4, zorder=3)
        ax.add_patch(ell)
        ax.text(x + w / 2, y + h / 2, txt, color="#0F172A", fontsize=7.6, fontweight="bold", ha="center", va="center", zorder=4)

    left_actors = [
        (0.3, 5.25, "Khách Vãng lai\n(Web / Mobile)", "#B45309", [(3.65, 5.71), (7.55, 5.71)]),
        (0.3, 3.85, "Khách hàng VIP\n(AutoVerse ID)", "#047857", [(3.65, 4.41), (3.65, 5.55), (7.55, 3.11)]),
        (0.3, 2.35, "Chuyên viên Sales\n(Kinh doanh)", "#1D4ED8", [(3.65, 3.11), (3.65, 4.25), (7.55, 4.41)]),
        (0.3, 0.95, "Tài chính & Nhân sự\n(Finance / HR)", "#4338CA", [(3.65, 1.67), (3.65, 2.95)]),
    ]
    for x, y, lbl, col, targets in left_actors:
        draw_box(ax, x, y, 2.35, 0.95, "TÁC NHÂN", lbl, fc="#FFFFFF", ec=col, header_fc=col, title_fs=7.0, body_fs=7.6)
        for tx, ty in targets:
            ax.annotate("", xy=(tx, ty), xytext=(x + 2.35, y + 0.48),
                        arrowprops=dict(arrowstyle="->", color=col, lw=1.2, alpha=0.85))

    right_actors = [
        (11.85, 5.25, "AI Engine & SLA\n(Autonomous Ops)", "#6D28D9", [(10.85, 5.71), (10.85, 4.41)]),
        (11.85, 3.85, "Giám đốc Showroom\n(Director)", "#BE185D", [(10.85, 4.41), (10.85, 1.67)]),
        (11.85, 2.35, "Kỹ sư Xưởng 5S\n& Trạm sạc EV", "#0E7490", [(10.85, 3.11)]),
        (11.85, 0.95, "CEO / Super Admin\n(Toàn quyền 18×6)", "#B91C1C", [(10.85, 1.67), (10.85, 4.25)]),
    ]
    for x, y, lbl, col, targets in right_actors:
        draw_box(ax, x, y, 2.35, 0.95, "TÁC NHÂN", lbl, fc="#FFFFFF", ec=col, header_fc=col, title_fs=7.0, body_fs=7.6)
        for tx, ty in targets:
            ax.annotate("", xy=(tx, ty), xytext=(x, y + 0.48),
                        arrowprops=dict(arrowstyle="->", color=col, lw=1.2, alpha=0.85))

    plt.tight_layout(pad=0.25)
    plt.savefig(IMG_DIR / "fig_02_usecase_and_dfd.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # --- FIG 3: COMPLETE FULL-DETAIL 28-TABLE VISUAL ERD (300 DPI CROWN JEWEL!) ---
    fig, ax = plt.subplots(figsize=(22.5, 14.5), dpi=240)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 22.5)
    ax.set_ylim(0, 14.5)
    ax.axis("off")

    # Title Banner
    banner = patches.FancyBboxPatch((0.25, 13.68), 22.0, 0.62, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    facecolor="#0F172A", edgecolor="#B45309", linewidth=2.0)
    ax.add_patch(banner)
    ax.text(11.25, 14.08, "SƠ ĐỒ CẤU TRÚC CƠ SỞ DỮ LIỆU ERD — TOÀN BỘ 28 BẢNG QUẢN LÝ HỆ THỐNG AUTOVERSEDB (CHUẨN 3NF — SQL SERVER)",
            color="#F5DFB0", fontsize=13.5, fontweight="bold", ha="center", va="center")
    ax.text(11.25, 13.81, "Khớp 100% với database/01_schema.sql & docs/diagrams/01_ERD_Full_Web_Management_28_Tables.drawio   |   Ký hiệu: PK = Khóa chính • FK = Khóa ngoại • PF = PK+FK • UQ = Duy nhất • (1)---(N) = Quan hệ 1-Nhiều",
            color="#CBD5E1", fontsize=8.4, ha="center", va="center")

    # 5 Domain Swimlane Backgrounds
    zones = [
        (0.25, 7.10, 7.25, 6.40, "PHÂN HỆ 1: TỔ CHỨC, TÀI KHOẢN NHÂN SỰ, PHÂN QUYỀN RBAC (18×6) & KIỂM TOÁN (8 Bảng)", "#EFF6FF", "#1D4ED8"),
        (7.70, 7.10, 7.10, 6.40, "PHÂN HỆ 2: DANH MỤC XE ĐIỆN/HYBRID/XĂNG, CẤU HÌNH BESPOKE & KHO VIN (5 Bảng)", "#FFFBEB", "#B45309"),
        (15.00, 7.10, 7.25, 6.40, "PHÂN HỆ 3: AUTO-ƯU TIÊN SLA, AI QUẢN TRỊ ĐIỀU HÀNH & CẤU HÌNH ĐỘNG (5 Bảng)", "#F5F3FF", "#6D28D9"),
        (0.25, 0.30, 13.55, 6.50, "PHÂN HỆ 4: KHÁCH HÀNG VIP, CRM AUTO-PRIORITY, LÁI THỬ QR, THU CŨ & HỢP ĐỒNG BÁN XE (6 Bảng)", "#ECFDF5", "#047857"),
        (14.00, 0.30, 8.25, 6.50, "PHÂN HỆ 5: XƯỞNG 5S, KHO PHỤ TÙNG PIN EV & TRẠM SẠC 350kW (4 Bảng + Views/SP)", "#ECFEFF", "#0E7490"),
    ]
    for zx, zy, zw, zh, ztitle, zfc, zec in zones:
        zr = patches.FancyBboxPatch((zx, zy), zw, zh, boxstyle="round,pad=0.02,rounding_size=0.10",
                                    facecolor=zfc, edgecolor=zec, linewidth=1.6, zorder=1)
        ax.add_patch(zr)
        ax.text(zx + 0.16, zy + zh - 0.19, ztitle, color=zec, fontsize=8.5, fontweight="bold", ha="left", va="center", zorder=2)

    # ---- DOMAIN 1 TABLES (8) ----
    draw_erd_table(ax, 0.45, 11.45, 2.15, 1.65, "[1] Showrooms", [
        ("PK", "ShowroomId INT"), ("UQ", "Code VARCHAR(20)"), ("", "Name, City, Address"),
        ("", "Hotline VARCHAR(25)"), ("", "HasEvSupercharger BIT"), ("", "HasServiceCenter, IsActive")
    ], "#1D4ED8", "#1E40AF")

    draw_erd_table(ax, 2.82, 11.85, 2.05, 1.25, "[2] Departments", [
        ("PK", "DepartmentId INT"), ("UQ", "Code VARCHAR(20)"), ("", "Name NVARCHAR(100)"), ("", "Description NVARCHAR")
    ], "#1D4ED8", "#1E40AF")

    draw_erd_table(ax, 5.10, 11.45, 2.22, 1.65, "[3] Roles (6 Vai trò)", [
        ("PK", "RoleId INT"), ("UQ", "Code VARCHAR(30)"), ("", "Name NVARCHAR(100)"),
        ("", "IsExecutive BIT"), ("", "BaseMonthlySalary DEC"), ("", "CommissionRatePct DEC")
    ], "#1D4ED8", "#1E40AF")

    draw_erd_table(ax, 0.45, 8.85, 2.35, 2.15, "[6] Employees (Nhân sự/Admin)", [
        ("PK", "EmployeeId INT"), ("UQ", "EmployeeCode, Email"), ("", "FullName, Phone, Gender"),
        ("", "PasswordHash (SHA256)"), ("FK", "ShowroomId -> Showrooms"), ("FK", "DepartmentId -> Depts"),
        ("FK", "RoleId -> Roles"), ("", "SalesTargetMonthly, IsActive")
    ], "#1E3A8A", "#1E40AF")

    draw_erd_table(ax, 5.10, 9.85, 2.22, 1.15, "[5] RolePermissions", [
        ("PK,FK", "RoleId -> Roles"), ("PK,FK", "FeatureId -> Features"),
        ("", "CanView BIT (Xem)"), ("", "CanEdit BIT (Chỉnh sửa)")
    ], "#1D4ED8", "#1E40AF")

    draw_erd_table(ax, 5.10, 8.35, 2.22, 1.20, "[4] Features (18 Phân hệ)", [
        ("PK", "FeatureId INT"), ("UQ", "Code VARCHAR(50)"), ("", "NameVi, NameEn"), ("", "ModuleGroup NVARCHAR")
    ], "#1D4ED8", "#1E40AF")

    draw_erd_table(ax, 0.45, 7.28, 2.35, 1.25, "[7] Attendances", [
        ("PK", "AttendanceId INT"), ("FK", "EmployeeId -> Employees"), ("", "WorkDate, CheckIn/Out"), ("", "WorkedHours, Status")
    ], "#1D4ED8", "#1E40AF")

    draw_erd_table(ax, 3.05, 7.28, 4.27, 1.00, "[28] SystemAuditLogs (Nhật ký Kiểm toán Bảo mật)", [
        ("PK", "AuditId INT   |  FK EmployeeId, CustomerId"),
        ("", "ActorName, ActorRole, ActionCode, ModuleCode, TargetRef"),
        ("", "Summary NVARCHAR(400), Channel, CreatedAt DATETIME2")
    ], "#1E3A8A", "#1E40AF")

    # Domain 1 Connectors
    connect_orth(ax, (1.50, 11.45), (1.50, 11.00), "#1D4ED8", mid_y=11.22)
    connect_orth(ax, (3.85, 11.85), (2.20, 11.00), "#1D4ED8", mid_y=11.22)
    connect_orth(ax, (5.10, 12.10), (2.80, 10.60), "#1D4ED8", mid_x=4.95)
    connect_orth(ax, (6.20, 11.45), (6.20, 11.00), "#1D4ED8", mid_y=11.22)
    connect_orth(ax, (6.20, 9.55), (6.20, 9.85), "#1D4ED8", mid_y=9.70)
    connect_orth(ax, (1.50, 8.85), (1.50, 8.53), "#1D4ED8", mid_y=8.69)
    connect_orth(ax, (2.80, 9.10), (3.05, 7.80), "#1E3A8A", mid_x=2.92)

    # ---- DOMAIN 2 TABLES (5) ----
    draw_erd_table(ax, 7.90, 11.75, 2.15, 1.35, "[8] Brands", [
        ("PK", "BrandId INT"), ("UQ", "Code VARCHAR(20)"), ("", "Name, Country"), ("", "Segment, Tagline")
    ], "#B45309", "#92400E")

    draw_erd_table(ax, 7.90, 10.20, 2.15, 1.20, "[9] VehicleCategories", [
        ("PK", "CategoryId INT"), ("UQ", "Code VARCHAR(30)"), ("", "NameVi, NameEn")
    ], "#B45309", "#92400E")

    draw_erd_table(ax, 10.45, 10.20, 4.15, 2.90, "[10] VehicleModels (8 Dòng EV / Hybrid / Petrol)", [
        ("PK", "ModelId INT       |  UQ ModelCode VARCHAR(30)"),
        ("FK", "BrandId -> Brands |  FK CategoryId -> Categories"),
        ("", "Name NVARCHAR(140), FuelType [EV|Hybrid|Petrol]"),
        ("", "BasePrice DEC(18,2), Horsepower, TorqueNm"),
        ("", "ZeroToHundredSec, RangeKm, BatteryKwh, FastChargeMins"),
        ("", "FuelConsLPer100Km, EnergyConsKwhPer100Km"),
        ("", "Seats, Drivetrain VARCHAR(40), Transmission, WarrantyYears"),
        ("", "ImageUrl, HeroTagline, Description, IsFeatured, IsActive")
    ], "#92400E", "#78350F")

    draw_erd_table(ax, 7.90, 7.35, 2.85, 1.65, "[11] VehicleTrimsAndColors", [
        ("PK", "TrimOptionId INT"), ("FK", "ModelId -> VehicleModels"),
        ("", "OptionType [Color|Interior|Tech]"), ("", "OptionName, ColorHex"), ("", "PriceDelta DECIMAL(18,2)")
    ], "#B45309", "#92400E")

    draw_erd_table(ax, 11.05, 7.35, 3.55, 2.35, "[12] VehicleInventory (Kho Số khung VIN)", [
        ("PK", "InventoryId INT"), ("UQ", "VinNumber VARCHAR(32)"),
        ("FK", "ModelId -> VehicleModels"), ("FK", "ShowroomId -> Showrooms"),
        ("", "ExteriorColor, InteriorTrim, Year"),
        ("", "CostPrice, SellingPrice DEC(18,2)"),
        ("", "Status [Display|InStock|Reserved|Sold]"),
        ("", "OdometerKm, BatterySoH%, ArrivedDate (FIFO)")
    ], "#92400E", "#78350F")

    # Domain 2 Connectors
    connect_orth(ax, (10.05, 12.40), (10.45, 12.40), "#B45309", mid_x=10.25)
    connect_orth(ax, (10.05, 10.80), (10.45, 10.80), "#B45309", mid_x=10.25)
    connect_orth(ax, (11.50, 10.20), (9.30, 9.00), "#B45309", mid_y=9.60)
    connect_orth(ax, (12.80, 10.20), (12.80, 9.70), "#B45309", mid_y=9.95)

    # ---- DOMAIN 3 TABLES (5) ----
    draw_erd_table(ax, 15.20, 10.95, 3.25, 2.15, "[25] AutomationRules (Luật Auto-Ưu tiên)", [
        ("PK", "RuleId INT   |  UQ RuleCode VARCHAR(40)"),
        ("", "Name NVARCHAR(160), Category VARCHAR(30)"),
        ("", "ConditionExpression NVARCHAR(300)"),
        ("", "PriorityBoost INT, SlaMinutes INT"),
        ("", "AutoAssignRoleCode VARCHAR(30)"),
        ("", "IsActive BIT, ExecutionCount, LastExecutedAt")
    ], "#6D28D9", "#5B21B6")

    draw_erd_table(ax, 18.65, 10.35, 3.40, 2.75, "[26] PriorityWorkQueue (Hàng đợi SLA)", [
        ("PK", "WorkItemId INT  |  UQ WorkCode"),
        ("", "SourceType [Lead|Order|TD|TI|Srv|Inv]"),
        ("", "SourceRefCode, Title NVARCHAR(200)"),
        ("", "PriorityScore (0..100), PriorityTier (P1..P4)"),
        ("", "AutoReason, AiNextAction NVARCHAR(400)"),
        ("FK", "ShowroomId -> Showrooms"),
        ("FK", "AssignedEmployeeId -> Employees"),
        ("", "SlaDueAt, Status [Pending..Escalated]")
    ], "#5B21B6", "#4C1D95")

    draw_erd_table(ax, 15.20, 8.20, 3.45, 2.40, "[27] AiManagementInsights (AI Quản trị)", [
        ("PK", "InsightId INT  |  UQ InsightCode"),
        ("", "Domain [Revenue|Inventory|CRM_SLA|...]"),
        ("", "Severity [Critical|Opportunity|Opt]"),
        ("", "Title, ExecutiveSummary, RecommendedAction"),
        ("", "ActionType [AUTO_RESTOCK_PARTS|...]"),
        ("", "EstimatedImpactVnd DEC, Confidence%"),
        ("FK", "GeneratedByEmployeeId -> Employees"),
        ("", "Status [Active|Executed], ExecutedAt")
    ], "#6D28D9", "#5B21B6")

    draw_erd_table(ax, 18.85, 8.45, 3.20, 1.65, "[23] AiConversations (Web+App+ERP)", [
        ("PK", "ConversationId INT"), ("", "SessionId VARCHAR(64)"),
        ("FK", "CustomerId -> Customers"), ("", "Channel [Web|MobileApp|ExecutiveERP]"),
        ("", "UserMessage, AiResponse, DetectedIntent"), ("", "RecommendedModelCodes, CreatedAt")
    ], "#6D28D9", "#5B21B6")

    draw_erd_table(ax, 18.85, 7.28, 3.20, 0.98, "[24] SystemSettings (Tham số Động)", [
        ("PK", "SettingKey VARCHAR(60)"), ("", "SettingValue NVARCHAR(300)"), ("", "Description, UpdatedAt DATETIME2")
    ], "#6D28D9", "#5B21B6")

    # ---- DOMAIN 4 TABLES (6) ----
    draw_erd_table(ax, 0.45, 4.15, 2.85, 2.25, "[13] Customers (Khách hàng VIP)", [
        ("PK", "CustomerId INT"), ("UQ", "CustomerCode, Email"), ("", "FullName, Phone, City"),
        ("", "PasswordHash (SHA256)"), ("", "VipTier [Silver|Gold|Platinum]"),
        ("", "LoyaltyPoints INT"), ("", "PreferredFuelType, RegisteredAt")
    ], "#047857", "#065F46")

    draw_erd_table(ax, 3.65, 4.10, 3.45, 2.30, "[14] SalesLeads (CRM Auto-Priority)", [
        ("PK", "LeadId INT   |  UQ LeadCode"),
        ("FK", "CustomerId -> Customers"),
        ("FK", "InterestedModelId -> VehicleModels"),
        ("FK", "AssignedSalesId -> Employees"),
        ("", "SourceChannel, Stage, BudgetMax DEC"),
        ("", "PriorityScore (0..100), PriorityTier"),
        ("", "AutoPriorityReason, SlaDueAt, Notes")
    ], "#047857", "#065F46")

    draw_erd_table(ax, 7.45, 4.30, 2.95, 2.10, "[15] TestDriveBookings (QR)", [
        ("PK", "BookingId INT | UQ BookingCode"),
        ("FK", "CustomerId -> Customers"),
        ("FK", "ModelId -> VehicleModels"),
        ("FK", "ShowroomId, AssignedSalesId"),
        ("UQ", "QrCodeToken VARCHAR(64)"),
        ("", "ScheduledAt, SourcePlatform, Status")
    ], "#047857", "#065F46")

    draw_erd_table(ax, 10.70, 4.30, 2.90, 2.10, "[16] TradeInRequests (Thu cũ)", [
        ("PK", "TradeInId INT | UQ RequestCode"),
        ("FK", "CustomerId -> Customers"),
        ("", "CurrentMake, CurrentModel, Year"),
        ("", "OdometerKm, ConditionGrade"),
        ("", "EstimatedValue DECIMAL(18,2)"),
        ("FK", "TargetModelId -> Models | Status")
    ], "#047857", "#065F46")

    draw_erd_table(ax, 0.45, 0.55, 6.20, 3.10, "[18] VehicleOrders (Hợp đồng Khóa VIN, Trả góp & Hoa hồng)", [
        ("PK", "OrderId INT                 |  UQ OrderCode VARCHAR(25)"),
        ("FK", "CustomerId -> Customers     |  FK InventoryId -> VehicleInventory (Khóa VIN)"),
        ("FK", "SalesEmployeeId -> Emps     |  FK PromotionId -> Promotions"),
        ("", "VehicleBasePrice, OptionsPrice, DiscountAmount, TradeInDeduction, RegTax"),
        ("", "TotalOnRoadPrice DEC(18,2), DepositAmount DEC(18,2)"),
        ("", "PaymentType [Full|Installment], LoanTermMonths, InterestRate%, MonthlyInst"),
        ("", "SalesCommissionAmount DEC(18,2), SourcePlatform [Web|MobileApp], Status"),
        ("", "CreatedAt, DeliveredAt, RowVersion ROWVERSION (Optimistic Lock)")
    ], "#065F46", "#064E3B")

    draw_erd_table(ax, 7.15, 1.35, 3.10, 1.90, "[17] Promotions (Ưu đãi)", [
        ("PK", "PromotionId INT"), ("UQ", "Code VARCHAR(30)"),
        ("", "Title, Description"), ("", "ApplicableFuelType [All|EV|...]"),
        ("", "DiscountAmount, DiscountPct"), ("", "StartDate, EndDate, IsActive")
    ], "#047857", "#065F46")

    # Domain 4 Connectors
    connect_orth(ax, (3.30, 5.45), (3.65, 5.45), "#047857", mid_x=3.48)
    connect_orth(ax, (1.85, 4.15), (1.85, 3.65), "#065F46", lw=1.6, mid_y=3.90)
    connect_orth(ax, (7.15, 2.30), (6.65, 2.30), "#047857", mid_x=6.90)
    connect_orth(ax, (3.30, 4.35), (7.45, 4.50), "#047857", ls="--", mid_y=3.92)
    connect_orth(ax, (3.30, 4.25), (10.70, 4.45), "#047857", ls="--", mid_y=3.78)

    # ---- DOMAIN 5 TABLES (4 + VIEWS/SP) ----
    draw_erd_table(ax, 14.20, 4.55, 3.30, 1.85, "[19] ChargingStations (350kW)", [
        ("PK", "StationId INT | UQ StationCode"),
        ("FK", "ShowroomId -> Showrooms"),
        ("", "Name NVARCHAR(100)"),
        ("", "PowerKw (180..350kW), Connector"),
        ("", "PricePerKwh DEC, Status [Avail..]")
    ], "#0E7490", "#155E75")

    draw_erd_table(ax, 17.85, 3.95, 4.20, 2.45, "[21] ServiceAppointments (Xưởng 5S)", [
        ("PK", "ServiceId INT | UQ ServiceCode"),
        ("FK", "CustomerId -> Customers"),
        ("FK", "ShowroomId -> Showrooms"),
        ("FK", "TechnicianId -> Employees"),
        ("", "VehicleName, PlateOrVin, FuelType"),
        ("", "ServiceType, ScheduledAt, BatterySoH%"),
        ("", "LaborCost, PartsCost, TotalCost, Status")
    ], "#155E75", "#164E63")

    draw_erd_table(ax, 14.20, 2.10, 3.30, 1.95, "[20] PartsInventory (Phụ tùng/Pin)", [
        ("PK", "PartId INT | UQ PartCode"),
        ("", "Name NVARCHAR(140), Category"),
        ("", "ApplicableFuelType [All|EV|Petrol]"),
        ("", "UnitPrice DECIMAL(18,2)"),
        ("", "StockQuantity, LowStockThreshold")
    ], "#0E7490", "#155E75")

    draw_erd_table(ax, 17.85, 2.25, 4.20, 1.30, "[22] ServiceOrderParts (Chi tiết N-N)", [
        ("PK,FK", "ServiceId -> ServiceAppointments"),
        ("PK,FK", "PartId -> PartsInventory"),
        ("", "Quantity INT, UnitPriceSnapshot, LineTotal DEC")
    ], "#0E7490", "#155E75")

    # Views & SP Box
    vsp = patches.FancyBboxPatch((14.20, 0.55), 7.85, 1.25, boxstyle="round,pad=0.02,rounding_size=0.08",
                                 facecolor="#FEF3C7", edgecolor="#D97706", linewidth=1.3, zorder=3)
    ax.add_patch(vsp)
    ax.text(14.35, 1.56, "VIEWS THỐNG KÊ & STORED PROCEDURE (database/03_views_procedures.sql)",
            color="#92400E", fontsize=7.6, fontweight="bold", ha="left", va="center", zorder=4)
    ax.text(14.35, 1.02,
            "• View 1: dbo.vw_SalesByFuelType — Tổng hợp Doanh thu, Lợi nhuận gộp & Hoa hồng theo EV / Hybrid / Petrol\n"
            "• View 2: dbo.vw_EmployeePayrollCommission — Bảng lương cơ bản + Doanh số + Hoa hồng thực tế nhân sự\n"
            "• Stored Procedure: dbo.sp_UpgradeCustomerVipTier — Tự động nâng hạng thẻ Silver / Gold / Platinum",
            color="#78350F", fontsize=6.8, ha="left", va="center", linespacing=1.38, zorder=4)

    # Domain 5 Connectors
    connect_orth(ax, (19.95, 3.95), (19.95, 3.55), "#0E7490", mid_y=3.75)
    connect_orth(ax, (17.50, 2.90), (17.85, 2.90), "#0E7490", mid_x=17.68)

    # ---- KEY CROSS-DOMAIN CONNECTORS (CLEANLY ROUTED THROUGH THE CENTER CORRIDOR y=6.92) ----
    connect_orth(ax, (12.80, 7.35), (4.80, 3.65), "#B45309", lw=1.6, ls="-", label="InventoryId (Khóa VIN 1-N)", mid_y=6.93)
    connect_orth(ax, (1.60, 8.85), (5.30, 6.40), "#1D4ED8", lw=1.1, ls="--", label="AssignedSalesId", mid_y=6.98)
    connect_orth(ax, (11.50, 10.20), (8.90, 6.40), "#B45309", lw=1.1, ls="--", label="ModelId", mid_y=6.86)
    connect_orth(ax, (19.95, 10.35), (19.95, 6.40), "#6D28D9", lw=1.1, ls="--", label="Emp / Cust", mid_x=22.35)

    plt.tight_layout(pad=0.15)
    plt.savefig(IMG_DIR / "fig_03_full_erd_28_tables_structure.png", dpi=240, facecolor="#FFFFFF")
    plt.close()

    # --- FIG 4: AUTO-PRIORITY ENGINE, AI MANAGEMENT & DUAL RBAC FLOW ---
    fig, ax = plt.subplots(figsize=(14.5, 7.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    ax.text(7.25, 6.90, "CƠ CHẾ LOGIC AUTO-ƯU TIÊN (0–100đ), ĐIỀU PHỐI SLA, AI QUẢN TRỊ & PHÂN QUYỀN RBAC 2 CẤP",
            color="#0F172A", fontsize=12.0, fontweight="bold", ha="center", va="center")

    draw_box(ax, 0.30, 3.85, 3.15, 2.55, "1. TÍN HIỆU ĐA KÊNH",
             "• Khách đặt cọc khóa số VIN\n• Đặt lịch Lái thử Riêng (QR)\n• Định giá Thu cũ Trade-In\n• Hỏi AI về TCO / Trả góp\n• Kho phụ tùng <= Ngưỡng",
             fc="#FFFBEB", ec="#B45309", header_fc="#B45309", title_fs=8.5, body_fs=7.6)

    draw_box(ax, 3.90, 3.85, 3.45, 2.55, "2. CHẤM ĐIỂM AUTO-PRIORITY",
             "Score = 35 + VIP(8..26) + Deal(9..22)\n      + Intent(12..18) + Digital(6) + Wait(12)\n--------------------------------------\n• P1_CRITICAL (>=85đ): SLA 15 phút\n• P2_HIGH (>=70đ): SLA 45 phút\n• P3_STANDARD (>=52đ): SLA 120p",
             fc="#F5F3FF", ec="#6D28D9", header_fc="#6D28D9", title_fs=8.5, body_fs=7.4)

    draw_box(ax, 7.80, 3.85, 3.15, 2.55, "3. AUTO-DISPATCH & FIFO",
             "• Giao dịch >=3 Tỷ -> Giám đốc SR\n• Cân bằng tải Sales/Kỹ sư thấp nhất\n• Tự động leo thang khi quá hạn SLA\n• Kho VIN: Tự động xếp ưu tiên FIFO\n  & Pin SoH 100% lên đầu Showroom",
             fc="#ECFDF5", ec="#047857", header_fc="#047857", title_fs=8.5, body_fs=7.5)

    draw_box(ax, 11.40, 3.85, 2.80, 2.55, "4. AI QUẢN TRỊ 1 CHẠM",
             "• Quét 28 bảng SQL trực tiếp\n• Sinh AiManagementInsights:\n  - AUTO_DISPATCH_VIP\n  - AUTO_RESTOCK_PARTS\n  - PROMOTE_AGING_VIN\n  - REBALANCE_WORKLOAD",
             fc="#EEF2FF", ec="#4338CA", header_fc="#4338CA", title_fs=8.5, body_fs=7.4)

    for x1, x2 in [(3.45, 3.90), (7.35, 7.80), (10.95, 11.40)]:
        ax.annotate("", xy=(x2, 5.12), xytext=(x1, 5.12), arrowprops=dict(arrowstyle="->", color="#1E293B", lw=2.0))

    draw_box(ax, 0.30, 0.45, 13.90, 2.85, "5. KIỂM SOÁT TRUY CẬP PHÂN QUYỀN RBAC 2 CẤP ĐỘ (18 PHÂN HỆ × 6 CHỨC DANH) & NHẬT KÝ KIỂM TOÁN (SystemAuditLogs)",
             "• CEO / Super Admin (ADMIN): 18/18 phân hệ [XEM + SỬA] — Toàn quyền cấp mới/khóa Tài khoản Nhân sự, chỉnh Ma trận RBAC, cài đặt AI Key.\n"
             "• Giám đốc Showroom (DIRECTOR): 16 phân hệ [XEM + SỬA], phê duyệt thực thi AI Ops; 2 phân hệ Hệ thống ở chế độ [CHỈ XEM].\n"
             "• Chuyên viên Tư vấn (SALES): [XEM + SỬA] CRM, Lái thử QR, Hợp đồng, Trade-In; [CHỈ XEM — Ẩn Giá vốn] Kho VIN, Khuyến mãi, Auto-Queue.\n"
             "• Kỹ sư Xưởng 5S (SERVICE_ENG): [XEM + SỬA] Xưởng 5S, Phụ tùng, Trạm sạc 350kW; [CHỈ XEM] Kho VIN & BI Dashboard.\n"
             "• Tài chính & Nhân sự (FINANCE_HR): [XEM + SỬA] Bảng lương Hoa hồng, Báo cáo CSV, Hợp đồng; [CHỈ XEM] Tài khoản Nhân sự & Khách VIP.\n"
             "• Marketing & AI (MARKETING): [XEM + SỬA] Khuyến mãi, Huấn luyện AI, CRM; [CHỈ XEM] Danh mục xe & BI. (Mọi thao tác sửa được ghi vết Audit Log)",
             fc="#F8FAFC", ec="#1D4ED8", header_fc="#0F172A", title_fs=8.8, body_fs=7.8)

    plt.tight_layout(pad=0.25)
    plt.savefig(IMG_DIR / "fig_04_autopriority_ai_rbac_flow.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # --- FIG 5: 3-TIER ARCHITECTURE & CODE MAP ---
    fig, ax = plt.subplots(figsize=(14.5, 7.6), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(7.25, 7.32, "KIẾN TRÚC 3 TẦNG ĐỒNG BỘ 1 NGUỒN DỮ LIỆU & BẢN ĐỒ FILE MÃ NGUỒN (CODE MAP)",
            color="#0F172A", fontsize=12.5, fontweight="bold", ha="center", va="center")

    draw_box(ax, 0.35, 5.20, 4.30, 1.70, "TẦNG 1A: WEB SHOWROOM ATELIER (:5173)",
             "• 8 Dòng xe EV / Hybrid / Xăng & Cấu hình VIN\n• Tính lăn bánh Tỉnh/Thành & Báo giá A4\n• So sánh 3 xe • TCO 5 năm • AI Concierge",
             fc="#FFFBEB", ec="#B45309", header_fc="#B45309",
             note="File: ShowroomPage.tsx | CompareAndFinanceSection.tsx | AiCopilotWidget.tsx")

    draw_box(ax, 5.10, 5.20, 4.30, 1.70, "TẦNG 1B: AUTONOMOUS DMS / ERP (:5173)",
             "• BI Command • Auto-Ưu tiên SLA & AI Ops\n• Kho VIN • CRM QR • Hợp đồng A4 • 5S\n• Tài khoản Nhân sự • RBAC 18×6 & Audit",
             fc="#EFF6FF", ec="#1D4ED8", header_fc="#1D4ED8",
             note="File: EnterpriseErpPortal.tsx | CustomerGarageModal.tsx")

    draw_box(ax, 9.85, 5.20, 4.30, 1.70, "TẦNG 1C: SYNCED MOBILE APP PWA (:5174)",
             "• Cài trực tiếp lên điện thoại (PWA)\n• Đặt cọc VIN & Lái thử QR đồng bộ\n• AI Mobile, Trạm sạc 350kW & Lịch 5S",
             fc="#ECFEFF", ec="#0E7490", header_fc="#0E7490",
             note="File: autoverse-mobile/src/App.tsx & public/manifest.json")

    draw_box(ax, 0.35, 2.55, 13.80, 1.75, "TẦNG 2: CENTRAL ONLINE SERVER — C# ASP.NET CORE 8 (http://0.0.0.0:5290 | Cloudflare HTTPS Tunnel)",
             "AuthController (JWT/SHA256)  |  VehiclesController (8 Xe, FIFO VIN, TCO, Loan)  |  SalesController (Concierge, VIN Lock, QR, Trade-In)\n"
             "AutonomousOpsService (Auto-Priority 0–100, Auto-Dispatch, RBAC 2 cấp, Audit)  |  AiAdvisorService (Live DB RAG + Executive AI + Gemini)\n"
             "[REALTIME] SignalR WebSocket Hub (/hubs/autoverse) đồng bộ DataSynced tức thời Web Atelier <-> Mobile PWA <-> Cổng DMS/ERP",
             fc="#F5F3FF", ec="#6D28D9", header_fc="#1E1B4B",
             note="Files: Controllers/*.cs | Services/AutonomousOpsService.cs | Services/AiAdvisorService.cs | Hubs/AutoVerseHub.cs")

    draw_box(ax, 0.35, 0.65, 13.80, 1.08, "TẦNG 3: SINGLE SOURCE OF TRUTH — MICROSOFT SQL SERVER EXPRESS (AutoVerseDB — 28 Bảng 3NF)",
             "EF Core 8 (AutoVerseDbContext) • 28 Bảng 3NF • RowVersion chống trùng VIN • 2 Views Doanh thu/Hoa hồng • SP nâng hạng VIP",
             fc="#ECFDF5", ec="#047857", header_fc="#065F46",
             note="Files: database/01_schema.sql | 02_seed.sql | 03_views_procedures.sql | Data/AutoVerseDbContext.cs")

    for cx in [2.50, 7.25, 12.00]:
        ax.annotate("", xy=(cx, 4.35), xytext=(cx, 4.74), arrowprops=dict(arrowstyle="<->", color="#047857", lw=2.0))
    ax.annotate("", xy=(7.25, 1.78), xytext=(7.25, 2.10), arrowprops=dict(arrowstyle="<->", color="#B45309", lw=2.2))

    plt.tight_layout(pad=0.25)
    plt.savefig(IMG_DIR / "fig_05_system_architecture_codemap.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # --- FIG 6: UML SEQUENCE DIAGRAM (VIN DEPOSIT & REALTIME SYNC) ---
    fig, ax = plt.subplots(figsize=(14.5, 6.8), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    ax.text(7.25, 6.52, "BIỂU ĐỒ TRÌNH TỰ (UML SEQUENCE): ĐẶT CỌC KHÓA VIN, AUTO-PRIORITY & ĐỒNG BỘ REALTIME",
            color="#0F172A", fontsize=12.0, fontweight="bold", ha="center", va="center")

    actors = [
        (1.3, "Khách hàng\n(Web / Mobile)", "#B45309"),
        (4.1, "SalesController\n(.NET 8 API)", "#1D4ED8"),
        (7.1, "AutonomousOps\n(Auto-Priority)", "#6D28D9"),
        (10.1, "SQL Server\n(28 Bảng 3NF)", "#047857"),
        (13.0, "SignalR Hub\n& ERP / App", "#0E7490"),
    ]
    for x, lbl, col in actors:
        draw_box(ax, x - 1.05, 5.45, 2.10, 0.78, "COMPONENT", lbl, fc="#F8FAFC", ec=col, header_fc=col, title_fs=6.5, body_fs=7.6)
        ax.plot([x, x], [5.45, 0.45], color=col, lw=1.3, linestyle="--")

    msgs = [
        (5.05, 1.3, 4.1, "1. POST /api/sales/orders (InventoryId, Promo, Trả góp)", "#B45309"),
        (4.50, 4.1, 10.1, "2. Kiểm tra VIN sẵn kho & Khóa RowVersion -> Status='Reserved'", "#047857"),
        (3.95, 4.1, 7.1, "3. ComputePriorityProfile() + SelectOptimalAssigneeAsync()", "#6D28D9"),
        (3.40, 7.1, 10.1, "4. INSERT VehicleOrders, PriorityWorkQueue (P1 SLA 15p) & AuditLog", "#6D28D9"),
        (2.85, 10.1, 4.1, "5. Commit Transaction thành công (OrderCode + Deposit + VIP Points)", "#047857"),
        (2.30, 4.1, 13.0, "6. Broadcast SignalR: DataSynced('ORDER_DEPOSITED')", "#0E7490"),
        (1.75, 13.0, 1.3, "7. Cập nhật tức thời số VIN trên Web Showroom, Mobile PWA & ERP", "#0E7490"),
        (1.15, 4.1, 1.3, "8. Trả HTTP 200 (Mã Hợp đồng, Số VIN đã khóa & Lịch trả góp)", "#1D4ED8"),
    ]
    for y, x1, x2, txt, col in msgs:
        ax.annotate("", xy=(x2, y), xytext=(x1, y), arrowprops=dict(arrowstyle="->", color=col, lw=1.8))
        ax.text((x1 + x2) / 2, y + 0.14, txt, color="#0F172A", fontsize=7.6, fontweight="bold",
                ha="center", va="center", bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=0.8))

    plt.tight_layout(pad=0.25)
    plt.savefig(IMG_DIR / "fig_06_sequence_vin_sync.png", dpi=220, facecolor="#FFFFFF")
    plt.close()


# ==============================================================================
# PART 2: WORD DOCX XML HELPERS (BOOKMARKS, INTERNAL JUMP LINKS, REAL HYPERLINKS)
# ==============================================================================
_bm_id = 1

def add_bookmark(paragraph, bm_name: str):
    global _bm_id
    bid = str(_bm_id)
    _bm_id += 1
    bm_start = OxmlElement("w:bookmarkStart")
    bm_start.set(qn("w:id"), bid)
    bm_start.set(qn("w:name"), bm_name)
    bm_end = OxmlElement("w:bookmarkEnd")
    bm_end.set(qn("w:id"), bid)
    paragraph._p.insert(0, bm_start)
    paragraph._p.append(bm_end)


def add_internal_link(paragraph, text: str, bm_name: str, bold=False, color="1D4ED8", size=11):
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("w:anchor"), bm_name)
    hyperlink.set(qn("w:history"), "1")
    run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    rFonts.set(qn("w:ascii"), "Times New Roman")
    rFonts.set(qn("w:hAnsi"), "Times New Roman")
    rPr.append(rFonts)
    c = OxmlElement("w:color")
    c.set(qn("w:val"), color)
    rPr.append(c)
    if bold:
        rPr.append(OxmlElement("w:b"))
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(size * 2))
    rPr.append(sz)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_external_link(paragraph, text: str, url: str, color="0369A1", size=11):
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
    c = OxmlElement("w:color")
    c.set(qn("w:val"), color)
    rPr.append(c)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(size * 2))
    rPr.append(sz)
    run.append(rPr)
    t = OxmlElement("w:t")
    t.text = text
    run.append(t)
    hyperlink.append(run)
    paragraph._p.append(hyperlink)


def add_word_toc_field(doc):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run("Mẹo trong Microsoft Word: Bấm giữ Ctrl + Click vào từng dòng Mục lục bên dưới để nhảy trực tiếp đến chương/mục; hoặc bấm chuột phải → Update Field để cập nhật số trang tự động.")
    r.italic = True
    r.font.size = Pt(10)
    r.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)

    p2 = doc.add_paragraph()
    fldBegin = OxmlElement("w:fldChar")
    fldBegin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = 'TOC \\o "1-3" \\h \\z \\u'
    fldSep = OxmlElement("w:fldChar")
    fldSep.set(qn("w:fldCharType"), "separate")
    fldEnd = OxmlElement("w:fldChar")
    fldEnd.set(qn("w:fldCharType"), "end")
    r2 = p2.add_run()
    r2._r.append(fldBegin)
    r2._r.append(instr)
    r2._r.append(fldSep)
    r2._r.append(fldEnd)


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Báo cáo Đồ án PTTKHTTT — AutoVerse Atelier & Autonomous DMS (v3.0)   |   Trang ")
    r1.font.name = "Times New Roman"
    r1.font.size = Pt(9.5)
    r1.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)
    r2 = p.add_run()
    r2.font.name = "Times New Roman"
    r2.font.size = Pt(9.5)
    fld1 = OxmlElement("w:fldChar")
    fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.text = "PAGE"
    fld2 = OxmlElement("w:fldChar")
    fld2.set(qn("w:fldCharType"), "end")
    r2._r.append(fld1)
    r2._r.append(instr)
    r2._r.append(fld2)


def add_header_banner(section):
    header = section.header
    p = header.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run("Hệ sinh thái Showroom Ô tô Điện/Hybrid/Xăng & Quản trị Doanh nghiệp AutoVerse (28 Bảng 3NF)")
    r.font.name = "Times New Roman"
    r.font.size = Pt(9)
    r.italic = True
    r.font.color.rgb = RGBColor(0x64, 0x74, 0x8B)


def style_table(table, col_widths=None, header_bg="1E293B"):
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:bottom w:val="single" w:sz="6" w:space="0" w:color="94A3B8"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="CBD5E1"/>'
        '</w:tblBorders>'
    )
    tblPr.append(borders)
    for r_idx, row in enumerate(table.rows):
        for c_idx, cell in enumerate(row.cells):
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            if col_widths and c_idx < len(col_widths):
                cell.width = Inches(col_widths[c_idx])
            tcPr = cell._tc.get_or_add_tcPr()
            if r_idx == 0:
                tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="{header_bg}"/>'))
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(3)
                    p.paragraph_format.space_after = Pt(3)
                    for r in p.runs:
                        r.bold = True
                        r.font.color.rgb = RGBColor(0xFF, 0xFF, 0xFF)
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(10)
            else:
                if r_idx % 2 == 0:
                    tcPr.append(parse_xml(f'<w:shd {nsdecls("w")} w:fill="F8FAFC"/>'))
                for p in cell.paragraphs:
                    p.paragraph_format.space_before = Pt(2)
                    p.paragraph_format.space_after = Pt(2)
                    for r in p.runs:
                        r.font.name = "Times New Roman"
                        r.font.size = Pt(9.5)


def add_styled_table(doc, headers, rows, caption, bm_name, col_widths=None):
    p_cap = doc.add_paragraph()
    p_cap.paragraph_format.space_before = Pt(8)
    p_cap.paragraph_format.space_after = Pt(3)
    add_bookmark(p_cap, bm_name)
    rc = p_cap.add_run(caption)
    rc.bold = True
    rc.italic = True
    rc.font.size = Pt(10.5)
    rc.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)

    tbl = doc.add_table(rows=1 + len(rows), cols=len(headers))
    for i, h in enumerate(headers):
        tbl.rows[0].cells[i].text = h
    for r_i, row_data in enumerate(rows, start=1):
        for c_i, val in enumerate(row_data):
            tbl.rows[r_i].cells[c_i].text = str(val)
    style_table(tbl, col_widths=col_widths)
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def add_figure(doc, img_filename, caption, source_text, bm_name, width_inches=6.3):
    img_path = IMG_DIR / img_filename
    p_img = doc.add_paragraph()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(6)
    p_img.paragraph_format.space_after = Pt(2)
    add_bookmark(p_img, bm_name)
    p_img.add_run().add_picture(str(img_path), width=Inches(width_inches))

    p_cap = doc.add_paragraph()
    p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_cap.paragraph_format.space_after = Pt(8)
    rc = p_cap.add_run(caption + "\n")
    rc.bold = True
    rc.font.size = Pt(10)
    rc.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    rs = p_cap.add_run(f"Nguồn: {source_text}")
    rs.italic = True
    rs.font.size = Pt(9.2)
    rs.font.color.rgb = RGBColor(0x47, 0x55, 0x69)


def add_h1(doc, text, bm_name):
    p = doc.add_heading(text, level=1)
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(6)
    add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    return p


def add_h2(doc, text, bm_name):
    p = doc.add_heading(text, level=2)
    p.paragraph_format.space_before = Pt(10)
    p.paragraph_format.space_after = Pt(4)
    add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    return p


def add_h3(doc, text, bm_name=None):
    p = doc.add_heading(text, level=3)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(3)
    if bm_name:
        add_bookmark(p, bm_name)
    for r in p.runs:
        r.font.name = "Times New Roman"
        r.font.size = Pt(11.5)
        r.font.bold = True
        r.font.color.rgb = RGBColor(0x92, 0x40, 0x0E)
    return p


def add_body(doc, text, bold_prefix=None, bullet=False):
    p = doc.add_paragraph(style="List Bullet" if bullet else None)
    p.paragraph_format.line_spacing = 1.28
    p.paragraph_format.space_after = Pt(4)
    if not bullet:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if bold_prefix:
        rb = p.add_run(bold_prefix)
        rb.bold = True
        rb.font.name = "Times New Roman"
        rb.font.size = Pt(11.5)
    r = p.add_run(text)
    r.font.name = "Times New Roman"
    r.font.size = Pt(11.5)
    return p


# ==============================================================================
# PART 3: REFERENCES (12 VERIFIED REAL-WORLD CITATIONS WITH CLICKABLE URLS)
# ==============================================================================
REFERENCES = [
    ("[1]", "Chính phủ nước CHXHCN Việt Nam (2025). Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 sửa đổi, bổ sung Nghị định 10/2022/NĐ-CP: gia hạn mức thu lệ phí trước bạ lần đầu 0% đối với ô tô điện chạy pin đến hết ngày 28/02/2027.", "https://vanban.chinhphu.vn/?pageid=27160&docid=212872"),
    ("[2]", "International Energy Agency — IEA (2025). Global EV Outlook 2025: Expanding sales in diverse markets (Doanh số xe điện toàn cầu vượt mốc 17 triệu xe, chiếm hơn 20% thị phần ô tô mới).", "https://www.iea.org/reports/global-ev-outlook-2025"),
    ("[3]", "Microsoft Learn (2025). Overview of ASP.NET Core SignalR — Kiến trúc WebSocket đồng bộ thời gian thực giữa Server và đa nền tảng Client.", "https://learn.microsoft.com/en-us/aspnet/core/signalr/introduction"),
    ("[4]", "Microsoft Learn (2025). Entity Framework Core — Handling Concurrency Conflicts (RowVersion / Timestamp) chống đặt trùng bản ghi trong hệ thống thương mại điện tử.", "https://learn.microsoft.com/en-us/ef/core/saving/concurrency"),
    ("[5]", "Microsoft Learn (2025). SQL Server Database Normalization Basics (1NF, 2NF, 3NF) & Indexing Best Practices.", "https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description"),
    ("[6]", "IETF — Jones, M., Bradley, J., & Sakimura, N. (2015). RFC 7519: JSON Web Token (JWT) Standard for Stateless API Authentication & Role Claims.", "https://datatracker.ietf.org/doc/html/rfc7519"),
    ("[7]", "NIST (2024). Role-Based Access Control (RBAC) Standard — Mô hình kiểm soát truy cập theo vai trò tách biệt quyền Xem (View) và Sửa (Edit).", "https://csrc.nist.gov/projects/role-based-access-control"),
    ("[8]", "React Team / Meta (2025). React Official Documentation — Component Architecture, Hooks & Concurrent UI Rendering.", "https://react.dev/"),
    ("[9]", "Object Management Group — OMG (2017). Unified Modeling Language (UML) Specification Version 2.5.1 (Use Case, Activity, Sequence, Class Diagrams).", "https://www.omg.org/spec/UML/2.5.1/"),
    ("[10]", "Google web.dev (2025). Progressive Web Apps (PWA) Architecture — Web App Manifest & Cross-Device Installation.", "https://web.dev/explore/progressive-web-apps"),
    ("[11]", "Google AI for Developers (2025). Gemini API Documentation — Generating Content with Live Retrieval-Augmented Context (RAG).", "https://ai.google.dev/gemini-api/docs"),
    ("[12]", "Cloudflare Developers (2025). Cloudflare Tunnel (cloudflared) — Secure Outbound-Only Public HTTPS Exposure for Local Servers.", "https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/"),
]

# ==============================================================================
# PART 4: BUILD WORD DOCX REPORT (MATCHING UPLOADED UNIVERSITY TEMPLATE!)
# ==============================================================================
def build_word_report():
    doc = Document()

    # Page margins (Standard Vietnamese University Thesis: Left 3cm, Right/Top/Bottom 2cm)
    for sec in doc.sections:
        sec.top_margin = Cm(2.0)
        sec.bottom_margin = Cm(2.0)
        sec.left_margin = Cm(2.8)
        sec.right_margin = Cm(2.0)
        sec.different_first_page_header_footer = True
        add_header_banner(sec)
        add_page_number_footer(sec)

    normal = doc.styles["Normal"]
    normal.font.name = "Times New Roman"
    normal.font.size = Pt(11.5)

    # ================= TRANG BÌA CHUẨN ĐẠI HỌC =================
    p_top = doc.add_paragraph()
    p_top.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_top.paragraph_format.space_before = Pt(8)
    r = p_top.add_run("TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN\nKHOA HỆ THỐNG THÔNG TIN\n")
    r.bold = True
    r.font.size = Pt(13)
    r.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
    r2 = p_top.add_run("───────── ❖ ─────────")
    r2.font.size = Pt(12)
    r2.font.color.rgb = RGBColor(0xB4, 0x53, 0x09)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(38)
    rt1 = p_title.add_run("BÁO CÁO ĐỒ ÁN MÔN HỌC\n")
    rt1.bold = True
    rt1.font.size = Pt(17)
    rt1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
    rt2 = p_title.add_run("PHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN\n\n")
    rt2.bold = True
    rt2.font.size = Pt(14)
    rt2.font.color.rgb = RGBColor(0x33, 0x41, 0x55)
    rt3 = p_title.add_run("ĐỀ TÀI:\n")
    rt3.bold = True
    rt3.font.size = Pt(13)
    rt4 = p_title.add_run(
        "PHÂN TÍCH, THIẾT KẾ VÀ XÂY DỰNG HỆ SINH THÁI SHOWROOM Ô TÔ\n"
        "XE ĐIỆN (EV) – HYBRID – XE XĂNG HẠNG SANG, TÍCH HỢP AI QUẢN TRỊ,\n"
        "CƠ CHẾ AUTO-ƯU TIÊN SLA, MOBILE APP PWA & HỆ THỐNG DMS/ERP\n"
        "(AUTOVERSE ATELIER & AUTONOMOUS DMS — 28 BẢNG 3NF)"
    )
    rt4.bold = True
    rt4.font.size = Pt(14.5)
    rt4.font.color.rgb = RGBColor(0x92, 0x40, 0x0E)

    # Info box on cover
    info_tbl = doc.add_table(rows=5, cols=2)
    info_rows = [
        ("Giảng viên hướng dẫn:", "[Họ và tên Giảng viên hướng dẫn]"),
        ("Sinh viên thực hiện:", "Nguyễn Văn Lộc (GitHub: locnv24th-spec)"),
        ("Kho mã nguồn Online:", "https://github.com/locnv24th-spec/autoverse-enterprise"),
        ("Cơ sở dữ liệu & Kiến trúc:", "SQL Server Express (28 bảng 3NF) • ASP.NET Core 8 • React/TS • SignalR"),
        ("Phiên bản & Thời gian:", "Phiên bản Hoàn thiện v3.0 — Tháng 12/2026"),
    ]
    for idx, (k, v) in enumerate(info_rows):
        info_tbl.rows[idx].cells[0].text = k
        info_tbl.rows[idx].cells[1].text = v
        info_tbl.rows[idx].cells[0].width = Inches(2.2)
        info_tbl.rows[idx].cells[1].width = Inches(4.1)
        for c_i in range(2):
            for pr in info_tbl.rows[idx].cells[c_i].paragraphs:
                pr.paragraph_format.space_before = Pt(4)
                pr.paragraph_format.space_after = Pt(4)
                for rn in pr.runs:
                    rn.font.name = "Times New Roman"
                    rn.font.size = Pt(11)
                    if c_i == 0:
                        rn.bold = True
    info_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER

    p_loc = doc.add_paragraph()
    p_loc.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_loc.paragraph_format.space_before = Pt(55)
    rl = p_loc.add_run("TP. Hồ Chí Minh, năm 2026")
    rl.bold = True
    rl.font.size = Pt(12)

    doc.add_page_break()

    # ================= LỜI CẢM ƠN =================
    add_h1(doc, "LỜI CẢM ƠN", "sec_camon")
    add_body(doc, "Đầu tiên, tác giả xin gửi lời cảm ơn chân thành đến tập thể quý Thầy Cô Khoa Hệ thống Thông tin đã trang bị nền tảng kiến thức bài bản về Phân tích Thiết kế Hệ thống Thông tin, Cơ sở dữ liệu quan hệ chuẩn hóa 3NF, Kiến trúc phần mềm nhiều tầng và Công nghệ phát triển ứng dụng hiện đại.")
    add_body(doc, "Đặc biệt, tác giả xin bày tỏ lòng biết ơn sâu sắc tới Giảng viên hướng dẫn môn Phân tích Thiết kế Hệ thống Thông tin đã tận tình định hướng, góp ý về cấu trúc báo cáo, tính nhất quán giữa mô hình phân tích (Use Case, DFD, ERD, Sequence) và hệ thống triển khai thực tế.")
    add_body(doc, "Trong quá trình xây dựng hệ sinh thái AutoVerse Atelier & Autonomous DMS (phiên bản hoàn thiện v3.0 gồm 28 bảng SQL Server, Web Showroom hạng sang, Mobile App PWA đồng bộ, Cơ chế Auto-Ưu tiên SLA và AI Quản trị), tác giả đã nỗ lực vận dụng tối đa lý thuyết vào thực tiễn doanh nghiệp ô tô hiện đại. Tuy nhiên báo cáo khó tránh khỏi những điểm cần cải thiện; rất mong nhận được ý kiến đóng góp quý báu từ quý Thầy Cô để tiếp tục hoàn thiện.")
    p_sign = doc.add_paragraph()
    p_sign.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    p_sign.add_run("\nXin chân thành cảm ơn!\nSinh viên thực hiện").bold = True

    doc.add_page_break()

    # ================= NHẬN XÉT CỦA GIẢNG VIÊN (THEO MẪU BaoCaoPTTK_Mau_V2.pdf) =================
    add_h1(doc, "NHẬN XÉT CỦA GIẢNG VIÊN", "sec_nhanxet")
    for _ in range(18):
        p_dot = doc.add_paragraph("....................................................................................................................................................................")
        p_dot.paragraph_format.space_after = Pt(6)
    p_grade = doc.add_paragraph("\nĐiểm đánh giá: ........................... / 10                    Chữ ký Giảng viên: .........................................")
    p_grade.runs[0].bold = True

    doc.add_page_break()

    # ================= MỤC LỤC (CLICKABLE INTERNAL JUMP LINKS!) =================
    add_h1(doc, "MỤC LỤC", "sec_toc")
    add_word_toc_field(doc)

    toc_entries = [
        ("LỜI CẢM ƠN", "sec_camon", 0),
        ("NHẬN XÉT CỦA GIẢNG VIÊN", "sec_nhanxet", 0),
        ("DANH MỤC HÌNH ẢNH (16 HÌNH)", "sec_lof", 0),
        ("DANH MỤC BẢNG BIỂU (12 BẢNG)", "sec_lot", 0),
        ("LỜI NÓI ĐẦU & GIỚI THIỆU", "sec_intro", 0),
        ("CHƯƠNG 1. PHÁT BIỂU BÀI TOÁN & KHẢO SÁT HIỆN TRẠNG", "ch1", 0),
        ("1.1. Nội dung đề tài & Bối cảnh thị trường ô tô Xe Điện – Hybrid – Xe Xăng", "ch1_1", 1),
        ("1.2. Khảo sát hiện trạng: Cơ cấu phòng ban & Quy trình nghiệp vụ", "ch1_2", 1),
        ("1.3. Đánh giá hiện trạng (Thiếu – Kém hiệu lực – Tốn kém)", "ch1_3", 1),
        ("1.4. Yêu cầu hệ thống, Phân quyền 6 vai trò & Ràng buộc nghiệp vụ", "ch1_4", 1),
        ("1.5. Lựa chọn phương án thiết kế & Nền tảng công nghệ", "ch1_5", 1),
        ("CHƯƠNG 2. PHÂN TÍCH THIẾT KẾ THÀNH PHẦN XỬ LÝ (UML, DFD & AUTO-OPS)", "ch2", 0),
        ("2.1. Biểu đồ Use Case tổng quát, DFD mức đỉnh & Đặc tả Ca sử dụng", "ch2_1", 1),
        ("2.2. Cơ chế Logic Auto-Ưu tiên (0–100đ), SLA & AI Quản trị Điều hành", "ch2_2", 1),
        ("2.3. Biểu đồ Trình tự (UML Sequence) Đặt cọc Khóa VIN & Đồng bộ Realtime", "ch2_3", 1),
        ("CHƯƠNG 3. PHÂN TÍCH THIẾT KẾ THÀNH PHẦN DỮ LIỆU (ERD 28 BẢNG 3NF)", "ch3", 0),
        ("3.1. Sơ đồ Cấu trúc ERD Toàn bộ 28 Bảng Quản lý Hệ thống (AutoVerseDB)", "ch3_1", 1),
        ("3.2. Mô hình Tổ chức Dữ liệu Logic (28 Lược đồ Quan hệ chuẩn 3NF)", "ch3_2", 1),
        ("3.3. Đặc tả Chi tiết Các Bảng & Kiểu Dữ liệu (Data Dictionary 28 Bảng)", "ch3_3", 1),
        ("3.4. Views Thống kê, Stored Procedure & Khóa Lạc quan RowVersion", "ch3_4", 1),
        ("CHƯƠNG 4. KIẾN TRÚC 3 TẦNG, PHÂN QUYỀN RBAC 2 CẤP & BẢN ĐỒ MÃ NGUỒN", "ch4", 0),
        ("4.1. Kiến trúc Đồng bộ 1 Nguồn Web Atelier – Mobile PWA – Online Server", "ch4_1", 1),
        ("4.2. Bảo mật JWT/SHA256, Ma trận RBAC 18×6 (Xem/Sửa) & SystemAuditLogs", "ch4_2", 1),
        ("4.3. Bảng Đối chiếu Chi tiết 23 Chức năng ↔ File Mã nguồn (Code Map)", "ch4_3", 1),
        ("CHƯƠNG 5. THIẾT KẾ GIAO DIỆN & KẾT QUẢ THỰC NGHIỆM (PHIÊN BẢN v3.0)", "ch5", 0),
        ("5.1. Giao diện Khách hàng — Showroom Hạng Sang AutoVerse Atelier", "ch5_1", 1),
        ("5.2. Giao diện Nhân viên & Admin — Cổng Điều hành Autonomous DMS/ERP", "ch5_2", 1),
        ("5.3. Giao diện Ứng dụng Di động Đồng bộ Mobile App PWA", "ch5_3", 1),
        ("5.4. Kết quả Kiểm thử Tích hợp, Bảo mật RBAC & Online HTTPS", "ch5_4", 1),
        ("CHƯƠNG 6. KẾT LUẬN & HƯỚNG PHÁT TRIỂN", "ch6", 0),
        ("6.1. Môi trường phát triển & Môi trường triển khai thực tế", "ch6_1", 1),
        ("6.2. Kết quả đạt được, Hạn chế & Hướng phát triển", "ch6_2", 1),
        ("TÀI LIỆU THAM KHẢO (12 NGUỒN CHÍNH THỐNG)", "sec_refs", 0),
    ]
    for title, bm, indent in toc_entries:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Inches(0.32 * indent)
        p.paragraph_format.space_after = Pt(2)
        add_internal_link(p, title, bm, bold=(indent == 0), color="0F172A" if indent == 0 else "1D4ED8", size=11 if indent == 0 else 10.5)

    doc.add_page_break()

    # ================= DANH MỤC HÌNH ẢNH & BẢNG BIỂU =================
    add_h1(doc, "DANH MỤC HÌNH ẢNH", "sec_lof")
    figures_meta = [
        ("Hình 1: Sơ đồ Phân cấp Chức năng (BFD) & Cơ cấu Phòng ban AutoVerse", "fig_01"),
        ("Hình 2: Biểu đồ Use Case Tổng quát & Luồng Dữ liệu Mức Đỉnh (DFD Level 0)", "fig_02"),
        ("Hình 3: Sơ đồ Cấu trúc ERD Toàn bộ 28 Bảng Quản lý Hệ thống AutoVerseDB (3NF)", "fig_03"),
        ("Hình 4: Cơ chế Logic Auto-Ưu tiên (0–100đ), SLA, AI Quản trị & RBAC 2 Cấp", "fig_04"),
        ("Hình 5: Kiến trúc 3 Tầng Web Atelier – Mobile PWA – Online Server & Code Map", "fig_05"),
        ("Hình 6: Biểu đồ Trình tự (Sequence) Đặt cọc Khóa VIN & Đồng bộ Realtime", "fig_06"),
        ("Hình 7: Giao diện Trang chủ Showroom Hạng Sang AutoVerse Bespoke Atelier (v3.0)", "fig_07"),
        ("Hình 8: Bộ sưu tập 8 Dòng xe Điện/Hybrid/Xăng & Sắp xếp Auto-Priority", "fig_08"),
        ("Hình 9: Cấu hình Bespoke theo Tỉnh/Thành & Phiếu Báo Giá Lăn Bánh Chính Thức A4", "fig_09"),
        ("Hình 10: Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO) Xe Điện vs Xe Xăng", "fig_10"),
        ("Hình 11: Đặt lịch Lái thử Riêng tư (Auto-Priority SLA) & Trợ lý AI Concierge", "fig_11"),
        ("Hình 12: Cổng Điều hành Doanh nghiệp — Trung tâm Executive BI Command", "fig_12"),
        ("Hình 13: Phân hệ Auto-Ưu tiên SLA, Chỉ thị AI Quản trị 1 Chạm & Executive Copilot", "fig_13"),
        ("Hình 14: Phân hệ Quản lý Tài khoản Nhân sự, 6 Vai trò & Tải SLA", "fig_14"),
        ("Hình 15: Ma trận Phân quyền Động RBAC 2 Cấp (18×6: Xem/Sửa) & Audit Logs", "fig_15"),
        ("Hình 16: Ứng dụng Di động AutoVerse Mobile PWA đồng bộ Realtime (SYNC)", "fig_16"),
    ]
    for cap, bm in figures_meta:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        add_internal_link(p, cap, bm, bold=False, color="1D4ED8", size=10.5)

    add_h1(doc, "DANH MỤC BẢNG BIỂU", "sec_lot")
    tables_meta = [
        ("Bảng 1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_01"),
        ("Bảng 2: Ma trận Phân quyền 6 Vai trò Nhân sự & Admin (Tách biệt Quyền Xem & Sửa)", "tbl_02"),
        ("Bảng 3: Lựa chọn Công nghệ Triển khai Hệ sinh thái AutoVerse v3.0", "tbl_03"),
        ("Bảng 4: Đặc tả 6 Luật Tự động Chấm điểm & Phân bổ (AutomationRules)", "tbl_04"),
        ("Bảng 5: Danh mục 4 Chỉ thị AI Quản trị Thực thi Tự động 1 Chạm (AiManagementInsights)", "tbl_05"),
        ("Bảng 6: Đặc tả Dữ liệu Phân hệ 1 — Tổ chức, Nhân sự, RBAC & Kiểm toán (8 Bảng)", "tbl_06"),
        ("Bảng 7: Đặc tả Dữ liệu Phân hệ 2 — Danh mục Xe, Cấu hình & Kho VIN (5 Bảng)", "tbl_07"),
        ("Bảng 8: Đặc tả Dữ liệu Phân hệ 3 — Auto-Ưu tiên, AI Quản trị & Tham số (5 Bảng)", "tbl_08"),
        ("Bảng 9: Đặc tả Dữ liệu Phân hệ 4 — Khách hàng, CRM, QR, Thu cũ & Hợp đồng (6 Bảng)", "tbl_09"),
        ("Bảng 10: Đặc tả Dữ liệu Phân hệ 5 — Xưởng 5S, Phụ tùng & Trạm Sạc 350kW (4 Bảng)", "tbl_10"),
        ("Bảng 11: Bảng Đối chiếu 23 Chức năng Hệ thống ↔ File Mã nguồn (Code Map)", "tbl_11"),
        ("Bảng 12: Kết quả Kiểm thử Tích hợp, Bảo mật RBAC & Online HTTPS (12 Kịch bản)", "tbl_12"),
    ]
    for cap, bm in tables_meta:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        add_internal_link(p, cap, bm, bold=False, color="1D4ED8", size=10.5)

    add_styled_table(
        doc,
        ["Viết tắt", "Tiếng Anh đầy đủ", "Giải nghĩa trong hệ thống AutoVerse"],
        [
            ["EV / PHEV / ICE", "Electric / Plug-in Hybrid / Internal Combustion", "Xe thuần điện / Xe xăng lai điện sạc ngoài / Xe động cơ đốt trong (xăng)"],
            ["VIN", "Vehicle Identification Number", "Số khung 17 ký tự định danh duy nhất cho từng chiếc xe vật lý trong kho"],
            ["DMS / ERP", "Dealer Management System / Enterprise Resource Planning", "Hệ thống quản trị đại lý ô tô và hoạch định nguồn lực doanh nghiệp"],
            ["TCO", "Total Cost of Ownership", "Tổng chi phí sở hữu xe (giá mua, thuế trước bạ, điện/xăng, bảo dưỡng 5 năm)"],
            ["SLA", "Service Level Agreement", "Cam kết thời gian phản hồi tối đa theo mức độ ưu tiên (P1: 15 phút)"],
            ["RBAC", "Role-Based Access Control", "Kiểm soát truy cập theo vai trò, phân tách quyền Xem (View) và Sửa (Edit)"],
            ["RAG", "Retrieval-Augmented Generation", "Kỹ thuật AI truy xuất dữ liệu sống từ SQL Server trước khi sinh tư vấn"],
            ["SoH / FIFO", "State of Health / First-In First-Out", "Chỉ số sức khỏe pin cao áp EV (%) / Quy tắc ưu tiên xuất kho nhập trước"],
            ["PWA / 3NF", "Progressive Web App / Third Normal Form", "Ứng dụng web cài đặt lên điện thoại / Dạng chuẩn hóa CSDL bậc 3"],
        ],
        "Bảng 1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_01", [1.2, 2.3, 2.9]
    )

    doc.add_page_break()

    # ================= LỜI NÓI ĐẦU =================
    add_h1(doc, "LỜI NÓI ĐẦU & GIỚI THIỆU", "sec_intro")
    add_body(doc, "Ngành công nghiệp ô tô toàn cầu đang trải qua cuộc chuyển dịch kép lớn nhất trong hơn một thế kỷ: chuyển dịch năng lượng từ động cơ đốt trong (ICE) sang xe lai điện (Hybrid PHEV) và xe thuần điện (EV), đồng thời chuyển dịch mô hình bán lẻ từ showroom truyền thống sang thương mại điện tử đa kênh tích hợp Trí tuệ nhân tạo (AI). Theo báo cáo IEA Global EV Outlook 2025 [2], doanh số xe điện toàn cầu đã vượt mốc 17 triệu chiếc và chiếm hơn 20% thị phần ô tô mới. Tại Việt Nam, Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 của Chính phủ [1] tiếp tục gia hạn chính sách miễn 100% lệ phí trước bạ lần đầu cho ô tô điện chạy pin đến hết ngày 28/02/2027, tạo động lực mạnh mẽ cho các doanh nghiệp phân phối song song xe xăng và xe điện.")
    add_body(doc, "Tuy nhiên, phần lớn các hệ thống đại lý ô tô hiện nay vẫn vận hành rời rạc: trang web chỉ dừng ở dạng bảng tin tĩnh, quản lý kho số khung VIN bằng Excel dẫn đến rủi ro đặt cọc trùng xe, nhân viên chăm sóc khách hàng xử lý thủ công thiếu cơ chế ưu tiên theo SLA, và ứng dụng di động không đồng bộ với cổng quản trị nội bộ. Xuất phát từ bài toán thực tiễn đó, đồ án tập trung phân tích, thiết kế và xây dựng hoàn chỉnh hệ sinh thái AutoVerse Atelier & Autonomous DMS (v3.0) hợp nhất trên một cơ sở dữ liệu duy nhất gồm 28 bảng chuẩn 3NF, kết nối đồng thời Luxury Web Showroom, Mobile App PWA, Cơ chế Auto-Ưu tiên SLA, Trợ lý AI Concierge & AI Quản trị Điều hành, cùng Ma trận phân quyền RBAC 2 cấp minh bạch.")

    # ================= CHƯƠNG 1 =================
    doc.add_page_break()
    add_h1(doc, "CHƯƠNG 1. PHÁT BIỂU BÀI TOÁN & KHẢO SÁT HIỆN TRẠNG", "ch1")

    add_h2(doc, "1.1. Nội dung đề tài & Bối cảnh thị trường ô tô Xe Điện – Hybrid – Xe Xăng", "ch1_1")
    add_body(doc, "Tập đoàn phân phối ô tô hạng sang AutoVerse Vietnam vận hành chuỗi 3 Showroom Flagship 5S tại Quận 1 (TP. Hồ Chí Minh), Tràng Tiền (Hà Nội) và EV Hub Thủ Đức, kinh doanh đồng thời 8 dòng xe thuộc 3 hệ truyền động: Thuần điện 800V (Aether X9 Horizon AWD, Valkyr S7 Apex GT, Aether E5 Urban Pro), Xăng lai điện Plug-in Hybrid (Aurelia Sovereign 450h+ PHEV, Aurelia Celestial 600h Executive) và Động cơ xăng hiệu năng cao (Corsa Veloce R8 Twin-Turbo, Corsa Stelvio Trofeo V6 Bi-Turbo, Aurelia Grandeur 350 Turbo).")
    add_body(doc, "Ban Giám đốc đặt bài toán xây dựng một nền tảng số hợp nhất phục vụ hai nhóm đối tượng cốt lõi: (1) Khách hàng vãng lai và Thành viên VIP tìm hiểu xe, so sánh TCO 5 năm, tính lăn bánh theo tỉnh/thành, xuất Phiếu báo giá A4, đặt lịch lái thử QR, định giá thu cũ đổi mới và đặt cọc khóa số khung VIN trên cả Web và Mobile App; (2) Đội ngũ nhân sự và Ban Giám đốc thuộc 5 phòng ban vận hành kho VIN, phễu CRM tự động ưu tiên, hợp đồng mua bán A4, xưởng dịch vụ 5S đo sức khỏe pin EV, trạm sạc 350kW, bảng lương hoa hồng và kiểm soát phân quyền nghiêm ngặt.")

    add_h2(doc, "1.2. Khảo sát hiện trạng: Cơ cấu phòng ban & Quy trình nghiệp vụ", "ch1_2")
    add_body(doc, "Qua khảo sát quy trình thực tế tại các đại lý ô tô đa thương hiệu, tổ chức doanh nghiệp được phân thành 5 phòng ban với 6 chức danh chuyên môn trực tiếp tương tác trên hệ thống phần mềm:")
    add_body(doc, "Quản trị chiến lược, điều hành doanh thu hợp nhất, phê duyệt các chỉ thị tự động từ AI Quản trị, cấp phát tài khoản nhân sự và cấu hình ma trận phân quyền RBAC.", "Ban Giám đốc & Điều hành (CEO/Admin, Giám đốc Showroom): ", bullet=True)
    add_body(doc, "Tư vấn xe xăng/điện, tiếp nhận lịch lái thử qua QR Pass, theo dõi phễu CRM theo thứ tự ưu tiên SLA, thẩm định thu cũ đổi mới và lập hợp đồng đặt cọc/mua bán A4.", "Khối Kinh doanh & Showroom (Chuyên viên Tư vấn Sales): ", bullet=True)
    add_body(doc, "Tiếp nhận lệnh bảo dưỡng 5S, chẩn đoán sức khỏe pin cao áp (SoH %), quản lý tồn kho phụ tùng/pin EV và điều phối trạng thái trụ sạc siêu nhanh 350kW.", "Xưởng Dịch vụ & Kỹ thuật EV (Kỹ sư Dịch vụ 5S): ", bullet=True)
    add_body(doc, "Theo dõi giải ngân trả góp ngân hàng, xuất báo cáo doanh thu CSV/A4, quản lý chấm công và tính bảng lương cộng hoa hồng tự động theo doanh số từng xe đã bán.", "Phòng Tài chính, Ngân hàng & Nhân sự (Finance & HR): ", bullet=True)
    add_body(doc, "Quản trị chương trình khuyến mãi/voucher, phân tích nhật ký hội thoại AI Concierge để nắm bắt nhu cầu thị trường và chăm sóc khách hàng hạng Silver/Gold/Platinum.", "Phòng Marketing, CRM & Trải nghiệm Khách hàng: ", bullet=True)

    add_figure(doc, "fig_01_org_and_bfd.png",
               "Hình 1: Sơ đồ Phân cấp Chức năng (BFD) & Cơ cấu Phòng ban AutoVerse Enterprise",
               "Tác giả tổng hợp & chuẩn hóa theo mẫu PTTKHTTT từ cấu trúc 5 phòng ban và 18 phân hệ AutoVerseDB",
               "fig_01", width_inches=6.35)

    add_h2(doc, "1.3. Đánh giá hiện trạng (Thiếu – Kém hiệu lực – Tốn kém)", "ch1_3")
    add_body(doc, "Không có công cụ tính toán tự động chi phí sở hữu 5 năm (TCO) giữa xe điện và xe xăng theo chính sách 0% trước bạ (NĐ 51/2025/NĐ-CP); thiếu liên kết thời gian thực giữa kho số khung VIN vật lý với trang web bán hàng và ứng dụng di động.", "Điểm thiếu: ", bullet=True)
    add_body(doc, "Mọi hồ sơ khách hàng tiềm năng (Lead) bị xử lý theo thứ tự đến trước – làm trước mà không phân biệt khách Platinum VIP, đơn đặt cọc giá trị cao hay hồ sơ sắp quá hạn SLA; không có cơ chế kiểm soát phân quyền tách biệt giữa quyền Xem và quyền Chỉnh sửa dẫn tới lộ giá vốn nhập xe.", "Kém hiệu lực: ", bullet=True)
    add_body(doc, "Tốn nhiều thời gian tổng hợp thủ công bảng lương hoa hồng, kiểm kê kho phụ tùng bị thiếu đột ngột trước lịch xưởng, và mất cơ hội chốt đơn khi không điều phối cân bằng tải cho nhân viên kinh doanh.", "Tốn kém: ", bullet=True)

    add_h2(doc, "1.4. Yêu cầu hệ thống, Phân quyền 6 vai trò & Ràng buộc nghiệp vụ", "ch1_4")
    add_body(doc, "Hệ thống phải đáp ứng chặt chẽ các ràng buộc: (1) Một số khung VIN tại một thời điểm chỉ được đặt cọc bởi duy nhất một đơn hàng hợp lệ (chống tranh chấp bằng Optimistic Concurrency RowVersion [4]); (2) Tự động áp dụng 0% lệ phí trước bạ cho xe EV, 10–12% cho xe xăng/hybrid theo khu vực TP.HCM/Hà Nội/Tỉnh; (3) Phân quyền RBAC chuẩn NIST [7] tách biệt rõ Quyền Xem (CanView) và Quyền Sửa (CanEdit) trên cả giao diện lẫn API Backend (trả HTTP 403 khi vi phạm) và lưu vết vào SystemAuditLogs.")

    add_styled_table(
        doc,
        ["Chức danh (RoleCode)", "Số phân hệ Xem", "Số phân hệ Sửa", "Phạm vi Chỉnh sửa (CanEdit)", "Phạm vi Chỉ xem (Read-Only)"],
        [
            ["CEO / Super Admin (ADMIN)", "18 / 18", "18 / 18", "Toàn bộ 18 phân hệ, cấp/khóa Tài khoản Nhân sự, chỉnh RBAC & AI Key", "Không giới hạn"],
            ["Giám đốc Showroom (DIRECTOR)", "18 / 18", "16 / 18", "Điều hành BI, Kho VIN, CRM, Hợp đồng, Phê duyệt Thực thi AI Ops", "Tài khoản Nhân sự, Ma trận RBAC"],
            ["Chuyên viên Sales (SALES)", "11 / 18", "5 / 18", "CRM, Lái thử QR, Hợp đồng, Thu cũ Trade-In, Khách hàng VIP", "Kho VIN (ẩn Giá vốn), BI, Auto-Queue, Khuyến mãi"],
            ["Kỹ sư Xưởng 5S (SERVICE_ENG)", "6 / 18", "3 / 18", "Lệnh Xưởng 5S & Pin SoH, Kho Phụ tùng, Trạm Sạc 350kW", "Kho VIN (ẩn Giá vốn), BI, Auto-Queue"],
            ["Tài chính & Nhân sự (FINANCE_HR)", "7 / 18", "3 / 18", "Hợp đồng, Bảng lương Hoa hồng & Chấm công, Báo cáo CSV", "BI, Auto-Queue, Tài khoản Nhân sự, Khách VIP"],
            ["Marketing & AI (MARKETING)", "7 / 18", "3 / 18", "Khuyến mãi/Voucher, Nhật ký AI Copilot, Phễu CRM", "BI, Auto-Queue, Danh mục Xe, Khách VIP"],
        ],
        "Bảng 2: Ma trận Phân quyền 6 Vai trò Nhân sự & Admin (Tách biệt Quyền Xem & Sửa)", "tbl_02", [1.4, 0.7, 0.7, 2.0, 1.6]
    )

    add_h2(doc, "1.5. Lựa chọn phương án thiết kế & Nền tảng công nghệ", "ch1_5")
    add_styled_table(
        doc,
        ["Tầng hệ thống", "Công nghệ lựa chọn", "Lý do lựa chọn & Nguồn chuẩn"],
        [
            ["Cơ sở dữ liệu", "Microsoft SQL Server Express (28 bảng 3NF)", "Hỗ trợ chặt chẽ giao dịch ACID, khóa RowVersion, Views & Stored Procedures [5]"],
            ["Backend API Server", "C# / ASP.NET Core 8 + EF Core 8 + SignalR", "Hiệu năng cao, hỗ trợ WebSocket SignalR đồng bộ đa nền tảng tức thời [3][4]"],
            ["Xác thực & Bảo mật", "JWT Bearer (RFC 7519) + SHA256 + Dual RBAC", "Xác thực không trạng thái an toàn, kiểm tra quyền trực tiếp từ SQL Server [6][7]"],
            ["Web Showroom & ERP", "React 19 + TypeScript + Vite + Tailwind + Recharts", "Giao diện hạng sang phản hồi nhanh, biểu đồ tương tác TCO/BI và in A4 chuẩn [8]"],
            ["Mobile App Đồng bộ", "React + TypeScript + PWA (manifest.json)", "Cài đặt trực tiếp lên điện thoại iOS/Android, dùng chung API & SignalR [10]"],
            ["AI & Online Tunnel", "Live-DB RAG + Gemini 2.0 Flash + Cloudflare Tunnel", "AI trả lời theo dữ liệu kho thật [11], xuất bản HTTPS công khai an toàn [12]"],
        ],
        "Bảng 3: Lựa chọn Công nghệ Triển khai Hệ sinh thái AutoVerse v3.0", "tbl_03", [1.3, 2.3, 2.8]
    )

    # ================= CHƯƠNG 2 =================
    doc.add_page_break()
    add_h1(doc, "CHƯƠNG 2. PHÂN TÍCH THIẾT KẾ THÀNH PHẦN XỬ LÝ (UML, DFD & AUTO-OPS)", "ch2")

    add_h2(doc, "2.1. Biểu đồ Use Case tổng quát, DFD mức đỉnh & Đặc tả Ca sử dụng", "ch2_1")
    add_body(doc, "Theo chuẩn UML 2.5.1 [9] và phương pháp mô hình hóa xử lý phân rã từ mức đỉnh, toàn bộ tương tác giữa 8 nhóm tác nhân với 8 cụm chức năng nghiệp vụ của AutoVerse được thể hiện tại Hình 2.")
    add_figure(doc, "fig_02_usecase_and_dfd.png",
               "Hình 2: Biểu đồ Use Case Tổng quát & Luồng Dữ liệu Mức Đỉnh (DFD Level 0)",
               "Tác giả thiết kế theo chuẩn OMG UML 2.5.1 [9] cho hệ sinh thái AutoVerse v3.0",
               "fig_02", width_inches=6.35)

    add_h3(doc, "Đặc tả 3 Ca sử dụng Cốt lõi (Theo mẫu chuẩn PTTKHTTT)")
    add_body(doc, "Mục đích: Cho phép khách hàng chọn mẫu xe, cấu hình màu/nội thất/gói Tech, chọn số khung VIN theo chuẩn FIFO, áp mã khuyến mãi, tính lăn bánh và đặt cọc giữ VIN trực tuyến. Tác nhân: Khách hàng VIP (Web/Mobile App). Tiền điều kiện: Đã đăng nhập AutoVerse ID; số VIN có Status ∈ {ShowroomDisplay, InStock}. Luồng chính: (1) Gửi POST /api/sales/orders → (2) Backend kiểm tra trạng thái VIN & áp dụng RowVersion lock → (3) Tính thuế trước bạ 0% EV / 10% ICE, tiền cọc 5%, trả góp & hoa hồng Sales → (4) Chuyển VIN sang 'Reserved', cộng +2.500 điểm VIP, tự động đẩy tác vụ P1 vào PriorityWorkQueue → (5) Phát sự kiện SignalR DataSynced đồng bộ tức thời sang Showroom, Mobile App và ERP. Ngoại lệ: Nếu hai người đặt cùng một VIN đồng thời, hệ thống trả HTTP 409 Conflict cho giao dịch sau.", "UC03 — Đặt cọc Khóa số khung VIN Online: ", bullet=True)
    add_body(doc, "Mục đích: Tự động chấm điểm ưu tiên (0–100đ) cho mọi Lead, Đơn cọc, Lịch lái thử, Thu cũ và Cảnh báo tồn kho; cân bằng tải nhân sự và cho phép lãnh đạo thực thi 1 chạm các chỉ thị AI. Tác nhân: AI Engine, CEO/Admin, Giám đốc Showroom. Luồng chính: (1) Quét toàn bộ bảng SalesLeads, VehicleOrders, TradeInRequests, PartsInventory → (2) Áp dụng 6 luật trong AutomationRules để cập nhật PriorityScore, PriorityTier và leo thang các mục quá hạn SLA → (3) Gán nhân sự có tải hàng đợi thấp nhất đúng chi nhánh → (4) Ghi vết vào SystemAuditLogs và đồng bộ giao diện ERP.", "UC04 — Điều phối Auto-Ưu tiên SLA & Thực thi AI Quản trị: ", bullet=True)
    add_body(doc, "Mục đích: Quản lý vòng đời tài khoản nhân viên/quản trị viên và cấu hình ma trận phân quyền 18×6 tách biệt quyền Xem và quyền Sửa. Tác nhân: CEO / Super Admin. Tiền điều kiện: Quyền ADMIN_SYSTEM và STAFF_ACCOUNTS có CanEdit = 1. Hậu điều kiện: Mọi thay đổi hiệu lực ngay lập tức trên API mà không cần khởi động lại server và được ghi vào SystemAuditLogs.", "UC08 — Quản lý Tài khoản Nhân sự & Phân quyền RBAC 2 Cấp: ", bullet=True)

    add_h2(doc, "2.2. Cơ chế Logic Auto-Ưu tiên (0–100đ), SLA & AI Quản trị Điều hành", "ch2_2")
    add_body(doc, "Điểm đột phá cốt lõi của AutoVerse v3.0 là bộ máy tự động hóa nghiệp vụ AutonomousOpsService.cs kết hợp giữa thuật toán chấm điểm tất định (Deterministic Multi-Factor Scoring) và trợ lý AI Quản trị Điều hành:")
    add_body(doc, "Điểm ưu tiên được tính tự động theo công thức chuẩn hóa trong khoảng [25, 99]: PriorityScore = clamp(35 + W_VIP + W_Deal + W_Intent + W_Channel + W_Wait, 25, 99). Trong đó: W_VIP = 26 (Platinum), 16 (Gold), 8 (Silver); W_Deal = 22 (≥2.8 Tỷ), 15 (≥1.5 Tỷ), 9 (<1.5 Tỷ); W_Intent = 18 (đã đặt cọc/có Trade-In), 12 (đang đàm phán/lái thử); W_Channel = 6 (tương tác AI/Mobile App); W_Wait = 12 (chờ ≥45 phút tự leo thang SLA). Từ điểm số, hệ thống phân tầng tự động: P1_CRITICAL (≥85đ, SLA 15 phút), P2_HIGH (≥70đ, SLA 45 phút), P3_STANDARD (≥52đ, SLA 120 phút) và P4_NURTURE (<52đ, SLA 360 phút).")

    add_figure(doc, "fig_04_autopriority_ai_rbac_flow.png",
               "Hình 4: Cơ chế Logic Auto-Ưu tiên (0–100đ), SLA, AI Quản trị & RBAC 2 Cấp",
               "Trích xuất từ trang 2 của file Draw.io 01_ERD_Full_Web_Management_28_Tables.drawio và AutonomousOpsService.cs",
               "fig_04", width_inches=6.35)

    add_styled_table(
        doc,
        ["Mã Luật (RuleCode)", "Tên Quy tắc Tự động", "Điều kiện Kích hoạt", "Điểm cộng", "SLA (phút)", "Vai trò nhận"],
        [
            ["RULE-VIP-PLATINUM", "Ưu tiên Tuyệt đối Khách Platinum & Đơn > 2.5 Tỷ", "VipTier == Platinum OR Budget >= 2.5B", "+30đ", "15p", "DIRECTOR"],
            ["RULE-VIN-DEPOSIT", "Khóa VIN & Đẩy P1 khi Khách Đặt cọc Online", "Order.Status == Deposited", "+28đ", "15p", "SALES"],
            ["RULE-FIFO-VIN", "Đề xuất Số khung VIN Nhập kho Sớm nhất (FIFO)", "Inventory IN (Display, InStock)", "+20đ", "60p", "SALES"],
            ["RULE-QR-TESTDRIVE", "Điều phối Xe Lái thử & Sales trước 2 giờ", "TestDrive.ScheduledAt <= +120p", "+24đ", "20p", "SALES"],
            ["RULE-EV-BATTERY", "Ưu tiên Kỹ sư Pin khi SoH < 95% / Sạc bảo trì", "BatterySoH < 95 OR Charger=Maint", "+26đ", "30p", "SERVICE_ENG"],
            ["RULE-AUTO-RESTOCK", "Cảnh báo & Nhập kho Tự động khi Phụ tùng thấp", "StockQuantity <= LowStockThreshold", "+22đ", "45p", "SERVICE_ENG"],
        ],
        "Bảng 4: Đặc tả 6 Luật Tự động Chấm điểm & Phân bổ (AutomationRules)", "tbl_04", [1.15, 1.85, 1.55, 0.55, 0.55, 0.75]
    )

    add_styled_table(
        doc,
        ["Mã Chỉ thị", "Lĩnh vực", "Mã Thực thi (ActionType)", "Hành động Tự động khi Lãnh đạo bấm 1 Chạm", "Tác động ước tính"],
        [
            ["AI-OPS-01", "CRM_SLA", "AUTO_DISPATCH_VIP", "Đẩy hồ sơ VIP P1 lên đỉnh hàng đợi SLA 15p & gán Giám đốc Showroom", "~6.01 Tỷ VNĐ"],
            ["AI-OPS-02", "AfterSales", "AUTO_RESTOCK_PARTS", "Tự động cộng +15 đơn vị cho mọi phụ tùng dưới ngưỡng & đóng cảnh báo", "~320 Triệu VNĐ"],
            ["AI-OPS-03", "Inventory", "PROMOTE_AGING_VIN", "Gắn nhãn nổi bật các dòng Flagship biên lợi nhuận cao & phát hành mã VIP", "~950 Triệu VNĐ"],
            ["AI-OPS-04", "StaffKPI", "REBALANCE_WORKLOAD", "Chia đều toàn bộ tác vụ SLA đang mở cho đội ngũ Sales/Director", "~450 Triệu VNĐ"],
        ],
        "Bảng 5: Danh mục 4 Chỉ thị AI Quản trị Thực thi Tự động 1 Chạm (AiManagementInsights)", "tbl_05", [0.8, 0.85, 1.35, 2.4, 1.0]
    )

    add_h2(doc, "2.3. Biểu đồ Trình tự (UML Sequence) Đặt cọc Khóa VIN & Đồng bộ Realtime", "ch2_3")
    add_figure(doc, "fig_06_sequence_vin_sync.png",
               "Hình 6: Biểu đồ Trình tự (Sequence) Đặt cọc Khóa VIN & Đồng bộ Realtime Web – App – ERP",
               "Tác giả thiết kế đồng bộ với file docs/diagrams/03_UML_EndToEnd_Flow_And_Sync.drawio",
               "fig_06", width_inches=6.35)

    # ================= CHƯƠNG 3: ERD 28 BẢNG 3NF & DATA DICTIONARY =================
    doc.add_page_break()
    add_h1(doc, "CHƯƠNG 3. PHÂN TÍCH THIẾT KẾ THÀNH PHẦN DỮ LIỆU (ERD 28 BẢNG 3NF)", "ch3")

    add_h2(doc, "3.1. Sơ đồ Cấu trúc ERD Toàn bộ 28 Bảng Quản lý Hệ thống (AutoVerseDB)", "ch3_1")
    add_body(doc, "Cơ sở dữ liệu AutoVerseDB được chuẩn hóa hoàn toàn theo Dạng chuẩn bậc 3 (3NF) [5] gồm 28 bảng thực thể chia thành 5 phân hệ nghiệp vụ, đảm bảo không dư thừa dữ liệu, không dị thường cập nhật và toàn vẹn tham chiếu khóa ngoại tuyệt đối. Hình 3 trình bày cấu trúc đầy đủ toàn bộ 28 bảng kèm ký hiệu PK/FK/UQ và các đường nối quan hệ (1 — N), khớp 100% với file Draw.io thiết kế gốc (docs/diagrams/01_ERD_Full_Web_Management_28_Tables.drawio) và mã nguồn SQL Server (database/01_schema.sql).")

    add_figure(doc, "fig_03_full_erd_28_tables_structure.png",
               "Hình 3: Sơ đồ Cấu trúc ERD Toàn bộ 28 Bảng Quản lý Hệ thống AutoVerseDB (3NF)",
               "Xuất độ phân giải cao (5400×3480 px) khớp 100% với 01_ERD_Full_Web_Management_28_Tables.drawio & database/01_schema.sql",
               "fig_03", width_inches=6.5)

    add_h2(doc, "3.2. Mô hình Tổ chức Dữ liệu Logic (28 Lược đồ Quan hệ chuẩn 3NF)", "ch3_2")
    add_body(doc, "Từ mô hình thực thể – mối kết hợp (Hình 3), hệ thống chuyển đổi thành 28 lược đồ quan hệ logic sau (quy ước: Khóa chính viết IN ĐẬM, Khóa ngoại kèm ký hiệu [FK]):")
    schemas = [
        ("1. Showrooms", "(ShowroomId, Code, Name, City, Address, Hotline, HasEvSupercharger, HasServiceCenter, IsActive)"),
        ("2. Departments", "(DepartmentId, Code, Name, Description)"),
        ("3. Roles", "(RoleId, Code, Name, IsExecutive, BaseMonthlySalary, CommissionRatePercent)"),
        ("4. Features", "(FeatureId, Code, NameVi, NameEn, ModuleGroup)"),
        ("5. RolePermissions", "(RoleId [FK], FeatureId [FK], CanView, CanEdit)"),
        ("6. Employees", "(EmployeeId, EmployeeCode, FullName, Gender, Phone, Email, PasswordHash, HireDate, ShowroomId [FK], DepartmentId [FK], RoleId [FK], SalesTargetMonthly, IsActive)"),
        ("7. Attendances", "(AttendanceId, EmployeeId [FK], WorkDate, CheckInTime, CheckOutTime, WorkedHours, Status, Note)"),
        ("8. Brands", "(BrandId, Code, Name, Country, Segment, Tagline)"),
        ("9. VehicleCategories", "(CategoryId, Code, NameVi, NameEn)"),
        ("10. VehicleModels", "(ModelId, ModelCode, Name, BrandId [FK], CategoryId [FK], FuelType, BasePrice, Horsepower, TorqueNm, ZeroToHundredSec, RangeKm, BatteryKwh, FastChargeMins, FuelConsumptionLPer100Km, EnergyConsumptionKwhPer100Km, Seats, Drivetrain, Transmission, WarrantyYears, ImageUrl, HeroTagline, Description, IsFeatured, IsActive)"),
        ("11. VehicleTrimsAndColors", "(TrimOptionId, ModelId [FK], OptionType, OptionName, ColorHex, PriceDelta)"),
        ("12. VehicleInventory", "(InventoryId, VinNumber, ModelId [FK], ShowroomId [FK], ExteriorColor, InteriorTrim, ManufactureYear, CostPrice, SellingPrice, Status, OdometerKm, BatterySoHPercent, ArrivedDate)"),
        ("13. Customers", "(CustomerId, CustomerCode, FullName, Phone, Email, City, PasswordHash, VipTier, LoyaltyPoints, PreferredFuelType, RegisteredAt, IsActive)"),
        ("14. SalesLeads", "(LeadId, LeadCode, CustomerId [FK], FullName, Phone, Email, InterestedModelId [FK], AssignedSalesId [FK], SourceChannel, Stage, BudgetMax, PriorityScore, PriorityTier, AutoPriorityReason, SlaDueAt, Notes, CreatedAt, UpdatedAt)"),
        ("15. TestDriveBookings", "(BookingId, BookingCode, CustomerId [FK], ModelId [FK], ShowroomId [FK], AssignedSalesId [FK], ScheduledAt, QrCodeToken, SourcePlatform, Status, CustomerRating, Feedback, CreatedAt)"),
        ("16. TradeInRequests", "(TradeInId, RequestCode, CustomerId [FK], CurrentVehicleMake, CurrentVehicleModel, ManufactureYear, OdometerKm, ConditionGrade, EstimatedValue, TargetModelId [FK], Status, CreatedAt)"),
        ("17. Promotions", "(PromotionId, Code, Title, Description, ApplicableFuelType, DiscountAmount, DiscountPercent, StartDate, EndDate, IsActive)"),
        ("18. VehicleOrders", "(OrderId, OrderCode, CustomerId [FK], InventoryId [FK], SalesEmployeeId [FK], PromotionId [FK], ConfiguredOptionsJson, VehicleBasePrice, OptionsPrice, DiscountAmount, TradeInDeduction, RegistrationTax, TotalOnRoadPrice, DepositAmount, PaymentType, LoanTermMonths, InterestRatePercent, MonthlyInstallment, SalesCommissionAmount, SourcePlatform, Status, CreatedAt, DeliveredAt, RowVersion)"),
        ("19. ChargingStations", "(StationId, StationCode, ShowroomId [FK], Name, PowerKw, ConnectorType, PricePerKwh, Status)"),
        ("20. PartsInventory", "(PartId, PartCode, Name, Category, ApplicableFuelType, UnitPrice, StockQuantity, LowStockThreshold)"),
        ("21. ServiceAppointments", "(ServiceId, ServiceCode, CustomerId [FK], ShowroomId [FK], TechnicianId [FK], VehicleName, PlateOrVin, FuelType, ServiceType, ScheduledAt, BatteryHealthSoH, LaborCost, PartsCost, TotalCost, Status, Notes, CreatedAt)"),
        ("22. ServiceOrderParts", "(ServiceId [FK], PartId [FK], Quantity, UnitPriceSnapshot, LineTotal)"),
        ("23. AiConversations", "(ConversationId, SessionId, CustomerId [FK], Channel, UserMessage, AiResponse, DetectedIntent, RecommendedModelCodes, CreatedAt)"),
        ("24. SystemSettings", "(SettingKey, SettingValue, Description, UpdatedAt)"),
        ("25. AutomationRules", "(RuleId, RuleCode, Name, Category, ConditionExpression, PriorityBoost, SlaMinutes, AutoAssignRoleCode, IsActive, ExecutionCount, LastExecutedAt)"),
        ("26. PriorityWorkQueue", "(WorkItemId, WorkCode, SourceType, SourceRefCode, Title, PriorityScore, PriorityTier, AutoReason, AiNextAction, ShowroomId [FK], AssignedEmployeeId [FK], SlaDueAt, Status, CreatedAt, CompletedAt)"),
        ("27. AiManagementInsights", "(InsightId, InsightCode, Domain, Severity, Title, ExecutiveSummary, RecommendedAction, ActionType, EstimatedImpactVnd, ConfidencePercent, GeneratedByEmployeeId [FK], Status, CreatedAt, ExecutedAt)"),
        ("28. SystemAuditLogs", "(AuditId, EmployeeId [FK], CustomerId [FK], ActorName, ActorRole, ActionCode, ModuleCode, TargetRef, Summary, Channel, CreatedAt)"),
    ]
    for tbl_name, attrs in schemas:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(1.5)
        p.paragraph_format.line_spacing = 1.15
        r1 = p.add_run(tbl_name + " ")
        r1.bold = True
        r1.font.size = Pt(10)
        r1.font.color.rgb = RGBColor(0x1E, 0x3A, 0x8A)
        r2 = p.add_run(attrs)
        r2.font.size = Pt(9.8)

    add_h2(doc, "3.3. Đặc tả Chi tiết Các Bảng & Kiểu Dữ liệu (Data Dictionary 28 Bảng)", "ch3_3")
    add_styled_table(
        doc, ["STT", "Tên bảng", "Khóa chính (PK)", "Khóa ngoại (FK) & Ràng buộc chính", "Vai trò nghiệp vụ"],
        [
            ["1", "Showrooms", "ShowroomId (INT)", "Code (UNIQUE), HasEvSupercharger (BIT)", "Quản lý 3 chi nhánh Flagship 5S & hạ tầng sạc"],
            ["2", "Departments", "DepartmentId (INT)", "Code (UNIQUE)", "Danh mục 5 phòng ban trực thuộc doanh nghiệp"],
            ["3", "Roles", "RoleId (INT)", "Code (UNIQUE), BaseMonthlySalary, CommissionRate%", "Định nghĩa 6 vai trò, lương cứng & % hoa hồng"],
            ["4", "Features", "FeatureId (INT)", "Code (UNIQUE), ModuleGroup", "Danh mục 18 phân hệ chức năng Web & ERP"],
            ["5", "RolePermissions", "(RoleId, FeatureId)", "FK Roles, FK Features; CanView, CanEdit (BIT)", "Ma trận RBAC 2 cấp động (Xem / Chỉnh sửa)"],
            ["6", "Employees", "EmployeeId (INT)", "UQ Email/Code; FK Showroom/Dept/Role; SHA256", "Tài khoản nhân sự, Admin & mục tiêu doanh số"],
            ["7", "Attendances", "AttendanceId (INT)", "FK EmployeeId; UQ(EmployeeId, WorkDate)", "Chấm công vào/ra ca & tổng giờ làm việc"],
            ["8", "SystemAuditLogs", "AuditId (INT)", "FK EmployeeId?, CustomerId?; ActionCode", "Lưu vết mọi thao tác quản trị, RBAC & AI Ops"],
        ],
        "Bảng 6: Đặc tả Dữ liệu Phân hệ 1 — Tổ chức, Nhân sự, RBAC & Kiểm toán (8 Bảng)", "tbl_06", [0.4, 1.3, 1.2, 1.8, 1.7]
    )

    add_styled_table(
        doc, ["STT", "Tên bảng", "Khóa chính (PK)", "Khóa ngoại (FK) & Ràng buộc chính", "Vai trò nghiệp vụ"],
        [
            ["9", "Brands", "BrandId (INT)", "Code (UNIQUE), Segment", "4 thương hiệu EV / Hybrid / Siêu xe xăng"],
            ["10", "VehicleCategories", "CategoryId (INT)", "Code (UNIQUE)", "Phân khúc SUV Điện, Sedan GT, PHEV, Coupe V8"],
            ["11", "VehicleModels", "ModelId (INT)", "FK Brand/Category; FuelType CHECK; BasePrice>0", "8 dòng xe Flagship kèm thông số EV/ICE & TCO"],
            ["12", "VehicleTrimsAndColors", "TrimOptionId (INT)", "FK ModelId CASCADE; OptionType CHECK", "28 tùy chọn Màu sơn Hex, Da Nappa & Gói Tech"],
            ["13", "VehicleInventory", "InventoryId (INT)", "UQ VinNumber(32); FK Model/Showroom; ArrivedDate", "16 xe vật lý theo VIN, giá vốn/bán, Pin SoH, FIFO"],
        ],
        "Bảng 7: Đặc tả Dữ liệu Phân hệ 2 — Danh mục Xe, Cấu hình & Kho VIN (5 Bảng)", "tbl_07", [0.4, 1.35, 1.15, 1.85, 1.65]
    )

    add_styled_table(
        doc, ["STT", "Tên bảng", "Khóa chính (PK)", "Khóa ngoại (FK) & Ràng buộc chính", "Vai trò nghiệp vụ"],
        [
            ["14", "AutomationRules", "RuleId (INT)", "UQ RuleCode; Category CHECK; SlaMinutes", "6 quy tắc tự động chấm điểm ưu tiên & phân công"],
            ["15", "PriorityWorkQueue", "WorkItemId (INT)", "UQ WorkCode; FK Showroom/AssignedEmployee; Score 0..100", "Hàng đợi SLA hợp nhất (P1_CRITICAL..P4_NURTURE)"],
            ["16", "AiManagementInsights", "InsightId (INT)", "UQ InsightCode; FK GeneratedByEmployeeId; ActionType", "Chỉ thị chiến lược AI Quản trị & thực thi 1 chạm"],
            ["17", "AiConversations", "ConversationId (INT)", "FK CustomerId?; Channel IN (Web,MobileApp,ExecutiveERP)", "Lịch sử hội thoại AI đồng bộ xuyên suốt 3 kênh"],
            ["18", "SystemSettings", "SettingKey (VARCHAR)", "SettingValue NVARCHAR(300)", "Tham số động: giá điện/xăng, thuế EV 0%, Gemini Key"],
        ],
        "Bảng 8: Đặc tả Dữ liệu Phân hệ 3 — Auto-Ưu tiên, AI Quản trị & Tham số (5 Bảng)", "tbl_08", [0.4, 1.35, 1.2, 1.8, 1.65]
    )

    add_styled_table(
        doc, ["STT", "Tên bảng", "Khóa chính (PK)", "Khóa ngoại (FK) & Ràng buộc chính", "Vai trò nghiệp vụ"],
        [
            ["19", "Customers", "CustomerId (INT)", "UQ CustomerCode, Email; VipTier CHECK", "Hồ sơ khách hàng, điểm thưởng & hạng thẻ VIP"],
            ["20", "SalesLeads", "LeadId (INT)", "FK Customer/Model/Sales; PriorityScore, SlaDueAt", "Phễu CRM tự động xếp hạng ưu tiên 0–100đ"],
            ["21", "TestDriveBookings", "BookingId (INT)", "UQ QrCodeToken; FK Customer/Model/Showroom", "Đặt lịch lái thử cấp thẻ QR đồng bộ Web & App"],
            ["22", "TradeInRequests", "TradeInId (INT)", "FK Customer/TargetModel; ConditionGrade CHECK", "Định giá thu cũ đổi mới AI & quy trình phê duyệt"],
            ["23", "Promotions", "PromotionId (INT)", "UQ Code; ApplicableFuelType CHECK", "Mã ưu đãi (EVGREEN50, HYBRIDVIP3, AUTOVERSE20)"],
            ["24", "VehicleOrders", "OrderId (INT)", "FK Customer/Inventory(VIN)/Sales/Promo; RowVersion", "Hợp đồng đặt cọc khóa VIN, trả góp & hoa hồng"],
        ],
        "Bảng 9: Đặc tả Dữ liệu Phân hệ 4 — Khách hàng, CRM, QR, Thu cũ & Hợp đồng (6 Bảng)", "tbl_09", [0.4, 1.3, 1.15, 1.85, 1.7]
    )

    add_styled_table(
        doc, ["STT", "Tên bảng", "Khóa chính (PK)", "Khóa ngoại (FK) & Ràng buộc chính", "Vai trò nghiệp vụ"],
        [
            ["25", "ChargingStations", "StationId (INT)", "UQ StationCode; FK ShowroomId; PowerKw", "Giám sát trạng thái trụ sạc siêu nhanh 180–350kW"],
            ["26", "PartsInventory", "PartId (INT)", "UQ PartCode; StockQuantity>=0; LowStockThreshold", "Kho phụ tùng xăng & linh kiện pin EV cảnh báo thiếu"],
            ["27", "ServiceAppointments", "ServiceId (INT)", "UQ ServiceCode; FK Customer/Showroom/Technician", "Lệnh bảo dưỡng xưởng 5S & kết quả đo Pin SoH (%)"],
            ["28", "ServiceOrderParts", "(ServiceId, PartId)", "FK ServiceAppointments CASCADE, FK PartsInventory", "Chi tiết vật tư xuất dùng cho từng lệnh sửa chữa"],
        ],
        "Bảng 10: Đặc tả Dữ liệu Phân hệ 5 — Xưởng 5S, Phụ tùng & Trạm Sạc 350kW (4 Bảng)", "tbl_10", [0.4, 1.35, 1.15, 1.85, 1.65]
    )

    add_h2(doc, "3.4. Views Thống kê, Stored Procedure & Khóa Lạc quan RowVersion", "ch3_4")
    add_body(doc, "Hệ thống xây dựng 2 Views (vw_SalesByFuelType, vw_EmployeePayrollCommission) và 1 Stored Procedure (sp_UpgradeCustomerVipTier) trong database/03_views_procedures.sql, đồng thời áp dụng cột RowVersion trên bảng VehicleOrders giúp Entity Framework Core 8 [4] tự động chặn xung đột nếu nhiều khách hàng từ Web và Mobile App đặt cọc cùng một số khung VIN tại cùng mili-giây.")

    # ================= CHƯƠNG 4: KIẾN TRÚC & CODE MAP =================
    doc.add_page_break()
    add_h1(doc, "CHƯƠNG 4. KIẾN TRÚC 3 TẦNG, PHÂN QUYỀN RBAC 2 CẤP & BẢN ĐỒ MÃ NGUỒN", "ch4")

    add_h2(doc, "4.1. Kiến trúc Đồng bộ 1 Nguồn Web Atelier – Mobile PWA – Online Server", "ch4_1")
    add_body(doc, "Cả Luxury Web Showroom (cổng 5173), Cổng Quản trị DMS/ERP và Mobile App PWA (cổng 5174) đều sử dụng reverse-proxy trỏ về duy nhất một Central Online API Server (ASP.NET Core 8 cổng 5290) kết nối SQL Server AutoVerseDB. Khi phát hành ra Internet qua Cloudflare Tunnel [12], toàn bộ HTTP REST API, ảnh xe studio và WebSocket SignalR [3] đi qua cùng một tên miền HTTPS công khai không phát sinh lỗi Mixed Content.")
    add_figure(doc, "fig_05_system_architecture_codemap.png",
               "Hình 5: Kiến trúc 3 Tầng Web Atelier – Mobile PWA – Online Server & Bản đồ File Code",
               "Đồng bộ 100% với docs/diagrams/02_System_Architecture_And_CodeMap.drawio",
               "fig_05", width_inches=6.35)

    add_h2(doc, "4.2. Bảo mật JWT/SHA256, Ma trận RBAC 18×6 (Xem/Sửa) & SystemAuditLogs", "ch4_2")
    add_body(doc, "Mật khẩu người dùng được băm bằng thuật toán SHA-256 kèm salt cố định (AutoVerse2026:). Sau đăng nhập, AuthService.cs cấp phát JWT Bearer Token (RFC 7519 [6]) có hiệu lực 24 giờ. Điểm nổi bật của v3.0 là hàm CheckStaffPermissionAsync trong AutonomousOpsService.cs truy vấn trực tiếp bảng RolePermissions trong SQL Server mỗi khi có yêu cầu ghi dữ liệu, đảm bảo việc thay đổi quyền Xem/Sửa của Admin có hiệu lực tức thời, đồng thời lưu vết vĩnh viễn mọi thao tác vào bảng SystemAuditLogs.")

    add_h2(doc, "4.3. Bảng Đối chiếu Chi tiết 23 Chức năng ↔ File Mã nguồn (Code Map)", "ch4_3")
    add_styled_table(
        doc,
        ["#", "Chức năng nghiệp vụ", "Backend (.NET 8 API)", "Web / Mobile Frontend", "Bảng SQL chính"],
        [
            ["1", "Showroom 8 Xe & Lọc/Sort Auto-Priority", "VehiclesController.cs", "ShowroomPage.tsx, mobile/App.tsx", "VehicleModels, Brands"],
            ["2", "Cấu hình Bespoke, Tỉnh/Thành & Báo giá A4", "VehiclesController.cs", "ShowroomPage.tsx (Quotation A4)", "VehicleTrimsAndColors, Inventory"],
            ["3", "So sánh 3 Xe & Lịch Trả góp Ngân hàng", "VehiclesController.cs", "CompareAndFinanceSection.tsx", "VehicleModels, SystemSettings"],
            ["4", "Phân tích TCO 5 Năm (EV vs Xe Xăng)", "VehiclesController.cs", "ShowroomPage.tsx (Recharts)", "VehicleModels, SystemSettings"],
            ["5", "Trợ lý AI Concierge (RAG + Gemini)", "AiAdvisorService.cs", "AiCopilotWidget.tsx, mobile/App.tsx", "AiConversations, SystemSettings"],
            ["6", "Đặt lịch Lái thử Riêng (Guest/VIP QR)", "SalesController.cs", "ShowroomPage.tsx (#concierge)", "TestDriveBookings, SalesLeads"],
            ["7", "Đặt cọc Khóa VIN & In Hợp đồng A4", "SalesController.cs", "ShowroomPage.tsx, EnterpriseErp", "VehicleOrders, VehicleInventory"],
            ["8", "Thu cũ Đổi mới Trade-In & Phê duyệt", "SalesController.cs", "CustomerGarageModal, EnterpriseErp", "TradeInRequests, Customers"],
            ["9", "Cơ chế Auto-Ưu tiên SLA & Auto-Dispatch", "AutonomousOpsService.cs", "EnterpriseErpPortal.tsx (auto_ops)", "AutomationRules, PriorityWorkQueue"],
            ["10", "AI Quản trị Điều hành & Thực thi 1 Chạm", "AiAdvisorService, AutoOps", "EnterpriseErpPortal.tsx (auto_ops)", "AiManagementInsights"],
            ["11", "Xưởng 5S, Pin SoH %, Phụ tùng & Sạc 350kW", "ServiceCenterController.cs", "EnterpriseErp, mobile/App.tsx", "ServiceAppointments, Parts, Chargers"],
            ["12", "BI Command, Xuất CSV & Lương Hoa hồng", "EnterpriseController.cs", "EnterpriseErpPortal.tsx (bi, hr)", "Views vw_Sales, vw_Payroll"],
            ["13", "Quản lý Tài khoản Nhân sự, RBAC 18×6 & Audit", "AuthController, Enterprise", "EnterpriseErp (staff, admin)", "Employees, RolePermissions, AuditLogs"],
            ["14", "Đồng bộ Realtime SignalR & Tunnel HTTPS", "AutoVerseHub.cs, Program.cs", "api.ts, start-public-tunnel.ps1", "Broadcast DataSynced toàn hệ thống"],
        ],
        "Bảng 11: Bảng Đối chiếu Chức năng Hệ thống ↔ File Mã nguồn (Tóm lược từ 23 chức năng Code Map)", "tbl_11", [0.35, 1.75, 1.35, 1.5, 1.45]
    )

    # ================= CHƯƠNG 5: GIAO DIỆN & KẾT QUẢ THỰC NGHIỆM (v3.0) =================
    doc.add_page_break()
    add_h1(doc, "CHƯƠNG 5. THIẾT KẾ GIAO DIỆN & KẾT QUẢ THỰC NGHIỆM (PHIÊN BẢN v3.0)", "ch5")

    add_h2(doc, "5.1. Giao diện Khách hàng — Showroom Hạng Sang AutoVerse Atelier", "ch5_1")
    add_body(doc, "Giao diện khách hàng được thiết kế theo ngôn ngữ thẩm mỹ Luxury Automotive Editorial (tông Obsidian Black kết hợp Brushed Champagne Gold, phông chữ Cormorant Garamond & Outfit), loại bỏ hoàn toàn các yếu tố mang tính trình diễn sơ khai để đạt chuẩn một nền tảng thương mại ô tô hạng sang thực thụ.")
    add_figure(doc, "v3_01_hero_atelier.png",
               "Hình 7: Giao diện Trang chủ Showroom Hạng Sang AutoVerse Bespoke Atelier (v3.0)",
               "Ảnh chụp trực tiếp từ hệ thống đang chạy (http://localhost:5173, độ phân giải 1440×900, 0 lỗi console)",
               "fig_07", width_inches=6.25)
    add_figure(doc, "v3_02_collection_autopriority.png",
               "Hình 8: Bộ sưu tập 8 Dòng xe Điện/Hybrid/Xăng kèm Bộ lọc & Sắp xếp Auto-Priority",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier v3.0",
               "fig_08", width_inches=6.25)
    add_figure(doc, "v3_03_configurator_quotation_a4.png",
               "Hình 9: Cấu hình Bespoke theo Tỉnh/Thành (Hà Nội) & Phiếu Báo Giá Lăn Bánh Chính Thức A4",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier v3.0",
               "fig_09", width_inches=6.25)
    add_figure(doc, "v3_04_tco_compare_finance.png",
               "Hình 10: Biểu đồ Phân tích Chi phí Sở hữu 5 Năm (TCO) Xe Điện EV vs Xe Xăng ICE",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier v3.0 (áp dụng 0% trước bạ EV theo NĐ 51/2025/NĐ-CP)",
               "fig_10", width_inches=6.25)
    add_figure(doc, "v3_05_concierge_ai.png",
               "Hình 11: Khu vực Đặt lịch Lái thử Riêng tư (Auto-Priority SLA) & Trợ lý AI Concierge",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier v3.0",
               "fig_11", width_inches=6.25)

    add_h2(doc, "5.2. Giao diện Nhân viên & Admin — Cổng Điều hành Autonomous DMS/ERP", "ch5_2")
    add_body(doc, "Cổng Điều hành Doanh nghiệp (AutoVerse Command) gồm 10 phân hệ chuyên sâu, hiển thị động theo quyền hạn của tài khoản đăng nhập. Khi nhân viên Sales truy cập Kho xe VIN, hệ thống tự động khóa chỉnh sửa với nhãn 'Chế độ Chỉ xem theo Phân quyền (Read-Only)' và ẩn hoàn toàn cột Giá vốn ('Ẩn theo Role').")
    add_figure(doc, "v3_06_erp_bi_command.png",
               "Hình 12: Cổng Điều hành Doanh nghiệp — Trung tâm Executive BI Command",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Command v3.0 (Tài khoản CEO/Super Admin)",
               "fig_12", width_inches=6.25)
    add_figure(doc, "v3_07_erp_autopriority_ai_ops.png",
               "Hình 13: Phân hệ Auto-Ưu tiên SLA, Chỉ thị AI Quản trị 1 Chạm & Executive AI Copilot",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Command v3.0",
               "fig_13", width_inches=6.25)
    add_figure(doc, "v3_08_erp_staff_accounts.png",
               "Hình 14: Phân hệ Quản lý Tài khoản Nhân sự, 6 Vai trò & Giám sát Tải SLA",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Command v3.0",
               "fig_14", width_inches=6.25)
    add_figure(doc, "v3_09_erp_rbac_audit.png",
               "Hình 15: Ma trận Phân quyền Động RBAC 2 Cấp (18×6: XEM + SỬA / CHỈ XEM) & Kiểm toán",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Command v3.0",
               "fig_15", width_inches=6.25)

    add_h2(doc, "5.3. Giao diện Ứng dụng Di động Đồng bộ Mobile App PWA", "ch5_3")
    add_figure(doc, "v3_10_mobile_pwa_sync.png",
               "Hình 16: Ứng dụng Di động AutoVerse Mobile PWA đồng bộ Realtime (SYNC)",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Mobile PWA (http://localhost:5174, 460×900)",
               "fig_16", width_inches=3.2)

    add_h2(doc, "5.4. Kết quả Kiểm thử Tích hợp, Bảo mật RBAC & Online HTTPS", "ch5_4")
    add_styled_table(
        doc,
        ["Mã", "Kịch bản kiểm thử thực tế", "Kết quả quan sát", "Đánh giá"],
        [
            ["T01", "Khởi tạo & nạp dữ liệu 28 bảng AutoVerseDB (SQL Server)", "28 bảng 3NF, 8 xe, 16 VIN, 6 Queue, 4 AI Insights, 0 lỗi", "ĐẠT"],
            ["T02", "Biên dịch Backend C# .NET 8 (dotnet build)", "0 Warnings, 0 Errors; Swagger & SignalR hoạt động ổn định", "ĐẠT"],
            ["T03", "Biên dịch Production Web Atelier & Mobile PWA (tsc + vite)", "0 lỗi TypeScript, build sạch trong < 2 giây", "ĐẠT"],
            ["T04", "Hiển thị Showroom v3.0 qua Cloudflare Online HTTPS", "HTTP 200, 12/12 ảnh tải đủ, 0 nút Demo, 0 lỗi console", "ĐẠT"],
            ["T05", "Cấu hình xe theo tỉnh/thành (Hà Nội) & In Báo giá A4", "Tính đúng 0% trước bạ EV + 20tr biển số, mở mẫu in A4 sạch", "ĐẠT"],
            ["T06", "Đặt lịch Concierge khách vãng lai (không đăng nhập trước)", "Cấp QR Pass, tự chấm điểm P1/P2 & gán cố vấn theo tải", "ĐẠT"],
            ["T07", "Chạy nút Auto-Ưu tiên & Cân bằng Tải Toàn hệ thống", "POST /api/enterprise/auto-ops/run HTTP 200, ghi Audit Log", "ĐẠT"],
            ["T08", "Thực thi 1 chạm Chỉ thị AI Quản trị (AUTO_RESTOCK_PARTS)", "Tự động cộng +15 vật tư thiếu & đóng cảnh báo hàng đợi", "ĐẠT"],
            ["T09", "Quản lý Tài khoản Nhân sự & Ma trận RBAC 18×6 (Xem/Sửa)", "48 quyền XEM+SỬA & 20 quyền CHỈ XEM lưu chuẩn SQL Server", "ĐẠT"],
            ["T10", "Kiểm thử cưỡng chế Read-Only khi đăng nhập Sales vào Kho VIN", "Hiển thị Read-Only, ẩn Giá vốn ('Ẩn theo Role'), khóa sửa", "ĐẠT"],
            ["T11", "Đồng bộ Realtime SignalR giữa Web (:5173) và Mobile (:5174)", "Đặt cọc / lái thử trên App cập nhật tức thời sang Web & ERP", "ĐẠT"],
            ["T12", "Kiểm định cấu trúc XML 4 file Draw.io & Word DOCX", "4/4 file Draw.io hợp lệ; 16 hình HD & 12 nguồn thật khớp 100%", "ĐẠT"],
        ],
        "Bảng 12: Kết quả Kiểm thử Tích hợp, Bảo mật RBAC & Online HTTPS (12 Kịch bản)", "tbl_12", [0.5, 2.5, 2.7, 0.7]
    )

    # ================= CHƯƠNG 6 =================
    doc.add_page_break()
    add_h1(doc, "CHƯƠNG 6. KẾT LUẬN & HƯỚNG PHÁT TRIỂN", "ch6")
    add_h2(doc, "6.1. Môi trường phát triển & Môi trường triển khai thực tế", "ch6_1")
    add_body(doc, "Môi trường phát triển: Windows 11, Visual Studio Code, .NET 8/11 SDK, Node.js v24, SQL Server 2025 Express (MSSQL$SQLEXPRESS), Python 3.14 (.venv), Git & GitHub CLI (gh). Môi trường triển khai Online: kịch bản tự động hóa start-online-ecosystem.ps1 kết hợp start-public-tunnel.ps1 (Cloudflare Tunnel IPv4 HTTP/2) đưa đồng thời cả Web Showroom và Mobile App PWA lên Internet HTTPS công khai.")

    add_h2(doc, "6.2. Kết quả đạt được, Hạn chế & Hướng phát triển", "ch6_2")
    add_body(doc, "Đồ án đã hoàn thành vượt mục tiêu ban đầu: xây dựng trọn vẹn hệ sinh thái thương mại & quản trị ô tô đa nhiên liệu quy mô 28 bảng 3NF, giao diện hạng sang chuẩn thương mại thực tế, cơ chế Auto-Ưu tiên SLA & AI Quản trị thực thi 1 chạm, phân quyền RBAC 2 cấp minh bạch, đồng bộ thời gian thực Web – Mobile App – ERP, đầy đủ bộ 4 sơ đồ Draw.io và mã nguồn quản lý phiên bản trên GitHub.", "Kết quả đạt được: ", bullet=True)
    add_body(doc, "Cổng thanh toán đặt cọc hiện dừng ở mức mô phỏng quy trình nghiệp vụ tài chính nội bộ; đường hầm Cloudflare Quick Tunnel phù hợp trình diễn đồ án nhưng cần tên miền cố định (Named Tunnel / Cloud VM) khi vận hành sản xuất 24/7.", "Hạn chế: ", bullet=True)
    add_body(doc, "Tích hợp cổng thanh toán VNPay/Stripe thực tế, kết nối giao thức OCPP 2.0.1 điều khiển phần cứng trụ sạc EV thực, và mở rộng ứng dụng React Native/Flutter cho kết nối Bluetooth mở khóa xe kỹ thuật số (Digital Key).", "Hướng phát triển: ", bullet=True)

    # ================= TÀI LIỆU THAM KHẢO =================
    doc.add_page_break()
    add_h1(doc, "TÀI LIỆU THAM KHẢO", "sec_refs")
    for code, citation, url in REFERENCES:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(5)
        p.paragraph_format.line_spacing = 1.25
        rc = p.add_run(f"{code} {citation} Truy cập tại: ")
        rc.font.name = "Times New Roman"
        rc.font.size = Pt(11)
        add_external_link(p, url, url, size=10.5)

    out_docx = DOCS_DIR / "BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx"
    doc.save(str(out_docx))
    print(f"SAVED_DOCX: {out_docx} ({out_docx.stat().st_size} bytes)")


# ==============================================================================
# PART 5: BUILD SYNCHRONIZED MARKDOWN REPORT (WITH ANCHOR TOC & 16 IMAGES)
# ==============================================================================
def build_markdown_report():
    md = """# BÁO CÁO ĐỒ ÁN MÔN HỌC: PHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN
## Đề tài: Hệ sinh thái Showroom Ô tô Xe Điện (EV) – Hybrid – Xe Xăng Hạng Sang, Tích hợp AI Quản trị, Cơ chế Auto-Ưu tiên SLA, Mobile App PWA & Hệ thống DMS/ERP (AutoVerse Atelier v3.0 — 28 Bảng 3NF)

> **Mã nguồn GitHub:** https://github.com/locnv24th-spec/autoverse-enterprise  
> **File Báo cáo Word chuẩn nộp (có mục lục nhảy trang, lời cảm ơn, nhận xét GV):** `docs/BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx`  
> **Sơ đồ ERD 28 bảng Draw.io gốc:** `docs/diagrams/01_ERD_Full_Web_Management_28_Tables.drawio`

---

## MỤC LỤC (Bấm để nhảy thẳng đến từng phần)
- [Lời nói đầu & Giới thiệu](#gioi-thieu)
- [Chương 1. Phát biểu bài toán & Khảo sát hiện trạng](#chuong-1)
- [Chương 2. Phân tích thiết kế thành phần xử lý (Use Case, DFD, Auto-Priority & Sequence)](#chuong-2)
- [Chương 3. Phân tích thiết kế thành phần dữ liệu (ERD Toàn bộ 28 Bảng 3NF & Data Dictionary)](#chuong-3)
- [Chương 4. Kiến trúc 3 tầng, Phân quyền RBAC 2 cấp (18×6) & Bản đồ Mã nguồn (Code Map)](#chuong-4)
- [Chương 5. Thiết kế giao diện & Kết quả triển khai thực nghiệm (v3.0)](#chuong-5)
- [Chương 6. Kết luận & Hướng phát triển](#chuong-6)
- [Tài liệu tham khảo (12 nguồn thật)](#tai-lieu-tham-khao)

---

<a id="gioi-thieu"></a>
## Lời nói đầu & Giới thiệu
Hệ sinh thái **AutoVerse Atelier & Autonomous DMS (v3.0)** giải quyết bài toán chuyển đổi số toàn diện cho doanh nghiệp kinh doanh song song **Xe Thuần Điện (EV)**, **Hybrid (PHEV)** và **Xe Xăng Hiệu năng cao (ICE)** trong bối cảnh doanh số EV toàn cầu vượt mốc 17 triệu xe (IEA 2025) và Việt Nam gia hạn ưu đãi **0% lệ phí trước bạ EV đến 28/02/2027** theo Nghị định 51/2025/NĐ-CP. Toàn bộ **Web Showroom Hạng Sang**, **Cổng Điều hành DMS/ERP 10 Tab** và **Mobile App PWA** đồng bộ thời gian thực trên **1 nguồn SQL Server 28 bảng chuẩn 3NF**.

---

<a id="chuong-1"></a>
## Chương 1. Phát biểu bài toán & Khảo sát hiện trạng
- **Quy mô nghiệp vụ:** 3 Showroom Flagship 5S (TP.HCM, Hà Nội, Thủ Đức), 5 phòng ban, 6 chức danh phân quyền rõ ràng (`ADMIN`, `DIRECTOR`, `SALES`, `SERVICE_ENG`, `FINANCE_HR`, `MARKETING`), 8 dòng xe Flagship và 16 số khung VIN thực tế.

![Hình 1: Sơ đồ Phân cấp Chức năng BFD & Cơ cấu Phòng ban](images/fig_01_org_and_bfd.png)
*Hình 1: Sơ đồ Phân cấp Chức năng (BFD) & Cơ cấu Phòng ban AutoVerse Enterprise.*

---

<a id="chuong-2"></a>
## Chương 2. Phân tích thiết kế thành phần xử lý (Use Case, DFD, Auto-Priority & Sequence)

![Hình 2: Biểu đồ Use Case Tổng quát & DFD Level 0](images/fig_02_usecase_and_dfd.png)
*Hình 2: Biểu đồ Use Case Tổng quát & Luồng Dữ liệu Mức Đỉnh (DFD Level 0).*

### Cơ chế Auto-Ưu tiên Tự động (0–100đ) & AI Quản trị Điều hành
Công thức chấm điểm đa yếu tố trong `AutonomousOpsService.cs`:
`PriorityScore = clamp(35 + W_VIP + W_Deal + W_Intent + W_Channel + W_Wait, 25, 99)` → Tự động phân tầng **`P1_CRITICAL` (SLA 15 phút)**, **`P2_HIGH` (45 phút)**, **`P3_STANDARD` (120 phút)**, cân bằng tải **Auto-Dispatch** và kích hoạt thực thi 1 chạm 4 chỉ thị AI Quản trị (`AUTO_DISPATCH_VIP`, `AUTO_RESTOCK_PARTS`, `PROMOTE_AGING_VIN`, `REBALANCE_WORKLOAD`).

![Hình 4: Cơ chế Logic Auto-Ưu tiên, AI Quản trị & Phân quyền RBAC 2 cấp](images/fig_04_autopriority_ai_rbac_flow.png)
*Hình 4: Cơ chế Logic Auto-Ưu tiên (0–100đ), SLA, AI Quản trị & Phân quyền RBAC 2 Cấp.*

![Hình 6: Biểu đồ Trình tự Đặt cọc Khóa VIN & Đồng bộ Realtime](images/fig_06_sequence_vin_sync.png)
*Hình 6: Biểu đồ Trình tự (UML Sequence) Đặt cọc Khóa VIN & Đồng bộ Realtime Web – App – ERP.*

---

<a id="chuong-3"></a>
## Chương 3. Phân tích thiết kế thành phần dữ liệu (ERD Toàn bộ 28 Bảng 3NF & Data Dictionary)
Toàn bộ **28 bảng chuẩn hóa 3NF** (khớp 100% với `database/01_schema.sql` và `docs/diagrams/01_ERD_Full_Web_Management_28_Tables.drawio`) được thể hiện chi tiết cấu trúc khóa chính `PK`, khóa ngoại `FK`, khóa duy nhất `UQ` và quan hệ `(1 — N)` tại Hình 3:

![Hình 3: Sơ đồ Cấu trúc ERD Toàn bộ 28 Bảng Quản lý Hệ thống AutoVerseDB (3NF)](images/fig_03_full_erd_28_tables_structure.png)
*Hình 3: Sơ đồ Cấu trúc ERD Toàn bộ 28 Bảng Quản lý Hệ thống AutoVerseDB (3NF).*

- **Phân hệ 1 (8 bảng):** `Showrooms`, `Departments`, `Roles`, `Features`, `RolePermissions`, `Employees`, `Attendances`, `SystemAuditLogs`
- **Phân hệ 2 (5 bảng):** `Brands`, `VehicleCategories`, `VehicleModels`, `VehicleTrimsAndColors`, `VehicleInventory`
- **Phân hệ 3 (5 bảng):** `AutomationRules`, `PriorityWorkQueue`, `AiManagementInsights`, `AiConversations`, `SystemSettings`
- **Phân hệ 4 (6 bảng):** `Customers`, `SalesLeads`, `TestDriveBookings`, `TradeInRequests`, `Promotions`, `VehicleOrders` (`RowVersion`)
- **Phân hệ 5 (4 bảng + Views/SP):** `ChargingStations`, `PartsInventory`, `ServiceAppointments`, `ServiceOrderParts` + `vw_SalesByFuelType`, `vw_EmployeePayrollCommission`, `sp_UpgradeCustomerVipTier`.

---

<a id="chuong-4"></a>
## Chương 4. Kiến trúc 3 tầng, Phân quyền RBAC 2 cấp (18×6) & Bản đồ Mã nguồn (Code Map)

![Hình 5: Kiến trúc 3 Tầng & Bản đồ Mã nguồn](images/fig_05_system_architecture_codemap.png)
*Hình 5: Kiến trúc 3 Tầng Web Atelier – Mobile PWA – Online Server & Note File Mã nguồn.*

Xem bảng đối chiếu chi tiết 23 chức năng ↔ file mã nguồn tại `docs/CODE_MAP_CHUC_NANG_VA_FILE.md`.

---

<a id="chuong-5"></a>
## Chương 5. Thiết kế giao diện & Kết quả triển khai thực nghiệm (v3.0)

![Hình 7: Trang chủ Showroom AutoVerse Bespoke Atelier](images/v3_01_hero_atelier.png)
*Hình 7: Trang chủ Showroom Hạng Sang AutoVerse Bespoke Atelier (v3.0 — loại bỏ 100% nhãn Demo).*

![Hình 8: Bộ sưu tập 8 Dòng xe & Auto-Priority](images/v3_02_collection_autopriority.png)
*Hình 8: Bộ sưu tập 8 Dòng xe Điện/Hybrid/Xăng kèm Bộ lọc & Đề xuất Ưu tiên Tự động.*

![Hình 9: Cấu hình Bespoke & Phiếu Báo Giá A4](images/v3_03_configurator_quotation_a4.png)
*Hình 9: Tính lăn bánh theo Tỉnh/Thành (Hà Nội) & Phiếu Báo Giá Lăn Bánh Chính Thức A4.*

![Hình 10: Phân tích TCO 5 Năm](images/v3_04_tco_compare_finance.png)
*Hình 10: Biểu đồ Phân tích Chi phí Sở hữu 5 Năm (TCO) Xe Điện vs Xe Xăng.*

![Hình 11: Concierge Riêng tư & AI Concierge](images/v3_05_concierge_ai.png)
*Hình 11: Đặt lịch Lái thử Riêng tư (Auto-Priority SLA) & Trợ lý AI Concierge.*

![Hình 12: Cổng Điều hành Executive BI](images/v3_06_erp_bi_command.png)
*Hình 12: Cổng Điều hành Doanh nghiệp — Trung tâm Executive BI Command.*

![Hình 13: Auto-Ưu tiên SLA & AI Quản trị](images/v3_07_erp_autopriority_ai_ops.png)
*Hình 13: Phân hệ Auto-Ưu tiên SLA, Chỉ thị AI Quản trị 1 Chạm & Executive AI Copilot.*

![Hình 14: Quản lý Tài khoản Nhân sự & 6 Vai trò](images/v3_08_erp_staff_accounts.png)
*Hình 14: Quản lý Tài khoản Nhân sự, 6 Vai trò & Giám sát Tải SLA.*

![Hình 15: Ma trận RBAC 2 Cấp 18×6 & Audit Logs](images/v3_09_erp_rbac_audit.png)
*Hình 15: Ma trận Phân quyền Động RBAC 2 Cấp (`XEM + SỬA` / `CHỈ XEM`) & Kiểm toán.*

![Hình 16: Mobile App PWA Đồng bộ SYNC](images/v3_10_mobile_pwa_sync.png)
*Hình 16: Ứng dụng Di động AutoVerse Mobile PWA đồng bộ thời gian thực.*

---

<a id="chuong-6"></a>
## Chương 6. Kết luận & Hướng phát triển
Hệ thống đã vượt qua toàn bộ **12/12 kịch bản kiểm thử tích hợp, phân quyền RBAC Read-Only và triển khai Online HTTPS với 0 lỗi console và 0 lỗi HTTP**.

---

<a id="tai-lieu-tham-khao"></a>
## Tài liệu tham khảo (12 nguồn chính thống)
""" + "\n".join([f"- **{c}** {t} — [{u}]({u})" for c, t, u in REFERENCES]) + "\n"

    out_md = DOCS_DIR / "BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.md"
    out_md.write_text(md, encoding="utf-8")
    print(f"SAVED_MD: {out_md} ({out_md.stat().st_size} bytes)")


if __name__ == "__main__":
    generate_all_diagrams()
    build_word_report()
    build_markdown_report()
    print("ALL_V3_REPORTS_GENERATED_SUCCESSFULLY")
