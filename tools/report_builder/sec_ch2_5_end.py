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
    add_para(doc, "Nhằm trực quan hóa các yêu cầu chức năng và luồng nghiệp vụ đã phân tích ở các mục trước, tác giả thiết kế 11 nhóm màn hình giao diện tuân thủ 10 quy tắc vàng trong thiết kế UI/UX [16] và chuẩn chất lượng phần mềm ISO/IEC 25010 [17]. Trong phạm vi học phần Phân tích và Thiết kế Hệ thống Thông tin, các màn hình dành cho khách hàng (Web bán hàng Showroom và giao diện di động khách hàng) cùng cổng quản trị Showroom nội bộ được dựng dưới dạng bản mẫu giao diện HTML minh họa để chụp ảnh và đặc tả đầy đủ mục đích, đối tượng sử dụng, thành phần nhập liệu, nút chức năng và quy tắc kiểm tra dữ liệu đầu vào.", citations=[16, 17])

    add_h3(doc, "2.5.1. Giao diện đăng nhập, đăng ký khách hàng & xác thực nhân sự", "sec_2_5_1")
    add_para(doc, "Màn hình xác thực (Hình 2.13) được thiết kế tách biệt rõ hai phân khu phục vụ hai nhóm đối tượng độc lập: (1) Phân khu Khách hàng cho phép đăng nhập tài khoản thành viên hoặc đăng ký tài khoản mới (Họ tên, Email, Số điện thoại, Mật khẩu) để lưu xe yêu thích, đặt cọc giữ số khung VIN và theo dõi lịch bảo dưỡng; (2) Phân khu Nhân sự & Quản trị sử dụng tài khoản nội bộ theo 6 chức danh để truy cập đúng các phân hệ được cấp quyền trong ma trận RBAC 2 cấp.")
    add_para(doc, "Hệ thống kiểm tra định dạng Email hợp lệ, độ dài mật khẩu tối thiểu, báo lỗi rõ ràng khi sai thông tin đăng nhập hoặc tài khoản nhân sự đang ở trạng thái tạm khóa (IsActive = 0), và tự động điều hướng về đúng màn hình chính theo vai trò người dùng.", "Quy tắc kiểm tra đầu vào & luồng thao tác: ", bullet=True)
    add_figure(doc, "v3_00_login_auth.png",
               "Hình 2.13: Giao diện mẫu HTML — Đăng nhập, Đăng ký Khách hàng và Xác thực Nhân sự",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_login", width_inches=6.15, cite_ref=15)

    add_h3(doc, "2.5.2. Giao diện trang chủ Showroom ô tô điện và xăng (mẫu HTML)", "sec_2_5_2")
    add_para(doc, "Bản mẫu giao diện HTML trang chủ Showroom (Hình 2.14) hướng đến khách hàng vãng lai và khách hàng thành viên, bố trí thanh thông tin 3 chi nhánh 5S & lối vào Cổng Nhân sự ở trên cùng, thanh điều hướng các phân khu nghiệp vụ (Bộ sưu tập, So sánh & Trả góp, TCO 5 năm, Đặt lịch lái thử) và vùng tiêu điểm (Hero) trình diễn trực quan các mẫu xe điện và xe xăng chủ lực kèm bảng thông số nổi bật (Công suất, Tăng tốc 0–100 km/h, Tầm hoạt động và Giá niêm yết) theo nguyên tắc hiển thị trực quan và nhất quán [16].", citations=[16])
    add_para(doc, "Người dùng có thể chuyển đổi nhanh giữa các dòng xe nổi bật ngay trên banner, bấm nút 'Cấu hình ngay' để nhảy thẳng sang màn hình Bespoke Studio hoặc bấm 'Đặt lịch lái thử' để di chuyển xuống phân khu đăng ký lịch hẹn.", "Thành phần điều khiển & tương tác chính: ", bullet=True)
    add_figure(doc, "v3_01_hero_atelier.png",
               "Hình 2.14: Giao diện mẫu HTML — Trang chủ Showroom Ô tô Điện và Xăng",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_hero", width_inches=6.15)

    add_h3(doc, "2.5.3. Giao diện danh mục 8 dòng xe điện/xăng & sắp xếp ưu tiên", "sec_2_5_3")
    add_para(doc, "Màn hình Bộ sưu tập (Hình 2.15) hiển thị trọn vẹn 8 dòng xe Thuần Điện (EV), Hybrid (PHEV) và Động cơ Xăng (ICE), trang bị ô tìm kiếm theo tên/thương hiệu, bộ lọc theo loại nhiên liệu, bộ lọc xe sẵn số khung VIN giao ngay, danh sách yêu thích và chế độ sắp xếp Đề xuất Tự động Ưu tiên (Auto-Priority) tự động gắn nhãn nổi bật lên các mẫu xe sẵn kho và tối ưu chi phí nhất.")
    add_para(doc, "Mỗi thẻ xe trình bày ảnh đại diện, loại nhiên liệu, công suất, tầm hoạt động, số lượng số khung VIN sẵn kho, giá niêm yết và hai nút tác vụ chính ('Cấu hình' và 'So sánh'), giúp khách hàng đối chiếu nhanh trước khi quyết định.", "Bố cục thẻ sản phẩm & kiểm soát hiển thị: ", bullet=True)
    add_figure(doc, "v3_02_collection_autopriority.png",
               "Hình 2.15: Giao diện mẫu HTML — Danh mục 8 Dòng xe Điện/Hybrid/Xăng và Sắp xếp Ưu tiên",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_col", width_inches=6.15)

    add_h3(doc, "2.5.4. Giao diện cấu hình xe theo tỉnh/thành & phiếu báo giá A4", "sec_2_5_4")
    add_para(doc, "Màn hình Cấu hình xe (Hình 2.16) cho phép khách hàng chọn màu sơn ngoại thất, nội thất, gói trang bị, chọn số khung VIN sẵn kho theo thứ tự ưu tiên FIFO & Pin SoH 100%, chọn khu vực đăng ký biển số (TP.HCM, Hà Nội, Tỉnh theo Thông tư 60/2023/TT-BTC [3]) để hệ thống tự tính lệ phí trước bạ (miễn 0% đối với ô tô điện theo Nghị định 51/2025/NĐ-CP [1], 10%–12% đối với xe xăng/Hybrid theo Nghị định 10/2022/NĐ-CP [2]), đặt cọc giữ xe 5% hoặc xuất Phiếu Báo Giá Lăn Bánh khổ A4.", citations=[1, 2, 3])
    add_para(doc, "Mọi thay đổi về màu sơn, gói tùy chọn, mã ưu đãi hoặc tỉnh/thành đăng ký đều tự động cập nhật ngay bảng dự toán chi tiết (Giá niêm yết + Tùy chọn + Trước bạ + Biển số + Phí đường bộ/BH = Tổng lăn bánh) và nút xuất bản in khổ A4 chuẩn doanh nghiệp.", "Ràng buộc tính toán & đầu ra chứng từ: ", bullet=True)
    add_figure(doc, "v3_03_configurator_quotation_a4.png",
               "Hình 2.16: Giao diện mẫu HTML — Cấu hình Xe theo Tỉnh/Thành và Phiếu Báo giá Lăn bánh A4",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_cfg", width_inches=6.15, cite_ref=1)

    add_h3(doc, "2.5.5. Giao diện so sánh 3 xe, phân tích TCO 5 năm & lịch trả góp", "sec_2_5_5")
    add_para(doc, "Màn hình So sánh và Phân tích Tài chính (Hình 2.17) thiết kế bảng so sánh song song 3 mẫu xe (Điện vs Hybrid vs Xăng) theo 10 tiêu chí kỹ thuật, kết hợp biểu đồ so sánh Tổng chi phí sở hữu 5 năm (TCO: giá mua, lệ phí trước bạ, chi phí sạc điện/đổ xăng, bảo dưỡng định kỳ) theo quãng đường di chuyển hàng năm và biểu đồ ước tính lịch trả góp ngân hàng từ 36 đến 84 tháng.")
    add_para(doc, "Khách hàng điều chỉnh thanh trượt số km di chuyển/năm (10.000–50.000 km), tỷ lệ trả trước (20%–50%) và kỳ hạn vay; hệ thống tính ngay khoản tiền tiết kiệm khi chọn xe điện so với xe xăng sau 5 năm cùng mức góp hàng tháng.", "Tham số nhập liệu & trực quan hóa số liệu: ", bullet=True)
    add_figure(doc, "v3_04_tco_compare_finance.png",
               "Hình 2.17: Giao diện mẫu HTML — Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO) Xe Điện và Xe Xăng",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_tco", width_inches=6.15)

    add_h3(doc, "2.5.6. Giao diện đặt lịch lái thử (QR Pass) & trợ lý AI tư vấn", "sec_2_5_6")
    add_para(doc, "Màn hình Đặt lịch Lái thử Riêng tư (Hình 2.18) cho phép khách hàng nhập Họ tên, Số điện thoại, chọn mẫu xe, chi nhánh Showroom 5S và khung giờ để nhận ngay Thẻ QR Pass, mức ưu tiên SLA và tên cố vấn phụ trách. Góc màn hình tích hợp khung Trợ lý AI Tư vấn phù hợp định hướng ứng dụng AI trong doanh nghiệp theo Quyết định 127/QĐ-TTg [6], hỗ trợ giải đáp so sánh xe điện/xe xăng, ước tính ngân sách và gợi ý mẫu xe phù hợp theo nhu cầu.", citations=[6])
    add_para(doc, "Biểu mẫu bắt buộc kiểm tra Số điện thoại hợp lệ (10 chữ số) và khung giờ lịch hẹn phải lớn hơn thời điểm hiện tại; khung AI Tư vấn cung cấp sẵn các nút câu hỏi gợi ý nhanh về thuế xe điện, trả góp và so sánh TCO.", "Kiểm tra ràng buộc lịch hẹn & tương tác AI: ", bullet=True)
    add_figure(doc, "v3_05_concierge_ai.png",
               "Hình 2.18: Giao diện mẫu HTML — Đặt lịch Lái thử QR Pass và Trợ lý AI Tư vấn",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_ai", width_inches=6.15, cite_ref=6)

    if part == "a":
        return

    add_h3(doc, "2.5.7. Giao diện Trung tâm Điều hành Executive BI & báo cáo thống kê", "sec_2_5_7")
    add_para(doc, "Màn hình Trung tâm Điều hành Thống kê (Hình 2.19) dành cho Ban Giám đốc (CEO/Giám đốc Showroom) và phòng Tài chính, hiển thị tổng quan doanh thu hợp nhất, lợi nhuận gộp ước tính, tồn kho số khung VIN, cảnh báo số tác vụ P1 khẩn cấp, biểu đồ cơ cấu doanh thu theo loại nhiên liệu (EV/Hybrid/Xăng), danh sách hợp đồng gần nhất cùng các nút xuất báo cáo CSV và in khổ A4.")
    add_para(doc, "Các chỉ số KPI tổng hợp trực tiếp từ khung nhìn vw_SalesByFuelType và bảng PriorityWorkQueue, cho phép lãnh đạo lọc nhanh theo nhóm nhiên liệu và đối chiếu biên lợi nhuận giữa xe điện với xe xăng.", "Nguồn dữ liệu tổng hợp & chức năng xuất báo cáo: ", bullet=True)
    add_figure(doc, "v3_06_erp_bi_command.png",
               "Hình 2.19: Giao diện thiết kế — Trung tâm Điều hành Thống kê (Executive BI)",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_bi", width_inches=6.15)

    add_h3(doc, "2.5.8. Giao diện điều phối Auto-Ưu tiên SLA & AI hỗ trợ quản trị", "sec_2_5_8")
    add_para(doc, "Màn hình Điều phối Auto-Ưu tiên SLA & AI Quản trị (Hình 2.20) trực quan hóa yêu cầu nghiệp vụ tự động hóa: hiển thị 4 chỉ số SLA, nút kích hoạt quét ưu tiên và cân bằng tải nhân sự, 4 thẻ Chỉ thị AI Quản trị (AI-OPS-01..04) cho phép lãnh đạo phê duyệt thực thi, khung hỏi đáp AI dành cho quản lý theo định hướng ứng dụng AI [6], Hàng đợi công việc xếp điểm 99→0 và bảng 6 luật nghiệp vụ AutomationRules.", citations=[6])
    add_para(doc, "Các tác vụ P1 (SLA 15 phút) được tô nổi bật màu đỏ trên đỉnh bảng cùng đếm ngược hạn chót xử lý; mọi thao tác phê duyệt chỉ thị AI đều yêu cầu quyền Chỉnh sửa (CanEdit) và tự động ghi vết người thực hiện vào SystemAuditLogs.", "Cơ chế cảnh báo SLA & kiểm soát phê duyệt: ", bullet=True)
    add_figure(doc, "v3_07_erp_autopriority_ai_ops.png",
               "Hình 2.20: Giao diện thiết kế — Điều phối Auto-Ưu tiên SLA và AI Hỗ trợ Quản trị",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_ops", width_inches=6.15)

    add_h3(doc, "2.5.9. Giao diện quản lý kho VIN, CRM, Hợp đồng A4 & Xưởng 5S / Sạc EV", "sec_2_5_9")
    add_para(doc, "Nhóm màn hình tác nghiệp nội bộ phục vụ trực tiếp đội ngũ Kinh doanh, Tài chính và Kỹ sư Xưởng 5S, được minh họa trực quan qua 3 màn hình trọng tâm (Hình 2.21, Hình 2.22 và Hình 2.23): (1) Quản lý Kho số khung VIN (nhập xe, theo dõi trạng thái sẵn kho/đã cọc/đã bán, xếp ưu tiên FIFO, chỉ số Pin SoH % và tự động ẩn cột Giá vốn đối với vai trò không có quyền); (2) Phễu CRM xếp hạng ưu tiên, quét mã QR Check-in lái thử, duyệt hồ sơ Thu cũ Đổi mới Trade-In và xuất mẫu Hợp đồng đặt cọc/mua bán khổ A4; (3) Điều hành Xưởng dịch vụ 5S, đo chỉ số Pin SoH %, cảnh báo tồn kho phụ tùng tối thiểu và giám sát trạng thái trụ sạc nhanh EV 350kW.")
    add_para(doc, "Hệ thống áp dụng kiểm soát trạng thái hợp lệ (không cho chuyển số VIN đã bán quay ngược về sẵn kho, không cho xuất phụ tùng vượt quá StockQuantity hiện có) và tự động liên kết dữ liệu hợp đồng bàn giao sang bảng tính hoa hồng nhân sự.", "Ràng buộc toàn vẹn nghiệp vụ tác nghiệp: ", bullet=True)
    add_figure(doc, "v3_07b_erp_vin_inventory.png",
               "Hình 2.21: Giao diện thiết kế — Quản lý Kho Số khung VIN (FIFO, Pin SoH %) và Kiểm soát Ẩn Giá vốn",
               "Ảnh chụp bản mẫu giao diện HTML minh họa cổng quản trị Showroom", "fig_ui_vin", width_inches=6.15)
    add_figure(doc, "v3_07c_erp_crm_contract_a4.png",
               "Hình 2.22: Giao diện thiết kế — Phễu CRM Auto-Priority, Quét QR Check-in và Hợp đồng Mua bán A4",
               "Ảnh chụp bản mẫu giao diện HTML minh họa cổng quản trị Showroom", "fig_ui_crm_hd", width_inches=6.15, cite_ref=4)
    add_figure(doc, "v3_07d_erp_workshop_5s_charger.png",
               "Hình 2.23: Giao diện thiết kế — Xưởng Dịch vụ 5S, Cảnh báo Kho Phụ tùng và Trạm Sạc EV 350kW",
               "Ảnh chụp bản mẫu giao diện HTML minh họa cổng quản trị Showroom", "fig_ui_5s", width_inches=6.15)

    add_h3(doc, "2.5.10. Giao diện quản lý tài khoản nhân sự, 6 vai trò & bảng lương hoa hồng", "sec_2_5_10")
    add_para(doc, "Màn hình Quản lý Tài khoản Nhân sự (Hình 2.24) dành riêng cho Ban Giám đốc và Quản trị hệ thống, trình bày 6 nhóm chức danh kèm số lượng phân hệ Xem/Sửa tương ứng, biểu mẫu tạo mới tài khoản nhân sự/Admin và bảng danh sách nhân viên cho phép điều chỉnh vai trò, khóa/mở tài khoản và theo dõi số lượng tác vụ SLA đang phụ trách. Kết hợp cùng phân hệ Chấm công & Bảng lương giúp tự động cộng hoa hồng bán xe theo tỷ lệ chức danh.")
    add_para(doc, "Kiểm tra duy nhất Mã nhân viên và Email công vụ trước khi cấp tài khoản; không cho phép khóa tài khoản Super Admin cuối cùng đang hoạt động nhằm đảm bảo tính sẵn sàng quản trị của hệ thống.", "Ràng buộc quản trị nhân sự & an toàn tài khoản: ", bullet=True)
    add_figure(doc, "v3_08_erp_staff_accounts.png",
               "Hình 2.24: Giao diện thiết kế — Quản lý Tài khoản Nhân sự, 6 Vai trò và Giám sát SLA",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_staff", width_inches=6.15)

    add_h3(doc, "2.5.11. Giao diện ma trận phân quyền RBAC 18×6 & giao diện di động mẫu HTML", "sec_2_5_11")
    add_para(doc, "Màn hình Quản trị Hệ thống (Hình 2.25) thiết kế Ma trận Phân quyền RBAC 2 cấp độ (18 phân hệ × 6 vai trò [15]) bảo đảm bảo vệ dữ liệu khách hàng theo Nghị định 13/2023/NĐ-CP [5], cho phép quản trị viên cấu hình trực quan 3 mức (Không quyền / Chỉ xem / Xem + Sửa), cấu hình tham số nghiệp vụ và tra cứu Nhật ký Kiểm toán SystemAuditLogs. Song song đó, bản mẫu giao diện di động HTML dành cho khách hàng (Hình 2.26) minh họa bố cục màn hình nhỏ gọn [16] giúp khách tra cứu 8 dòng xe, xem Ví QR Pass lái thử, hỏi AI tư vấn, kiểm tra trụ sạc EV và đặt lịch bảo dưỡng 5S thuận tiện trên điện thoại.", citations=[5, 15, 16])
    add_figure(doc, "v3_09_erp_rbac_audit.png",
               "Hình 2.25: Giao diện thiết kế — Ma trận Phân quyền RBAC 2 Cấp (18×6) và Nhật ký Kiểm toán",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_rbac", width_inches=6.15, cite_ref=15)
    add_figure(doc, "v3_10_mobile_pwa_sync.png",
               "Hình 2.26: Giao diện mẫu HTML Di động — Tra cứu Xe, Ví QR Pass và Trạm sạc EV",
               "Ảnh chụp bản mẫu giao diện di động HTML minh họa (khổ màn hình điện thoại)", "fig_ui_mob", width_inches=3.15, cite_ref=16)

    add_para(doc, "Để hệ thống hóa đầy đủ thiết kế màn hình cho toàn bộ 11 nhóm giao diện, Bảng 2.42 tổng hợp đối tượng sử dụng, thành phần nhập liệu/hiển thị, ràng buộc kiểm tra và các bảng cơ sở dữ liệu liên kết của từng nhóm màn hình.")
    add_table(doc, ["Mục", "Nhóm giao diện màn hình", "Đối tượng sử dụng", "Thành phần nhập liệu & Nút chức năng chính", "Bảng CSDL liên kết"], [
        ["2.5.1", "Đăng nhập, Đăng ký & Xác thực", "Khách hàng, 6 Vai trò Nội bộ", "Email, Mật khẩu, Họ tên, SĐT; Nút Đăng nhập / Đăng ký / Đổi cổng", "Customers, Employees, Roles, RolePermissions"],
        ["2.5.2", "Trang chủ Showroom (Mẫu HTML)", "Khách vãng lai & VIP", "Thanh chọn chi nhánh 5S, Thanh điều hướng, Nút Cấu hình / Lái thử", "Showrooms, VehicleModels, Brands"],
        ["2.5.3", "Danh mục 8 Xe & Auto-Priority", "Khách vãng lai & VIP", "Ô tìm kiếm, Bộ lọc EV/Hybrid/Xăng, Sẵn VIN, Sắp xếp Ưu tiên, Yêu thích", "VehicleModels, VehicleCategories, VehicleInventory"],
        ["2.5.4", "Cấu hình Xe & Báo giá A4", "Khách vãng lai & VIP", "Chọn màu sơn, nội thất, gói Tech, VIN FIFO, Tỉnh/Thành; In Báo giá A4 / Đặt cọc", "VehicleTrimsAndColors, VehicleInventory, Promotions"],
        ["2.5.5", "So sánh 3 Xe, TCO 5 năm & Vay", "Khách vãng lai & VIP", "Chọn 3 xe, Thanh trượt km/năm, % trả trước, Kỳ hạn vay 36–84 tháng", "VehicleModels, SystemSettings"],
        ["2.5.6", "Đặt lịch Lái thử QR & AI Tư vấn", "Khách vãng lai & VIP", "Họ tên, SĐT, Mẫu xe, Chi nhánh, Giờ hẹn; Khung chat AI; Nhận QR Pass", "TestDriveBookings, SalesLeads, AiConversations"],
        ["2.5.7", "Trung tâm Thống kê Executive BI", "CEO, Giám đốc, Tài chính", "Bộ lọc nhiên liệu, Biểu đồ doanh thu EV/Xăng; Xuất CSV / In Báo cáo A4", "VehicleOrders, VehicleInventory, vw_SalesByFuelType"],
        ["2.5.8", "Auto-Ưu tiên SLA & AI Quản trị", "CEO, Giám đốc Showroom", "Nút Chạy Auto-Priority, 4 Nút Phê duyệt Chỉ thị AI, Khung AI Quản trị", "AutomationRules, PriorityWorkQueue, AiManagementInsights"],
        ["2.5.9", "Kho VIN, CRM, HĐ A4 & Xưởng 5S", "Sales, Kỹ sư 5S, Giám đốc", "Nhập VIN, Check-in QR, Duyệt Trade-In, In HĐ A4, Đo Pin SoH %, Bật/tắt Trụ sạc", "VehicleInventory, Orders, TradeIn, Service, Parts, Chargers"],
        ["2.5.10", "Tài khoản Nhân sự & Bảng lương", "CEO / Admin, Tài chính – HR", "Form cấp tài khoản, Đổi vai trò, Khóa/mở TK, Chấm công, Tính lương hoa hồng", "Employees, Roles, Attendances, vw_EmployeePayrollCommission"],
        ["2.5.11", "Ma trận RBAC 18×6 & Di động HTML", "Admin & Khách hàng Di động", "Lưới RBAC 3 mức (Không/Xem/Xem+Sửa), Nhật ký Audit; Tab Di động (Xe, QR, Sạc)", "Features, RolePermissions, SystemAuditLogs, ChargingStations"],
    ], "Bảng 2.42: Tổng hợp Đặc tả Thành phần Nhập liệu, Ràng buộc và Tác vụ của 11 Nhóm Giao diện", "tbl_ui_spec", [0.48, 1.40, 1.05, 1.95, 1.42], compact=True, page_break_before=True)

    if part == "b":
        return

    # ================= KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN (BỎ MỤC HẠN CHẾ THEO YÊU CẦU!) =================
    doc.add_page_break()
    add_h1(doc, "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "sec_kl")
    add_para(doc, "Đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\" đã hoàn thành trọn vẹn các mục tiêu đề ra của học phần Phân tích và Thiết kế Hệ thống Thông tin: (1) Khảo sát, hệ thống hóa đầy đủ quy trình nghiệp vụ, 6 biểu mẫu chuẩn, yêu cầu chức năng/phi chức năng và các quy tắc nghiệp vụ hiện đại (Auto-Ưu tiên SLA, AI hỗ trợ tư vấn và quản trị, phân quyền RBAC 2 cấp tách biệt quyền Xem và Sửa); (2) Mô hình hóa đồng bộ theo cả Hướng cấu trúc (BFD, DFD mức Ngữ cảnh/0/1, ERD 28 thực thể kèm file thiết kế chuẩn Draw.io) và Hướng đối tượng (UML Use Case tổng quát và chi tiết kèm 12 đặc tả ca sử dụng, Activity, Sequence, Class Diagram); (3) Thiết kế và chuẩn hóa hoàn chỉnh cơ sở dữ liệu 28 bảng đạt chuẩn 3NF kèm chứng minh phụ thuộc hàm và đặc tả cấu trúc chi tiết từng bảng riêng biệt; (4) Thiết kế trực quan 11 nhóm giao diện màn hình thông qua các bản mẫu giao diện HTML minh họa cho Web khách hàng, giao diện di động khách hàng và cổng quản trị Showroom đáp ứng tiêu chuẩn chất lượng hệ thống ISO/IEC 25010.", "1. Kết quả đạt được: ", citations=[17])
    add_para(doc, "Từ bản phân tích và thiết kế chuẩn hóa này, ở các giai đoạn tiếp theo đề tài có thể mở rộng theo ba hướng thực tiễn: (i) Hiện thực hóa lập trình hoàn chỉnh hệ thống đa nền tảng (Web, Ứng dụng di động và Máy chủ xử lý tập trung) dựa trên lược đồ cơ sở dữ liệu 28 bảng chuẩn 3NF đã thiết kế; (ii) Tích hợp cổng thanh toán trực tuyến VNPay/VietQR động để xác nhận tiền đặt cọc tự động và xuất hóa đơn điện tử theo quy định; (iii) Kết nối giao thức chuẩn OCPP với phần cứng trụ sạc nhanh EV tại Showroom và đọc trực tiếp dữ liệu sức khỏe pin (SoH %) từ xe qua cổng chẩn đoán OBD-II/Telematics.", "2. Hướng phát triển: ")

    # ================= TÀI LIỆU THAM KHẢO (17 NGUỒN: 3 VIỆT + 14 QUỐC TẾ, HANGING INDENT) =================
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
            # Use LEFT alignment for bibliography entries containing long URLs so Word NEVER stretches word gaps!
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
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
            p.add_run(" ")
            add_internal_link(p, f"(↩ {back_label})", back_bm, italic=True, color="047857", size=10.5, underline=False)

    _render_ref_group("I. Văn bản Quy phạm Pháp luật Việt Nam", "law")
    _render_ref_group("II. Giáo trình và Học liệu Đại học Việt Nam", "edu")
    _render_ref_group("III. Báo chí Chuyên ngành và Tài liệu Kỹ thuật Tiếng Việt", "vn_tech")
