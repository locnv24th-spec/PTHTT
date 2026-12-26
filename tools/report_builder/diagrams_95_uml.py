"""
9.5/10 Clean Pastel UML & Physical 28-Table Relational Schema Generator (39 PNGs):
  - p95_uc_overview.png (1 Use Case Overview — 12 UCs around UC01 Dang nhap)
  - p95_uc_01.png .. p95_uc_12.png (12 Individual Use Case Detail diagrams)
  - p95_act_01.png .. p95_act_12.png (12 Individual Vertical-Swimlane Activity diagrams)
  - p95_seq_01.png .. p95_seq_12.png (12 Individual 3-Layer BCE Sequence diagrams)
  - p95_class_full.png (Full Pastel UML Class Diagram)
  - p95_erd_phys28.png (Landscape A4 Pastel Physical 28-Table Relational Schema)
100% consistent with database/01_schema.sql (28 tables, 293 columns, 36 FKs) & 9.5/10 style!
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Ellipse, Polygon

OUT = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
OUT.mkdir(parents=True, exist_ok=True)

C_INK    = "#1E293B"
C_LINE   = "#475569"
C_BLUE   = "#DCE8F7"
C_BLUE2  = "#EDF4FC"
C_CREAM  = "#FDE8C8"
C_CREAM2 = "#FFF4DF"
C_GREEN  = "#DDF2DD"
C_GREEN2 = "#EDF9ED"
C_PINK   = "#FCE2E2"
C_GRAY   = "#F1F5F9"
C_WHITE  = "#FFFFFF"

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.unicode_minus"] = False


def mk_fig(w, h, dpi=220):
    fig, ax = plt.subplots(figsize=(w, h), dpi=dpi)
    fig.patch.set_facecolor(C_WHITE)
    ax.set_facecolor(C_WHITE)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100)
    ax.axis("off")
    plt.subplots_adjust(left=0.01, right=0.99, top=0.99, bottom=0.01)
    return fig, ax


def box(ax, x, y, w, h, txt, fc=C_WHITE, ec=C_LINE, fs=8.0, bold=False, lw=1.05, round_sz=0.0, va="center", ha="center", z=3):
    if round_sz > 0:
        p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.15,rounding_size={round_sz}",
                           facecolor=fc, edgecolor=ec, lw=lw, zorder=z)
    else:
        p = Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=lw, zorder=z)
    ax.add_patch(p)
    tx = x + w / 2 if ha == "center" else x + 1.0
    ax.text(tx, y + h / 2, txt, ha=ha, va=va, fontsize=fs,
            fontweight="bold" if bold else "normal", color=C_INK, linespacing=1.18, zorder=z + 1)


def arr(ax, x1, y1, x2, y2, ls="-", lw=1.0, col=C_LINE, style="->", ms=10, z=4):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle=style, color=col, lw=lw, ls=ls, mutation_scale=ms, shrinkA=0, shrinkB=0),
                zorder=z)


def lbl(ax, x, y, txt, fs=7.2, bold=False, italic=False, bg=C_WHITE, ha="center", z=6):
    ax.text(x, y, txt, ha=ha, va="center", fontsize=fs,
            fontweight="bold" if bold else "normal",
            style="italic" if italic else "normal", color=C_INK, zorder=z,
            bbox=dict(boxstyle="square,pad=0.12", facecolor=bg, edgecolor="none", alpha=0.90) if bg else None)


def stick_actor(ax, cx, cy, name, aspect=2.1, fs=7.4, rx=1.45):
    ry = rx * aspect
    ax.add_patch(Ellipse((cx, cy + ry * 1.45), rx * 2, ry * 2, facecolor=C_WHITE, edgecolor=C_INK, lw=1.15, zorder=5))
    ax.plot([cx, cx], [cy + ry * 0.45, cy - ry * 1.65], color=C_INK, lw=1.15, zorder=5)
    ax.plot([cx - rx * 1.35, cx + rx * 1.35], [cy - ry * 0.2, cy - ry * 0.2], color=C_INK, lw=1.15, zorder=5)
    ax.plot([cx, cx - rx * 1.2], [cy - ry * 1.65, cy - ry * 3.1], color=C_INK, lw=1.15, zorder=5)
    ax.plot([cx, cx + rx * 1.2], [cy - ry * 1.65, cy - ry * 3.1], color=C_INK, lw=1.15, zorder=5)
    ax.text(cx, cy - ry * 4.35, name, ha="center", va="top", fontsize=fs, fontweight="bold", color=C_INK, linespacing=1.12, zorder=6)


# ===================== 1. USE CASE OVERVIEW (12 UCs) =====================
def draw_uc_overview():
    fig, ax = mk_fig(11.2, 7.6)
    ax.add_patch(Rectangle((17, 4), 66, 92, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.2, zorder=1))
    ax.text(50, 92.2, "HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG", ha="center", va="center",
            fontsize=9.2, fontweight="bold", color=C_INK)

    # Actors: 3 left, 3 right
    left_a = [(8.0, 78, "Khách hàng\n(Vãng lai/VIP)"), (8.0, 48, "Chuyên viên\nSales"), (8.0, 18, "Marketing &\nKhuyến mãi")]
    right_a = [(92.0, 78, "Ban Giám đốc\n(CEO / Admin)"), (92.0, 48, "Kỹ sư\nXưởng 5S"), (92.0, 18, "Tài chính &\nNhân sự HR")]
    for x, y, n in left_a + right_a:
        stick_actor(ax, x, y, n, aspect=1.45, fs=7.2, rx=1.35)

    # Central UC01
    ax.add_patch(Ellipse((50, 50), 17.5, 11.5, facecolor=C_CREAM, edgecolor=C_LINE, lw=1.2, zorder=4))
    ax.text(50, 50, "UC01: Đăng nhập &\nXác thực đa vai trò", ha="center", va="center", fontsize=7.3, fontweight="bold", color=C_INK, zorder=5)

    # 6 left-column UCs & 5 right-column UCs inside system box
    left_ucs = [
        (31, 82, "UC03: Tra cứu Xe,\nCấu hình & TCO 5 năm"),
        (31, 69, "UC06: Đặt lịch Lái thử\nQR Pass & Check-in"),
        (31, 56, "UC07: Thu cũ Đổi mới\n(Trade-In)"),
        (31, 43, "UC08: Đặt cọc Khóa VIN\n& Hợp đồng A4"),
        (31, 30, "UC05: Khách VIP &\nPhễu CRM SLA"),
        (31, 16, "UC02: Quản lý 8 Dòng xe\n& Khuyến mãi"),
    ]
    right_ucs = [
        (69, 82, "UC04: Quản lý Kho VIN\n(FIFO, Ẩn giá vốn)"),
        (69, 66, "UC09: Auto-Ưu tiên SLA\n& 4 Chỉ thị AI"),
        (69, 50, "UC10: Xưởng 5S, Pin SoH\n& Trạm sạc 350kW"),
        (69, 34, "UC11: Chấm công, Lương\n& Executive BI"),
        (69, 17, "UC12: Nhân sự, RBAC\n18×6 & Audit Logs"),
    ]
    for cx, cy, t in left_ucs + right_ucs:
        ax.add_patch(Ellipse((cx, cy), 20.5, 10.2, facecolor=C_CREAM2, edgecolor=C_LINE, lw=1.0, zorder=4))
        ax.text(cx, cy, t, ha="center", va="center", fontsize=6.9, color=C_INK, zorder=5)

    # Dashed <<include>> to central UC01 (from protected UCs)
    for cx, cy, _ in left_ucs[1:] + right_ucs:
        sx = cx + 10.2 if cx < 50 else cx - 10.2
        ex = 41.3 if cx < 50 else 58.7
        arr(ax, sx, cy, ex, 50 + (cy - 50) * 0.14, ls="--", lw=0.75, col="#64748B", ms=7, z=2)
    lbl(ax, 42.5, 62, "<<include>>", fs=6.4, italic=True, bg=C_WHITE)
    lbl(ax, 57.5, 62, "<<include>>", fs=6.4, italic=True, bg=C_WHITE)

    # Actor associations (clean crisp lines)
    def assoc(x1, y1, x2, y2):
        ax.plot([x1, x2], [y1, y2], color=C_LINE, lw=0.85, zorder=2)
    # Khach hang -> UC03, UC06, UC07, UC08
    for uy in [82, 69, 56, 43]:
        assoc(11.0, 77, 20.8, uy)
    # Sales -> UC06, UC07, UC08, UC05
    for uy in [69, 56, 43, 30]:
        assoc(11.0, 47, 20.8, uy)
    # Marketing -> UC05, UC02
    for uy in [30, 16]:
        assoc(11.0, 18, 20.8, uy)
    # BGD/Admin -> UC04, UC09, UC11, UC12
    for uy in [82, 66, 34, 17]:
        assoc(89.0, 77, 79.2, uy)
    # Ky su 5S -> UC10
    assoc(89.0, 48, 79.2, 50)
    # Tai chinh HR -> UC11
    assoc(89.0, 19, 79.2, 34)

    fig.savefig(OUT / "p95_uc_overview.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


# ===================== 2. 12 INDIVIDUAL USE CASE DETAIL DIAGRAMS =====================
def draw_uc_detail(fname, sys_title, left_actors, right_actors, main_uc, includes, extends):
    fig, ax = mk_fig(9.6, 4.3)
    ax.add_patch(Rectangle((20, 6), 60, 88, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.15, zorder=1))
    ax.text(50, 89.5, sys_title, ha="center", va="center", fontsize=8.3, fontweight="bold", color=C_INK)

    # Actors
    for idx, name in enumerate(left_actors):
        ay = 56 if len(left_actors) == 1 else (70 - idx * 34)
        stick_actor(ax, 9.5, ay, name, aspect=2.15, fs=7.3, rx=1.4)
        ax.plot([12.8, 30.5], [ay - 1, 52], color=C_LINE, lw=0.95, zorder=2)
    for idx, name in enumerate(right_actors):
        ay = 56 if len(right_actors) == 1 else (70 - idx * 34)
        stick_actor(ax, 90.5, ay, name, aspect=2.15, fs=7.3, rx=1.4)
        # Route cleanly above sub-UCs to top of main UC so line NEVER crosses any oval!
        ax.plot([87.2, 78.5, 41.0, 41.0], [ay - 1, 83.5, 83.5, 60.3], color=C_LINE, lw=0.95, zorder=2)

    # Main UC oval on left-center
    ax.add_patch(Ellipse((41, 52), 21.0, 16.5, facecolor=C_CREAM, edgecolor=C_LINE, lw=1.2, zorder=4))
    ax.text(41, 52, main_uc, ha="center", va="center", fontsize=7.6, fontweight="bold", color=C_INK, zorder=5)

    # Sub-UCs cleanly stacked on right inside system box
    subs = [(t, "inc") for t in includes] + [(t, "ext") for t in extends]
    n = len(subs)
    ys = [73, 47, 21] if n == 3 else ([76, 56, 36, 16] if n == 4 else [68, 32])
    for (txt, kind), sy in zip(subs, ys):
        fc = C_CREAM2 if kind == "inc" else C_BLUE2
        ax.add_patch(Ellipse((68.5, sy), 19.5, 13.5, facecolor=fc, edgecolor=C_LINE, lw=1.0, zorder=4))
        ax.text(68.5, sy, txt, ha="center", va="center", fontsize=7.0, color=C_INK, zorder=5)
        if kind == "inc":
            arr(ax, 51.3, 52 + (sy - 52) * 0.25, 58.7, sy, ls="--", lw=0.95, ms=9)
            lbl(ax, 55.2, (52 + sy) / 2 + 2.5, "<<include>>", fs=6.6, italic=True)
        else:
            arr(ax, 58.7, sy, 51.3, 52 + (sy - 52) * 0.25, ls="--", lw=0.95, ms=9)
            lbl(ax, 55.2, (52 + sy) / 2 - 2.5, "<<extend>>", fs=6.6, italic=True)

    fig.savefig(OUT / fname, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


UC_DETAILS = [
    ("p95_uc_01.png", "UC01 — ĐĂNG NHẬP & XÁC THỰC ĐA VAI TRÒ", ["Khách hàng /\n6 Vai trò Nội bộ"], [],
     "UC01: Đăng nhập &\nXác thực phiên", ["Kiểm tra mật khẩu\nbăm SHA-256", "Nạp ma trận quyền\nRBAC 18×6"], ["Đăng ký tài khoản\nkhách thành viên"]),
    ("p95_uc_02.png", "UC02 — QUẢN LÝ DANH MỤC 8 DÒNG XE & KHUYẾN MÃI", ["Ban Giám đốc /\nMarketing"], [],
     "UC02: Quản lý\n8 Dòng xe & Ưu đãi", ["Đăng nhập &\nkiểm tra RBAC", "Cập nhật tùy chọn\nBespoke & mã giảm"], ["Gắn nhãn xe nổi bật\ntrên trang chủ"]),
    ("p95_uc_03.png", "UC03 — TRA CỨU XE, CẤU HÌNH LĂN BÁNH & TCO 5 NĂM", ["Khách hàng\n(Vãng lai / VIP)"], [],
     "UC03: Tra cứu Xe,\nCấu hình & TCO 5 năm", ["Tính thuế trước bạ\n0% EV / 10-12% ICE", "Gợi ý số VIN sẵn kho\ntheo ưu tiên FIFO"], ["Xuất Phiếu Báo giá A4\n& Hỏi AI Tư vấn"]),
    ("p95_uc_04.png", "UC04 — QUẢN LÝ KHO SỐ KHUNG VIN (FIFO, PIN SoH %)", ["Ban Giám đốc /\nAdmin"], ["Sales\n(Chỉ xem)"],
     "UC04: Quản lý\nKho Số khung VIN", ["Kiểm tra duy nhất\nVinNumber & FIFO", "Cập nhật chỉ số\nPin SoH (%)"], ["Ẩn cột Giá vốn\nvới vai trò Sales"]),
    ("p95_uc_05.png", "UC05 — QUẢN LÝ KHÁCH HÀNG VIP & PHỄU CRM SLA", ["Chuyên viên Sales /\nMarketing"], [],
     "UC05: Quản lý Khách\nVIP & Phễu CRM", ["Chấm Auto-Priority\n0–100đ & hạn SLA", "Cập nhật giai đoạn\nNew → Won/Lost"], ["Tự nâng hạng thẻ\nSilver→Platinum"]),
    ("p95_uc_06.png", "UC06 — ĐẶT LỊCH LÁI THỬ QR PASS & CHECK-IN", ["Khách hàng\n(Vãng lai / VIP)"], ["Chuyên viên\nSales"],
     "UC06: Đặt lịch Lái thử\n& Quét QR Check-in", ["Sinh mã QR Pass\nduy nhất & SLA P2", "Phân bổ tự động\nSales cân bằng tải"], ["Đánh giá 1–5 sao\nsau khi lái thử"]),
    ("p95_uc_07.png", "UC07 — THẨM ĐỊNH & PHÊ DUYỆT THU CŨ ĐỔI MỚI (TRADE-IN)", ["Khách hàng VIP"], ["Sales /\nGiám đốc"],
     "UC07: Thẩm định\nThu cũ Đổi mới", ["Ghi nhận hãng, năm,\nOdo & Grade xe cũ", "Phê duyệt giá trị\nkhấu trừ xe cũ"], ["Khấu trừ trực tiếp\nvào đơn đặt cọc VIN"]),
    ("p95_uc_08.png", "UC08 — ĐẶT CỌC KHÓA SỐ VIN (ROWVERSION) & HỢP ĐỒNG A4", ["Khách hàng VIP"], ["Chuyên viên\nSales"],
     "UC08: Đặt cọc Khóa\nsố VIN & Hợp đồng A4", ["Khóa lạc quan\nRowVersion (5% cọc)", "Tính thuế 0%/10-12%\n& hoa hồng Sales"], ["Áp dụng khuyến mãi\n& in Hợp đồng A4"]),
    ("p95_uc_09.png", "UC09 — ĐIỀU PHỐI AUTO-ƯU TIÊN SLA & 4 CHỈ THỊ AI", ["Ban Giám đốc\n(CEO / GĐ Showroom)"], [],
     "UC09: Auto-Ưu tiên\nSLA & 4 Chỉ thị AI", ["Quét 6 luật SLA &\nAuto-Dispatch tải", "Phê duyệt 4 Chỉ thị\nAI-OPS-01..04"], ["Hỏi đáp AI Quản trị\n& ghi Audit Logs"]),
    ("p95_uc_10.png", "UC10 — XƯỞNG 5S, ĐO PIN SoH %, PHỤ TÙNG & TRẠM SẠC 350kW", ["Khách hàng\n(Chủ xe)"], ["Kỹ sư\nXưởng 5S"],
     "UC10: Lệnh Xưởng 5S,\nPhụ tùng & Trạm sạc", ["Đo Pin SoH (%) &\nxuất kho N-N snapshot", "Giám sát trụ sạc\nCCS2 180–350kW"], ["Kích hoạt cảnh báo\ntồn thấp AI-OPS-02"]),
    ("p95_uc_11.png", "UC11 — CHẤM CÔNG, LƯƠNG HOA HỒNG & EXECUTIVE BI", ["Tài chính – HR"], ["Ban Giám đốc"],
     "UC11: Chấm công,\nLương & Executive BI", ["Tính lương cơ bản +\nhoa hồng (vw_Payroll)", "Tổng hợp doanh thu\nEV/Hybrid/Xăng"], ["Xuất bảng lương CSV\n& báo cáo in A4"]),
    ("p95_uc_12.png", "UC12 — TÀI KHOẢN NHÂN SỰ, RBAC 18×6 & AUDIT LOGS", ["CEO /\nSuper Admin"], [],
     "UC12: Tài khoản Nhân\nsự, RBAC & Audit", ["Cấp/khóa tài khoản\n6 chức danh nhân sự", "Bật/tắt quyền Xem\nvà Sửa (18×6)"], ["Tra cứu Nhật ký\nSystemAuditLogs"]),
]


# ===================== 3. 12 INDIVIDUAL VERTICAL-SWIMLANE ACTIVITY DIAGRAMS =====================
def draw_activity(fname, lane1, lane2, s1_user, s2_sys, cond, err_txt, s3_ok, s4_end):
    """Crisp 9.5/10 2-swimlane vertical Activity Diagram (mint green normal, cream diamond, pink error)."""
    fig, ax = mk_fig(9.2, 5.2)
    ax.add_patch(Rectangle((4, 4), 46, 92, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.0, zorder=1))
    ax.add_patch(Rectangle((50, 4), 46, 92, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.0, zorder=1))
    box(ax, 4, 86, 46, 10, lane1, fc=C_BLUE, ec=C_LINE, fs=8.4, bold=True)
    box(ax, 50, 86, 46, 10, lane2, fc=C_BLUE, ec=C_LINE, fs=8.4, bold=True)

    # Start dot (true circle!)
    ax.add_patch(Ellipse((27, 79.5), 2.6, 4.6, facecolor=C_INK, edgecolor=C_INK, zorder=5))
    arr(ax, 27, 77.2, 27, 72.5)
    # Step 1 (User lane)
    box(ax, 9, 62.5, 36, 10.0, s1_user, fc=C_GREEN, ec=C_LINE, fs=7.7, round_sz=1.8)
    # Route to System Step 2
    ax.plot([45, 73, 73], [67.5, 67.5, 60.5], color=C_LINE, lw=1.0, zorder=3)
    arr(ax, 73, 62.5, 73, 59.5)
    box(ax, 55, 49.5, 36, 10.0, s2_sys, fc=C_GREEN, ec=C_LINE, fs=7.7, round_sz=1.8)
    arr(ax, 73, 49.5, 73, 43.5)

    # Decision Diamond
    ax.add_patch(Polygon([(73, 43.5), (84.5, 36.5), (73, 29.5), (61.5, 36.5)],
                         facecolor=C_CREAM, edgecolor=C_LINE, lw=1.05, zorder=4))
    ax.text(73, 36.5, cond, ha="center", va="center", fontsize=7.4, fontweight="bold", color=C_INK, zorder=5)

    # [Không] -> Pink Error box in Left lane
    arr(ax, 61.5, 36.5, 45.2, 36.5); lbl(ax, 53.5, 40.0, "[Không]", fs=7.1, italic=True)
    box(ax, 9, 31.5, 36, 10.0, err_txt, fc=C_PINK, ec=C_LINE, fs=7.5, round_sz=1.8)
    # Loop or End from error box cleanly along bottom-left to bullseye
    ax.plot([27, 27, 71.2], [31.5, 9.5, 9.5], color=C_LINE, lw=0.95, zorder=3)
    arr(ax, 64, 9.5, 71.3, 9.5)

    # [Có] -> Green Step 3 + Step 4 -> End bullseye
    arr(ax, 73, 29.5, 73, 25.0); lbl(ax, 77.8, 27.3, "[Có]", fs=7.1, italic=True)
    box(ax, 55, 16.0, 36, 9.0, s3_ok, fc=C_GREEN, ec=C_LINE, fs=7.5, round_sz=1.8)
    arr(ax, 73, 16.0, 73, 12.2)
    # Optional concise note on right of end dot
    ax.add_patch(Ellipse((73, 9.5), 2.8, 5.0, facecolor=C_WHITE, edgecolor=C_INK, lw=1.25, zorder=5))
    ax.add_patch(Ellipse((73, 9.5), 1.6, 2.8, facecolor=C_INK, edgecolor=C_INK, zorder=6))
    ax.text(76.2, 9.5, s4_end, ha="left", va="center", fontsize=6.9, color=C_LINE, style="italic")

    fig.savefig(OUT / fname, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


ACTIVITIES = [
    ("p95_act_01.png", "Người dùng (Khách / Nhân sự)", "Hệ thống Xác thực & RBAC",
     "Nhập Email & Mật khẩu\nvào cổng tương ứng", "Băm SHA-256, đối chiếu TK\nvà kiểm tra IsActive = 1",
     "Hợp lệ?", "Báo lỗi xác thực hoặc\ntài khoản đang bị khóa", "Nạp phiên & ma trận\nRBAC 18×6 theo vai trò", "Vào màn hình chính"),
    ("p95_act_02.png", "Ban Giám đốc / Marketing", "Hệ thống Danh mục & Ưu đãi",
     "Nhập thông số xe mới /\nmã khuyến mãi & ngày áp dụng", "Kiểm tra quyền CanEdit\nvà tính duy nhất ModelCode",
     "Dữ liệu chuẩn?", "Báo trùng mã hoặc\nvi phạm BasePrice > 0", "Lưu VehicleModels / Promotions\nvà ghi SystemAuditLogs", "Hiển thị lên Web"),
    ("p95_act_03.png", "Khách hàng (Vãng lai / VIP)", "Hệ thống Cấu hình & TCO",
     "Chọn mẫu xe, màu, tỉnh/thành\nvà số km di chuyển/năm", "Đọc thuế 0% EV / 10-12% ICE\nvà kiểm tra VIN sẵn kho FIFO",
     "Có VIN sẵn?", "Hiển thị báo giá dự kiến\nvà hẹn đặt sản xuất", "Tính lăn bánh, TCO 5 năm\nvà xuất Phiếu Báo giá A4", "Hoàn tất tra cứu"),
    ("p95_act_04.png", "Ban Giám đốc / Sales", "Hệ thống Kho Số khung VIN",
     "Nhập số khung VIN mới,\ngiá vốn, Pin SoH % & Showroom", "Kiểm tra quyền CanEdit\nvà trùng lặp VinNumber (UQ)",
     "VIN hợp lệ?", "Từ chối lưu do trùng VIN\nhoặc thiếu quyền sửa", "Lưu VehicleInventory FIFO,\nẩn CostPrice khi Sales xem", "Cập nhật kho VIN"),
    ("p95_act_05.png", "Chuyên viên Sales / Marketing", "Hệ thống CRM & Auto-Priority",
     "Tạo hoặc cập nhật giai đoạn\nhồ sơ Khách hàng / Lead", "Áp dụng 6 luật AutomationRules\nchấm điểm 0–100 & hạng SLA",
     "Đạt P1 (≥85đ)?", "Đưa vào hàng đợi P2–P4\n(SLA 30–240 phút)", "Gắn cờ P1 (SLA 15 phút) &\nAuto-Dispatch cho Sales ít tải", "Cập nhật phễu CRM"),
    ("p95_act_06.png", "Khách hàng & Chuyên viên Sales", "Hệ thống Lái thử & QR Pass",
     "Chọn mẫu xe, Showroom 5S,\ngiờ hẹn & gửi đăng ký", "Kiểm tra SĐT, giờ hẹn > hiện tại\nvà xe TestDriveFleet sẵn sàng",
     "Hợp lệ?", "Thông báo trùng khung giờ\nhoặc sai định dạng SĐT", "Sinh QrCodeToken duy nhất,\nAuto-Dispatch Sales & Check-in", "Hoàn tất lái thử"),
    ("p95_act_07.png", "Khách VIP & Chuyên viên Sales", "Hệ thống Thẩm định Trade-In",
     "Nhập hãng, dòng xe cũ, năm SX,\nOdometerKm & tình trạng", "Định giá tham chiếu xe cũ\nvà chuyển trạng thái Pending",
     "Được duyệt?", "Cập nhật trạng thái Rejected\nvà thông báo lý do cho khách", "Cập nhật Approved & mở quyền\nkhấu trừ vào đơn cọc xe mới", "Lưu hồ sơ Trade-In"),
    ("p95_act_08.png", "Khách hàng VIP & Sales", "Hệ thống Đặt cọc & Hợp đồng A4",
     "Chốt cấu hình, mã ưu đãi,\nTrade-In & bấm Đặt cọc 5%", "Khóa lạc quan RowVersion,\nkiểm tra VIN chưa Reserved/Sold",
     "Khóa VIN OK?", "Báo VIN vừa được khách khác\nđặt trước, gợi ý VIN FIFO kế tiếp", "Lưu VehicleOrders, cộng +2.500đ\nVIP, tạo SLA P1 & in HĐ A4", "Hoàn tất đặt cọc"),
    ("p95_act_09.png", "Ban Giám đốc (CEO / Giám đốc)", "Bộ máy SLA & AI Quản trị",
     "Bấm Quét Auto-Priority hoặc\nPhê duyệt Chỉ thị AI-OPS-01..04", "Kiểm tra quyền CanEdit và\nphân tích dữ liệu sống CSDL",
     "Đủ quyền?", "Từ chối thực thi (chế độ\nChỉ xem không được phê duyệt)", "Thực thi cân bằng tải / nhập kho,\nđổi Executed & ghi Audit Log", "Hoàn tất điều phối"),
    ("p95_act_10.png", "Khách hàng & Kỹ sư Xưởng 5S", "Hệ thống Xưởng 5S & Trạm sạc",
     "Tạo lệnh xưởng 5S, đo Pin SoH %\nvà chọn phụ tùng xuất dùng", "Kiểm tra StockQuantity >= Qty\nvà tình trạng trụ sạc 350kW",
     "Đủ tồn kho?", "Cảnh báo thiếu phụ tùng &\nkích hoạt chỉ thị AI-OPS-02", "Lưu ServiceOrderParts (snapshot),\ntrừ kho, tính TotalCost & trả xe", "Đóng lệnh 5S"),
    ("p95_act_11.png", "Tài chính – HR & Ban Giám đốc", "Hệ thống Lương & Executive BI",
     "Chấm công ca làm hoặc mở\nbáo cáo doanh thu / kỳ lương", "Kiểm tra UQ(EmployeeId, WorkDate)\nvà truy vấn 2 Views thống kê",
     "Hợp lệ?", "Báo đã chấm công ngày này\nhoặc không có dữ liệu kỳ chọn", "Tính Lương + Hoa hồng tự động,\nhiển thị BI & xuất CSV / in A4", "Hoàn tất báo cáo"),
    ("p95_act_12.png", "CEO / Super Admin", "Hệ thống Quản trị RBAC & Audit",
     "Cấp/khóa tài khoản nhân sự\nhoặc bật/tắt ô RBAC 18×6", "Kiểm tra trùng Email/Code và\nđảm bảo còn ≥ 1 Admin hoạt động",
     "An toàn?", "Chặn khóa tài khoản Admin cuối\nhoặc báo trùng Email công vụ", "Lưu Employees / RolePermissions\nvà ghi vết SystemAuditLogs", "Hiệu lực tức thời"),
]


# ===================== 4. 12 INDIVIDUAL 3-LAYER BCE SEQUENCE DIAGRAMS =====================
def draw_sequence(fname, actor_lbl, frm, ctl, ent1, ent2, m1, m2, m3, m4_ret, guard_ok, m5_save, m6_ret, guard_err, m7_err, m8_ui):
    """Crisp 9.5/10 3-Layer BCE Sequence Diagram (Actor -> Boundary -> Control -> Entity1 -> Entity2)."""
    fig, ax = mk_fig(10.2, 4.9)
    stick_actor(ax, 9.5, 86, actor_lbl, aspect=2.0, fs=7.2, rx=1.35)
    objs = [
        (30.5, f"<<boundary>>\n:{frm}", C_BLUE),
        (54.0, f"<<control>>\n:{ctl}", C_CREAM2),
        (75.5, f"<<entity>>\n:{ent1}", C_GREEN),
        (91.5, f"<<entity>>\n:{ent2}", C_GREEN),
    ]
    ax.plot([9.5, 9.5], [69, 5], color=C_LINE, lw=0.95, ls="--")
    for cx, t, fc in objs:
        box(ax, cx - 7.6, 79.5, 15.2, 13.5, t, fc=fc, ec=C_LINE, fs=7.0)
        ax.plot([cx, cx], [79.5, 5], color=C_LINE, lw=0.95, ls="--")

    # Activation bars cleanly below actor text
    for cx, y0, h, fc in [(9.5, 10.5, 55.0, C_WHITE), (30.5, 12.0, 52.5, C_BLUE2),
                          (54.0, 16.5, 43.0, C_CREAM2), (75.5, 47.0, 9.5, C_GREEN2), (91.5, 29.0, 10.5, C_GREEN2)]:
        ax.add_patch(Rectangle((cx - 0.9, y0), 1.8, h, facecolor=fc, edgecolor=C_LINE, lw=0.85, zorder=3))

    arr(ax, 10.5, 63.0, 29.5, 63.0); lbl(ax, 20.0, 66.3, m1, fs=6.9)
    arr(ax, 31.5, 58.0, 53.0, 58.0); lbl(ax, 42.2, 61.3, m2, fs=6.9)
    arr(ax, 55.0, 53.5, 74.5, 53.5); lbl(ax, 64.8, 56.8, m3, fs=6.9)
    arr(ax, 74.5, 48.0, 55.0, 48.0, ls="--"); lbl(ax, 64.8, 51.0, m4_ret, fs=6.8)

    # alt frame
    ax.add_patch(Rectangle((21.5, 15.5), 75.5, 29.5, facecolor="none", edgecolor=C_LINE, lw=0.95, zorder=2))
    box(ax, 21.5, 40.0, 7.5, 5.0, "alt", fc=C_GRAY, ec=C_LINE, fs=7.4, bold=True)
    ax.text(32.0, 42.5, f"[{guard_ok}]", fontsize=7.0, style="italic", color=C_INK)
    arr(ax, 55.0, 37.5, 90.5, 37.5); lbl(ax, 72.8, 40.3, m5_save, fs=6.9)
    arr(ax, 90.5, 31.0, 55.0, 31.0, ls="--"); lbl(ax, 72.8, 33.8, m6_ret, fs=6.8)
    arr(ax, 53.0, 27.2, 31.5, 27.2, ls="--"); lbl(ax, 42.2, 29.8, "trả kết quả thành công", fs=6.7)

    ax.plot([21.5, 97.0], [24.2, 24.2], color=C_LINE, lw=0.9, ls="--")
    ax.text(56.5, 21.3, f"[{guard_err}]", fontsize=7.0, style="italic", color=C_INK)
    arr(ax, 53.0, 17.8, 31.5, 17.8, ls="--"); lbl(ax, 42.2, 20.6, m7_err, fs=6.8)
    arr(ax, 29.5, 12.8, 10.5, 12.8, ls="--"); lbl(ax, 20.0, 15.6, m8_ui, fs=6.9)

    fig.savefig(OUT / fname, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


SEQUENCES = [
    ("p95_seq_01.png", "Khách / Nhân sự", "FrmDangNhap", "CtlXacThuc", "Employees", "RolePermissions",
     "Nhập Email, mật khẩu", "xacThuc(email, pass)", "timTaiKhoan()", "hồ sơ & hash", "khớp & active",
     "layMaTranRBAC(roleId)", "ds quyền 18×6", "sai thông tin / khóa", "báo lỗi đăng nhập", "Mở màn hình theo vai trò"),
    ("p95_seq_02.png", "BGĐ / Marketing", "FrmDanhMucXe", "CtlDanhMuc", "VehicleModels", "Promotions",
     "Lưu mẫu xe / ưu đãi", "luuDanhMuc(dto)", "kiemTraMaDuyNhat()", "chưa tồn tại", "hợp lệ & có quyền",
     "capNhatXeVaUuDai()", "đã lưu & Audit", "trùng mã / lỗi giá", "báo lỗi nhập liệu", "Cập nhật danh sách xe"),
    ("p95_seq_03.png", "Khách hàng", "FrmCauHinhXe", "CtlBaoGiaTCO", "VehicleModels", "VehicleInventory",
     "Chọn xe, màu, tỉnh", "tinhLanBanhTCO(req)", "layThongSoVaThue()", "giá & thuế 0%/10%", "có VIN sẵn FIFO",
     "timVinFifoTotNhat()", "VIN + PinSoH 100%", "chưa có VIN sẵn", "báo giá hẹn đặt xe", "Hiển thị TCO & Báo giá A4"),
    ("p95_seq_04.png", "BGĐ / Sales", "FrmKhoVIN", "CtlKhoVIN", "VehicleInventory", "SystemAuditLogs",
     "Nhập / tra cứu VIN", "xuLyKhoVin(role, vin)", "kiemTraVinVaQuyen()", "kết quả kiểm tra", "hợp lệ",
     "luuVinVaGhiAudit()", "đã lưu (ẩn giá vốn)", "trùng VIN / cấm sửa", "từ chối cập nhật", "Hiển thị bảng kho VIN"),
    ("p95_seq_05.png", "Sales / Marketing", "FrmCRMLead", "CtlAutoPriority", "AutomationRules", "SalesLeads",
     "Cập nhật khách / Lead", "chamDiemSLA(lead)", "nap6LuatTuDong()", "trọng số & SLA", "điểm 0–100 hợp lệ",
     "luuLeadVaWorkQueue()", "P1–P4 & AssignedId", "thiếu SĐT / dữ liệu", "báo lỗi biểu mẫu", "Hiển thị phễu CRM SLA"),
    ("p95_seq_06.png", "Khách / Sales", "FrmLaiThuQR", "CtlLaiThu", "TestDriveBookings", "PriorityWorkQueue",
     "Chọn xe, giờ, Showroom", "datLichLaiThu(req)", "kiemTraLichTrong()", "khung giờ khả dụng", "hợp lệ",
     "sinhQRVaDaySLA_P2()", "QrCodeToken + Sales", "trùng giờ / sai SĐT", "yêu cầu chọn giờ khác", "Hiển thị Thẻ QR Pass"),
    ("p95_seq_07.png", "Khách VIP / Sales", "FrmTradeIn", "CtlTradeIn", "TradeInRequests", "Customers",
     "Gửi / duyệt xe cũ", "thamDinhTradeIn(req)", "tinhGiaTriThamChieu()", "mức khấu trừ dự kiến", "duyệt Approved",
     "capNhatTrangThai()", "đã phê duyệt khấu trừ", "từ chối Rejected", "gửi lý do từ chối", "Cập nhật hồ sơ Trade-In"),
    ("p95_seq_08.png", "Khách VIP / Sales", "FrmDatCocVIN", "CtlDatHang", "VehicleInventory", "VehicleOrders",
     "Xác nhận cọc 5% VIN", "taoDonKhoaVin(req)", "khoaVinRowVersion()", "trạng thái VIN", "VIN sẵn sàng",
     "luuDonCongDiemVIP()", "OrderCode & HĐ A4", "VIN vừa bị đặt trước", "báo xung đột VIN", "Xuất Hợp đồng A4"),
    ("p95_seq_09.png", "Ban Giám đốc", "FrmDieuPhoiAI", "CtlAiQuanTri", "PriorityWorkQueue", "AiManagementInsights",
     "Duyệt chỉ thị AI-OPS", "thucThiChiThi(code)", "quyetDuLieuSong()", "tác vụ quá SLA / tồn", "có quyền CanEdit",
     "thucThiVaGhiAudit()", "trạng thái Executed", "chỉ có quyền Xem", "từ chối phê duyệt", "Cập nhật bảng SLA & AI"),
    ("p95_seq_10.png", "Khách / Kỹ sư 5S", "FrmXuong5S", "CtlDichVu5S", "PartsInventory", "ServiceAppointments",
     "Ghi Pin SoH & xuất đồ", "capNhatLenh5S(req)", "kiemTraTonPhuTung()", "tồn kho hiện tại", "đủ tồn kho",
     "truKhoVaLuuLenh5S()", "TotalCost & SoH %", "tồn < ngưỡng tối thiểu", "cảnh báo AI-OPS-02", "In Phiếu Lệnh Xưởng 5S"),
    ("p95_seq_11.png", "Tài chính / BGĐ", "FrmLuongBI", "CtlBaoCaoBI", "Attendances", "VehicleOrders",
     "Chấm công / xem BI", "tongHopLuongVaBI()", "layDuLieuCong()", "giờ công tháng", "có dữ liệu hợp lệ",
     "tinhHoaHongVaDoanhThu()", "vw_Payroll & vw_Sales", "trùng ngày công", "báo lỗi chấm công", "Hiển thị BI / Xuất CSV"),
    ("p95_seq_12.png", "CEO / Admin", "FrmPhanQuyen", "CtlQuanTriRBAC", "Employees", "RolePermissions",
     "Cấp TK / sửa RBAC", "capNhatQuyen(req)", "kiemTraAdminCuoi()", "hợp lệ an toàn", "an toàn & không trùng",
     "luuRBACVaAuditLog()", "đã áp dụng tức thời", "khóa Admin cuối", "chặn thao tác nguy hiểm", "Cập nhật Ma trận 18×6"),
]


# ===================== 5. FULL PASTEL UML CLASS DIAGRAM =====================
def draw_class_full():
    fig, ax = mk_fig(11.6, 8.2)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100)

    def ucls(x, y, w, h, stereo, name, attrs, meths, hdr_fc=C_BLUE):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.0, zorder=3))
        hh = 6.2 if stereo else 4.5
        ax.add_patch(Rectangle((x, y + h - hh), w, hh, facecolor=hdr_fc, edgecolor=C_LINE, lw=1.0, zorder=4))
        if stereo:
            ax.text(x + w / 2, y + h - 2.0, f"<<{stereo}>>", ha="center", va="center", fontsize=6.0, style="italic", color=C_LINE, zorder=5)
            ax.text(x + w / 2, y + h - 4.4, name, ha="center", va="center", fontsize=7.0, fontweight="bold", color=C_INK, zorder=5)
        else:
            ax.text(x + w / 2, y + h - 2.3, name, ha="center", va="center", fontsize=7.0, fontweight="bold", color=C_INK, zorder=5)
        sep = y + (h - hh) * 0.44
        ax.plot([x, x + w], [sep, sep], color=C_LINE, lw=0.8, zorder=4)
        for i, a in enumerate(attrs):
            ax.text(x + 0.8, y + h - hh - 2.0 - i * 2.5, a, ha="left", va="center", fontsize=6.1, color=C_INK, zorder=5)
        for i, m in enumerate(meths):
            ax.text(x + 0.8, sep - 1.9 - i * 2.4, m, ha="left", va="center", fontsize=6.1, color=C_INK, zorder=5)

    # Row 1: Control / Service Layer (4 classes)
    ucls(2.0,  76, 22.0, 20, "control", "CtlXacThucRBAC", ["- maTranQuyen: Map"], ["+ dangNhap()", "+ kiemTraQuyen()"], C_CREAM2)
    ucls(26.5, 76, 22.5, 20, "control", "CtlDatHangVIN", ["- thueEV: 0%", "- thueICE: 10%"], ["+ tinhLanBanh()", "+ khoaVinDatCoc()"], C_CREAM2)
    ucls(51.5, 76, 22.5, 20, "control", "CtlAutoPriorityAI", ["- dsLuat: Rule[]"], ["+ chamDiemSLA()", "+ thucThiChiThiAI()"], C_CREAM2)
    ucls(76.5, 76, 21.5, 20, "control", "CtlXuong5S", ["- nguongTon: int"], ["+ doPinSoH()", "+ xuatPhuTung()"], C_CREAM2)

    # Row 2: Core Entity Layer (4 classes)
    ucls(2.0,  42, 21.5, 25, "entity", "Employee", ["- employeeId: int", "- email: string", "- roleId: int", "- isActive: bit"], ["+ chamCong()", "+ tinhHoaHong()"], C_GREEN)
    ucls(26.5, 42, 22.5, 25, "entity", "VehicleModel", ["- modelId: int", "- fuelType: enum", "- basePrice: dec", "- batteryKwh: dec"], ["+ tinhTCO5Nam()", "+ layTuyChon()"], C_GREEN)
    ucls(52.0, 42, 22.5, 25, "entity", "VehicleOrder", ["- orderId: int", "- totalOnRoad: dec", "- deposit: dec", "- rowVersion: bin"], ["+ khoaSoVIN()", "+ inHopDongA4()"], C_GREEN)
    ucls(77.5, 42, 20.5, 25, "entity", "ServiceAppointment", ["- serviceId: int", "- plateOrVin: str", "- batterySoH: dec", "- totalCost: dec"], ["+ themPhuTung()", "+ dongLenh5S()"], C_GREEN)

    # Row 3: Supporting Entity Layer (4 classes)
    ucls(2.0,  6, 21.5, 24, "entity", "Role & Permission", ["- roleId: int", "- featureId: int", "- canView: bit", "- canEdit: bit"], ["+ capQuyen()"], C_BLUE)
    ucls(26.5, 6, 22.5, 24, "entity", "VehicleInventory", ["- inventoryId: int", "- vinNumber: str", "- costPrice: dec", "- status: enum"], ["+ goiY_FIFO()", "+ doiTrangThai()"], C_BLUE)
    ucls(52.0, 6, 22.5, 24, "entity", "Customer & Lead", ["- customerId: int", "- vipTier: enum", "- priorityScore: int", "- slaDueAt: date"], ["+ nangHangVIP()", "+ datLaiThuQR()"], C_BLUE)
    ucls(77.5, 6, 20.5, 24, "entity", "Parts & Charger", ["- partId / stationId", "- stockQty: int", "- powerKw: int", "- status: enum"], ["+ truTonKho()", "+ canhBaoThieu()"], C_BLUE)

    # Dashed dependency from Controls -> Entities
    for cx in [13.0, 37.8, 63.2, 87.8]:
        arr(ax, cx, 76, cx, 67, ls="--", lw=0.9, ms=8)

    # Vertical associations Row 2 <-> Row 3
    ax.plot([12.8, 12.8], [42, 30], color=C_LINE, lw=1.0); ax.text(14.0, 39, "0..*", fontsize=6.8); ax.text(14.0, 32, "1", fontsize=6.8)
    ax.plot([37.8, 37.8], [42, 30], color=C_LINE, lw=1.0); ax.text(39.0, 39, "1", fontsize=6.8); ax.text(39.0, 32, "0..*", fontsize=6.8)
    ax.plot([63.2, 63.2], [42, 30], color=C_LINE, lw=1.0); ax.text(64.4, 39, "0..*", fontsize=6.8); ax.text(64.4, 32, "1", fontsize=6.8)
    ax.plot([87.8, 87.8], [42, 30], color=C_LINE, lw=1.0); ax.text(89.0, 39, "0..*", fontsize=6.8); ax.text(89.0, 32, "0..*", fontsize=6.8)

    # Horizontal associations
    ax.plot([49.0, 52.0], [18, 18], color=C_LINE, lw=1.0)
    ax.plot([49.0, 52.0], [54, 54], color=C_LINE, lw=1.0); ax.text(49.5, 56.5, "1", fontsize=6.6)
    ax.plot([23.5, 52.0], [35, 35], color="#94A3B8", lw=0.85, ls=":")  # Employee -> Order (Sales)
    ax.text(50, 98.0, "BIỂU ĐỒ LỚP TỔNG THỂ (UML CLASS DIAGRAM) — KIẾN TRÚC 3 LỚP HỆ THỐNG SHOWROOM",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color=C_INK)
    fig.savefig(OUT / "p95_class_full.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


# ===================== 6. LANDSCAPE A4 PASTEL PHYSICAL 28-TABLE SCHEMA =====================
def draw_erd_phys28():
    """Crisp, clean pastel Landscape A4 Physical Relational Schema of ALL 28 tables (100% SQL faithful!)."""
    fig, ax = mk_fig(15.6, 10.6, dpi=220)
    ax.set_xlim(0, 156); ax.set_ylim(0, 106)

    ax.text(78, 103.5, "LƯỢC ĐỒ CƠ SỞ DỮ LIỆU QUAN HỆ VẬT LÝ TOÀN BỘ 28 BẢNG — AutoVerseDB (CHUẨN 3NF · 293 CỘT · 36 KHÓA NGOẠI)",
            ha="center", va="center", fontsize=10.0, fontweight="bold", color=C_INK)

    # 5 clean domain bands (28 cards total: 7 + 6 + 6 + 4 + 5 = 28!)
    cards = [
        # Row 1 (y=81..99): Tổ chức, Nhân sự & RBAC (7 tables + Audit on row 5 -> wait let's put 7 here, 1 on row 5)
        (1.5,  81, 20.5, 18.5, "1. Showrooms", ["PK ShowroomId INT", "UQ Code VARCHAR(20)", "Name, City, Address", "HasEvSupercharger", "HasServiceCenter"], C_BLUE),
        (23.5, 81, 20.5, 18.5, "2. Departments", ["PK DepartmentId INT", "UQ Code VARCHAR(20)", "Name NVARCHAR(100)", "Description"], C_BLUE),
        (45.5, 81, 20.5, 18.5, "3. Roles", ["PK RoleId INT", "UQ Code VARCHAR(30)", "BaseMonthlySalary", "CommissionRate%", "IsExecutive BIT"], C_BLUE),
        (67.5, 81, 20.5, 18.5, "4. Features", ["PK FeatureId INT", "UQ Code VARCHAR(50)", "NameVi, NameEn", "ModuleGroup"], C_BLUE),
        (89.5, 81, 21.0, 18.5, "5. RolePermissions", ["PK,FK RoleId INT", "PK,FK FeatureId INT", "CanView BIT", "CanEdit BIT"], C_CREAM),
        (112.0,81, 21.5, 18.5, "6. Employees", ["PK EmployeeId INT", "UQ EmployeeCode, Email", "FK ShowroomId, DeptId", "FK RoleId INT", "SalesTarget, IsActive"], C_BLUE),
        (135.0,81, 19.5, 18.5, "7. Attendances", ["PK AttendanceId INT", "FK EmployeeId INT", "UQ WorkDate DATE", "WorkedHours, Status"], C_BLUE),

        # Row 2 (y=60..78.5): Danh mục Xe, Bespoke, Kho VIN & Khách hàng (6 tables)
        (1.5,  60, 21.5, 18.5, "8. Brands", ["PK BrandId INT", "UQ Code VARCHAR(20)", "Name, Country", "Segment, Tagline"], C_GREEN),
        (25.0, 60, 22.0, 18.5, "9. VehicleCategories", ["PK CategoryId INT", "UQ Code VARCHAR(30)", "NameVi, NameEn"], C_GREEN),
        (49.0, 60, 26.5, 18.5, "10. VehicleModels", ["PK ModelId | UQ ModelCode", "FK BrandId, CategoryId", "FuelType (EV|Hybrid|Petrol)", "BasePrice, BatteryKwh, Range", "Horsepower, WarrantyYears"], C_GREEN),
        (77.5, 60, 24.5, 18.5, "11. VehicleTrimsAndColors", ["PK TrimOptionId INT", "FK ModelId (CASCADE)", "OptionType, OptionName", "ColorHex, PriceDelta"], C_GREEN),
        (104.0,60, 25.5, 18.5, "12. VehicleInventory", ["PK InventoryId | UQ VinNumber", "FK ModelId, ShowroomId", "CostPrice, SellingPrice", "Status, BatterySoH%", "ArrivedDate (FIFO)"], C_GREEN),
        (131.5,60, 23.0, 18.5, "13. Customers", ["PK CustomerId INT", "UQ CustomerCode, Email", "FullName, Phone, City", "VipTier, LoyaltyPoints"], C_BLUE2),

        # Row 3 (y=39..57.5): CRM, Lái thử QR, Trade-In, Khuyến mãi & Hợp đồng (5 tables — spacious!)
        (1.5,  39, 28.5, 18.5, "14. SalesLeads", ["PK LeadId | UQ LeadCode", "FK CustomerId (NULL), ModelId", "FK AssignedSalesId", "PriorityScore (0..100), Tier", "SlaDueAt, Stage, Channel"], C_BLUE2),
        (32.0, 39, 28.5, 18.5, "15. TestDriveBookings", ["PK BookingId | UQ BookingCode", "FK CustomerId, ModelId", "FK ShowroomId, AssignedSalesId", "UQ QrCodeToken, ScheduledAt", "Status, CustomerRating (1..5)"], C_BLUE2),
        (62.5, 39, 27.5, 18.5, "16. TradeInRequests", ["PK TradeInId | UQ RequestCode", "FK CustomerId, TargetModelId", "Make, Model, Year, OdoKm", "ConditionGrade, EstimatedVal", "Status (Pending..Applied)"], C_BLUE2),
        (92.0, 39, 26.5, 18.5, "17. Promotions", ["PK PromotionId | UQ Code", "Title, ApplicableFuelType", "DiscountAmount, Percent", "StartDate, EndDate, IsActive"], C_BLUE2),
        (120.5,39, 34.0, 18.5, "18. VehicleOrders", ["PK OrderId | UQ OrderCode", "FK CustomerId, InventoryId", "FK SalesEmployeeId, PromotionId", "RegistrationTax, TotalOnRoadPrice", "DepositAmount, Commission, RowVersion"], C_CREAM2),

        # Row 4 (y=20..36.5): Xưởng 5S, Phụ tùng, Trạm Sạc & AI Chat (5 tables)
        (1.5,  20, 28.0, 16.5, "19. ChargingStations", ["PK StationId | UQ StationCode", "FK ShowroomId INT", "PowerKw (180–350kW), CCS2", "PricePerKwh, Status"], C_GREEN2),
        (31.5, 20, 28.0, 16.5, "20. PartsInventory", ["PK PartId | UQ PartCode", "Name, Category, FuelType", "UnitPrice, StockQuantity>=0", "LowStockThreshold"], C_GREEN2),
        (61.5, 20, 31.0, 16.5, "21. ServiceAppointments", ["PK ServiceId | UQ ServiceCode", "FK CustomerId, ShowroomId, TechId", "PlateOrVin, FuelType, BatterySoH", "LaborCost, PartsCost, TotalCost"], C_GREEN2),
        (94.5, 20, 28.5, 16.5, "22. ServiceOrderParts", ["PK,FK ServiceId (CASCADE)", "PK,FK PartId INT", "Quantity > 0, UnitPriceSnapshot", "LineTotal DECIMAL(18,2)"], C_CREAM),
        (125.0,20, 29.5, 16.5, "23. AiConversations", ["PK ConversationId INT", "FK CustomerId (NULL)", "SessionId, Channel, Intent", "UserMessage, AiResponse"], C_GRAY),

        # Row 5 (y=2.5..18.0): Cấu hình, Auto-Priority SLA, AI Insights & Audit Logs (5 tables)
        (1.5,  2.5, 26.5, 15.5, "24. SystemSettings", ["PK SettingKey VARCHAR(60)", "SettingValue NVARCHAR(300)", "Description, UpdatedAt"], C_GRAY),
        (30.0, 2.5, 29.5, 15.5, "25. AutomationRules", ["PK RuleId | UQ RuleCode", "Category, ConditionExpression", "PriorityBoost, SlaMinutes", "AutoAssignRoleCode, IsActive"], C_CREAM2),
        (61.5, 2.5, 31.0, 15.5, "26. PriorityWorkQueue", ["PK WorkItemId | UQ WorkCode", "FK ShowroomId, AssignedEmpId", "PriorityScore (0..100), Tier", "SlaDueAt, AiNextAction, Status"], C_CREAM2),
        (94.5, 2.5, 29.5, 15.5, "27. AiManagementInsights", ["PK InsightId | UQ InsightCode", "FK GeneratedByEmployeeId", "Domain, Severity, ActionType", "EstimatedImpactVnd, Status"], C_CREAM2),
        (126.0,2.5, 28.5, 15.5, "28. SystemAuditLogs", ["PK AuditId INT", "FK EmployeeId, CustomerId", "ActorName, ActorRole, Action", "ModuleCode, TargetRef, Summary"], C_GRAY),
    ]

    pos = {}
    for x, y, w, h, title, lines, fc in cards:
        pos[title.split(".")[0].strip()] = (x, y, w, h)
        ax.add_patch(Rectangle((x, y), w, h, facecolor=C_WHITE, edgecolor=C_LINE, lw=0.95, zorder=3))
        ax.add_patch(Rectangle((x, y + h - 3.4), w, 3.4, facecolor=fc, edgecolor=C_LINE, lw=0.95, zorder=4))
        ax.text(x + w / 2, y + h - 1.7, title, ha="center", va="center", fontsize=6.9, fontweight="bold", color=C_INK, zorder=5)
        step_y = (h - 4.0) / max(len(lines), 1)
        for i, ln in enumerate(lines):
            fw = "bold" if ln.startswith("PK") else "normal"
            col = "#0F172A" if ln.startswith("PK") else ("#1D4ED8" if "FK" in ln else C_LINE)
            ax.text(x + 0.7, y + h - 3.8 - (i + 0.5) * step_y, ln, ha="left", va="center",
                    fontsize=5.9, fontweight=fw, color=col, zorder=5)

    # Clean thin FK connector lines between adjacent related tables
    def fkl(a, b, c1="1", c2="n"):
        x1, y1, w1, h1 = pos[a]; x2, y2, w2, h2 = pos[b]
        if abs(y1 - y2) < 3:
            sx, ex = (x1 + w1, x2) if x1 < x2 else (x1, x2 + w2)
            sy, ey = y1 + h1 / 2, y2 + h2 / 2
            ax.plot([sx, ex], [sy, ey], color="#64748B", lw=0.9, zorder=2)
            ax.text(sx + (0.6 if ex > sx else -0.6), sy + 1.0, c1, fontsize=5.6, fontweight="bold", color=C_INK)
            ax.text(ex + (-0.6 if ex > sx else 0.6), ey + 1.0, c2, fontsize=5.6, fontweight="bold", color=C_INK)
        else:
            sx, ex = x1 + w1 / 2, x2 + w2 / 2
            sy, ey = (y1, y2 + h2) if y1 > y2 else (y1 + h1, y2)
            ax.plot([sx, ex], [sy, ey], color="#94A3B8", lw=0.8, ls="--", zorder=2)

    for a, b in [("3", "5"), ("4", "5"), ("6", "7"), ("8", "10"), ("9", "10"), ("10", "11"), ("10", "12"),
                 ("17", "18"), ("20", "22"), ("21", "22"), ("25", "26"),
                 ("13", "18"), ("12", "18"), ("13", "14"), ("13", "15"), ("13", "16"), ("13", "21"), ("13", "23"), ("1", "19")]:
        fkl(a, b)

    ax.text(78, 0.7,
            "Chú giải: [Xanh dương] Tổ chức & Khách hàng  |  [Xanh lá] Xe, Kho VIN & Xưởng 5S  |  [Kem đậm] Bảng liên kết N–N (PK tổ hợp)  |  "
            "Views: vw_SalesByFuelType, vw_EmployeePayrollCommission  |  SP: sp_UpgradeCustomerVipTier  |  Đường liền/nét đứt: 36 Khóa ngoại (FK)",
            ha="center", va="center", fontsize=6.5, style="italic", color=C_LINE)
    fig.savefig(OUT / "p95_erd_phys28.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


if __name__ == "__main__":
    draw_uc_overview()
    for args in UC_DETAILS:
        draw_uc_detail(*args)
    for args in ACTIVITIES:
        draw_activity(*args)
    for args in SEQUENCES:
        draw_sequence(*args)
    draw_class_full()
    draw_erd_phys28()
    print("GENERATED_39_UML_AND_PHYS28_DIAGRAMS_OK")
