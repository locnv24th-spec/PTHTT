"""
Chapter 2 — Section 2.5 (Thiet ke giao dien man hinh: 2.5.1 -> 2.5.11 + Code Map + QA),
Ket luan & Huong phat trien, and Tai lieu tham khao (15 real citations with 2-way links!).
"""
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_helpers import (
    add_h1, add_h2, add_h3, add_para, add_table, add_figure,
    add_bookmark, add_internal_link, add_external_link
)
from sec_front_ch1 import REFERENCES


def build_ch2_5_and_conclusion(doc, part: str = "full"):
    doc.add_page_break()
    add_h2(doc, "2.5. Thiết kế giao diện màn hình (11 Nhóm Giao diện mẫu HTML minh họa)", "sec_2_5")
    add_para(doc, "Nhằm trực quan hóa các yêu cầu chức năng và luồng nghiệp vụ đã phân tích ở các mục trước, tác giả thiết kế 11 nhóm màn hình giao diện theo nguyên tắc thẩm mỹ – khả dụng UI/UX [12, 13]. Trong phạm vi học phần Phân tích và Thiết kế Hệ thống Thông tin, các màn hình dành cho khách hàng (Web bán hàng Showroom và giao diện di động khách hàng) cùng cổng quản trị Showroom nội bộ được dựng dưới dạng bản mẫu giao diện HTML minh họa để chụp ảnh và đặc tả bố cục, thành phần nhập liệu và luồng thao tác trong báo cáo.", citations=[12, 13])

    add_h3(doc, "2.5.1. Giao diện đăng nhập, đăng ký khách hàng & xác thực nhân sự", "sec_2_5_1")
    add_para(doc, "Màn hình xác thực được thiết kế tách biệt rõ hai phân khu: (1) Phân khu Khách hàng cho phép đăng nhập tài khoản thành viên hoặc đăng ký tài khoản mới để lưu xe yêu thích, đặt cọc giữ số khung VIN và theo dõi lịch bảo dưỡng; (2) Phân khu Nhân sự & Quản trị sử dụng tài khoản nội bộ theo 6 chức danh để truy cập đúng các phân hệ được cấp quyền trong ma trận RBAC 2 cấp.")

    add_h3(doc, "2.5.2. Giao diện trang chủ Showroom ô tô điện và xăng (mẫu HTML)", "sec_2_5_2")
    add_para(doc, "Bản mẫu giao diện HTML trang chủ Showroom (Hình 2.13) bố trí thanh thông tin chi nhánh 5S & lối vào Cổng Nhân sự ở trên cùng, thanh điều hướng các phân khu (Bộ sưu tập, So sánh & Trả góp, TCO 5 năm, Đặt lịch lái thử) và vùng tiêu điểm (Hero) trình diễn trực quan các mẫu xe điện và xe xăng chủ lực kèm bảng thông số nổi bật (Công suất, Tăng tốc 0–100 km/h, Tầm hoạt động và Giá niêm yết).", citations=[12])
    add_figure(doc, "v3_01_hero_atelier.png",
               "Hình 2.13: Giao diện mẫu HTML — Trang chủ Showroom Ô tô Điện và Xăng",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_hero", width_inches=6.25)

    add_h3(doc, "2.5.3. Giao diện danh mục 8 dòng xe điện/xăng & sắp xếp ưu tiên", "sec_2_5_3")
    add_para(doc, "Màn hình Bộ sưu tập (Hình 2.14) hiển thị 8 dòng xe Thuần Điện (EV), Hybrid (PHEV) và Động cơ Xăng (ICE), hỗ trợ thanh tìm kiếm, bộ lọc theo loại nhiên liệu, lọc xe sẵn số khung VIN giao ngay, đánh dấu yêu thích và chế độ sắp xếp Đề xuất Tự động Ưu tiên (Auto-Priority) gắn nhãn nổi bật lên các mẫu xe sẵn kho và tối ưu chi phí nhất.")
    add_figure(doc, "v3_02_collection_autopriority.png",
               "Hình 2.14: Giao diện mẫu HTML — Danh mục 8 Dòng xe Điện/Hybrid/Xăng",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_col", width_inches=6.25)

    add_h3(doc, "2.5.4. Giao diện cấu hình xe theo tỉnh/thành & phiếu báo giá A4", "sec_2_5_4")
    add_para(doc, "Màn hình Cấu hình xe (Hình 2.15) cho phép khách hàng chọn màu sơn ngoại thất, nội thất, gói trang bị, chọn số khung VIN sẵn kho theo thứ tự ưu tiên FIFO & Pin SoH 100%, chọn khu vực đăng ký biển số (TP.HCM, Hà Nội, Tỉnh) để hệ thống tự tính lệ phí trước bạ (miễn 0% đối với ô tô điện theo Nghị định 51/2025/NĐ-CP [1]), đặt cọc giữ xe hoặc xuất Phiếu Báo Giá Lăn Bánh khổ A4.", citations=[1])
    add_figure(doc, "v3_03_configurator_quotation_a4.png",
               "Hình 2.15: Giao diện mẫu HTML — Cấu hình Xe theo Tỉnh/Thành & Báo giá A4",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_cfg", width_inches=6.25, cite_ref=1)

    add_h3(doc, "2.5.5. Giao diện so sánh 3 xe, phân tích TCO 5 năm & lịch trả góp", "sec_2_5_5")
    add_para(doc, "Màn hình So sánh và Phân tích Tài chính (Hình 2.16) thiết kế bảng so sánh song song 3 mẫu xe (Điện vs Hybrid vs Xăng) theo 10 tiêu chí kỹ thuật, kết hợp biểu đồ so sánh Tổng chi phí sở hữu 5 năm (TCO: giá mua, lệ phí trước bạ, chi phí sạc điện/đổ xăng, bảo dưỡng) theo quãng đường di chuyển hàng năm và biểu đồ ước tính lịch trả góp ngân hàng từ 36 đến 84 tháng.")
    add_figure(doc, "v3_04_tco_compare_finance.png",
               "Hình 2.16: Giao diện mẫu HTML — Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO)",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_tco", width_inches=6.25)

    add_h3(doc, "2.5.6. Giao diện đặt lịch lái thử (QR Pass) & trợ lý AI tư vấn", "sec_2_5_6")
    add_para(doc, "Màn hình Đặt lịch Lái thử Riêng tư (Hình 2.17) cho phép khách hàng nhập thông tin liên hệ, chọn mẫu xe và chi nhánh Showroom 5S để nhận ngay Thẻ QR Pass, mức ưu tiên SLA và tên cố vấn phụ trách. Góc màn hình tích hợp khung Trợ lý AI Tư vấn [14] hỗ trợ giải đáp so sánh xe điện/xe xăng, ước tính ngân sách và gợi ý mẫu xe phù hợp theo nhu cầu.", citations=[14])
    add_figure(doc, "v3_05_concierge_ai.png",
               "Hình 2.17: Giao diện mẫu HTML — Đặt lịch Lái thử QR & Trợ lý AI Tư vấn",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_ai", width_inches=6.25, cite_ref=14)

    if part == "a":
        return

    add_h3(doc, "2.5.7. Giao diện Trung tâm Điều hành Executive BI & báo cáo thống kê", "sec_2_5_7")
    add_para(doc, "Màn hình Trung tâm Điều hành Thống kê (Hình 2.18) dành cho Ban Giám đốc, hiển thị tổng quan doanh thu hợp nhất, lợi nhuận gộp ước tính, tồn kho số khung VIN, cảnh báo số tác vụ P1 khẩn cấp, biểu đồ cơ cấu doanh thu theo loại nhiên liệu (EV/Hybrid/Xăng), danh sách hợp đồng gần nhất cùng các nút xuất báo cáo CSV và in khổ A4.")
    add_figure(doc, "v3_06_erp_bi_command.png",
               "Hình 2.18: Giao diện thiết kế — Trung tâm Điều hành Thống kê (Executive BI)",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_bi", width_inches=6.25)

    add_h3(doc, "2.5.8. Giao diện điều phối Auto-Ưu tiên SLA & AI hỗ trợ quản trị", "sec_2_5_8")
    add_para(doc, "Màn hình Điều phối Auto-Ưu tiên SLA & AI Quản trị (Hình 2.19) trực quan hóa yêu cầu nghiệp vụ tự động hóa: hiển thị 4 chỉ số SLA, nút kích hoạt quét ưu tiên và cân bằng tải nhân sự, 4 thẻ Chỉ thị AI Quản trị (AI-OPS-01..04) cho phép lãnh đạo phê duyệt thực thi, khung hỏi đáp AI dành cho quản lý [14], Hàng đợi công việc xếp điểm 99→0 và bảng 6 luật nghiệp vụ AutomationRules.", citations=[14])
    add_figure(doc, "v3_07_erp_autopriority_ai_ops.png",
               "Hình 2.19: Giao diện thiết kế — Điều phối Auto-Ưu tiên SLA & AI Quản trị",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_ops", width_inches=6.25)

    add_h3(doc, "2.5.9. Giao diện quản lý kho VIN, CRM, Hợp đồng A4 & Xưởng 5S / Sạc EV", "sec_2_5_9")
    add_para(doc, "Nhóm 4 màn hình tác nghiệp nội bộ bao gồm: (1) Quản lý Kho số khung VIN (nhập xe, theo dõi trạng thái sẵn kho/đã cọc/đã bán, chỉ số Pin SoH % và ẩn cột giá vốn đối với vai trò không có quyền); (2) Quản lý phễu CRM, quét mã QR Check-in lái thử và duyệt hồ sơ Thu cũ Đổi mới Trade-In; (3) Quản lý Hợp đồng đặt cọc/mua bán và in mẫu Hợp đồng A4; (4) Quản lý Xưởng dịch vụ 5S, xuất nhập kho phụ tùng và theo dõi trạng thái trụ sạc nhanh EV 350kW.")

    add_h3(doc, "2.5.10. Giao diện quản lý tài khoản nhân sự, 6 vai trò & bảng lương hoa hồng", "sec_2_5_10")
    add_para(doc, "Màn hình Quản lý Tài khoản Nhân sự (Hình 2.20) trình bày 6 nhóm chức danh kèm số lượng phân hệ Xem/Sửa tương ứng, biểu mẫu tạo mới tài khoản nhân sự/Admin và bảng danh sách nhân viên cho phép điều chỉnh vai trò, khóa/mở tài khoản và theo dõi số lượng tác vụ SLA đang phụ trách. Kết hợp cùng phân hệ Chấm công & Bảng lương giúp tự động cộng hoa hồng bán xe theo tỷ lệ chức danh.")
    add_figure(doc, "v3_08_erp_staff_accounts.png",
               "Hình 2.20: Giao diện thiết kế — Quản lý Tài khoản Nhân sự, 6 Vai trò & SLA",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_staff", width_inches=6.25)

    add_h3(doc, "2.5.11. Giao diện ma trận phân quyền RBAC 18×6 & giao diện di động mẫu HTML", "sec_2_5_11")
    add_para(doc, "Màn hình Quản trị Hệ thống (Hình 2.21) thiết kế Ma trận Phân quyền RBAC 2 cấp độ (18 phân hệ × 6 vai trò [11]) cho phép quản trị viên cấu hình trực quan 3 mức (Không quyền / Chỉ xem / Xem + Sửa), cấu hình tham số nghiệp vụ (giá điện/xăng, mức thuế EV) và tra cứu Nhật ký Kiểm toán SystemAuditLogs. Song song đó, bản mẫu giao diện di động HTML dành cho khách hàng (Hình 2.22) minh họa bố cục màn hình nhỏ gọn [13] giúp khách tra cứu 8 dòng xe, xem Ví QR Pass lái thử, hỏi AI tư vấn, kiểm tra trụ sạc EV và đặt lịch bảo dưỡng 5S thuận tiện trên điện thoại.", citations=[11, 13])
    add_figure(doc, "v3_09_erp_rbac_audit.png",
               "Hình 2.21: Giao diện thiết kế — Ma trận Phân quyền RBAC 2 Cấp (18×6) & Audit",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_rbac", width_inches=6.25, cite_ref=11)
    add_figure(doc, "v3_10_mobile_pwa_sync.png",
               "Hình 2.22: Giao diện mẫu HTML Di động — Tra cứu Xe, QR Pass & Trạm sạc EV",
               "Ảnh chụp bản mẫu giao diện di động HTML minh họa (khổ màn hình điện thoại)", "fig_ui_mob", width_inches=3.15, cite_ref=13)

    if part == "b":
        return

    # ================= KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN (BỎ MỤC HẠN CHẾ THEO YÊU CẦU!) =================
    doc.add_page_break()
    add_h1(doc, "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "sec_kl")
    add_para(doc, "Đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\" đã hoàn thành trọn vẹn các mục tiêu đề ra của học phần Phân tích và Thiết kế Hệ thống Thông tin: (1) Khảo sát, hệ thống hóa đầy đủ quy trình nghiệp vụ, 6 biểu mẫu chuẩn, yêu cầu chức năng/phi chức năng và các quy tắc nghiệp vụ hiện đại (Auto-Ưu tiên SLA, AI hỗ trợ tư vấn và quản trị, phân quyền RBAC 2 cấp tách biệt quyền Xem và Sửa); (2) Mô hình hóa đồng bộ theo cả Hướng cấu trúc (BFD, DFD mức Ngữ cảnh/0/1, ERD 28 thực thể kèm file thiết kế chuẩn Draw.io) và Hướng đối tượng (UML Use Case tổng quát và chi tiết, Activity, Sequence, Class Diagram); (3) Thiết kế và chuẩn hóa hoàn chỉnh cơ sở dữ liệu 28 bảng đạt chuẩn 3NF kèm đặc tả cấu trúc chi tiết từng bảng riêng biệt; (4) Thiết kế trực quan 11 nhóm giao diện màn hình thông qua các bản mẫu giao diện HTML minh họa cho Web khách hàng, giao diện di động khách hàng và cổng quản trị Showroom đáp ứng tiêu chuẩn chất lượng hệ thống ISO/IEC 25010.", "1. Kết quả đạt được: ", citations=[15])
    add_para(doc, "Từ bản phân tích và thiết kế chuẩn hóa này, ở các giai đoạn tiếp theo đề tài có thể mở rộng theo ba hướng thực tiễn: (i) Hiện thực hóa lập trình hoàn chỉnh hệ thống đa nền tảng (Web, Ứng dụng di động và Máy chủ xử lý tập trung) dựa trên lược đồ cơ sở dữ liệu 28 bảng chuẩn 3NF đã thiết kế; (ii) Tích hợp cổng thanh toán trực tuyến VNPay/VietQR động để xác nhận tiền đặt cọc tự động và xuất hóa đơn điện tử theo quy định; (iii) Kết nối giao thức chuẩn OCPP với phần cứng trụ sạc nhanh EV tại Showroom và đọc trực tiếp dữ liệu sức khỏe pin (SoH %) từ xe qua cổng chẩn đoán OBD-II/Telematics.", "2. Hướng phát triển: ")

    # ================= TÀI LIỆU THAM KHẢO (CHUẨN HỌC THUẬT: TIẾNG VIỆT & TIẾNG ANH, HANGING INDENT) =================
    doc.add_page_break()
    add_h1(doc, "TÀI LIỆU THAM KHẢO", "sec_refs")

    def _render_ref_group(group_title: str, lang_code: str):
        pg = doc.add_paragraph()
        pg.paragraph_format.space_before = Pt(8)
        pg.paragraph_format.space_after = Pt(6)
        rg = pg.add_run(group_title)
        rg.bold = True; rg.font.name = "Times New Roman"; rg.font.size = Pt(13)
        rg.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

        for rid, lang, author_year, italic_title, publisher, url, back_bm, back_label in REFERENCES:
            if lang != lang_code:
                continue
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.first_line_indent = Cm(-1.0)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.35
            add_bookmark(p, f"ref_{rid:02d}")

            r_num = p.add_run(f"[{rid}] ")
            r_num.bold = True; r_num.font.name = "Times New Roman"; r_num.font.size = Pt(12.5)
            r_num.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

            r_au = p.add_run(f"{author_year} ")
            r_au.font.name = "Times New Roman"; r_au.font.size = Pt(12.5)
            r_au.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

            r_ti = p.add_run(f"{italic_title} ")
            r_ti.italic = True; r_ti.font.name = "Times New Roman"; r_ti.font.size = Pt(12.5)
            r_ti.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

            r_pub = p.add_run(f"{publisher} Truy cập từ: ")
            r_pub.font.name = "Times New Roman"; r_pub.font.size = Pt(12.5)
            r_pub.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

            add_external_link(p, url, url, size=11.5)
            p.add_run("  ")
            add_internal_link(p, f"(↩ {back_label})", back_bm, italic=True, color="047857", size=10.5, underline=False)

    _render_ref_group("I. Văn bản pháp quy và Tài liệu Tiếng Việt", "vi")
    _render_ref_group("II. Giáo trình, Công trình Khoa học và Tiêu chuẩn Quốc tế (Tiếng Anh)", "en")
