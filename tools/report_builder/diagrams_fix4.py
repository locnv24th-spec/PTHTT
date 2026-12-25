"""
Redraw the 4 older Chapter 2 diagrams (fig_01, fig_02, fig_04, fig_06) to 100% pure
academic PTTKHTTT standard (zero '.NET 8', 'SignalR', 'Mobile PWA', 'Autonomous DMS',
proper UML stick-figure Actors & oval Use Cases, clean Sequence lifelines & activation bars).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
BACKUP_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\3d07d984-d138-4128-ae3e-445b11e8600f\scratch\report_staging\images")

plt.rcParams["font.sans-serif"] = ["Arial", "Segoe UI", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def save_both(fig, name: str):
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    for d in (OUT_DIR, BACKUP_DIR):
        fig.savefig(d / name, dpi=220, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)
    print(f"REDRAWN: {name} ({(OUT_DIR / name).stat().st_size} bytes)")


def draw_stick_actor(ax, x, y, label, col="#1E3A8A"):
    # Head
    ax.add_patch(patches.Circle((x, y + 0.34), 0.14, facecolor="#FFFFFF", edgecolor=col, lw=1.8, zorder=5))
    # Body
    ax.plot([x, x], [y + 0.20, y - 0.14], color=col, lw=1.8, zorder=5)
    # Arms
    ax.plot([x - 0.22, x + 0.22], [y + 0.08, y + 0.08], color=col, lw=1.8, zorder=5)
    # Legs
    ax.plot([x, x - 0.18], [y - 0.14, y - 0.40], color=col, lw=1.8, zorder=5)
    ax.plot([x, x + 0.18], [y - 0.14, y - 0.40], color=col, lw=1.8, zorder=5)
    ax.text(x, y - 0.56, label, fontsize=8.0, fontweight="bold", color="#0F172A",
            ha="center", va="top", zorder=6)


# ==================== 1. BFD (Hình 2.1) ====================
def build_bfd():
    fig, ax = plt.subplots(figsize=(14.5, 7.6), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5); ax.set_ylim(0, 7.6); ax.axis("off")

    ax.text(7.25, 7.28, "SƠ ĐỒ PHÂN CẤP CHỨC NĂNG (BFD) & CƠ CẤU PHÒNG BAN SHOWROOM",
            fontsize=13.5, fontweight="bold", color="#0F172A", ha="center", va="center")
    ax.text(7.25, 6.96, "Hệ thống Quản lý Showroom Ô tô Điện và Xăng — 5 Khối Chức năng & 25 Chức năng lá",
            fontsize=9.5, color="#475569", ha="center", va="center")

    # Root box (wide enough for crisp breathing room)
    ax.add_patch(patches.FancyBboxPatch((3.05, 5.75), 8.40, 0.90, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor="#0F172A", edgecolor="#B45309", lw=2.0, zorder=3))
    ax.text(7.25, 6.32, "HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG",
            fontsize=10.5, fontweight="bold", color="#FFFFFF", ha="center", va="center", zorder=4)
    ax.text(7.25, 5.98, "Trưng bày EV/Hybrid/Xăng • CRM & Khóa VIN • Xưởng 5S & Sạc 350kW • Auto-SLA & AI • RBAC 2 Cấp",
            fontsize=7.6, color="#FCD34D", ha="center", va="center", zorder=4)

    cols = [
        ("1. SHOWROOM & SẢN PHẨM", "#1D4ED8", "#EFF6FF", [
            "1.1 Trưng bày 8 xe EV/Hybrid/Xăng",
            "1.2 Tìm kiếm, lọc & sắp xếp ưu tiên",
            "1.3 Cấu hình màu/nội thất & VIN FIFO",
            "1.4 Tính lăn bánh Tỉnh/Thành & Báo giá A4",
            "1.5 So sánh 3 xe, TCO 5 năm & trả góp",
        ]),
        ("2. KINH DOANH & CRM SLA", "#047857", "#ECFDF5", [
            "2.1 Đặt lịch Lái thử Riêng (QR Pass)",
            "2.2 Phễu CRM Auto-Priority (0–100đ)",
            "2.3 Đặt cọc khóa VIN (RowVersion)",
            "2.4 Thẩm định & duyệt Thu cũ Trade-In",
            "2.5 Lập & in Hợp đồng Mua bán A4",
        ]),
        ("3. HẬU MÃI 5S & SẠC EV", "#0E7490", "#ECFEFF", [
            "3.1 Đặt lịch bảo dưỡng Xưởng 5S",
            "3.2 Chẩn đoán sức khỏe Pin EV (SoH %)",
            "3.3 Quản lý xuất nhập Kho Phụ tùng",
            "3.4 Điều phối Trạm Sạc nhanh 350kW",
            "3.5 Cảnh báo tồn kho phụ tùng tối thiểu",
        ]),
        ("4. AUTO-ƯU TIÊN & AI", "#6D28D9", "#F5F3FF", [
            "4.1 Trợ lý AI tư vấn xe theo CSDL",
            "4.2 Bộ máy chấm điểm SLA (P1–P4)",
            "4.3 Cân bằng tải phân công nhân sự",
            "4.4 AI hỗ trợ phân tích điều hành",
            "4.5 Phê duyệt 4 Chỉ thị AI Quản trị",
        ]),
        ("5. NHÂN SỰ & RBAC 18×6", "#B45309", "#FFFBEB", [
            "5.1 Báo cáo Thống kê Executive BI",
            "5.2 Quản lý Tài khoản Nhân sự & 6 Vai trò",
            "5.3 Chấm công & Bảng lương Hoa hồng",
            "5.4 Ma trận Phân quyền 2 cấp (Xem/Sửa)",
            "5.5 Nhật ký Kiểm toán SystemAuditLogs",
        ]),
    ]

    # Tree connectors
    ax.plot([7.25, 7.25], [5.75, 5.38], color="#334155", lw=1.8)
    ax.plot([1.55, 12.95], [5.38, 5.38], color="#334155", lw=1.8)

    w = 2.62
    gap = 0.23
    start_x = 0.24
    for i, (title, hc, bg, leaves) in enumerate(cols):
        x = start_x + i * (w + gap)
        cx = x + w / 2
        ax.plot([cx, cx], [5.38, 5.06], color=hc, lw=1.8)
        # Header
        ax.add_patch(patches.FancyBboxPatch((x, 4.54), w, 0.52, boxstyle="round,pad=0,rounding_size=0.08",
                                            facecolor=hc, edgecolor=hc, lw=1.2, zorder=3))
        ax.text(cx, 4.80, title, fontsize=8.3, fontweight="bold", color="#FFFFFF", ha="center", va="center", zorder=4)
        # Body
        ax.add_patch(patches.FancyBboxPatch((x, 1.55), w, 2.94, boxstyle="round,pad=0,rounding_size=0.08",
                                            facecolor=bg, edgecolor=hc, lw=1.3, zorder=2))
        for j, leaf in enumerate(leaves):
            ly = 4.18 - j * 0.56
            ax.add_patch(patches.FancyBboxPatch((x + 0.10, ly - 0.20), w - 0.20, 0.42,
                                                boxstyle="round,pad=0,rounding_size=0.06",
                                                facecolor="#FFFFFF", edgecolor=hc, lw=0.7, alpha=0.95, zorder=3))
            ax.text(x + 0.16, ly + 0.01, leaf, fontsize=6.7, color="#0F172A", ha="left", va="center", zorder=4)

    # Bottom org bar
    ax.add_patch(patches.FancyBboxPatch((0.24, 0.22), 14.02, 1.02, boxstyle="round,pad=0,rounding_size=0.10",
                                        facecolor="#F8FAFC", edgecolor="#64748B", lw=1.3, zorder=2))
    ax.text(7.25, 0.96, "CƠ CẤU 5 PHÒNG BAN & 6 CHỨC DANH VẬN HÀNH SHOWROOM (ĐỐI CHIẾU BẢNG Departments & Roles)",
            fontsize=8.8, fontweight="bold", color="#0F172A", ha="center", va="center")
    ax.text(7.25, 0.52,
            "[1] Ban Giám đốc (CEO/Admin • Giám đốc Showroom)   |   [2] Kinh doanh (Chuyên viên Sales)   |   "
            "[3] Xưởng 5S (Kỹ sư Pin EV & 5S)   |   [4] Tài chính – Nhân sự   |   [5] Marketing & CRM",
            fontsize=8.0, color="#334155", ha="center", va="center")

    save_both(fig, "fig_01_org_and_bfd.png")


# ==================== 2. UML USE CASE GENERAL (Hình 2.6) ====================
def build_usecase_general():
    fig, ax = plt.subplots(figsize=(14.5, 7.8), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5); ax.set_ylim(0, 7.8); ax.axis("off")

    ax.text(7.25, 7.48, "BIỂU ĐỒ CA SỬ DỤNG TỔNG QUÁT (UML USE CASE DIAGRAM)",
            fontsize=13.5, fontweight="bold", color="#0F172A", ha="center", va="center")
    ax.text(7.25, 7.16, "8 Tác nhân (Actors) và 8 Cụm Ca sử dụng (Use Cases) của Hệ thống Quản lý Showroom Ô tô Điện và Xăng",
            fontsize=9.3, color="#475569", ha="center", va="center")

    # System boundary box
    ax.add_patch(patches.FancyBboxPatch((2.65, 0.35), 9.20, 6.50, boxstyle="round,pad=0,rounding_size=0.16",
                                        facecolor="#F8FAFC", edgecolor="#1E3A8A", lw=2.0, linestyle="--", zorder=1))
    ax.text(7.25, 6.60, "HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG",
            fontsize=10.2, fontweight="bold", color="#1E3A8A", ha="center", va="center", zorder=2)

    # Left 4 Actors
    left_actors = [
        (1.15, 5.70, "Khách hàng\nVãng lai", "#B45309"),
        (1.15, 4.10, "Khách hàng\nThành viên VIP", "#047857"),
        (1.15, 2.50, "Chuyên viên\nTư vấn (Sales)", "#1D4ED8"),
        (1.15, 0.95, "Tài chính &\nNhân sự", "#4338CA"),
    ]
    for x, y, lbl, c in left_actors:
        draw_stick_actor(ax, x, y, lbl, c)

    # Right 4 Actors
    right_actors = [
        (13.35, 5.70, "Bộ máy\nAuto-Priority", "#6D28D9"),
        (13.35, 4.10, "Giám đốc\nShowroom", "#BE185D"),
        (13.35, 2.50, "Kỹ sư Xưởng 5S\n& Pin EV", "#0E7490"),
        (13.35, 0.95, "CEO / Super\nAdmin & MKT", "#991B1B"),
    ]
    for x, y, lbl, c in right_actors:
        draw_stick_actor(ax, x, y, lbl, c)

    # 8 True UML Oval Use Cases (2 columns x 4 rows)
    ucs = [
        (5.05, 5.65, "UC01: Tra cứu 8 Xe, Lọc,\nSo sánh 3 Xe, TCO & Báo giá A4", "#FEF3C7", "#B45309"),
        (9.45, 5.65, "UC02: Đặt lịch Lái thử QR\n& Hỏi đáp Trợ lý AI Tư vấn", "#F3E8FF", "#6D28D9"),
        (5.05, 4.15, "UC03: Đặt cọc Khóa VIN,\nTính Trả góp & Thu cũ Trade-In", "#DCFCE7", "#047857"),
        (9.45, 4.15, "UC04: Auto-Priority SLA (0–100đ),\nAuto-Dispatch & Chỉ thị AI", "#FCE7F3", "#BE185D"),
        (5.05, 2.65, "UC05: Quản lý Kho VIN, CRM,\nCheck-in QR & Hợp đồng A4", "#DBEAFE", "#1D4ED8"),
        (9.45, 2.65, "UC06: Xưởng 5S, Đo Pin SoH,\nKho Phụ tùng & Trạm Sạc 350kW", "#CFFAFE", "#0E7490"),
        (5.05, 1.15, "UC07: Thống kê Executive BI,\nChấm công & Lương Hoa hồng", "#E0E7FF", "#4338CA"),
        (9.45, 1.15, "UC08: Quản lý Tài khoản Nhân sự,\nRBAC 18×6 & Audit Logs", "#FEE2E2", "#991B1B"),
    ]
    for cx, cy, txt, bg, ec in ucs:
        ax.add_patch(patches.Ellipse((cx, cy), 3.75, 1.05, facecolor=bg, edgecolor=ec, lw=1.7, zorder=3))
        ax.text(cx, cy, txt, fontsize=8.0, fontweight="bold", color="#0F172A", ha="center", va="center", zorder=4)

    # Associations (clean solid lines)
    def assoc(p1, p2, c="#475569"):
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=c, lw=1.25, zorder=2)

    # Left actor associations
    assoc((1.45, 5.75), (3.18, 5.65), "#B45309")  # Vang lai -> UC01
    assoc((1.45, 5.60), (7.58, 5.65), "#B45309")  # Vang lai -> UC02
    assoc((1.45, 4.25), (3.18, 5.45), "#047857")  # VIP -> UC01
    assoc((1.45, 4.15), (3.18, 4.15), "#047857")  # VIP -> UC03
    assoc((1.45, 3.95), (7.58, 2.80), "#047857")  # VIP -> UC06 (dat lich 5S/sac)
    assoc((1.45, 2.60), (3.18, 2.65), "#1D4ED8")  # Sales -> UC05
    assoc((1.45, 2.45), (7.58, 4.00), "#1D4ED8")  # Sales -> UC04 (nhan SLA)
    assoc((1.45, 1.05), (3.18, 1.15), "#4338CA")  # Finance/HR -> UC07
    assoc((1.45, 1.20), (3.18, 2.50), "#4338CA")  # Finance/HR -> UC05 (HD)

    # Right actor associations
    assoc((13.05, 5.70), (11.32, 4.25), "#6D28D9")  # Auto-Priority -> UC04
    assoc((13.05, 5.80), (11.32, 5.65), "#6D28D9")  # Auto-Priority -> UC02
    assoc((13.05, 4.15), (11.32, 4.15), "#BE185D")  # Director -> UC04
    assoc((13.05, 4.00), (6.92, 1.25), "#BE185D")   # Director -> UC07 (BI)
    assoc((13.05, 2.55), (11.32, 2.65), "#0E7490")  # Service Eng -> UC06
    assoc((13.05, 1.05), (11.32, 1.15), "#991B1B")  # CEO/Admin -> UC08
    assoc((13.05, 1.20), (11.32, 4.00), "#991B1B")  # CEO/Admin -> UC04

    save_both(fig, "fig_02_usecase_and_dfd.png")


# ==================== 3. AUTO-PRIORITY & RBAC MECHANISM (Hình 2.9) ====================
def build_autopriority_flow():
    fig, ax = plt.subplots(figsize=(14.5, 7.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5); ax.set_ylim(0, 7.2); ax.axis("off")

    ax.text(7.25, 6.86, "CƠ CHẾ NGHIỆP VỤ AUTO-ƯU TIÊN (0–100đ), ĐIỀU PHỐI SLA, AI HỖ TRỢ & RBAC 2 CẤP",
            fontsize=12.8, fontweight="bold", color="#0F172A", ha="center", va="center")

    stages = [
        (0.30, 3.30, "1. TÍN HIỆU ĐẦU VÀO", "#B45309", "#FFFBEB",
         "1) Đặt cọc khóa số VIN (5%)\n2) Đặt lịch Lái thử (QR Pass)\n3) Yêu cầu Thu cũ Trade-In\n4) Hỏi AI tư vấn TCO / Trả góp\n5) Phụ tùng <= Ngưỡng an toàn"),
        (3.92, 3.30, "2. CHẤM ĐIỂM AUTO-PRIORITY", "#6D28D9", "#F5F3FF",
         "Điểm = 35 + VIP(8..26) + Deal(9..22)\n         + Ý định(12..18) + Chờ SLA(12)\n───────────────────────────\nP1_CRITICAL (>=85đ): SLA 15 phút\nP2_HIGH (>=70đ): SLA 45 phút\nP3_STANDARD (>=52đ): SLA 120 phút"),
        (7.54, 3.30, "3. AUTO-DISPATCH & FIFO VIN", "#047857", "#ECFDF5",
         "1) Giao dịch >= 3 Tỷ -> Giám đốc SR\n2) Cân bằng tải Sales/Kỹ sư ít việc nhất\n3) Tự động leo thang khi quá hạn SLA\n4) Kho VIN: Ưu tiên FIFO nhập trước\n    và Pin SoH 100% lên đầu danh sách"),
        (11.16, 3.04, "4. 4 CHỈ THỊ AI HỖ TRỢ", "#1D4ED8", "#EFF6FF",
         "Phân tích trực tiếp 28 bảng CSDL\nvà đề xuất 4 Chỉ thị chờ phê duyệt:\n1) AUTO_DISPATCH_VIP\n2) AUTO_RESTOCK_PARTS (+15)\n3) PROMOTE_AGING_VIN\n4) REBALANCE_WORKLOAD"),
    ]
    for x, w, title, hc, bg, body in stages:
        ax.add_patch(patches.FancyBboxPatch((x, 5.75), w, 0.56, boxstyle="round,pad=0,rounding_size=0.08",
                                            facecolor=hc, edgecolor=hc, lw=1.2, zorder=3))
        ax.text(x + w / 2, 6.03, title, fontsize=8.8, fontweight="bold", color="#FFFFFF", ha="center", va="center", zorder=4)
        ax.add_patch(patches.FancyBboxPatch((x, 3.55), w, 2.15, boxstyle="round,pad=0,rounding_size=0.08",
                                            facecolor=bg, edgecolor=hc, lw=1.4, zorder=2))
        ax.text(x + 0.14, 5.50, body, fontsize=8.1, color="#0F172A", ha="left", va="top", linespacing=1.48, zorder=4)

    for ax_x in (3.60, 7.22, 10.84):
        ax.annotate("", xy=(ax_x + 0.32, 4.65), xytext=(ax_x, 4.65),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.32,head_length=0.4", color="#334155", lw=2.0))

    # Bottom RBAC panel
    ax.add_patch(patches.FancyBboxPatch((0.30, 2.55), 13.90, 0.52, boxstyle="round,pad=0,rounding_size=0.08",
                                        facecolor="#0F172A", edgecolor="#0F172A", lw=1.2, zorder=3))
    ax.text(7.25, 2.81, "5. KIỂM SOÁT TRUY CẬP PHÂN QUYỀN RBAC 2 CẤP ĐỘ (18 PHÂN HỆ × 6 CHỨC DANH) & NHẬT KÝ KIỂM TOÁN (SystemAuditLogs)",
            fontsize=9.2, fontweight="bold", color="#F8FAFC", ha="center", va="center", zorder=4)
    ax.add_patch(patches.FancyBboxPatch((0.30, 0.25), 13.90, 2.26, boxstyle="round,pad=0,rounding_size=0.08",
                                        facecolor="#F8FAFC", edgecolor="#1E3A8A", lw=1.5, zorder=2))
    rbac_text = (
        "1. CEO / Super Admin (ADMIN): 18/18 phân hệ [XEM + SỬA] — Toàn quyền cấp mới/khóa Tài khoản Nhân sự, cấu hình Ma trận RBAC 18×6 & tham số hệ thống.\n"
        "2. Giám đốc Showroom (DIRECTOR): 16 phân hệ [XEM + SỬA], phê duyệt thực thi Chỉ thị AI; 2 phân hệ Tài khoản Nhân sự & RBAC ở chế độ [CHỈ XEM].\n"
        "3. Chuyên viên Tư vấn (SALES): [XEM + SỬA] CRM, Lái thử QR, Hợp đồng, Trade-In, Khách VIP; [CHỈ XEM — ẨN GIÁ VỐN] Kho VIN, Khuyến mãi, Auto-Queue.\n"
        "4. Kỹ sư Xưởng 5S (SERVICE_ENG): [XEM + SỬA] Lệnh Xưởng 5S & Pin SoH %, Kho Phụ tùng, Trạm Sạc 350kW; [CHỈ XEM] Kho VIN & Thống kê BI.\n"
        "5. Tài chính & Nhân sự (FINANCE_HR): [XEM + SỬA] Bảng lương Hoa hồng, Chấm công, Báo cáo, Hợp đồng; [CHỈ XEM] Nhân sự & Khách VIP.\n"
        "6. Marketing & AI (MARKETING): [XEM + SỬA] Khuyến mãi, Nhật ký AI, CRM; [CHỈ XEM] BI & Danh mục xe. (Mọi thao tác sửa đều ghi vết vào SystemAuditLogs.)"
    )
    ax.text(0.50, 2.34, rbac_text, fontsize=8.2, color="#0F172A", ha="left", va="top", linespacing=1.52, zorder=4)

    save_both(fig, "fig_04_autopriority_ai_rbac_flow.png")


# ==================== 4. UML SEQUENCE DIAGRAM (Hình 2.10 — PURE PTTKHTTT!) ====================
def build_sequence():
    fig, ax = plt.subplots(figsize=(14.5, 7.1), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5); ax.set_ylim(0, 7.1); ax.axis("off")

    ax.text(7.25, 6.80, "BIỂU ĐỒ TUẦN TỰ (UML SEQUENCE DIAGRAM) — ĐẶT CỌC KHÓA SỐ KHUNG VIN",
            fontsize=13.0, fontweight="bold", color="#0F172A", ha="center", va="center")
    ax.text(7.25, 6.48, "Kịch bản nghiệp vụ trọng tâm: Xác nhận đặt cọc 5%, kiểm soát đồng thời RowVersion, chấm điểm SLA & nâng hạng VIP",
            fontsize=9.0, color="#475569", ha="center", va="center")

    lifelines = [
        (1.45, "Khách hàng\n(Thành viên VIP)", "#B45309", "#FFFBEB"),
        (4.35, "Giao diện\nCấu hình & Đặt cọc", "#1D4ED8", "#EFF6FF"),
        (7.25, "Bộ xử lý\nNghiệp vụ Bán hàng", "#047857", "#ECFDF5"),
        (10.15, "Bộ máy\nAuto-Priority SLA", "#6D28D9", "#F5F3FF"),
        (13.05, "Cơ sở dữ liệu\n28 Bảng (3NF)", "#0E7490", "#ECFEFF"),
    ]
    for x, lbl, hc, bg in lifelines:
        # Lifeline dashed vertical
        ax.plot([x, x], [5.45, 0.45], color=hc, lw=1.4, linestyle="--", zorder=1)
        # Top participant box
        ax.add_patch(patches.FancyBboxPatch((x - 1.15, 5.45), 2.30, 0.72, boxstyle="round,pad=0,rounding_size=0.08",
                                            facecolor=bg, edgecolor=hc, lw=1.8, zorder=3))
        ax.text(x, 5.81, lbl, fontsize=8.5, fontweight="bold", color="#0F172A", ha="center", va="center", zorder=4)

    # Activation bars
    bars = [
        (4.35, 0.85, 5.05, "#1D4ED8"),
        (7.25, 1.15, 4.75, "#047857"),
        (10.15, 2.35, 3.65, "#6D28D9"),
        (13.05, 1.55, 4.45, "#0E7490"),
    ]
    for x, y0, y1, c in bars:
        ax.add_patch(patches.Rectangle((x - 0.10, y0), 0.20, y1 - y0, facecolor="#FFFFFF", edgecolor=c, lw=1.5, zorder=2))

    # Messages
    msgs = [
        (1.45, 4.25, 5.00, "1. Chọn số VIN, cấu hình xe & xác nhận đặt cọc 5%", "#B45309", "-"),
        (4.45, 7.15, 4.60, "2. Gửi yêu cầu đặt cọc (CustomerId, InventoryId, PromoId)", "#1D4ED8", "-"),
        (7.35, 12.95, 4.18, "3. Kiểm tra VIN sẵn kho & khóa lạc quan RowVersion (Status = 'Reserved')", "#047857", "-"),
        (12.95, 7.35, 3.78, "4. Xác nhận khóa VIN thành công & tạo bản ghi VehicleOrders (ORD-xxxx)", "#0E7490", "--"),
        (7.35, 10.05, 3.35, "5. Chấm điểm Auto-Priority (0–100đ) & chọn Sales ít tải nhất", "#6D28D9", "-"),
        (10.25, 12.95, 2.95, "6. Lưu PriorityWorkQueue (P1_CRITICAL — SLA 15 phút) & SystemAuditLogs", "#6D28D9", "-"),
        (10.05, 7.35, 2.52, "7. Trả thông tin Cố vấn phụ trách & thời hạn SLA", "#6D28D9", "--"),
        (7.35, 12.95, 2.08, "8. Gọi SP sp_UpgradeCustomerVipTier (+2.500 điểm nâng hạng VIP)", "#047857", "-"),
        (7.15, 4.45, 1.55, "9. Hoàn tất giao dịch ACID & trả dữ liệu Phiếu xác nhận / Hợp đồng A4", "#047857", "--"),
        (4.25, 1.45, 1.05, "10. Hiển thị Mã Hợp đồng, trạng thái khóa VIN & tên Cố vấn tiếp nhận", "#1D4ED8", "--"),
    ]
    for x1, x2, y, txt, col, ls in msgs:
        ax.annotate("", xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle="-|>,head_width=0.26,head_length=0.35", color=col, lw=1.6, linestyle=ls),
                    zorder=5)
        mx = (x1 + x2) / 2
        ax.text(mx, y + 0.13, txt, fontsize=7.8, fontweight="bold", color="#0F172A", ha="center", va="bottom",
                bbox=dict(boxstyle="round,pad=0.10", facecolor="#FFFFFF", edgecolor="none", alpha=0.88), zorder=6)

    # Alt note at bottom
    ax.add_patch(patches.FancyBboxPatch((0.35, 0.14), 13.80, 0.42, boxstyle="round,pad=0,rounding_size=0.06",
                                        facecolor="#FEF2F2", edgecolor="#DC2626", lw=1.1, zorder=3))
    ax.text(7.25, 0.35, "Ngoại lệ [alt]: Nếu bước 3 phát hiện xung đột RowVersion (2 khách đặt trùng cùng 1 số VIN) → Hủy giao dịch an toàn & tự động gợi ý số VIN FIFO kế tiếp.",
            fontsize=8.0, fontweight="bold", color="#991B1B", ha="center", va="center", zorder=4)

    save_both(fig, "fig_06_sequence_vin_sync.png")


if __name__ == "__main__":
    build_bfd()
    build_usecase_general()
    build_autopriority_flow()
    build_sequence()
