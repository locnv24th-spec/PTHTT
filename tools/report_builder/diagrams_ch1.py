"""
Generate 3 crisp, print-ready (240 DPI) academic diagrams for Chapter 1
(Co so ly thuyet) matching Vietnamese university thesis style:
  1. fig_ch1_sdlc.png                — 5 Components of IS & 7-Stage SDLC (Kendall & Kendall)
  2. fig_ch1_structured_notations.png — Structured Analysis Notations (BFD, DFD, ERD Crow's Foot)
  3. fig_ch1_uml_overview.png         — UML 2.5.1 Object-Oriented Diagrams (Use Case, Activity, Sequence, Class)
Zero emoji / zero unsupported Unicode glyphs (100% Arial/DejaVu clean).
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Polygon

plt.rcParams["font.sans-serif"] = ["Arial", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

OUT_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
BACKUP_IMG_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\brain\3d07d984-d138-4128-ae3e-445b11e8600f\scratch\report_staging\images")


def _save(fig, name: str):
    p1 = OUT_DIR / name
    p2 = BACKUP_IMG_DIR / name
    p1.parent.mkdir(parents=True, exist_ok=True)
    p2.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(p1, dpi=240, bbox_inches="tight", facecolor="white")
    fig.savefig(p2, dpi=240, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print(f"SAVED {name} ({p1.stat().st_size} bytes)")


def _box(ax, x, y, w, h, title, body="", fc="#F8FAFC", ec="#1E3A8A", tc="#0F172A", lw=1.6, title_fs=9.5, body_fs=8.2):
    p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.14",
                       facecolor=fc, edgecolor=ec, linewidth=lw)
    ax.add_patch(p)
    if body:
        ax.text(x + w / 2, y + h - 0.14, title, ha="center", va="top", fontsize=title_fs, fontweight="bold", color=tc, linespacing=1.18)
        ax.text(x + w / 2, y + 0.14, body, ha="center", va="bottom", fontsize=body_fs, color="#334155", linespacing=1.22)
    else:
        ax.text(x + w / 2, y + h / 2, title, ha="center", va="center", fontsize=title_fs, fontweight="bold", color=tc, linespacing=1.22)


def _arrow(ax, x1, y1, x2, y2, color="#334155", lw=1.5, rad=0.0):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>,head_width=0.28,head_length=0.45",
                                color=color, lw=lw, connectionstyle=f"arc3,rad={rad}"))


def make_ch1_sdlc():
    fig, ax = plt.subplots(figsize=(13.5, 7.2))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7.6)
    ax.axis("off")

    ax.text(7.0, 7.30, "MÔ HÌNH 5 THÀNH PHẦN HTTT VÀ QUY TRÌNH 7 GIAI ĐOẠN PHÂN TÍCH THIẾT KẾ (SDLC)",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F172A")
    ax.text(7.0, 6.95, "Theo phương pháp luận Kendall & Kendall — Hệ thống Thông tin Quản lý Doanh nghiệp",
            ha="center", va="center", fontsize=9.2, style="italic", color="#475569")

    # Top panel: 5 components of IS
    top_bg = FancyBboxPatch((0.3, 4.75), 13.4, 1.9, boxstyle="round,pad=0.05,rounding_size=0.15",
                            facecolor="#F8FAFC", edgecolor="#CBD5E1", linewidth=1.2)
    ax.add_patch(top_bg)
    ax.text(7.0, 6.45, "A. NĂM THÀNH PHẦN CỐT LÕI CỦA HỆ THỐNG THÔNG TIN (IS)",
            ha="center", va="center", fontsize=10, fontweight="bold", color="#1E3A8A")

    comps = [
        ("1. Phần cứng\n(Hardware)", "Máy chủ, máy trạm\nShowroom, thiết bị\ndi động, máy quét QR", "#EFF6FF", "#1D4ED8"),
        ("2. Phần mềm\n(Software)", "Hệ quản trị CSDL,\nphần mềm quản lý\nShowroom & AI", "#ECFDF5", "#047857"),
        ("3. Dữ liệu\n(Data)", "CSDL quan hệ chuẩn\n3NF, danh mục xe,\nsố VIN, hợp đồng", "#FEF3C7", "#B45309"),
        ("4. Quy trình\n(Procedures)", "Nghiệp vụ bán hàng,\nđặt cọc, bảo dưỡng,\nAuto-Priority SLA", "#F5F3FF", "#6D28D9"),
        ("5. Con người\n(People)", "Khách hàng, Sales,\nKỹ sư 5S, Tài chính,\nGiám đốc & Admin", "#FEF2F2", "#B91C1C"),
    ]
    for i, (t, b, fc, ec) in enumerate(comps):
        x = 0.55 + i * 2.62
        _box(ax, x, 4.95, 2.38, 1.32, t, b, fc=fc, ec=ec, tc=ec, title_fs=9.0, body_fs=7.8)
        if i < 4:
            _arrow(ax, x + 2.38, 5.60, x + 2.62, 5.60, color="#64748B", lw=1.3)

    # Bottom panel: 7-stage SDLC
    bot_bg = FancyBboxPatch((0.3, 0.35), 13.4, 4.1, boxstyle="round,pad=0.05,rounding_size=0.15",
                            facecolor="#FFFFFF", edgecolor="#CBD5E1", linewidth=1.2)
    ax.add_patch(bot_bg)
    ax.text(7.0, 4.22, "B. QUY TRÌNH 7 GIAI ĐOẠN PHÁT TRIỂN HỆ THỐNG THÔNG TIN (SDLC)",
            ha="center", va="center", fontsize=10, fontweight="bold", color="#1E3A8A")

    # Row 1: Stages 1..4
    r1 = [
        ("GĐ 1. Xác định vấn đề\n& mục tiêu", "Khảo sát bài toán,\nphạm vi, tính khả thi", "#EFF6FF", "#1E40AF"),
        ("GĐ 2. Xác định yêu cầu\nthông tin", "Thu thập biểu mẫu,\nquy trình, quy tắc", "#EFF6FF", "#1E40AF"),
        ("GĐ 3. Phân tích nhu cầu\nhệ thống", "Vẽ BFD, DFD, ERD\nvà biểu đồ UML", "#DBEAFE", "#1D4ED8"),
        ("GĐ 4. Thiết kế hệ thống\nđề xuất", "Chuẩn hóa CSDL 3NF,\nthiết kế giao diện HTML", "#DBEAFE", "#1D4ED8"),
    ]
    for i, (t, b, fc, ec) in enumerate(r1):
        x = 0.6 + i * 3.25
        _box(ax, x, 2.55, 2.95, 1.35, t, b, fc=fc, ec=ec, tc=ec, title_fs=8.8, body_fs=7.9)
        if i < 3:
            _arrow(ax, x + 2.95, 3.22, x + 3.25, 3.22, color="#1E3A8A", lw=1.8)

    # Down arrow from Stage 4 to Stage 5
    _arrow(ax, 11.8, 2.55, 11.8, 2.05, color="#1E3A8A", lw=1.8)

    # Row 2: Stages 7 <- 6 <- 5 (right to left flow)
    r2 = [
        ("GĐ 7. Triển khai &\nđánh giá hệ thống", "Vận hành thực tế,\nđào tạo & cải tiến", "#ECFDF5", "#047857"),
        ("GĐ 6. Kiểm thử &\nbảo trì hệ thống", "Kiểm thử nghiệp vụ,\nbảo mật & toàn vẹn", "#F0FDF4", "#15803D"),
        ("GĐ 5. Phát triển &\nlập tài liệu", "Xây dựng phần mềm\nvà hồ sơ đặc tả", "#F0FDF4", "#15803D"),
    ]
    for i, (t, b, fc, ec) in enumerate(r2):
        x = 1.6 + i * 3.75
        _box(ax, x, 0.70, 3.30, 1.32, t, b, fc=fc, ec=ec, tc=ec, title_fs=8.8, body_fs=7.9)
        if i < 2:
            _arrow(ax, x + 3.75, 1.36, x + 3.30, 1.36, color="#047857", lw=1.8)

    # Feedback loop arrow from Stage 7 back to Stage 1
    _arrow(ax, 1.6, 1.36, 0.95, 2.55, color="#B45309", lw=1.4, rad=-0.25)
    ax.text(0.85, 1.85, "Phản hồi\ncải tiến", ha="center", va="center", fontsize=7.8, fontweight="bold", color="#B45309")

    # Highlight box for course scope
    scope = FancyBboxPatch((6.85, 2.38), 6.50, 1.56, boxstyle="round,pad=0.04,rounding_size=0.14",
                           facecolor="none", edgecolor="#DC2626", linewidth=1.6, linestyle="--")
    ax.add_patch(scope)
    ax.text(10.1, 2.36, "Trọng tâm chính của học phần PTTKHTTT (GĐ 1 - GĐ 4)",
            ha="center", va="center", fontsize=8.0, fontweight="bold", color="#DC2626",
            bbox=dict(boxstyle="round,pad=0.18", fc="white", ec="#DC2626", lw=0.8))

    _save(fig, "fig_ch1_sdlc.png")


def make_ch1_structured():
    fig, ax = plt.subplots(figsize=(13.5, 6.8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    ax.text(7.0, 6.90, "TỔNG QUAN KÝ HIỆU CHUẨN PHƯƠNG PHÁP PHÂN TÍCH HƯỚNG CẤU TRÚC",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F172A")
    ax.text(7.0, 6.55, "Kết hợp ba công cụ nền tảng: Sơ đồ BFD — Sơ đồ luồng dữ liệu DFD — Mô hình thực thể liên kết ERD",
            ha="center", va="center", fontsize=9.2, style="italic", color="#475569")

    # Column 1: BFD
    p1 = FancyBboxPatch((0.3, 0.4), 4.1, 5.85, boxstyle="round,pad=0.06,rounding_size=0.14",
                        facecolor="#F8FAFC", edgecolor="#1E3A8A", linewidth=1.6)
    ax.add_patch(p1)
    ax.text(2.35, 5.95, "1. SƠ ĐỒ PHÂN CẤP CHỨC NĂNG (BFD)", ha="center", va="center", fontsize=9.3, fontweight="bold", color="#1E3A8A")
    ax.text(2.35, 5.58, "Phân rã từ trên xuống (Top-Down)", ha="center", va="center", fontsize=8.0, style="italic", color="#475569")
    _box(ax, 1.05, 4.55, 2.6, 0.72, "Hệ thống Quản lý\nShowroom (Mức 0)", "", fc="#1E3A8A", ec="#0F172A", tc="white", title_fs=8.5)
    _box(ax, 0.55, 3.15, 1.65, 0.70, "Khối Nghiệp vụ 1\n(Mức 1)", "", fc="#DBEAFE", ec="#1D4ED8", tc="#1E3A8A", title_fs=8.0)
    _box(ax, 2.50, 3.15, 1.65, 0.70, "Khối Nghiệp vụ 2\n(Mức 1)", "", fc="#DBEAFE", ec="#1D4ED8", tc="#1E3A8A", title_fs=8.0)
    _box(ax, 0.55, 1.80, 1.65, 0.65, "Chức năng lá 1.1\nChức năng lá 1.2", "", fc="#FFFFFF", ec="#64748B", tc="#0F172A", title_fs=7.6)
    _box(ax, 2.50, 1.80, 1.65, 0.65, "Chức năng lá 2.1\nChức năng lá 2.2", "", fc="#FFFFFF", ec="#64748B", tc="#0F172A", title_fs=7.6)
    _arrow(ax, 2.35, 4.55, 1.38, 3.85, color="#1E3A8A")
    _arrow(ax, 2.35, 4.55, 3.32, 3.85, color="#1E3A8A")
    _arrow(ax, 1.38, 3.15, 1.38, 2.45, color="#475569")
    _arrow(ax, 3.32, 3.15, 3.32, 2.45, color="#475569")
    ax.text(2.35, 1.05, "Trả lời câu hỏi:\n'Hệ thống làm những gì?'\nLàm nền tảng chia menu & tiến trình DFD.",
            ha="center", va="center", fontsize=8.0, color="#334155", linespacing=1.35)

    # Column 2: DFD
    p2 = FancyBboxPatch((4.65, 0.4), 4.5, 5.85, boxstyle="round,pad=0.06,rounding_size=0.14",
                        facecolor="#F8FAFC", edgecolor="#047857", linewidth=1.6)
    ax.add_patch(p2)
    ax.text(6.90, 5.95, "2. SƠ ĐỒ LUỒNG DỮ LIỆU (DFD)", ha="center", va="center", fontsize=9.3, fontweight="bold", color="#047857")
    ax.text(6.90, 5.58, "4 Ký hiệu chuẩn Gane & Sarson", ha="center", va="center", fontsize=8.0, style="italic", color="#475569")

    # External Entity
    _box(ax, 4.95, 4.45, 1.55, 0.65, "Tác nhân ngoài", "", fc="#FEF3C7", ec="#B45309", tc="#92400E", title_fs=8.0)
    ax.text(6.70, 4.78, "Người dùng / Phòng ban\ntương tác ở biên hệ thống", ha="left", va="center", fontsize=7.9, color="#334155")

    # Process
    _box(ax, 4.95, 3.45, 1.55, 0.70, "1.0 Tiến trình\n(Process)", "", fc="#ECFDF5", ec="#047857", tc="#065F46", title_fs=8.0)
    ax.text(6.70, 3.80, "Hoạt động xử lý, biến đổi\ndữ liệu đầu vào -> đầu ra", ha="left", va="center", fontsize=7.9, color="#334155")

    # Data Store (open right rectangle)
    ax.plot([4.95, 6.50], [3.05, 3.05], color="#1D4ED8", lw=1.8)
    ax.plot([4.95, 6.50], [2.45, 2.45], color="#1D4ED8", lw=1.8)
    ax.plot([4.95, 4.95], [2.45, 3.05], color="#1D4ED8", lw=1.8)
    ax.plot([5.30, 5.30], [2.45, 3.05], color="#1D4ED8", lw=1.2)
    ax.text(5.12, 2.75, "D1", ha="center", va="center", fontsize=8.0, fontweight="bold", color="#1D4ED8")
    ax.text(5.90, 2.75, "Kho dữ liệu", ha="center", va="center", fontsize=8.0, fontweight="bold", color="#1E3A8A")
    ax.text(6.70, 2.75, "Nơi lưu trữ dữ liệu lâu dài\n(tương ứng nhóm bảng SQL)", ha="left", va="center", fontsize=7.9, color="#334155")

    # Data Flow
    _arrow(ax, 4.95, 1.90, 6.50, 1.90, color="#0F172A", lw=2.0)
    ax.text(5.72, 2.08, "Luồng dữ liệu", ha="center", va="center", fontsize=7.8, fontweight="bold", color="#0F172A")
    ax.text(6.70, 1.90, "Gói thông tin di chuyển\ncó hướng giữa các thành phần", ha="left", va="center", fontsize=7.9, color="#334155")

    ax.text(6.90, 1.00, "Phân rã theo 3 cấp độ cân bằng:\nMức Ngữ cảnh -> Mức 0 -> Mức 1.",
            ha="center", va="center", fontsize=8.1, fontweight="bold", color="#065F46", linespacing=1.35)

    # Column 3: ERD
    p3 = FancyBboxPatch((9.40, 0.4), 4.3, 5.85, boxstyle="round,pad=0.06,rounding_size=0.14",
                        facecolor="#F8FAFC", edgecolor="#92400E", linewidth=1.6)
    ax.add_patch(p3)
    ax.text(11.55, 5.95, "3. SƠ ĐỒ THỰC THỂ - LIÊN KẾT (ERD)", ha="center", va="center", fontsize=9.3, fontweight="bold", color="#92400E")
    ax.text(11.55, 5.58, "Chuẩn Peter Chen & Crow's Foot", ha="center", va="center", fontsize=8.0, style="italic", color="#475569")

    # Entity box example
    _box(ax, 9.75, 4.20, 3.60, 1.05, "THỰC THỂ (Entity) — VD: VehicleModels",
         "PK: ModelId   |   FK: BrandId, CategoryId\nThuộc tính: ModelName, FuelType, BasePrice",
         fc="#FFFBEB", ec="#B45309", tc="#92400E", title_fs=8.2, body_fs=7.6)

    # Cardinality examples
    rels = [
        (3.45, "Quan hệ 1 : 1", "1 Khách hàng — 1 Tài khoản\nđịnh danh cá nhân"),
        (2.60, "Quan hệ 1 : N", "1 Mẫu xe — Nhiều Số khung\nVIN sẵn trong kho"),
        (1.75, "Quan hệ N : N", "Vai trò <-> Chức năng\n(tách bảng trung gian)"),
    ]
    for y, lbl, desc in rels:
        _box(ax, 9.65, y - 0.25, 1.32, 0.52, lbl, "", fc="#FFFFFF", ec="#B45309", tc="#92400E", title_fs=8.0)
        ax.text(11.12, y, desc, ha="left", va="center", fontsize=7.6, color="#334155", linespacing=1.25)

    ax.text(11.55, 0.95, "Chuyển đổi sang Mô hình Quan hệ\nvà chuẩn hóa 1NF -> 2NF -> 3NF.",
            ha="center", va="center", fontsize=8.1, fontweight="bold", color="#92400E", linespacing=1.35)

    _save(fig, "fig_ch1_structured_notations.png")


def make_ch1_uml():
    fig, ax = plt.subplots(figsize=(13.5, 6.8))
    ax.set_xlim(0, 14)
    ax.set_ylim(0, 7.2)
    ax.axis("off")

    ax.text(7.0, 6.90, "TỔNG QUAN 4 BIỂU ĐỒ TRỌNG TÂM HƯỚNG ĐỐI TƯỢNG (OMG UML 2.5.1)",
            ha="center", va="center", fontsize=12.5, fontweight="bold", color="#0F172A")
    ax.text(7.0, 6.55, "Mô hình hóa đồng bộ cả Hành vi động (Behavioral) và Cấu trúc tĩnh (Structural) của hệ thống",
            ha="center", va="center", fontsize=9.2, style="italic", color="#475569")

    cards = [
        (0.4, 3.60, 6.35, 2.60, "1. BIỂU ĐỒ CA SỬ DỤNG (USE CASE DIAGRAM)",
         "• Góc nhìn: Yêu cầu chức năng từ phía người dùng ngoài.\n"
         "• Thành phần: Tác nhân (Actor), Ca sử dụng (Hình bầu dục),\n"
         "  Đường biên hệ thống (System Boundary).\n"
         "• Quan hệ: Association, <<include>> (bắt buộc), <<extend>>\n"
         "  (tùy chọn), Generalization (kế thừa vai trò).",
         "#EFF6FF", "#1D4ED8"),
        (7.25, 3.60, 6.35, 2.60, "2. BIỂU ĐỒ HOẠT ĐỘNG (ACTIVITY DIAGRAM)",
         "• Góc nhìn: Luồng nghiệp vụ (Workflow) theo từng bước.\n"
         "• Thành phần: Điểm bắt đầu/kết thúc, Hoạt động (Action),\n"
         "  Nút rẽ nhánh điều kiện (Decision), Thanh phân nhánh (Fork/Join).\n"
         "• Làn trách nhiệm (Swimlanes): Phân rõ vai trò Khách hàng,\n"
         "  Hệ thống Auto-Priority và Nhân viên Showroom.",
         "#ECFDF5", "#047857"),
        (0.4, 0.55, 6.35, 2.60, "3. BIỂU ĐỒ TUẦN TỰ (SEQUENCE DIAGRAM)",
         "• Góc nhìn: Thứ tự tương tác giữa các đối tượng theo thời gian.\n"
         "• Thành phần: Trục sống (Lifeline), Thanh kích hoạt (Activation),\n"
         "  Thông điệp đồng bộ (Synchronous), Phản hồi (Return),\n"
         "  Khối điều kiện alt/opt và thông báo bất đồng bộ.\n"
         "• Ứng dụng: Đặc tả kịch bản đặt cọc khóa số khung VIN.",
         "#FEF3C7", "#B45309"),
        (7.25, 0.55, 6.35, 2.60, "4. BIỂU ĐỒ LỚP (CLASS DIAGRAM)",
         "• Góc nhìn: Cấu trúc tĩnh của toàn bộ đối tượng nghiệp vụ.\n"
         "• Thành phần: Tên lớp, Thuộc tính (- private / + public),\n"
         "  Phương thức nghiệp vụ (Methods).\n"
         "• Quan hệ: Association, Aggregation (tập hợp), Composition\n"
         "  (hợp thành), Inheritance (kế thừa) và Dependency.",
         "#F5F3FF", "#6D28D9"),
    ]
    for x, y, w, h, title, body, fc, ec in cards:
        p = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.14",
                           facecolor=fc, edgecolor=ec, linewidth=1.7)
        ax.add_patch(p)
        ax.text(x + 0.25, y + h - 0.30, title, ha="left", va="center", fontsize=9.6, fontweight="bold", color=ec)
        ax.plot([x + 0.20, x + w - 0.20], [y + h - 0.55, y + h - 0.55], color=ec, lw=0.9, alpha=0.5)
        ax.text(x + 0.25, y + h - 0.72, body, ha="left", va="top", fontsize=8.4, color="#1E293B", linespacing=1.42)

    # Connecting arrows between the 4 UML views
    _arrow(ax, 6.75, 4.90, 7.25, 4.90, color="#334155", lw=1.8)
    _arrow(ax, 10.42, 3.60, 10.42, 3.15, color="#334155", lw=1.8)
    _arrow(ax, 3.57, 3.60, 3.57, 3.15, color="#334155", lw=1.8)
    _arrow(ax, 6.75, 1.85, 7.25, 1.85, color="#334155", lw=1.8)

    _save(fig, "fig_ch1_uml_overview.png")


if __name__ == "__main__":
    make_ch1_sdlc()
    make_ch1_structured()
    make_ch1_uml()
    print("ALL_3_CH1_DIAGRAMS_OK")
