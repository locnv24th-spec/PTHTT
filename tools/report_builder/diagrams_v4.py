"""
Strict-Grader Edition of Chapter 2 Structured & Object-Oriented Diagrams (v5):
  - fig_dfd_context.png    (2.2.2.1 DFD Context — pure PTTKHTTT)
  - fig_dfd_level0.png     (2.2.2.2 DFD Level 0 — 4 real External Entities + 5 Processes + 5 Data Stores, zero stray lines!)
  - fig_dfd_level1.png     (2.2.2.3 DFD Level 1 — full arrows connecting processes <-> D1, D2, D3, D5, zero dots/English!)
  - fig_uc_detail.png      (2.3.1.4 Use Case Detail — real stick-figure Actors, true UML Ovals, dashed <<include>>/<<extend>> arrows, 100% aligned with UC-A1..A6, UC-B1..B2, UC-C1..C4!)
  - fig_activity_ops.png   (2.3.2 Activity Diagram — true UML Decision Diamond <> with [Hợp lệ] & [Trùng/Hết VIN] guard branches!)
  - fig_class_diagram.png  (2.3.4.4 Class Diagram — separates Employee and Role (3NF!), explicit UML 1 / 0..* multiplicities, lists all 28/28 tables in ShowroomDataContext!)
  - fig_05_system_architecture_codemap.png (2.4.3 Clean 3-Tier Logical Architecture)
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
BAK_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\3d07d984-d138-4128-ae3e-445b11e8600f\scratch\report_staging\images")
IMG_DIR.mkdir(parents=True, exist_ok=True)
BAK_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.sans-serif"] = ["Arial", "Segoe UI", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def save_both(fig, filename: str, dpi: int = 230):
    out = IMG_DIR / filename
    bak = BAK_DIR / filename
    fig.savefig(out, dpi=dpi, bbox_inches="tight", facecolor="#FFFFFF")
    bak.write_bytes(out.read_bytes())
    plt.close(fig)
    print(f"SAVED_DIAG: {filename} ({out.stat().st_size} bytes)")


def box(ax, x, y, w, h, title, body, fc="#FFFFFF", ec="#1E3A8A", hfc="#1E3A8A", tfs=8.2, bfs=7.3):
    ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.0,rounding_size=0.09",
                                        facecolor=fc, edgecolor=ec, linewidth=1.4, zorder=2))
    hh = min(0.38, h * 0.35)
    ax.add_patch(patches.FancyBboxPatch((x, y + h - hh), w, hh, boxstyle="round,pad=0.0,rounding_size=0.08",
                                        facecolor=hfc, edgecolor=ec, linewidth=1.0, zorder=3))
    ax.add_patch(patches.Rectangle((x, y + h - hh), w, 0.09, facecolor=hfc, edgecolor="none", zorder=3))
    ax.text(x + w / 2, y + h - hh / 2, title, color="#FFFFFF", fontsize=tfs, fontweight="bold", ha="center", va="center", zorder=4)
    if body:
        ax.text(x + 0.11, y + h - hh - 0.09, body, color="#0F172A", fontsize=bfs, ha="left", va="top", linespacing=1.34, zorder=4)


def datastore(ax, x, y, w, h, code, name, color="#047857"):
    ax.add_patch(patches.Rectangle((x, y), w, h, facecolor="#F0FDF4", edgecolor="none", zorder=2))
    ax.plot([x, x + w], [y + h, y + h], color=color, lw=1.7, zorder=3)
    ax.plot([x, x + w], [y, y], color=color, lw=1.7, zorder=3)
    ax.plot([x, x], [y, y + h], color=color, lw=1.7, zorder=3)
    ax.plot([x + 0.50, x + 0.50], [y, y + h], color=color, lw=1.2, zorder=3)
    ax.text(x + 0.25, y + h / 2, code, color=color, fontsize=7.6, fontweight="bold", ha="center", va="center", zorder=4)
    ax.text(x + 0.58, y + h / 2, name, color="#0F172A", fontsize=7.4, fontweight="bold", ha="left", va="center", zorder=4)


def stick_actor(ax, x, y, label, col="#1E3A8A"):
    ax.add_patch(patches.Circle((x, y + 0.30), 0.12, facecolor="#FFFFFF", edgecolor=col, lw=1.7, zorder=5))
    ax.plot([x, x], [y + 0.18, y - 0.12], color=col, lw=1.7, zorder=5)
    ax.plot([x - 0.19, x + 0.19], [y + 0.07, y + 0.07], color=col, lw=1.7, zorder=5)
    ax.plot([x, x - 0.15], [y - 0.12, y - 0.34], color=col, lw=1.7, zorder=5)
    ax.plot([x, x + 0.15], [y - 0.12, y - 0.34], color=col, lw=1.7, zorder=5)
    ax.text(x, y - 0.44, label, fontsize=7.5, fontweight="bold", color="#0F172A", ha="center", va="top", zorder=6)


def generate_all():
    # ==================== 1. DFD CONTEXT DIAGRAM (2.2.2.1) ====================
    fig, ax = plt.subplots(figsize=(14.0, 6.8), dpi=230)
    fig.patch.set_facecolor("#FFFFFF"); ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.0); ax.set_ylim(0, 6.8); ax.axis("off")

    ax.text(7.0, 6.50, "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC NGỮ CẢNH (DFD CONTEXT DIAGRAM)",
            color="#0F172A", fontsize=12.8, fontweight="bold", ha="center")
    ax.text(7.0, 6.18, "Hệ thống Quản lý Showroom Ô tô Điện và Xăng — Tiến trình Trung tâm (0) và 4 Nhóm Tác nhân ngoài",
            color="#475569", fontsize=9.0, ha="center")

    c = patches.FancyBboxPatch((4.9, 2.30), 4.2, 2.05, boxstyle="round,pad=0.0,rounding_size=0.40",
                               facecolor="#EFF6FF", edgecolor="#1D4ED8", linewidth=2.2, zorder=3)
    ax.add_patch(c)
    ax.text(7.0, 3.92, "0", color="#1D4ED8", fontsize=13.5, fontweight="bold", ha="center", va="center", zorder=4)
    ax.plot([5.05, 8.95], [3.62, 3.62], color="#1D4ED8", lw=1.3, zorder=4)
    ax.text(7.0, 2.95, "HỆ THỐNG QUẢN LÝ\nSHOWROOM Ô TÔ\nĐIỆN VÀ XĂNG",
            color="#0F172A", fontsize=10.2, fontweight="bold", ha="center", va="center", linespacing=1.35, zorder=4)

    entities = [
        (0.35, 4.70, "KHÁCH HÀNG\n(Giao diện Web & Di động)", "#B45309", (4.90, 3.95),
         "Yêu cầu tra cứu xe, đặt cọc VIN,\nlái thử QR, Trade-In, hỏi AI", "Phiếu báo giá A4, Thẻ QR Pass,\nHợp đồng, gợi ý tư vấn AI"),
        (0.35, 0.95, "CHUYÊN VIÊN SALES\n& MARKETING", "#047857", (4.90, 2.75),
         "Cập nhật CRM, duyệt Trade-In,\ncheck-in QR, phát hành ưu đãi", "Hàng đợi Auto-Priority SLA,\ndoanh số & hoa hồng bán xe"),
        (10.85, 4.70, "BAN GIÁM ĐỐC\n(CEO / GIÁM ĐỐC SR)", "#6D28D9", (9.10, 3.95),
         "Cấu hình RBAC 18×6, cấp TK,\nphê duyệt thực thi Chỉ thị AI", "Báo cáo BI, Nhật ký kiểm toán,\n4 Chỉ thị đề xuất AI Quản trị"),
        (10.85, 0.95, "KỸ SƯ XƯỞNG 5S &\nTÀI CHÍNH – NHÂN SỰ", "#0E7490", (9.10, 2.75),
         "Cập nhật Pin SoH%, phụ tùng,\ntrạm sạc 350kW, chấm công", "Lệnh xưởng 5S, cảnh báo tồn kho,\nbảng lương & hoa hồng"),
    ]
    for ex, ey, lbl, col, (tx, ty), fin, fout in entities:
        box(ax, ex, ey, 2.80, 1.18, "TÁC NHÂN NGOÀI", lbl, fc="#FFFFFF", ec=col, hfc=col, tfs=7.4, bfs=7.9)
        sx = ex + 2.80 if ex < 7 else ex
        sy_in, sy_out = ey + 0.74, ey + 0.34
        ax.annotate("", xy=(tx, ty + 0.14), xytext=(sx, sy_in), arrowprops=dict(arrowstyle="-|>,head_width=0.25", color=col, lw=1.6))
        ax.annotate("", xy=(sx, sy_out), xytext=(tx, ty - 0.14), arrowprops=dict(arrowstyle="-|>,head_width=0.25", color="#475569", lw=1.4, ls="--"))
        mx = (sx + tx) / 2
        ax.text(mx, (sy_in + ty + 0.14) / 2 + 0.28, fin, fontsize=7.0, color=col, fontweight="bold", ha="center", va="center",
                bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=0.8))
        ax.text(mx, (sy_out + ty - 0.14) / 2 - 0.30, fout, fontsize=6.9, color="#334155", ha="center", va="center",
                bbox=dict(facecolor="#FFFFFF", edgecolor="none", pad=0.8))

    save_both(fig, "fig_dfd_context.png")

    # ==================== 2. DFD LEVEL 0 (2.2.2.2 — TRUE GANE & SARSON WITH 4 EXTERNAL ENTITIES!) ====================
    fig, ax = plt.subplots(figsize=(14.6, 8.0), dpi=230)
    fig.patch.set_facecolor("#FFFFFF"); ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.6); ax.set_ylim(0, 8.0); ax.axis("off")

    ax.text(7.30, 7.72, "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC 0 (DFD LEVEL 0) — CÂN BẰNG 4 TÁC NHÂN NGOÀI, 5 TIẾN TRÌNH & 5 KHO DỮ LIỆU",
            color="#0F172A", fontsize=11.6, fontweight="bold", ha="center")

    # Top row: 4 External Entities (Gane & Sarson rectangles!)
    ext_actors = [
        (0.40, 6.42, 3.05, 0.88, "TÁC NHÂN NGOÀI", "KHÁCH HÀNG (Web / Di động)", "#B45309"),
        (3.95, 6.42, 3.10, 0.88, "TÁC NHÂN NGOÀI", "CHUYÊN VIÊN SALES & MKT", "#047857"),
        (7.55, 6.42, 3.10, 0.88, "TÁC NHÂN NGOÀI", "KỸ SƯ 5S & TÀI CHÍNH – HR", "#0E7490"),
        (11.15, 6.42, 3.05, 0.88, "TÁC NHÂN NGOÀI", "BAN GIÁM ĐỐC (CEO / GĐ SR)", "#6D28D9"),
    ]
    for x, y, w, h, t, b, c in ext_actors:
        box(ax, x, y, w, h, t, b, fc="#FFFFFF", ec=c, hfc=c, tfs=7.2, bfs=7.8)

    # Middle row: 5 Core Processes (y=3.55, h=1.68)
    procs = [
        (0.35, 3.55, 2.55, 1.68, "1.0 QUẢN LÝ SHOWROOM\n& KHO SỐ KHUNG VIN", "Trưng bày 8 xe, tìm/lọc,\ncấu hình xe, tính lăn bánh\n& xuất Phiếu báo giá A4", "#B45309"),
        (3.22, 3.55, 2.55, 1.68, "2.0 BÁN HÀNG, CRM\n& ĐẶT CỌC KHÓA VIN", "Đặt lịch lái thử QR, đặt cọc\nkhóa VIN (RowVersion),\nTrade-In & Hợp đồng A4", "#047857"),
        (6.09, 3.55, 2.58, 1.68, "3.0 AUTO-ƯU TIÊN SLA\n& AI HỖ TRỢ QUẢN TRỊ", "Chấm điểm 0–100đ, phân\nbổ tải nhân sự, AI tư vấn\n& đề xuất 4 Chỉ thị AI", "#6D28D9"),
        (8.99, 3.55, 2.52, 1.68, "4.0 XƯỞNG DỊCH VỤ 5S,\nPIN EV & SẠC 350kW", "Lệnh bảo dưỡng 5S, đo Pin\nSoH %, kho phụ tùng &\ntrạng thái trụ sạc nhanh", "#0E7490"),
        (11.83, 3.55, 2.42, 1.68, "5.0 THỐNG KÊ BI, LƯƠNG\nHR, RBAC & KIỂM TOÁN", "Báo cáo BI, chấm công,\nbảng lương hoa hồng, tài\nkhoản & ma trận RBAC", "#1D4ED8"),
    ]
    for x, y, w, h, t, b, c in procs:
        box(ax, x, y, w, h, t, b, fc="#F8FAFC", ec=c, hfc=c, tfs=7.3, bfs=7.0)

    # Flows between External Entities and Processes (clean orthogonal/vertical arrows in y=5.23..6.42 corridor!)
    actor_flows = [
        ((1.30, 6.42), (1.30, 5.23), "Tra cứu / Báo giá A4", "#B45309", 0.0),
        ((2.50, 6.42), (3.85, 5.23), "Đặt cọc VIN / QR", "#B45309", 0.0),
        ((4.90, 6.42), (4.90, 5.23), "Xử lý CRM & HĐ A4", "#047857", 0.0),
        ((6.30, 6.42), (6.90, 5.23), "Nhận hàng đợi SLA", "#047857", 0.0),
        ((9.00, 6.42), (9.80, 5.23), "Lệnh 5S & Phụ tùng", "#0E7490", -0.22),
        ((10.25, 6.42), (12.40, 5.23), "Chấm công & Lương", "#0E7490", -0.22),
        ((11.65, 6.42), (8.10, 5.23), "Duyệt Chỉ thị AI", "#6D28D9", 0.23),
        ((13.30, 6.42), (13.30, 5.23), "BI, Nhân sự & RBAC", "#1D4ED8", 0.0),
    ]
    for p1, p2, lbl, col, dy_off in actor_flows:
        ax.annotate("", xy=p2, xytext=p1, arrowprops=dict(arrowstyle="<->", color=col, lw=1.45), zorder=3)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2 + dy_off
        ax.text(mx, my, lbl, fontsize=6.4, fontweight="bold", color=col, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.12", facecolor="#FFFFFF", edgecolor=col, lw=0.5), zorder=5)

    # Clean horizontal inter-process flows (ZERO stray diagonal lines!)
    ax.annotate("", xy=(3.22, 4.35), xytext=(2.90, 4.35), arrowprops=dict(arrowstyle="->", color="#334155", lw=1.5))
    ax.annotate("", xy=(6.09, 4.35), xytext=(5.77, 4.35), arrowprops=dict(arrowstyle="->", color="#6D28D9", lw=1.5))
    ax.annotate("", xy=(8.67, 4.35), xytext=(8.99, 4.35), arrowprops=dict(arrowstyle="<-", color="#0E7490", lw=1.5))
    # Clean bottom rail inter-process flow 2.0/3.0 -> 5.0 (for AuditLog & Commission!)
    ax.plot([4.50, 4.50, 12.60, 12.60], [3.55, 3.22, 3.22, 3.55], color="#1D4ED8", lw=1.25, ls="--", zorder=2)
    ax.text(8.55, 3.22, "Đồng bộ Doanh số Hoa hồng & Ghi vết Nhật ký Kiểm toán (AuditLog)",
            fontsize=6.7, fontweight="bold", color="#1D4ED8", ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.12", facecolor="#FFFFFF", edgecolor="#1D4ED8", lw=0.6), zorder=4)

    # Bottom row: 5 Data Stores (y=1.15, h=0.62) + labeled read/write arrows!
    stores = [
        (0.35, 1.15, 2.55, 0.62, "D1", "VehicleModels & VIN", "#B45309", "Đọc/Cập nhật VIN"),
        (3.22, 1.15, 2.55, 0.62, "D2", "Customers, Leads, Orders", "#047857", "Hồ sơ & Hợp đồng"),
        (6.09, 1.15, 2.58, 0.62, "D3", "Rules, Queue & AI Insights", "#6D28D9", "Luật & Hàng đợi SLA"),
        (8.99, 1.15, 2.52, 0.62, "D4", "Service, Parts & Chargers", "#0E7490", "Lệnh 5S & Vật tư"),
        (11.83, 1.15, 2.42, 0.62, "D5", "Employees, RBAC & Audit", "#1D4ED8", "Quyền & Bảng lương"),
    ]
    for x, y, w, h, code, name, col, flbl in stores:
        datastore(ax, x, y, w, h, code, name, color=col)
        cx = x + w / 2
        ax.annotate("", xy=(cx, y + h), xytext=(cx, 3.55), arrowprops=dict(arrowstyle="<->", color=col, lw=1.6))
        ax.text(cx, 2.50, flbl, fontsize=6.6, fontweight="bold", color=col, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.12", facecolor="#FFFFFF", edgecolor=col, lw=0.5), zorder=5)

    ax.add_patch(patches.FancyBboxPatch((0.35, 0.25), 13.90, 0.55, boxstyle="round,pad=0,rounding_size=0.07",
                                        facecolor="#F8FAFC", edgecolor="#94A3B8", lw=1.1))
    ax.text(7.30, 0.52,
            "Kiểm chứng cân bằng DFD: Toàn bộ 8 luồng dữ liệu vào/ra giữa 4 Tác nhân ngoài ở Mức Ngữ cảnh (Hình 2.2) được bảo toàn đầy đủ tại Mức 0; "
            "5 Kho dữ liệu D1–D5 ánh xạ chính xác tới 5 Phân hệ của 28 Bảng CSDL.",
            fontsize=7.6, fontweight="bold", color="#0F172A", ha="center", va="center")

    save_both(fig, "fig_dfd_level0.png")

    # ==================== 3. DFD LEVEL 1 (2.2.2.3 — FULL ARROWS TO DATA STORES D1..D5!) ====================
    fig, ax = plt.subplots(figsize=(14.5, 7.6), dpi=230)
    fig.patch.set_facecolor("#FFFFFF"); ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5); ax.set_ylim(0, 7.6); ax.axis("off")

    ax.text(7.25, 7.30, "SƠ ĐỒ LUỒNG DỮ LIỆU MỨC 1 (DFD LEVEL 1) — PHÂN RÃ TIẾN TRÌNH 2.0 (BÁN HÀNG) & 3.0 (AUTO-PRIORITY)",
            color="#0F172A", fontsize=11.6, fontweight="bold", ha="center")

    sub = [
        (0.35, 4.95, 3.00, 1.65, "2.1 TIẾP NHẬN YÊU CẦU\n& KHỚP HỒ SƠ KHÁCH", "Nhận đặt cọc VIN / Lái thử QR\n(hỗ trợ cả Khách vãng lai &\nThành viên VIP đã đăng ký)", "#047857"),
        (3.85, 4.95, 3.05, 1.65, "2.2 KIỂM TRA VIN FIFO\n& TÍNH LĂN BÁNH / VAY", "Kiểm tra trạng thái VIN, khóa\nRowVersion, tính trước bạ 0%\nxe điện, áp mã ưu đãi & vay", "#B45309"),
        (7.40, 4.95, 3.10, 1.65, "3.1 CHẤM ĐIỂM ƯU TIÊN\n& PHÂN TẦNG SLA (0–100đ)", "Đọc 6 luật AutomationRules,\ntính điểm hạng thẻ + giá trị xe,\ngán P1(15p) / P2(45p) / P3(120p)", "#6D28D9"),
        (11.00, 4.95, 3.15, 1.65, "3.2 PHÂN CÔNG NHÂN SỰ\n& GHI VẾT KIỂM TOÁN", "Chọn Sales/Giám đốc ít việc\nnhất, lưu PriorityWorkQueue &\nghi vết vào SystemAuditLogs", "#1D4ED8"),
    ]
    for x, y, w, h, t, b, c in sub:
        box(ax, x, y, w, h, t, b, fc="#FFFFFF", ec=c, hfc=c, tfs=7.4, bfs=7.0)

    for x1, x2, lbl in [(3.35, 3.85, "Hồ sơ\nhợp lệ"), (6.90, 7.40, "Đơn cọc\nVIN"), (10.50, 11.00, "Điểm &\nSLA")]:
        ax.annotate("", xy=(x2, 5.78), xytext=(x1, 5.78), arrowprops=dict(arrowstyle="->", color="#1E293B", lw=1.7))
        ax.text((x1 + x2) / 2, 6.02, lbl, fontsize=5.8, fontweight="bold", color="#334155", ha="center", va="bottom",
                bbox=dict(boxstyle="round,pad=0.06", facecolor="#FFFFFF", edgecolor="none", alpha=0.92), zorder=5)

    box(ax, 0.85, 2.55, 5.55, 1.55, "2.3 PHÊ DUYỆT THU CŨ TRADE-IN, LẬP HỢP ĐỒNG A4 & TÍNH HOA HỒNG",
        "1) Cập nhật VehicleOrders (Deposited -> ContractSigned -> Delivered)\n"
        "2) Chuyển VehicleInventory.Status = 'Sold', tính hoa hồng theo chức danh\n"
        "3) Gọi thủ tục sp_UpgradeCustomerVipTier nâng hạng Silver / Gold / Platinum",
        fc="#ECFDF5", ec="#047857", hfc="#065F46", tfs=7.5, bfs=7.1)

    box(ax, 7.40, 2.55, 6.45, 1.55, "3.3 AI PHÂN TÍCH ĐIỂM NGHẼN & ĐỀ XUẤT 4 CHỈ THỊ QUẢN TRỊ",
        "1) Quét PriorityWorkQueue sắp quá hạn -> tự động leo thang (Escalated)\n"
        "2) Quét PartsInventory <= LowStockThreshold -> sinh chỉ thị AI-OPS-02 (+15 vật tư)\n"
        "3) Lãnh đạo phê duyệt thực thi -> cập nhật CSDL & ghi nhật ký SystemAuditLogs",
        fc="#F5F3FF", ec="#6D28D9", hfc="#5B21B6", tfs=7.5, bfs=7.1)

    ax.annotate("", xy=(4.60, 4.10), xytext=(5.35, 4.95), arrowprops=dict(arrowstyle="->", color="#047857", lw=1.6))
    ax.annotate("", xy=(10.60, 4.10), xytext=(12.50, 4.95), arrowprops=dict(arrowstyle="->", color="#6D28D9", lw=1.6))

    # Bottom Data Stores WITH EXPLICIT ARROWS connecting from 2.1..3.3!
    datastore(ax, 0.35, 0.55, 3.10, 0.65, "D1", "VehicleInventory (VIN)", "#B45309")
    datastore(ax, 3.85, 0.55, 3.15, 0.65, "D2", "Customers, Leads & Orders", "#047857")
    datastore(ax, 7.40, 0.55, 3.20, 0.65, "D3", "AutomationRules & Queue", "#6D28D9")
    datastore(ax, 10.95, 0.55, 3.20, 0.65, "D5", "Employees & AuditLogs", "#1D4ED8")

    # Connect processes to D1, D2, D3, D5 cleanly!
    ax.plot([0.60, 0.60], [4.95, 1.20], color="#B45309", lw=1.35, ls="--")
    ax.annotate("", xy=(1.90, 1.20), xytext=(1.90, 2.55), arrowprops=dict(arrowstyle="<->", color="#B45309", lw=1.6))
    ax.text(1.90, 1.88, "Khóa / Đổi Sold", fontsize=6.5, fontweight="bold", color="#B45309", ha="center",
            bbox=dict(boxstyle="round,pad=0.10", facecolor="#FFFFFF", edgecolor="#B45309", lw=0.5))

    ax.annotate("", xy=(5.20, 1.20), xytext=(5.20, 2.55), arrowprops=dict(arrowstyle="<->", color="#047857", lw=1.6))
    ax.text(5.20, 1.88, "Lưu Đơn & VIP", fontsize=6.5, fontweight="bold", color="#047857", ha="center",
            bbox=dict(boxstyle="round,pad=0.10", facecolor="#FFFFFF", edgecolor="#047857", lw=0.5))

    ax.annotate("", xy=(9.00, 1.20), xytext=(9.00, 2.55), arrowprops=dict(arrowstyle="<->", color="#6D28D9", lw=1.6))
    ax.text(9.00, 1.88, "Đọc Luật & Ghi SLA", fontsize=6.5, fontweight="bold", color="#6D28D9", ha="center",
            bbox=dict(boxstyle="round,pad=0.10", facecolor="#FFFFFF", edgecolor="#6D28D9", lw=0.5))

    ax.annotate("", xy=(12.55, 1.20), xytext=(12.55, 2.55), arrowprops=dict(arrowstyle="<->", color="#1D4ED8", lw=1.6))
    ax.text(12.55, 1.88, " Tải Sales & Audit ", fontsize=6.5, fontweight="bold", color="#1D4ED8", ha="center",
            bbox=dict(boxstyle="round,pad=0.10", facecolor="#FFFFFF", edgecolor="#1D4ED8", lw=0.5))

    save_both(fig, "fig_dfd_level1.png")

    # ==================== 4. TRUE UML USE CASE DETAIL DIAGRAM (2.3.1.4 — MATCHING UC-A1..A6, UC-B1..B2, UC-C1..C4!) ====================
    fig, ax = plt.subplots(figsize=(15.0, 8.2), dpi=230)
    fig.patch.set_facecolor("#FFFFFF"); ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 15.0); ax.set_ylim(0, 8.2); ax.axis("off")

    ax.text(7.50, 7.90, "BIỂU ĐỒ CA SỬ DỤNG CHI TIẾT 3 PHÂN HỆ (OMG UML USE CASE — <<include>> & <<extend>>)",
            color="#0F172A", fontsize=12.0, fontweight="bold", ha="center")
    ax.text(7.50, 7.58, "Đồng bộ 100% mã định danh 12 Ca sử dụng trọng tâm (UC-A1..UC-A6, UC-B1..UC-B2, UC-C1..UC-C4) tại Bảng 2.11 & Bảng 2.12",
            color="#475569", fontsize=8.8, ha="center")

    def uc_oval(cx, cy, rx, ry, txt, bg, ec, fs=7.2, bold=True):
        ax.add_patch(patches.Ellipse((cx, cy), rx, ry, facecolor=bg, edgecolor=ec, lw=1.5, zorder=3))
        ax.text(cx, cy, txt, fontsize=fs, fontweight="bold" if bold else "normal", color="#0F172A", ha="center", va="center", zorder=4)

    def uc_rel(p1, p2, stereo, col="#475569"):
        ax.annotate("", xy=p2, xytext=p1,
                    arrowprops=dict(arrowstyle="->,head_width=0.22", color=col, lw=1.25, ls="--"), zorder=3.5)
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        ax.text(mx, my, stereo, fontsize=6.4, fontweight="bold", color=col, ha="center", va="center",
                bbox=dict(boxstyle="round,pad=0.08", facecolor="#FFFFFF", edgecolor="none", alpha=0.92), zorder=5)

    # Left Actors
    stick_actor(ax, 0.85, 6.15, "Khách hàng\nVãng lai", "#B45309")
    stick_actor(ax, 0.85, 4.25, "Khách hàng\nThành viên VIP", "#047857")
    stick_actor(ax, 0.85, 2.05, "Chuyên viên\nSales", "#1D4ED8")

    # Generalization arrow: VIP inherits Vang lai!
    ax.annotate("", xy=(0.85, 5.55), xytext=(0.85, 4.70),
                arrowprops=dict(arrowstyle="-|>,head_width=0.28,head_length=0.32", facecolor="#FFFFFF", edgecolor="#047857", lw=1.5))

    # Right Actors
    stick_actor(ax, 14.15, 6.15, "CEO / Giám đốc\n& Auto-Priority", "#6D28D9")
    stick_actor(ax, 14.15, 3.80, "Kỹ sư Xưởng 5S\n& Tài chính", "#0E7490")
    stick_actor(ax, 14.15, 1.55, "Super Admin\n(Toàn quyền)", "#991B1B")

    # SUBSYSTEM A (Top-Left: x=1.75..8.15, y=3.70..7.30)
    ax.add_patch(patches.FancyBboxPatch((1.75, 3.70), 6.35, 3.60, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor="#FFFBEB", edgecolor="#B45309", lw=1.6, ls="--", zorder=1))
    ax.text(4.92, 7.10, "PHÂN HỆ A: SHOWROOM & GIAO DỊCH KHÁCH HÀNG (UC-A1 – UC-A6)",
            fontsize=8.2, fontweight="bold", color="#92400E", ha="center", va="center")

    uc_oval(3.25, 6.50, 2.55, 0.66, "UC-A1: Tra cứu 8 Xe\n& Tính TCO 5 Năm", "#FFFFFF", "#B45309")
    uc_oval(3.25, 5.65, 2.55, 0.66, "UC-A2: So sánh 3 Xe\n& Mô phỏng Trả góp", "#FFFFFF", "#B45309")
    uc_oval(3.25, 4.80, 2.55, 0.66, "UC-A3: Cấu hình Xe\n& Tính Lăn bánh", "#FFFFFF", "#B45309")
    uc_oval(6.70, 5.15, 2.25, 0.60, "Xuất Phiếu\nBáo giá A4", "#FEF3C7", "#D97706", 6.9, False)
    uc_oval(3.25, 4.02, 2.55, 0.62, "UC-A5: Đặt lịch Lái thử\n(Cấp Thẻ QR Pass)", "#FFFFFF", "#B45309")

    uc_oval(6.60, 6.48, 2.45, 0.66, "UC-A4: Đặt cọc\nKhóa số khung VIN", "#DCFCE7", "#047857")
    uc_oval(6.60, 4.10, 2.45, 0.64, "UC-A6: Thu cũ Trade-In\n& Đặt lịch Xưởng 5S", "#DCFCE7", "#047857")

    uc_rel((5.58, 5.05), (4.52, 4.86), "<<extend>>", "#B45309")
    uc_rel((5.38, 6.18), (4.52, 4.95), "<<include>>", "#047857")

    # SUBSYSTEM B (Top-Right: x=8.35..13.25, y=4.65..7.30)
    ax.add_patch(patches.FancyBboxPatch((8.35, 4.65), 4.90, 2.65, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor="#F5F3FF", edgecolor="#6D28D9", lw=1.6, ls="--", zorder=1))
    ax.text(10.80, 7.10, "PHÂN HỆ B: AUTO-PRIORITY & AI (UC-B1 – B2)",
            fontsize=8.2, fontweight="bold", color="#5B21B6", ha="center", va="center")

    uc_oval(9.85, 6.32, 2.60, 0.72, "UC-B1: Chấm điểm SLA\n& Auto-Dispatch", "#FFFFFF", "#6D28D9")
    uc_oval(12.15, 5.75, 1.95, 0.60, "Đọc 6 Luật\nAutomationRules", "#EDE9FE", "#6D28D9", 6.7, False)
    uc_oval(9.85, 5.15, 2.60, 0.72, "UC-B2: Phê duyệt &\nThực thi Chỉ thị AI", "#FFFFFF", "#6D28D9")
    uc_rel((10.95, 6.08), (11.30, 5.92), "<<include>>", "#6D28D9")

    # SUBSYSTEM C (Bottom: x=1.75..13.25, y=0.35..3.45)
    ax.add_patch(patches.FancyBboxPatch((1.75, 0.35), 11.50, 3.10, boxstyle="round,pad=0,rounding_size=0.12",
                                        facecolor="#EFF6FF", edgecolor="#1D4ED8", lw=1.6, ls="--", zorder=1))
    ax.text(7.50, 3.23, "PHÂN HỆ C: QUẢN TRỊ KHO VIN, HỢP ĐỒNG A4, XƯỞNG 5S & PHÂN QUYỀN RBAC 18×6 (UC-C1 – UC-C4)",
            fontsize=8.2, fontweight="bold", color="#1E3A8A", ha="center", va="center")

    uc_oval(3.45, 2.48, 2.85, 0.72, "UC-C1: Quản lý Kho VIN\n(Ẩn Giá vốn với Sales)", "#FFFFFF", "#1D4ED8")
    uc_oval(3.45, 1.15, 2.85, 0.72, "UC-C2: Quản lý Hợp đồng\n& In Hợp đồng A4", "#FFFFFF", "#1D4ED8")
    uc_oval(7.45, 2.48, 2.65, 0.68, "Kiểm tra Quyền RBAC\n(CanView / CanEdit)", "#FEF3C7", "#D97706", 6.9, False)
    uc_oval(7.45, 1.15, 2.65, 0.68, "Ghi vết Nhật ký\nSystemAuditLogs", "#FEF3C7", "#D97706", 6.9, False)
    uc_oval(11.35, 2.48, 3.00, 0.72, "UC-C3: Điều hành Xưởng 5S,\nPin SoH% & Sạc 350kW", "#FFFFFF", "#0E7490")
    uc_oval(11.35, 1.15, 3.00, 0.72, "UC-C4: Quản trị Nhân sự\n& Ma trận RBAC 18×6", "#FEE2E2", "#991B1B")

    uc_rel((4.88, 2.48), (6.12, 2.48), "<<include>>", "#1D4ED8")
    uc_rel((4.88, 1.15), (6.12, 1.15), "<<include>>", "#1D4ED8")
    uc_rel((9.85, 2.48), (8.78, 2.48), "<<include>>", "#0E7490")
    uc_rel((9.85, 1.15), (8.78, 1.15), "<<include>>", "#991B1B")

    # Actor lines
    for y_uc in (6.50, 5.65, 4.80, 4.02):
        ax.plot([1.10, 1.98], [6.15, y_uc], color="#B45309", lw=1.15, zorder=2)
    ax.plot([1.10, 5.38], [4.35, 6.48], color="#047857", lw=1.2, zorder=2)
    ax.plot([1.10, 5.38], [4.20, 4.10], color="#047857", lw=1.2, zorder=2)
    ax.plot([1.10, 2.02], [2.10, 2.48], color="#1D4ED8", lw=1.2, zorder=2)
    ax.plot([1.10, 2.02], [1.95, 1.15], color="#1D4ED8", lw=1.2, zorder=2)

    ax.plot([13.90, 11.15], [6.20, 6.32], color="#6D28D9", lw=1.2, zorder=2)
    ax.plot([13.90, 11.15], [6.05, 5.15], color="#6D28D9", lw=1.2, zorder=2)
    ax.plot([13.90, 12.85], [3.80, 2.55], color="#0E7490", lw=1.2, zorder=2)
    ax.plot([13.90, 4.88], [3.70, 1.25], color="#0E7490", lw=1.0, ls=":", zorder=2)
    ax.plot([13.90, 12.85], [1.55, 1.15], color="#991B1B", lw=1.3, zorder=2)

    save_both(fig, "fig_uc_detail.png")

    # ==================== 5. ACTIVITY DIAGRAM WITH TRUE UML DECISION DIAMOND <> (2.3.2) ====================
    fig, ax = plt.subplots(figsize=(14.6, 7.4), dpi=230)
    fig.patch.set_facecolor("#FFFFFF"); ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.6); ax.set_ylim(0, 7.4); ax.axis("off")

    ax.text(7.30, 7.10, "BIỂU ĐỒ HOẠT ĐỘNG (UML ACTIVITY DIAGRAM) — ĐẶT CỌC KHÓA VIN, RẼ NHÁNH KIỂM TRA & CHỐT HỢP ĐỒNG A4",
            color="#0F172A", fontsize=11.4, fontweight="bold", ha="center")

    lanes = [
        (0.25, 4.90, 14.10, 1.95, "LÀN 1: KHÁCH HÀNG (GIAO DIỆN WEB / DI ĐỘNG)", "#FFFBEB", "#B45309"),
        (0.25, 2.55, 14.10, 2.25, "LÀN 2: HỆ THỐNG XỬ LÝ NGHIỆP VỤ (KIỂM TRA KHÓA VIN, AUTO-PRIORITY & CSDL 28 BẢNG)", "#F5F3FF", "#6D28D9"),
        (0.25, 0.35, 14.10, 2.10, "LÀN 3: CHUYÊN VIÊN SALES / GIÁM ĐỐC SHOWROOM (CỔNG QUẢN TRỊ SHOWROOM)", "#EFF6FF", "#1D4ED8"),
    ]
    for x, y, w, h, title, fc, ec in lanes:
        ax.add_patch(patches.Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=1.4, zorder=1))
        ax.text(x + 0.16, y + h - 0.22, title, color=ec, fontsize=8.0, fontweight="bold", ha="left", va="center", zorder=2)

    def act(x, y, w, h, txt, col, bg="#FFFFFF"):
        ax.add_patch(patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.0,rounding_size=0.18",
                                            facecolor=bg, edgecolor=col, lw=1.5, zorder=3))
        ax.text(x + w / 2, y + h / 2, txt, color="#0F172A", fontsize=7.4, fontweight="bold", ha="center", va="center", zorder=4)

    # Initial node
    ax.scatter([0.68], [5.65], s=130, color="#0F172A", zorder=5)
    act(1.05, 5.25, 2.35, 0.80, "1. Chọn mẫu xe,\nmàu sơn & VIN FIFO", "#B45309")
    act(3.75, 5.25, 2.45, 0.80, "2. Tính lăn bánh Tỉnh,\náp ưu đãi & Đặt cọc 5%", "#B45309")
    act(7.05, 5.25, 2.65, 0.80, "3b. Nhận thông báo trùng\n& chọn VIN FIFO kế tiếp", "#DC2626", bg="#FEF2F2")
    act(11.35, 5.25, 2.70, 0.80, "8. Nhận Mã Hợp đồng,\nThẻ QR & Điểm thưởng VIP", "#047857", bg="#ECFDF5")

    # Lane 2: Action 3 -> TRUE UML DECISION DIAMOND <> -> Action 4 -> Action 5
    act(1.55, 3.12, 2.35, 0.84, "3. Kiểm tra trạng thái VIN\n& phiên bản RowVersion", "#6D28D9")
    # Diamond centered at (5.00, 3.54)
    diamond = patches.Polygon([(4.42, 3.54), (5.00, 3.98), (5.58, 3.54), (5.00, 3.10)],
                              closed=True, facecolor="#FEF3C7", edgecolor="#D97706", lw=1.8, zorder=4)
    ax.add_patch(diamond)
    ax.text(5.00, 3.54, "VIN sẵn\n& Hợp lệ?", fontsize=7.1, fontweight="bold", color="#92400E", ha="center", va="center", zorder=5)

    act(6.55, 3.12, 3.25, 0.84, "4. Khóa VIN (Status='Reserved'),\nChấm điểm Auto-Priority (0–100đ)", "#6D28D9")
    act(10.35, 3.12, 3.65, 0.84, "5. Phân công Sales ít việc nhất,\nLưu Hàng đợi P1 (SLA 15p) & Audit", "#6D28D9")

    # Lane 3: Action 6 -> Action 7 -> Final bullseye
    act(3.60, 0.78, 3.55, 0.88, "6. Tiếp nhận tác vụ P1 (SLA 15 phút)\n& Xuất Hợp đồng Mua bán A4", "#1D4ED8")
    act(7.95, 0.78, 3.85, 0.88, "7. Bàn giao xe (VIN = 'Sold'),\nTự tính Hoa hồng & Nâng hạng VIP", "#1D4ED8")
    ax.scatter([12.65], [1.22], s=180, facecolors="#FFFFFF", edgecolors="#0F172A", linewidths=2.2, zorder=5)
    ax.scatter([12.65], [1.22], s=65, color="#0F172A", zorder=6)

    # Transitions
    def arr(p1, p2, col="#1E293B", ls="-"):
        ax.annotate("", xy=p2, xytext=p1, arrowprops=dict(arrowstyle="-|>,head_width=0.22", color=col, lw=1.55, ls=ls), zorder=4)

    arr((0.80, 5.65), (1.05, 5.65))
    arr((3.40, 5.65), (3.75, 5.65))
    # 2 -> 3
    ax.plot([4.95, 4.95, 2.72, 2.72], [5.25, 4.35, 4.35, 3.96], color="#1E293B", lw=1.5)
    arr((2.72, 4.05), (2.72, 3.96))
    arr((3.90, 3.54), (4.42, 3.54))
    # Diamond [Hợp lệ] -> 4
    arr((5.58, 3.54), (6.55, 3.54), "#047857")
    ax.text(6.06, 3.72, "[Còn VIN]", fontsize=6.9, fontweight="bold", color="#047857", ha="center")
    # Diamond [Trùng/Hết] -> 3b -> loop back to 1 (strictly below Lane 2 title!)
    ax.plot([5.00, 5.00, 8.38, 8.38], [3.98, 4.24, 4.24, 5.25], color="#DC2626", lw=1.4, ls="--")
    arr((8.38, 5.10), (8.38, 5.25), "#DC2626")
    ax.text(6.70, 4.33, "[Trùng RowVersion / Hết VIN]", fontsize=6.7, fontweight="bold", color="#DC2626", ha="center",
            bbox=dict(boxstyle="round,pad=0.08", facecolor="#FFFFFF", edgecolor="none", alpha=0.9))
    ax.plot([8.38, 8.38, 2.22, 2.22], [6.05, 6.40, 6.40, 6.05], color="#DC2626", lw=1.25, ls="--")
    arr((2.22, 6.18), (2.22, 6.05), "#DC2626")

    arr((9.80, 3.54), (10.35, 3.54))
    arr((12.70, 3.96), (12.70, 5.25), "#047857")
    ax.plot([12.15, 12.15, 5.38, 5.38], [3.12, 1.94, 1.94, 1.66], color="#1D4ED8", lw=1.5)
    arr((5.38, 1.78), (5.38, 1.66), "#1D4ED8")
    arr((7.15, 1.22), (7.95, 1.22), "#1D4ED8")
    arr((11.80, 1.22), (12.50, 1.22), "#0F172A")

    save_both(fig, "fig_activity_ops.png")

    # ==================== 6. CLASS DIAGRAM (2.3.4.4 — SEPARATE Employee & Role FOR 3NF + MULTIPLICITIES + ALL 28 TABLES!) ====================
    fig, ax = plt.subplots(figsize=(15.2, 8.5), dpi=230)
    fig.patch.set_facecolor("#FFFFFF"); ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 15.2); ax.set_ylim(0, 8.5); ax.axis("off")

    ax.text(7.60, 8.20, "BIỂU ĐỒ LỚP CHI TIẾT (OMG UML CLASS DIAGRAM) — HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG",
            color="#0F172A", fontsize=11.8, fontweight="bold", ha="center")
    ax.text(7.60, 7.90, "Tách bạch Lớp Thực thể chuẩn 3NF (Role độc lập với Employee) — Lớp Dịch vụ Nghiệp vụ — Lớp Truy xuất 28 Bảng CSDL",
            color="#475569", fontsize=8.7, ha="center")

    def uml_cls(x, y, w, h, stereo, name, attrs, methods, col):
        ax.add_patch(patches.Rectangle((x, y), w, h, facecolor="#FFFFFF", edgecolor=col, lw=1.5, zorder=2))
        hh = 0.44
        ax.add_patch(patches.Rectangle((x, y + h - hh), w, hh, facecolor=col, edgecolor=col, lw=1.0, zorder=3))
        ax.text(x + w / 2, y + h - 0.13, stereo, color="#E2E8F0", fontsize=6.3, style="italic", ha="center", va="center", zorder=4)
        ax.text(x + w / 2, y + h - 0.31, name, color="#FFFFFF", fontsize=7.9, fontweight="bold", ha="center", va="center", zorder=4)
        mid_y = y + (h - hh) * 0.44
        ax.plot([x, x + w], [mid_y, mid_y], color=col, lw=1.0, zorder=3)
        ax.text(x + 0.08, y + h - hh - 0.07, attrs, color="#1E293B", fontsize=6.6, ha="left", va="top", linespacing=1.28, zorder=4)
        ax.text(x + 0.08, mid_y - 0.07, methods, color="#0F172A", fontsize=6.5, ha="left", va="top", linespacing=1.28, zorder=4)

    # Row 1: 4 Core Domain Entity Classes (y=5.30, h=2.35)
    uml_cls(0.25, 5.30, 3.25, 2.35, "<<Entity>>", "VehicleModel",
            "- ModelId: int\n- ModelCode, Name: string\n- FuelType: EV|Hybrid|Petrol\n- BasePrice: decimal\n- BatteryKwh, RangeKm: int",
            "+ GetAvailableVins(): List\n+ CalcTco5Years(km): TcoResult\n+ GetFifoPreferredVin(): Vin", "#B45309")

    uml_cls(4.05, 5.30, 3.25, 2.35, "<<Entity>>", "VehicleInventory",
            "- InventoryId: int\n- VinNumber: string (UQ)\n- CostPrice, SellingPrice: dec\n- BatterySoHPercent: dec?\n- Status, ArrivedDate: Date",
            "+ ReserveVin(): bool\n+ MarkSold(): void\n+ IsLowBatterySoH(): bool", "#B45309")

    uml_cls(7.85, 5.30, 3.35, 2.35, "<<Entity>>", "VehicleOrder",
            "- OrderId: int | OrderCode: str\n- CustomerId, InventoryId: int\n- TotalOnRoadPrice, Deposit: dec\n- SalesCommissionAmount: dec\n- RowVersion: byte[]",
            "+ CalcOnRoadPrice(region): dec\n+ CalcMonthlyLoan(m, r): dec\n+ ValidateConcurrency(): bool", "#047857")

    uml_cls(11.75, 5.30, 3.20, 2.35, "<<Entity>>", "Customer",
            "- CustomerId: int\n- CustomerCode, Email: string\n- FullName, Phone, City: str\n- VipTier: Silver|Gold|Platinum\n- LoyaltyPoints: int",
            "+ AddLoyaltyPoints(pts): void\n+ UpgradeVipTier(): string\n+ GetOrderHistory(): List", "#047857")

    # Row 2: Separate Role + Employee (3NF!) + Services + ServiceAppointment (y=2.45, h=2.30)
    uml_cls(0.25, 2.45, 2.35, 2.30, "<<Entity 3NF>>", "Role & Permission",
            "- RoleId: int | Code: str\n- BaseMonthlySalary: dec\n- CommissionRatePercent: dec\n- Permissions: List<RBAC>",
            "+ CanView(feature): bool\n+ CanEdit(feature): bool", "#1E3A8A")

    uml_cls(2.95, 2.45, 2.55, 2.30, "<<Entity 3NF>>", "Employee",
            "- EmployeeId: int\n- EmployeeCode, Email: str\n- ShowroomId, DeptId: int\n- RoleId: int (FK -> Role)\n- IsActive: bool",
            "+ CalcMonthlyPayroll(): dec\n+ CheckInOut(): Attendance\n+ GetActiveSlaLoad(): int", "#1D4ED8")

    uml_cls(5.85, 2.45, 3.10, 2.30, "<<Business Service>>", "AutonomousOpsService",
            "- db: ShowroomDataContext\n- Rules: List<AutomationRule>\n- Queue: List<PriorityWorkItem>",
            "+ ComputePriorityScore(): int\n+ SelectLeastLoadedStaff()\n+ ExecuteAiDirective(id)\n+ VerifyPermission(emp, code)", "#6D28D9")

    uml_cls(9.25, 2.45, 2.70, 2.30, "<<Business Service>>", "AiAdvisorService",
            "- db: ShowroomDataContext\n- Settings: SystemSettings\n- Chats: List<AiConversation>",
            "+ AdviseCustomer(query)\n+ GenerateOpsInsights()\n+ LogConversation()", "#6D28D9")

    uml_cls(12.25, 2.45, 2.70, 2.30, "<<Entity>>", "ServiceAppointment",
            "- ServiceId: int\n- CustomerId, TechnicianId\n- PlateOrVin: string\n- BatteryHealthSoH: dec?\n- Parts: List<OrderPart>",
            "+ AddPartSnapshot(p, qty)\n+ Complete5SOrder(): void\n+ TriggerRestockAlert()", "#0E7490")

    # Row 3: Data Access Layer listing ALL 28/28 Tables!
    uml_cls(0.25, 0.28, 14.70, 1.62, "<<Data Access Layer — 28 Bảng Quan hệ Chuẩn 3NF>>",
            "ShowroomDataContext (Quản lý Giao dịch ACID, Khóa lạc quan RowVersion, 2 Views & 1 Stored Procedure)",
            "- Phân hệ 1 (8): Showrooms, Departments, Roles, Features, RolePermissions, Employees, Attendances, SystemAuditLogs   |   Phân hệ 2 (5): Brands, VehicleCategories, VehicleModels, VehicleTrimsAndColors, VehicleInventory\n"
            "- Phân hệ 3 (6): Customers, SalesLeads, TestDriveBookings, TradeInRequests, Promotions, VehicleOrders   |   Phân hệ 4 (4): ChargingStations, PartsInventory, ServiceAppointments, ServiceOrderParts\n"
            "- Phân hệ 5 (5): AutomationRules, PriorityWorkQueue, AiManagementInsights, AiConversations, SystemSettings",
            "+ SaveChangesTransaction(): int     |     + QueryViewSalesByFuelType()     |     + QueryViewEmployeePayroll()     |     + ExecUpgradeCustomerVipTier(customerId)", "#0F172A")

    # UML Associations with Multiplicities (1 .. 0..*)
    def uml_assoc(p1, p2, m1, m2, col="#334155", ls="-"):
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=col, lw=1.5, linestyle=ls, zorder=3)
        if abs(p1[1] - p2[1]) < 0.05:
            ax.text(p1[0] + 0.06, p1[1] + 0.11, m1, fontsize=6.6, fontweight="bold", color=col, ha="left")
            ax.text(p2[0] - 0.06, p2[1] - 0.17, m2, fontsize=6.6, fontweight="bold", color=col, ha="right")
        else:
            ax.text(p1[0] + 0.10, p1[1] - 0.16, m1, fontsize=6.6, fontweight="bold", color=col)
            ax.text(p2[0] + 0.10, p2[1] + 0.10, m2, fontsize=6.6, fontweight="bold", color=col)

    uml_assoc((3.50, 6.45), (4.05, 6.45), "1", "0..*", "#B45309")     # Model -> Inventory
    uml_assoc((7.30, 6.45), (7.85, 6.45), "1", "0..1", "#047857")     # VIN -> Order
    uml_assoc((11.20, 6.45), (11.75, 6.45), "0..*", "1", "#047857")   # Order <- Customer
    uml_assoc((2.60, 3.60), (2.95, 3.60), "1", "0..*", "#1E3A8A")     # Role -> Employee (3NF!)
    uml_assoc((13.55, 5.30), (13.55, 4.75), "1", "0..*", "#0E7490")   # Customer -> ServiceAppointment
    ax.plot([4.20, 4.20, 8.50, 8.50], [4.75, 5.02, 5.02, 5.30], color="#1D4ED8", lw=1.3)  # Employee -> Order
    ax.text(4.32, 4.82, "1", fontsize=6.7, fontweight="bold", color="#1D4ED8")
    ax.text(8.60, 5.12, "0..*", fontsize=6.7, fontweight="bold", color="#1D4ED8")

    # Dependency arrows from Services/Entities to ShowroomDataContext
    for cx in (1.42, 4.22, 7.40, 10.60, 13.60):
        ax.annotate("", xy=(cx, 1.90), xytext=(cx, 2.45),
                    arrowprops=dict(arrowstyle="->", color="#475569", lw=1.25, ls="--"))

    save_both(fig, "fig_class_diagram.png")

    # ==================== 7. CLEAN 3-TIER LOGICAL ARCHITECTURE DIAGRAM (2.4.3) ====================
    fig, ax = plt.subplots(figsize=(14.5, 7.5), dpi=230)
    fig.patch.set_facecolor("#FFFFFF"); ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 14.5); ax.set_ylim(0, 7.5); ax.axis("off")

    ax.text(7.25, 7.22, "MÔ HÌNH KIẾN TRÚC THIẾT KẾ 3 TẦNG LOGIC — HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG",
            color="#0F172A", fontsize=11.8, fontweight="bold", ha="center")
    ax.text(7.25, 6.90, "Tách biệt độc lập Tầng Giao diện (Presentation) — Tầng Xử lý Nghiệp vụ (Business Logic) — Tầng Dữ liệu 28 Bảng 3NF (Data Layer)",
            color="#475569", fontsize=8.8, style="italic", ha="center")

    ax.add_patch(patches.FancyBboxPatch((0.35, 5.05), 13.8, 1.62, boxstyle="round,pad=0.0,rounding_size=0.12",
                                        facecolor="#FFFBEB", edgecolor="#B45309", lw=1.6, zorder=1))
    ax.text(0.55, 6.46, "TẦNG 1: TẦNG GIAO DIỆN NGƯỜI DÙNG (11 NHÓM MÀN HÌNH — BẢN MẪU GIAO DIỆN HTML MINH HỌA)",
            color="#92400E", fontsize=8.4, fontweight="bold", ha="left", va="center", zorder=2)
    box(ax, 0.55, 5.20, 4.25, 1.05, "Giao diện Web Khách hàng (Mẫu HTML)",
        "Trang chủ Showroom, Danh mục 8 xe EV/Xăng,\nCấu hình theo tỉnh, Báo giá A4, TCO 5 năm, AI tư vấn", fc="#FFFFFF", ec="#B45309", hfc="#B45309", tfs=7.6, bfs=6.9)
    box(ax, 5.10, 5.20, 4.25, 1.05, "Giao diện Di động Khách hàng (Mẫu HTML)",
        "Tra cứu xe trên điện thoại, Ví thẻ QR Pass lái thử,\nĐặt lịch xưởng 5S, Trạm sạc EV & Hỏi đáp AI", fc="#FFFFFF", ec="#B45309", hfc="#B45309", tfs=7.6, bfs=6.9)
    box(ax, 9.65, 5.20, 4.30, 1.05, "Cổng Quản trị Showroom Nội bộ (6 Vai trò)",
        "Thống kê BI, Hàng đợi Auto-Ưu tiên SLA, AI Quản trị,\nKho VIN, CRM, Hợp đồng A4, Xưởng 5S, HR & RBAC 18×6", fc="#FFFFFF", ec="#B45309", hfc="#B45309", tfs=7.6, bfs=6.9)

    ax.add_patch(patches.FancyBboxPatch((0.35, 2.72), 13.8, 1.92, boxstyle="round,pad=0.0,rounding_size=0.12",
                                        facecolor="#F5F3FF", edgecolor="#6D28D9", lw=1.6, zorder=1))
    ax.text(0.55, 4.42, "TẦNG 2: TẦNG XỬ LÝ NGHIỆP VỤ (BUSINESS LOGIC LAYER — 6 KHỐI NGHIỆP VỤ TRỌNG TÂM)",
            color="#5B21B6", fontsize=8.4, fontweight="bold", ha="left", va="center", zorder=2)
    b_mods = [
        (0.55, "Nghiệp vụ Showroom\n& Định giá Lăn bánh", "8 mẫu xe, FIFO VIN,\ntrước bạ 0% EV, TCO 5 năm"),
        (2.85, "Nghiệp vụ Bán hàng\n& Khóa VIN Chống trùng", "Đặt cọc 5%, RowVersion,\nTrade-In, Hợp đồng A4"),
        (5.15, "Cơ chế Auto-Ưu tiên\nSLA (0–100đ)", "6 luật AutomationRules,\nphân tầng P1–P4, cân bằng tải"),
        (7.45, "AI Hỗ trợ Tư vấn\n& Quản trị", "Gợi ý xe theo ngân sách,\n4 chỉ thị AI tối ưu kho/SLA"),
        (9.75, "Hậu mãi Xưởng 5S\n& Trạm sạc EV", "Đo Pin SoH%, cảnh báo\nphụ tùng, điều phối sạc"),
        (12.05, "Bảo mật RBAC 2 Cấp\n& Kiểm toán", "18×6 quyền Xem/Sửa,\nẩn giá vốn, Audit Logs"),
    ]
    for bx, bt, bb in b_mods:
        box(ax, bx, 2.88, 2.12, 1.32, bt, bb, fc="#FFFFFF", ec="#6D28D9", hfc="#6D28D9", tfs=7.0, bfs=6.6)

    ax.add_patch(patches.FancyBboxPatch((0.35, 0.35), 13.8, 1.95, boxstyle="round,pad=0.0,rounding_size=0.12",
                                        facecolor="#EFF6FF", edgecolor="#1D4ED8", lw=1.6, zorder=1))
    ax.text(0.55, 2.08, "TẦNG 3: TẦNG CƠ SỞ DỮ LIỆU QUAN HỆ (28 BẢNG CHUẨN 3NF + 2 VIEWS + 1 STORED PROCEDURE)",
            color="#1E3A8A", fontsize=8.4, fontweight="bold", ha="left", va="center", zorder=2)
    db_groups = [
        (0.55, "Phân hệ 1 (8 bảng)", "Showrooms, Departments,\nRoles, Features, RolePermissions,\nEmployees, Attendances, AuditLogs"),
        (3.25, "Phân hệ 2 (5 bảng)", "Brands, VehicleCategories,\nVehicleModels, TrimsAndColors,\nVehicleInventory (VIN)"),
        (5.95, "Phân hệ 3 (6 bảng)", "Customers, SalesLeads,\nTestDriveBookings, TradeIn,\nPromotions, VehicleOrders"),
        (8.65, "Phân hệ 4 (4 bảng)", "ChargingStations,\nPartsInventory, ServiceAppts,\nServiceOrderParts"),
        (11.35, "Phân hệ 5 (5 bảng)", "AutomationRules, WorkQueue,\nAiManagementInsights,\nAiConversations, SystemSettings"),
    ]
    for dx, dt, db in db_groups:
        box(ax, dx, 0.52, 2.55, 1.34, dt, db, fc="#FFFFFF", ec="#1D4ED8", hfc="#1E3A8A", tfs=7.3, bfs=6.5)

    for ax_x in [2.7, 7.25, 11.8]:
        ax.annotate("", xy=(ax_x, 4.64), xytext=(ax_x, 5.05), arrowprops=dict(arrowstyle="<->", color="#334155", lw=1.8))
        ax.annotate("", xy=(ax_x, 2.30), xytext=(ax_x, 2.72), arrowprops=dict(arrowstyle="<->", color="#1D4ED8", lw=1.8))

    save_both(fig, "fig_05_system_architecture_codemap.png")


if __name__ == "__main__":
    generate_all()
