"""
Generate 6 additional publication-grade academic PTTKHTTT diagrams (220-240 DPI,
white print-ready background, zero missing glyphs) to complete the full 10-diagram
structured + object-oriented suite required by ThS. Ngo Van Linh's syllabus:
  - fig_dfd_context.png    (2.2.2.1 DFD Muc Ngu Canh)
  - fig_dfd_level0.png     (2.2.2.2 DFD Muc 0)
  - fig_dfd_level1.png     (2.2.2.3 DFD Muc 1 — Phan ra Ban hang/VIN & Auto-Priority)
  - fig_uc_detail.png      (2.3.1.4 Bieu do Use Case Chi tiet 3 Phan he)
  - fig_activity_ops.png   (2.3.2 Bieu do Hoat dong — Dat coc VIN & Auto-Priority AI)
  - fig_class_diagram.png  (2.3.4.4 Bieu do Lop — Class Diagram kien truc 3 tang)
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
IMG_DIR.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.sans-serif"] = ["Segoe UI", "Arial", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def box(ax, x, y, w, h, title, body, fc="#FFFFFF", ec="#1E3A8A", hfc="#1E3A8A", tfs=8.4, bfs=7.3):
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.09",
                                        facecolor=fc, edgecolor=ec, linewidth=1.4, zorder=2))
    hh = min(0.38, h * 0.34)
    ax.add_patch(patches.Rectangle((x, y + h - hh), w, hh, facecolor=hfc, edgecolor=ec, linewidth=1.0, zorder=3))
    ax.text(x + w / 2, y + h - hh / 2, title, color="#FFFFFF", fontsize=tfs, fontweight="bold", ha="center", va="center", zorder=4)
    if body:
        ax.text(x + 0.12, y + h - hh - 0.10, body, color="#111827", fontsize=bfs, ha="left", va="top", linespacing=1.32, zorder=4)


def datastore(ax, x, y, w, h, code, name, color="#047857"):
    ax.plot([x, x + w], [y + h, y + h], color=color, lw=1.6, zorder=3)
    ax.plot([x, x + w], [y, y], color=color, lw=1.6, zorder=3)
    ax.plot([x, x], [y, y + h], color=color, lw=1.6, zorder=3)
    ax.plot([x + 0.55, x + 0.55], [y, y + h], color=color, lw=1.2, zorder=3)
    ax.add_patch(patches.Rectangle((x, y), w, h, facecolor="#ECFDF5", edgecolor="none", zorder=2))
    ax.text(x + 0.27, y + h / 2, code, color=color, fontsize=7.6, fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(x + 0.65, y + h / 2, name, color="#0F172A", fontsize=7.5, fontweight="bold", ha="left", va="center", zorder=4)


def generate_extra_diagrams():
    # 1. DFD CONTEXT DIAGRAM (2.2.2.1)
    fig, ax = plt.subplots(figsize=(14, 6.8), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 6.8)
    ax.axis("off")

    ax.text(7.0, 6.50, "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC NGỮ CẢNH (DFD CONTEXT DIAGRAM)",
            color="#0F172A", fontsize=12.5, fontweight="bold", ha="center")
    ax.text(7.0, 6.20, "Hệ thống Quản lý Showroom Ô tô Điện và Xăng (AutoVerse Vietnam)",
            color="#475569", fontsize=9.2, ha="center")

    # Central Process 0
    c = patches.FancyBboxPatch((4.9, 2.35), 4.2, 2.0, boxstyle="round,pad=0.05,rounding_size=0.45",
                               facecolor="#EFF6FF", edgecolor="#1D4ED8", linewidth=2.2, zorder=3)
    ax.add_patch(c)
    ax.text(7.0, 3.85, "0", color="#1D4ED8", fontsize=13, fontweight="bold", ha="center", zorder=4)
    ax.plot([5.1, 8.9], [3.55, 3.55], color="#1D4ED8", lw=1.2, zorder=4)
    ax.text(7.0, 2.95, "HỆ THỐNG QUẢN LÝ\nSHOWROOM Ô TÔ\nĐIỆN VÀ XĂNG",
            color="#0F172A", fontsize=10.0, fontweight="bold", ha="center", va="center", linespacing=1.35, zorder=4)

    entities = [
        (0.4, 4.75, "KHÁCH HÀNG\n(Web / Di động)", "#B45309", (4.9, 3.95), "Yêu cầu xem xe, đặt cọc VIN,\nlái thử QR, Trade-In, hỏi AI", "Báo giá A4, QR Pass,\nHợp đồng, tư vấn AI"),
        (0.4, 1.05, "CHUYÊN VIÊN SALES\n& MARKETING", "#047857", (4.9, 2.75), "Cập nhật CRM, duyệt Trade-In,\ncheck-in QR, phát hành ưu đãi", "Hàng đợi Auto-Priority SLA,\nKPI & Hoa hồng bán xe"),
        (10.8, 4.75, "BAN GIÁM ĐỐC\n(CEO / DIRECTOR)", "#6D28D9", (9.1, 3.95), "Cấu hình RBAC 18x6, cấp TK,\nphê duyệt Thực thi AI 1 chạm", "Báo cáo BI, CSV, Audit Log,\nChỉ thị AI Quản trị"),
        (10.8, 1.05, "KỸ SƯ 5S & PHÒNG\nTÀI CHÍNH - NHÂN SỰ", "#0E7490", (9.1, 2.75), "Cập nhật Pin SoH, phụ tùng,\ntrạm sạc 350kW, chấm công", "Lệnh xưởng 5S, cảnh báo kho,\nbảng lương & hoa hồng"),
    ]
    for ex, ey, lbl, col, (tx, ty), fin, fout in entities:
        box(ax, ex, ey, 2.8, 1.15, "TÁC NHÂN NGOÀI", lbl, fc="#FFFFFF", ec=col, hfc=col, tfs=7.2, bfs=8.0)
        sx = ex + 2.8 if ex < 7 else ex
        sy_in = ey + 0.72
        sy_out = ey + 0.35
        ax.annotate("", xy=(tx, ty + 0.15), xytext=(sx, sy_in), arrowprops=dict(arrowstyle="->", color=col, lw=1.6))
        ax.annotate("", xy=(sx, sy_out), xytext=(tx, ty - 0.15), arrowprops=dict(arrowstyle="->", color="#475569", lw=1.4, ls="--"))
        mx = (sx + tx) / 2
        ax.text(mx, (sy_in + ty + 0.15) / 2 + 0.25, fin, fontsize=6.9, color=col, fontweight="bold", ha="center", va="center",
                bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=0.7))
        ax.text(mx, (sy_out + ty - 0.15) / 2 - 0.28, fout, fontsize=6.7, color="#334155", ha="center", va="center",
                bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=0.7))

    plt.tight_layout(pad=0.2)
    plt.savefig(IMG_DIR / "fig_dfd_context.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # 2. DFD LEVEL 0 (2.2.2.2)
    fig, ax = plt.subplots(figsize=(14.5, 7.8), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.8)
    ax.axis("off")

    ax.text(7.25, 7.50, "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC 0 (DFD LEVEL 0) — 5 TIẾN TRÌNH & 5 KHO DỮ LIỆU CHÍNH",
            color="#0F172A", fontsize=12.0, fontweight="bold", ha="center")

    procs = [
        (0.4, 5.15, 2.5, 1.55, "1.0 QUẢN LÝ SHOWROOM\n& KHO SỐ KHUNG VIN", "Trưng bày 8 xe, lọc/sort,\ncấu hình Bespoke, tính\nlăn bánh & xuất Báo giá A4", "#B45309"),
        (3.25, 5.15, 2.5, 1.55, "2.0 BÁN HÀNG, CRM\n& ĐẶT CỌC KHÓA VIN", "Đặt lịch lái thử QR, đặt cọc\nkhóa VIN (RowVersion),\nTrade-In & Hợp đồng A4", "#047857"),
        (6.10, 5.15, 2.6, 1.55, "3.0 AUTO-ƯU TIÊN SLA\n& AI QUẢN TRỊ OPS", "Chấm điểm 0-100đ, cân bằng\ntải Auto-Dispatch, AI RAG &\nthực thi Chỉ thị 1 chạm", "#6D28D9"),
        (9.05, 5.15, 2.45, 1.55, "4.0 XƯỞNG 5S, PIN EV\n& TRẠM SẠC 350kW", "Lệnh bảo dưỡng, đo SoH%,\nxuất kho phụ tùng & điều\nphối trụ sạc siêu nhanh", "#0E7490"),
        (11.80, 5.15, 2.35, 1.55, "5.0 BI, LƯƠNG HR,\nRBAC 18x6 & AUDIT", "Thống kê BI, xuất CSV,\nlương hoa hồng, tài khoản\nnhân sự & kiểm toán", "#1D4ED8"),
    ]
    for x, y, w, h, t, b, c in procs:
        box(ax, x, y, w, h, t, b, fc="#F8FAFC", ec=c, hfc=c, tfs=7.3, bfs=6.9)

    stores = [
        (0.4, 2.55, 2.5, 0.55, "D1", "VehicleModels & VIN", "#B45309"),
        (3.25, 2.55, 2.5, 0.55, "D2", "Customers, Leads, Orders", "#047857"),
        (6.10, 2.55, 2.6, 0.55, "D3", "Rules, Queue & AI Ops", "#6D28D9"),
        (9.05, 2.55, 2.45, 0.55, "D4", "Service, Parts & Chargers", "#0E7490"),
        (11.80, 2.55, 2.35, 0.55, "D5", "Employees, RBAC & Audit", "#1D4ED8"),
    ]
    for x, y, w, h, code, name, col in stores:
        datastore(ax, x, y, w, h, code, name, color=col)
        cx = x + w / 2
        ax.annotate("", xy=(cx, y + h), xytext=(cx, 5.15), arrowprops=dict(arrowstyle="<->", color=col, lw=1.6))

    # Cross-process flows
    ax.annotate("", xy=(3.25, 5.95), xytext=(2.90, 5.95), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.5))
    ax.annotate("", xy=(6.10, 5.95), xytext=(5.75, 5.95), arrowprops=dict(arrowstyle="->", color="#6D28D9", lw=1.5))
    ax.annotate("", xy=(8.70, 5.65), xytext=(9.05, 5.65), arrowprops=dict(arrowstyle="->", color="#0E7490", lw=1.5))
    ax.annotate("", xy=(11.80, 5.95), xytext=(8.70, 6.95), arrowprops=dict(arrowstyle="->", color="#1D4ED8", lw=1.3, ls="--"))

    # Bottom External Actors summary strip (pure PTTKHTTT — no SignalR/PWA jargon)
    box(ax, 0.4, 0.45, 13.75, 1.45, "TÁC NHÂN NGOÀI VÀ LUỒNG TRAO ĐỔI DỮ LIỆU VỚI 5 TIẾN TRÌNH CHÍNH",
        "• Khách hàng (Giao diện Web & Di động) <-> Tiến trình 1.0, 2.0, 3.0, 4.0 (Nhận báo giá A4, QR Pass, Tư vấn AI, Trạm sạc)\n"
        "• Chuyên viên Sales & Marketing <-> Tiến trình 2.0, 3.0 (Nhận Hàng đợi SLA, Check-in QR, Lập Hợp đồng A4, Chiến dịch Khuyến mãi)\n"
        "• Kỹ sư 5S & Phòng Tài chính - Nhân sự <-> Tiến trình 4.0, 5.0 (Lệnh xưởng 5S, Tồn kho vật tư, Chấm công & Bảng lương Hoa hồng)\n"
        "• Ban Giám đốc (CEO / Giám đốc Showroom) <-> Tiến trình 3.0, 5.0 (Phê duyệt Chỉ thị AI, Quản lý Tài khoản & Ma trận RBAC 18x6)",
        fc="#F1F5F9", ec="#334155", hfc="#0F172A", tfs=8.0, bfs=7.4)

    plt.tight_layout(pad=0.2)
    plt.savefig(IMG_DIR / "fig_dfd_level0.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # 3. DFD LEVEL 1 (2.2.2.3 — Decomposition of Process 2.0 Sales/VIN & 3.0 Auto-Priority)
    fig, ax = plt.subplots(figsize=(14.5, 7.4), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.4)
    ax.axis("off")

    ax.text(7.25, 7.12, "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC 1 (DFD LEVEL 1) — PHÂN RÃ TIẾN TRÌNH 2.0 BÁN HÀNG & 3.0 AUTO-PRIORITY",
            color="#0F172A", fontsize=11.8, fontweight="bold", ha="center")

    sub = [
        (0.4, 4.65, 2.9, 1.65, "2.1 TIẾP NHẬN YÊU CẦU\n& KHỚP KHÁCH HÀNG", "Nhận đặt cọc VIN / Lái thử QR\n(hỗ trợ cả Khách vãng lai &\nThành viên VIP AutoVerse ID)", "#047857"),
        (3.85, 4.65, 3.0, 1.65, "2.2 KIỂM TRA VIN FIFO\n& TÍNH LĂN BÁNH / VAY", "Kiểm tra Status VIN, khóa\nRowVersion, tính 0% EV tax,\náp Voucher & lịch trả góp", "#B45309"),
        (7.40, 4.65, 3.1, 1.65, "3.1 CHẤM ĐIỂM AUTO-PRIORITY\n& PHÂN TẦNG SLA (0-100đ)", "Đọc 6 luật AutomationRules,\ntính điểm VIP+Deal+Intent,\ngán P1(15p)/P2(45p)/P3(120p)", "#6D28D9"),
        (11.05, 4.65, 3.05, 1.65, "3.2 PHÂN CÔNG NHÂN SỰ\n& ĐỒNG BỘ TRẠNG THÁI", "Chọn Sales/Director tải thấp\nnhất, ghi PriorityWorkQueue &\nAuditLog, cập nhật kho VIN", "#1D4ED8"),
    ]
    for x, y, w, h, t, b, c in sub:
        box(ax, x, y, w, h, t, b, fc="#FFFFFF", ec=c, hfc=c, tfs=7.4, bfs=7.0)

    for x1, x2 in [(3.30, 3.85), (6.85, 7.40), (10.50, 11.05)]:
        ax.annotate("", xy=(x2, 5.45), xytext=(x1, 5.45), arrowprops=dict(arrowstyle="->", color="#1E293B", lw=1.8))

    # Second row: 2.3 Contract & 3.3 AI Executive Execution
    box(ax, 1.4, 2.15, 4.8, 1.55, "2.3 PHÊ DUYỆT TRADE-IN, LẬP HỢP ĐỒNG A4 & TÍNH HOA HỒNG",
        "• Cập nhật VehicleOrders (Deposited -> ContractSigned -> Delivered)\n"
        "• Chuyển VehicleInventory.Status = 'Sold', tính hoa hồng % theo Role\n"
        "• Gọi SP sp_UpgradeCustomerVipTier tự nâng hạng Silver/Gold/Platinum",
        fc="#ECFDF5", ec="#047857", hfc="#065F46", tfs=7.6, bfs=7.2)

    box(ax, 7.4, 2.15, 6.2, 1.55, "3.3 AI QUẢN TRỊ PHÂN TÍCH ĐIỂM NGHẼN & THỰC THI TỰ ĐỘNG 1 CHẠM",
        "• Quét PriorityWorkQueue quá hạn -> tự động leo thang (Escalated)\n"
        "• Quét PartsInventory <= LowStockThreshold -> sinh AI-OPS-02 (AUTO_RESTOCK_PARTS)\n"
        "• Lãnh đạo bấm 'Phê duyệt & Thực thi AI' -> cập nhật DB & ghi SystemAuditLogs",
        fc="#F5F3FF", ec="#6D28D9", hfc="#5B21B6", tfs=7.6, bfs=7.2)

    ax.annotate("", xy=(3.8, 3.70), xytext=(5.35, 4.65), arrowprops=dict(arrowstyle="->", color="#047857", lw=1.6))
    ax.annotate("", xy=(10.5, 3.70), xytext=(12.5, 4.65), arrowprops=dict(arrowstyle="->", color="#6D28D9", lw=1.6))

    # Bottom Data Stores
    datastore(ax, 0.4, 0.55, 3.1, 0.65, "D1", "VehicleInventory (VIN)", "#B45309")
    datastore(ax, 3.85, 0.55, 3.2, 0.65, "D2", "VehicleOrders & Leads", "#047857")
    datastore(ax, 7.40, 0.55, 3.2, 0.65, "D3", "PriorityWorkQueue & AI", "#6D28D9")
    datastore(ax, 10.95, 0.55, 3.15, 0.65, "D5", "Employees & AuditLogs", "#1D4ED8")

    plt.tight_layout(pad=0.2)
    plt.savefig(IMG_DIR / "fig_dfd_level1.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # 4. USE CASE DETAIL DIAGRAM (2.3.1.4 — 3 Subsystems with <<include>> & <<extend>>)
    fig, ax = plt.subplots(figsize=(14.5, 7.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    ax.text(7.25, 6.90, "BIỂU ĐỒ USE CASE CHI TIẾT THEO 3 PHÂN HỆ NGHIỆP VỤ (<<include>> & <<extend>>)",
            color="#0F172A", fontsize=12.0, fontweight="bold", ha="center")

    panels = [
        (0.35, 0.55, 4.35, 5.95, "PHÂN HỆ A: SHOWROOM & KHÁCH HÀNG", "#B45309", "#FFFBEB", [
            "UC-A1: Xem, Tìm kiếm & Lọc 8 Xe",
            "UC-A2: So sánh 3 Xe & TCO 5 Năm",
            "UC-A3: Cấu hình Bespoke & Tính Lăn bánh",
            "  <<extend>> Xuất Phiếu Báo giá A4",
            "UC-A4: Đặt cọc Khóa số VIN Online",
            "  <<include>> Đăng nhập AutoVerse ID",
            "  <<extend>> Áp mã Voucher & Trả góp",
            "UC-A5: Đặt lịch Lái thử Riêng (QR Pass)",
            "UC-A6: Chat AI Concierge & Thu cũ Trade-In",
        ]),
        (5.05, 0.55, 4.40, 5.95, "PHÂN HỆ B: AUTO-PRIORITY & AI QUẢN TRỊ", "#6D28D9", "#F5F3FF", [
            "UC-B1: Chấm điểm Auto-Priority (0-100đ)",
            "  <<include>> Đọc Luật AutomationRules",
            "UC-B2: Tự động Phân bổ Tải (Auto-Dispatch)",
            "UC-B3: Tự động Leo thang SLA Quá hạn",
            "UC-B4: Hỏi đáp AI Executive Copilot",
            "UC-B5: Phê duyệt & Thực thi Chỉ thị AI",
            "  <<extend>> Tự động nhập +15 Phụ tùng",
            "  <<extend>> Đẩy hồ sơ VIP lên đỉnh P1",
            "UC-B6: Giám sát Nhật ký Hội thoại AI",
        ]),
        (9.80, 0.55, 4.35, 5.95, "PHÂN HỆ C: DMS, XƯỞNG 5S & RBAC 18x6", "#1D4ED8", "#EFF6FF", [
            "UC-C1: Quản lý Kho VIN & Trạng thái",
            "UC-C2: Quét QR Check-in & Duyệt Trade-In",
            "UC-C3: Lập & In Hợp đồng Mua bán A4",
            "UC-C4: Lệnh Xưởng 5S, Pin SoH & Sạc 350kW",
            "UC-C5: Chấm công & Bảng lương Hoa hồng",
            "UC-C6: Quản lý Tài khoản Nhân sự & Role",
            "UC-C7: Cấu hình Ma trận RBAC (Xem/Sửa)",
            "  <<include>> Kiểm tra Quyền Super Admin",
            "  <<include>> Ghi vết SystemAuditLogs",
        ]),
    ]
    for x, y, w, h, title, col, fc, items in panels:
        box(ax, x, y, w, h, title, "", fc=fc, ec=col, hfc=col, tfs=8.0)
        for i, txt in enumerate(items):
            iy = y + h - 0.72 - i * 0.56
            is_rel = txt.startswith("  <<")
            r = patches.FancyBboxPatch((x + (0.45 if is_rel else 0.22), iy - 0.18), w - (0.68 if is_rel else 0.44), 0.40,
                                       boxstyle="round,pad=0.02,rounding_size=0.18",
                                       facecolor="#FFFFFF" if not is_rel else "#FEF3C7",
                                       edgecolor=col if not is_rel else "#D97706",
                                       linewidth=1.1, linestyle="--" if is_rel else "-", zorder=4)
            ax.add_patch(r)
            ax.text(x + w / 2 + (0.10 if is_rel else 0), iy + 0.02, txt.strip(), color="#0F172A",
                    fontsize=7.3 if not is_rel else 6.8, fontweight="bold" if not is_rel else "normal",
                    ha="center", va="center", zorder=5)

    plt.tight_layout(pad=0.2)
    plt.savefig(IMG_DIR / "fig_uc_detail.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # 5. ACTIVITY DIAGRAM (2.3.2 — Swimlane Activity: VIN Deposit + Auto-Priority + AI Ops)
    fig, ax = plt.subplots(figsize=(14.5, 7.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    ax.text(7.25, 6.92, "BIỂU ĐỒ HOẠT ĐỘNG (ACTIVITY DIAGRAM) — ĐẶT CỌC KHÓA VIN, AUTO-PRIORITY & CHỐT HỢP ĐỒNG A4",
            color="#0F172A", fontsize=11.5, fontweight="bold", ha="center")

    lanes = [
        (0.3, 4.75, 13.9, 1.85, "LÀN 1: KHÁCH HÀNG (GIAO DIỆN WEB / DI ĐỘNG)", "#FFFBEB", "#B45309"),
        (0.3, 2.60, 13.9, 2.00, "LÀN 2: HỆ THỐNG XỬ LÝ NGHIỆP VỤ (AUTO-PRIORITY & CƠ SỞ DỮ LIỆU 28 BẢNG)", "#F5F3FF", "#6D28D9"),
        (0.3, 0.45, 13.9, 2.00, "LÀN 3: NHÂN VIÊN SALES / GIÁM ĐỐC SHOWROOM (CỔNG QUẢN TRỊ SHOWROOM)", "#EFF6FF", "#1D4ED8"),
    ]
    for x, y, w, h, title, fc, ec in lanes:
        ax.add_patch(patches.Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=1.4, zorder=1))
        ax.text(x + 0.15, y + h - 0.22, title, color=ec, fontsize=8.0, fontweight="bold", ha="left", va="center", zorder=2)

    def act(x, y, w, h, txt, col):
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.18",
                                            facecolor="#FFFFFF", edgecolor=col, lw=1.4, zorder=3))
        ax.text(x + w / 2, y + h / 2, txt, color="#0F172A", fontsize=7.4, fontweight="bold", ha="center", va="center", zorder=4)

    # Start dot
    ax.scatter([0.75], [5.45], s=120, color="#0F172A", zorder=5)
    act(1.15, 5.05, 2.4, 0.80, "1. Chọn xe, Cấu hình\nMàu & Số VIN FIFO", "#B45309")
    act(4.05, 5.05, 2.5, 0.80, "2. Tính lăn bánh Tỉnh,\nÁp Voucher & Đặt cọc", "#B45309")
    act(11.3, 5.05, 2.55, 0.80, "8. Nhận Mã Đơn, QR &\nTheo dõi Hồ sơ Cá nhân", "#B45309")

    act(3.80, 3.05, 2.9, 0.90, "3. Kiểm tra VIN sẵn kho?\n[Hết/Trùng -> Thông báo]", "#6D28D9")
    act(7.20, 3.05, 3.1, 0.90, "4. Khóa VIN (RowVersion),\nChấm điểm Auto-Priority P1", "#6D28D9")
    act(10.80, 3.05, 3.0, 0.90, "5. Phân công Sales ít việc &\nCập nhật Hàng đợi SLA", "#6D28D9")

    act(4.10, 0.85, 3.3, 0.90, "6. Tiếp nhận tác vụ P1 (SLA 15p)\n& Xuất Hợp đồng Mua bán A4", "#1D4ED8")
    act(8.20, 0.85, 3.6, 0.90, "7. Ký HĐ, Bàn giao xe (VIN=Sold),\nTự tính Hoa hồng & Nâng hạng VIP", "#1D4ED8")
    ax.scatter([12.5], [1.30], s=160, facecolors="#FFFFFF", edgecolors="#0F172A", linewidths=2.2, zorder=5)
    ax.scatter([12.5], [1.30], s=60, color="#0F172A", zorder=6)

    arrows = [
        ((0.85, 5.45), (1.15, 5.45)),
        ((3.55, 5.45), (4.05, 5.45)),
        ((5.30, 5.05), (5.30, 3.95)),
        ((6.70, 3.50), (7.20, 3.50)),
        ((10.30, 3.50), (10.80, 3.50)),
        ((12.30, 3.95), (12.30, 5.05)),
        ((12.30, 3.05), (5.75, 1.75)),
        ((7.40, 1.30), (8.20, 1.30)),
        ((11.80, 1.30), (12.38, 1.30)),
    ]
    for p1, p2 in arrows:
        ax.annotate("", xy=p2, xytext=p1, arrowprops=dict(arrowstyle="->", color="#1E293B", lw=1.6))

    plt.tight_layout(pad=0.2)
    plt.savefig(IMG_DIR / "fig_activity_ops.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # 6. CLASS DIAGRAM (2.3.4.4)
    fig, ax = plt.subplots(figsize=(15.0, 8.2), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 15.0)
    ax.set_ylim(0, 8.2)
    ax.axis("off")

    ax.text(7.50, 7.90, "BIỂU ĐỒ LỚP CHI TIẾT (UML CLASS DIAGRAM) — HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG",
            color="#0F172A", fontsize=11.8, fontweight="bold", ha="center")

    def uml_class(x, y, w, h, name, attrs, methods, col):
        ax.add_patch(patches.Rectangle((x, y), w, h, facecolor="#FFFFFF", edgecolor=col, lw=1.5, zorder=2))
        hh = 0.36
        ax.add_patch(patches.Rectangle((x, y + h - hh), w, hh, facecolor=col, edgecolor=col, lw=1.0, zorder=3))
        ax.text(x + w / 2, y + h - hh / 2, name, color="#FFFFFF", fontsize=7.8, fontweight="bold", ha="center", va="center", zorder=4)
        mid_y = y + (h - hh) * 0.45
        ax.plot([x, x + w], [mid_y, mid_y], color=col, lw=1.0, zorder=3)
        ax.text(x + 0.08, y + h - hh - 0.08, attrs, color="#1F2937", fontsize=6.6, ha="left", va="top", linespacing=1.28, zorder=4)
        ax.text(x + 0.08, mid_y - 0.08, methods, color="#0F172A", fontsize=6.6, ha="left", va="top", linespacing=1.28, zorder=4)

    uml_class(0.3, 5.15, 3.25, 2.35, "VehicleModel",
              "- ModelId: int\n- ModelCode, Name: string\n- FuelType: EV|Hybrid|Petrol\n- BasePrice: decimal\n- Horsepower, RangeKm: int",
              "+ GetAvailableVins(): List\n+ CalcTco5Years(km): TcoDto\n+ GetAutoPriorityScore(): int", "#B45309")

    uml_class(4.05, 5.15, 3.25, 2.35, "VehicleInventoryItem",
              "- InventoryId: int\n- VinNumber: string\n- CostPrice, SellingPrice: dec\n- Status: Display|Reserved|Sold\n- BatterySoHPercent: decimal?",
              "+ ReserveVin(): bool\n+ MarkSold(): void\n+ IsFifoPreferred(): bool", "#B45309")

    uml_class(7.80, 5.15, 3.30, 2.35, "VehicleOrder",
              "- OrderId: int | OrderCode: str\n- TotalOnRoadPrice: decimal\n- DepositAmount: decimal\n- PaymentType: Full|Installment\n- RowVersion: byte[]",
              "+ CalcOnRoadPrice(region): dec\n+ CalcMonthlyLoan(m, r): dec\n+ CalcCommission(rate): dec", "#047857")

    uml_class(11.55, 5.15, 3.15, 2.35, "Customer",
              "- CustomerId: int\n- FullName, Email, Phone: str\n- PasswordHash: string\n- VipTier: Silver|Gold|Plat\n- LoyaltyPoints: int",
              "+ AddLoyaltyPoints(pts): void\n+ UpgradeVipTier(): string\n+ GetGarageSummary(): Dto", "#047857")

    uml_class(0.3, 2.40, 3.25, 2.25, "Employee & Role",
              "- EmployeeId, RoleId: int\n- FullName, Email: string\n- BaseMonthlySalary: decimal\n- CommissionRatePercent: dec\n- IsActive: bool",
              "+ HasPermission(code, edit): bool\n+ CalcMonthlyPayroll(): decimal\n+ CheckInOut(): Attendance", "#1D4ED8")

    uml_class(4.05, 2.40, 3.35, 2.25, "AutonomousOpsService",
              "- dataContext: ShowroomDataContext\n- Rules: List<AutomationRule>\n- Queue: PriorityWorkQueue",
              "+ ComputePriorityProfile(): tuple\n+ SelectOptimalAssignee()\n+ RunAutonomousOptimization()\n+ ExecuteAiDirective(id)", "#6D28D9")

    uml_class(7.85, 2.40, 3.25, 2.25, "AiAdvisorService",
              "- dataContext: ShowroomDataContext\n- KnowledgeBase: List<Vehicle>\n- History: List<AiConversation>",
              "+ AdviseCustomer(req, custId)\n+ AdviseExecutive(q, role)\n+ SummarizeShowroomMetrics()", "#6D28D9")

    uml_class(11.55, 2.40, 3.15, 2.25, "ServiceAppointment",
              "- ServiceId: int\n- PlateOrVin, FuelType: string\n- BatteryHealthSoH: decimal?\n- LaborCost, PartsCost: dec\n- Status: Booked..Completed",
              "+ AddUsedPart(partId, qty)\n+ CompleteService(): void\n+ CheckLowStockAlert(): bool", "#0E7490")

    uml_class(0.3, 0.35, 14.4, 1.55, "ShowroomDataContext (Tầng Truy xuất Dữ liệu — 28 Bảng Chuẩn 3NF)  &  NotificationManager (Đồng bộ Trạng thái)",
              "- Showrooms, Departments, Roles, Features, RolePermissions, Employees, Attendances, SystemAuditLogs, Brands, VehicleModels, VehicleInventory,\n"
              "  Customers, SalesLeads, TestDriveBookings, TradeInRequests, Promotions, VehicleOrders, ChargingStations, PartsInventory, ServiceAppointments, AutomationRules, PriorityWorkQueue, AiManagementInsights",
              "+ SaveChanges(): int   |   + BeginTransaction()   |   + NotifyStateChanged(event)   |   + CheckStaffPermission(user, featureCode, requireEdit)", "#0F172A")

    # Associations
    ax.annotate("", xy=(4.05, 6.30), xytext=(3.55, 6.30), arrowprops=dict(arrowstyle="->", color="#B45309", lw=1.6))
    ax.annotate("", xy=(7.80, 6.30), xytext=(7.30, 6.30), arrowprops=dict(arrowstyle="->", color="#047857", lw=1.6))
    ax.annotate("", xy=(11.10, 6.30), xytext=(11.55, 6.30), arrowprops=dict(arrowstyle="->", color="#047857", lw=1.6))
    ax.annotate("", xy=(4.05, 3.50), xytext=(3.55, 3.50), arrowprops=dict(arrowstyle="<->", color="#6D28D9", lw=1.5))
    ax.annotate("", xy=(7.85, 3.50), xytext=(7.40, 3.50), arrowprops=dict(arrowstyle="<->", color="#6D28D9", lw=1.5))
    ax.annotate("", xy=(13.10, 5.15), xytext=(13.10, 4.65), arrowprops=dict(arrowstyle="->", color="#0E7490", lw=1.5))
    for cx in [1.9, 5.7, 9.5, 13.1]:
        ax.annotate("", xy=(cx, 1.90), xytext=(cx, 2.40), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.3, ls="--"))

    plt.tight_layout(pad=0.2)
    plt.savefig(IMG_DIR / "fig_class_diagram.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    # 7. CLEAN 3-TIER LOGICAL ARCHITECTURE DIAGRAM (replaces old Code Map fig_05)
    fig, ax = plt.subplots(figsize=(14.5, 7.6), dpi=220)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(7.25, 7.30, "MÔ HÌNH KIẾN TRÚC THIẾT KẾ 3 TẦNG LOGIC — HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG",
            color="#0F172A", fontsize=11.8, fontweight="bold", ha="center")
    ax.text(7.25, 6.98, "Tách biệt độc lập Tầng Giao diện (Presentation) — Tầng Nghiệp vụ (Business Logic) — Tầng Dữ liệu 28 Bảng 3NF (Data Access)",
            color="#475569", fontsize=8.8, style="italic", ha="center")

    # Tier 1: Presentation
    ax.add_patch(patches.FancyBboxPatch((0.35, 5.10), 13.8, 1.65, boxstyle="round,pad=0.04,rounding_size=0.14",
                                        facecolor="#FFFBEB", edgecolor="#B45309", lw=1.6, zorder=1))
    ax.text(0.55, 6.53, "TẦNG 1: TẦNG GIAO DIỆN NGƯỜI DÙNG (PRESENTATION LAYER — BẢN MẪU GIAO DIỆN HTML MINH HỌA)",
            color="#92400E", fontsize=8.4, fontweight="bold", ha="left", va="center", zorder=2)
    box(ax, 0.55, 5.25, 4.25, 1.08, "Giao diện Web Khách hàng (Mẫu HTML)",
        "Trang chủ Showroom, Danh mục 8 xe EV/Xăng,\nCấu hình theo tỉnh, Báo giá A4, TCO 5 năm, AI tư vấn", fc="#FFFFFF", ec="#B45309", hfc="#B45309", tfs=7.6, bfs=6.9)
    box(ax, 5.10, 5.25, 4.25, 1.08, "Giao diện Di động Khách hàng (Mẫu HTML)",
        "Tra cứu xe trên điện thoại, Ví thẻ QR Pass lái thử,\nĐặt lịch xưởng 5S, Trạm sạc EV & Hỏi đáp AI", fc="#FFFFFF", ec="#B45309", hfc="#B45309", tfs=7.6, bfs=6.9)
    box(ax, 9.65, 5.25, 4.30, 1.08, "Cổng Quản trị Showroom Nội bộ (DMS/ERP)",
        "Executive BI, Hàng đợi Auto-Ưu tiên SLA, AI Quản trị,\nKho VIN, CRM, Hợp đồng A4, Xưởng 5S, HR & RBAC 18x6", fc="#FFFFFF", ec="#B45309", hfc="#B45309", tfs=7.6, bfs=6.9)

    # Tier 2: Business Logic
    ax.add_patch(patches.FancyBboxPatch((0.35, 2.75), 13.8, 1.95, boxstyle="round,pad=0.04,rounding_size=0.14",
                                        facecolor="#F5F3FF", edgecolor="#6D28D9", lw=1.6, zorder=1))
    ax.text(0.55, 4.48, "TẦNG 2: TẦNG XỬ LÝ NGHIỆP VỤ (BUSINESS LOGIC LAYER — 6 KHỐI DỊCH VỤ CỐT LÕI)",
            color="#5B21B6", fontsize=8.4, fontweight="bold", ha="left", va="center", zorder=2)
    b_mods = [
        (0.55, "Nghiệp vụ Showroom\n& Định giá Lăn bánh", "8 mẫu xe, FIFO VIN,\nthuế 0% EV, TCO 5 năm"),
        (2.85, "Nghiệp vụ Bán hàng\n& Khóa VIN Chống trùng", "Đặt cọc 5%, RowVersion,\nTrade-In, Hợp đồng A4"),
        (5.15, "Cơ chế Auto-Ưu tiên\nSLA (0-100đ)", "6 luật AutomationRules,\nphân tầng P1-P4, Auto-Dispatch"),
        (7.45, "AI Hỗ trợ Tư vấn\n& Quản trị", "Gợi ý xe theo ngân sách,\n4 chỉ thị AI tối ưu kho/SLA"),
        (9.75, "Hậu mãi Xưởng 5S\n& Trạm sạc EV", "Đo Pin SoH%, cảnh báo\nphụ tùng, điều phối sạc"),
        (12.05, "Bảo mật RBAC 2 Cấp\n& Kiểm toán", "18x6 quyền Xem/Sửa,\nẩn giá vốn, Audit Logs"),
    ]
    for bx, bt, bb in b_mods:
        box(ax, bx, 2.92, 2.12, 1.32, bt, bb, fc="#FFFFFF", ec="#6D28D9", hfc="#6D28D9", tfs=6.9, bfs=6.5)

    # Tier 3: Data Layer (28 tables 3NF)
    ax.add_patch(patches.FancyBboxPatch((0.35, 0.35), 13.8, 2.00, boxstyle="round,pad=0.04,rounding_size=0.14",
                                        facecolor="#EFF6FF", edgecolor="#1D4ED8", lw=1.6, zorder=1))
    ax.text(0.55, 2.13, "TẦNG 3: TẦNG CƠ SỞ DỮ LIỆU QUAN HỆ (DATA LAYER — 28 BẢNG CHUẨN 3NF TRÊN SQL SERVER)",
            color="#1E3A8A", fontsize=8.4, fontweight="bold", ha="left", va="center", zorder=2)
    d_mods = [
        (0.55, "Phân hệ 1 (8 bảng)", "Showrooms, Departments,\nRoles, Features, RBAC,\nEmployees, AuditLogs"),
        (3.30, "Phân hệ 2 (5 bảng)", "Brands, Categories,\nVehicleModels, Trims,\nVehicleInventory (VIN)"),
        (6.05, "Phân hệ 3 (6 bảng)", "Customers, SalesLeads,\nTestDrives, TradeIn,\nPromotions, Orders"),
        (8.80, "Phân hệ 4 (4 bảng)", "ChargingStations,\nPartsInventory, Service,\nServiceOrderParts"),
        (11.55, "Phân hệ 5 (5 bảng)", "AutomationRules, Queue,\nAiInsights, AiChats,\nSystemSettings"),
    ]
    for dx, dt, db in d_mods:
        box(ax, dx, 0.52, 2.58, 1.38, dt, db, fc="#FFFFFF", ec="#1D4ED8", hfc="#1E3A8A", tfs=7.4, bfs=6.8)

    # Vertical bidirectional arrows between tiers
    for ax_x in [2.6, 7.25, 11.8]:
        ax.annotate("", xy=(ax_x, 4.70), xytext=(ax_x, 5.10), arrowprops=dict(arrowstyle="<->", color="#334155", lw=1.8))
        ax.annotate("", xy=(ax_x, 2.35), xytext=(ax_x, 2.75), arrowprops=dict(arrowstyle="<->", color="#1E3A8A", lw=1.8))

    plt.tight_layout(pad=0.2)
    plt.savefig(IMG_DIR / "fig_05_system_architecture_codemap.png", dpi=220, facecolor="#FFFFFF")
    plt.close()

    print("EXTRA_7_PURE_PTTK_DIAGRAMS_OK")


if __name__ == "__main__":
    generate_extra_diagrams()
