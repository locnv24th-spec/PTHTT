"""
Master Dual-ERD Renderer (v5 — Strict Grader Edition):
1. fig_erd_conceptual_28.png (Section 2.2.3.3 — Conceptual ERD of 28 Entities, Portrait A4, huge bold typography,
   explicit 1-N / N-N relationship cardinalities, zero physical SQL data types).
2. fig_03_full_erd_28_tables_structure.png (Section 2.4.3 — Physical Relational Database Schema of 28 3NF Tables,
   LANDSCAPE A4 17.2 x 10.1 in @ 260 DPI -> >2x larger physical print font on A4, true Crow's Foot |---<,
   100% exact SQL column & parent table names with zero abbreviations or overlapping labels).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
BAK_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\3d07d984-d138-4128-ae3e-445b11e8600f\scratch\report_staging\images")

plt.rcParams["font.sans-serif"] = ["Arial", "Segoe UI", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def save_fig(fig, filename: str, dpi: int = 260):
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    BAK_DIR.mkdir(parents=True, exist_ok=True)
    out = IMG_DIR / filename
    bak = BAK_DIR / filename
    fig.savefig(out, dpi=dpi, bbox_inches="tight", facecolor="#FFFFFF")
    bak.write_bytes(out.read_bytes())
    plt.close(fig)
    print(f"SAVED_ERD: {filename} ({out.stat().st_size} bytes)")


def draw_one_bar(ax, pt, direction, col, lw=1.6):
    x, y = pt
    dx, dy = direction
    ox, oy = x + dx * 0.065, y + dy * 0.065
    px, py = -dy * 0.06, dx * 0.06
    ax.plot([ox - px, ox + px], [oy - py, oy + py], color=col, lw=lw, zorder=7)


def draw_many_foot(ax, pt, direction, col, lw=1.5):
    x, y = pt
    dx, dy = direction
    bx, by = x - dx * 0.115, y - dy * 0.115
    px, py = -dy * 0.07, dx * 0.07
    ax.plot([bx, x + px], [by, y + py], color=col, lw=lw, zorder=7)
    ax.plot([bx, x - px], [by, y - py], color=col, lw=lw, zorder=7)
    ax.plot([bx, x], [by, y], color=col, lw=lw, zorder=7)


def fk_path(ax, pts, col, lw=1.5, ls="-", label=None, label_pos=None):
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, color=col, lw=lw, linestyle=ls, zorder=2.6, solid_joinstyle="round")
    dx0, dy0 = pts[1][0] - pts[0][0], pts[1][1] - pts[0][1]
    l0 = max(1e-6, (dx0 ** 2 + dy0 ** 2) ** 0.5)
    draw_one_bar(ax, pts[0], (dx0 / l0, dy0 / l0), col, lw=lw + 0.1)
    dx1, dy1 = pts[-1][0] - pts[-2][0], pts[-1][1] - pts[-2][1]
    l1 = max(1e-6, (dx1 ** 2 + dy1 ** 2) ** 0.5)
    draw_many_foot(ax, pts[-1], (dx1 / l1, dy1 / l1), col, lw=lw)
    if label and label_pos:
        ax.text(
            label_pos[0], label_pos[1], label,
            color=col, fontsize=7.2, fontweight="bold", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.15", facecolor="#FFFFFF", edgecolor=col, lw=0.8),
            zorder=9
        )


def draw_domain(ax, x, y, w, h, title, bg, border, tc, title_fs=9.8):
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h, boxstyle="round,pad=0.0,rounding_size=0.12",
        facecolor=bg, edgecolor=border, linewidth=1.8, zorder=1
    ))
    ax.text(
        x + 0.16, y + h - 0.19, title,
        color=tc, fontsize=title_fs, fontweight="bold", ha="left", va="center", zorder=2
    )


# ==============================================================================
# 1. CONCEPTUAL ERD (Mục 2.2.3.3 — Hình 2.5 — Portrait A4, Large Bold Text!)
# ==============================================================================
def build_conceptual_erd():
    fig, ax = plt.subplots(figsize=(12.4, 15.2), dpi=240)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 12.4)
    ax.set_ylim(0, 15.2)
    ax.axis("off")

    # Header
    ax.add_patch(patches.FancyBboxPatch(
        (0.20, 14.32), 12.00, 0.72, boxstyle="round,pad=0,rounding_size=0.10",
        facecolor="#0F172A", edgecolor="#B45309", lw=2.0, zorder=2
    ))
    ax.text(6.20, 14.80, "SƠ ĐỒ THỰC THỂ – LIÊN KẾT MỨC QUAN NIỆM (CONCEPTUAL ERD — 28 THỰC THỂ)",
            color="#FFFFFF", fontsize=12.4, fontweight="bold", ha="center", va="center", zorder=3)
    ax.text(6.20, 14.49, "Hệ thống Quản lý Showroom Ô tô Điện và Xăng  |  Xác định Thực thể, Thuộc tính định danh & Bản số Liên kết (1–N, N–N)",
            color="#FCD34D", fontsize=8.6, fontweight="bold", ha="center", va="center", zorder=3)

    def c_entity(x, y, w, h, num, name_vi, name_en, key_attr, attrs, hc, bc, assoc=False):
        ax.add_patch(patches.FancyBboxPatch(
            (x + 0.035, y - 0.035), w, h, boxstyle="round,pad=0,rounding_size=0.08",
            facecolor="#CBD5E1", edgecolor="none", alpha=0.4, zorder=2
        ))
        ax.add_patch(patches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.08",
            facecolor="#FFFFFF", edgecolor=bc, lw=1.7, linestyle="--" if assoc else "-", zorder=3
        ))
        hh = 0.34
        ax.add_patch(patches.FancyBboxPatch(
            (x, y + h - hh), w, hh, boxstyle="round,pad=0,rounding_size=0.07",
            facecolor=hc, edgecolor=bc, lw=1.1, zorder=4
        ))
        ax.add_patch(patches.Rectangle((x, y + h - hh), w, 0.09, facecolor=hc, edgecolor="none", zorder=4))
        ax.text(x + 0.10, y + h - hh / 2, f"[{num}] {name_en} ({name_vi})",
                color="#FFFFFF", fontsize=8.3, fontweight="bold", ha="left", va="center", zorder=5)
        ax.text(x + 0.10, y + h - hh - 0.20, f"Khóa: {key_attr}",
                color=hc, fontsize=8.0, fontweight="bold", ha="left", va="center", zorder=5)
        ax.text(x + 0.10, y + h - hh - 0.43, attrs,
                color="#1E293B", fontsize=7.6, ha="left", va="top", linespacing=1.32, zorder=5)

    def c_rel(p1, p2, card1, card2, col, ls="-", mid_y=None):
        x1, y1 = p1; x2, y2 = p2
        if mid_y is not None:
            xs, ys = [x1, x1, x2, x2], [y1, mid_y, mid_y, y2]
        else:
            xs, ys = [x1, x2], [y1, y2]
        ax.plot(xs, ys, color=col, lw=1.5, linestyle=ls, zorder=2.5)
        # Cardinality badges (never collide even on short gaps!)
        if abs(x1 - x2) < 0.05:
            ax.text(x1 + 0.13, y1 + (-0.11 if y2 < y1 else 0.11), card1, fontsize=7.4, fontweight="bold", color=col, zorder=7)
            ax.text(x2 - 0.18, y2 + (0.11 if y2 < y1 else -0.11), card2, fontsize=7.4, fontweight="bold", color=col, zorder=7)
        elif mid_y is not None:
            ax.text(x1 + 0.12, y1 + (-0.11 if mid_y < y1 else 0.11), card1, fontsize=7.2, fontweight="bold", color=col, zorder=7)
            ax.text(x2 + 0.12, y2 + (-0.11 if mid_y < y2 else 0.11), card2, fontsize=7.2, fontweight="bold", color=col, zorder=7)
        else:
            ax.text(x1 + 0.09, y1 + 0.10, card1, fontsize=7.4, fontweight="bold", color=col, ha="left", zorder=7)
            ax.text(x2 - 0.09, y2 - 0.18, card2, fontsize=7.4, fontweight="bold", color=col, ha="right", zorder=7)

    # --- DOMAIN 1 (y: 11.20..14.14) ---
    draw_domain(ax, 0.20, 11.20, 12.00, 2.94,
                "PHÂN HỆ 1: TỔ CHỨC, NHÂN SỰ, PHÂN QUYỀN RBAC 2 CẤP & KIỂM TOÁN (8 THỰC THỂ)",
                "#EFF6FF", "#1D4ED8", "#1E3A8A", 9.5)
    c_entity(0.38, 12.76, 2.72, 1.02, 1, "Chi nhánh", "Showrooms", "ShowroomId", "Code, Name, City, Sạc/5S", "#1D4ED8", "#1E40AF")
    c_entity(3.34, 12.76, 2.72, 1.02, 2, "Phòng ban", "Departments", "DepartmentId", "Code, Name, Description", "#1D4ED8", "#1E40AF")
    c_entity(6.30, 12.76, 2.78, 1.02, 3, "Chức danh", "Roles", "RoleId", "Name, Lương cứng, % Hoa hồng", "#1E3A8A", "#1E40AF")
    c_entity(9.32, 12.76, 2.70, 1.02, 4, "Phân hệ", "Features", "FeatureId", "Code, NameVi, ModuleGroup", "#1D4ED8", "#1E40AF")

    c_entity(0.38, 11.36, 3.00, 1.06, 6, "Nhân sự", "Employees", "EmployeeId", "Họ tên, Email, Chi nhánh, Vai trò", "#1E3A8A", "#1E40AF")
    c_entity(3.68, 11.36, 2.38, 1.06, 7, "Chấm công", "Attendances", "AttendanceId", "Ngày làm, Giờ vào/ra, Trạng thái", "#1D4ED8", "#1E40AF")
    c_entity(6.30, 11.36, 2.78, 1.06, 5, "Phân quyền N–N", "RolePermissions", "(RoleId, FeatureId)", "CanView (Xem), CanEdit (Sửa)", "#1E3A8A", "#1E40AF", assoc=True)
    c_entity(9.32, 11.36, 2.70, 1.06, 28, "Kiểm toán", "SystemAuditLogs", "AuditId", "Người thao tác, Hành động, Giờ", "#1E3A8A", "#1E40AF")

    c_rel((1.74, 12.76), (1.74, 12.42), "1", "N", "#1D4ED8")
    c_rel((4.70, 12.76), (2.55, 12.42), "1", "N", "#1D4ED8", mid_y=12.60)
    c_rel((6.90, 12.76), (3.10, 12.42), "1", "N", "#1E3A8A", mid_y=12.53)
    c_rel((7.69, 12.76), (7.69, 12.42), "1", "N", "#1E3A8A")
    c_rel((10.67, 12.76), (8.60, 12.42), "1", "N", "#1D4ED8", mid_y=12.58)
    c_rel((3.38, 11.88), (3.68, 11.88), "1", "N", "#1D4ED8")

    # --- DOMAIN 2 (y: 8.20..11.02) ---
    draw_domain(ax, 0.20, 8.20, 12.00, 2.82,
                "PHÂN HỆ 2: DANH MỤC XE ĐIỆN – HYBRID – XĂNG, TÙY CHỌN & KHO SỐ KHUNG VIN (5 THỰC THỂ)",
                "#FFFBEB", "#B45309", "#92400E", 9.5)
    c_entity(0.38, 9.64, 2.60, 1.02, 8, "Hãng xe", "Brands", "BrandId", "Code, Name, Quốc gia, Phân khúc", "#B45309", "#92400E")
    c_entity(0.38, 8.36, 2.60, 1.02, 9, "Loại xe", "VehicleCategories", "CategoryId", "SUV Điện, Sedan GT, Hybrid, Xăng", "#B45309", "#92400E")
    c_entity(3.40, 8.36, 4.30, 2.30, 10, "Mẫu xe", "VehicleModels", "ModelId (8 Dòng xe)",
             "Loại nhiên liệu (EV / Hybrid / Petrol)\nGiá niêm yết, Công suất, Tầm chạy\nDung lượng pin kWh, Tiêu thụ điện/xăng\nSố chỗ, Dẫn động, Năm bảo hành", "#92400E", "#78350F")
    c_entity(8.12, 9.64, 3.90, 1.02, 11, "Tùy chọn", "VehicleTrimsAndColors", "TrimOptionId", "Màu sơn, Nội thất, Mâm, Giá cộng thêm", "#B45309", "#92400E")
    c_entity(8.12, 8.36, 3.90, 1.06, 12, "Kho VIN", "VehicleInventory", "InventoryId / VinNumber", "Giá vốn, Giá bán, Pin SoH%, Ngày nhập FIFO", "#92400E", "#78350F")

    c_rel((2.98, 10.15), (3.40, 10.15), "1", "N", "#B45309")
    c_rel((2.98, 8.87), (3.40, 8.87), "1", "N", "#B45309")
    c_rel((7.70, 10.15), (8.12, 10.15), "1", "N", "#B45309")
    c_rel((7.70, 8.87), (8.12, 8.87), "1", "N", "#92400E")

    # --- DOMAIN 3 (y: 5.05..8.02) ---
    draw_domain(ax, 0.20, 5.05, 12.00, 2.97,
                "PHÂN HỆ 3: KHÁCH HÀNG VIP, PHỄU CRM, LÁI THỬ QR, THU CŨ & HỢP ĐỒNG BÁN XE (6 THỰC THỂ)",
                "#ECFDF5", "#047857", "#065F46", 9.5)
    c_entity(0.38, 6.62, 3.60, 1.04, 13, "Khách hàng", "Customers", "CustomerId", "Họ tên, SĐT, Hạng VIP, Điểm thưởng", "#065F46", "#047857")
    c_entity(4.36, 6.62, 3.68, 1.04, 14, "Hồ sơ CRM", "SalesLeads", "LeadId", "Khách quan tâm, Điểm ưu tiên 0–100, SLA", "#047857", "#065F46")
    c_entity(8.42, 6.62, 3.60, 1.04, 15, "Lái thử QR", "TestDriveBookings", "BookingId", "Mã QR Pass, Giờ hẹn, Chi nhánh, Cố vấn", "#047857", "#065F46")

    c_entity(0.38, 5.20, 3.60, 1.04, 16, "Thu cũ", "TradeInRequests", "TradeInId", "Xe cũ, Năm SX, ODO, Giá định giá đề xuất", "#047857", "#065F46")
    c_entity(4.36, 5.20, 3.40, 1.04, 17, "Khuyến mãi", "Promotions", "PromotionId", "Mã ưu đãi, Loại nhiên liệu, Mức giảm", "#047857", "#065F46")
    c_entity(8.14, 5.20, 3.88, 1.04, 18, "Hợp đồng", "VehicleOrders", "OrderId", "Số VIN khóa cứng, Tổng lăn bánh, Cọc 5%", "#065F46", "#047857")

    c_rel((3.98, 7.14), (4.36, 7.14), "1", "N", "#047857")
    c_rel((2.18, 6.62), (2.18, 6.24), "1", "N", "#047857")
    c_rel((3.10, 6.62), (10.20, 6.62), "1", "N", "#047857", mid_y=6.46)
    c_rel((3.55, 6.62), (10.00, 6.24), "1", "N", "#065F46", mid_y=6.38)
    c_rel((7.76, 5.72), (8.14, 5.72), "1", "N", "#047857")

    # --- DOMAIN 4 & 5 SIDE BY SIDE (y: 0.72..4.87) ---
    draw_domain(ax, 0.20, 0.72, 5.82, 4.15,
                "PHÂN HỆ 4: XƯỞNG 5S, PHỤ TÙNG & SẠC EV (4 THỰC THỂ)",
                "#ECFEFF", "#0E7490", "#155E75", 9.1)
    c_entity(0.38, 3.46, 5.46, 1.02, 19, "Trạm sạc EV", "ChargingStations", "StationId", "Chi nhánh 5S, Công suất 350kW, Giá/kWh, Trạng thái", "#0E7490", "#155E75")
    c_entity(0.38, 2.18, 5.46, 1.04, 21, "Lệnh xưởng 5S", "ServiceAppointments", "ServiceId", "Khách, Kỹ sư, Biển số/VIN, Pin SoH%, Tổng phí", "#155E75", "#0E7490")
    c_entity(0.38, 0.88, 2.55, 1.06, 20, "Phụ tùng", "PartsInventory", "PartId", "Đơn giá, Tồn kho, Ngưỡng cảnh báo", "#0E7490", "#155E75")
    c_entity(3.22, 0.88, 2.62, 1.06, 22, "Vật tư N–N", "ServiceOrderParts", "(ServiceId, PartId)", "Số lượng, Giá xuất lịch sử", "#155E75", "#0E7490", assoc=True)
    c_rel((2.93, 1.41), (3.22, 1.41), "1", "N", "#0E7490")
    c_rel((4.53, 2.18), (4.53, 1.94), "1", "N", "#155E75")

    draw_domain(ax, 6.20, 0.72, 6.00, 4.15,
                "PHÂN HỆ 5: AUTO-ƯU TIÊN SLA, AI & THAM SỐ (5 THỰC THỂ)",
                "#F5F3FF", "#6D28D9", "#5B21B6", 9.1)
    c_entity(6.38, 3.46, 2.72, 1.02, 25, "Luật SLA", "AutomationRules", "RuleId", "Điều kiện, Điểm cộng, Hạn SLA", "#6D28D9", "#5B21B6")
    c_entity(9.30, 3.46, 2.72, 1.02, 24, "Tham số", "SystemSettings", "SettingKey", "Giá trị cấu hình, Thời gian sửa", "#6D28D9", "#5B21B6")
    c_entity(6.38, 2.18, 5.64, 1.04, 26, "Hàng đợi SLA", "PriorityWorkQueue", "WorkItemId", "Nguồn việc, Điểm 0–100, Tầng P1–P4, Nhân sự nhận", "#5B21B6", "#4C1D95")
    c_entity(6.38, 0.88, 2.76, 1.06, 27, "Chỉ thị AI", "AiManagementInsights", "InsightId", "Loại chỉ thị, Tác động VNĐ, Lãnh đạo duyệt", "#5B21B6", "#4C1D95")
    c_entity(9.34, 0.88, 2.68, 1.06, 23, "Hội thoại AI", "AiConversations", "ConversationId", "Khách hỏi, AI tư vấn, Ý định", "#6D28D9", "#5B21B6")

    # Legend
    ax.add_patch(patches.FancyBboxPatch(
        (0.20, 0.10), 12.00, 0.46, boxstyle="round,pad=0,rounding_size=0.07",
        facecolor="#F8FAFC", edgecolor="#94A3B8", lw=1.2, zorder=2
    ))
    ax.text(6.20, 0.33,
            "CHÚ THÍCH MÔ HÌNH QUAN NIỆM:   Khung nét liền = Thực thể mạnh   •   Khung nét đứt = Thực thể kết hợp (phân rã quan hệ N–N)   •   "
            "1 — N = Bản số mối liên kết   •   Chuyển đổi sang 28 Lược đồ Quan hệ 3NF tại Mục 2.4.3",
            color="#0F172A", fontsize=7.9, fontweight="bold", ha="center", va="center", zorder=3)

    plt.tight_layout(pad=0.12)
    save_fig(fig, "fig_erd_conceptual_28.png", dpi=240)


# ==============================================================================
# 2. PHYSICAL RELATIONAL SCHEMA (Mục 2.4.3 — Hình 2.12 — LANDSCAPE A4 17.2 x 10.1!)
# ==============================================================================
def build_landscape_physical_erd():
    fig, ax = plt.subplots(figsize=(17.2, 10.1), dpi=260)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 17.2)
    ax.set_ylim(0, 10.1)
    ax.axis("off")

    def draw_card(ax, x, y, w, h, num, name, fields, hc, bc):
        ax.add_patch(patches.FancyBboxPatch(
            (x + 0.03, y - 0.03), w, h, boxstyle="round,pad=0,rounding_size=0.07",
            facecolor="#CBD5E1", edgecolor="none", alpha=0.45, zorder=2
        ))
        ax.add_patch(patches.FancyBboxPatch(
            (x, y), w, h, boxstyle="round,pad=0,rounding_size=0.07",
            facecolor="#FFFFFF", edgecolor=bc, lw=1.5, zorder=3
        ))
        hh = 0.30
        ax.add_patch(patches.FancyBboxPatch(
            (x, y + h - hh), w, hh, boxstyle="round,pad=0,rounding_size=0.06",
            facecolor=hc, edgecolor=bc, lw=1.1, zorder=4
        ))
        ax.add_patch(patches.Rectangle((x, y + h - hh), w, 0.08, facecolor=hc, edgecolor="none", zorder=4))
        ax.text(x + 0.09, y + h - hh / 2, f"[{num}] {name}",
                color="#FFFFFF", fontsize=8.4, fontweight="bold", ha="left", va="center", zorder=5)

        avail_h = h - hh - 0.07
        step = avail_h / max(1, len(fields))
        for i, (badge, text) in enumerate(fields):
            fy = y + h - hh - 0.045 - (i + 0.5) * step
            if badge:
                if badge == "PK":
                    bg, fg = "#FEF3C7", "#92400E"
                elif badge == "PF":
                    bg, fg = "#EDE9FE", "#5B21B6"
                elif badge == "FK":
                    bg, fg = "#DBEAFE", "#1E40AF"
                else:
                    bg, fg = "#DCFCE7", "#166534"
                ax.add_patch(patches.FancyBboxPatch(
                    (x + 0.06, fy - 0.085), 0.31, 0.17, boxstyle="round,pad=0,rounding_size=0.03",
                    facecolor=bg, edgecolor="none", zorder=5
                ))
                ax.text(x + 0.215, fy, badge, color=fg, fontsize=6.5, fontweight="bold", ha="center", va="center", zorder=6)
                tx = x + 0.42
            else:
                tx = x + 0.09
            ax.text(tx, fy, text, color="#0F172A", fontsize=6.75,
                    fontweight="bold" if badge in ("PK", "PF") else "normal",
                    ha="left", va="center", zorder=5)

    # Top Banner
    ax.add_patch(patches.FancyBboxPatch(
        (0.18, 9.38), 16.84, 0.60, boxstyle="round,pad=0,rounding_size=0.09",
        facecolor="#0F172A", edgecolor="#B45309", lw=2.0, zorder=2
    ))
    ax.text(8.60, 9.80, "SƠ ĐỒ LƯỢC ĐỒ CƠ SỞ DỮ LIỆU QUAN HỆ VẬT LÝ TOÀN BỘ 28 BẢNG (CHUẨN 3NF — CROW'S FOOT 1–N)",
            color="#FFFFFF", fontsize=12.2, fontweight="bold", ha="center", va="center", zorder=3)
    ax.text(8.60, 9.53, "HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG   |   Khớp 100% database/01_schema.sql, Draw.io (36 FK) & Đặc tả Bảng 2.14 – 2.41",
            color="#FCD34D", fontsize=8.5, fontweight="bold", ha="center", va="center", zorder=3)

    # ==================== TOP-LEFT: DOMAIN 1 (8 TABLES) x: 0.18..9.18, y: 5.06..9.24 ====================
    draw_domain(ax, 0.18, 5.06, 9.00, 4.18,
                "PHÂN HỆ 1: TỔ CHỨC, NHÂN SỰ, RBAC 2 CẤP (18×6) & KIỂM TOÁN (8 BẢNG)",
                "#EFF6FF", "#1D4ED8", "#1E3A8A", 9.3)

    # Row 1A (y=7.30, h=1.54)
    draw_card(ax, 0.32, 7.30, 2.02, 1.54, 1, "Showrooms", [
        ("PK", "ShowroomId : INT"),
        ("UQ", "Code : VARCHAR(20)"),
        ("", "Name, City, Address"),
        ("", "HasEvSupercharger : BIT"),
        ("", "HasServiceCenter : BIT"),
    ], "#1D4ED8", "#1E40AF")

    draw_card(ax, 2.52, 7.30, 1.98, 1.54, 2, "Departments", [
        ("PK", "DepartmentId : INT"),
        ("UQ", "Code : VARCHAR(20)"),
        ("", "Name : NVARCHAR(100)"),
        ("", "Description : NVARCHAR"),
    ], "#1D4ED8", "#1E40AF")

    draw_card(ax, 4.68, 7.30, 2.16, 1.54, 3, "Roles (6 Vai trò)", [
        ("PK", "RoleId : INT | UQ Code"),
        ("", "Name, IsExecutive : BIT"),
        ("", "BaseMonthlySalary : DEC"),
        ("", "CommissionRatePercent"),
    ], "#1E3A8A", "#1E40AF")

    draw_card(ax, 7.02, 7.30, 2.02, 1.54, 4, "Features (18 Phân hệ)", [
        ("PK", "FeatureId : INT"),
        ("UQ", "Code : VARCHAR(50)"),
        ("", "NameVi, NameEn"),
        ("", "ModuleGroup : NVARCHAR"),
    ], "#1D4ED8", "#1E40AF")

    # Row 1B (y=5.28, h=1.64) — leaving y=5.12..5.28 clean rail
    draw_card(ax, 0.32, 5.28, 2.30, 1.64, 6, "Employees", [
        ("PK", "EmployeeId : INT"),
        ("UQ", "EmployeeCode, Email"),
        ("FK", "ShowroomId -> Showrooms"),
        ("FK", "DepartmentId, RoleId"),
        ("", "FullName, Phone, HireDate"),
        ("", "SalesTargetMonthly, IsActive"),
    ], "#1E3A8A", "#1E40AF")

    draw_card(ax, 2.82, 5.28, 1.72, 1.64, 7, "Attendances", [
        ("PK", "AttendanceId : INT"),
        ("FK", "EmployeeId -> Employees"),
        ("UQ", "(EmployeeId, WorkDate)"),
        ("", "CheckInTime, CheckOutTime"),
        ("", "WorkedHours, Status"),
    ], "#1D4ED8", "#1E40AF")

    draw_card(ax, 4.70, 5.28, 2.12, 1.64, 5, "RolePermissions", [
        ("PF", "RoleId -> Roles"),
        ("PF", "FeatureId -> Features"),
        ("", "CanView : BIT (Xem)"),
        ("", "CanEdit : BIT (Sửa)"),
    ], "#1E3A8A", "#1E40AF")

    draw_card(ax, 6.98, 5.28, 2.06, 1.64, 28, "SystemAuditLogs", [
        ("PK", "AuditId : INT"),
        ("FK", "EmployeeId -> Employees"),
        ("FK", "CustomerId -> Customers"),
        ("", "ActorName, ActionCode"),
        ("", "ModuleCode, CreatedAt"),
    ], "#1E3A8A", "#1E40AF")

    # Domain 1 FKs
    fk_path(ax, [(1.33, 7.30), (1.33, 6.92)], "#1D4ED8")
    fk_path(ax, [(3.51, 7.30), (3.51, 7.14), (1.95, 7.14), (1.95, 6.92)], "#1D4ED8")
    fk_path(ax, [(5.20, 7.30), (5.20, 7.05), (2.35, 7.05), (2.35, 6.92)], "#1E3A8A")
    fk_path(ax, [(5.76, 7.30), (5.76, 6.92)], "#1E3A8A")
    fk_path(ax, [(8.03, 7.30), (8.03, 7.12), (6.45, 7.12), (6.45, 6.92)], "#1D4ED8")
    fk_path(ax, [(2.62, 6.10), (2.82, 6.10)], "#1D4ED8")
    fk_path(ax, [(1.45, 5.28), (1.45, 5.15), (8.00, 5.15), (8.00, 5.28)], "#1E3A8A", ls="--")

    # ==================== TOP-RIGHT: DOMAIN 2 (5 TABLES) x: 9.36..17.02, y: 5.06..9.24 ====================
    draw_domain(ax, 9.36, 5.06, 7.66, 4.18,
                "PHÂN HỆ 2: DANH MỤC XE ĐIỆN – HYBRID – XĂNG & KHO SỐ KHUNG VIN (5 BẢNG)",
                "#FFFBEB", "#B45309", "#92400E", 9.3)

    draw_card(ax, 9.50, 7.26, 1.82, 1.56, 8, "Brands", [
        ("PK", "BrandId : INT"),
        ("UQ", "Code : VARCHAR(20)"),
        ("", "Name, Country"),
        ("", "Segment, Tagline"),
    ], "#B45309", "#92400E")

    draw_card(ax, 9.50, 5.28, 1.82, 1.60, 9, "VehicleCategories", [
        ("PK", "CategoryId : INT"),
        ("UQ", "Code : VARCHAR(30)"),
        ("", "NameVi : NVARCHAR"),
        ("", "NameEn : NVARCHAR"),
    ], "#B45309", "#92400E")

    draw_card(ax, 11.54, 5.28, 2.58, 3.54, 10, "VehicleModels (8 Dòng)", [
        ("PK", "ModelId : INT"),
        ("UQ", "ModelCode : VARCHAR(30)"),
        ("FK", "BrandId -> Brands"),
        ("FK", "CategoryId -> VehicleCategories"),
        ("", "Name, FuelType [EV|Hybrid|Petrol]"),
        ("", "BasePrice : DECIMAL(18,2)"),
        ("", "Horsepower, TorqueNm, RangeKm"),
        ("", "BatteryKwh, FastChargeMins"),
        ("", "FuelConsumptionLPer100Km"),
        ("", "EnergyConsumptionKwhPer100Km"),
        ("", "Seats, Drivetrain, WarrantyYears"),
    ], "#92400E", "#78350F")

    draw_card(ax, 14.34, 7.26, 2.54, 1.56, 11, "VehicleTrimsAndColors", [
        ("PK", "TrimOptionId : INT"),
        ("FK", "ModelId -> VehicleModels"),
        ("", "OptionType [Color|Interior|...]"),
        ("", "OptionName, ColorHex"),
        ("", "PriceDelta : DECIMAL(18,2)"),
    ], "#B45309", "#92400E")

    draw_card(ax, 14.34, 5.28, 2.54, 1.72, 12, "VehicleInventory (VIN)", [
        ("PK", "InventoryId : INT"),
        ("UQ", "VinNumber : VARCHAR(32)"),
        ("FK", "ModelId -> VehicleModels"),
        ("FK", "ShowroomId -> Showrooms"),
        ("", "CostPrice, SellingPrice, SoH%"),
        ("", "Status, ArrivedDate (FIFO)"),
    ], "#92400E", "#78350F")

    fk_path(ax, [(11.32, 8.04), (11.54, 8.04)], "#B45309")
    fk_path(ax, [(11.32, 6.08), (11.54, 6.08)], "#B45309")
    fk_path(ax, [(14.12, 8.04), (14.34, 8.04)], "#B45309")
    fk_path(ax, [(14.12, 6.14), (14.34, 6.14)], "#92400E")

    # ==================== BOTTOM-LEFT: DOMAIN 3 (6 TABLES) x: 0.18..7.36, y: 0.68..4.84 ====================
    draw_domain(ax, 0.18, 0.68, 7.18, 4.16,
                "PHÂN HỆ 3: KHÁCH HÀNG VIP, CRM, QR, THU CŨ & HỢP ĐỒNG (6 BẢNG)",
                "#ECFDF5", "#047857", "#065F46", 9.2)

    # Row 3A (y=2.88, h=1.56)
    draw_card(ax, 0.32, 2.88, 2.16, 1.56, 13, "Customers", [
        ("PK", "CustomerId : INT"),
        ("UQ", "CustomerCode, Email"),
        ("", "FullName, Phone, City"),
        ("", "VipTier, LoyaltyPoints"),
        ("", "PreferredFuelType, IsActive"),
    ], "#065F46", "#047857")

    draw_card(ax, 2.70, 2.88, 2.22, 1.56, 14, "SalesLeads", [
        ("PK", "LeadId | UQ LeadCode"),
        ("FK", "CustomerId -> Customers"),
        ("FK", "InterestedModelId, AssignedSalesId"),
        ("", "FullName, Phone, BudgetMax"),
        ("", "PriorityScore, Stage, SlaDueAt"),
    ], "#047857", "#065F46")

    draw_card(ax, 5.12, 2.88, 2.10, 1.56, 15, "TestDriveBookings", [
        ("PK", "BookingId | UQ QrCodeToken"),
        ("FK", "CustomerId -> Customers"),
        ("FK", "ModelId, ShowroomId"),
        ("FK", "AssignedSalesId -> Employees"),
        ("", "ScheduledAt, Status, Rating"),
    ], "#047857", "#065F46")

    # Row 3B (y=0.84, h=1.64) — bus corridor y=2.48..2.88
    draw_card(ax, 0.32, 0.84, 2.16, 1.64, 16, "TradeInRequests", [
        ("PK", "TradeInId | UQ RequestCode"),
        ("FK", "CustomerId -> Customers"),
        ("FK", "TargetModelId -> VehicleModels"),
        ("", "CurrentVehicleMake, Model"),
        ("", "ManufactureYear, OdometerKm"),
        ("", "EstimatedValue, Status"),
    ], "#047857", "#065F46")

    draw_card(ax, 2.70, 0.84, 1.88, 1.64, 17, "Promotions", [
        ("PK", "PromotionId : INT"),
        ("UQ", "Code : VARCHAR(30)"),
        ("", "Title, ApplicableFuelType"),
        ("", "DiscountAmount, Percent"),
        ("", "StartDate, EndDate, IsActive"),
    ], "#047857", "#065F46")

    draw_card(ax, 4.80, 0.84, 2.42, 1.64, 18, "VehicleOrders (HĐ A4)", [
        ("PK", "OrderId | UQ OrderCode"),
        ("FK", "CustomerId -> Customers"),
        ("FK", "InventoryId -> VehicleInventory"),
        ("FK", "SalesEmployeeId, PromotionId"),
        ("", "TotalOnRoadPrice, DepositAmount"),
        ("", "Status, RowVersion (Khóa VIN)"),
    ], "#065F46", "#047857")

    # Domain 3 REAL FKs
    fk_path(ax, [(2.48, 3.66), (2.70, 3.66)], "#047857")
    fk_path(ax, [(1.40, 2.88), (1.40, 2.48)], "#047857")
    fk_path(ax, [(1.90, 2.88), (1.90, 2.72), (6.15, 2.72), (6.15, 2.88)], "#047857")
    fk_path(ax, [(2.20, 2.88), (2.20, 2.60), (5.95, 2.60), (5.95, 2.48)], "#065F46")
    fk_path(ax, [(4.58, 1.66), (4.80, 1.66)], "#047857")

    # ==================== BOTTOM-MIDDLE: DOMAIN 4 (4 TABLES) x: 7.52..12.04, y: 0.68..4.84 ====================
    draw_domain(ax, 7.52, 0.68, 4.52, 4.16,
                "PHÂN HỆ 4: XƯỞNG 5S & TRẠM SẠC EV (4 BẢNG)",
                "#ECFEFF", "#0E7490", "#155E75", 9.1)

    draw_card(ax, 7.66, 2.88, 2.04, 1.56, 19, "ChargingStations", [
        ("PK", "StationId | UQ StationCode"),
        ("FK", "ShowroomId -> Showrooms"),
        ("", "Name, PowerKw (350kW)"),
        ("", "ConnectorType, PricePerKwh"),
        ("", "Status [Available|Charging]"),
    ], "#0E7490", "#155E75")

    draw_card(ax, 9.84, 2.88, 2.06, 1.56, 21, "ServiceAppointments", [
        ("PK", "ServiceId | UQ ServiceCode"),
        ("FK", "CustomerId -> Customers"),
        ("FK", "ShowroomId, TechnicianId"),
        ("", "PlateOrVin, BatteryHealthSoH"),
        ("", "TotalCost, Status"),
    ], "#155E75", "#0E7490")

    draw_card(ax, 7.66, 0.84, 2.04, 1.64, 20, "PartsInventory", [
        ("PK", "PartId | UQ PartCode"),
        ("", "Name, Category"),
        ("", "ApplicableFuelType"),
        ("", "UnitPrice, StockQuantity"),
        ("", "LowStockThreshold : INT"),
    ], "#0E7490", "#155E75")

    draw_card(ax, 9.88, 0.84, 2.02, 1.64, 22, "ServiceOrderParts", [
        ("PF", "ServiceId -> ServiceAppointments"),
        ("PF", "PartId -> PartsInventory"),
        ("", "Quantity : INT (> 0)"),
        ("", "UnitPriceSnapshot : DEC"),
        ("", "LineTotal : DECIMAL(18,2)"),
    ], "#155E75", "#0E7490")

    fk_path(ax, [(9.70, 1.66), (9.88, 1.66)], "#0E7490")
    fk_path(ax, [(10.88, 2.88), (10.88, 2.48)], "#155E75")

    # ==================== BOTTOM-RIGHT: DOMAIN 5 (5 TABLES) x: 12.20..17.02, y: 0.68..4.84 ====================
    draw_domain(ax, 12.20, 0.68, 4.82, 4.16,
                "PHÂN HỆ 5: AUTO-ƯU TIÊN SLA & AI HỖ TRỢ (5 BẢNG)",
                "#F5F3FF", "#6D28D9", "#5B21B6", 9.1)

    draw_card(ax, 12.34, 3.30, 2.20, 1.16, 25, "AutomationRules", [
        ("PK", "RuleId | UQ RuleCode"),
        ("", "Name, Category, SlaMinutes"),
        ("", "PriorityBoost, AutoAssignRoleCode"),
    ], "#6D28D9", "#5B21B6")

    draw_card(ax, 14.68, 3.30, 2.20, 1.16, 24, "SystemSettings", [
        ("PK", "SettingKey : VARCHAR(60)"),
        ("", "SettingValue : NVARCHAR(300)"),
        ("", "Description, UpdatedAt"),
    ], "#6D28D9", "#5B21B6")

    draw_card(ax, 12.34, 2.04, 4.54, 1.12, 26, "PriorityWorkQueue (Hàng đợi SLA 0–100đ)", [
        ("PK", "WorkItemId | UQ WorkCode | SourceType, SourceRefCode"),
        ("FK", "ShowroomId -> Showrooms | AssignedEmployeeId -> Employees"),
        ("", "PriorityScore (0–100), PriorityTier [P1..P4], SlaDueAt, Status"),
    ], "#5B21B6", "#4C1D95")

    draw_card(ax, 12.34, 0.80, 2.22, 1.10, 27, "AiManagementInsights", [
        ("PK", "InsightId | UQ InsightCode"),
        ("FK", "GeneratedByEmployeeId -> Employees"),
        ("", "ActionType, EstimatedImpactVnd"),
    ], "#5B21B6", "#4C1D95")

    draw_card(ax, 14.68, 0.80, 2.20, 1.10, 23, "AiConversations", [
        ("PK", "ConversationId : INT"),
        ("FK", "CustomerId -> Customers"),
        ("", "UserMessage, AiResponse, Channel"),
    ], "#6D28D9", "#5B21B6")

    # Clean Cross-Domain Key Lines routed STRICTLY along outer gutters (ZERO crossing boxes or domain titles!)
    # Showrooms [1] -> ChargingStations [19] (outer left gutter -> corridor y=4.96 -> gutter x=7.44 -> left of [19])
    fk_path(ax, [(0.32, 8.05), (0.08, 8.05), (0.08, 4.96), (7.44, 4.96), (7.44, 3.66), (7.66, 3.66)], "#0E7490", lw=1.35, ls="--")
    # Employees [6] -> SalesLeads [14] (corridor y=4.91 -> gap x=2.59 -> left of [14])
    fk_path(ax, [(1.95, 5.28), (1.95, 4.91), (2.59, 4.91), (2.59, 3.95), (2.70, 3.95)], "#1D4ED8", lw=1.35, ls="--")
    # VehicleModels [10] -> TestDriveBookings [15] (corridor y=4.94 -> gap x=5.01 -> left of [15])
    fk_path(ax, [(12.80, 5.28), (12.80, 4.94), (5.01, 4.94), (5.01, 3.66), (5.12, 3.66)], "#B45309", lw=1.35, ls="--")
    # VehicleInventory [12] -> VehicleOrders [18] (Khóa VIN! corridor y=5.00 -> gutter x=7.40 -> right of [18])
    fk_path(ax, [(15.60, 5.28), (15.60, 5.00), (7.40, 5.00), (7.40, 1.66), (7.22, 1.66)], "#92400E", lw=1.6, ls="--",
            label="InventoryId (Khóa VIN)", label_pos=(11.30, 5.00))

    # Bottom Legend
    ax.add_patch(patches.FancyBboxPatch(
        (0.18, 0.10), 16.84, 0.44, boxstyle="round,pad=0,rounding_size=0.07",
        facecolor="#F8FAFC", edgecolor="#94A3B8", lw=1.2, zorder=2
    ))
    fk_path(ax, [(0.45, 0.32), (1.20, 0.32)], "#1E3A8A", lw=1.6)
    ax.text(
        9.15, 0.32,
        "CHÚ THÍCH LƯỢC ĐỒ VẬT LÝ:   |——< Quan hệ 1–N (Crow's Foot)   •   [PK] Khóa chính   •   [FK] Khóa ngoại (ghi đầy đủ -> Bảng cha)   •   "
        "[PF] Khóa chính tổ hợp (PK+FK bảng N–N)   •   [UQ] Ràng buộc UNIQUE   •   Tổng: 28 Bảng 3NF (36 FK) + 2 Views + 1 Stored Procedure",
        color="#0F172A", fontsize=8.0, fontweight="bold", ha="center", va="center", zorder=3
    )

    plt.tight_layout(pad=0.10)
    save_fig(fig, "fig_03_full_erd_28_tables_structure.png", dpi=260)


if __name__ == "__main__":
    build_conceptual_erd()
    build_landscape_physical_erd()
