"""
Generate 8 crisp, publication-grade Chapter 2 diagrams matching the full completeness
of ThS. Ngo Van Linh's model report (tailored 100% to Showroom Ô tô Điện và Xăng — 28 tables):
  1. fig_2_1_biz_process_overview.png (2.1.3: Quy trình nghiệp vụ tổng quát 6 bước)
  2. fig_dfd_l1_p1.png                (2.2.2.3: DFD Mức 1 — Tiến trình 1.0 Danh mục & Kho VIN)
  3. fig_dfd_l1_p4.png                (2.2.2.3: DFD Mức 1 — Tiến trình 4.0 Xưởng 5S & Trạm sạc)
  4. fig_dfd_l1_p5.png                (2.2.2.3: DFD Mức 1 — Tiến trình 5.0 Nhân sự, Lương & RBAC)
  5. fig_act_testdrive_sla.png        (2.3.2: Activity 2 — Đặt lịch Lái thử QR & Auto-Priority)
  6. fig_act_workshop_5s.png          (2.3.2: Activity 3 — Tiếp nhận Xưởng 5S, Pin SoH & Phụ tùng)
  7. fig_seq_testdrive_qr.png         (2.3.3: Sequence 2 — Đặt lịch Lái thử QR & Auto-Dispatch)
  8. fig_seq_workshop_parts.png       (2.3.3: Sequence 3 — Xưởng 5S, Xuất phụ tùng & Cảnh báo kho)
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Ellipse, Polygon, FancyArrowPatch

OUT_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
OUT_DIR.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Sans"

NAVY = "#1E3A8A"
BLUE = "#2563EB"
SKY_BG = "#EFF6FF"
TEAL = "#0F766E"
TEAL_BG = "#F0FDFA"
AMBER = "#B45309"
AMBER_BG = "#FFFBEB"
PURPLE = "#6D28D9"
PURPLE_BG = "#F5F3FF"
ROSE = "#BE123C"
ROSE_BG = "#FFF1F2"
SLATE = "#334155"
INK = "#0F172A"
MUTED = "#475569"
BORDER = "#CBD5E1"
WHITE = "#FFFFFF"


def new_canvas(w=11.4, h=5.3, title="", subtitle=""):
    fig, ax = plt.subplots(figsize=(w, h), dpi=240)
    fig.patch.set_facecolor(WHITE)
    ax.set_facecolor(WHITE)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    ax.add_patch(FancyBboxPatch((0.6, 1.0), 98.8, 98.0, boxstyle="round,pad=0.3,rounding_size=1.4",
                                facecolor="#F8FAFC", edgecolor=BORDER, lw=1.2, zorder=0))
    ax.add_patch(FancyBboxPatch((0.6, 86.8), 98.8, 12.2, boxstyle="round,pad=0.3,rounding_size=1.4",
                                facecolor=NAVY, edgecolor=NAVY, lw=1.0, zorder=1))
    ax.text(50, 94.4 if subtitle else 92.9, title, ha="center", va="center",
            fontsize=11.4, fontweight="bold", color=WHITE, zorder=2)
    if subtitle:
        ax.text(50, 89.4, subtitle, ha="center", va="center",
                fontsize=8.4, color="#DBEAFE", zorder=2)
    return fig, ax


def rbox(ax, x, y, w, h, text, fc=WHITE, ec=NAVY, tc=INK, fs=8.4, bold=False, lw=1.5, z=3):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.2",
                                facecolor=fc, edgecolor=ec, lw=lw, zorder=z))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, fontweight="bold" if bold else "normal", color=tc, linespacing=1.22, zorder=z + 1)


def arrow(ax, x1, y1, x2, y2, color=SLATE, lw=1.4, ls="-", style="-|>", z=4):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=12,
                                 color=color, lw=lw, linestyle=ls, zorder=z))


def pill(ax, x, y, text, fc=WHITE, ec=BLUE, tc=INK, fs=7.4, z=6):
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.22", facecolor=fc, edgecolor=ec, lw=0.85), zorder=z)


def gs_entity(ax, x, y, w, h, text, ec=AMBER, fc=AMBER_BG):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=1.6, zorder=3))
    ax.add_patch(Rectangle((x + 0.5, y + 0.6), w - 1.0, h - 1.2, facecolor="none", edgecolor=ec, lw=0.6, zorder=3))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=8.1, fontweight="bold", color=INK, linespacing=1.2, zorder=4)


def gs_proc(ax, x, y, w, h, pid, name, ec=BLUE, fc=SKY_BG):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.5",
                                facecolor=fc, edgecolor=ec, lw=1.6, zorder=3))
    ax.plot([x, x + w], [y + h - 4.6, y + h - 4.6], color=ec, lw=1.1, zorder=4)
    ax.text(x + w / 2, y + h - 2.3, pid, ha="center", va="center", fontsize=8.0, fontweight="bold", color=ec, zorder=5)
    ax.text(x + w / 2, y + (h - 4.6) / 2, name, ha="center", va="center", fontsize=8.1, fontweight="bold", color=INK, linespacing=1.18, zorder=5)


def gs_store(ax, x, y, w, h, sid, name, ec=TEAL, fc=TEAL_BG):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor="none", zorder=2))
    ax.plot([x, x + w], [y + h, y + h], color=ec, lw=1.6, zorder=3)
    ax.plot([x, x + w], [y, y], color=ec, lw=1.6, zorder=3)
    ax.plot([x, x], [y, y + h], color=ec, lw=1.6, zorder=3)
    ax.plot([x + 5.2, x + 5.2], [y, y + h], color=ec, lw=1.2, zorder=3)
    ax.text(x + 2.6, y + h / 2, sid, ha="center", va="center", fontsize=7.8, fontweight="bold", color=ec, zorder=4)
    ax.text(x + 5.2 + (w - 5.2) / 2, y + h / 2, name, ha="center", va="center", fontsize=7.9, fontweight="bold", color=INK, linespacing=1.15, zorder=4)


# ==============================================================================
# 1. HÌNH 2.1 — QUY TRÌNH NGHIỆP VỤ TỔNG QUÁT CỦA SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG
# ==============================================================================
def build_biz_process():
    fig, ax = new_canvas(11.4, 4.7,
                         "SƠ ĐỒ QUY TRÌNH NGHIỆP VỤ TỔNG QUÁT CỦA SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG",
                         "Chuỗi 6 bước khép kín từ Trưng bày – Lái thử QR – Khóa VIN – Hợp đồng A4 – Xưởng 5S/Sạc EV – BI & RBAC")

    steps = [
        ("1", "Khách hàng", "Trưng bày 8 xe\nEV/Hybrid/Xăng,\nCấu hình & TCO", BLUE, SKY_BG),
        ("2", "Khách / Sales", "Đặt lịch lái thử\nQR Pass & Chấm\nAuto-Priority SLA", PURPLE, PURPLE_BG),
        ("3", "Sales / Khách", "Đặt cọc khóa VIN\n(FIFO, RowVersion)\n& Thu cũ Trade-In", TEAL, TEAL_BG),
        ("4", "Sales / Kế toán", "Lập Hợp đồng A4,\nTrả góp Ngân hàng\n& Bàn giao xe", AMBER, AMBER_BG),
        ("5", "Kỹ sư Xưởng 5S", "Bảo dưỡng 5S,\nĐo Pin SoH % &\nTrạm sạc 350kW", ROSE, ROSE_BG),
        ("6", "BGĐ / Tài chính", "Tính Hoa hồng,\nExecutive BI &\nChỉ thị AI Quản trị", NAVY, SKY_BG),
    ]
    bw, bh = 13.6, 26.5
    gap = 2.5
    x0 = 2.8
    for i, (num, actor, desc, ec, fc) in enumerate(steps):
        x = x0 + i * (bw + gap)
        # Actor pill on top
        rbox(ax, x + 0.8, 72.5, bw - 1.6, 8.2, actor, fc=WHITE, ec=ec, tc=ec, fs=7.5, bold=True, lw=1.2)
        arrow(ax, x + bw / 2, 72.3, x + bw / 2, 66.2, ec, lw=1.2)
        # Step box
        rbox(ax, x, 39.5, bw, bh, desc, fc=fc, ec=ec, tc=INK, fs=7.6, bold=True, lw=1.6)
        # Number circle badge
        ax.add_patch(Ellipse((x + 1.5, 39.5), 3.0, 6.2, facecolor=ec, edgecolor=WHITE, lw=1.2, zorder=5))
        ax.text(x + 1.5, 39.5, num, ha="center", va="center", fontsize=8.0, fontweight="bold", color=WHITE, zorder=6)
        if i < len(steps) - 1:
            arrow(ax, x + bw + 0.2, 52.8, x + bw + gap - 0.2, 52.8, SLATE, lw=1.6)

    # Dashed connector down to Enterprise Governance & DB platform bar
    ax.plot([50.0, 50.0], [38.0, 29.0], color=NAVY, lw=1.5, ls="--", zorder=2)
    arrow(ax, 50.0, 31.0, 50.0, 27.2, NAVY, lw=1.5, ls="--")
    rbox(ax, 2.8, 10.5, 94.4, 16.0,
         "NỀN TẢNG QUẢN TRỊ TẬP TRUNG — CƠ SỞ DỮ LIỆU 28 BẢNG CHUẨN 3NF (AUTOVERSEDB)\n"
         "Quản trị 3 chi nhánh 5S • 6 Chức danh nhân sự • Ma trận RBAC 2 cấp (18×6 Xem/Sửa) • Nhật ký Kiểm toán SystemAuditLogs",
         fc="#EEF2FF", ec=NAVY, tc=NAVY, fs=7.6, bold=True, lw=1.6)
    ax.text(50, 4.6,
            "Mọi dữ liệu phát sinh từ Bước 1 đến Bước 6 đều đồng bộ tập trung trên 28 bảng CSDL chuẩn 3NF làm nguồn thống nhất cho Báo cáo BI và AI.",
            ha="center", va="center", fontsize=8.0, style="italic", color=MUTED)
    fig.savefig(OUT_DIR / "fig_2_1_biz_process_overview.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 2. DFD MỨC 1 — TIẾN TRÌNH 1.0 (QUẢN LÝ DANH MỤC XE, BESPOKE & KHO SỐ KHUNG VIN)
# ==============================================================================
def build_dfd_l1_p1():
    fig, ax = new_canvas(11.4, 5.2,
                         "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC 1 — PHÂN RÃ TIẾN TRÌNH 1.0 (DANH MỤC XE & KHO VIN)",
                         "Phân rã chi tiết 3 tiến trình con (1.1 – 1.3) bảo toàn cân bằng luồng dữ liệu với DFD Mức 0")

    # External entities (Left)
    gs_entity(ax, 2.5, 62.0, 15.5, 16.0, "Ban Giám đốc /\nQuản trị viên", AMBER, AMBER_BG)
    gs_entity(ax, 2.5, 36.0, 15.5, 16.0, "Khách hàng\n(Vãng lai / VIP)", BLUE, SKY_BG)
    gs_entity(ax, 2.5, 11.0, 15.5, 16.0, "Chuyên viên\nSales (Chỉ xem)", TEAL, TEAL_BG)

    # Sub-processes (Center)
    gs_proc(ax, 35.5, 61.5, 22.5, 17.0, "1.1", "Quản lý Hãng, Phân khúc\n& 8 Dòng xe EV/Hybrid/Xăng", BLUE, SKY_BG)
    gs_proc(ax, 35.5, 36.0, 22.5, 17.0, "1.2", "Cấu hình Bespoke,\nTính Lăn bánh & TCO 5 năm", PURPLE, PURPLE_BG)
    gs_proc(ax, 35.5, 10.5, 22.5, 17.0, "1.3", "Quản lý Kho số khung VIN\n(FIFO, Pin SoH %, Ẩn Giá vốn)", TEAL, TEAL_BG)

    # Data Stores (Right)
    gs_store(ax, 74.5, 64.5, 23.0, 11.0, "D2a", "Brands / Categories\n& VehicleModels", BLUE, SKY_BG)
    gs_store(ax, 74.5, 39.0, 23.0, 11.0, "D2b", "VehicleTrimsAndColors\n& SystemSettings", PURPLE, PURPLE_BG)
    gs_store(ax, 74.5, 13.5, 23.0, 11.0, "D2c", "VehicleInventory\n(16 Số khung VIN)", TEAL, TEAL_BG)

    # Flows Left <-> Center
    arrow(ax, 18.2, 72.5, 35.2, 72.5, AMBER)
    pill(ax, 26.7, 76.2, "Cập nhật mẫu xe", WHITE, AMBER, fs=7.2)
    arrow(ax, 18.2, 65.5, 35.2, 22.5, AMBER, lw=1.2)
    pill(ax, 27.2, 29.0, "Nhập VIN & Giá vốn", WHITE, AMBER, fs=7.0)

    arrow(ax, 18.2, 46.5, 35.2, 46.5, BLUE)
    pill(ax, 26.7, 49.8, "Yêu cầu lọc / TCO", WHITE, BLUE, fs=7.1)
    arrow(ax, 35.2, 40.5, 18.2, 40.5, PURPLE)
    pill(ax, 26.7, 36.2, "Báo giá A4 & TCO", WHITE, PURPLE, fs=7.1)

    arrow(ax, 18.2, 19.0, 35.2, 19.0, TEAL)
    arrow(ax, 35.2, 14.5, 18.2, 14.5, TEAL)
    pill(ax, 26.7, 9.5, "Tra cứu VIN (ẩn Giá vốn)", WHITE, TEAL, fs=7.0)

    # Flows Center <-> Stores
    arrow(ax, 58.2, 71.5, 74.2, 71.5, BLUE)
    arrow(ax, 74.2, 67.5, 58.2, 67.5, BLUE)
    pill(ax, 66.2, 75.5, "Đọc / Ghi mẫu xe", WHITE, BLUE, fs=7.1)

    arrow(ax, 58.2, 46.5, 74.2, 46.5, PURPLE)
    arrow(ax, 74.2, 42.5, 58.2, 42.5, PURPLE)
    pill(ax, 66.2, 50.5, "Màu, Thuế 0%/10%", WHITE, PURPLE, fs=7.1)

    arrow(ax, 58.2, 21.0, 74.2, 21.0, TEAL)
    arrow(ax, 74.2, 17.0, 58.2, 17.0, TEAL)
    pill(ax, 66.2, 25.0, "VIN FIFO & Pin SoH", WHITE, TEAL, fs=7.1)

    # Cross read 1.2 <- D2c (suggest available VIN)
    arrow(ax, 74.2, 22.0, 58.2, 38.5, SLATE, lw=1.2, ls="--")
    pill(ax, 66.5, 32.5, "Gợi ý VIN sẵn", WHITE, SLATE, fs=6.9)

    fig.savefig(OUT_DIR / "fig_dfd_l1_p1.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 3. DFD MỨC 1 — TIẾN TRÌNH 4.0 (XƯỞNG DỊCH VỤ 5S, PHỤ TÙNG PIN EV & TRẠM SẠC)
# ==============================================================================
def build_dfd_l1_p4():
    fig, ax = new_canvas(11.4, 5.4,
                         "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC 1 — PHÂN RÃ TIẾN TRÌNH 4.0 (XƯỞNG 5S & TRẠM SẠC EV)",
                         "Phân rã chi tiết 4 tiến trình con (4.1 – 4.4) kết nối 3 kho dữ liệu D4a, D4b, D4c và kho D5 (AI Cảnh báo)")

    gs_entity(ax, 2.5, 62.0, 15.5, 16.0, "Khách hàng\n(Chủ xe EV/ICE)", BLUE, SKY_BG)
    gs_entity(ax, 2.5, 22.0, 15.5, 22.0, "Kỹ sư\nXưởng 5S &\nPin cao áp EV", TEAL, TEAL_BG)

    gs_proc(ax, 34.0, 65.5, 23.0, 15.0, "4.1", "Tiếp nhận Lịch hẹn 5S &\nĐo sức khỏe Pin SoH (%)", BLUE, SKY_BG)
    gs_proc(ax, 34.0, 46.5, 23.0, 15.0, "4.2", "Xuất Phụ tùng (Price Snapshot)\n& Tính Tổng hóa đơn 5S", TEAL, TEAL_BG)
    gs_proc(ax, 34.0, 27.5, 23.0, 15.0, "4.3", "Kiểm tra Ngưỡng tồn kho &\nKích hoạt Auto-Restock", AMBER, AMBER_BG)
    gs_proc(ax, 34.0, 8.5, 23.0, 15.0, "4.4", "Giám sát & Điều phối\nTrạm Sạc Siêu nhanh 350kW", PURPLE, PURPLE_BG)

    gs_store(ax, 73.5, 67.5, 24.0, 10.5, "D4a", "ServiceAppointments\n& ServiceOrderParts", BLUE, SKY_BG)
    gs_store(ax, 73.5, 48.5, 24.0, 10.5, "D4b", "PartsInventory\n(Tồn & Ngưỡng thấp)", TEAL, TEAL_BG)
    gs_store(ax, 73.5, 29.5, 24.0, 10.5, "D5", "PriorityWorkQueue &\nAiManagementInsights", AMBER, AMBER_BG)
    gs_store(ax, 73.5, 10.5, 24.0, 10.5, "D4c", "ChargingStations\n(Trụ sạc CCS2 350kW)", PURPLE, PURPLE_BG)

    # Flows Left <-> Center
    arrow(ax, 18.2, 73.5, 33.8, 73.5, BLUE)
    pill(ax, 26.0, 77.2, "Đặt lịch bảo dưỡng", WHITE, BLUE, fs=7.1)
    arrow(ax, 33.8, 68.5, 18.2, 68.5, BLUE)
    pill(ax, 26.0, 64.5, "Phiếu 5S & Pin SoH", WHITE, BLUE, fs=7.1)

    arrow(ax, 18.2, 41.0, 33.8, 54.0, TEAL)
    pill(ax, 25.0, 52.0, "Xuất vật tư & SoH", WHITE, TEAL, fs=7.1)
    arrow(ax, 18.2, 33.0, 33.8, 35.0, AMBER)
    pill(ax, 26.0, 38.0, "Nhập bổ sung kho", WHITE, AMBER, fs=7.0)
    arrow(ax, 18.2, 24.0, 33.8, 16.0, PURPLE)
    pill(ax, 25.2, 16.0, "Bật/Tắt/Bảo trì trụ", WHITE, PURPLE, fs=7.0)

    # Internal flow 4.2 -> 4.3 (Stock updated)
    arrow(ax, 45.5, 46.3, 45.5, 42.8, AMBER, lw=1.4)

    # Center <-> Stores
    arrow(ax, 57.2, 73.0, 73.2, 73.0, BLUE)
    pill(ax, 65.2, 76.5, "Lưu lệnh & SoH", WHITE, BLUE, fs=7.0)

    arrow(ax, 57.2, 55.5, 73.2, 55.5, TEAL)
    arrow(ax, 73.2, 51.5, 57.2, 51.5, TEAL)
    pill(ax, 65.2, 59.0, "Đọc giá / Trừ kho", WHITE, TEAL, fs=7.0)
    arrow(ax, 57.2, 58.0, 73.2, 70.0, BLUE, lw=1.1, ls="--")

    arrow(ax, 57.2, 35.0, 73.2, 35.0, AMBER)
    pill(ax, 65.2, 38.8, "Đẩy AI-OPS-02 (+15)", WHITE, AMBER, fs=7.0)
    arrow(ax, 73.2, 49.5, 57.2, 38.0, TEAL, lw=1.1, ls="--")

    arrow(ax, 57.2, 16.0, 73.2, 16.0, PURPLE)
    arrow(ax, 73.2, 12.5, 57.2, 12.5, PURPLE)
    pill(ax, 65.2, 19.5, "Trạng thái trụ sạc", WHITE, PURPLE, fs=7.0)

    fig.savefig(OUT_DIR / "fig_dfd_l1_p4.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 4. DFD MỨC 1 — TIẾN TRÌNH 5.0 (NHÂN SỰ, CHẤM CÔNG/HOA HỒNG, RBAC 18x6 & AUDIT)
# ==============================================================================
def build_dfd_l1_p5():
    fig, ax = new_canvas(11.4, 5.2,
                         "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC 1 — PHÂN RÃ TIẾN TRÌNH 5.0 (NHÂN SỰ, LƯƠNG & RBAC 18×6)",
                         "Phân rã chi tiết 3 tiến trình con (5.1 – 5.3) kết nối kho D1a, D1b, D1c và D3 (Đơn hàng tính hoa hồng)")

    gs_entity(ax, 2.5, 62.0, 15.5, 16.0, "CEO /\nSuper Admin", NAVY, SKY_BG)
    gs_entity(ax, 2.5, 36.0, 15.5, 16.0, "Tài chính &\nNhân sự (HR)", TEAL, TEAL_BG)
    gs_entity(ax, 2.5, 11.0, 15.5, 16.0, "Toàn bộ\n6 Vai trò Nội bộ", AMBER, AMBER_BG)

    gs_proc(ax, 35.0, 61.5, 23.0, 17.0, "5.1", "Quản lý Tài khoản Nhân sự &\nMa trận Phân quyền RBAC 18×6", NAVY, SKY_BG)
    gs_proc(ax, 35.0, 36.0, 23.0, 17.0, "5.2", "Chấm công Ca làm việc &\nTính Lương + Hoa hồng Bán xe", TEAL, TEAL_BG)
    gs_proc(ax, 35.0, 10.5, 23.0, 17.0, "5.3", "Xác thực Đăng nhập,\nKiểm tra CanView/Edit & Audit", PURPLE, PURPLE_BG)

    gs_store(ax, 74.0, 64.5, 23.5, 11.0, "D1b", "Roles, Features &\nRolePermissions (18×6)", NAVY, SKY_BG)
    gs_store(ax, 74.0, 44.5, 23.5, 11.0, "D1a", "Employees, Showrooms\n& Attendances", TEAL, TEAL_BG)
    gs_store(ax, 74.0, 26.0, 23.5, 10.0, "D3", "VehicleOrders\n(Doanh số tính % HH)", AMBER, AMBER_BG)
    gs_store(ax, 74.0, 9.5, 23.5, 10.5, "D1c", "SystemAuditLogs\n(Nhật ký Kiểm toán)", PURPLE, PURPLE_BG)

    # Left <-> Center
    arrow(ax, 18.2, 72.0, 34.8, 72.0, NAVY)
    pill(ax, 26.5, 76.0, "Cấp TK / Chỉnh RBAC", WHITE, NAVY, fs=7.1)
    arrow(ax, 34.8, 65.5, 18.2, 65.5, NAVY)
    pill(ax, 26.5, 61.5, "Trạng thái RBAC", WHITE, NAVY, fs=7.0)

    arrow(ax, 18.2, 46.5, 34.8, 46.5, TEAL)
    pill(ax, 26.5, 50.2, "Yêu cầu bảng lương", WHITE, TEAL, fs=7.1)
    arrow(ax, 34.8, 40.5, 18.2, 40.5, TEAL)
    pill(ax, 26.5, 36.2, "Bảng lương CSV/A4", WHITE, TEAL, fs=7.1)

    arrow(ax, 18.2, 21.0, 34.8, 21.0, AMBER)
    arrow(ax, 34.8, 15.0, 18.2, 15.0, PURPLE)
    pill(ax, 26.5, 9.2, "Email/MK ↔ Quyền truy cập", WHITE, PURPLE, fs=7.0)

    # Center <-> Stores
    arrow(ax, 58.2, 70.0, 73.8, 70.0, NAVY)
    pill(ax, 66.0, 74.2, "Lưu CanView/CanEdit", WHITE, NAVY, fs=7.0)
    arrow(ax, 58.2, 64.0, 73.8, 52.0, TEAL, lw=1.2)
    arrow(ax, 58.2, 48.0, 73.8, 48.0, TEAL)
    arrow(ax, 73.8, 44.5, 58.2, 44.5, TEAL)
    pill(ax, 66.0, 41.2, "Công & Lương cơ bản", WHITE, TEAL, fs=7.0)

    arrow(ax, 73.8, 31.5, 58.2, 41.0, AMBER, lw=1.2)
    pill(ax, 66.2, 34.0, "Đọc doanh số HH", WHITE, AMBER, fs=6.9)

    arrow(ax, 58.2, 15.0, 73.8, 15.0, PURPLE)
    pill(ax, 66.0, 18.8, "Ghi vết Audit Log", WHITE, PURPLE, fs=7.0)
    arrow(ax, 73.8, 66.0, 58.2, 22.5, NAVY, lw=1.0, ls="--")

    fig.savefig(OUT_DIR / "fig_dfd_l1_p5.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 5. ACTIVITY 2 — ĐẶT LỊCH LÁI THỬ QR PASS, AUTO-PRIORITY SLA & CHECK-IN
# ==============================================================================
def build_act_testdrive():
    fig, ax = new_canvas(11.4, 5.4,
                         "BIỂU ĐỒ HOẠT ĐỘNG 2 — ĐẶT LỊCH LÁI THỬ QR PASS, AUTO-PRIORITY & CHECK-IN",
                         "Mô tả phối hợp 3 làn trách nhiệm (Khách hàng – Hệ thống Auto-Priority – Chuyên viên Sales)")

    lanes = [
        (60.0, 24.5, "Làn 1:\nKhách hàng", BLUE, SKY_BG),
        (33.5, 26.5, "Làn 2:\nHệ thống\nAuto-Priority", PURPLE, PURPLE_BG),
        (8.0, 25.5, "Làn 3:\nChuyên viên\nSales", TEAL, TEAL_BG),
    ]
    for ly, lh, lbl, ec, fc in lanes:
        ax.add_patch(Rectangle((2.2, ly), 95.6, lh, facecolor=WHITE, edgecolor=ec, lw=1.3, zorder=1))
        ax.add_patch(Rectangle((2.2, ly), 12.2, lh, facecolor=fc, edgecolor=ec, lw=1.3, zorder=2))
        ax.text(8.3, ly + lh / 2, lbl, ha="center", va="center", fontsize=8.4, fontweight="bold", color=ec, zorder=3)

    # Start dot (true circle adjusted for 11.4x5.4)
    ax.add_patch(Ellipse((18.5, 72.5), 2.5, 5.3, facecolor=INK, edgecolor=INK, zorder=5))
    rbox(ax, 23.5, 66.5, 17.5, 12.0, "Chọn mẫu xe, chi nhánh\n& nhập SĐT, giờ hẹn", SKY_BG, BLUE, fs=7.8, bold=True)

    # Decision 1 in Lane 2: Hợp lệ?
    d1x, d1y = 32.25, 46.8
    ax.add_patch(Polygon([(d1x, d1y + 7.5), (d1x + 6.5, d1y), (d1x, d1y - 7.5), (d1x - 6.5, d1y)],
                         facecolor=AMBER_BG, edgecolor=AMBER, lw=1.6, zorder=4))
    ax.text(d1x, d1y, "Hợp lệ\nSĐT/Giờ?", ha="center", va="center", fontsize=7.5, fontweight="bold", color=AMBER, zorder=5)

    rbox(ax, 45.5, 40.8, 20.5, 12.0, "Chấm điểm Auto-Priority,\nGán Sales ít tải & Sinh QR", PURPLE_BG, PURPLE, fs=7.7, bold=True)
    rbox(ax, 47.0, 66.5, 17.5, 12.0, "Nhận Thẻ QR Pass\n& Đến Showroom", SKY_BG, BLUE, fs=7.8, bold=True)

    # Lane 3: Scan QR & Test Drive
    rbox(ax, 45.5, 14.5, 20.5, 12.0, "Quét QR Check-in &\nHướng dẫn Lái thử xe", TEAL_BG, TEAL, fs=7.8, bold=True)

    # Decision 2 in Lane 3: Hoàn tất?
    d2x, d2y = 75.5, 20.5
    ax.add_patch(Polygon([(d2x, d2y + 7.2), (d2x + 6.0, d2y), (d2x, d2y - 7.2), (d2x - 6.0, d2y)],
                         facecolor=AMBER_BG, edgecolor=AMBER, lw=1.6, zorder=4))
    ax.text(d2x, d2y, "Đạt\nSLA?", ha="center", va="center", fontsize=7.5, fontweight="bold", color=AMBER, zorder=5)

    rbox(ax, 71.5, 40.8, 17.5, 12.0, "Đổi Completed &\nGhi đánh giá 5 sao", PURPLE_BG, PURPLE, fs=7.7, bold=True)
    # End bullseye
    ax.add_patch(Ellipse((93.5, 46.8), 3.2, 6.8, facecolor=WHITE, edgecolor=INK, lw=1.7, zorder=5))
    ax.add_patch(Ellipse((93.5, 46.8), 1.8, 3.8, facecolor=INK, edgecolor=INK, zorder=6))

    # Arrows
    arrow(ax, 19.9, 72.5, 23.3, 72.5, INK)
    arrow(ax, 32.25, 66.3, 32.25, 54.5, BLUE)
    # [Không hợp lệ] loop back
    ax.plot([25.6, 20.5, 20.5], [46.8, 46.8, 70.0], color=AMBER, lw=1.3, ls="--", zorder=3)
    arrow(ax, 20.5, 70.0, 23.3, 70.0, AMBER, lw=1.3, ls="--")
    pill(ax, 21.5, 56.5, "[Sai]", AMBER_BG, AMBER, AMBER, fs=7.0)
    # [Hợp lệ]
    arrow(ax, 38.9, 46.8, 45.3, 46.8, PURPLE)
    pill(ax, 42.1, 51.0, "[Đúng]", PURPLE_BG, PURPLE, PURPLE, fs=7.0)
    # Send QR up to customer
    arrow(ax, 55.75, 53.0, 55.75, 66.3, BLUE)
    # Customer brings QR down to Sales (go slightly right to avoid crossing box)
    ax.plot([64.7, 68.2, 68.2], [72.5, 72.5, 22.0], color=TEAL, lw=1.3, zorder=3)
    arrow(ax, 68.2, 22.0, 66.2, 22.0, TEAL, lw=1.3)
    # Also system pushes SLA task down to Sales
    arrow(ax, 55.75, 40.6, 55.75, 26.8, PURPLE)
    pill(ax, 61.5, 30.8, "Đẩy tác vụ SLA", WHITE, PURPLE, PURPLE, fs=6.9)
    # Sales -> Decision 2 -> Complete -> End
    arrow(ax, 66.2, 20.5, 69.3, 20.5, TEAL)
    arrow(ax, 75.5, 27.9, 75.5, 40.6, TEAL)
    pill(ax, 81.2, 31.0, "[Có / Escalated]", WHITE, AMBER, AMBER, fs=6.9)
    arrow(ax, 89.2, 46.8, 91.7, 46.8, INK)

    ax.text(50, 4.0, "Ghi chú: Nếu tác vụ quá hạn SlaDueAt trước giờ lái thử, Hệ thống tự động leo thang (Escalated) báo Giám đốc Showroom.",
            ha="center", va="center", fontsize=7.9, style="italic", color=MUTED)
    fig.savefig(OUT_DIR / "fig_act_testdrive_sla.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 6. ACTIVITY 3 — TIẾP NHẬN XƯỞNG 5S, ĐO PIN SoH %, XUẤT PHỤ TÙNG & QUYẾT TOÁN
# ==============================================================================
def build_act_workshop():
    fig, ax = new_canvas(11.4, 5.4,
                         "BIỂU ĐỒ HOẠT ĐỘNG 3 — XƯỞNG DỊCH VỤ 5S, ĐO PIN SoH % & XUẤT PHỤ TÙNG",
                         "Mô tả quy trình bảo dưỡng đồng thời xe điện (EV) và xe xăng (ICE) kèm cảnh báo tồn kho AI-OPS-02")

    lanes = [
        (60.0, 24.5, "Làn 1:\nKhách hàng", BLUE, SKY_BG),
        (33.5, 26.5, "Làn 2:\nKỹ sư\nXưởng 5S", TEAL, TEAL_BG),
        (8.0, 25.5, "Làn 3:\nHệ thống\n& Kho 5S", PURPLE, PURPLE_BG),
    ]
    for ly, lh, lbl, ec, fc in lanes:
        ax.add_patch(Rectangle((2.2, ly), 95.6, lh, facecolor=WHITE, edgecolor=ec, lw=1.3, zorder=1))
        ax.add_patch(Rectangle((2.2, ly), 12.2, lh, facecolor=fc, edgecolor=ec, lw=1.3, zorder=2))
        ax.text(8.3, ly + lh / 2, lbl, ha="center", va="center", fontsize=8.4, fontweight="bold", color=ec, zorder=3)

    ax.add_patch(Ellipse((18.0, 72.5), 2.5, 5.3, facecolor=INK, edgecolor=INK, zorder=5))
    rbox(ax, 22.8, 66.5, 16.5, 12.0, "Đặt lịch Xưởng 5S &\nĐưa xe tới chi nhánh", SKY_BG, BLUE, fs=7.7, bold=True)

    # Lane 2: Receive & Decision EV?
    rbox(ax, 22.8, 40.8, 16.5, 12.0, "Tiếp nhận lệnh 5S\n& Kiểm tra tổng quát", TEAL_BG, TEAL, fs=7.7, bold=True)
    d1x, d1y = 47.0, 46.8
    ax.add_patch(Polygon([(d1x, d1y + 7.5), (d1x + 6.0, d1y), (d1x, d1y - 7.5), (d1x - 6.0, d1y)],
                         facecolor=AMBER_BG, edgecolor=AMBER, lw=1.6, zorder=4))
    ax.text(d1x, d1y, "Xe EV /\nHybrid?", ha="center", va="center", fontsize=7.4, fontweight="bold", color=AMBER, zorder=5)

    rbox(ax, 58.0, 40.8, 15.5, 12.0, "Đo Pin cao áp\nSoH (%) & Bảo dưỡng", TEAL_BG, TEAL, fs=7.6, bold=True)

    # Lane 3: Export parts, snapshot price, check LowStockThreshold
    rbox(ax, 40.5, 14.5, 18.5, 12.0, "Xuất phụ tùng (Snapshot)\n& Trừ kho PartsInventory", PURPLE_BG, PURPLE, fs=7.5, bold=True)
    d2x, d2y = 67.5, 20.5
    ax.add_patch(Polygon([(d2x, d2y + 7.2), (d2x + 6.0, d2y), (d2x, d2y - 7.2), (d2x - 6.0, d2y)],
                         facecolor=AMBER_BG, edgecolor=AMBER, lw=1.6, zorder=4))
    ax.text(d2x, d2y, "Tồn <=\nNgưỡng?", ha="center", va="center", fontsize=7.3, fontweight="bold", color=AMBER, zorder=5)

    rbox(ax, 78.5, 14.5, 16.5, 12.0, "Sinh cảnh báo AI-OPS-02\n& Tính tổng hóa đơn 5S", ROSE_BG, ROSE, fs=7.4, bold=True)

    # Lane 1: Receive invoice & car
    rbox(ax, 74.5, 66.5, 14.5, 12.0, "Thanh toán &\nNhận xe + Phiếu 5S", SKY_BG, BLUE, fs=7.6, bold=True)
    ax.add_patch(Ellipse((93.8, 72.5), 3.2, 6.8, facecolor=WHITE, edgecolor=INK, lw=1.7, zorder=5))
    ax.add_patch(Ellipse((93.8, 72.5), 1.8, 3.8, facecolor=INK, edgecolor=INK, zorder=6))

    # Arrows
    arrow(ax, 19.4, 72.5, 22.6, 72.5, INK)
    arrow(ax, 31.05, 66.3, 31.05, 53.0, BLUE)
    arrow(ax, 39.5, 46.8, 40.8, 46.8, TEAL)
    # [Có] EV -> Measure SoH -> Export parts
    arrow(ax, 53.2, 46.8, 57.8, 46.8, TEAL)
    pill(ax, 55.4, 52.0, "[Có]", TEAL_BG, TEAL, TEAL, fs=6.9)
    arrow(ax, 65.7, 40.6, 54.0, 26.8, PURPLE)
    # [Không] ICE -> directly Export parts
    arrow(ax, 47.0, 39.1, 47.0, 26.8, AMBER)
    pill(ax, 41.2, 32.0, "[Xăng]", AMBER_BG, AMBER, AMBER, fs=6.9)
    # Parts -> Decision 2 -> Alert/Bill -> Customer -> End
    arrow(ax, 59.2, 20.5, 61.3, 20.5, PURPLE)
    arrow(ax, 73.7, 20.5, 78.3, 20.5, ROSE)
    pill(ax, 76.0, 26.2, "[Đúng]", ROSE_BG, ROSE, ROSE, fs=6.9)
    # Branch [Đủ kho] routes cleanly around the RIGHT side of Đo Pin box (ZERO crossing!)
    ax.plot([67.5, 67.5, 76.0], [27.9, 32.0, 32.0], color=BLUE, lw=1.2, ls="--", zorder=3)
    arrow(ax, 76.0, 32.0, 76.0, 66.3, BLUE, lw=1.2, ls="--")
    pill(ax, 78.2, 47.0, "[Đủ kho]", SKY_BG, BLUE, BLUE, fs=6.9)
    # From AI alert/bill up to Customer
    arrow(ax, 86.5, 26.8, 86.5, 66.3, ROSE, lw=1.3)
    arrow(ax, 89.2, 72.5, 92.0, 72.5, INK)

    ax.text(50, 4.0, "Ghi chú: Giá vật tư được chốt bằng UnitPriceSnapshot trong ServiceOrderParts; tồn kho <= LowStockThreshold tự kích hoạt AI-OPS-02.",
            ha="center", va="center", fontsize=7.8, style="italic", color=MUTED)
    fig.savefig(OUT_DIR / "fig_act_workshop_5s.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 7. SEQUENCE 2 — ĐẶT LỊCH LÁI THỬ QR PASS & AUTO-DISPATCH CỐ VẤN
# ==============================================================================
def build_seq_testdrive():
    fig, ax = new_canvas(11.4, 5.4,
                         "BIỂU ĐỒ TUẦN TỰ 2 — ĐẶT LỊCH LÁI THỬ QR PASS & PHÂN BỔ AUTO-DISPATCH",
                         "Mô hình 3 lớp (Giao diện -> AutoPriorityController -> CSDL 28 bảng) cho kịch bản đặt lịch lái thử")

    cols = [
        (13.5, "Khách hàng", NAVY, SKY_BG),
        (37.5, ":Form Lái thử", BLUE, SKY_BG),
        (62.5, ":AutoPriorityCtrl", PURPLE, PURPLE_BG),
        (87.0, ":CSDL (28 Bảng)", TEAL, TEAL_BG),
    ]
    for cx, lbl, ec, fc in cols:
        rbox(ax, cx - 9.2, 74.5, 18.4, 8.2, lbl, fc=fc, ec=ec, tc=INK, fs=8.4, bold=True)
        ax.plot([cx, cx], [74.3, 9.5], color=SLATE, lw=1.1, ls="--", zorder=1)

    for cx, y0, h, col in [
        (37.5, 14.0, 54.0, BLUE),
        (62.5, 18.0, 46.0, PURPLE),
        (87.0, 49.0, 10.0, TEAL),
        (87.0, 24.0, 15.0, TEAL),
    ]:
        ax.add_patch(Rectangle((cx - 1.1, y0), 2.2, h, facecolor=WHITE, edgecolor=col, lw=1.3, zorder=3))

    def msg(x1, x2, y, txt, ret=False, col=NAVY, fs=7.0):
        arrow(ax, x1, y, x2, y, color=col, lw=1.4, ls="--" if ret else "-", style="->" if ret else "-|>")
        ax.text((x1 + x2) / 2, y + 2.3, txt, ha="center", va="center", fontsize=fs,
                fontweight="normal" if ret else "bold", color=col,
                bbox=dict(boxstyle="round,pad=0.08", facecolor=WHITE, edgecolor="none"), zorder=6)

    msg(14.0, 36.2, 66.5, "1. Nhập SĐT, mẫu xe, chi nhánh", False, NAVY)
    msg(38.8, 61.2, 61.5, "2. TaoLichLaiThu(khach, maXe)", False, BLUE)
    msg(63.8, 85.7, 56.5, "3. TimSalesItTaiNhat(srId)", False, PURPLE)
    msg(85.7, 63.8, 50.5, "4. Trả AssignedSalesId", True, TEAL)

    # opt frame
    ax.add_patch(Rectangle((23.0, 21.0), 71.5, 24.5, facecolor="#F8FAFC", edgecolor=AMBER, lw=1.3, zorder=2))
    ax.add_patch(Polygon([(23.0, 45.5), (33.5, 45.5), (33.5, 41.2), (31.5, 39.2), (23.0, 39.2)],
                         facecolor=AMBER_BG, edgecolor=AMBER, lw=1.2, zorder=4))
    ax.text(27.8, 42.4, "opt", ha="center", va="center", fontsize=8.1, fontweight="bold", color=AMBER, zorder=5)
    ax.text(49.5, 42.4, "[Dữ liệu SĐT & Giờ hợp lệ]", ha="center", va="center", fontsize=7.5, fontweight="bold", color=TEAL,
            bbox=dict(boxstyle="round,pad=0.1", facecolor="#F8FAFC", edgecolor="none"), zorder=5)

    msg(63.8, 85.7, 36.0, "5. Lưu Booking + QrCodeToken", False, PURPLE)
    msg(63.8, 85.7, 30.0, "6. Đẩy SLA PriorityWorkQueue", False, PURPLE)
    msg(85.7, 63.8, 24.8, "7. Xác nhận Booking + QR", True, TEAL)

    msg(61.2, 38.8, 17.5, "8. Trả Thẻ QR Pass & Cố vấn", True, BLUE)
    msg(36.2, 14.0, 13.5, "9. Hiển thị mã QR Check-in", True, NAVY)

    fig.savefig(OUT_DIR / "fig_seq_testdrive_qr.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 8. SEQUENCE 3 — XƯỞNG 5S, XUẤT PHỤ TÙNG & SINH CẢNH BÁO AI-OPS-02
# ==============================================================================
def build_seq_workshop():
    fig, ax = new_canvas(11.4, 5.4,
                         "BIỂU ĐỒ TUẦN TỰ 3 — XƯỞNG 5S, XUẤT PHỤ TÙNG & CẢNH BÁO TỒN KHO",
                         "Mô hình 3 lớp (Giao diện Xưởng 5S -> WorkshopController -> CSDL 28 bảng) với khung alt & opt")

    cols = [
        (13.5, "Kỹ sư 5S", TEAL, TEAL_BG),
        (37.5, ":Form Xưởng 5S", BLUE, SKY_BG),
        (62.5, ":WorkshopCtrl", PURPLE, PURPLE_BG),
        (87.0, ":CSDL (28 Bảng)", NAVY, SKY_BG),
    ]
    for cx, lbl, ec, fc in cols:
        rbox(ax, cx - 9.2, 74.5, 18.4, 8.2, lbl, fc=fc, ec=ec, tc=INK, fs=8.4, bold=True)
        ax.plot([cx, cx], [74.3, 9.5], color=SLATE, lw=1.1, ls="--", zorder=1)

    for cx, y0, h, col in [
        (37.5, 13.0, 55.0, BLUE),
        (62.5, 17.0, 47.0, PURPLE),
        (87.0, 50.0, 9.0, NAVY),
        (87.0, 22.0, 21.0, NAVY),
    ]:
        ax.add_patch(Rectangle((cx - 1.1, y0), 2.2, h, facecolor=WHITE, edgecolor=col, lw=1.3, zorder=3))

    def msg(x1, x2, y, txt, ret=False, col=NAVY, fs=7.0):
        arrow(ax, x1, y, x2, y, color=col, lw=1.4, ls="--" if ret else "-", style="->" if ret else "-|>")
        ax.text((x1 + x2) / 2, y + 2.3, txt, ha="center", va="center", fontsize=fs,
                fontweight="normal" if ret else "bold", color=col,
                bbox=dict(boxstyle="round,pad=0.08", facecolor=WHITE, edgecolor="none"), zorder=6)

    msg(14.0, 36.2, 66.5, "1. Nhập Pin SoH % & chọn phụ tùng", False, TEAL)
    msg(38.8, 61.2, 61.5, "2. XuatPhuTung(svId, partId, sl)", False, BLUE)
    msg(63.8, 85.7, 56.5, "3. KiemTraTonKho(partId)", False, PURPLE)
    msg(85.7, 63.8, 51.0, "4. Trả Stock, Price, Threshold", True, NAVY)

    # alt frame [Đủ tồn kho / Không đủ]
    ax.add_patch(Rectangle((20.5, 19.5), 74.0, 27.5, facecolor="#F8FAFC", edgecolor=AMBER, lw=1.3, zorder=2))
    ax.add_patch(Polygon([(20.5, 47.0), (31.0, 47.0), (31.0, 42.8), (29.0, 40.8), (20.5, 40.8)],
                         facecolor=AMBER_BG, edgecolor=AMBER, lw=1.2, zorder=4))
    ax.text(25.3, 43.9, "alt", ha="center", va="center", fontsize=8.1, fontweight="bold", color=AMBER, zorder=5)
    ax.text(49.5, 43.9, "[StockQuantity >= sl]", ha="center", va="center", fontsize=7.5, fontweight="bold", color=TEAL,
            bbox=dict(boxstyle="round,pad=0.1", facecolor="#F8FAFC", edgecolor="none"), zorder=5)

    msg(63.8, 85.7, 38.0, "5. Lưu OrderParts & Trừ kho", False, PURPLE)
    msg(63.8, 85.7, 32.0, "6. Tồn <= Ngưỡng -> AI-OPS-02", False, ROSE)
    msg(85.7, 63.8, 26.8, "7. Cập nhật TotalCost lệnh 5S", True, NAVY)

    ax.plot([20.5, 94.5], [24.0, 24.0], color=AMBER, lw=1.0, ls="--", zorder=3)
    ax.text(21.4, 21.4, "[else: Hết kho]", ha="left", va="center", fontsize=7.2, fontweight="bold", color=AMBER, zorder=5)
    msg(61.2, 38.8, 16.5, "8. Trả kết quả / Cảnh báo thiếu", True, BLUE)
    msg(36.2, 14.0, 12.8, "9. Hiển thị Phiếu lệnh 5S", True, TEAL)

    fig.savefig(OUT_DIR / "fig_seq_workshop_parts.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


if __name__ == "__main__":
    build_biz_process()
    build_dfd_l1_p1()
    build_dfd_l1_p4()
    build_dfd_l1_p5()
    build_act_testdrive()
    build_act_workshop()
    build_seq_testdrive()
    build_seq_workshop()
    print("GENERATED_8_CH2_EXTRA_DIAGRAMS_OK")
