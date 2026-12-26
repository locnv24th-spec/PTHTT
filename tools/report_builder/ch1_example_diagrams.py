"""
Generate 7 crisp, publication-grade Vietnamese textbook example diagrams for Chapter 1
(Cơ sở lý thuyết — Sections 1.2.1..1.2.3 & 1.3.1..1.3.4):
  1. fig_ch1_ex_bfd.png      (Hình 1.2: Ví dụ Sơ đồ Phân cấp Chức năng BFD)
  2. fig_ch1_ex_dfd.png      (Hình 1.3: Ví dụ Sơ đồ Luồng dữ liệu DFD chuẩn Gane-Sarson)
  3. fig_ch1_ex_erd.png      (Hình 1.4: Ví dụ Sơ đồ Thực thể - Liên kết ERD 1-N & N-N)
  4. fig_ch1_ex_usecase.png  (Hình 1.5: Ví dụ Biểu đồ Use Case: Actor, include, extend, kế thừa)
  5. fig_ch1_ex_activity.png (Hình 1.6: Ví dụ Biểu đồ Hoạt động Activity: Swimlanes & Decision)
  6. fig_ch1_ex_sequence.png (Hình 1.7: Ví dụ Biểu đồ Tuần tự Sequence: Lifeline, Sync, Return, alt)
  7. fig_ch1_ex_class.png    (Hình 1.8: Ví dụ Biểu đồ Lớp Class: 5 quan hệ chuẩn OMG UML)
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle, Ellipse, Polygon, Circle, FancyArrowPatch

OUT_DIR = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images")
OUT_DIR.mkdir(parents=True, exist_ok=True)

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["axes.edgecolor"] = "none"

NAVY = "#1E3A8A"
BLUE = "#2563EB"
SKY_BG = "#EFF6FF"
TEAL = "#0F766E"
TEAL_BG = "#F0FDFA"
AMBER = "#B45309"
AMBER_BG = "#FFFBEB"
PURPLE = "#6D28D9"
PURPLE_BG = "#F5F3FF"
SLATE = "#334155"
INK = "#0F172A"
MUTED = "#475569"
BORDER = "#CBD5E1"
WHITE = "#FFFFFF"


def new_canvas(w=11.0, h=5.0, title="", subtitle=""):
    fig, ax = plt.subplots(figsize=(w, h), dpi=240)
    fig.patch.set_facecolor(WHITE)
    ax.set_facecolor(WHITE)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")
    # Outer clean frame
    ax.add_patch(FancyBboxPatch((0.6, 1.0), 98.8, 98.0, boxstyle="round,pad=0.3,rounding_size=1.4",
                                facecolor="#F8FAFC", edgecolor=BORDER, lw=1.2, zorder=0))
    # Header bar
    ax.add_patch(FancyBboxPatch((0.6, 86.5), 98.8, 12.5, boxstyle="round,pad=0.3,rounding_size=1.4",
                                facecolor=NAVY, edgecolor=NAVY, lw=1.0, zorder=1))
    ax.text(50, 94.3 if subtitle else 92.8, title, ha="center", va="center",
            fontsize=11.8, fontweight="bold", color=WHITE, zorder=2)
    if subtitle:
        ax.text(50, 89.2, subtitle, ha="center", va="center",
                fontsize=8.6, color="#DBEAFE", zorder=2)
    return fig, ax


def rbox(ax, x, y, w, h, text, fc=WHITE, ec=NAVY, tc=INK, fs=9.0, bold=False, lw=1.5, z=3):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.2",
                                facecolor=fc, edgecolor=ec, lw=lw, zorder=z))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
            fontsize=fs, fontweight="bold" if bold else "normal", color=tc, linespacing=1.25, zorder=z + 1)


def arrow(ax, x1, y1, x2, y2, color=SLATE, lw=1.4, ls="-", style="-|>", rad=0.0, z=4):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=13,
                                 color=color, lw=lw, linestyle=ls,
                                 connectionstyle=f"arc3,rad={rad}", zorder=z))


def pill(ax, x, y, text, fc=WHITE, ec=BLUE, tc=INK, fs=8.0, z=6):
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color=tc, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.25", facecolor=fc, edgecolor=ec, lw=0.9), zorder=z)


def draw_stick_actor(ax, cx, cy, label, color=NAVY, fs=8.8):
    # True circle head accounting for ~2:1 aspect ratio of 11x5.4 canvas
    ax.add_patch(Ellipse((cx, cy + 5.8), 3.0, 6.0, facecolor=WHITE, edgecolor=color, lw=1.8, zorder=5))
    # Body
    ax.plot([cx, cx], [cy + 2.8, cy - 3.2], color=color, lw=1.8, zorder=5)
    # Arms
    ax.plot([cx - 2.6, cx + 2.6], [cy + 0.8, cy + 0.8], color=color, lw=1.8, zorder=5)
    # Legs
    ax.plot([cx, cx - 2.1], [cy - 3.2, cy - 8.4], color=color, lw=1.8, zorder=5)
    ax.plot([cx, cx + 2.1], [cy - 3.2, cy - 8.4], color=color, lw=1.8, zorder=5)
    ax.text(cx, cy - 12.2, label, ha="center", va="center", fontsize=fs, fontweight="bold",
            color=INK, linespacing=1.15, zorder=6)


# ==============================================================================
# 1. HÌNH 1.2 — VÍ DỤ MINH HỌA SƠ ĐỒ PHÂN CẤP CHỨC NĂNG (BFD)
# ==============================================================================
def build_bfd():
    fig, ax = new_canvas(11.0, 4.9,
                         "VÍ DỤ MINH HỌA SƠ ĐỒ PHÂN CẤP CHỨC NĂNG (BFD — BUSINESS FUNCTION DIAGRAM)",
                         "Phân rã từ trên xuống (Top-Down) gồm 3 mức: Chức năng gốc → Chức năng mức 1 → Chức năng lá mức 2")

    # Level badges on far left
    for ly, lbl, bg in [(73.5, "Mức 0\n(Gốc)", NAVY), (49.5, "Mức 1\n(Nhánh)", BLUE), (21.5, "Mức 2\n(Lá)", TEAL)]:
        rbox(ax, 2.2, ly - 5.5, 9.2, 11.0, lbl, fc=bg, ec=bg, tc=WHITE, fs=8.3, bold=True)

    # Root node
    rbox(ax, 35.0, 68.0, 38.0, 11.0, "0. HỆ THỐNG QUẢN LÝ BÁN HÀNG", fc=NAVY, ec=NAVY, tc=WHITE, fs=10.2, bold=True)

    # Level 1 nodes
    l1 = [
        (16.0, "1. Quản lý Danh mục", BLUE, SKY_BG),
        (43.5, "2. Quản lý Đơn hàng", TEAL, TEAL_BG),
        (71.0, "3. Báo cáo & Thống kê", PURPLE, PURPLE_BG),
    ]
    # Vertical trunk from root
    ax.plot([54.0, 54.0], [68.0, 61.5], color=SLATE, lw=1.6, zorder=2)
    ax.plot([26.5, 81.5], [61.5, 61.5], color=SLATE, lw=1.6, zorder=2)

    for lx, title, ec, fc in l1:
        cx = lx + 10.5
        ax.plot([cx, cx], [61.5, 55.5], color=SLATE, lw=1.6, zorder=2)
        rbox(ax, lx, 44.5, 21.0, 11.0, title, fc=fc, ec=ec, tc=INK, fs=9.3, bold=True, lw=1.7)

    # Level 2 leaves (2 per branch, generous padding so zero edge touching)
    leaves = [
        (16.0, 26.5, BLUE, ["1.1. Quản lý\nSản phẩm", "1.2. Quản lý\nKhách hàng"]),
        (43.5, 54.0, TEAL, ["2.1. Lập &\nKiểm tra đơn", "2.2. Thanh toán\n& Hóa đơn"]),
        (71.0, 81.5, PURPLE, ["3.1. Thống kê\nDoanh thu", "3.2. Báo cáo\nTồn kho"]),
    ]
    for lx, pcx, ec, items in leaves:
        ax.plot([pcx, pcx], [44.5, 36.5], color=ec, lw=1.4, zorder=2)
        c1, c2 = lx + 4.3, lx + 16.7
        ax.plot([c1, c2], [36.5, 36.5], color=ec, lw=1.4, zorder=2)
        for cx, txt in [(c1, items[0]), (c2, items[1])]:
            ax.plot([cx, cx], [36.5, 29.5], color=ec, lw=1.4, zorder=2)
            rbox(ax, cx - 5.6, 14.0, 11.2, 15.5, txt, fc=WHITE, ec=ec, tc=INK, fs=8.0, lw=1.4)

    # Footer note
    ax.text(54, 5.8,
            "Nguyên tắc đọc BFD: Trả lời câu hỏi 'Hệ thống làm những chức năng gì?' — không vẽ luồng dữ liệu, không vẽ trình tự thời gian.",
            ha="center", va="center", fontsize=8.4, style="italic", color=MUTED)
    fig.savefig(OUT_DIR / "fig_ch1_ex_bfd.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 2. HÌNH 1.3 — VÍ DỤ MINH HỌA SƠ ĐỒ LUỒNG DỮ LIỆU (DFD — GANE-SARSON)
# ==============================================================================
def build_dfd():
    fig, ax = new_canvas(11.0, 5.2,
                         "VÍ DỤ MINH HỌA SƠ ĐỒ LUỒNG DỮ LIỆU (DFD — CHUẨN GANE–SARSON)",
                         "Minh họa đủ 4 ký hiệu chuẩn: Tác nhân ngoài, Tiến trình, Luồng dữ liệu có hướng và Kho dữ liệu")

    # External Entity 1 (Left): Khách hàng (sharp rectangle with double left/top accent)
    ax.add_patch(Rectangle((3.5, 50.0), 15.5, 16.0, facecolor=AMBER_BG, edgecolor=AMBER, lw=1.8, zorder=3))
    ax.add_patch(Rectangle((4.2, 50.7), 14.1, 14.6, facecolor="none", edgecolor=AMBER, lw=0.7, zorder=3))
    ax.text(11.25, 58.0, "TÁC NHÂN NGOÀI\nKhách hàng", ha="center", va="center", fontsize=8.8, fontweight="bold", color=INK, zorder=4)

    # External Entity 2 (Right): Thủ kho
    ax.add_patch(Rectangle((81.0, 50.0), 15.5, 16.0, facecolor=AMBER_BG, edgecolor=AMBER, lw=1.8, zorder=3))
    ax.add_patch(Rectangle((81.7, 50.7), 14.1, 14.6, facecolor="none", edgecolor=AMBER, lw=0.7, zorder=3))
    ax.text(88.75, 58.0, "TÁC NHÂN NGOÀI\nBộ phận Kho", ha="center", va="center", fontsize=8.8, fontweight="bold", color=INK, zorder=4)

    # Process 1.0 (Gane-Sarson rounded box with top ID band)
    def gs_process(px, py, pw, ph, pid, pname, ec=BLUE):
        ax.add_patch(FancyBboxPatch((px, py), pw, ph, boxstyle="round,pad=0.2,rounding_size=1.8",
                                    facecolor=SKY_BG, edgecolor=ec, lw=1.8, zorder=3))
        ax.plot([px, px + pw], [py + ph - 5.8, py + ph - 5.8], color=ec, lw=1.2, zorder=4)
        ax.text(px + pw / 2, py + ph - 2.9, pid, ha="center", va="center", fontsize=8.6, fontweight="bold", color=ec, zorder=5)
        ax.text(px + pw / 2, py + (ph - 5.8) / 2, pname, ha="center", va="center", fontsize=8.8, fontweight="bold", color=INK, zorder=5)

    gs_process(29.0, 50.0, 17.5, 17.5, "1.0", "Tiếp nhận &\nKiểm tra đơn", BLUE)
    gs_process(54.5, 50.0, 17.5, 17.5, "2.0", "Thanh toán &\nXuất hóa đơn", TEAL)

    # Data Store D1 & D2 (Open-right rectangle with left ID box)
    def gs_store(sx, sy, sw, sh, sid, sname):
        ax.add_patch(Rectangle((sx, sy), sw, sh, facecolor=TEAL_BG, edgecolor="none", zorder=2))
        ax.plot([sx, sx + sw], [sy + sh, sy + sh], color=TEAL, lw=1.8, zorder=3)
        ax.plot([sx, sx + sw], [sy, sy], color=TEAL, lw=1.8, zorder=3)
        ax.plot([sx, sx], [sy, sy + sh], color=TEAL, lw=1.8, zorder=3)
        ax.plot([sx + 5.2, sx + 5.2], [sy, sy + sh], color=TEAL, lw=1.4, zorder=3)
        ax.text(sx + 2.6, sy + sh / 2, sid, ha="center", va="center", fontsize=8.6, fontweight="bold", color=TEAL, zorder=4)
        ax.text(sx + 5.2 + (sw - 5.2) / 2, sy + sh / 2, sname, ha="center", va="center", fontsize=8.6, fontweight="bold", color=INK, zorder=4)

    gs_store(27.0, 22.0, 21.5, 10.5, "D1", "Kho Đơn hàng")
    gs_store(54.0, 22.0, 21.5, 10.5, "D2", "Kho Tồn kho")

    # Data Flows
    arrow(ax, 19.2, 61.5, 28.8, 61.5, BLUE, lw=1.5)
    pill(ax, 24.0, 66.2, "Yêu cầu mua", fc=WHITE, ec=BLUE, fs=7.5)

    arrow(ax, 28.8, 54.0, 19.2, 54.0, TEAL, lw=1.5)
    pill(ax, 24.0, 48.0, "Hóa đơn", fc=WHITE, ec=TEAL, fs=7.5)

    arrow(ax, 46.7, 58.8, 54.3, 58.8, NAVY, lw=1.5)
    pill(ax, 50.5, 72.0, "Đơn hợp lệ", fc=WHITE, ec=NAVY, fs=7.5)
    ax.plot([50.5, 50.5], [68.8, 59.5], color=NAVY, lw=0.8, ls=":", zorder=2)

    arrow(ax, 72.2, 61.5, 80.8, 61.5, AMBER, lw=1.5)
    pill(ax, 76.5, 66.2, "Phiếu xuất", fc=WHITE, ec=AMBER, fs=7.5)

    arrow(ax, 80.8, 54.0, 72.2, 54.0, SLATE, lw=1.4)
    pill(ax, 76.5, 48.0, "Xác nhận giao", fc=WHITE, ec=SLATE, fs=7.4)

    # Process <-> Data Store flows
    arrow(ax, 37.7, 49.8, 37.7, 32.8, BLUE, lw=1.4)
    pill(ax, 31.2, 40.8, "Lưu đơn", fc=WHITE, ec=BLUE, fs=7.4)

    arrow(ax, 60.5, 49.8, 60.5, 32.8, TEAL, lw=1.4)
    arrow(ax, 66.0, 32.8, 66.0, 49.8, TEAL, lw=1.4)
    pill(ax, 63.3, 40.8, "Đọc / Trừ kho", fc=WHITE, ec=TEAL, fs=7.4)

    # Bottom Legend Strip (4 standard symbols)
    ax.add_patch(FancyBboxPatch((3.0, 3.8), 94.0, 11.5, boxstyle="round,pad=0.2,rounding_size=1.0",
                                facecolor=WHITE, edgecolor=BORDER, lw=1.0, zorder=2))
    ax.text(50, 9.6,
            "Chú giải 4 ký hiệu DFD:   [Hình chữ nhật] Tác nhân ngoài   |   (Hộp bo tròn có mã) Tiến trình xử lý   |   ───► Luồng dữ liệu   |   [D#|...] Kho dữ liệu\n"
            "Quy tắc vàng: Không nối trực tiếp giữa 2 Kho dữ liệu hoặc 2 Tác nhân ngoài; mọi luồng phải đi qua ít nhất 1 Tiến trình.",
            ha="center", va="center", fontsize=8.0, color=MUTED, linespacing=1.4, zorder=3)
    fig.savefig(OUT_DIR / "fig_ch1_ex_dfd.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 3. HÌNH 1.4 — VÍ DỤ MINH HỌA SƠ ĐỒ THỰC THỂ – LIÊN KẾT (ERD)
# ==============================================================================
def build_erd():
    fig, ax = new_canvas(11.0, 5.2,
                         "VÍ DỤ MINH HỌA SƠ ĐỒ THỰC THỂ – LIÊN KẾT (ERD) & PHÂN RÃ QUAN HỆ N–N",
                         "Thể hiện Kiểu thực thể, Khóa chính (PK), Khóa ngoại (FK), Bản số (1–N) và cách tách N–N bằng thực thể kết hợp")

    def entity_card(x, y, w, h, title, lines, hc=NAVY, bc=NAVY, dashed=False):
        ls = "--" if dashed else "-"
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.0",
                                    facecolor=WHITE, edgecolor=bc, lw=1.7, linestyle=ls, zorder=3))
        ax.add_patch(FancyBboxPatch((x, y + h - 7.5), w, 7.5, boxstyle="round,pad=0.1,rounding_size=0.9",
                                    facecolor=hc, edgecolor=bc, lw=1.2, zorder=4))
        ax.text(x + w / 2, y + h - 3.75, title, ha="center", va="center",
                fontsize=8.8, fontweight="bold", color=WHITE, zorder=5)
        for i, (tag, attr) in enumerate(lines):
            yy = y + h - 11.8 - i * 5.6
            if tag:
                tcol = "#B45309" if tag == "PK" else ("#1D4ED8" if tag == "FK" else "#6D28D9")
                ax.text(x + 1.4, yy, tag, ha="left", va="center", fontsize=7.6, fontweight="bold", color=tcol, zorder=5)
                ax.text(x + 6.4, yy, attr, ha="left", va="center", fontsize=8.0, color=INK, zorder=5)
            else:
                ax.text(x + 2.2, yy, attr, ha="left", va="center", fontsize=8.0, color=SLATE, zorder=5)

    # Top row: 3 Strong Entities + 1 Associative Entity in right-center
    entity_card(3.0, 38.0, 20.5, 34.0, "KHÁCH HÀNG",
                [("PK", "MaKH : INT"), ("", "HoTen : NVARCHAR"), ("", "SoDT : VARCHAR"), ("", "HangVIP : VARCHAR")],
                hc=NAVY, bc=NAVY)

    entity_card(29.5, 38.0, 21.0, 34.0, "ĐƠN HÀNG",
                [("PK", "MaDH : INT"), ("FK", "MaKH : INT"), ("", "NgayDat : DATE"), ("", "TongTien : DECIMAL")],
                hc=BLUE, bc=BLUE)

    entity_card(56.5, 38.0, 20.5, 34.0, "CHI TIẾT ĐƠN (N–N)",
                [("PK,FK", "MaDH : INT"), ("PK,FK", "MaSP : INT"), ("", "SoLuong : INT"), ("", "DonGia : DECIMAL")],
                hc=PURPLE, bc=PURPLE, dashed=True)

    entity_card(81.5, 38.0, 15.8, 34.0, "SẢN PHẨM",
                [("PK", "MaSP : INT"), ("", "TenSP : NVARCHAR"), ("", "GiaBan : DECIMAL"), ("", "TonKho : INT")],
                hc=TEAL, bc=TEAL)

    # Relationships with Crow's Foot lines + cardinalities
    def crow_link(x1, x2, y, lbl, c_left="1", c_right="N", col=SLATE, reverse=False):
        ax.plot([x1, x2], [y, y], color=col, lw=1.7, zorder=2)
        if not reverse:
            # Left "1" bar
            ax.plot([x1 + 1.1, x1 + 1.1], [y - 2.3, y + 2.3], color=col, lw=1.7, zorder=4)
            # Right Crow's Foot "<"
            ax.plot([x2 - 2.2, x2], [y, y + 2.4], color=col, lw=1.7, zorder=4)
            ax.plot([x2 - 2.2, x2], [y, y - 2.4], color=col, lw=1.7, zorder=4)
        else:
            # Left Crow's Foot ">"
            ax.plot([x1 + 2.2, x1], [y, y + 2.4], color=col, lw=1.7, zorder=4)
            ax.plot([x1 + 2.2, x1], [y, y - 2.4], color=col, lw=1.7, zorder=4)
            # Right "1" bar
            ax.plot([x2 - 1.1, x2 - 1.1], [y - 2.3, y + 2.3], color=col, lw=1.7, zorder=4)
        ax.text(x1 + 1.4, y + 4.3, c_left, ha="center", va="center", fontsize=8.5, fontweight="bold", color=col, zorder=5)
        ax.text(x2 - 1.4, y + 4.3, c_right, ha="center", va="center", fontsize=8.5, fontweight="bold", color=col, zorder=5)
        pill(ax, (x1 + x2) / 2, y - 4.8, lbl, fc=WHITE, ec=col, fs=7.6)

    crow_link(23.7, 29.3, 55.0, "Đặt", "1", "N", BLUE, reverse=False)
    crow_link(50.7, 56.3, 55.0, "Gồm", "1", "N", PURPLE, reverse=False)
    crow_link(77.2, 81.3, 55.0, "Thuộc", "N", "1", TEAL, reverse=True)

    # Bottom explanation box (showing why N-N splits into 1-N and N-1!)
    ax.add_patch(FancyBboxPatch((3.0, 5.0), 94.3, 22.0, boxstyle="round,pad=0.2,rounding_size=1.2",
                                facecolor=AMBER_BG, edgecolor=AMBER, lw=1.2, zorder=2))
    ax.text(50.0, 21.8, "QUY TẮC CHUYỂN ĐỔI SANG CƠ SỞ DỮ LIỆU QUAN HỆ (CHUẨN 3NF)",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color=AMBER, zorder=3)
    ax.text(50.0, 12.2,
            "1. Liên kết 1 – N (KHÁCH HÀNG → ĐƠN HÀNG): Đưa khóa chính MaKH của phía (1) làm khóa ngoại FK sang phía (N).\n"
            "2. Liên kết N – N (ĐƠN HÀNG ↔ SẢN PHẨM): Không lưu trực tiếp được trong SQL → Tách thành thực thể kết hợp CHI TIẾT ĐƠN\n"
            "    có khóa chính tổ hợp (MaDH, MaSP) và lưu thuộc tính giao dịch (SoLuong, DonGia tại thời điểm mua).",
            ha="center", va="center", fontsize=8.3, color=INK, linespacing=1.45, zorder=3)
    fig.savefig(OUT_DIR / "fig_ch1_ex_erd.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 4. HÌNH 1.5 — VÍ DỤ MINH HỌA BIỂU ĐỒ CA SỬ DỤNG (UML USE CASE DIAGRAM)
# ==============================================================================
def build_usecase():
    fig, ax = new_canvas(11.0, 5.4,
                         "VÍ DỤ MINH HỌA BIỂU ĐỒ CA SỬ DỤNG (OMG UML USE CASE DIAGRAM)",
                         "Thể hiện Tác nhân (Actor), Đường biên hệ thống, Ca sử dụng (Oval), Kế thừa và <<include>> / <<extend>>")

    # System Boundary box
    ax.add_patch(Rectangle((23.0, 8.0), 54.0, 74.0, facecolor=WHITE, edgecolor=NAVY, lw=1.9, zorder=2))
    ax.add_patch(Rectangle((23.0, 75.5), 54.0, 6.5, facecolor=SKY_BG, edgecolor=NAVY, lw=1.2, zorder=3))
    ax.text(50.0, 78.7, "Đường biên Hệ thống (System Boundary) — Quản lý Bán hàng",
            ha="center", va="center", fontsize=9.0, fontweight="bold", color=NAVY, zorder=4)

    # Actors
    draw_stick_actor(ax, 10.5, 62.0, "Khách\nvãng lai", NAVY)
    draw_stick_actor(ax, 10.5, 25.0, "Khách\nthành viên", BLUE)
    draw_stick_actor(ax, 89.5, 44.0, "Nhân viên\nbán hàng", TEAL)

    # Generalization arrow (Member -> Guest: hollow triangle)
    arrow(ax, 10.5, 34.5, 10.5, 47.2, BLUE, lw=1.7, style="-|>")
    ax.text(16.2, 41.0, "Kế thừa\n(Generalization)", ha="center", va="center", fontsize=7.5, style="italic", color=BLUE)

    # Ovals (Use Cases) — positioned cleanly so ZERO association lines cross any oval!
    def uc_oval(cx, cy, w, h, txt, fc=SKY_BG, ec=BLUE):
        ax.add_patch(Ellipse((cx, cy), w, h, facecolor=fc, edgecolor=ec, lw=1.6, zorder=4))
        ax.text(cx, cy, txt, ha="center", va="center", fontsize=8.4, fontweight="bold", color=INK, linespacing=1.15, zorder=5)

    uc_oval(37.5, 65.0, 21.0, 11.0, "Tra cứu sản phẩm", SKY_BG, NAVY)
    uc_oval(37.5, 42.0, 21.0, 11.5, "Đặt mua hàng", SKY_BG, BLUE)
    uc_oval(64.5, 62.0, 19.5, 11.0, "Đăng nhập /\nXác thực", AMBER_BG, AMBER)
    uc_oval(37.5, 18.0, 21.0, 11.0, "Áp mã\nkhuyến mãi", PURPLE_BG, PURPLE)
    uc_oval(64.5, 26.0, 20.5, 12.0, "Xác nhận &\nXuất hóa đơn", TEAL_BG, TEAL)

    # Association lines (solid, unobstructed!)
    ax.plot([13.8, 27.0], [64.0, 65.0], color=NAVY, lw=1.5, zorder=3)
    ax.plot([13.8, 27.5], [28.0, 40.5], color=BLUE, lw=1.5, zorder=3)
    ax.plot([86.0, 74.8], [43.0, 27.5], color=TEAL, lw=1.5, zorder=3)

    # <<include>> dashed arrow: Đặt mua hàng ---> Đăng nhập
    arrow(ax, 46.8, 45.8, 56.5, 57.5, AMBER, lw=1.5, ls="--")
    pill(ax, 54.0, 51.0, "<<include>>\n(Bắt buộc)", fc=AMBER_BG, ec=AMBER, tc=AMBER, fs=7.3)

    # <<extend>> dashed arrow: Áp mã khuyến mãi ---> Đặt mua hàng
    arrow(ax, 37.5, 23.8, 37.5, 36.0, PURPLE, lw=1.5, ls="--")
    pill(ax, 46.2, 29.8, "<<extend>>\n(Tùy chọn)", fc=PURPLE_BG, ec=PURPLE, tc=PURPLE, fs=7.3)

    fig.savefig(OUT_DIR / "fig_ch1_ex_usecase.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 5. HÌNH 1.6 — VÍ DỤ MINH HỌA BIỂU ĐỒ HOẠT ĐỘNG (UML ACTIVITY DIAGRAM)
# ==============================================================================
def build_activity():
    fig, ax = new_canvas(11.0, 5.2,
                         "VÍ DỤ MINH HỌA BIỂU ĐỒ HOẠT ĐỘNG (UML ACTIVITY DIAGRAM — SWIMLANES)",
                         "Thể hiện Làn trách nhiệm (Swimlanes), Nút Bắt đầu/Kết thúc, Hành động và Nút Rẽ nhánh Quyết định (<>)")

    # Two horizontal swimlanes
    # Lane 1: Khách hàng (top)
    ax.add_patch(Rectangle((2.5, 48.0), 95.0, 35.0, facecolor=WHITE, edgecolor=BLUE, lw=1.4, zorder=1))
    ax.add_patch(Rectangle((2.5, 48.0), 11.5, 35.0, facecolor=SKY_BG, edgecolor=BLUE, lw=1.4, zorder=2))
    ax.text(8.25, 65.5, "Làn 1:\nKhách\nhàng", ha="center", va="center", fontsize=9.0, fontweight="bold", color=NAVY, zorder=3)

    # Lane 2: Hệ thống (bottom)
    ax.add_patch(Rectangle((2.5, 10.0), 95.0, 38.0, facecolor="#F8FAFC", edgecolor=TEAL, lw=1.4, zorder=1))
    ax.add_patch(Rectangle((2.5, 10.0), 11.5, 38.0, facecolor=TEAL_BG, edgecolor=TEAL, lw=1.4, zorder=2))
    ax.text(8.25, 29.0, "Làn 2:\nHệ thống\nxử lý", ha="center", va="center", fontsize=9.0, fontweight="bold", color=TEAL, zorder=3)

    # Initial Node (true visual circle adjusted for 11x5.2 canvas aspect ratio)
    ax.add_patch(Ellipse((19.0, 66.0), 2.8, 5.9, facecolor=INK, edgecolor=INK, zorder=5))
    ax.text(19.0, 59.5, "Bắt đầu", ha="center", va="center", fontsize=7.6, color=MUTED)

    # Actions
    rbox(ax, 25.0, 60.0, 17.5, 12.0, "Chọn sản phẩm &\nGửi yêu cầu đặt", fc=SKY_BG, ec=BLUE, fs=8.4, bold=True)
    rbox(ax, 25.0, 23.0, 17.5, 12.0, "Kiểm tra tồn kho\n& Tính tổng tiền", fc=TEAL_BG, ec=TEAL, fs=8.4, bold=True)

    # Decision Diamond <>
    dx, dy = 52.0, 29.0
    diamond = Polygon([(dx, dy + 8.5), (dx + 6.5, dy), (dx, dy - 8.5), (dx - 6.5, dy)],
                      facecolor=AMBER_BG, edgecolor=AMBER, lw=1.8, zorder=4)
    ax.add_patch(diamond)
    ax.text(dx, dy, "Còn\nhàng?", ha="center", va="center", fontsize=8.2, fontweight="bold", color=AMBER, zorder=5)

    # Branch [Có] -> Confirm & Save -> Final
    rbox(ax, 66.5, 23.0, 17.5, 12.0, "Khóa tồn kho &\nXuất hóa đơn", fc=TEAL_BG, ec=TEAL, fs=8.4, bold=True)

    # Branch [Không] -> Notify customer (back to Lane 1)
    rbox(ax, 66.5, 60.0, 17.5, 12.0, "Nhận thông báo\n& Chọn mẫu khác", fc=AMBER_BG, ec=AMBER, fs=8.4, bold=True)

    # Final Node (true visual bullseye adjusted for 11x5.2 aspect ratio)
    ax.add_patch(Ellipse((91.5, 29.0), 3.6, 7.6, facecolor=WHITE, edgecolor=INK, lw=1.8, zorder=5))
    ax.add_patch(Ellipse((91.5, 29.0), 2.1, 4.4, facecolor=INK, edgecolor=INK, zorder=6))
    ax.text(91.5, 22.0, "Kết thúc", ha="center", va="center", fontsize=7.6, color=MUTED)

    # Arrows
    arrow(ax, 21.2, 66.0, 24.8, 66.0, INK)
    arrow(ax, 33.75, 59.8, 33.75, 35.3, BLUE)
    arrow(ax, 42.7, 29.0, 45.3, 29.0, TEAL)
    # [Có]
    arrow(ax, 58.6, 29.0, 66.2, 29.0, TEAL)
    pill(ax, 62.4, 34.5, "[Có]", fc=TEAL_BG, ec=TEAL, tc=TEAL, fs=7.6)
    arrow(ax, 84.2, 29.0, 88.6, 29.0, INK)
    # [Không]
    ax.plot([52.0, 52.0], [37.6, 66.0], color=AMBER, lw=1.5, zorder=3)
    arrow(ax, 52.0, 66.0, 66.2, 66.0, AMBER)
    pill(ax, 57.5, 54.0, "[Không còn]", fc=AMBER_BG, ec=AMBER, tc=AMBER, fs=7.5)
    # Loop back from Notify to Select
    ax.plot([75.25, 75.25], [72.2, 78.5], color=AMBER, lw=1.3, ls="--", zorder=3)
    ax.plot([75.25, 33.75], [78.5, 78.5], color=AMBER, lw=1.3, ls="--", zorder=3)
    arrow(ax, 33.75, 78.5, 33.75, 72.3, AMBER, lw=1.3, ls="--")

    ax.text(50, 4.8,
            "Ký hiệu chuẩn OMG UML: ● Bắt đầu  |  (Hộp bo tròn) Hành động  |  ◇ Nút Quyết định có điều kiện [Guard]  |  ◉ Kết thúc.",
            ha="center", va="center", fontsize=8.2, style="italic", color=MUTED)
    fig.savefig(OUT_DIR / "fig_ch1_ex_activity.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 6. HÌNH 1.7 — VÍ DỤ MINH HỌA BIỂU ĐỒ TUẦN TỰ (UML SEQUENCE DIAGRAM)
# ==============================================================================
def build_sequence():
    fig, ax = new_canvas(11.0, 5.4,
                         "VÍ DỤ MINH HỌA BIỂU ĐỒ TUẦN TỰ (UML SEQUENCE DIAGRAM)",
                         "Thể hiện Đường đời (Lifeline), Thanh kích hoạt (Activation), Thông điệp Đồng bộ, Phản hồi và Khung rẽ nhánh alt")

    cols = [
        (14.0, ":Khách hàng", NAVY, SKY_BG),
        (38.0, ":Giao diện Web", BLUE, SKY_BG),
        (62.0, ":Bộ xử lý Đơn", TEAL, TEAL_BG),
        (86.0, ":Cơ sở dữ liệu", PURPLE, PURPLE_BG),
    ]
    # Lifeline headers & vertical dashed lines
    for cx, lbl, ec, fc in cols:
        rbox(ax, cx - 9.0, 74.0, 18.0, 8.5, lbl, fc=fc, ec=ec, tc=INK, fs=8.8, bold=True)
        ax.plot([cx, cx], [73.8, 10.5], color=SLATE, lw=1.2, ls="--", zorder=1)

    # Activation bars
    for cx, y0, h, col in [
        (38.0, 16.0, 51.0, BLUE),
        (62.0, 21.0, 41.0, TEAL),
        (86.0, 47.0, 10.0, PURPLE),
        (86.0, 26.0, 10.0, PURPLE),
    ]:
        ax.add_patch(Rectangle((cx - 1.1, y0), 2.2, h, facecolor=WHITE, edgecolor=col, lw=1.4, zorder=3))

    # Messages (top to bottom = time order)
    def msg(x1, x2, y, txt, ret=False, col=NAVY):
        ls = "--" if ret else "-"
        arrow(ax, x1, y, x2, y, color=col, lw=1.5, ls=ls, style="->" if ret else "-|>")
        ax.text((x1 + x2) / 2, y + 2.4, txt, ha="center", va="center", fontsize=8.0,
                fontweight="normal" if ret else "bold", color=col,
                bbox=dict(boxstyle="round,pad=0.12", facecolor=WHITE, edgecolor="none"), zorder=6)

    msg(14.5, 36.7, 66.0, "1. Gửi yêu cầu đặt hàng()", False, NAVY)
    msg(39.3, 60.7, 61.0, "2. TaoDonHang(maSP, soLuong)", False, BLUE)
    msg(63.3, 84.7, 56.0, "3. KiemTraTonKho(maSP)", False, TEAL)
    msg(84.7, 63.3, 49.0, "4. Trả về soLuongTon", True, PURPLE)

    # Combined Fragment: alt [Còn hàng / Hết hàng]
    ax.add_patch(Rectangle((22.0, 12.0), 72.0, 32.5, facecolor="#F8FAFC", edgecolor=AMBER, lw=1.4, zorder=2))
    ax.add_patch(Polygon([(22.0, 44.5), (33.0, 44.5), (33.0, 40.0), (31.0, 38.0), (22.0, 38.0)],
                         facecolor=AMBER_BG, edgecolor=AMBER, lw=1.3, zorder=4))
    ax.text(27.0, 41.3, "alt", ha="center", va="center", fontsize=8.5, fontweight="bold", color=AMBER, zorder=5)
    ax.text(49.8, 41.3, "[soLuongTon >= soLuong]", ha="center", va="center", fontsize=7.9, fontweight="bold", color=TEAL,
            bbox=dict(boxstyle="round,pad=0.14", facecolor="#F8FAFC", edgecolor="none"), zorder=5)

    msg(63.3, 84.7, 35.0, "5. Lưu đơn & Trừ tồn kho()", False, TEAL)
    msg(84.7, 63.3, 28.0, "6. Xác nhận thành công", True, PURPLE)

    # Else divider
    ax.plot([22.0, 94.0], [23.2, 23.2], color=AMBER, lw=1.1, ls="--", zorder=3)
    ax.text(23.2, 19.6, "[else: Hết hàng]", ha="left", va="center", fontsize=7.7, fontweight="bold", color=AMBER, zorder=5)
    msg(60.7, 39.3, 15.6, "7. Trả thông báo kết quả", True, BLUE)

    ax.text(50, 5.2,
            "Chiều thời gian đi từ trên xuống dưới:   ───► Thông điệp gọi đồng bộ (Synchronous)   |   - - -> Thông điệp phản hồi (Return)   |   [alt] Rẽ nhánh điều kiện.",
            ha="center", va="center", fontsize=8.0, style="italic", color=MUTED)
    fig.savefig(OUT_DIR / "fig_ch1_ex_sequence.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


# ==============================================================================
# 7. HÌNH 1.8 — VÍ DỤ MINH HỌA BIỂU ĐỒ LỚP (UML CLASS DIAGRAM)
# ==============================================================================
def build_class():
    fig, ax = new_canvas(11.0, 5.4,
                         "VÍ DỤ MINH HỌA BIỂU ĐỒ LỚP (OMG UML CLASS DIAGRAM)",
                         "Thể hiện cấu trúc 3 ngăn (Tên lớp | - Thuộc tính | + Phương thức) và 5 mối quan hệ chuẩn UML")

    def uml_class(x, y, w, h, name, attrs, methods, hc=NAVY, bc=NAVY):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=WHITE, edgecolor=bc, lw=1.6, zorder=3))
        h1 = 7.0
        n_a = max(len(attrs), 1)
        n_m = max(len(methods), 1)
        h2 = (h - h1) * (n_a / (n_a + n_m) + 0.04)
        ax.add_patch(Rectangle((x, y + h - h1), w, h1, facecolor=hc, edgecolor=bc, lw=1.2, zorder=4))
        ax.text(x + w / 2, y + h - h1 / 2, name, ha="center", va="center", fontsize=8.8, fontweight="bold", color=WHITE, zorder=5)
        sep_y = y + h - h1 - h2
        ax.plot([x, x + w], [sep_y, sep_y], color=bc, lw=1.1, zorder=4)
        step_a = h2 / (n_a + 0.5)
        for i, a in enumerate(attrs):
            ax.text(x + 1.2, y + h - h1 - step_a * (i + 0.72), a, ha="left", va="center", fontsize=7.5, color=INK, zorder=5)
        h3 = sep_y - y
        step_m = h3 / (n_m + 0.5)
        for i, m in enumerate(methods):
            ax.text(x + 1.2, sep_y - step_m * (i + 0.72), m, ha="left", va="center", fontsize=7.5, color=TEAL, zorder=5)

    # 1. Base class NguoiDung (top-left) -> Inheritance to KhachHang (bottom-left)
    uml_class(3.5, 57.5, 22.0, 24.5, "NguoiDung",
              ["- maND : int", "- hoTen : string"],
              ["+ DangNhap() : bool"], NAVY, NAVY)

    uml_class(3.5, 16.5, 22.0, 26.5, "KhachHang",
              ["- hangVIP : string", "- diemTichLuy : int"],
              ["+ DatHang() : void", "+ XemLichSu() : List"], BLUE, BLUE)

    # 2. DonHang (center)
    uml_class(38.0, 44.5, 24.5, 32.0, "DonHang",
              ["- maDH : int", "- ngayDat : DateTime", "- tongTien : decimal"],
              ["+ TinhTongTien() : decimal", "+ XacNhanDon() : bool"], TEAL, TEAL)

    # 3. ChiTietDon (right-top — Composition with DonHang)
    uml_class(74.5, 54.5, 22.5, 25.5, "ChiTietDon",
              ["- soLuong : int", "- donGia : decimal"],
              ["+ TinhThanhTien() : decimal"], PURPLE, PURPLE)

    # 4. DichVuThanhToan (right-bottom — Dependency from DonHang)
    uml_class(74.5, 16.5, 22.5, 24.5, "DichVuThanhToan",
              ["- congTT : string", "- trangThai : string"],
              ["+ XuLyThanhToan() : bool"], AMBER, AMBER)

    # Relation 1: Inheritance (KhachHang --|> NguoiDung, hollow triangle)
    ax.plot([14.5, 14.5], [43.2, 54.0], color=NAVY, lw=1.6, zorder=4)
    tri = Polygon([(14.5, 57.3), (12.8, 53.8), (16.2, 53.8)], facecolor=WHITE, edgecolor=NAVY, lw=1.6, zorder=5)
    ax.add_patch(tri)
    pill(ax, 14.5, 49.5, "Kế thừa", fc=SKY_BG, ec=NAVY, tc=NAVY, fs=7.4)

    # Relation 2: Association (KhachHang 1 --- 0..* DonHang)
    ax.plot([25.7, 32.0, 32.0, 37.8], [29.5, 29.5, 60.5, 60.5], color=BLUE, lw=1.6, zorder=4)
    ax.text(27.5, 32.8, "1", ha="center", va="center", fontsize=8.4, fontweight="bold", color=BLUE)
    ax.text(35.5, 63.8, "0..*", ha="center", va="center", fontsize=8.4, fontweight="bold", color=BLUE)
    pill(ax, 32.0, 45.0, "Kết hợp\n(Association)", fc=SKY_BG, ec=BLUE, tc=BLUE, fs=7.3)

    # Relation 3: Composition (DonHang ◆─── 1..* ChiTietDon)
    ax.plot([65.5, 74.3], [67.0, 67.0], color=PURPLE, lw=1.7, zorder=4)
    dia = Polygon([(62.6, 67.0), (64.2, 69.2), (65.8, 67.0), (64.2, 64.8)], facecolor=PURPLE, edgecolor=PURPLE, lw=1.4, zorder=5)
    ax.add_patch(dia)
    ax.text(72.0, 70.2, "1..*", ha="center", va="center", fontsize=8.2, fontweight="bold", color=PURPLE)
    pill(ax, 68.5, 60.5, "Hợp thành\n(Composition)", fc=PURPLE_BG, ec=PURPLE, tc=PURPLE, fs=7.3)

    # Relation 4: Dependency (DonHang - - -> DichVuThanhToan)
    ax.plot([50.2, 50.2], [44.3, 28.5], color=AMBER, lw=1.5, ls="--", zorder=4)
    arrow(ax, 50.2, 28.5, 74.3, 28.5, AMBER, lw=1.5, ls="--", style="->")
    pill(ax, 61.5, 33.0, "Phụ thuộc (Dependency)", fc=AMBER_BG, ec=AMBER, tc=AMBER, fs=7.4)

    ax.text(50, 6.2,
            "Ký hiệu phạm vi truy cập:  (-) private (riêng tư)  |  (+) public (công khai)  |  (#) protected (bảo vệ).  "
            "Bản số:  1 (đúng một),  0..1 (tối đa một),  0..* (nhiều).",
            ha="center", va="center", fontsize=8.0, style="italic", color=MUTED)
    fig.savefig(OUT_DIR / "fig_ch1_ex_class.png", bbox_inches="tight", pad_inches=0.06)
    plt.close(fig)


if __name__ == "__main__":
    build_bfd()
    build_dfd()
    build_erd()
    build_usecase()
    build_activity()
    build_sequence()
    build_class()
    print("GENERATED_7_CH1_EXAMPLE_DIAGRAMS_OK")
