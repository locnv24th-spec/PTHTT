"""
Chapter 2 — Section 2.5 (Thiet ke giao dien man hinh: 2.5.1 -> 2.5.11, Hinh 2.50 -> Hinh 2.63, Bang 2.62),
Ket luan & Huong phat trien (KHONG co Han che cua de tai),
Tai lieu tham khao (17 nguon Viet Nam chinh thong voi lien ket 2 chieu),
va PHU LUC: Bang Doi chieu Toan bo 12 Ca su dung (UC01 -> UC12) voi Bieu do va Giao dien (Bang PL.1)!
"""
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx_helpers import (
    add_h1, add_h2, add_h3, add_para, add_table, add_figure,
    add_bookmark, add_internal_link, add_external_link
)
from sec_front_ch1 import REFERENCES, UC_META


def build_ch2_5_and_conclusion(doc, part: str = "full"):
    add_h2(doc, "2.5. Thiết kế giao diện màn hình (11 nhóm giao diện mẫu HTML minh họa)", "sec_2_5", page_break_before=True)
    add_para(doc, "Nhằm trực quan hóa các yêu cầu chức năng và luồng nghiệp vụ đã phân tích ở các mục trước, tác giả thiết kế 11 nhóm màn hình giao diện tuân thủ 10 quy tắc vàng trong thiết kế UI/UX [16] và chuẩn chất lượng phần mềm ISO/IEC 25010 [17]. Trong phạm vi học phần Phân tích và Thiết kế Hệ thống Thông tin, các màn hình dành cho khách hàng (Web bán hàng Showroom và giao diện di động khách hàng) cùng cổng quản trị Showroom nội bộ được dựng dưới dạng bản mẫu giao diện HTML minh họa để chụp ảnh và đặc tả đầy đủ mục đích, đối tượng sử dụng, thành phần nhập liệu, nút chức năng và quy tắc kiểm tra dữ liệu đầu vào.", citations=[16, 17])

    add_h3(doc, "2.5.1. Giao diện đăng nhập, đăng ký khách hàng và xác thực nhân sự", "sec_2_5_1")
    add_para(doc, "Màn hình xác thực (Hình 2.50) phục vụ trực tiếp UC01, tách biệt rõ hai phân khu: (1) Phân khu Khách hàng cho phép đăng nhập tài khoản thành viên hoặc đăng ký mới (Họ tên, Email, SĐT, Mật khẩu); (2) Phân khu Nhân sự & Quản trị xác thực 6 chức danh để nạp đúng Ma trận RBAC 18×6.")
    add_para(doc, "Kiểm tra định dạng Email hợp lệ, độ dài mật khẩu tối thiểu, báo lỗi rõ khi sai thông tin hoặc tài khoản tạm khóa (IsActive = 0), và tự động điều hướng về đúng màn hình chính theo vai trò.", "Quy tắc kiểm tra đầu vào & luồng thao tác: ", bullet=True)
    add_figure(doc, "v3_00_login_auth.png",
               "Hình 2.50: Giao diện mẫu HTML — Đăng nhập, Đăng ký Khách hàng và Xác thực Nhân sự",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_login", width_inches=6.10, cite_ref=15)

    add_h3(doc, "2.5.2. Giao diện trang chủ Showroom ô tô điện và xăng (mẫu HTML)", "sec_2_5_2")
    add_para(doc, "Bản mẫu giao diện HTML trang chủ Showroom (Hình 2.51) hướng đến khách vãng lai và khách VIP, bố trí thanh thông tin 3 chi nhánh 5S & lối vào Cổng Nhân sự, thanh điều hướng các phân khu (Bộ sưu tập, So sánh & Trả góp, TCO 5 năm, Đặt lịch lái thử) và vùng tiêu điểm trình diễn mẫu xe chủ lực kèm thông số nổi bật [16].", citations=[16])
    add_para(doc, "Người dùng chuyển đổi nhanh giữa các dòng xe nổi bật trên banner, bấm 'Cấu hình ngay' để mở màn hình Bespoke Studio hoặc bấm 'Đặt lịch lái thử' để di chuyển xuống phân khu đăng ký lịch hẹn.", "Thành phần điều khiển & tương tác chính: ", bullet=True)
    add_figure(doc, "v3_01_hero_atelier.png",
               "Hình 2.51: Giao diện mẫu HTML — Trang chủ Showroom Ô tô Điện và Xăng",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_hero", width_inches=6.10)

    add_h3(doc, "2.5.3. Giao diện danh mục 8 dòng xe điện/xăng và sắp xếp ưu tiên", "sec_2_5_3")
    add_para(doc, "Màn hình Bộ sưu tập (Hình 2.52) hiển thị trọn vẹn 8 dòng xe Thuần Điện (EV), Hybrid (PHEV) và Động cơ Xăng (ICE), trang bị ô tìm kiếm, bộ lọc nhiên liệu, bộ lọc xe sẵn VIN giao ngay và chế độ sắp xếp Auto-Priority gắn nhãn nổi bật lên các mẫu xe sẵn kho tối ưu nhất.")
    add_para(doc, "Mỗi thẻ xe hiển thị ảnh đại diện, loại động cơ, công suất, tầm hoạt động, số lượng VIN sẵn kho, giá niêm yết và hai nút tác vụ chính ('Cấu hình' và 'So sánh').", "Bố cục thẻ sản phẩm & kiểm soát hiển thị: ", bullet=True)
    add_figure(doc, "v3_02_collection_autopriority.png",
               "Hình 2.52: Giao diện mẫu HTML — Danh mục 8 Dòng xe Điện/Hybrid/Xăng và Sắp xếp Ưu tiên",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_col", width_inches=6.10)

    add_h3(doc, "2.5.4. Giao diện cấu hình xe theo tỉnh/thành và phiếu báo giá A4", "sec_2_5_4")
    add_para(doc, "Màn hình Cấu hình xe (Hình 2.53) phục vụ UC03 và UC08, cho phép chọn màu sơn, nội thất, gói công nghệ, chọn số VIN FIFO & Pin SoH 100%, chọn tỉnh/thành đăng ký biển số (Thông tư 60/2023/TT-BTC [3]) để tự tính lệ phí trước bạ (0% cho EV theo Nghị định 51/2025/NĐ-CP [1], 10%–12% cho xe xăng/Hybrid theo Nghị định 10/2022/NĐ-CP [2]), đặt cọc 5% hoặc xuất Phiếu Báo giá Lăn bánh A4.", citations=[1, 2, 3])
    add_para(doc, "Mọi thay đổi về màu sơn, gói tùy chọn, mã ưu đãi hoặc tỉnh/thành đều tự động cập nhật ngay bảng dự toán chi tiết và nút xuất bản in khổ A4 chuẩn doanh nghiệp.", "Ràng buộc tính toán & đầu ra chứng từ: ", bullet=True)
    add_figure(doc, "v3_03_configurator_quotation_a4.png",
               "Hình 2.53: Giao diện mẫu HTML — Cấu hình Xe theo Tỉnh/Thành và Phiếu Báo giá Lăn bánh A4",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_cfg", width_inches=6.10, cite_ref=1)

    add_h3(doc, "2.5.5. Giao diện so sánh 3 xe, phân tích TCO 5 năm và lịch trả góp", "sec_2_5_5")
    add_para(doc, "Màn hình So sánh và Phân tích Tài chính (Hình 2.54) đặt song song 3 mẫu xe (Điện vs Hybrid vs Xăng) theo 10 tiêu chí kỹ thuật, kết hợp biểu đồ so sánh Tổng chi phí sở hữu 5 năm (TCO) theo quãng đường di chuyển/năm và biểu đồ ước tính lịch trả góp ngân hàng từ 36 đến 84 tháng.")
    add_para(doc, "Khách hàng điều chỉnh thanh trượt km/năm (10.000–50.000 km), tỷ lệ trả trước (20%–50%) và kỳ hạn vay để thấy ngay khoản tiền tiết kiệm sau 5 năm cùng mức góp hàng tháng.", "Tham số nhập liệu & trực quan hóa số liệu: ", bullet=True)
    add_figure(doc, "v3_04_tco_compare_finance.png",
               "Hình 2.54: Giao diện mẫu HTML — Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO) Xe Điện và Xe Xăng",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_tco", width_inches=6.10)

    add_h3(doc, "2.5.6. Giao diện đặt lịch lái thử (QR Pass) và trợ lý AI tư vấn", "sec_2_5_6")
    add_para(doc, "Màn hình Đặt lịch Lái thử Riêng tư (Hình 2.55) phục vụ UC06, cho phép nhập Họ tên, SĐT, mẫu xe, chi nhánh Showroom 5S và khung giờ để nhận ngay Thẻ QR Pass, mức SLA và tên cố vấn phụ trách; tích hợp khung Trợ lý AI Tư vấn phù hợp định hướng ứng dụng AI theo Quyết định 127/QĐ-TTg [6].", citations=[6])
    add_para(doc, "Kiểm tra số điện thoại hợp lệ (10 chữ số) và khung giờ lịch hẹn lớn hơn thời điểm hiện tại; khung AI cung cấp sẵn các nút gợi ý nhanh về thuế xe điện, trả góp và TCO.", "Kiểm tra ràng buộc lịch hẹn & tương tác AI: ", bullet=True)
    add_figure(doc, "v3_05_concierge_ai.png",
               "Hình 2.55: Giao diện mẫu HTML — Đặt lịch Lái thử QR Pass và Trợ lý AI Tư vấn",
               "Ảnh chụp bản mẫu giao diện HTML minh họa thiết kế màn hình", "fig_ui_ai", width_inches=6.10, cite_ref=6)

    if part == "a":
        return

    add_h3(doc, "2.5.7. Giao diện Trung tâm Điều hành Executive BI và báo cáo thống kê", "sec_2_5_7")
    add_para(doc, "Màn hình Trung tâm Điều hành Thống kê (Hình 2.56) phục vụ UC11 cho Ban Giám đốc và Tài chính, hiển thị doanh thu hợp nhất, lợi nhuận gộp ước tính, tồn kho VIN, cảnh báo số tác vụ P1 khẩn cấp, biểu đồ doanh thu theo EV/Hybrid/Xăng cùng nút xuất CSV và in báo cáo A4.")
    add_para(doc, "Các chỉ số KPI tổng hợp trực tiếp từ khung nhìn vw_SalesByFuelType và bảng PriorityWorkQueue, cho phép lọc nhanh theo nhóm nhiên liệu.", "Nguồn dữ liệu tổng hợp & xuất báo cáo: ", bullet=True)
    add_figure(doc, "v3_06_erp_bi_command.png",
               "Hình 2.56: Giao diện thiết kế — Trung tâm Điều hành Thống kê (Executive BI)",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_bi", width_inches=6.10)

    add_h3(doc, "2.5.8. Giao diện điều phối Auto-Ưu tiên SLA và AI hỗ trợ quản trị", "sec_2_5_8")
    add_para(doc, "Màn hình Điều phối Auto-Ưu tiên SLA & AI Quản trị (Hình 2.57) phục vụ UC09, hiển thị 4 chỉ số SLA, nút quét ưu tiên & cân bằng tải, 4 thẻ Chỉ thị AI Quản trị (AI-OPS-01..04) thực thi 1 chạm [6], khung hỏi đáp AI cho quản lý, hàng đợi điểm 99→0 và bảng 6 luật AutomationRules.", citations=[6])
    add_para(doc, "Tác vụ P1 (SLA 15 phút) được tô nổi bật trên đỉnh bảng kèm đếm ngược hạn chót; mọi thao tác phê duyệt đều yêu cầu CanEdit và ghi vết SystemAuditLogs.", "Cơ chế cảnh báo SLA & kiểm soát phê duyệt: ", bullet=True)
    add_figure(doc, "v3_07_erp_autopriority_ai_ops.png",
               "Hình 2.57: Giao diện thiết kế — Điều phối Auto-Ưu tiên SLA và AI Hỗ trợ Quản trị",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_ops", width_inches=6.10)

    add_h3(doc, "2.5.9. Giao diện quản lý kho VIN, CRM, Hợp đồng A4 và Xưởng 5S / Sạc EV", "sec_2_5_9")
    add_para(doc, "Nhóm màn hình tác nghiệp nội bộ phục vụ trực tiếp UC04, UC05, UC07, UC08 và UC10 được minh họa qua ba màn hình trọng tâm (Hình 2.58, Hình 2.59 và Hình 2.60): (1) Kho Số khung VIN sắp xếp FIFO, Pin SoH % và ẩn cột Giá vốn với Sales; (2) Phễu CRM Auto-Priority, quét QR Check-in, duyệt Trade-In và xuất Hợp đồng A4; (3) Xưởng Dịch vụ 5S, cảnh báo tồn phụ tùng và giám sát trụ sạc EV 350kW.")
    add_para(doc, "Áp dụng kiểm soát chuyển trạng thái hợp lệ (không đưa VIN đã bán quay lại sẵn kho, không xuất phụ tùng vượt StockQuantity) và liên kết tự động doanh số bàn giao sang bảng hoa hồng.", "Ràng buộc toàn vẹn nghiệp vụ tác nghiệp: ", bullet=True)
    add_figure(doc, "v3_07b_erp_vin_inventory.png",
               "Hình 2.58: Giao diện thiết kế — Quản lý Kho Số khung VIN (FIFO, Pin SoH %) và Kiểm soát Ẩn Giá vốn",
               "Ảnh chụp bản mẫu giao diện HTML minh họa cổng quản trị Showroom", "fig_ui_vin", width_inches=6.10)
    add_figure(doc, "v3_07c_erp_crm_contract_a4.png",
               "Hình 2.59: Giao diện thiết kế — Phễu CRM Auto-Priority, Quét QR Check-in và Hợp đồng Mua bán A4",
               "Ảnh chụp bản mẫu giao diện HTML minh họa cổng quản trị Showroom", "fig_ui_crm_hd", width_inches=6.10, cite_ref=4)
    add_figure(doc, "v3_07d_erp_workshop_5s_charger.png",
               "Hình 2.60: Giao diện thiết kế — Xưởng Dịch vụ 5S, Cảnh báo Kho Phụ tùng và Trạm Sạc EV 350kW",
               "Ảnh chụp bản mẫu giao diện HTML minh họa cổng quản trị Showroom", "fig_ui_5s", width_inches=6.10)

    add_h3(doc, "2.5.10. Giao diện quản lý tài khoản nhân sự, 6 vai trò và bảng lương hoa hồng", "sec_2_5_10")
    add_para(doc, "Màn hình Quản lý Tài khoản Nhân sự (Hình 2.61) phục vụ UC11 và UC12, trình bày 6 nhóm chức danh kèm số phân hệ Xem/Sửa, biểu mẫu tạo mới nhân sự, nút điều chỉnh vai trò hoặc khóa/mở tài khoản, kết hợp chấm công và tính bảng lương hoa hồng tự động.")
    add_para(doc, "Kiểm tra duy nhất EmployeeCode và Email công vụ trước khi cấp tài khoản; cấm khóa tài khoản Super Admin cuối cùng đang hoạt động.", "Ràng buộc quản trị nhân sự & an toàn tài khoản: ", bullet=True)
    add_figure(doc, "v3_08_erp_staff_accounts.png",
               "Hình 2.61: Giao diện thiết kế — Quản lý Tài khoản Nhân sự, 6 Vai trò và Giám sát SLA",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_staff", width_inches=6.10)

    add_h3(doc, "2.5.11. Giao diện ma trận phân quyền RBAC 18×6 và giao diện di động mẫu HTML", "sec_2_5_11")
    add_para(doc, "Màn hình Quản trị Hệ thống (Hình 2.62) phục vụ UC12 với Ma trận Phân quyền RBAC 2 cấp (18 phân hệ × 6 vai trò [15]) bảo vệ dữ liệu khách hàng theo Nghị định 13/2023/NĐ-CP [5], cho phép cấu hình 3 mức (Không quyền / Chỉ xem / Xem + Sửa) và tra cứu Nhật ký Kiểm toán SystemAuditLogs. Song song đó, bản mẫu giao diện di động HTML dành cho khách hàng (Hình 2.63) minh họa bố cục màn hình nhỏ gọn [16] giúp khách tra cứu 8 dòng xe, xem Ví QR Pass, hỏi AI tư vấn, kiểm tra trụ sạc EV và đặt lịch 5S trên điện thoại.", citations=[5, 15, 16])
    add_figure(doc, "v3_09_erp_rbac_audit.png",
               "Hình 2.62: Giao diện thiết kế — Ma trận Phân quyền RBAC 2 Cấp (18×6) và Nhật ký Kiểm toán",
               "Ảnh chụp bản mẫu giao diện thiết kế cổng quản trị Showroom", "fig_ui_rbac", width_inches=6.10, cite_ref=15)
    add_figure(doc, "v3_10_mobile_pwa_sync.png",
               "Hình 2.63: Giao diện mẫu HTML Di động — Tra cứu Xe, Ví QR Pass và Trạm sạc EV",
               "Ảnh chụp bản mẫu giao diện di động HTML minh họa (khổ màn hình điện thoại)", "fig_ui_mob", width_inches=2.70, cite_ref=16)

    add_para(doc, "Bảng 2.62 tổng hợp đầy đủ đối tượng sử dụng, thành phần nhập liệu/điều khiển và các bảng cơ sở dữ liệu liên kết của toàn bộ 11 nhóm màn hình giao diện.")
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
    ], "Bảng 2.62: Tổng hợp Đặc tả Thành phần Nhập liệu, Ràng buộc và Tác vụ của 11 Nhóm Giao diện", "tbl_ui_spec", [0.48, 1.40, 1.05, 1.95, 1.42], compact=True, page_break_before=True)

    if part == "b":
        return

    # ================= KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN (KHÔNG CÓ MỤC HẠN CHẾ THEO YÊU CẦU!) =================
    add_h1(doc, "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "sec_kl", page_break_before=True)
    add_para(doc, "Đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\" đã hoàn thành trọn vẹn và nhất quán toàn bộ các mục tiêu của học phần Phân tích và Thiết kế Hệ thống Thông tin: (1) Hệ thống hóa đầy đủ cơ sở lý thuyết kèm bảng ký hiệu, quy trình xây dựng, ví dụ minh họa và cách đọc cho mọi loại sơ đồ; (2) Khảo sát và đặc tả đầy đủ bài toán quản lý Showroom 3 chi nhánh 5S với 6 biểu mẫu (kèm 4 khung mô phỏng chứng từ trực quan), 12 yêu cầu chức năng (YC01–YC12), yêu cầu phi chức năng, 12 quy tắc nghiệp vụ (QT01–QT12), 6 luật Auto-Priority SLA, 4 Chỉ thị AI Quản trị và Ma trận phân quyền RBAC 18×6; (3) Mô hình hóa đồng bộ theo Hướng cấu trúc (BFD, DFD Ngữ cảnh/Mức 0/đầy đủ 5 sơ đồ Mức 1 và ERD quan niệm 28 thực thể) và Hướng đối tượng với độ truy vết 1–1 tuyệt đối cho cả 12 Ca sử dụng (1 Use Case tổng quát, 12 Use Case chi tiết, 12 thẻ đặc tả dọc, 12 Biểu đồ Hoạt động phân làn, 12 Biểu đồ Tuần tự 3 lớp BCE và Biểu đồ Lớp tổng thể); (4) Thiết kế và chuẩn hóa hoàn chỉnh cơ sở dữ liệu 28 bảng chuẩn 3NF (293 cột SQL, 36 khóa ngoại, 2 Views, 1 Stored Procedure) kèm sơ đồ vật lý khổ ngang A4 và 28 bảng Data Dictionary chi tiết; (5) Thiết kế 11 nhóm giao diện màn hình mẫu HTML minh họa đáp ứng tiêu chuẩn ISO/IEC 25010.", "1. Kết quả đạt được: ", citations=[17])
    add_para(doc, "Từ bản đặc tả phân tích và thiết kế hoàn chỉnh này, ở các giai đoạn tiếp theo đề tài có thể triển khai mở rộng theo ba hướng thực tiễn: (i) Hiện thực hóa lập trình đầy đủ hệ thống đa nền tảng (Web, Ứng dụng di động và Máy chủ xử lý tập trung) trên lược đồ 28 bảng chuẩn 3NF đã thiết kế; (ii) Tích hợp cổng thanh toán trực tuyến VNPay/VietQR động để xác nhận tiền đặt cọc 5% tự động và xuất hóa đơn điện tử theo quy định; (iii) Kết nối giao thức chuẩn OCPP với phần cứng trụ sạc nhanh EV tại Showroom và đọc trực tiếp dữ liệu sức khỏe pin (SoH %) từ xe qua cổng chẩn đoán OBD-II/Telematics.", "2. Hướng phát triển: ")

    # ================= TÀI LIỆU THAM KHẢO (17 NGUỒN VIỆT NAM CHÍNH THỐNG, LIÊN KẾT 2 CHIỀU) =================
    add_h1(doc, "TÀI LIỆU THAM KHẢO", "sec_refs", page_break_before=True)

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
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.left_indent = Cm(1.0)
            p.paragraph_format.first_line_indent = Cm(-1.0)
            p.paragraph_format.space_after = Pt(6)
            p.paragraph_format.line_spacing = 1.35
            add_bookmark(p, f"ref_{rid:02d}")

            r_num = p.add_run(f"[{rid}] ")
            r_num.bold = True; r_num.font.name = "Times New Roman"; r_num.font.size = Pt(12.5); r_num.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
            r_au = p.add_run(f"{author_year} ")
            r_au.font.name = "Times New Roman"; r_au.font.size = Pt(12.5); r_au.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
            r_ti = p.add_run(f"{italic_title} ")
            r_ti.italic = True; r_ti.font.name = "Times New Roman"; r_ti.font.size = Pt(12.5); r_ti.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
            r_pub = p.add_run(f"{publisher} Truy cập từ: ")
            r_pub.font.name = "Times New Roman"; r_pub.font.size = Pt(12.5); r_pub.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

            add_external_link(p, url, url, size=11.5)
            p.add_run(" ")
            add_internal_link(p, f"(↩ {back_label})", back_bm, italic=True, color="047857", size=10.5, underline=False)

    _render_ref_group("I. Văn bản Quy phạm Pháp luật Việt Nam", "law")
    _render_ref_group("II. Giáo trình và Học liệu Đại học Việt Nam", "edu")
    _render_ref_group("III. Báo chí Chuyên ngành và Tài liệu Kỹ thuật Tiếng Việt", "vn_tech")

    # ================= PHỤ LỤC: BẢNG ĐỐI CHIẾU TOÀN BỘ 12 CA SỬ DỤNG VÀ BIỂU ĐỒ (9.5/10 SIGNATURE!) =================
    add_h1(doc, "PHỤ LỤC: BẢNG ĐỐI CHIẾU CA SỬ DỤNG VÀ BIỂU ĐỒ", "sec_phuluc", page_break_before=True)
    add_para(doc, "Nhằm hỗ trợ giảng viên và người đọc kiểm chứng nhanh tính đồng bộ 1–1 xuyên suốt toàn bộ báo cáo từ yêu cầu chức năng (YC01–YC12) sang biểu đồ Use Case chi tiết, bảng đặc tả, biểu đồ Hoạt động, biểu đồ Tuần tự 3 lớp BCE và màn hình giao diện thiết kế, Bảng PL.1 tổng hợp đầy đủ ma trận đối chiếu cho cả 12 Ca sử dụng trọng tâm.")
    ui_map = ["2.5.1 (Hình 2.50)", "2.5.2–2.5.3 (Hình 2.51–2.52)", "2.5.4–2.5.5 (Hình 2.53–2.54)",
              "2.5.9 (Hình 2.58)", "2.5.9 (Hình 2.59)", "2.5.6 & 2.5.9 (Hình 2.55, 2.59)",
              "2.5.9 (Hình 2.59)", "2.5.4 & 2.5.9 (Hình 2.53, 2.59)", "2.5.8 (Hình 2.57)",
              "2.5.9 & 2.5.11 (Hình 2.60, 2.63)", "2.5.7 & 2.5.10 (Hình 2.56, 2.61)", "2.5.10–2.5.11 (Hình 2.61–2.62)"]
    trace_rows = []
    for idx, code, title in UC_META:
        trace_rows.append([
            f"{code}\n(YC{idx:02d})",
            title,
            f"Hình 2.{10 + idx}",
            f"Bảng 2.{15 + idx}",
            f"Hình 2.{22 + idx}",
            f"Hình 2.{34 + idx}",
            ui_map[idx - 1],
        ])
    add_table(
        doc,
        ["Mã UC", "Tên Ca sử dụng", "UC Chi tiết", "Đặc tả UC", "Hoạt động", "Tuần tự BCE", "Giao diện UI"],
        trace_rows,
        "Bảng PL.1: Bảng Đối chiếu Toàn bộ 12 Ca sử dụng (UC01 – UC12) với Biểu đồ và Giao diện",
        "tbl_pl_trace",
        [0.62, 1.78, 0.72, 0.72, 0.72, 0.74, 1.00],
        compact=True,
    )
