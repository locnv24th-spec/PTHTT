"""
Generate ALL Chapter 1 (11 diagrams) + Chapter 2.2 (9 diagrams) in the EXACT
9.5/10 Clean Pastel Academic Style (white canvas, crisp thin charcoal lines #334155,
soft cream/ice-blue/mint-green/blush-rose fills, NO heavy dark banners, razor-sharp typography):

Chapter 1 (11 diagrams — Hình 1.1..1.11):
  p95_ch1_01_ipo.png        (1.1.1: Ví dụ Đầu vào – Xử lý – Đầu ra tính giá lăn bánh Showroom)
  p95_ch1_02_5parts.png     (1.1.2: Ví dụ 5 thành phần hệ thống thông tin)
  p95_ch1_03_sdlc.png       (1.1.4: Các bước phân tích và thiết kế HTTT — Phạm vi báo cáo)
  p95_ch1_04_bfd.png        (1.2.1: Ví dụ BFD 3 mức chuẩn)
  p95_ch1_05_dfd_ctx.png    (1.2.2: Ví dụ DFD mức ngữ cảnh)
  p95_ch1_06_dfd_l0.png     (1.2.2: Ví dụ DFD mức 0)
  p95_ch1_07_erd.png        (1.2.3: Ví dụ ERD chuẩn Chen: hình chữ nhật, hình thoi, elip PK gạch chân)
  p95_ch1_08_uc.png         (1.3.1: Ví dụ Use Case Diagram: Actor, include, extend)
  p95_ch1_09_act.png        (1.3.2: Ví dụ Activity Diagram 2 làn: xanh bình thường, hồng lỗi)
  p95_ch1_10_seq.png        (1.3.3: Ví dụ Sequence Diagram 3 lớp: <<boundary>>, <<control>>, <<entity>>)
  p95_ch1_11_cls.png        (1.3.4: Ví dụ Class Diagram 3 ngăn & Hợp thành/Kết hợp)

Chapter 2.2 (9 diagrams — Hình 2.1..2.9):
  p95_ch2_bfd.png           (2.2.1: Sơ đồ Phân cấp Chức năng BFD — 5 nhánh, 25 chức năng lá)
  p95_ch2_dfd_ctx.png       (2.2.2.1: DFD Mức Ngữ cảnh Showroom Ô tô Điện & Xăng)
  p95_ch2_dfd_l0.png        (2.2.2.2: DFD Mức 0 — 5 Tiến trình 1.0..5.0 & 5 Kho D1..D5)
  p95_ch2_dfd_l1_1.png      (2.2.2.3: DFD Mức 1 — Tiến trình 1.0 Danh mục Xe & Kho VIN)
  p95_ch2_dfd_l1_2.png      (2.2.2.3: DFD Mức 1 — Tiến trình 2.0 Bán hàng, CRM, QR & Hợp đồng)
  p95_ch2_dfd_l1_3.png      (2.2.2.3: DFD Mức 1 — Tiến trình 3.0 Auto-Priority SLA & AI Quản trị)
  p95_ch2_dfd_l1_4.png      (2.2.2.3: DFD Mức 1 — Tiến trình 4.0 Xưởng 5S, Phụ tùng & Trạm sạc)
  p95_ch2_dfd_l1_5.png      (2.2.2.3: DFD Mức 1 — Tiến trình 5.0 Nhân sự, Lương, RBAC & Audit)
  p95_ch2_erd_concept.png   (2.2.3.3: Sơ đồ ERD Mức Quan niệm 28 Thực thể — phong cách 9.5/10 thoáng)
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Ellipse, Polygon, FancyArrowPatch

OUT = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
OUT.mkdir(parents=True, exist_ok=True)
plt.rcParams["font.family"] = "DejaVu Sans"

# 9.5/10 Harmonious Academic Pastel Palette (Draw.io / Lucidchart print-first)
C_INK   = "#1E293B"
C_LINE  = "#475569"
C_BLUE  = "#DCE8F7"   # External entity / Boundary / Header
C_BLUE2 = "#E8F0FA"
C_CREAM = "#FDE8C8"   # Root / Process circle / Controller / Decision
C_CREAM2= "#FFF4DF"
C_GREEN = "#DDF2DD"   # Level 1 BFD / Entity / Normal Activity
C_GREEN2= "#EDF8ED"
C_PINK  = "#FCE2E2"   # Error / Reject Activity
C_GRAY  = "#F1F5F9"   # Level 2 leaf
C_WHITE = "#FFFFFF"


def mk_fig(w=10.5, h=4.2):
    fig, ax = plt.subplots(figsize=(w, h), dpi=240)
    fig.patch.set_facecolor(C_WHITE)
    ax.set_facecolor(C_WHITE)
    ax.set_xlim(0, 100); ax.set_ylim(0, 100)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, txt, fc=C_WHITE, ec=C_LINE, fs=8.5, bold=False, lw=1.1, round_sz=0.0, z=3):
    if round_sz > 0:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0.15,rounding_size={round_sz}",
                                    facecolor=fc, edgecolor=ec, lw=lw, zorder=z))
    else:
        ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=ec, lw=lw, zorder=z))
    ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", color=C_INK, linespacing=1.22, zorder=z + 1)


def arr(ax, x1, y1, x2, y2, ls="-", lw=1.1, style="->", col=C_LINE, z=4):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=11,
                                 color=col, lw=lw, linestyle=ls, zorder=z))


def lbl_txt(ax, x, y, txt, fs=7.6, bold=False, italic=False, bg=C_WHITE, z=6):
    ax.text(x, y, txt, ha="center", va="center", fontsize=fs,
            fontweight="bold" if bold else "normal", style="italic" if italic else "normal",
            color=C_INK, linespacing=1.15,
            bbox=dict(boxstyle="round,pad=0.12", facecolor=bg, edgecolor="none") if bg else None, zorder=z)


def dfd_circle(ax, cx, cy, rw, rh, pid, name, fc=C_CREAM2):
    ax.add_patch(Ellipse((cx, cy), rw, rh, facecolor=fc, edgecolor=C_LINE, lw=1.2, zorder=3))
    # Horizontal top chord inside ellipse
    ax.plot([cx - rw * 0.42, cx + rw * 0.42], [cy + rh * 0.22, cy + rh * 0.22], color=C_LINE, lw=0.9, zorder=4)
    ax.text(cx, cy + rh * 0.34, pid, ha="center", va="center", fontsize=8.0, fontweight="bold", color=C_INK, zorder=5)
    ax.text(cx, cy - rh * 0.10, name, ha="center", va="center", fontsize=7.8, color=C_INK, linespacing=1.16, zorder=5)


def dfd_store(ax, x, y, w, h, sid, name):
    ax.add_patch(Rectangle((x, y), w, h, facecolor=C_WHITE, edgecolor="none", zorder=2))
    ax.plot([x, x + w], [y + h, y + h], color=C_LINE, lw=1.2, zorder=3)
    ax.plot([x, x + w], [y, y], color=C_LINE, lw=1.2, zorder=3)
    ax.text(x + 2.8, y + h / 2, sid, ha="left", va="center", fontsize=8.0, fontweight="bold", color=C_INK, zorder=4)
    ax.text(x + 8.5, y + h / 2, name, ha="left", va="center", fontsize=7.9, color=C_INK, zorder=4)


def stick_actor(ax, cx, cy, label, aspect=2.2, fs=8.0):
    rx, ry = 1.6, 1.6 * aspect
    ax.add_patch(Ellipse((cx, cy + ry * 2.5), rx * 2, ry * 2, facecolor=C_WHITE, edgecolor=C_INK, lw=1.3, zorder=5))
    ax.plot([cx, cx], [cy + ry * 1.5, cy - ry * 1.1], color=C_INK, lw=1.3, zorder=5)
    ax.plot([cx - rx * 1.5, cx + rx * 1.5], [cy + ry * 0.5, cy + ry * 0.5], color=C_INK, lw=1.3, zorder=5)
    ax.plot([cx, cx - rx * 1.2], [cy - ry * 1.1, cy - ry * 3.0], color=C_INK, lw=1.3, zorder=5)
    ax.plot([cx, cx + rx * 1.2], [cy - ry * 1.1, cy - ry * 3.0], color=C_INK, lw=1.3, zorder=5)
    ax.text(cx, cy - ry * 4.3, label, ha="center", va="center", fontsize=fs, fontweight="bold", color=C_INK, linespacing=1.15, zorder=6)


# ===================== CHAPTER 1 (11 CRISP PASTEL DIAGRAMS) =====================
def ch1_01_ipo():
    fig, ax = mk_fig(10.0, 3.2)
    cols = [
        (4, "ĐẦU VÀO", C_BLUE, "Giá niêm yết: 1,45 tỷ\nLoại động cơ: Xe điện (EV)\nKhu vực: TP. Hồ Chí Minh"),
        (37, "XỬ LÝ", C_CREAM2, "Thuế trước bạ EV = 0%\nPhí biển số Khu vực I = 20 tr\nTổng lăn bánh = 1,47 tỷ"),
        (70, "ĐẦU RA", C_GREEN, "Phiếu Báo giá Lăn bánh A4\ncủa khách hàng"),
    ]
    for x, htxt, fc, body in cols:
        ax.add_patch(Rectangle((x, 38), 26, 48, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.1, zorder=2))
        ax.add_patch(Rectangle((x, 73), 26, 13, facecolor=fc, edgecolor=C_LINE, lw=1.1, zorder=3))
        ax.text(x + 13, 79.5, htxt, ha="center", va="center", fontsize=8.8, fontweight="bold", color=C_INK, zorder=4)
        ax.text(x + 13, 55.5, body, ha="center", va="center", fontsize=8.0, color=C_INK, linespacing=1.35, zorder=4)
    arr(ax, 30.2, 62, 36.8, 62)
    lbl_txt(ax, 33.5, 69, "dữ liệu", fs=7.6)
    arr(ax, 63.2, 62, 69.8, 62)
    lbl_txt(ax, 66.5, 69, "thông tin", fs=7.6)
    # Feedback dashed line below
    ax.plot([83, 83, 17, 17], [38, 16, 16, 36.5], color=C_LINE, lw=1.0, ls="--", zorder=2)
    arr(ax, 17, 32, 17, 37.8, ls="--")
    lbl_txt(ax, 50, 10, "Phản hồi: khách đổi màu sơn hoặc tỉnh đăng ký thì hệ thống tự tính lại", fs=7.5, italic=True, bg=None)
    fig.savefig(OUT / "p95_ch1_01_ipo.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_02_5parts():
    fig, ax = mk_fig(10.0, 3.8)
    box(ax, 37, 36, 26, 26, "HỆ THỐNG THÔNG TIN\nQUẢN LÝ BÁN HÀNG", fc=C_CREAM, ec=C_LINE, fs=9.0, bold=True)
    parts = [
        (4, 68, "Con người", "Khách hàng, nhân viên,\nquản trị viên", C_GREEN),
        (70, 68, "Phần cứng", "Máy tính, máy quét QR,\nmáy chủ CSDL", C_GREEN),
        (4, 8, "Phần mềm", "Cổng bán hàng Web,\ncổng quản trị nội bộ", C_GREEN),
        (37, 5, "Quy trình", "Quy định đặt cọc,\nkiểm tra tồn kho, phân quyền", C_GREEN),
        (70, 8, "Dữ liệu", "Sản phẩm, khách hàng,\nđơn hàng, hóa đơn", C_GREEN),
    ]
    for x, y, hdr, body, fc in parts:
        ax.add_patch(Rectangle((x, y), 26, 24, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.0, zorder=3))
        ax.add_patch(Rectangle((x, y + 15.5), 26, 8.5, facecolor=fc, edgecolor=C_LINE, lw=1.0, zorder=4))
        ax.text(x + 13, y + 19.7, hdr, ha="center", va="center", fontsize=8.3, fontweight="bold", color=C_INK, zorder=5)
        ax.text(x + 13, y + 7.8, body, ha="center", va="center", fontsize=7.8, color=C_INK, linespacing=1.25, zorder=5)
    # Connectors
    for (x1, y1, x2, y2) in [(30, 76, 37, 55), (70, 76, 63, 55), (30, 20, 37, 42), (70, 20, 63, 42), (50, 29, 50, 36)]:
        ax.plot([x1, x2], [y1, y2], color=C_LINE, lw=1.1, zorder=2)
    fig.savefig(OUT / "p95_ch1_02_5parts.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_03_sdlc():
    fig, ax = mk_fig(10.5, 2.7)
    steps = [
        ("1. Khảo sát", C_GREEN), ("2. Phân tích", C_GREEN), ("3. Thiết kế", C_GREEN),
        ("4. Cài đặt,\nkiểm thử", C_WHITE), ("5. Triển khai,\nbảo trì", C_WHITE),
    ]
    bw, gap, x0 = 16.5, 3.2, 2.5
    for i, (lbl, fc) in enumerate(steps):
        x = x0 + i * (bw + gap)
        box(ax, x, 46, bw, 28, lbl, fc=fc, ec=C_LINE, fs=8.4, bold=True)
        if i < 4:
            arr(ax, x + bw + 0.2, 64, x + bw + gap - 0.2, 64)
            arr(ax, x + bw + gap - 0.2, 54, x + bw + 0.2, 54, ls="--")
    ax.text(50, 86, "Kết quả của bước trước là đầu vào của bước sau", ha="center", va="center", fontsize=8.0, color=C_INK)
    # Scope bracket under steps 1-3
    bx1, bx2 = x0, x0 + 3 * bw + 2 * gap
    ax.plot([bx1, bx1, bx2, bx2], [40, 30, 30, 40], color=C_LINE, lw=1.1)
    ax.text((bx1 + bx2) / 2, 18, "Phạm vi của báo cáo học phần", ha="center", va="center", fontsize=8.4, fontweight="bold", color=C_INK)
    ax.text(79, 25, "Nét đứt: quay lại điều chỉnh khi phát hiện thiếu sót", ha="center", va="center", fontsize=7.6, style="italic", color=C_LINE)
    fig.savefig(OUT / "p95_ch1_03_sdlc.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_04_bfd():
    fig, ax = mk_fig(10.5, 3.8)
    box(ax, 34, 76, 32, 16, "QUẢN LÝ BÁN HÀNG", fc=C_CREAM, ec=C_LINE, fs=9.2, bold=True)
    ax.plot([50, 50], [76, 68], color=C_LINE, lw=1.1)
    ax.plot([18, 82], [68, 68], color=C_LINE, lw=1.1)
    groups = [
        (5, "1. Quản lý danh mục", ["1.1 Thêm sản phẩm", "1.2 Cập nhật giá bán", "1.3 Tra cứu tồn kho"]),
        (37, "2. Quản lý đơn hàng", ["2.1 Tiếp nhận đơn", "2.2 Thanh toán hóa đơn", "2.3 Giao nhận hàng"]),
        (69, "3. Báo cáo, thống kê", ["3.1 Doanh thu theo kỳ", "3.2 Tồn kho sản phẩm", "3.3 Khách hàng thân thiết"]),
    ]
    for gx, gtitle, leaves in groups:
        cx = gx + 13
        arr(ax, cx, 68, cx, 61)
        box(ax, gx, 49, 26, 12, gtitle, fc=C_GREEN, ec=C_LINE, fs=8.2, bold=True)
        trunk_x = gx + 2.0
        ax.plot([trunk_x, trunk_x], [49, 10], color=C_LINE, lw=1.0)
        for j, lf in enumerate(leaves):
            ly = 34 - j * 14
            arr(ax, trunk_x, ly + 5, gx + 5.2, ly + 5)
            box(ax, gx + 5.3, ly, 20.7, 10, lf, fc=C_GRAY, ec=C_LINE, fs=7.7)
    fig.savefig(OUT / "p95_ch1_04_bfd.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_05_dfd_ctx():
    fig, ax = mk_fig(10.0, 3.0)
    box(ax, 4, 34, 18, 28, "Khách hàng", fc=C_BLUE, ec=C_LINE, fs=8.6, bold=True)
    box(ax, 78, 34, 18, 28, "Nhân viên", fc=C_BLUE, ec=C_LINE, fs=8.6, bold=True)
    dfd_circle(ax, 50, 48, 22, 68, "0", "HỆ THỐNG\nQUẢN LÝ\nBÁN HÀNG", fc=C_CREAM2)
    arr(ax, 22, 56, 39, 56); lbl_txt(ax, 30.5, 67, "Yêu cầu mua hàng;\nthông tin thanh toán", fs=7.3)
    arr(ax, 39, 40, 22, 40); lbl_txt(ax, 30.5, 29, "Báo giá;\nhóa đơn thanh toán", fs=7.3)
    arr(ax, 78, 56, 61, 56); lbl_txt(ax, 69.5, 65, "Thông tin sản phẩm", fs=7.3)
    arr(ax, 61, 40, 78, 40); lbl_txt(ax, 69.5, 30, "Danh sách đơn hàng;\nbáo cáo doanh thu", fs=7.3)
    fig.savefig(OUT / "p95_ch1_05_dfd_ctx.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_06_dfd_l0():
    fig, ax = mk_fig(10.5, 5.2)
    box(ax, 3, 76, 16, 14, "Nhân viên", fc=C_BLUE, ec=C_LINE, fs=8.2, bold=True)
    box(ax, 3, 42, 16, 14, "Khách hàng", fc=C_BLUE, ec=C_LINE, fs=8.2, bold=True)
    box(ax, 3, 10, 16, 14, "Nhân viên", fc=C_BLUE, ec=C_LINE, fs=8.2, bold=True)

    dfd_circle(ax, 46, 82, 18, 24, "1.0", "Quản lý\nsản phẩm")
    dfd_circle(ax, 46, 49, 18, 24, "2.0", "Quản lý\nđơn hàng")
    dfd_circle(ax, 46, 17, 18, 24, "3.0", "Báo cáo,\nthống kê")

    dfd_store(ax, 74, 77, 23, 10, "D1", "Sản phẩm")
    dfd_store(ax, 74, 44, 23, 10, "D2", "Đơn hàng")
    dfd_store(ax, 74, 12, 23, 10, "D3", "Khách hàng")

    arr(ax, 19, 83, 37, 83); lbl_txt(ax, 28, 88, "Thông tin sản phẩm", fs=7.2)
    arr(ax, 55, 83, 74, 83); lbl_txt(ax, 64.5, 88, "Sản phẩm mới", fs=7.2)
    arr(ax, 19, 53, 37, 53); lbl_txt(ax, 28, 58, "Yêu cầu mua hàng", fs=7.2)
    arr(ax, 37, 45, 19, 45); lbl_txt(ax, 28, 40, "Báo giá, hóa đơn", fs=7.2)
    arr(ax, 74, 79, 54, 57); lbl_txt(ax, 67, 68, "Tồn kho", fs=7.1)
    arr(ax, 55, 49, 74, 49); lbl_txt(ax, 64.5, 54, "Đơn hàng mới", fs=7.2)
    arr(ax, 74, 19, 54, 42); lbl_txt(ax, 67, 31, "Hồ sơ khách", fs=7.1)
    arr(ax, 74, 46, 54, 24); lbl_txt(ax, 62, 36, "Dữ liệu đơn", fs=7.0)
    arr(ax, 37, 17, 19, 17); lbl_txt(ax, 28, 22, "Báo cáo doanh thu", fs=7.2)
    fig.savefig(OUT / "p95_ch1_06_dfd_l0.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_07_erd():
    fig, ax = mk_fig(10.5, 4.9)
    ax.set_ylim(-5, 96)
    # 4 entities in Chen notation (blue boxes, cream diamonds, white oval attributes with underlined PK!)
    box(ax, 5, 46, 17, 13, "KHÁCH HÀNG", fc=C_BLUE, ec=C_LINE, fs=8.3, bold=True)
    box(ax, 36, 46, 17, 13, "ĐƠN HÀNG", fc=C_BLUE, ec=C_LINE, fs=8.3, bold=True)
    box(ax, 68, 46, 17, 13, "SẢN PHẨM", fc=C_BLUE, ec=C_LINE, fs=8.3, bold=True)
    box(ax, 68, 10, 17, 13, "DANH MỤC", fc=C_BLUE, ec=C_LINE, fs=8.3, bold=True)

    def dia(cx, cy, txt):
        p = Polygon([(cx, cy + 7.5), (cx + 5.2, cy), (cx, cy - 7.5), (cx - 5.2, cy)],
                    facecolor=C_CREAM, edgecolor=C_LINE, lw=1.1, zorder=4)
        ax.add_patch(p)
        ax.text(cx, cy, txt, ha="center", va="center", fontsize=7.6, fontweight="bold", color=C_INK, zorder=5)

    def attr(cx, cy, txt, pk=False, to_xy=(0, 0)):
        ax.plot([cx, to_xy[0]], [cy, to_xy[1]], color=C_LINE, lw=0.9, zorder=1)
        ax.add_patch(Ellipse((cx, cy), 13.5, 10.5, facecolor=C_WHITE, edgecolor=C_LINE, lw=0.9, zorder=3))
        ax.text(cx, cy, txt, ha="center", va="center", fontsize=7.4, color=C_INK, zorder=4)
        if pk:
            ax.plot([cx - 3.6, cx + 3.6], [cy - 2.3, cy - 2.3], color=C_INK, lw=0.9, zorder=5)

    # Diamonds & edges
    ax.plot([22, 36], [52.5, 52.5], color=C_LINE, lw=1.1, zorder=2); dia(29, 52.5, "Đặt")
    ax.text(23.5, 56.5, "1", fontsize=8.0, fontweight="bold"); ax.text(34.0, 56.5, "n", fontsize=8.0, fontweight="bold")
    ax.plot([53, 68], [52.5, 52.5], color=C_LINE, lw=1.1, zorder=2); dia(60.5, 52.5, "Gồm")
    ax.text(54.5, 56.5, "n", fontsize=8.0, fontweight="bold"); ax.text(66.0, 56.5, "n", fontsize=8.0, fontweight="bold")
    ax.plot([76.5, 76.5], [46, 23], color=C_LINE, lw=1.1, zorder=2); dia(76.5, 34.5, "Thuộc")
    ax.text(78.5, 43.0, "n", fontsize=8.0, fontweight="bold"); ax.text(78.5, 25.0, "1", fontsize=8.0, fontweight="bold")

    # Attributes
    attr(9, 80, "Mã KH", True, (12, 59)); attr(24, 80, "Họ tên", False, (15, 59)); attr(13.5, 24, "Số ĐT", False, (13.5, 46))
    attr(38, 80, "Mã đơn", True, (42, 59)); attr(52, 80, "Ngày đặt", False, (46, 59)); attr(39.0, 24, "Tổng tiền", False, (43.0, 46))
    attr(60.5, 27, "Số lượng", False, (60.5, 45))
    attr(66, 80, "Mã SP", True, (73, 59)); attr(81, 80, "Tên SP", False, (78, 59)); attr(92, 68, "Đơn giá", False, (85, 55))
    attr(54, 15, "Mã DM", True, (68, 17)); attr(54, 2, "Tên DM", False, (68, 12))
    fig.savefig(OUT / "p95_ch1_07_erd.png", bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)


def ch1_08_uc():
    fig, ax = mk_fig(10.0, 4.2)
    ax.add_patch(Rectangle((20, 8), 60, 84, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.2, zorder=1))
    ax.text(50, 87, "HỆ THỐNG QUẢN LÝ BÁN HÀNG", ha="center", va="center", fontsize=8.8, fontweight="bold", color=C_INK)
    stick_actor(ax, 9, 55, "Khách hàng", aspect=2.3)
    stick_actor(ax, 91, 45, "Nhân viên", aspect=2.3)
    def uco(cx, cy, txt):
        ax.add_patch(Ellipse((cx, cy), 22, 16, facecolor=C_CREAM2, edgecolor=C_LINE, lw=1.1, zorder=3))
        ax.text(cx, cy, txt, ha="center", va="center", fontsize=8.0, color=C_INK, zorder=4)
    uco(40, 71, "Tra cứu sản phẩm")
    uco(64, 48, "Đặt mua hàng")
    uco(36, 48, "Đăng nhập")
    uco(36, 22, "Áp mã giảm giá")
    uco(64, 22, "Xuất hóa đơn")
    ax.plot([12.5, 29], [58, 71], color=C_LINE, lw=1.0); ax.plot([12.5, 53], [54, 48], color=C_LINE, lw=1.0)
    ax.plot([87.5, 75], [47, 48], color=C_LINE, lw=1.0); ax.plot([87.5, 75], [44, 22], color=C_LINE, lw=1.0)
    arr(ax, 53, 48, 47, 48, ls="--"); lbl_txt(ax, 50, 54, "<<include>>", fs=7.2)
    arr(ax, 44, 27, 56, 42, ls="--"); lbl_txt(ax, 48, 35, "<<extend>>", fs=7.2)
    fig.savefig(OUT / "p95_ch1_08_uc.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_09_act():
    fig, ax = mk_fig(9.2, 4.6)
    ax.add_patch(Rectangle((6, 6), 44, 88, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.0, zorder=1))
    ax.add_patch(Rectangle((50, 6), 44, 88, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.0, zorder=1))
    box(ax, 6, 84, 44, 10, "Khách hàng", fc=C_BLUE, ec=C_LINE, fs=8.8, bold=True)
    box(ax, 50, 84, 44, 10, "Hệ thống", fc=C_BLUE, ec=C_LINE, fs=8.8, bold=True)
    # Start dot
    ax.add_patch(Ellipse((28, 77), 2.8, 5.6, facecolor=C_INK, edgecolor=C_INK, zorder=5))
    arr(ax, 28, 74, 28, 69)
    box(ax, 12, 59, 32, 10, "Chọn sản phẩm & gửi đơn", fc=C_GREEN, ec=C_LINE, fs=8.0, round_sz=2.0)
    ax.plot([44, 72, 72], [64, 64, 57], color=C_LINE, lw=1.0); arr(ax, 72, 60, 72, 56.5)
    box(ax, 56, 47, 32, 9.5, "Kiểm tra số lượng tồn kho", fc=C_GREEN, ec=C_LINE, fs=8.0, round_sz=2.0)
    arr(ax, 72, 47, 72, 41)
    # Diamond
    ax.add_patch(Polygon([(72, 41), (82, 34), (72, 27), (62, 34)], facecolor=C_CREAM, edgecolor=C_LINE, lw=1.1, zorder=4))
    ax.text(72, 34, "Còn hàng?", ha="center", va="center", fontsize=7.8, color=C_INK, zorder=5)
    # [Không] -> pink error box
    arr(ax, 62, 34, 44, 34); lbl_txt(ax, 53, 38, "[Không]", fs=7.3)
    box(ax, 12, 29, 32, 10, "Báo hết hàng, chọn mẫu khác", fc=C_PINK, ec=C_LINE, fs=8.0, round_sz=2.0)
    # [Có] -> save -> end
    arr(ax, 72, 27, 72, 22); lbl_txt(ax, 76.5, 24.5, "[Có]", fs=7.3)
    box(ax, 56, 13, 32, 9, "Lưu đơn & xuất hóa đơn", fc=C_GREEN, ec=C_LINE, fs=8.0, round_sz=2.0)
    ax.add_patch(Ellipse((72, 9), 2.8, 5.6, facecolor=C_WHITE, edgecolor=C_INK, lw=1.3, zorder=5))
    ax.add_patch(Ellipse((72, 9), 1.6, 3.2, facecolor=C_INK, edgecolor=C_INK, zorder=6))
    ax.plot([28, 28, 70.3], [29, 9, 9], color=C_LINE, lw=1.0); arr(ax, 65, 9, 70.5, 9)
    fig.savefig(OUT / "p95_ch1_09_act.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_10_seq():
    fig, ax = mk_fig(10.2, 4.9)
    stick_actor(ax, 10, 86, "Khách hàng", aspect=2.0, fs=7.8)
    objs = [(31, "<<boundary>>\n:FrmDatHang", C_BLUE), (54, "<<control>>\n:CtlDatHang", C_CREAM2),
            (75, "<<entity>>\n:SanPham", C_GREEN), (91, "<<entity>>\n:DonHang", C_GREEN)]
    ax.plot([10, 10], [70, 5], color=C_LINE, lw=1.0, ls="--")
    for cx, lbl, fc in objs:
        box(ax, cx - 7.5, 80, 15, 13, lbl, fc=fc, ec=C_LINE, fs=7.4)
        ax.plot([cx, cx], [80, 5], color=C_LINE, lw=1.0, ls="--")
    # Activation bars cleanly below actor label
    for cx, y0, h, fc in [(10, 11, 55, C_WHITE), (31, 13, 52, C_BLUE2), (54, 17, 42, C_CREAM2), (75, 47, 9, C_GREEN2), (91, 28, 11, C_GREEN2)]:
        ax.add_patch(Rectangle((cx - 0.9, y0), 1.8, h, facecolor=fc, edgecolor=C_LINE, lw=0.9, zorder=3))
    arr(ax, 11, 63, 30, 63); lbl_txt(ax, 20.5, 66.5, "Chọn SP & số lượng", fs=7.2)
    arr(ax, 32, 58, 53, 58); lbl_txt(ax, 42.5, 61.5, "taoDonHang()", fs=7.2)
    arr(ax, 55, 53, 74, 53); lbl_txt(ax, 64.5, 56.5, "kiemTraTon()", fs=7.2)
    arr(ax, 74, 48, 55, 48, ls="--"); lbl_txt(ax, 64.5, 51.0, "kết quả tồn", fs=7.1)
    # alt frame
    ax.add_patch(Rectangle((22, 16), 74, 29, facecolor="none", edgecolor=C_LINE, lw=1.0, zorder=2))
    box(ax, 22, 40, 8, 5, "alt", fc=C_GRAY, ec=C_LINE, fs=7.6, bold=True)
    ax.text(32.5, 42.5, "[còn hàng]", fontsize=7.4, style="italic", color=C_INK)
    arr(ax, 55, 37, 90, 37); lbl_txt(ax, 72.5, 40.0, "luuDon()", fs=7.2)
    arr(ax, 90, 31, 55, 31, ls="--"); lbl_txt(ax, 72.5, 34.0, "đã lưu", fs=7.1)
    arr(ax, 53, 27, 32, 27, ls="--"); lbl_txt(ax, 42.5, 29.8, "thành công", fs=7.1)
    ax.plot([22, 96], [24.2, 24.2], color=C_LINE, lw=0.9, ls="--")
    ax.text(56.5, 21.3, "[hết hàng]", fontsize=7.4, style="italic", color=C_INK)
    arr(ax, 53, 18.0, 32, 18.0, ls="--"); lbl_txt(ax, 42.5, 20.8, "báo hết hàng", fs=7.1)
    arr(ax, 30, 13, 11, 13, ls="--"); lbl_txt(ax, 20.5, 16.0, "Hiển thị kết quả", fs=7.2)
    fig.savefig(OUT / "p95_ch1_10_seq.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch1_11_cls():
    fig, ax = mk_fig(10.0, 4.0)
    def ucls(x, y, w, h, name, attrs, meths):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.1, zorder=3))
        ax.add_patch(Rectangle((x, y + h - 10), w, 10, facecolor=C_CREAM, edgecolor=C_LINE, lw=1.1, zorder=4))
        ax.text(x + w / 2, y + h - 5, name, ha="center", va="center", fontsize=8.3, fontweight="bold", color=C_INK, zorder=5)
        sep = y + (h - 10) * 0.36
        ax.plot([x, x + w], [sep, sep], color=C_LINE, lw=0.9, zorder=4)
        for i, a in enumerate(attrs):
            ax.text(x + 1.2, y + h - 14.5 - i * 6.5, a, ha="left", va="center", fontsize=7.4, color=C_INK, zorder=5)
        for i, m in enumerate(meths):
            ax.text(x + 1.2, sep - 5.2 - i * 6.5, m, ha="left", va="center", fontsize=7.4, color=C_INK, zorder=5)

    ucls(4, 52, 23, 38, "KhachHang", ["- maKH: int", "- hoTen: string"], ["+ datHang()"])
    ucls(38, 52, 23, 38, "DonHang", ["- maDH: int", "- ngayDat: Date"], ["+ tinhTong()"])
    ucls(72, 52, 24, 38, "ChiTietDon", ["- soLuong: int", "- donGia: decimal"], ["+ thanhTien()"])
    ucls(72, 6, 24, 34, "SanPham", ["- maSP: int", "- tenSP: string"], ["+ capNhatTon()"])

    ax.plot([27, 38], [71, 71], color=C_LINE, lw=1.1)
    ax.text(29, 75, "1", fontsize=7.8); ax.text(35, 75, "0..*", fontsize=7.8)
    ax.plot([64, 72], [71, 71], color=C_LINE, lw=1.1)
    ax.add_patch(Polygon([(61, 71), (62.8, 74.5), (64.6, 71), (62.8, 67.5)], facecolor=C_INK, edgecolor=C_INK, zorder=5))
    ax.text(65.5, 75.5, "1", fontsize=7.8); ax.text(69.5, 75.5, "1..*", fontsize=7.8)
    ax.plot([84, 84], [52, 40], color=C_LINE, lw=1.1)
    ax.text(86, 49, "0..*", fontsize=7.8); ax.text(86, 42, "1", fontsize=7.8)
    fig.savefig(OUT / "p95_ch1_11_cls.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


# ===================== CHAPTER 2.2 (9 CRISP PASTEL DIAGRAMS) =====================
def ch2_bfd():
    fig, ax = mk_fig(11.4, 5.0)
    box(ax, 24, 84, 52, 11, "HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG", fc=C_CREAM, ec=C_LINE, fs=8.8, bold=True)
    ax.plot([50, 50], [84, 77], color=C_LINE, lw=1.1)
    ax.plot([10.5, 89.5], [77, 77], color=C_LINE, lw=1.1)
    cols = [
        (1.5, "1. Danh mục Xe\n& Kho VIN", ["1.1 Hãng & phân khúc", "1.2 8 mẫu EV/ICE", "1.3 Cấu hình Bespoke", "1.4 Kho VIN (FIFO)", "1.5 Tính TCO 5 năm"]),
        (21.2, "2. Kinh doanh,\nCRM & Hợp đồng", ["2.1 Khách VIP & Lead", "2.2 Lái thử QR Pass", "2.3 Thu cũ Trade-In", "2.4 Khuyến mãi", "2.5 Cọc VIN & HĐ A4"]),
        (40.9, "3. Auto-Ưu tiên\n& AI Hỗ trợ", ["3.1 6 Luật SLA", "3.2 Hàng đợi 0-100đ", "3.3 Auto-Dispatch", "3.4 AI Tư vấn RAG", "3.5 4 Chỉ thị AI"]),
        (60.6, "4. Xưởng 5S &\nTrạm Sạc EV", ["4.1 Lệnh xưởng 5S", "4.2 Đo Pin SoH (%)", "4.3 Kho phụ tùng", "4.4 Xuất vật tư N-N", "4.5 Trạm sạc 350kW"]),
        (80.3, "5. Nhân sự, BI\n& RBAC 18×6", ["5.1 Chi nhánh & PB", "5.2 Tài khoản 6 vai", "5.3 Chấm công/Lương", "5.4 RBAC Xem/Sửa", "5.5 BI & Audit Logs"]),
    ]
    for gx, title, leaves in cols:
        cx = gx + 9.1
        arr(ax, cx, 77, cx, 71)
        box(ax, gx, 59, 18.2, 12, title, fc=C_GREEN, ec=C_LINE, fs=7.7, bold=True)
        tx = gx + 1.4
        ax.plot([tx, tx], [59, 8.5], color=C_LINE, lw=0.95)
        for j, lf in enumerate(leaves):
            ly = 47 - j * 10.6
            arr(ax, tx, ly + 4.0, gx + 3.4, ly + 4.0)
            box(ax, gx + 3.5, ly, 14.7, 8.2, lf, fc=C_GRAY, ec=C_LINE, fs=7.0)
    fig.savefig(OUT / "p95_ch2_bfd.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch2_dfd_ctx():
    fig, ax = mk_fig(10.6, 4.8)
    dfd_circle(ax, 50, 50, 24, 38, "0", "HỆ THỐNG QUẢN LÝ\nSHOWROOM Ô TÔ\nĐIỆN VÀ XĂNG", fc=C_CREAM2)
    box(ax, 38, 84, 24, 12, "Ban Giám đốc / Admin", fc=C_BLUE, ec=C_LINE, fs=8.3, bold=True)
    box(ax, 3, 44, 20, 14, "Khách hàng\n(Vãng lai / VIP)", fc=C_BLUE, ec=C_LINE, fs=8.1, bold=True)
    box(ax, 77, 44, 20, 14, "Sales & Marketing", fc=C_BLUE, ec=C_LINE, fs=8.1, bold=True)
    box(ax, 36, 4, 28, 12, "Kỹ sư Xưởng 5S & Tài chính HR", fc=C_BLUE, ec=C_LINE, fs=8.1, bold=True)

    # Top arrows
    arr(ax, 45, 84, 45, 69); lbl_txt(ax, 32.5, 76.5, "Cấu hình RBAC, duyệt AI,\nnhập kho VIN", fs=7.1)
    arr(ax, 55, 69, 55, 84); lbl_txt(ax, 67.5, 76.5, "Báo cáo Executive BI,\nAudit Logs", fs=7.1)
    # Left arrows
    arr(ax, 23, 55, 38, 55); lbl_txt(ax, 30.5, 62.5, "Cấu hình xe, cọc VIN,\nđặt lái thử, bảo dưỡng", fs=7.0)
    arr(ax, 38, 46, 23, 46); lbl_txt(ax, 30.5, 37.5, "Báo giá A4, TCO, QR Pass,\nHĐ A4, tư vấn AI", fs=7.0)
    # Right arrows
    arr(ax, 77, 55, 62, 55); lbl_txt(ax, 69.5, 62.5, "Cập nhật CRM, Check-in QR,\nduyệt Trade-In, ưu đãi", fs=7.0)
    arr(ax, 62, 46, 77, 46); lbl_txt(ax, 69.5, 37.5, "Hàng đợi SLA, kho VIN\n(ẩn giá vốn), lịch sử AI", fs=7.0)
    # Bottom arrows
    arr(ax, 45, 16, 45, 31); lbl_txt(ax, 30.5, 23.5, "Kết quả Pin SoH %, xuất kho,\nchấm công, xác nhận trụ sạc", fs=7.0)
    arr(ax, 55, 31, 55, 16); lbl_txt(ax, 69.5, 23.5, "Lệnh xưởng 5S, cảnh báo thiếu,\nbảng lương hoa hồng", fs=7.0)
    fig.savefig(OUT / "p95_ch2_dfd_ctx.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch2_dfd_l0():
    fig, ax = mk_fig(11.1, 7.2)
    ax.set_xlim(0, 104)
    # 5 clean horizontal bands matching 9.5/10 Page 44 DFD Level 0 layout!
    rows = [
        (85, "Ban Giám đốc /\nKhách hàng", "Cập nhật xe, lọc TCO", "Báo giá A4, kho VIN", "1.0", "Danh mục Xe\n& Kho VIN", "D2", "Xe & Kho VIN (5 bảng)", "Mẫu xe, VIN FIFO"),
        (67, "Khách hàng /\nChuyên viên Sales", "Cọc VIN, QR, Trade-In", "HĐ A4, QR Pass, CRM", "2.0", "Bán hàng, CRM\n& Hợp đồng", "D3", "KH, CRM & HĐ (6 bảng)", "Đơn hàng, lịch hẹn"),
        (49, "BGĐ / Khách /\nMarketing", "Yêu cầu AI, chạy SLA", "4 Chỉ thị AI, Queue P1", "3.0", "Auto-Ưu tiên\n& AI Hỗ trợ", "D5", "SLA, AI & Tham số (5 bảng)", "Luật SLA, hội thoại"),
        (31, "Khách hàng /\nKỹ sư Xưởng 5S", "Đặt lịch 5S, Pin SoH", "Phiếu 5S, trụ sạc EV", "4.0", "Xưởng 5S &\nTrạm sạc EV", "D4", "5S, Vật tư & Sạc (4 bảng)", "Lệnh 5S, xuất kho"),
        (13, "Admin / Tài chính\n& 6 Vai trò", "Cấp TK, RBAC, công", "Bảng lương, BI, Audit", "5.0", "Nhân sự, BI\n& RBAC 18×6", "D1", "Nhân sự & RBAC (8 bảng)", "Quyền, lương, log"),
    ]
    for y, ent, f_in, f_out, pid, pname, sid, sname, flw in rows:
        box(ax, 2, y - 6.5, 18.5, 13, ent, fc=C_BLUE, ec=C_LINE, fs=7.4, bold=True)
        dfd_circle(ax, 49, y, 18.5, 15.5, pid, pname, fc=C_CREAM2)
        dfd_store(ax, 74.5, y - 4.5, 23.5, 9, sid, sname)
        arr(ax, 20.7, y + 3.0, 39.6, y + 3.0); lbl_txt(ax, 30.2, y + 5.8, f_in, fs=6.9)
        arr(ax, 39.6, y - 3.0, 20.7, y - 3.0); lbl_txt(ax, 30.2, y - 5.8, f_out, fs=6.9)
        arr(ax, 58.4, y + 1.5, 74.3, y + 1.5); arr(ax, 74.3, y - 1.5, 58.4, y - 1.5)
        lbl_txt(ax, 66.3, y + 4.5, flw, fs=6.8)
    # Clean right-margin orthogonal dashed bus for cross-store reads (plenty of right margin, zero text clip!)
    bus_x = 102.6
    ax.plot([100.4, bus_x, bus_x, 100.4], [85, 85, 67, 67], color="#94A3B8", lw=0.9, ls="--", zorder=2)
    ax.plot([100.4, bus_x - 1.1, bus_x - 1.1, 100.4], [65, 65, 13, 13], color="#94A3B8", lw=0.9, ls="--", zorder=2)
    ax.plot([100.4, bus_x - 0.55, bus_x - 0.55, 100.4], [49, 49, 31, 31], color="#94A3B8", lw=0.9, ls="--", zorder=2)
    fig.savefig(OUT / "p95_ch2_dfd_l0.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def _draw_dfd_l1(fname, actors, procs, stores, flows):
    """Generic ultra-clean 9.5/10 DFD Level 1 renderer (like pages 45-48 of the 9.5 sample!)."""
    fig, ax = mk_fig(10.8, 5.0)
    for x, y, w, h, lbl in actors:
        box(ax, x, y, w, h, lbl, fc=C_BLUE, ec=C_LINE, fs=7.8, bold=True)
    for cx, cy, pid, pname in procs:
        dfd_circle(ax, cx, cy, 17.5, 22, pid, pname, fc=C_CREAM2)
    for x, y, w, h, sid, sname in stores:
        dfd_store(ax, x, y, w, h, sid, sname)
    for x1, y1, x2, y2, txt, lx, ly, ls in flows:
        arr(ax, x1, y1, x2, y2, ls=ls)
        if txt:
            lbl_txt(ax, lx, ly, txt, fs=7.0)
    fig.savefig(OUT / fname, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def ch2_dfd_l1_all5():
    # 1.0: Danh mục Xe & Kho VIN
    _draw_dfd_l1(
        "p95_ch2_dfd_l1_1.png",
        actors=[(2, 68, 17, 22, "Ban Giám đốc /\nAdmin"), (2, 37, 17, 22, "Khách hàng\n(Vãng lai / VIP)"), (2, 8, 17, 20, "Sales (Chỉ xem)")],
        procs=[(48, 80, "1.1", "Quản lý Hãng,\nPhân khúc & Xe"), (48, 49, "1.2", "Cấu hình Bespoke\n& Tính TCO 5 năm"), (48, 18, "1.3", "Quản lý Kho VIN\n(FIFO, Ẩn giá vốn)")],
        stores=[(76, 74, 22, 11, "D2a", "Mẫu xe & Hãng"), (76, 44, 22, 11, "D2b", "Tùy chọn & Thuế"), (76, 13, 22, 11, "D2c", "Kho số VIN")],
        flows=[
            (19, 82, 39, 82, "Cập nhật 8 dòng xe", 29, 86, "-"), (39, 75, 19, 75, "Danh mục xe", 29, 71, "-"),
            (19, 52, 39, 52, "Lọc xe, tỉnh, km/năm", 29, 56, "-"), (39, 44, 19, 44, "Báo giá A4 & TCO", 29, 40, "-"),
            (19, 21, 39, 21, "Yêu cầu tra cứu VIN", 29, 25, "-"), (39, 14, 19, 14, "Kho VIN (ẩn giá vốn)", 29, 10, "-"),
            (57, 80, 76, 80, "Lưu mẫu xe", 66.5, 84, "-"), (76, 49, 57, 49, "Màu, thuế 0%/10%", 66.5, 53, "-"),
            (57, 18, 76, 18, "Cập nhật VIN", 66.5, 22, "-"), (76, 20, 57, 45, "Gợi ý VIN FIFO", 68, 34, "--"),
        ],
    )
    # 2.0: Bán hàng, CRM, Lái thử QR & Hợp đồng A4
    _draw_dfd_l1(
        "p95_ch2_dfd_l1_2.png",
        actors=[(2, 64, 17, 26, "Khách hàng\n(Vãng lai / VIP)"), (2, 14, 17, 36, "Chuyên viên\nSales &\nMarketing")],
        procs=[(48, 82, "2.1", "Quản lý Khách,\nLead & Trade-In"), (48, 50, "2.2", "Đặt lịch Lái thử\n& Check-in QR"), (48, 18, "2.3", "Đặt cọc Khóa VIN\n& Hợp đồng A4")],
        stores=[(76, 76, 22, 11, "D3a", "KH, Leads, TradeIn"), (76, 45, 22, 11, "D3b", "Lịch lái thử QR"), (76, 14, 22, 11, "D3c", "Hợp đồng & VIN")],
        flows=[
            (19, 83, 39, 83, "Đăng ký, thu cũ", 29, 87, "-"), (19, 73, 39, 58, "Đặt lịch lái thử", 29, 69, "-"),
            (39, 52, 19, 66, "Thẻ QR Pass", 27, 56, "-"), (19, 36, 39, 44, "Quét QR Check-in", 29, 37, "-"),
            (19, 21, 39, 21, "Cọc 5%, mã ưu đãi", 29, 25, "-"), (39, 14, 19, 14, "Hợp đồng A4", 29, 10, "-"),
            (57, 82, 76, 82, "Lưu Lead/TradeIn", 66.5, 86, "-"), (57, 50, 76, 50, "Lưu QR Token", 66.5, 54, "-"),
            (57, 18, 76, 18, "Khóa RowVersion", 66.5, 22, "-"), (76, 22, 57, 74, "Cộng +2.500đ VIP", 69, 64, "--"),
        ],
    )
    # 3.0: Auto-Ưu tiên SLA & AI Hỗ trợ
    _draw_dfd_l1(
        "p95_ch2_dfd_l1_3.png",
        actors=[(2, 68, 17, 22, "Khách hàng"), (2, 14, 17, 36, "Ban Giám đốc\n(CEO / GĐ\nShowroom)")],
        procs=[(48, 80, "3.1", "AI Tư vấn\nKhách hàng (RAG)"), (48, 49, "3.2", "Chấm Auto-Priority\n& Auto-Dispatch"), (48, 18, "3.3", "AI Quản trị &\nThực thi 4 Chỉ thị")],
        stores=[(76, 75, 22, 11, "D5a", "AiConversations"), (76, 44, 22, 11, "D5b", "Rules & WorkQueue"), (76, 13, 22, 11, "D5c", "AiInsights & Audit")],
        flows=[
            (19, 82, 39, 82, "Câu hỏi xe/TCO", 29, 86, "-"), (39, 75, 19, 75, "Tư vấn mẫu xe", 29, 71, "-"),
            (19, 44, 39, 49, "Chạy quét SLA", 29, 51, "-"), (39, 43, 19, 36, "Hàng đợi P1..P4", 29, 36, "-"),
            (19, 21, 39, 21, "Duyệt chỉ thị AI", 29, 25, "-"), (39, 14, 19, 14, "Kết quả thực thi", 29, 10, "-"),
            (57, 80, 76, 80, "Lưu hội thoại", 66.5, 84, "-"), (57, 49, 76, 49, "Điểm 0-100 & SLA", 66.5, 53, "-"),
            (57, 18, 76, 18, "Cập nhật & Audit", 66.5, 22, "-"), (76, 46, 57, 23, "Đọc tồn & quá SLA", 67, 35, "--"),
        ],
    )
    # 4.0: Xưởng Dịch vụ 5S, Phụ tùng & Trạm Sạc EV
    _draw_dfd_l1(
        "p95_ch2_dfd_l1_4.png",
        actors=[(2, 68, 17, 22, "Khách hàng\n(Chủ xe EV/ICE)"), (2, 12, 17, 38, "Kỹ sư\nXưởng 5S &\nPin EV")],
        procs=[(48, 80, "4.1", "Tiếp nhận Lệnh 5S\n& Đo Pin SoH (%)"), (48, 49, "4.2", "Xuất Phụ tùng &\nCảnh báo tồn kho"), (48, 18, "4.3", "Điều phối Trạm\nSạc EV 350kW")],
        stores=[(76, 75, 22, 11, "D4a", "Lệnh Xưởng 5S"), (76, 44, 22, 11, "D4b", "Kho Phụ tùng"), (76, 13, 22, 11, "D4c", "Trạm Sạc 350kW")],
        flows=[
            (19, 82, 39, 82, "Đặt lịch bảo dưỡng", 29, 86, "-"), (39, 75, 19, 75, "Phiếu 5S & SoH %", 29, 71, "-"),
            (19, 44, 39, 49, "Xuất/nhập vật tư", 29, 51, "-"), (39, 43, 19, 36, "Cảnh báo AI-OPS-02", 29, 36, "-"),
            (19, 20, 39, 20, "Đổi trạng thái trụ", 29, 24, "-"), (39, 14, 19, 14, "Tình trạng trụ sạc", 29, 10, "-"),
            (57, 80, 76, 80, "Lưu lệnh & SoH", 66.5, 84, "-"), (57, 49, 76, 49, "Snapshot & trừ kho", 66.5, 53, "-"),
            (57, 18, 76, 18, "Cập nhật CCS2", 66.5, 22, "-"), (76, 47, 57, 75, "Cộng PartsCost", 67, 63, "--"),
        ],
    )
    # 5.0: Nhân sự, Lương Hoa hồng, RBAC 18x6 & Kiểm toán
    _draw_dfd_l1(
        "p95_ch2_dfd_l1_5.png",
        actors=[(2, 68, 17, 22, "CEO /\nSuper Admin"), (2, 37, 17, 22, "Tài chính &\nNhân sự (HR)"), (2, 8, 17, 20, "6 Vai trò Nội bộ")],
        procs=[(48, 80, "5.1", "Tài khoản Nhân sự\n& RBAC 18×6"), (48, 49, "5.2", "Chấm công &\nLương Hoa hồng"), (48, 18, "5.3", "Xác thực, Kiểm tra\nQuyền & Audit")],
        stores=[(76, 75, 22, 11, "D1a", "Roles & RBAC 18×6"), (76, 44, 22, 11, "D1b", "Nhân sự & Công"), (76, 13, 22, 11, "D1c", "SystemAuditLogs")],
        flows=[
            (19, 82, 39, 82, "Cấp TK, sửa RBAC", 29, 86, "-"), (39, 75, 19, 75, "Ma trận quyền", 29, 71, "-"),
            (19, 52, 39, 52, "Chấm công, kỳ lương", 29, 56, "-"), (39, 44, 19, 44, "Bảng lương CSV/A4", 29, 40, "-"),
            (19, 21, 39, 21, "Đăng nhập & thao tác", 29, 25, "-"), (39, 14, 19, 14, "Phiên & quyền Xem/Sửa", 29, 10, "-"),
            (57, 80, 76, 80, "Lưu CanView/Edit", 66.5, 84, "-"), (57, 49, 76, 49, "Công & % hoa hồng", 66.5, 53, "-"),
            (57, 18, 76, 18, "Ghi vết Audit", 66.5, 22, "-"), (76, 76, 57, 23, "Đọc ma trận quyền", 67, 36, "--"),
        ],
    )


def ch2_erd_concept_95():
    """Clean, airy 9.5/10 Conceptual ERD of ALL 28 entities (Portrait A4, zero clutter,
    entity boxes with blue headers + cream diamonds + 1/n labels matching Page 50 of 9.5 sample!)."""
    fig, ax = mk_fig(11.0, 14.2)
    ax.set_xlim(0, 100); ax.set_ylim(0, 128)

    # 5 subtle pastel domain frames (very light tint, clean thin dashed border)
    domains = [
        (1.5, 92.5, 97, 33.5, "PHÂN HỆ 1: TỔ CHỨC, NHÂN SỰ, RBAC 2 CẤP & KIỂM TOÁN (8 THỰC THỂ)", "#F8FAFC"),
        (1.5, 67.5, 97, 23.0, "PHÂN HỆ 2: DANH MỤC XE ĐIỆN/XĂNG, BESPOKE & KHO SỐ KHUNG VIN (5 THỰC THỂ)", "#FFFDF5"),
        (1.5, 39.5, 97, 26.0, "PHÂN HỆ 3: KHÁCH HÀNG VIP, CRM, LÁI THỬ QR, THU CŨ & HỢP ĐỒNG (6 THỰC THỂ)", "#F5FCF7"),
        (1.5, 19.5, 97, 18.0, "PHÂN HỆ 4: XƯỞNG DỊCH VỤ 5S, PHỤ TÙNG PIN EV & TRẠM SẠC 350kW (4 THỰC THỂ)", "#F5FAFF"),
        (1.5, 1.5,  97, 16.0, "PHÂN HỆ 5: AUTO-ƯU TIÊN SLA, HÀNG ĐỢI & AI HỖ TRỢ QUẢN TRỊ (5 THỰC THỂ)", "#FAF7FF"),
    ]
    for x, y, w, h, lbl, bg in domains:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.0",
                                    facecolor=bg, edgecolor="#CBD5E1", lw=1.0, ls="--", zorder=0))
        ax.text(x + 1.5, y + h - 2.2, lbl, ha="left", va="center", fontsize=8.2, fontweight="bold", color=C_INK, zorder=1)

    pos = {}
    def ent(eid, x, y, w, h, name, pk, assoc=False):
        pos[eid] = (x, y, w, h)
        fc = C_CREAM2 if assoc else C_BLUE
        ls = "--" if assoc else "-"
        ax.add_patch(Rectangle((x, y), w, h, facecolor=C_WHITE, edgecolor=C_LINE, lw=1.1, ls=ls, zorder=3))
        ax.add_patch(Rectangle((x, y + h - 4.0), w, 4.0, facecolor=fc, edgecolor=C_LINE, lw=1.0, zorder=4))
        ax.text(x + w / 2, y + h - 2.0, name, ha="center", va="center", fontsize=7.5, fontweight="bold", color=C_INK, zorder=5)
        ax.text(x + w / 2, y + (h - 4.0) / 2, pk, ha="center", va="center", fontsize=6.7, color=C_LINE, linespacing=1.15, zorder=5)

    def link(a, b, rel, c1="1", c2="n", side="h"):
        x1, y1, w1, h1 = pos[a]; x2, y2, w2, h2 = pos[b]
        if side == "h":
            sx, ex = (x1 + w1, x2) if x1 < x2 else (x1, x2 + w2)
            sy, ey = y1 + h1 / 2, y2 + h2 / 2
            ax.plot([sx, ex], [sy, ey], color=C_LINE, lw=1.0, zorder=2)
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            ax.text(sx + (1.3 if ex > sx else -1.3), sy + 1.4, c1, ha="center", fontsize=7.0, fontweight="bold")
            ax.text(ex + (-1.3 if ex > sx else 1.3), ey + 1.4, c2, ha="center", fontsize=7.0, fontweight="bold")
        else:
            sx, ex = x1 + w1 / 2, x2 + w2 / 2
            sy, ey = (y1, y2 + h2) if y1 > y2 else (y1 + h1, y2)
            ax.plot([sx, ex], [sy, ey], color=C_LINE, lw=1.0, zorder=2)
            mx, my = (sx + ex) / 2, (sy + ey) / 2
            ax.text(sx + 1.4, sy + (-1.3 if ey < sy else 1.3), c1, ha="center", fontsize=7.0, fontweight="bold")
            ax.text(ex + 1.4, ey + (1.3 if ey < sy else -1.3), c2, ha="center", fontsize=7.0, fontweight="bold")
        ax.add_patch(Polygon([(mx, my + 2.0), (mx + 3.6, my), (mx, my - 2.0), (mx - 3.6, my)],
                             facecolor=C_CREAM, edgecolor=C_LINE, lw=0.85, zorder=5))
        ax.text(mx, my, rel, ha="center", va="center", fontsize=6.2, color=C_INK, zorder=6)

    # Domain 1 (8)
    ent("SR", 3.5, 113, 17, 9.5, "1. Showrooms", "ShowroomId (PK)\nCode, City")
    ent("DP", 28.0, 113, 17, 9.5, "2. Departments", "DepartmentId (PK)\nCode, Name")
    ent("RL", 53.0, 113, 18, 9.5, "3. Roles", "RoleId (PK)\nSalary, Comm%")
    ent("FT", 79.0, 113, 17.5, 9.5, "4. Features", "FeatureId (PK)\n18 Phân hệ")
    ent("EM", 28.0, 95, 19, 10.5, "6. Employees", "EmployeeId (PK)\nEmail, RoleId")
    ent("AT", 3.5, 95, 17, 9.5, "7. Attendances", "AttendanceId (PK)\nWorkDate")
    ent("RP", 74.5, 95, 22, 10.5, "5. RolePermissions", "(RoleId, FeatureId)\nCanView, CanEdit", assoc=True)
    ent("AU", 51.5, 95, 19, 10.5, "28. SystemAuditLogs", "AuditId (PK)\nAction, Summary")
    link("SR", "EM", "Gồm", "1", "n", "v"); link("DP", "EM", "Thuộc", "1", "n", "v")
    link("RL", "EM", "Giữ", "1", "n", "v"); link("EM", "AT", "Chấm", "1", "n", "h")
    link("EM", "AU", "Ghi", "1", "n", "h"); link("RL", "RP", "Cấp", "1", "n", "v"); link("FT", "RP", "Áp", "1", "n", "v")

    # Domain 2 (5) — clean generous spacing, zero overlap!
    ent("BR", 3.0, 78.5, 16.5, 8.2, "8. Brands", "BrandId (PK), Country")
    ent("CT", 3.0, 69.0, 16.5, 8.2, "9. Categories", "CategoryId (PK), Code")
    ent("VM", 28.5, 70.5, 20.5, 15.0, "10. VehicleModels", "ModelId (PK)\nFuelType, BasePrice\nBatteryKwh, RangeKm")
    ent("VT", 58.0, 78.5, 17.5, 8.2, "11. Trims&Colors", "TrimOptionId (PK)\nPriceDelta")
    ent("VI", 79.5, 70.5, 17.5, 15.0, "12. VehicleInventory", "InventoryId (PK)\nVinNumber (UQ)\nCostPrice, PinSoH")
    link("BR", "VM", "Hãng", "1", "n", "h"); link("CT", "VM", "Loại", "1", "n", "h")
    link("VM", "VT", "Có", "1", "n", "h")
    # Clean bottom link VM -> VI below VT so it never touches VT!
    ax.plot([49.0, 79.5], [73.5, 73.5], color=C_LINE, lw=1.0, zorder=2)
    ax.text(50.6, 74.9, "1", ha="center", fontsize=7.0, fontweight="bold")
    ax.text(77.9, 74.9, "n", ha="center", fontsize=7.0, fontweight="bold")
    ax.add_patch(Polygon([(64.2, 75.5), (67.8, 73.5), (64.2, 71.5), (60.6, 73.5)], facecolor=C_CREAM, edgecolor=C_LINE, lw=0.85, zorder=5))
    ax.text(64.2, 73.5, "Kho", ha="center", va="center", fontsize=6.2, color=C_INK, zorder=6)

    # Domain 3 (6) — zero overlap on Promotions!
    ent("CU", 3.0, 49.0, 16.5, 13.0, "13. Customers", "CustomerId (PK)\nVipTier, Points")
    ent("SL", 29.0, 53.5, 18.0, 8.8, "14. SalesLeads", "LeadId (PK)\nScore, Tier, SLA")
    ent("TD", 53.5, 53.5, 18.0, 8.8, "15. TestDrives", "BookingId (PK)\nQrCodeToken")
    ent("TI", 78.0, 53.5, 18.5, 8.8, "16. TradeIns", "TradeInId (PK)\nEstValue")
    ent("PR", 29.0, 41.2, 18.0, 8.5, "17. Promotions", "PromotionId (PK)\nCode, Discount")
    ent("VO", 57.5, 41.2, 39.0, 8.5, "18. VehicleOrders", "OrderId (PK), OrderCode, TotalOnRoad, Deposit 5%, RowVersion")
    link("CU", "SL", "Gửi", "1", "n", "h"); link("PR", "VO", "Giảm", "1", "n", "h")
    # Clean orthogonal route CU -> VO via bottom-left channel below PR!
    ax.plot([11.2, 11.2, 23.0, 23.0, 57.5], [49.0, 45.5, 45.5, 40.3, 40.3], color=C_LINE, lw=0.95, zorder=2)
    ax.add_patch(Polygon([(18.5, 47.4), (21.8, 45.5), (18.5, 43.6), (15.2, 45.5)], facecolor=C_CREAM, edgecolor=C_LINE, lw=0.85, zorder=5))
    ax.text(18.5, 45.5, "Đặt", ha="center", va="center", fontsize=6.2, color=C_INK, zorder=6)
    ax.text(12.6, 47.6, "1", fontsize=6.8, fontweight="bold"); ax.text(55.5, 41.3, "n", fontsize=6.8, fontweight="bold")

    # Domain 4 (4) — generous gaps for diamonds!
    ent("CS", 3.0, 22, 17.5, 11.0, "19. ChargingStations", "StationId (PK)\n350kW, CCS2")
    ent("SA", 24.5, 22, 19.5, 11.0, "21. ServiceAppts", "ServiceId (PK)\nPlate/VIN, PinSoH%")
    ent("SP", 53.0, 22, 18.5, 11.0, "22. ServiceOrderParts", "(ServiceId, PartId)\nQty, PriceSnapshot", assoc=True)
    ent("PI", 80.5, 22, 16.5, 11.0, "20. PartsInventory", "PartId (PK)\nStock, Threshold")
    link("SA", "SP", "Dùng", "1", "n", "h"); link("PI", "SP", "Xuất", "1", "n", "h")

    # Domain 5 (5) — wider gap between AutoRules and PriorityQueue!
    ent("AR", 3.0, 3.5, 15.0, 9.5, "25. AutoRules", "RuleId (PK)\n6 Luật SLA")
    ent("PQ", 27.0, 3.5, 18.0, 9.5, "26. PriorityQueue", "WorkItemId (PK)\nScore 0-100, P1-P4")
    ent("AI", 48.0, 3.5, 17.5, 9.5, "27. AiInsights", "InsightId (PK)\n4 Chỉ thị 1-Chạm")
    ent("AC", 68.5, 3.5, 14.5, 9.5, "23. AiChats", "ConvId (PK)\nIntent, RAG")
    ent("SS", 85.5, 3.5, 11.5, 9.5, "24. Settings", "SettingKey\nTham số")
    link("AR", "PQ", "Chấm", "1", "n", "h")

    ax.text(50, 126.8, "SƠ ĐỒ THỰC THỂ – LIÊN KẾT (ERD MỨC QUAN NIỆM) — TOÀN BỘ 28 THỰC THỂ HỆ THỐNG SHOWROOM",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color=C_INK)
    fig.savefig(OUT / "p95_ch2_erd_concept.png", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


if __name__ == "__main__":
    ch1_01_ipo(); ch1_02_5parts(); ch1_03_sdlc(); ch1_04_bfd()
    ch1_05_dfd_ctx(); ch1_06_dfd_l0(); ch1_07_erd()
    ch1_08_uc(); ch1_09_act(); ch1_10_seq(); ch1_11_cls()
    ch2_bfd(); ch2_dfd_ctx(); ch2_dfd_l0(); ch2_dfd_l1_all5(); ch2_erd_concept_95()
    print("GENERATED_20_PASTEL_95_DIAGRAMS_OK")
