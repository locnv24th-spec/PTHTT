"""
Chapter 2 — Section 2.5 (Thiet ke giao dien man hinh: 2.5.1 -> 2.5.11 + Code Map + QA),
Ket luan & Huong phat trien, and Tai lieu tham khao (15 real citations with 2-way links!).
"""
from docx.shared import Pt, RGBColor
from docx_helpers import (
    add_h1, add_h2, add_h3, add_para, add_table, add_figure,
    add_bookmark, add_internal_link, add_external_link
)
from sec_front_ch1 import REFERENCES


def build_ch2_5_and_conclusion(doc, part: str = "full"):
    doc.add_page_break()
    add_h2(doc, "2.5. Thiết kế giao diện màn hình (11 Nhóm Giao diện Thực tế v3.0)", "sec_2_5")
    add_para(doc, "Toàn bộ hệ thống giao diện người dùng được thiết kế theo ngôn ngữ thẩm mỹ Luxury Automotive Atelier (tông Obsidian Black kết hợp Brushed Champagne Gold, phông chữ Cormorant Garamond và Outfit), phát triển bằng React 19 + TypeScript + Tailwind CSS [12]. Dưới đây là đặc tả chi tiết 11 nhóm màn hình cốt lõi kèm hình ảnh chụp thực tế từ hệ thống đang chạy (0 lỗi console, 0 lỗi HTTP).", citations=[12])

    add_h3(doc, "2.5.1. Giao diện đăng nhập, đăng ký AutoVerse ID & Cổng Xác thực Nhân sự", "sec_2_5_1")
    add_para(doc, "Màn hình xác thực (CustomerGarageModal.tsx) tách biệt rõ hai cổng: (1) Cổng Khách hàng & VIP cho phép đăng nhập hoặc đăng ký tài khoản AutoVerse ID mới trực tiếp (POST /api/auth/register, tặng +500 điểm thưởng); (2) Cổng Nhân sự & Quản trị DMS sử dụng email công vụ (@autoverse.vn) xác thực JWT Bearer (RFC 7519 [10]) và nạp tự động tập quyền RBAC 2 cấp theo chức danh. Bên dưới form tích hợp danh mục ẩn mở nhanh 6 vai trò để thuận tiện kiểm chứng phân quyền.", citations=[10])

    add_h3(doc, "2.5.2. Giao diện trang chủ Showroom Hạng Sang (AutoVerse Atelier)", "sec_2_5_2")
    add_para(doc, "Màn hình trang chủ (App.tsx & ShowroomPage.tsx) gồm thanh Executive Utility Bar (hiển thị 3 chi nhánh 5S, Hotline 24/7, mã QR Mobile App và lối vào Cổng Nội bộ Nhân sự), thanh điều hướng kính mờ, Hero tương tác chuyển đổi trực tiếp giữa các mẫu xe Flagship kèm thanh thông số telemetry sống (Công suất HP, 0–100 km/h, Tầm hoạt động km, Giá niêm yết) và trạng thái kết nối thời gian thực CONNECTED (Hình 2.13).", citations=[12])
    add_figure(doc, "v3_01_hero_atelier.png",
               "Hình 2.13: Giao diện Trang chủ Showroom Hạng Sang AutoVerse Bespoke Atelier (v3.0)",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier (1440×900, 0 lỗi console)", "fig_ui_hero", width_inches=6.25)

    add_h3(doc, "2.5.3. Giao diện quản lý danh mục 8 dòng xe & Sắp xếp Auto-Priority", "sec_2_5_3")
    add_para(doc, "Khu vực Bộ sưu tập trưng bày đủ 8 dòng xe Thuần Điện (EV), Hybrid (PHEV) và Động cơ Xăng (ICE), trang bị thanh tìm kiếm thời gian thực, bộ lọc theo nhiên liệu, bộ lọc 'Sẵn VIN giao ngay', danh sách 'Đã lưu yêu thích' (lưu localStorage) và chế độ sắp xếp Đề xuất Tự động Thông minh (Auto-Priority) tự gắn nhãn 'Đề xuất Ưu tiên' lên các mẫu xe sẵn kho và tối ưu ưu đãi nhất (Hình 2.14).")
    add_figure(doc, "v3_02_collection_autopriority.png",
               "Hình 2.14: Giao diện Bộ sưu tập 8 Dòng xe Điện/Hybrid/Xăng & Sắp xếp Auto-Priority",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier v3.0", "fig_ui_col", width_inches=6.25)

    add_h3(doc, "2.5.4. Giao diện cấu hình Bespoke theo Tỉnh/Thành & Phiếu Báo giá A4", "sec_2_5_4")
    add_para(doc, "Khi chọn 'Cấu hình' trên bất kỳ mẫu xe nào, màn hình Bespoke Studio cho phép chọn màu sơn ngoại thất (có lớp phủ màu trực quan), nội thất da Nappa, gói công nghệ, chọn số khung VIN sẵn kho được xếp tự động theo FIFO & Pin SoH 100%, chọn khu vực đăng ký biển số (TP.HCM, Hà Nội, Đà Nẵng/Tỉnh) để tính chính xác lệ phí trước bạ (0% EV theo Nghị định 51/2025/NĐ-CP [1]), đặt cọc khóa VIN hoặc bấm 'Phiếu Báo Giá A4' để in/lưu PDF báo giá chính thức (Hình 2.15).", citations=[1])
    add_figure(doc, "v3_03_configurator_quotation_a4.png",
               "Hình 2.15: Giao diện Cấu hình Bespoke theo Tỉnh/Thành (Hà Nội) & Phiếu Báo Giá Lăn Bánh A4",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier v3.0", "fig_ui_cfg", width_inches=6.25, cite_ref=1)

    add_h3(doc, "2.5.5. Giao diện so sánh 3 xe song song, phân tích TCO 5 năm & lịch trả góp", "sec_2_5_5")
    add_para(doc, "Thành phần CompareAndFinanceSection.tsx và khu vực TCO Analytics cho phép đặt cạnh nhau 3 mẫu xe bất kỳ (Điện vs Hybrid vs Xăng) trên 10 tiêu chí kỹ thuật, kết hợp biểu đồ cột chồng Recharts so sánh Tổng chi phí sở hữu 5 năm (giá mua, trước bạ, điện/xăng, bảo dưỡng) theo quãng đường di chuyển/năm và biểu đồ miền dư nợ trả góp ngân hàng 36–84 tháng (Hình 2.16).")
    add_figure(doc, "v3_04_tco_compare_finance.png",
               "Hình 2.16: Giao diện Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO) Xe Điện vs Xe Xăng",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier v3.0", "fig_ui_tco", width_inches=6.25)

    add_h3(doc, "2.5.6. Giao diện đặt lịch lái thử riêng tư (QR Pass) & Trợ lý AI Concierge", "sec_2_5_6")
    add_para(doc, "Phân khu Private Atelier Appointment cho phép cả khách vãng lai không cần đăng nhập đặt lịch lái thử riêng tư hoặc nhận tư vấn tài chính 1:1, nhận ngay Thẻ QR Pass, mức Auto-Priority (P1/P2) và tên cố vấn được chỉ định tự động. Song hành là cửa sổ nổi AI Concierge (AiCopilotWidget.tsx) truy vấn dữ liệu kho sống từ SQL Server (tùy chọn kết hợp Google Gemini 2.0 Flash [14]), trả về phân tích kèm thẻ xe bấm mở thẳng cấu hình (Hình 2.17).", citations=[14])
    add_figure(doc, "v3_05_concierge_ai.png",
               "Hình 2.17: Giao diện Đặt lịch Lái thử Riêng tư (Auto-Priority SLA) & Trợ lý AI Concierge",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Atelier v3.0", "fig_ui_ai", width_inches=6.25, cite_ref=14)

    if part == "a":
        return

    add_h3(doc, "2.5.7. Giao diện Trung tâm Điều hành Executive BI & Báo cáo thống kê", "sec_2_5_7")
    add_para(doc, "Màn hình Executive BI Command (EnterpriseErpPortal.tsx — tab 'bi') tổng hợp trực quan doanh thu hợp nhất, lợi nhuận gộp ước tính, tồn kho 16 số khung VIN, cảnh báo số tác vụ P1 Khẩn cấp, biểu đồ cơ cấu doanh thu EV/Hybrid/Petrol, danh sách hợp đồng gần nhất đồng bộ từ Web/Mobile App cùng hai nút 'Xuất CSV Doanh thu' và 'In Báo cáo A4' (Hình 2.18).")
    add_figure(doc, "v3_06_erp_bi_command.png",
               "Hình 2.18: Giao diện Trung tâm Điều hành Doanh nghiệp — Executive BI Command",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Command v3.0 (CEO / Super Admin)", "fig_ui_bi", width_inches=6.25)

    add_h3(doc, "2.5.8. Giao diện Điều phối Auto-Ưu tiên SLA & AI Quản trị 1 Chạm", "sec_2_5_8")
    add_para(doc, "Phân hệ Auto-Ưu tiên & AI Quản trị (tab 'auto_ops') là trung tâm tự động hóa của doanh nghiệp: hiển thị 4 chỉ số SLA sống, nút 'Chạy Auto-Ưu tiên & Cân bằng Tải Toàn hệ thống', 4 thẻ Chỉ thị AI Quản trị (AI-OPS-01..04) kèm nút 'Phê duyệt & Thực thi AI ngay', cửa sổ Chat AI Executive Copilot dành riêng cho Ban Giám đốc [14], Hàng đợi SLA xếp điểm 99→0 và bảng 6 luật AutomationRules (Hình 2.19).", citations=[14])
    add_figure(doc, "v3_07_erp_autopriority_ai_ops.png",
               "Hình 2.19: Giao diện Điều phối Auto-Ưu tiên SLA, Chỉ thị AI Quản trị 1 Chạm & Copilot",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Command v3.0", "fig_ui_ops", width_inches=6.25)

    add_h3(doc, "2.5.9. Giao diện quản lý kho VIN, CRM, Hợp đồng A4 & Xưởng 5S / Trạm sạc 350kW", "sec_2_5_9")
    add_para(doc, "Bốn phân hệ tác nghiệp (tabs 'inventory', 'crm', 'orders', 'service') cung cấp trọn vẹn vòng đời từ lúc nhập xe theo số khung VIN, phân bổ Lead CRM theo điểm Auto-Priority, quét mã QR Check-in lái thử, phê duyệt hồ sơ thu cũ Trade-In, chuyển trạng thái hợp đồng & in Hợp đồng Mua bán Xe khổ A4, đến quản lý lệnh bảo dưỡng xưởng 5S đo Pin SoH %, nhập bổ sung +15 phụ tùng và bật/tắt trạng thái trụ sạc 350kW đồng bộ tức thời sang App khách hàng.")

    add_h3(doc, "2.5.10. Giao diện quản lý tài khoản nhân sự, 6 vai trò & bảng lương hoa hồng", "sec_2_5_10")
    add_para(doc, "Phân hệ Quản lý Tài khoản Nhân sự (tab 'staff') hiển thị 6 thẻ chức danh với số lượng phân hệ Xem/Sửa tương ứng, biểu mẫu cấp mới tài khoản nhân viên/Admin (chỉ mở cho Super Admin), và bảng nhân sự cho phép đổi vai trò trực tiếp, khóa/mở tài khoản và giám sát số lượng tác vụ SLA đang phụ trách của từng người (Hình 2.20). Kết hợp với tab 'hr' để chấm công vào/ra ca và tính lương cộng hoa hồng bán xe tự động.")
    add_figure(doc, "v3_08_erp_staff_accounts.png",
               "Hình 2.20: Giao diện Quản lý Tài khoản Nhân sự, 6 Vai trò & Giám sát Tải SLA",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Command v3.0", "fig_ui_staff", width_inches=6.25)

    add_h3(doc, "2.5.11. Giao diện ma trận phân quyền RBAC 18×6, Audit Logs & Mobile App PWA", "sec_2_5_11")
    add_para(doc, "Phân hệ Quản trị Hệ thống (tab 'admin') trình bày Ma trận RBAC 2 cấp độ (18 phân hệ × 6 vai trò [11]) cho phép Admin nhấp luân chuyển 3 trạng thái Không quyền (—) → CHỈ XEM → XEM + SỬA, cấu hình tham số động (giá điện/xăng, thuế EV, Gemini API Key), xuất Backup JSON 28 bảng và theo dõi Nhật ký Kiểm toán SystemAuditLogs (Hình 2.21). Song song đó, Ứng dụng Di động AutoVerse Mobile PWA [13] đồng bộ thời gian thực qua SignalR [8] giúp khách hàng xem 8 xe, đặt cọc VIN, chat AI, xem trạm sạc 350kW, giữ Ví QR Pass và đặt lịch bảo dưỡng 5S ngay trên điện thoại (Hình 2.22).", citations=[8, 11, 13])
    add_figure(doc, "v3_09_erp_rbac_audit.png",
               "Hình 2.21: Giao diện Ma trận Phân quyền Động RBAC 2 Cấp (18×6: Xem/Sửa) & Kiểm toán",
               "Ảnh chụp trực tiếp từ hệ thống AutoVerse Command v3.0", "fig_ui_rbac", width_inches=6.25, cite_ref=11)
    add_figure(doc, "v3_10_mobile_pwa_sync.png",
               "Hình 2.22: Giao diện Ứng dụng Di động AutoVerse Mobile PWA đồng bộ Realtime (SYNC)",
               "Ảnh chụp trực tiếp từ AutoVerse Mobile PWA (http://localhost:5174, 460×900)", "fig_ui_mob", width_inches=3.15, cite_ref=13)

    # Bảng 2.41 Code Map + Bảng 2.42 Kiểm thử
    add_table(doc, ["#", "Chức năng nghiệp vụ", "Backend (.NET 8 API)", "Web / Mobile Frontend", "Bảng SQL chính"], [
        ["1", "Showroom 8 Xe & Lọc/Sort Auto-Priority", "VehiclesController.cs", "ShowroomPage.tsx, mobile/App.tsx", "VehicleModels, Brands"],
        ["2", "Cấu hình Bespoke, Tỉnh/Thành & Báo giá A4", "VehiclesController.cs", "ShowroomPage.tsx (Quotation A4)", "VehicleTrimsAndColors, Inventory"],
        ["3", "So sánh 3 Xe & Lịch Trả góp Ngân hàng", "VehiclesController.cs", "CompareAndFinanceSection.tsx", "VehicleModels, SystemSettings"],
        ["4", "Phân tích TCO 5 Năm (EV vs Xe Xăng)", "VehiclesController.cs", "ShowroomPage.tsx (Recharts)", "VehicleModels, SystemSettings"],
        ["5", "Trợ lý AI Concierge (RAG + Gemini)", "AiAdvisorService.cs", "AiCopilotWidget.tsx, mobile/App.tsx", "AiConversations, SystemSettings"],
        ["6", "Đặt lịch Lái thử Riêng (Guest/VIP QR)", "SalesController.cs", "ShowroomPage.tsx (#concierge)", "TestDriveBookings, SalesLeads"],
        ["7", "Đặt cọc Khóa VIN & In Hợp đồng A4", "SalesController.cs", "ShowroomPage.tsx, EnterpriseErp", "VehicleOrders, VehicleInventory"],
        ["8", "Thu cũ Đổi mới Trade-In & Phê duyệt", "SalesController.cs", "CustomerGarageModal, EnterpriseErp", "TradeInRequests, Customers"],
        ["9", "Cơ chế Auto-Ưu tiên SLA & Auto-Dispatch", "AutonomousOpsService.cs", "EnterpriseErpPortal.tsx (auto_ops)", "AutomationRules, PriorityWorkQueue"],
        ["10", "AI Quản trị Điều hành & Thực thi 1 Chạm", "AiAdvisorService, AutoOps", "EnterpriseErpPortal.tsx (auto_ops)", "AiManagementInsights"],
        ["11", "Xưởng 5S, Pin SoH %, Phụ tùng & Sạc 350kW", "ServiceCenterController.cs", "EnterpriseErp, mobile/App.tsx", "ServiceAppointments, Parts, Chargers"],
        ["12", "BI Command, Xuất CSV & Lương Hoa hồng", "EnterpriseController.cs", "EnterpriseErpPortal.tsx (bi, hr)", "Views vw_Sales, vw_Payroll"],
        ["13", "Quản lý Tài khoản Nhân sự, RBAC 18×6 & Audit", "AuthController, Enterprise", "EnterpriseErp (staff, admin)", "Employees, RolePermissions, AuditLogs"],
        ["14", "Đồng bộ Realtime SignalR & Tunnel HTTPS", "AutoVerseHub.cs, Program.cs", "api.ts, start-public-tunnel.ps1", "Broadcast DataSynced toàn hệ thống"],
    ], "Bảng 2.41: Bảng Đối chiếu Chức năng Hệ thống ↔ File Mã nguồn (Tóm lược 23 chức năng Code Map)", "tbl_codemap", [0.35, 1.75, 1.35, 1.45, 1.4])

    add_table(doc, ["Mã", "Kịch bản kiểm thử thực tế", "Kết quả quan sát", "Đánh giá"], [
        ["T01", "Khởi tạo & nạp dữ liệu 28 bảng AutoVerseDB (SQL Server)", "28 bảng 3NF, 8 xe, 16 VIN, 6 Queue, 4 AI Insights, 0 lỗi", "ĐẠT"],
        ["T02", "Biên dịch Backend C# .NET 8 (dotnet build)", "0 Warnings, 0 Errors; Swagger & SignalR hoạt động ổn định", "ĐẠT"],
        ["T03", "Biên dịch Production Web Atelier & Mobile PWA (tsc + vite)", "0 lỗi TypeScript, build sạch < 2 giây", "ĐẠT"],
        ["T04", "Hiển thị Showroom v3.0 qua Cloudflare Online HTTPS", "HTTP 200, 12/12 ảnh tải đủ, 0 nút Demo, 0 lỗi console", "ĐẠT"],
        ["T05", "Cấu hình xe theo tỉnh/thành (Hà Nội) & In Báo giá A4", "Tính đúng 0% trước bạ EV + 20tr biển số, mở mẫu A4 sạch", "ĐẠT"],
        ["T06", "Đặt lịch Concierge khách vãng lai (không đăng nhập trước)", "Cấp QR Pass, tự chấm điểm P1/P2 & gán cố vấn theo tải", "ĐẠT"],
        ["T07", "Chạy nút Auto-Ưu tiên & Cân bằng Tải Toàn hệ thống", "POST /api/enterprise/auto-ops/run HTTP 200, ghi Audit Log", "ĐẠT"],
        ["T08", "Thực thi 1 chạm Chỉ thị AI Quản trị (AUTO_RESTOCK_PARTS)", "Tự động cộng +15 vật tư thiếu & đóng cảnh báo hàng đợi", "ĐẠT"],
        ["T09", "Quản lý Tài khoản Nhân sự & Ma trận RBAC 18×6 (Xem/Sửa)", "48 quyền XEM+SỬA & 20 quyền CHỈ XEM lưu chuẩn SQL Server", "ĐẠT"],
        ["T10", "Kiểm thử cưỡng chế Read-Only khi đăng nhập Sales vào Kho VIN", "Hiển thị Read-Only, ẩn Giá vốn ('Ẩn theo Role'), khóa sửa", "ĐẠT"],
        ["T11", "Đồng bộ Realtime SignalR giữa Web (:5173) và Mobile (:5174)", "Đặt cọc / lái thử trên App cập nhật tức thời sang Web & ERP", "ĐẠT"],
        ["T12", "Kiểm định cấu trúc XML 4 file Draw.io & Word DOCX", "4/4 Draw.io hợp lệ; 22 hình HD & 15 nguồn 2 chiều khớp 100%", "ĐẠT"],
    ], "Bảng 2.42: Kết quả Kiểm thử Tích hợp, Bảo mật RBAC 2 Cấp & Online HTTPS (12 Kịch bản)", "tbl_qa", [0.45, 2.55, 2.6, 0.7])

    if part == "b":
        return

    # ================= KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN =================
    doc.add_page_break()
    add_h1(doc, "KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "sec_kl")
    add_para(doc, "Đề tài đã hoàn thành trọn vẹn từ khâu khảo sát nghiệp vụ, phân tích thiết kế chuẩn hóa theo cả hai phương pháp Hướng cấu trúc (BFD, DFD Ngữ cảnh/0/1, ERD 28 bảng) và Hướng đối tượng (UML Use Case, Activity, Sequence, Class), chuẩn hóa cơ sở dữ liệu 28 bảng đạt 3NF trên SQL Server, đến việc hiện thực hóa hoàn chỉnh hệ sinh thái phần mềm chạy thực tế gồm Web Showroom hạng sang (AutoVerse Atelier), Cổng Điều hành DMS/ERP 10 phân hệ tích hợp Cơ chế Auto-Ưu tiên SLA & AI Quản trị thực thi 1 chạm, Ma trận phân quyền RBAC 2 cấp (18×6) kèm Audit Logs, Ứng dụng di động PWA đồng bộ thời gian thực qua SignalR, và xuất bản trực tuyến qua Cloudflare Tunnel HTTPS [15]. Toàn bộ 12/12 kịch bản kiểm thử tích hợp và bảo mật đều đạt với 0 lỗi console và 0 lỗi HTTP.", "1. Kết quả đạt được: ", citations=[15])
    add_para(doc, "Do giới hạn thời gian môn học, giao dịch đặt cọc trực tuyến hiện mới dừng ở mức mô phỏng xác nhận tài chính nội bộ chưa kết nối trực tiếp cổng thanh toán ngân hàng thật; việc xuất bản Internet sử dụng đường hầm Cloudflare Quick Tunnel tạo tên miền tạm thời mỗi phiên chạy, cần chuyển sang tên miền cố định (Named Tunnel hoặc Cloud VPS) khi đưa vào sản xuất thương mại 24/7.", "2. Hạn chế của đề tài: ")
    add_para(doc, "Trong giai đoạn mở rộng tiếp theo, hệ thống có thể phát triển thêm: (i) Tích hợp cổng thanh toán VNPay / VietQR động xác nhận tiền cọc tự động qua Webhook; (ii) Kết nối giao thức OCPP 2.0.1 điều khiển phần cứng trụ sạc nhanh DC thực tế và đọc trực tiếp dữ liệu pin SoH từ cổng OBD-II/Telematics của xe điện; (iii) Nâng cấp mô hình AI dự báo nhu cầu tồn kho theo mùa vụ và mở rộng ứng dụng di động sang React Native/Flutter hỗ trợ chìa khóa kỹ thuật số Bluetooth (Digital Key).", "3. Hướng phát triển: ")

    # ================= TÀI LIỆU THAM KHẢO (15 NGUỒN CÓ LIÊN KẾT 2 CHIỀU!) =================
    doc.add_page_break()
    add_h1(doc, "TÀI LIỆU THAM KHẢO", "sec_refs")
    add_para(doc, "(Mỗi tài liệu tham khảo bên dưới đều được gắn liên kết hai chiều: bấm vào liên kết màu xanh lá '↩ Về nội dung trích dẫn' để nhảy ngược lại đúng chương/mục trong báo cáo, hoặc bấm vào đường dẫn HTTPS để mở trực tiếp tài liệu gốc trên Internet.)", first_line_indent=False)

    for rid, citation, url, back_bm, back_label in REFERENCES:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.line_spacing = 1.35
        add_bookmark(p, f"ref_{rid:02d}")
        r_num = p.add_run(f"[{rid}] ")
        r_num.bold = True; r_num.font.name = "Times New Roman"; r_num.font.size = Pt(12)
        r_num.font.color.rgb = RGBColor(0x0F, 0x17, 0x2A)
        r_txt = p.add_run(f"{citation} ")
        r_txt.font.name = "Times New Roman"; r_txt.font.size = Pt(12)
        add_external_link(p, url, url, size=11)
        p.add_run("   ")
        add_internal_link(p, f"↩ Về nội dung ({back_label})", back_bm, italic=True, color="047857", size=10.5, underline=False)
