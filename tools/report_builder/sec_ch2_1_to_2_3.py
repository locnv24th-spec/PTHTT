"""
Chapter 2 — Sections 2.1, 2.2, 2.3 (9.5/10 Clean Pastel Academic Style):
- 2.1 Mo ta bai toan (Bang 2.1..2.9 + 4 Boxed Form Mockups in 2.1.4)
- 2.2 Huong cau truc (Hinh 2.1..2.9 + Bang 2.10..2.13: BFD, DFD Context/L0/5xL1, Conceptual ERD 28 entities)
- 2.3 Huong doi tuong (Hinh 2.10..2.47 + Bang 2.14..2.30: 1 UC Overview + 12 UC Detail + 12 Vertical UC Spec Cards + 12 Swimlane Activities + 12 BCE Sequences + Full Class Diagram!)
100% consistent with AutoVerseDB (28 tables, 293 SQL cols, 36 FKs) & 12 canonical Use Cases (UC01..UC12)!
"""
from docx_helpers import (
    add_h1, add_h2, add_h3, add_h4, add_para, add_table, add_figure,
    add_form_mockup_box, add_uc_spec_card, set_chapter
)

# 12 Complete Canonical Use Case Specifications for Vertical 2-Column Spec Cards (Bang 2.16 -> Bang 2.27)
UC_SPECS = [
    ("UC01", "Đăng nhập và Xác thực đa vai trò",
     "Khách hàng (Thành viên VIP), 6 Vai trò Nhân sự & Ban Giám đốc",
     "Cho phép người dùng đăng nhập đúng phân khu (Khách hàng hoặc Cổng Quản trị Showroom) và nạp đúng ma trận quyền RBAC 18×6.",
     "Tài khoản đã tồn tại trong bảng Customers hoặc Employees và đang ở trạng thái hoạt động (IsActive = 1).",
     "1. Người dùng mở màn hình Đăng nhập và chọn cổng phù hợp.\n2. Nhập Email và Mật khẩu rồi bấm Đăng nhập.\n3. Hệ thống băm mật khẩu SHA-256, đối chiếu dữ liệu trong Customers/Employees.\n4. Hệ thống nạp danh sách quyền (CanView, CanEdit) từ RolePermissions và mở trang chính.",
     "A1. Sai Email hoặc mật khẩu: Hệ thống hiển thị thông báo lỗi và yêu cầu nhập lại.\nA2. Tài khoản bị khóa (IsActive = 0): Hệ thống từ chối truy cập và hướng dẫn liên hệ Admin.\nA3. Khách mới bấm Đăng ký: Chuyển sang luồng tạo tài khoản thành viên hạng Silver.",
     "Phiên làm việc hợp lệ được khởi tạo; thao tác đăng nhập nội bộ được ghi nhận tại SystemAuditLogs."),

    ("UC02", "Quản lý Danh mục 8 Dòng xe và Khuyến mãi",
     "Ban Giám đốc (CEO / Giám đốc), Marketing & Khuyến mãi",
     "Cho phép thêm mới, chỉnh sửa thông số kỹ thuật 8 dòng xe (EV/Hybrid/Xăng), tùy chọn Bespoke và mã ưu đãi theo loại động cơ.",
     "Người dùng đã đăng nhập với tài khoản có quyền CanEdit trên phân hệ Quản lý Danh mục / Khuyến mãi.",
     "1. Người dùng mở phân hệ Danh mục Xe hoặc Chiến dịch Khuyến mãi.\n2. Nhập hoặc chỉnh sửa thông số xe (ModelCode, FuelType, BasePrice, BatteryKwh, RangeKm) hoặc mã voucher.\n3. Hệ thống kiểm tra duy nhất ModelCode/Code, kiểm tra BasePrice > 0 và ngày hiệu lực.\n4. Lưu dữ liệu vào VehicleModels, VehicleTrimsAndColors hoặc Promotions và ghi nhật ký.",
     "A1. Trùng mã dòng xe hoặc mã khuyến mãi: Hệ thống cảnh báo và yêu cầu đặt mã khác.\nA2. Giá bán nhỏ hơn hoặc bằng 0 hoặc ngày kết thúc nhỏ hơn ngày bắt đầu: Chặn lưu và báo lỗi.",
     "Danh mục xe và chương trình khuyến mãi mới được đồng bộ hiển thị ngay trên giao diện khách hàng."),

    ("UC03", "Tra cứu Xe, Cấu hình Lăn bánh và Tính TCO 5 năm",
     "Khách hàng (Vãng lai / Thành viên VIP)",
     "Hỗ trợ khách hàng tìm kiếm, lọc 8 dòng xe theo động cơ/giá, cấu hình màu sơn – nội thất, tính giá lăn bánh theo tỉnh và so sánh TCO 5 năm.",
     "Hệ thống đã có sẵn dữ liệu danh mục trong VehicleModels, VehicleTrimsAndColors, VehicleInventory và SystemSettings.",
     "1. Khách hàng lọc mẫu xe theo nhiên liệu (EV/Hybrid/Xăng) hoặc sắp xếp theo Auto-Priority.\n2. Chọn mẫu xe, màu sơn, gói tùy chọn Bespoke và tỉnh/thành đăng ký biển số.\n3. Hệ thống tự động áp lệ phí trước bạ 0% cho EV và 10%–12% cho xe xăng/Hybrid, gợi ý VIN sẵn kho theo FIFO.\n4. Hiển thị tổng giá lăn bánh, so sánh TCO 5 năm (theo km/năm), lịch trả góp và xuất Phiếu Báo giá A4.",
     "A1. Chưa có số khung VIN sẵn tại chi nhánh: Hệ thống vẫn tính báo giá dự kiến và gợi ý đặt hàng.\nA2. Khách bấm Hỏi AI Tư vấn: Khung AI RAG truy xuất dữ liệu sống và gợi ý mẫu xe phù hợp.",
     "Khách hàng nhận đầy đủ thông số kỹ thuật, bảng TCO 5 năm và Phiếu Báo giá Lăn bánh khổ A4."),

    ("UC04", "Quản lý Kho Số khung VIN (FIFO, Pin SoH %, Ẩn giá vốn)",
     "Ban Giám đốc / Admin (Toàn quyền), Chuyên viên Sales (Chỉ xem)",
     "Quản lý từng chiếc xe vật lý theo số khung VIN duy nhất, sắp xếp ưu tiên xuất FIFO, theo dõi chỉ số Pin SoH % và bảo mật giá vốn.",
     "Nhân sự đã đăng nhập và được cấp quyền CanView (đối với Sales) hoặc CanEdit (đối với Ban Giám đốc/Admin).",
     "1. Nhân sự mở phân hệ Kho Số khung VIN.\n2. Nếu có quyền CanEdit: nhập số VIN mới, mẫu xe, chi nhánh, giá vốn, giá bán, ngày nhập và Pin SoH %.\n3. Hệ thống kiểm tra duy nhất VinNumber (UQ) và lưu vào bảng VehicleInventory.\n4. Khi hiển thị danh sách: sắp xếp theo ArrivedDate (FIFO) và tự động ẩn hoàn toàn cột CostPrice đối với vai trò Sales.",
     "A1. Trùng số khung VIN: Hệ thống từ chối lưu và thông báo số VIN đã tồn tại.\nA2. Vai trò Sales cố gửi thao tác sửa/xóa: Hệ thống chặn theo cơ chế RBAC 2 cấp.",
     "Kho xe vật lý luôn chính xác theo từng số VIN, bảo vệ tuyệt đối bí mật giá vốn kinh doanh."),

    ("UC05", "Quản lý Hồ sơ Khách hàng VIP và Phễu CRM Auto-Priority",
     "Chuyên viên Sales, Marketing & Khuyến mãi",
     "Quản lý thông tin khách hàng thành viên, tiếp nhận khách tiềm năng (SalesLeads) và tự động chấm điểm ưu tiên SLA 0–100.",
     "Nhân sự đã đăng nhập có quyền truy cập phân hệ CRM & Khách hàng.",
     "1. Nhân sự tạo mới hoặc chọn một hồ sơ Lead trong phễu CRM.\n2. Cập nhật thông tin liên hệ, mẫu xe quan tâm, ngân sách và giai đoạn (New → Won/Lost).\n3. Bộ máy Auto-Priority đọc 6 luật trong AutomationRules để tính PriorityScore (0–100đ), gán tầng P1–P4 và SlaDueAt.\n4. Tự động đẩy vào PriorityWorkQueue và phân bổ cho Sales đang ít tác vụ nhất.",
     "A1. Thiếu họ tên hoặc số điện thoại không hợp lệ: Báo lỗi kiểm tra đầu vào.\nA2. Khách chưa có tài khoản thành viên: Lưu CustomerId = NULL để vẫn chăm sóc đầy đủ.",
     "Hồ sơ Lead được xếp hạng minh bạch kèm lời giải thích trọng số (AutoPriorityReason) và mốc hạn SLA."),

    ("UC06", "Đặt lịch Lái thử QR Pass và Quét Check-in Showroom",
     "Khách hàng (Vãng lai / VIP), Chuyên viên Sales",
     "Cho phép khách hàng đặt lịch lái thử riêng tư tại 1 trong 3 Showroom 5S, nhận Thẻ QR Pass duy nhất và để Sales quét Check-in.",
     "Khách hàng có tài khoản (hoặc đăng ký nhanh) và Showroom có xe thuộc trạng thái TestDriveFleet.",
     "1. Khách chọn mẫu xe, chi nhánh Showroom 5S, ngày giờ mong muốn và xác nhận đăng ký.\n2. Hệ thống kiểm tra số điện thoại hợp lệ và khung giờ lớn hơn thời điểm hiện tại.\n3. Sinh QrCodeToken duy nhất, tạo bản ghi TestDriveBookings, đẩy tác vụ SLA tầng P2 (30 phút) và phân bổ Sales.\n4. Khi khách đến Showroom, Sales quét mã QR chuyển trạng thái CheckedIn → Completed và ghi nhận đánh giá 1–5 sao.",
     "A1. Khung giờ chọn ở quá khứ hoặc trùng lịch xe đang bận: Yêu cầu chọn khung giờ khác.\nA2. Khách hủy lịch trước giờ hẹn: Cập nhật Status = Cancelled và giải phóng lịch xe.",
     "Lịch lái thử được xác nhận bằng mã QR duy nhất, tự động liên kết CRM và tính điểm hài lòng."),

    ("UC07", "Thẩm định và Phê duyệt Thu cũ Đổi mới (Trade-In)",
     "Khách hàng VIP, Chuyên viên Sales / Giám đốc Showroom",
     "Tiếp nhận thông tin xe cũ khách muốn bán lại, ước tính giá trị thu cũ và phê duyệt làm khoản khấu trừ khi mua xe mới.",
     "Khách hàng đã đăng nhập tài khoản thành viên; nhân sự thẩm định có quyền CanEdit trên phân hệ Trade-In.",
     "1. Khách gửi hồ sơ xe cũ (hãng, dòng xe, năm sản xuất, số km OdometerKm, tình trạng Excellent/Good/Fair) và mẫu xe mới muốn đổi.\n2. Hệ thống lưu bản ghi TradeInRequests ở trạng thái Pending kèm giá trị ước tính.\n3. Sales/Giám đốc kiểm tra thực tế xe, điều chỉnh EstimatedValue và bấm Phê duyệt (Approved).\n4. Khi khách đặt cọc xe mới, khoản TradeInDeduction được khấu trừ tự động và chuyển trạng thái Applied.",
     "A1. Xe cũ không đạt tiêu chuẩn thu mua: Quản lý chuyển trạng thái Rejected kèm ghi chú lý do.\nA2. Thông số năm sản xuất hoặc số km âm: Chặn gửi biểu mẫu và báo lỗi.",
     "Hồ sơ thu cũ đổi mới được thẩm định minh bạch và liên thông trực tiếp vào Hợp đồng mua xe mới."),

    ("UC08", "Đặt cọc Khóa số khung VIN (RowVersion) và Hợp đồng A4",
     "Khách hàng VIP, Chuyên viên Sales",
     "Cho phép khách hàng đặt cọc 5% khóa cứng đúng 1 số khung VIN cụ thể, áp dụng ưu đãi/Trade-In, chống tranh chấp đồng thời và in Hợp đồng A4.",
     "Khách đã đăng nhập; số khung VIN đang ở trạng thái InStock hoặc ShowroomDisplay.",
     "1. Khách chốt cấu hình Bespoke, chọn số VIN FIFO, nhập mã khuyến mãi/hồ sơ Trade-In đã duyệt và hình thức trả thẳng hoặc trả góp.\n2. Hệ thống tính lệ phí trước bạ (0% EV; 10%–12% ICE/Hybrid), tổng lăn bánh và tiền đặt cọc 5%.\n3. Mở giao dịch ACID kiểm tra khóa lạc quan RowVersion, chuyển VehicleInventory.Status sang Reserved và lưu VehicleOrders.\n4. Tự động tính hoa hồng Sales, cộng +2.500 điểm VIP (sp_UpgradeCustomerVipTier), tạo SLA P1 (15 phút) và xuất Hợp đồng A4.",
     "A1. Hai khách cùng đặt cọc 1 số VIN tại một thời điểm: RowVersion phát hiện xung đột, hủy giao dịch sau và gợi ý số VIN kế tiếp.\nA2. Mã khuyến mãi hết hạn hoặc sai loại động cơ: Không áp chiết khấu và thông báo rõ.",
     "Số khung VIN được khóa duy nhất cho hợp đồng OrderCode; toàn bộ số liệu tài chính chốt cứng."),

    ("UC09", "Điều phối Auto-Ưu tiên SLA và Phê duyệt 4 Chỉ thị AI",
     "Ban Giám đốc (CEO / Giám đốc Showroom)",
     "Quét toàn hệ thống theo 6 luật SLA, cân bằng tải nhân sự và cho phép lãnh đạo phê duyệt thực thi 4 Chỉ thị AI Quản trị (AI-OPS-01..04).",
     "Lãnh đạo đăng nhập bằng vai trò có quyền CanEdit trên phân hệ Auto-Ưu tiên & AI Quản trị.",
     "1. Lãnh đạo mở màn hình Điều phối Auto-Ưu tiên & AI Quản trị.\n2. Bấm Quét Auto-Priority: hệ thống chấm lại điểm 0–100 cho toàn bộ Lead/Order/Lái thử/5S và tự động cân bằng tải.\n3. Lãnh đạo xem phân tích số liệu sống của 4 Chỉ thị AI (AI-OPS-01..04) kèm ước tính tác động VNĐ và bấm Phê duyệt.\n4. Hệ thống thực thi lệnh tương ứng, đổi trạng thái sang Executed và ghi vết bắt buộc vào SystemAuditLogs.",
     "A1. Tài khoản chỉ có quyền Xem (CanView = 1, CanEdit = 0): Nút Phê duyệt bị khóa và từ chối thực thi.\nA2. Lãnh đạo bấm Bỏ qua chỉ thị: Đổi trạng thái sang Dismissed và lưu lịch sử.",
     "Tác vụ khẩn cấp P1 được xử lý đúng hạn 15 phút; mọi quyết định phê duyệt AI đều có vết kiểm toán."),

    ("UC10", "Tiếp nhận Xưởng 5S, Đo Pin SoH %, Phụ tùng và Trạm sạc 350kW",
     "Khách hàng (Chủ xe), Kỹ sư Xưởng 5S",
     "Quản lý vòng đời lệnh bảo dưỡng 5S, đo chỉ số sức khỏe pin EV (SoH %), xuất kho phụ tùng có lưu vết giá và điều phối trụ sạc nhanh 350kW.",
     "Chủ xe đăng ký lịch bảo dưỡng hoặc kỹ sư 5S đã đăng nhập có quyền CanEdit trên phân hệ Xưởng 5S.",
     "1. Chủ xe đặt lịch hoặc Kỹ sư tạo lệnh ServiceAppointments (biển số/VIN, loại động cơ, gói dịch vụ).\n2. Kỹ sư đo và ghi nhận BatteryHealthSoH (%) đối với xe EV/Hybrid.\n3. Chọn phụ tùng xuất kho: hệ thống kiểm tra StockQuantity >= Quantity, lưu UnitPriceSnapshot vào ServiceOrderParts và trừ tồn.\n4. Tự động tính TotalCost = LaborCost + PartsCost, đồng thời cập nhật trạng thái trụ sạc CCS2 (Available/Charging/Maintenance).",
     "A1. Số lượng xuất vượt tồn kho: Hệ thống chặn xuất và báo số tồn thực tế.\nA2. Tồn kho sau xuất nhỏ hơn LowStockThreshold: Tự động kích hoạt cảnh báo nhập hàng AI-OPS-02.",
     "Lệnh bảo dưỡng 5S hoàn tất minh bạch chi phí, lịch sử Pin SoH % và cân bằng chính xác kho phụ tùng."),

    ("UC11", "Chấm công, Tính Lương Hoa hồng và Báo cáo Executive BI",
     "Tài chính – Nhân sự (HR), Ban Giám đốc",
     "Ghi nhận chấm công hàng ngày, tự động tổng hợp bảng lương kèm hoa hồng bán xe và hiển thị bảng thống kê Executive BI đa chi nhánh.",
     "Nhân sự đăng nhập có quyền truy cập phân hệ Chấm công / Lương hoặc Executive BI.",
     "1. Nhân sự thực hiện chấm công vào/ra ca; hệ thống kiểm tra duy nhất UQ(EmployeeId, WorkDate) và tính WorkedHours.\n2. Tài chính – HR chọn kỳ lương: truy vấn khung nhìn vw_EmployeePayrollCommission tự động cộng lương cơ bản và hoa hồng.\n3. Ban Giám đốc mở Executive BI: truy vấn vw_SalesByFuelType xem doanh thu, lợi nhuận gộp theo nhóm EV/Hybrid/Xăng.\n4. Xuất tệp CSV hoặc in báo cáo tổng hợp khổ A4.",
     "A1. Đã chấm công trong ngày: Ngăn tạo bản ghi trùng nhờ ràng buộc duy nhất.\nA2. Kỳ báo cáo chưa phát sinh hợp đồng: Hiển thị giá trị 0 và thông báo không có dữ liệu.",
     "Bảng lương hoa hồng chính xác không sai sót thủ công; lãnh đạo nắm rõ cơ cấu doanh thu xe điện và xăng."),

    ("UC12", "Quản lý Tài khoản Nhân sự, Ma trận RBAC 18×6 và Audit Logs",
     "CEO / Super Admin",
     "Cấp mới, điều chỉnh chức danh, khóa/mở tài khoản nhân sự, bật/tắt quyền Xem và Sửa trên Ma trận RBAC 18×6 và tra cứu Nhật ký Kiểm toán.",
     "Người dùng đăng nhập bằng tài khoản Super Admin (IsExecutive = 1, Role = ADMIN).",
     "1. Quản trị viên mở phân hệ Tài khoản Nhân sự hoặc Ma trận Phân quyền RBAC 18×6.\n2. Tạo tài khoản mới (kiểm tra trùng EmployeeCode và Email công vụ) hoặc thay đổi quyền CanView / CanEdit trên từng phân hệ.\n3. Hệ thống kiểm tra nguyên tắc an toàn: không cho phép khóa tài khoản Super Admin cuối cùng đang hoạt động.\n4. Lưu thay đổi vào Employees / RolePermissions và ghi vết bất biến vào SystemAuditLogs.",
     "A1. Trùng mã nhân viên hoặc Email công vụ: Từ chối lưu và thông báo trường bị trùng.\nA2. Cố khóa tài khoản Super Admin cuối cùng: Hệ thống chặn thao tác nhằm duy trì khả năng quản trị.",
     "Quyền truy cập của 6 vai trò có hiệu lực tức thời và toàn bộ lịch sử thay đổi được lưu kiểm toán đầy đủ."),
]


def build_ch2_1(doc, part: str = "full"):
    set_chapter(2)
    add_h1(doc, "CHƯƠNG 2. NỘI DUNG THỰC HIỆN", "ch2", page_break_before=True)
    add_h2(doc, "2.1. Mô tả bài toán", "sec_2_1")

    add_h3(doc, "2.1.1. Giới thiệu bài toán quản lý Showroom ô tô điện và xăng", "sec_2_1_1")
    add_para(doc, "Sự bứt phá của thị trường ô tô Việt Nam trong năm 2025 với quy mô kỷ lục hơn 604.000 xe (trong đó nhóm xe điện hóa EV và Hybrid đã chiếm khoảng 30% doanh số toàn ngành theo thống kê trên Báo VnExpress [12, 13]), kết hợp cùng chính sách miễn 100% lệ phí trước bạ đối với ô tô điện chạy pin kéo dài đến ngày 28/02/2027 theo Nghị định số 51/2025/NĐ-CP [1], đặt ra yêu cầu cấp bách về một hệ thống quản lý Showroom đa năng có thể vận hành song hành cả xe điện (EV), xe xăng lai điện (Hybrid PHEV) lẫn xe động cơ đốt trong (ICE).", citations=[1, 12, 13])
    add_para(doc, "Hệ thống Quản lý Showroom Ô tô Điện và Xăng được thiết kế cho mô hình doanh nghiệp quy mô 3 chi nhánh 5S (TP. Hồ Chí Minh Quận 1, Hà Nội Hoàn Kiếm và TP. Thủ Đức), phân phối 8 dòng xe tiêu biểu thuộc 4 thương hiệu đối tác, tích hợp trọn vẹn từ khâu trưng bày – cấu hình giá lăn bánh – phân tích tổng chi phí sở hữu 5 năm (TCO) – đặt cọc khóa số khung VIN – lái thử QR Pass – thu cũ đổi mới (Trade-In) đến điều hành xưởng dịch vụ 5S, giám sát trạm sạc EV 350kW, điều phối ưu tiên tự động SLA, hỗ trợ ra quyết định bằng AI và kiểm soát phân quyền RBAC 2 cấp.")

    add_h3(doc, "2.1.2. Khảo sát hiện trạng hệ thống và cơ cấu tổ chức", "sec_2_1_2")
    add_para(doc, "Qua khảo sát mô hình tổ chức thực tế của các đại lý ô tô 5S tại Việt Nam, bộ máy vận hành của Showroom được phân thành 5 phòng ban chức năng và 6 chức danh chuyên môn rõ rệt như tổng hợp tại Bảng 2.1.")
    add_table(doc, ["STT", "Phòng ban", "Chức danh / Vai trò", "Nhiệm vụ nghiệp vụ trọng tâm", "Chính sách lương & hoa hồng"], [
        ["1", "Ban Giám đốc & Điều hành", "CEO / Super Admin (ADMIN)", "Quản trị toàn hệ thống, cấu hình Ma trận RBAC 18×6, phê duyệt chỉ thị AI và kiểm toán", "Lương quản trị cấp cao (không hưởng % bán lẻ)"],
        ["2", "Ban Giám đốc & Điều hành", "Giám đốc Showroom (DIRECTOR)", "Điều hành chi nhánh 5S, giám sát kho VIN, phê duyệt Trade-In, theo dõi Executive BI và SLA", "Lương cố định + thưởng KPI chi nhánh"],
        ["3", "Phòng Kinh doanh & VIP", "Chuyên viên Sales (SALES)", "Tư vấn khách hàng, quản lý phễu CRM, quét QR Check-in lái thử, lập hợp đồng cọc VIN A4", "Lương cơ bản + 1,5% hoa hồng doanh số"],
        ["4", "Phòng Xưởng Dịch vụ 5S", "Kỹ sư Xưởng 5S (SERVICE_ENG)", "Tiếp nhận lệnh bảo dưỡng, đo sức khỏe pin EV (SoH %), xuất phụ tùng và giám sát trụ sạc 350kW", "Lương cơ bản + phụ cấp tay nghề 5S"],
        ["5", "Phòng Tài chính – Nhân sự", "Tài chính & HR (FINANCE_HR)", "Quản lý chấm công, tính bảng lương hoa hồng, đối chiếu công nợ đặt cọc và xuất báo cáo BI", "Lương cơ bản khối nghiệp vụ hỗ trợ"],
        ["6", "Phòng Marketing & Trải nghiệm", "Marketing & Ưu đãi (MARKETING)", "Thiết kế chiến dịch khuyến mãi theo loại động cơ, chăm sóc thẻ VIP và phân tích hành vi khách", "Lương cơ bản + thưởng hiệu quả chiến dịch"],
    ], "Bảng 2.1: Cơ cấu tổ chức 5 Phòng ban và 6 Chức danh vận hành tại Showroom", "tbl_org", [0.40, 1.35, 1.35, 2.05, 1.15], compact=True)

    add_h3(doc, "2.1.3. Mô tả các quy trình nghiệp vụ cốt lõi", "sec_2_1_3")
    add_para(doc, "Hoạt động thường ngày tại Showroom ô tô điện và xăng xoay quanh năm chuỗi quy trình nghiệp vụ liên kết chặt chẽ:")
    add_para(doc, "Khách hàng tra cứu 8 dòng xe, lọc theo động cơ (EV/Hybrid/Xăng), chọn màu sơn – nội thất – gói công nghệ, chọn tỉnh/thành để hệ thống tự tính lệ phí trước bạ (0% cho EV, 10%–12% cho xe xăng), so sánh TCO 5 năm, ước tính trả góp và nhận Phiếu Báo giá Lăn bánh khổ A4.", "Quy trình 1 — Trưng bày, cấu hình xe và lập báo giá lăn bánh: ", bullet=True)
    add_para(doc, "Khách gửi nhu cầu lái thử hoặc thu cũ đổi mới; bộ máy Auto-Priority chấm điểm 0–100, sinh mã QR Pass duy nhất và tự động phân bổ cho chuyên viên Sales ít tải nhất (Auto-Dispatch); tại Showroom, Sales quét QR Check-in, thẩm định xe cũ và chăm sóc chuyển đổi trên phễu CRM.", "Quy trình 2 — Tiếp nhận CRM, lái thử QR Pass và thu cũ Trade-In: ", bullet=True)
    add_para(doc, "Khách chọn số khung VIN sẵn kho (ưu tiên FIFO và Pin SoH 100%), áp mã ưu đãi/Trade-In và đặt cọc 5%. Hệ thống áp khóa lạc quan RowVersion chuyển VIN sang trạng thái Reserved, tính hoa hồng Sales, cộng +2.500 điểm VIP, đẩy tác vụ SLA P1 (15 phút) và xuất Hợp đồng A4.", "Quy trình 3 — Đặt cọc khóa số khung VIN và lập Hợp đồng A4: ", bullet=True)
    add_para(doc, "Chủ xe đưa xe vào xưởng 5S; kỹ sư đo chỉ số Pin SoH (%), xuất phụ tùng theo giá chốt (UnitPriceSnapshot), trừ tồn kho tự động (cảnh báo nếu dưới ngưỡng tồn tối thiểu) và giám sát trạng thái trụ sạc nhanh CCS2 180–350kW.", "Quy trình 4 — Bảo dưỡng Xưởng 5S, kho phụ tùng và trạm sạc EV: ", bullet=True)
    add_para(doc, "Cuối kỳ hệ thống tự tổng hợp chấm công và hoa hồng bán xe, hiển thị Executive BI theo nhóm nhiên liệu, đồng thời cung cấp 4 Chỉ thị AI Quản trị thực thi 1 chạm dưới sự kiểm soát của Ma trận RBAC 18×6 và Nhật ký Kiểm toán.", "Quy trình 5 — Điều hành Auto-Priority SLA, AI Quản trị, Lương và RBAC: ", bullet=True)

    add_h3(doc, "2.1.4. Các biểu mẫu sử dụng trong hệ thống", "sec_2_1_4")
    add_para(doc, "Toàn bộ giao dịch với khách hàng và kiểm soát nội bộ của Showroom được chuẩn hóa thành sáu biểu mẫu nghiệp vụ chính tuân thủ Luật Giao dịch điện tử 2023 [4] như tổng hợp tại Bảng 2.2, kèm bản mô phỏng trực quan bốn chứng từ trọng tâm ngay dưới đây.", citations=[4])
    add_table(doc, ["Mã BM", "Tên biểu mẫu nghiệp vụ", "Đơn vị lập", "Trường thông tin cốt lõi", "Bảng CSDL lưu trữ"], [
        ["BM01", "Phiếu Báo giá Lăn bánh & TCO 5 năm (A4)", "Hệ thống / Sales", "Mẫu xe, màu/gói Bespoke, tỉnh đăng ký, lệ phí trước bạ, tổng lăn bánh, TCO", "VehicleModels, VehicleTrimsAndColors"],
        ["BM02", "Thẻ QR Pass Lịch hẹn Lái thử Riêng tư", "Hệ thống / Sales", "Mã đặt lịch, họ tên, mẫu xe, chi nhánh 5S, khung giờ, mã QR, tên cố vấn", "TestDriveBookings, Showrooms"],
        ["BM03", "Phiếu Thẩm định Thu cũ Đổi mới (Trade-In)", "Sales / Giám đốc", "Mã hồ sơ, hãng/dòng xe cũ, năm SX, Odo, phân hạng, giá trị khấu trừ", "TradeInRequests, Customers"],
        ["BM04", "Hợp đồng Đặt cọc / Mua bán Xe khổ A4", "Sales / Khách VIP", "Số hợp đồng, thông tin khách, số khung VIN, thuế, cọc 5%, phương thức trả", "VehicleOrders, VehicleInventory"],
        ["BM05", "Phiếu Lệnh Xưởng 5S & Kiểm tra Pin SoH %", "Kỹ sư Xưởng 5S", "Mã lệnh 5S, biển số/VIN, Pin SoH %, danh sách phụ tùng xuất, tổng tiền", "ServiceAppointments, ServiceOrderParts"],
        ["BM06", "Bảng Chấm công, Lương Hoa hồng & BI", "Tài chính – HR", "Mã NV, chức danh, giờ công, lương cơ bản, hoa hồng %, tổng thực lĩnh", "Attendances, Employees, Roles"],
    ], "Bảng 2.2: Danh mục 6 Biểu mẫu nghiệp vụ chuẩn sử dụng trong hệ thống", "tbl_forms", [0.55, 1.65, 0.95, 1.95, 1.20], compact=True)

    # 4 Clean Boxed Form Mockups (matching 9.5/10 sample Section 2.1.4!)
    add_form_mockup_box(doc, "MẪU BM01 — PHIẾU BÁO GIÁ LĂN BÁNH XE Ô TÔ (KHỔ A4)", [
        ("Mã báo giá / Ngày lập:", "BG-2026-0188  |  Ngày: ..../..../2026  |  Chi nhánh: Showroom Flagship Quận 1"),
        ("Khách hàng / Khu vực:", "Nguyễn Minh Khang (Hạng Platinum)  |  Đăng ký biển số: TP. Hồ Chí Minh (Khu vực I)"),
        ("Mẫu xe & Cấu hình:", "Aether EV-900 Flagship SUV (Thuần điện EV) — Màu Bạc Titan, Nội thất Da Nappa Kem"),
        ("Chi tiết dự toán:", "Giá niêm yết: 1.890.000.000 đ  +  Tùy chọn Bespoke: 65.000.000 đ  –  Ưu đãi EVGREEN50: 50.000.000 đ"),
        ("Thuế & Phí lăn bánh:", "Lệ phí trước bạ (0% EV – NĐ 51/2025): 0 đ  |  Biển số (TT 60/2023): 20.000.000 đ  |  Phí ĐB/BH: 3.160.000 đ"),
        ("TỔNG GIÁ LĂN BÁNH:", "1.928.160.000 VNĐ   (Tiền đặt cọc giữ số khung VIN 5%: 96.408.000 VNĐ — Tiết kiệm TCO 5 năm: ~245 triệu đ)"),
    ])
    add_form_mockup_box(doc, "MẪU BM04 — HỢP ĐỒNG ĐẶT CỌC KHÓA SỐ KHUNG VIN (KHỔ A4)", [
        ("Số hợp đồng / Trạng thái:", "ORD-2026-0092  |  Trạng thái: Deposited (Đã khóa VIN bằng RowVersion)"),
        ("Bên Bán / Bên Mua:", "Showroom AutoVerse Việt Nam  —  Ông/Bà: Trần Gia Bảo (SĐT: 0909xxxxxx, TP.HCM)"),
        ("Xe giao dịch (Số VIN):", "Valkyr PHEV-700 Executive  |  VIN: AV26VK700HCM0004  |  Pin SoH: 100%  |  Odo: 0 km"),
        ("Khấu trừ & Thanh toán:", "Thu cũ Trade-In: 420.000.000 đ  |  Hình thức: Trả góp 60 tháng (Lãi suất 7,9%/năm)"),
        ("Cam kết bàn giao:", "Cọc 5% đã xác nhận; chuyên viên Sales phụ trách liên hệ hoàn tất thủ tục trong 15 phút (SLA P1)."),
    ])
    add_form_mockup_box(doc, "MẪU BM02 — THẺ QR PASS LỊCH HẸN LÁI THỬ RIÊNG TƯ", [
        ("Mã lịch hẹn / Mã QR:", "TD-2026-0415  |  QR Token: QR-AV-8F4C92B1  (Quét tại Quầy lễ tân Showroom 5S)"),
        ("Khách hàng & Mẫu xe:", "Lê Thảo Nguyên  |  Mẫu xe trải nghiệm: Aurelia GT-EV Sedan (610 HP – 680 km)"),
        ("Thời gian & Chi nhánh:", "09:30 Thứ Bảy, ngày ..../..../2026  |  Showroom 5S Hoàn Kiếm, Hà Nội"),
        ("Cố vấn tiếp đón (SLA):", "Phạm Hoàng Nam (Auto-Dispatch — Mức ưu tiên P2: xác nhận trước 30 phút)."),
    ])
    add_form_mockup_box(doc, "MẪU BM05 — PHIẾU LỆNH XƯỞNG DỊCH VỤ 5S & CHẨN ĐOÁN PIN EV", [
        ("Mã lệnh 5S / Trạng thái:", "SV-2026-0211  |  Trạng thái: QualityCheck  |  Kỹ sư phụ trách: Đặng Quốc Hùng"),
        ("Phương tiện & Pin SoH:", "Aether EV-900 (Biển số: 51K-889.26)  |  Chỉ số sức khỏe pin đo thực tế: BatteryHealthSoH = 98,4%"),
        ("Vật tư xuất kho (N–N):", "Lọc gió cabin HEPA (SL: 1 × 1.450.000 đ)  +  Dung dịch làm mát pin EV (SL: 2 × 950.000 đ)"),
        ("Tổng quyết toán 5S:", "Tiền công: 1.200.000 đ  +  Phụ tùng: 3.350.000 đ  =  TỔNG CỘNG: 4.550.000 VNĐ."),
    ])

    if part == "a":
        return

    add_h3(doc, "2.1.5. Đánh giá hiện trạng và đề xuất giải pháp", "sec_2_1_5")
    add_para(doc, "Đối chiếu thực tế vận hành đại lý ô tô bằng phương pháp thủ công (Excel, tin nhắn rời rạc) với yêu cầu kinh doanh song hành xe điện và xe xăng cho thấy sáu bất cập lớn cần giải quyết triệt để như trình bày tại Bảng 2.3.")
    add_table(doc, ["Vấn đề tồn tại hiện nay", "Hậu quả nghiệp vụ phát sinh", "Giải pháp hệ thống đề xuất"], [
        ["Quản lý kho số khung VIN bằng tệp Excel thủ công giữa 3 chi nhánh", "Dễ xảy ra tình trạng 2 nhân viên nhận cọc trùng 1 số VIN hoặc để lộ giá vốn nhập kho", "Quản lý tập trung VehicleInventory, khóa lạc quan RowVersion chống đặt trùng và ẩn cột CostPrice theo RBAC"],
        ["Tính giá lăn bánh và TCO xe điện vs xe xăng hoàn toàn bằng bảng tính rời", "Nhầm lẫn giữa thuế 0% xe điện và 10%–12% xe xăng; khách hàng thiếu cơ sở so sánh dài hạn", "Tự động áp biểu thuế chuẩn pháp lý, cấu hình Bespoke theo tỉnh và so sánh TCO 5 năm tức thời"],
        ["Tiếp nhận khách tiềm năng và lịch lái thử thủ công, không có cam kết SLA", "Khách VIP hoặc khách vừa đặt cọc bị bỏ quên, chậm phản hồi làm giảm tỷ lệ chốt hợp đồng", "Xây dựng Bộ máy Auto-Priority chấm điểm 0–100đ, gắn hạn SLA (P1: 15 phút) và tự động Auto-Dispatch"],
        ["Thiếu công cụ tổng hợp số liệu và cảnh báo tồn kho, chỉ số Pin SoH %", "Phụ tùng pin EV hết hàng đột xuất gây ùn ứ xưởng 5S; lãnh đạo ra quyết định chậm", "Thiết kế 4 Chỉ thị AI Quản trị thực thi 1 chạm, cảnh báo tồn thấp và báo cáo Executive BI đa chi nhánh"],
        ["Tính hoa hồng bán xe và chấm công thủ công cuối tháng", "Mất nhiều thời gian đối chiếu từng hợp đồng, dễ phát sinh sai sót và khiếu nại nội bộ", "Tự động hóa bằng khung nhìn vw_EmployeePayrollCommission kết nối trực tiếp VehicleOrders và Attendances"],
        ["Phân quyền phần mềm đơn giản, không tách quyền Xem với quyền Sửa", "Nhân viên dễ sửa nhầm dữ liệu nhạy cảm và không truy vết được người chịu trách nhiệm", "Áp dụng Ma trận RBAC 2 cấp độ (18 phân hệ × 6 vai trò: CanView / CanEdit) kèm Nhật ký SystemAuditLogs"],
    ], "Bảng 2.3: Đánh giá hiện trạng — Vấn đề, Hậu quả và Giải pháp đề xuất", "tbl_gap_sol", [1.80, 2.00, 2.50], compact=True)

    add_h3(doc, "2.1.6. Xác định yêu cầu chức năng", "sec_2_1_6")
    add_para(doc, "Từ mục tiêu bài toán và các giải pháp đề xuất, hệ thống được đặc tả thành mười hai yêu cầu chức năng trọng tâm (YC01 đến YC12) ánh xạ trực tiếp 1–1 sang mười hai Ca sử dụng (UC01 đến UC12) tại Mục 2.3 như trình bày tại Bảng 2.4.")
    add_table(doc, ["Mã YC", "Tên yêu cầu chức năng", "Đối tượng sử dụng", "Ánh xạ UC"], [
        ["YC01", "Đăng nhập, đăng ký khách thành viên và xác thực đa vai trò (6 vai trò nội bộ)", "Khách hàng & 6 Vai trò", "UC01"],
        ["YC02", "Quản lý danh mục 4 thương hiệu, 4 phân khúc, 8 dòng xe EV/Hybrid/Xăng và khuyến mãi", "Ban Giám đốc, Marketing", "UC02"],
        ["YC03", "Tra cứu xe, lọc theo nhiên liệu, cấu hình Bespoke, tính thuế lăn bánh, TCO 5 năm & AI tư vấn", "Khách hàng (Vãng lai/VIP)", "UC03"],
        ["YC04", "Quản lý kho xe vật lý theo số khung VIN (FIFO, Pin SoH %, ẩn giá vốn với Sales)", "Ban Giám đốc, Sales", "UC04"],
        ["YC05", "Quản lý hồ sơ khách VIP (Silver/Gold/Platinum) và phễu CRM chấm điểm Auto-Priority", "Sales, Marketing", "UC05"],
        ["YC06", "Đặt lịch lái thử riêng tư sinh mã QR Pass duy nhất, Auto-Dispatch và quét Check-in", "Khách hàng, Sales", "UC06"],
        ["YC07", "Tiếp nhận, thẩm định và phê duyệt hồ sơ Thu cũ Đổi mới (Trade-In) khấu trừ vào xe mới", "Khách VIP, Sales, GĐ", "UC07"],
        ["YC08", "Đặt cọc 5% khóa cứng số khung VIN (RowVersion), tính trả góp, hoa hồng và xuất HĐ A4", "Khách VIP, Sales", "UC08"],
        ["YC09", "Điều phối bộ máy Auto-Ưu tiên SLA (6 luật), hàng đợi P1–P4 và phê duyệt 4 Chỉ thị AI", "Ban Giám đốc (CEO/GĐ)", "UC09"],
        ["YC10", "Tiếp nhận lệnh xưởng 5S, đo Pin SoH %, xuất phụ tùng lưu vết giá và quản lý trụ sạc 350kW", "Khách hàng, Kỹ sư 5S", "UC10"],
        ["YC11", "Chấm công vào/ra ca, tự tính bảng lương hoa hồng và xem thống kê Executive BI", "Tài chính – HR, BGĐ", "UC11"],
        ["YC12", "Quản lý tài khoản nhân sự, cấu hình Ma trận RBAC 18×6 (Xem/Sửa) và tra cứu Audit Logs", "CEO / Super Admin", "UC12"],
    ], "Bảng 2.4: Danh mục 12 Yêu cầu Chức năng trọng tâm (YC01 – YC12)", "tbl_fr", [0.55, 3.65, 1.45, 0.65], compact=True)

    add_h3(doc, "2.1.7. Xác định yêu cầu phi chức năng", "sec_2_1_7")
    add_para(doc, "Bên cạnh yêu cầu chức năng, hệ thống cần đáp ứng các chuẩn mực phi chức năng theo bộ tiêu chuẩn chất lượng phần mềm ISO/IEC 25010 [17], Luật Giao dịch điện tử 2023 [4] và Nghị định 13/2023/NĐ-CP về Bảo vệ dữ liệu cá nhân [5] như tổng hợp tại Bảng 2.5.", citations=[4, 5, 17])
    add_table(doc, ["Nhóm yêu cầu", "Chỉ tiêu chất lượng cam kết", "Biện pháp bảo đảm trong thiết kế"], [
        ["Hiệu năng (Performance)", "Thời gian phản hồi truy vấn danh mục/báo giá ≤ 2 giây; tính TCO tức thời", "Đánh chỉ mục khóa chính/khóa ngoại, dùng Views tổng hợp và lưu sẵn dữ liệu chuẩn 3NF"],
        ["Bảo mật & Quyền riêng tư", "Băm mật khẩu SHA-256; bảo vệ dữ liệu khách hàng theo NĐ 13/2023/NĐ-CP", "Phân quyền RBAC 2 cấp (CanView/CanEdit), ẩn CostPrice với Sales, ghi SystemAuditLogs"],
        ["Toàn vẹn đồng thời", "Tuyệt đối không phát sinh 2 hợp đồng cùng khóa 1 số khung VIN", "Áp dụng cột RowVersion (Optimistic Concurrency) kết hợp giao dịch ACID"],
        ["Khả năng sử dụng (UI/UX)", "Giao diện rõ ràng, nhất quán giữa Web khách hàng, di động và cổng quản trị", "Thiết kế tuân thủ 10 quy tắc vàng UI/UX, kiểm tra định dạng đầu vào trước khi gửi"],
        ["Khả năng bảo trì & mở rộng", "Dễ dàng thêm chi nhánh, dòng xe mới hoặc điều chỉnh biểu thuế không cần sửa mã", "Tách tham số động vào SystemSettings và tách luật nghiệp vụ vào AutomationRules"],
    ], "Bảng 2.5: Tổng hợp Yêu cầu Phi chức năng của hệ thống", "tbl_nfr", [1.45, 2.25, 2.60], compact=True)

    add_h3(doc, "2.1.8. Xác định các quy tắc nghiệp vụ, Auto-Priority và phân quyền RBAC", "sec_2_1_8")
    add_para(doc, "Các quy tắc nghiệp vụ bất biến (QT01 đến QT12) gắn với khung pháp lý Việt Nam (Nghị định 51/2025/NĐ-CP [1], Nghị định 10/2022/NĐ-CP [2], Thông tư 60/2023/TT-BTC [3]) và cơ chế điều phối thông minh được hệ thống hóa tại Bảng 2.6, Bảng 2.7, Bảng 2.8 và Bảng 2.9 [15].", citations=[1, 2, 3, 15])
    add_table(doc, ["Mã QT", "Quy tắc nghiệp vụ & Công thức chuẩn hóa áp dụng"], [
        ["QT01", "Lệ phí trước bạ: 0% đối với ô tô thuần điện (EV) đến 28/02/2027 (NĐ 51/2025/NĐ-CP); 10% (TP.HCM/Tỉnh) và 12% (Hà Nội) đối với xe Xăng và Hybrid (NĐ 10/2022/NĐ-CP)."],
        ["QT02", "Phí cấp biển số đăng ký mới: 20.000.000 VNĐ tại Khu vực I (Hà Nội, TP.HCM) và 1.000.000 VNĐ tại các tỉnh khác (Thông tư 60/2023/TT-BTC)."],
        ["QT03", "Tổng giá lăn bánh = Giá niêm yết + Tùy chọn Bespoke – Giảm giá khuyến mãi – Khấu trừ Trade-In + Lệ phí trước bạ + Phí biển số + Phí đường bộ/BH."],
        ["QT04", "Tiền đặt cọc giữ số khung VIN mặc định bằng 5% Tổng giá lăn bánh; khi đặt cọc thành công, trạng thái VIN chuyển ngay sang Reserved và khóa bằng RowVersion."],
        ["QT05", "TCO 5 năm = Giá lăn bánh + 5 × (Chi phí điện sạc 3.858 đ/kWh hoặc xăng 21.500 đ/lít theo số km/năm + Bảo dưỡng định kỳ 5S theo loại động cơ)."],
        ["QT06", "Xuất kho VIN tuân thủ FIFO (ưu tiên ArrivedDate sớm nhất) và chỉ gợi ý xe EV có chỉ số sức khỏe pin BatterySoHPercent đạt tiêu chuẩn giao xe mới."],
        ["QT07", "Chặn hoàn toàn hiển thị cột Giá vốn (CostPrice) đối với vai trò Chuyên viên Sales và Marketing nhằm bảo mật biên lợi nhuận doanh nghiệp."],
        ["QT08", "Khách đặt cọc thành công được cộng tự động +2.500 điểm thưởng qua sp_UpgradeCustomerVipTier để tự động nâng hạng thẻ Silver → Gold (≥2.000đ) → Platinum (≥5.000đ)."],
        ["QT09", "Điểm Auto-Priority (0–100đ) chia 4 tầng: P1_CRITICAL (≥85đ, SLA 15 phút), P2_HIGH (70–84đ, SLA 30 phút), P3_STANDARD (50–69đ, SLA 120 phút), P4_NURTURE (<50đ, SLA 240 phút)."],
        ["QT10", "Xuất phụ tùng xưởng 5S bắt buộc kiểm tra StockQuantity >= Quantity, chốt đơn giá tại thời điểm xuất (UnitPriceSnapshot) và kích hoạt cảnh báo nếu tồn < LowStockThreshold."],
        ["QT11", "Mỗi nhân viên chỉ có tối đa 1 bản ghi chấm công/ngày UQ(EmployeeId, WorkDate); hoa hồng bán xe = Doanh thu xe bàn giao × Roles.CommissionRatePercent."],
        ["QT12", "Hệ thống cấm khóa tài khoản Super Admin cuối cùng đang hoạt động và bắt buộc ghi SystemAuditLogs cho mọi thao tác thay đổi RBAC hoặc phê duyệt chỉ thị AI."],
    ], "Bảng 2.6: Các Quy tắc Nghiệp vụ cốt lõi (QT01 – QT12) và Công thức tính toán", "tbl_biz_rules", [0.65, 5.65], compact=True)

    add_table(doc, ["Mã luật", "Nhóm nghiệp vụ", "Điều kiện kích hoạt", "Cộng điểm", "Hạn SLA", "Vai trò nhận"], [
        ["RULE-VIN-DEPOSIT", "OrderRouting", "Khách vừa đặt cọc 5% khóa số khung VIN mới", "+35đ", "15 phút (P1)", "SALES"],
        ["RULE-VIP-PLATINUM", "LeadScoring", "Khách thuộc hạng thẻ Platinum hoặc ngân sách ≥ 2 tỷ", "+25đ", "15 phút (P1)", "SALES"],
        ["RULE-TESTDRIVE-QR", "LeadScoring", "Khách vừa đặt lịch lái thử QR Pass tại Showroom", "+20đ", "30 phút (P2)", "SALES"],
        ["RULE-TRADEIN-FAST", "LeadScoring", "Hồ sơ Thu cũ Đổi mới có giá trị ước tính ≥ 500 triệu", "+15đ", "30 phút (P2)", "DIRECTOR"],
        ["RULE-EV-SOH-ALERT", "ServiceSla", "Lệnh xưởng 5S đo được chỉ số Pin SoH < 85%", "+25đ", "30 phút (P2)", "SERVICE_ENG"],
        ["RULE-PARTS-LOW", "StockAlert", "Tồn kho phụ tùng giảm xuống dưới LowStockThreshold", "+20đ", "60 phút (P2)", "DIRECTOR"],
    ], "Bảng 2.7: Đặc tả 6 Luật Nghiệp vụ Auto-Ưu tiên và Phân bổ SLA (AutomationRules)", "tbl_rules", [1.20, 0.90, 1.95, 0.65, 0.85, 0.75], compact=True)

    add_table(doc, ["Mã Chỉ thị", "Lĩnh vực", "Phân tích dữ liệu sống từ CSDL", "Hành động thực thi 1 chạm"], [
        ["AI-OPS-01", "CRM_SLA", "Phát hiện các hồ sơ P1/Platinum sắp quá hạn 15 phút hoặc lệch tải Sales", "Tự động cân bằng tải (AUTO_DISPATCH_VIP) sang Sales ít việc nhất"],
        ["AI-OPS-02", "AfterSales", "Phát hiện danh mục phụ tùng pin EV/phanh dưới ngưỡng tồn kho tối thiểu", "Lập đề xuất nhập bổ sung tự động (AUTO_RESTOCK_PARTS) gửi Ban Giám đốc"],
        ["AI-OPS-03", "Inventory", "Phát hiện số khung VIN lưu kho quá 45 ngày theo ngày nhập ArrivedDate", "Gắn ưu tiên FIFO & kích hoạt ưu đãi đẩy bán (AUTO_PROMOTE_AGED_VIN)"],
        ["AI-OPS-04", "Revenue", "Phát hiện chênh lệch tỷ trọng đơn hàng EV vs ICE giữa 3 chi nhánh 5S", "Đề xuất điều chuyển xe trưng bày giữa các chi nhánh (REBALANCE_FLEET)"],
    ], "Bảng 2.8: Danh mục 4 Chỉ thị Nghiệp vụ AI Hỗ trợ Quản trị (AiManagementInsights)", "tbl_ai_ops", [0.85, 0.80, 2.35, 2.30], compact=True)

    add_table(doc, ["Phân hệ nghiệp vụ (18 phân hệ gom nhóm)", "ADMIN", "DIRECTOR", "SALES", "SERVICE_ENG", "FINANCE_HR", "MARKETING"], [
        ["Trung tâm Executive BI & Báo cáo thống kê", "Xem+Sửa", "Xem+Sửa", "Không", "Không", "Chỉ xem", "Chỉ xem"],
        ["Điều phối Auto-Ưu tiên SLA & 4 Chỉ thị AI", "Xem+Sửa", "Xem+Sửa", "Chỉ xem", "Chỉ xem", "Không", "Chỉ xem"],
        ["Danh mục 8 Dòng xe, Hãng & Tùy chọn Bespoke", "Xem+Sửa", "Xem+Sửa", "Chỉ xem", "Chỉ xem", "Chỉ xem", "Xem+Sửa"],
        ["Kho Số khung VIN (CostPrice ẩn với Sales)", "Xem+Sửa", "Xem+Sửa", "Chỉ xem*", "Chỉ xem*", "Chỉ xem", "Không"],
        ["CRM Leads, Lái thử QR, Trade-In & Hợp đồng A4", "Xem+Sửa", "Xem+Sửa", "Xem+Sửa", "Không", "Chỉ xem", "Chỉ xem"],
        ["Chiến dịch Khuyến mãi & Chăm sóc Thẻ VIP", "Xem+Sửa", "Xem+Sửa", "Chỉ xem", "Không", "Chỉ xem", "Xem+Sửa"],
        ["Xưởng Dịch vụ 5S, Phụ tùng & Trạm sạc 350kW", "Xem+Sửa", "Chỉ xem", "Không", "Xem+Sửa", "Chỉ xem", "Không"],
        ["Chấm công & Bảng lương Hoa hồng", "Xem+Sửa", "Chỉ xem", "Chỉ xem", "Chỉ xem", "Xem+Sửa", "Chỉ xem"],
        ["Tài khoản Nhân sự, Ma trận RBAC 18×6 & Audit", "Xem+Sửa", "Chỉ xem", "Không", "Không", "Không", "Không"],
    ], "Bảng 2.9: Ma trận Phân quyền 6 Vai trò Nhân sự và Admin (Tách biệt Quyền Xem và Sửa)", "tbl_rbac6", [2.15, 0.68, 0.72, 0.68, 0.75, 0.68, 0.64], compact=True)


def build_ch2_2(doc, part: str = "full"):
    add_h2(doc, "2.2. Phân tích và thiết kế hệ thống theo hướng cấu trúc", "sec_2_2", page_break_before=True)

    add_h3(doc, "2.2.1. Sơ đồ phân cấp chức năng (BFD)", "sec_2_2_1")
    add_para(doc, "Dựa trên 12 yêu cầu chức năng và cơ cấu 5 phòng ban đã khảo sát tại Mục 2.1, toàn bộ phạm vi nghiệp vụ của Hệ thống Quản lý Showroom Ô tô Điện và Xăng được phân rã thành 5 nhóm chức năng cấp 1 và 25 chức năng lá cấp 2 như thể hiện tại Hình 2.1 và giải thích chi tiết tại Bảng 2.10 [8].", citations=[8])
    add_figure(doc, "p95_ch2_bfd.png",
               "Hình 2.1: Sơ đồ Phân cấp Chức năng (BFD) Hệ thống Quản lý Showroom Ô tô Điện và Xăng",
               "Tác giả thiết kế theo chuẩn hướng cấu trúc", "fig_bfd", width_inches=6.20, cite_ref=8)
    add_table(doc, ["Mã nhóm", "Tên nhóm chức năng cấp 1", "Các chức năng cấp 2 trực thuộc", "Phòng ban / Đối tượng chính"], [
        ["1.0", "Danh mục Xe và Kho VIN", "1.1 Hãng & phân khúc; 1.2 8 mẫu EV/ICE; 1.3 Cấu hình Bespoke; 1.4 Kho VIN FIFO; 1.5 Tính TCO 5 năm", "Ban Giám đốc, Khách hàng, Sales"],
        ["2.0", "Kinh doanh, CRM và Hợp đồng", "2.1 Khách VIP & Lead; 2.2 Lái thử QR Pass; 2.3 Thu cũ Trade-In; 2.4 Khuyến mãi; 2.5 Cọc VIN & HĐ A4", "Khách hàng, Sales, Marketing"],
        ["3.0", "Auto-Ưu tiên và AI Hỗ trợ", "3.1 6 Luật SLA; 3.2 Hàng đợi 0–100đ; 3.3 Auto-Dispatch; 3.4 AI Tư vấn RAG; 3.5 4 Chỉ thị AI Quản trị", "Ban Giám đốc, Khách hàng"],
        ["4.0", "Xưởng 5S và Trạm Sạc EV", "4.1 Lệnh xưởng 5S; 4.2 Đo Pin SoH (%); 4.3 Kho phụ tùng; 4.4 Xuất vật tư N–N; 4.5 Trạm sạc 350kW", "Chủ xe, Kỹ sư Xưởng 5S"],
        ["5.0", "Nhân sự, BI và RBAC 18×6", "5.1 Chi nhánh & PB; 5.2 Tài khoản 6 vai trò; 5.3 Chấm công/Lương; 5.4 RBAC Xem/Sửa; 5.5 BI & Audit", "CEO/Admin, Tài chính – HR"],
    ], "Bảng 2.10: Mô tả chi tiết 5 Nhóm Chức năng Cấp 1 trong Sơ đồ BFD", "tbl_bfd_desc", [0.60, 1.50, 2.75, 1.45], compact=True)

    add_h3(doc, "2.2.2. Sơ đồ luồng dữ liệu (DFD mức ngữ cảnh, mức 0 và mức 1)", "sec_2_2_2")
    add_h4(doc, "2.2.2.1. Sơ đồ luồng dữ liệu mức ngữ cảnh (DFD Context Diagram)", "sec_2_2_2_1")
    add_para(doc, "Sơ đồ luồng dữ liệu mức ngữ cảnh (Hình 2.2) xác định ranh giới của toàn bộ Hệ thống Quản lý Showroom (tiến trình số 0 duy nhất) cùng các luồng thông tin vào/ra với bốn nhóm tác nhân ngoài chính gồm: Khách hàng (Vãng lai/VIP), Sales & Marketing, Kỹ sư Xưởng 5S & Tài chính HR và Ban Giám đốc / Admin.")
    add_figure(doc, "p95_ch2_dfd_ctx.png",
               "Hình 2.2: Sơ đồ Luồng dữ liệu Mức Ngữ cảnh (DFD Context Diagram)",
               "Tác giả thiết kế theo chuẩn hướng cấu trúc", "fig_dfd_ctx", width_inches=6.05)

    add_h4(doc, "2.2.2.2. Sơ đồ luồng dữ liệu mức 0 (DFD Level 0)", "sec_2_2_2_2")
    add_para(doc, "Phân rã tiến trình số 0 thành năm tiến trình lớn (1.0 đến 5.0) tương ứng 1–1 với năm nhánh cấp 1 của BFD, đọc/ghi trên năm kho dữ liệu hợp nhất (D1 đến D5) ánh xạ trọn vẹn sang 28 bảng CSDL như trình bày tại Bảng 2.11 và Hình 2.3.")
    add_table(doc, ["Mã kho", "Tên kho dữ liệu DFD", "Ánh xạ sang 28 bảng CSDL AutoVerseDB (3NF)"], [
        ["D1", "Nhân sự, Tổ chức và RBAC (8 bảng)", "Showrooms, Departments, Roles, Features, RolePermissions, Employees, Attendances, SystemAuditLogs"],
        ["D2", "Danh mục Xe và Kho VIN (5 bảng)", "Brands, VehicleCategories, VehicleModels, VehicleTrimsAndColors, VehicleInventory"],
        ["D3", "Khách hàng, CRM và Hợp đồng (6 bảng)", "Customers, SalesLeads, TestDriveBookings, TradeInRequests, Promotions, VehicleOrders"],
        ["D4", "Xưởng 5S, Phụ tùng và Trạm sạc (4 bảng)", "ChargingStations, PartsInventory, ServiceAppointments, ServiceOrderParts"],
        ["D5", "Auto-Priority SLA, AI và Tham số (5 bảng)", "AiConversations, SystemSettings, AutomationRules, PriorityWorkQueue, AiManagementInsights"],
    ], "Bảng 2.11: Danh mục 5 Kho dữ liệu DFD (D1 – D5) ánh xạ sang 28 Bảng CSDL", "tbl_dfd_stores", [0.65, 2.00, 3.65], compact=True)
    add_figure(doc, "p95_ch2_dfd_l0.png",
               "Hình 2.3: Sơ đồ Luồng dữ liệu Mức 0 (DFD Level 0 — 5 Tiến trình và 5 Kho dữ liệu)",
               "Tác giả thiết kế bảo toàn cân bằng luồng dữ liệu mức ngữ cảnh", "fig_dfd_l0", width_inches=6.15)

    add_h4(doc, "2.2.2.3. Sơ đồ luồng dữ liệu mức 1 (Phân rã đầy đủ 5 tiến trình 1.0 → 5.0)", "sec_2_2_2_3")
    add_para(doc, "Nhằm làm rõ hoàn toàn logic luân chuyển dữ liệu bên trong từng phân hệ mà không bỏ sót bất kỳ nghiệp vụ nào, tác giả phân rã đầy đủ cả năm tiến trình từ 1.0 đến 5.0 thành năm sơ đồ DFD mức 1 riêng biệt (Hình 2.4 đến Hình 2.8).")
    add_figure(doc, "p95_ch2_dfd_l1_1.png",
               "Hình 2.4: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 1.0 (Danh mục Xe và Kho VIN)",
               "Tác giả thiết kế (phân rã tiến trình 1.0)", "fig_dfd_l1_1", width_inches=6.05)
    add_figure(doc, "p95_ch2_dfd_l1_2.png",
               "Hình 2.5: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 2.0 (Bán hàng, CRM và Hợp đồng A4)",
               "Tác giả thiết kế (phân rã tiến trình 2.0)", "fig_dfd_l1_2", width_inches=6.05)
    add_figure(doc, "p95_ch2_dfd_l1_3.png",
               "Hình 2.6: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 3.0 (Auto-Ưu tiên SLA và AI Hỗ trợ)",
               "Tác giả thiết kế (phân rã tiến trình 3.0)", "fig_dfd_l1_3", width_inches=6.05)
    add_figure(doc, "p95_ch2_dfd_l1_4.png",
               "Hình 2.7: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 4.0 (Xưởng Dịch vụ 5S và Trạm Sạc EV)",
               "Tác giả thiết kế (phân rã tiến trình 4.0)", "fig_dfd_l1_4", width_inches=6.05)
    add_figure(doc, "p95_ch2_dfd_l1_5.png",
               "Hình 2.8: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 5.0 (Nhân sự, Lương và RBAC 18×6)",
               "Tác giả thiết kế (phân rã tiến trình 5.0)", "fig_dfd_l1_5", width_inches=6.05)

    if part == "a":
        return

    add_h3(doc, "2.2.3. Sơ đồ thực thể – liên kết (ERD toàn bộ 28 thực thể)", "sec_2_2_3")
    add_h4(doc, "2.2.3.1. Xác định các thực thể và thuộc tính", "sec_2_2_3_1")
    add_para(doc, "Từ 6 biểu mẫu nghiệp vụ và 5 kho dữ liệu DFD, hệ thống xác định chính xác 28 thực thể dữ liệu (gồm 26 thực thể mạnh và 2 thực thể kết hợp N–N là RolePermissions và ServiceOrderParts) chia thành 5 phân hệ rõ ràng như trình bày tại Bảng 2.12 [9, 10].", citations=[9, 10])
    add_table(doc, ["Phân hệ", "Danh sách thực thể (Tổng 28 thực thể)", "Thuộc tính khóa & thuộc tính đặc trưng chính"], [
        ["1. Tổ chức & RBAC (8)", "Showrooms, Departments, Roles, Features, RolePermissions*, Employees, Attendances, SystemAuditLogs", "ShowroomId, DepartmentId, RoleId, FeatureId, (RoleId, FeatureId), EmployeeId, AttendanceId, AuditId; lương cơ bản, % hoa hồng, CanView/CanEdit"],
        ["2. Xe & Kho VIN (5)", "Brands, VehicleCategories, VehicleModels, VehicleTrimsAndColors, VehicleInventory", "BrandId, CategoryId, ModelId, TrimOptionId, InventoryId; VinNumber (UQ), FuelType, BasePrice, CostPrice, BatterySoHPercent, ArrivedDate"],
        ["3. Bán hàng & CRM (6)", "Customers, SalesLeads, TestDriveBookings, TradeInRequests, Promotions, VehicleOrders", "CustomerId, LeadId, BookingId, TradeInId, PromotionId, OrderId; VipTier, PriorityScore, QrCodeToken, TotalOnRoadPrice, RowVersion"],
        ["4. Xưởng 5S & Sạc (4)", "ChargingStations, PartsInventory, ServiceAppointments, ServiceOrderParts*", "StationId, PartId, ServiceId, (ServiceId, PartId); PowerKw (350kW), StockQuantity, BatteryHealthSoH, UnitPriceSnapshot"],
        ["5. SLA & AI (5)", "AiConversations, SystemSettings, AutomationRules, PriorityWorkQueue, AiManagementInsights", "ConversationId, SettingKey, RuleId, WorkItemId, InsightId; ConditionExpression, PriorityTier, SlaDueAt, ActionType, EstimatedImpactVnd"],
    ], "Bảng 2.12: Tổng hợp 28 Thực thể dữ liệu và phân nhóm nghiệp vụ", "tbl_ent28", [1.30, 2.55, 2.45], compact=True)

    add_h4(doc, "2.2.3.2. Xác định các mối liên kết giữa các thực thể", "sec_2_2_3_2")
    add_para(doc, "Các mối liên kết ngữ nghĩa trọng tâm và bản số (1–N, N–N) giữa 28 thực thể (tương ứng 36 khóa ngoại khi chuyển sang lược đồ quan hệ) được hệ thống hóa tại Bảng 2.13.")
    add_table(doc, ["Thực thể 1", "Mối liên kết", "Thực thể 2", "Bản số", "Ý nghĩa nghiệp vụ"], [
        ["Showrooms / Depts / Roles", "Quản lý / Giữ chức", "Employees", "1 – n", "Mỗi nhân viên thuộc 1 Showroom, 1 phòng ban và 1 chức danh"],
        ["Roles", "Được phân quyền", "Features", "n – n", "Tách thành RolePermissions(CanView, CanEdit) tạo ma trận 18×6"],
        ["Employees", "Chấm công / Ghi vết", "Attendances / AuditLogs", "1 – n", "Mỗi nhân sự có nhiều ngày công và lịch sử kiểm toán"],
        ["Brands / Categories", "Sản xuất / Phân loại", "VehicleModels", "1 – n", "Mỗi mẫu xe thuộc 1 thương hiệu và 1 phân khúc"],
        ["VehicleModels", "Có tùy chọn / Lưu kho", "TrimsAndColors / Inventory", "1 – n", "Mỗi mẫu xe có nhiều tùy chọn Bespoke và nhiều số khung VIN vật lý"],
        ["Customers", "Gửi / Đặt / Sở hữu", "Leads / TestDrives / TradeIns / Orders", "1 – n", "Khách hàng có thể phát sinh nhiều cơ hội, lái thử, thu cũ và hợp đồng"],
        ["VehicleInventory / Promotions", "Khóa VIN / Áp ưu đãi", "VehicleOrders", "1 – n", "Mỗi hợp đồng khóa đúng 1 số VIN (RowVersion) và tối đa 1 mã ưu đãi"],
        ["ServiceAppointments", "Xuất sử dụng vật tư", "PartsInventory", "n – n", "Tách thành ServiceOrderParts lưu Quantity và UnitPriceSnapshot"],
        ["Showrooms / Employees", "Điều phối / Chấm SLA", "PriorityWorkQueue / AiInsights", "1 – n", "Tác vụ SLA gắn chi nhánh, nhân sự phụ trách và chỉ thị AI"],
    ], "Bảng 2.13: Danh mục các Mối liên kết trọng tâm giữa các thực thể trong ERD", "tbl_rels", [1.35, 1.00, 1.45, 0.55, 1.95], compact=True)

    add_h4(doc, "2.2.3.3. Xây dựng sơ đồ thực thể – liên kết (ERD mức quan niệm)", "sec_2_2_3_3")
    add_para(doc, "Sơ đồ Thực thể – Liên kết mức quan niệm toàn bộ 28 thực thể chia theo năm phân hệ nghiệp vụ được thể hiện trực quan tại Hình 2.9 (sơ đồ lược đồ vật lý khổ ngang A4 với đầy đủ kiểu dữ liệu SQL và 36 khóa ngoại được trình bày tại Hình 2.48 ở Mục 2.4.3).")
    add_figure(doc, "p95_ch2_erd_concept.png",
               "Hình 2.9: Sơ đồ Thực thể – Liên kết (ERD Mức Quan niệm) Toàn bộ 28 Thực thể Hệ thống",
               "Tác giả thiết kế đồng bộ với 28 bảng chuẩn 3NF", "fig_erd28_concept", width_inches=5.95)


def build_ch2_3(doc, part: str = "full"):
    add_h2(doc, "2.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_2_3", page_break_before=True)

    # ================= 2.3.1 BIỂU ĐỒ CA SỬ DỤNG =================
    add_h3(doc, "2.3.1. Biểu đồ ca sử dụng (Use Case tổng quát, 12 chi tiết và 12 đặc tả)", "sec_2_3_1")

    add_h4(doc, "2.3.1.1. Xác định các tác nhân (Actors)", "sec_2_3_1_1")
    add_para(doc, "Sáu nhóm tác nhân chính tương tác trực tiếp với Hệ thống Quản lý Showroom Ô tô Điện và Xăng được phân định vai trò rõ ràng tại Bảng 2.14 [14].", citations=[14])
    add_table(doc, ["STT", "Tên Tác nhân (Actor)", "Vai trò và phạm vi tương tác với hệ thống"], [
        ["1", "Khách hàng (Vãng lai / VIP)", "Tra cứu 8 dòng xe, cấu hình lăn bánh, tính TCO 5 năm, hỏi AI tư vấn, đặt lái thử QR, gửi Trade-In, đặt cọc khóa VIN và đặt lịch xưởng 5S"],
        ["2", "Chuyên viên Sales", "Quản lý phễu CRM SLA, quét mã QR Check-in lái thử, thẩm định Trade-In, lập hợp đồng A4 và tra cứu kho VIN (ẩn giá vốn)"],
        ["3", "Marketing & Khuyến mãi", "Quản lý chiến dịch khuyến mãi theo loại động cơ, chăm sóc thẻ thành viên VIP và cập nhật nội dung trưng bày mẫu xe"],
        ["4", "Kỹ sư Xưởng 5S", "Tiếp nhận lệnh bảo dưỡng, đo Pin SoH %, xuất kho phụ tùng có lưu vết đơn giá và vận hành trụ sạc nhanh 350kW"],
        ["5", "Tài chính – Nhân sự (HR)", "Quản lý chấm công nhân sự, tổng hợp bảng lương hoa hồng bán xe và đối chiếu doanh thu hợp đồng"],
        ["6", "Ban Giám đốc (CEO / Giám đốc / Admin)", "Quản lý kho VIN, xem Executive BI, điều phối Auto-Priority SLA, phê duyệt 4 Chỉ thị AI, quản trị tài khoản, Ma trận RBAC 18×6 và Audit Logs"],
    ], "Bảng 2.14: Danh mục 6 Nhóm Tác nhân (Actors) tương tác với hệ thống", "tbl_actors", [0.45, 1.85, 4.00], compact=True)

    add_h4(doc, "2.3.1.2. Xác định các ca sử dụng (12 Ca sử dụng trọng tâm)", "sec_2_3_1_2")
    add_para(doc, "Mười hai Ca sử dụng cốt lõi (UC01 đến UC12) ánh xạ 1–1 với danh mục Yêu cầu Chức năng YC01–YC12 được tổng hợp tại Bảng 2.15.")
    add_table(doc, ["Mã UC", "Tên Ca sử dụng (Use Case)", "Tác nhân chính", "Quan hệ chính"], [
        ["UC01", "Đăng nhập và Xác thực đa vai trò", "Khách hàng, 6 Vai trò Nội bộ", "Được <<include>> bởi UC02, UC04–UC12"],
        ["UC02", "Quản lý Danh mục 8 Dòng xe và Khuyến mãi", "Ban Giám đốc, Marketing", "<<include>> UC01"],
        ["UC03", "Tra cứu Xe, Cấu hình Lăn bánh và Tính TCO 5 năm", "Khách hàng (Vãng lai/VIP)", "<<extend>> Xuất Báo giá A4, AI Tư vấn"],
        ["UC04", "Quản lý Kho Số khung VIN (FIFO, Pin SoH %, Ẩn giá vốn)", "Ban Giám đốc, Sales", "<<include>> UC01; <<extend>> Ẩn CostPrice"],
        ["UC05", "Quản lý Hồ sơ Khách hàng VIP và Phễu CRM Auto-Priority", "Sales, Marketing", "<<include>> UC01, Chấm điểm SLA"],
        ["UC06", "Đặt lịch Lái thử QR Pass và Quét Check-in Showroom", "Khách hàng, Sales", "<<include>> UC01, Sinh QR Token"],
        ["UC07", "Thẩm định và Phê duyệt Thu cũ Đổi mới (Trade-In)", "Khách VIP, Sales, Giám đốc", "<<include>> UC01; <<extend>> Khấu trừ đơn"],
        ["UC08", "Đặt cọc Khóa số khung VIN (RowVersion) và Hợp đồng A4", "Khách VIP, Sales", "<<include>> UC01, Khóa RowVersion"],
        ["UC09", "Điều phối Auto-Ưu tiên SLA và Phê duyệt 4 Chỉ thị AI", "Ban Giám đốc (CEO/GĐ)", "<<include>> UC01, Ghi Audit Logs"],
        ["UC10", "Tiếp nhận Xưởng 5S, Đo Pin SoH %, Phụ tùng và Trạm sạc 350kW", "Chủ xe, Kỹ sư Xưởng 5S", "<<include>> UC01; <<extend>> Cảnh báo AI-OPS-02"],
        ["UC11", "Chấm công, Tính Lương Hoa hồng và Báo cáo Executive BI", "Tài chính – HR, Ban Giám đốc", "<<include>> UC01, Truy vấn 2 Views"],
        ["UC12", "Quản lý Tài khoản Nhân sự, Ma trận RBAC 18×6 và Audit Logs", "CEO / Super Admin", "<<include>> UC01, Bảo vệ Admin cuối"],
    ], "Bảng 2.15: Danh mục 12 Ca sử dụng trọng tâm (UC01 – UC12)", "tbl_uc_list", [0.60, 2.50, 1.45, 1.75], compact=True)

    add_h4(doc, "2.3.1.3. Biểu đồ Use Case tổng quát", "sec_2_3_1_3")
    add_para(doc, "Hình 2.10 trình bày bức tranh tổng thể 12 Ca sử dụng (UC01 đến UC12) xoay quanh Ca sử dụng xác thực trung tâm UC01 cùng 6 nhóm Tác nhân tương tác trực tiếp với hệ thống.")
    add_figure(doc, "p95_uc_overview.png",
               "Hình 2.10: Biểu đồ Ca sử dụng Tổng quát (Use Case Overview — 12 Ca sử dụng và 6 Nhóm Tác nhân)",
               "Tác giả thiết kế theo chuẩn OMG UML", "fig_uc_gen", width_inches=6.20, cite_ref=14)

    add_h4(doc, "2.3.1.4. Biểu đồ Use Case chi tiết (12 biểu đồ cho UC01 → UC12)", "sec_2_3_1_4")
    add_para(doc, "Mỗi Ca sử dụng trong 12 Ca sử dụng trọng tâm được phân rã thành một biểu đồ Use Case chi tiết riêng biệt (từ Hình 2.11 đến Hình 2.22), chỉ rõ các chức năng phụ bắt buộc (<<include>>) và các hành vi mở rộng tùy chọn (<<extend>>).")
    for idx, spec in enumerate(UC_SPECS, start=1):
        code, title = spec[0], spec[1]
        add_figure(doc, f"p95_uc_{idx:02d}.png",
                   f"Hình 2.{10 + idx}: Biểu đồ Ca sử dụng Chi tiết {code} — {title}",
                   f"Tác giả thiết kế chi tiết cho {code}", f"fig_uc_{idx:02d}", width_inches=5.65)

    add_h4(doc, "2.3.1.5. Đặc tả chi tiết 12 ca sử dụng (Bảng 2.16 → Bảng 2.27)", "sec_2_3_1_5")
    add_para(doc, "Toàn bộ 12 Ca sử dụng từ UC01 đến UC12 được đặc tả đầy đủ dưới dạng thẻ dọc 2 cột tiêu chuẩn (Mã, Tên, Tác nhân, Mô tả, Tiền điều kiện, Luồng chính, Luồng thay thế/Ngoại lệ và Hậu điều kiện) từ Bảng 2.16 đến Bảng 2.27.")
    for idx, (code, title, actors, summary, pre, main_flow, alt_flow, post) in enumerate(UC_SPECS, start=1):
        add_uc_spec_card(
            doc,
            f"Bảng 2.{15 + idx}: Đặc tả Ca sử dụng {code} — {title}",
            f"tbl_uc_{idx:02d}",
            [
                ("Mã / Tên ca sử dụng", f"{code} — {title}"),
                ("Tác nhân tham gia", actors),
                ("Mô tả tóm tắt", summary),
                ("Tiền điều kiện", pre),
                ("Luồng sự kiện chính", main_flow),
                ("Luồng thay thế / Ngoại lệ", alt_flow),
                ("Hậu điều kiện", post),
            ],
        )

    if part == "a":
        return

    # ================= 2.3.2 BIỂU ĐỒ HOẠT ĐỘNG (12 BIỂU ĐỒ CHO UC01 -> UC12) =================
    add_h3(doc, "2.3.2. Biểu đồ hoạt động (Activity Diagram cho 12 ca sử dụng)", "sec_2_3_2", page_break_before=True)
    add_para(doc, "Nhằm mô hình hóa xuyên suốt luồng xử lý, điểm rẽ nhánh điều kiện và cơ chế xử lý ngoại lệ của toàn bộ 12 ca sử dụng đã đặc tả tại Mục 2.3.1.5, tác giả xây dựng trọn bộ 12 Biểu đồ Hoạt động phân làn dọc (Swimlanes) từ Hình 2.23 đến Hình 2.34 (màu xanh lá biểu diễn bước xử lý chính, màu vàng kem biểu diễn nút kiểm tra điều kiện và màu hồng phấn biểu diễn xử lý lỗi/ngoại lệ) [14].", citations=[14])
    for idx, spec in enumerate(UC_SPECS, start=1):
        code, title, _actors, summary = spec[0], spec[1], spec[2], spec[3]
        add_h4(doc, f"2.3.2.{idx}. Biểu đồ hoạt động {code} — {title}", f"sec_2_3_2_{idx:02d}")
        add_para(doc, f"Luồng hoạt động của {code} bám sát Luồng chính và Luồng ngoại lệ tại Bảng 2.{15 + idx}: {summary}")
        add_figure(doc, f"p95_act_{idx:02d}.png",
                   f"Hình 2.{22 + idx}: Biểu đồ Hoạt động {code} — {title}",
                   f"Tác giả thiết kế phân làn Swimlanes cho {code}", f"fig_act_{idx:02d}", width_inches=5.55)

    # ================= 2.3.3 BIỂU ĐỒ TUẦN TỰ 3 LỚP BCE (12 BIỂU ĐỒ CHO UC01 -> UC12) =================
    add_h3(doc, "2.3.3. Biểu đồ tuần tự (Sequence Diagram 3 lớp BCE cho 12 ca sử dụng)", "sec_2_3_3", page_break_before=True)
    add_para(doc, "Tương ứng 1–1 với 12 Ca sử dụng và 12 Biểu đồ Hoạt động ở trên, Mục 2.3.3 trình bày đầy đủ 12 Biểu đồ Tuần tự theo kiến trúc chuẩn 3 lớp BCE (Tác nhân → <<boundary>> :Frm... → <<control>> :Ctl... → <<entity>> :...) kèm khung rẽ nhánh điều kiện alt (từ Hình 2.35 đến Hình 2.46) [14].", citations=[14])
    for idx, spec in enumerate(UC_SPECS, start=1):
        code, title = spec[0], spec[1]
        add_h4(doc, f"2.3.3.{idx}. Biểu đồ tuần tự {code} — {title}", f"sec_2_3_3_{idx:02d}")
        add_para(doc, f"Hình 2.{34 + idx} mô tả trình tự trao đổi thông điệp theo trục thời gian giữa Tác nhân, màn hình giao diện (<<boundary>>), bộ điều khiển nghiệp vụ (<<control>>) và các lớp thực thể dữ liệu (<<entity>>) khi thực thi {code}.")
        add_figure(doc, f"p95_seq_{idx:02d}.png",
                   f"Hình 2.{34 + idx}: Biểu đồ Tuần tự {code} — {title}",
                   f"Tác giả thiết kế theo kiến trúc 3 lớp BCE cho {code}", f"fig_seq_{idx:02d}", width_inches=5.85)

    # ================= 2.3.4 BIỂU ĐỒ LỚP =================
    add_h3(doc, "2.3.4. Biểu đồ lớp (Class Diagram)", "sec_2_3_4", page_break_before=True)
    add_h4(doc, "2.3.4.1. Xác định các lớp theo kiến trúc 3 tầng BCE", "sec_2_3_4_1")
    add_para(doc, "Tổng hợp từ 12 Biểu đồ Tuần tự và 28 thực thể dữ liệu, toàn bộ các lớp đối tượng của hệ thống được phân thành ba nhóm chuẩn BCE (Biên, Điều khiển và Thực thể) như trình bày tại Bảng 2.28.")
    add_table(doc, ["Nhóm lớp (Stereotype)", "Vai trò kiến trúc", "Các lớp tiêu biểu trong hệ thống Showroom"], [
        ["<<boundary>> (Lớp Biên / Giao diện)", "Tiếp nhận thao tác người dùng, kiểm tra định dạng đầu vào và hiển thị kết quả", "FrmDangNhap, FrmDanhMucXe, FrmCauHinhXe, FrmKhoVIN, FrmCRMLead, FrmLaiThuQR, FrmTradeIn, FrmDatCocVIN, FrmDieuPhoiAI, FrmXuong5S, FrmLuongBI, FrmPhanQuyen"],
        ["<<control>> (Lớp Điều khiển nghiệp vụ)", "Xử lý quy tắc nghiệp vụ, thuế, TCO, khóa RowVersion, chấm điểm SLA và AI", "CtlXacThucRBAC, CtlDanhMuc, CtlBaoGiaTCO, CtlKhoVIN, CtlAutoPriorityAI, CtlLaiThu, CtlTradeIn, CtlDatHangVIN, CtlXuong5S, CtlBaoCaoBI"],
        ["<<entity>> (Lớp Thực thể dữ liệu)", "Đóng gói cấu trúc dữ liệu ánh xạ trực tiếp sang 28 bảng chuẩn 3NF", "Employee, Role, RolePermission, VehicleModel, VehicleInventory, Customer, SalesLead, TestDriveBooking, TradeInRequest, VehicleOrder, ServiceAppointment, PartsInventory, PriorityWorkQueue, AiManagementInsight"],
    ], "Bảng 2.28: Phân loại 3 Nhóm lớp trong Kiến trúc Hướng đối tượng BCE", "tbl_class_3grp", [1.50, 1.85, 2.95], compact=True)

    add_h4(doc, "2.3.4.2. Xác định thuộc tính và phương thức của các lớp", "sec_2_3_4_2")
    add_para(doc, "Bảng 2.29 đặc tả thuộc tính chính (kèm phạm vi truy cập) và các phương thức nghiệp vụ cốt lõi của nhóm lớp Thực thể và lớp Điều khiển trọng tâm.")
    add_table(doc, ["Tên lớp", "Nhóm", "Thuộc tính trọng tâm (- private)", "Phương thức nghiệp vụ (+ public)"], [
        ["Employee", "Entity", "employeeId, employeeCode, email, roleId, isActive", "chamCong(), tinhHoaHong(), doiTrangThai()"],
        ["Role & RolePermission", "Entity", "roleId, featureId, baseSalary, commissionRate, canView, canEdit", "capQuyen(), kiemTraQuyenSua()"],
        ["VehicleModel", "Entity", "modelId, fuelType, basePrice, batteryKwh, rangeKm", "tinhLanBanh(), tinhTCO5Nam(), layTuyChon()"],
        ["VehicleInventory", "Entity", "inventoryId, vinNumber, costPrice, sellingPrice, status, batterySoH", "goiY_FIFO(), khoaVinReserved(), anGiaVon()"],
        ["Customer & SalesLead", "Entity", "customerId, vipTier, loyaltyPoints, priorityScore, slaDueAt", "nangHangVIP(), chamDiemSLA(), datLaiThuQR()"],
        ["VehicleOrder", "Entity", "orderId, orderCode, registrationTax, totalOnRoadPrice, rowVersion", "khoaSoVIN(), tinhTraGop(), inHopDongA4()"],
        ["ServiceAppointment", "Entity", "serviceId, plateOrVin, batteryHealthSoH, laborCost, totalCost", "doPinSoH(), themPhuTung(), dongLenh5S()"],
        ["PartsInventory & Charger", "Entity", "partId, stockQuantity, lowStockThreshold, stationId, powerKw", "truTonKho(), canhBaoThieu(), doiTrangThaiTru()"],
        ["CtlDatHangVIN", "Control", "thueEV = 0%, thueICE = 10–12%, tyLeCoc = 5%", "tinhLanBanh(), khoaVinDatCoc(), apMaGiam()"],
        ["CtlAutoPriorityAI", "Control", "dsLuat6Rules, nguongSLA_P1 = 15p", "chamDiemSLA(), autoDispatch(), thucThiChiThiAI()"],
    ], "Bảng 2.29: Đặc tả Thuộc tính và Phương thức các Lớp cốt lõi trong Biểu đồ Lớp", "tbl_classes", [1.35, 0.55, 2.35, 2.05], compact=True)

    add_h4(doc, "2.3.4.3. Xác định mối quan hệ giữa các lớp", "sec_2_3_4_3")
    add_para(doc, "Các mối quan hệ cấu trúc (Kết hợp, Hợp thành, Phụ thuộc) và bội số giữa các lớp cốt lõi được tổng hợp tại Bảng 2.30.")
    add_table(doc, ["Lớp nguồn", "Loại quan hệ UML", "Lớp đích", "Bội số", "Diễn giải ngữ nghĩa"], [
        ["CtlXacThucRBAC / CtlDatHangVIN", "Phụ thuộc (Dependency)", "Employee / VehicleModel / Order", "—", "Lớp Điều khiển gọi phương thức và xác thực dữ liệu của lớp Thực thể"],
        ["Role", "Kết hợp (Association)", "Employee", "1 — 0..*", "Một chức danh áp dụng cho nhiều nhân sự; mỗi nhân sự giữ đúng 1 chức danh"],
        ["VehicleModel", "Kết hợp (Association)", "VehicleInventory", "1 — 0..*", "Một mẫu xe quản lý nhiều xe vật lý mang số khung VIN duy nhất"],
        ["Customer", "Kết hợp (Association)", "VehicleOrder", "1 — 0..*", "Một khách hàng thành viên có thể sở hữu nhiều hợp đồng đặt cọc mua xe"],
        ["VehicleInventory", "Kết hợp (Association)", "VehicleOrder", "1 — 0..1", "Mỗi chiếc xe vật lý (số VIN) chỉ gắn với tối đa 1 hợp đồng hợp lệ"],
        ["ServiceAppointment", "Hợp thành (Composition)", "ServiceOrderParts", "1 — 0..*", "Chi tiết xuất phụ tùng thuộc chặt vào lệnh xưởng 5S tương ứng"],
    ], "Bảng 2.30: Tổng hợp Mối quan hệ và Bội số giữa các Lớp trong Biểu đồ Lớp", "tbl_class_rels", [1.45, 1.30, 1.35, 0.65, 1.55], compact=True)

    add_h4(doc, "2.3.4.4. Xây dựng biểu đồ lớp tổng thể", "sec_2_3_4_4")
    add_para(doc, "Hình 2.47 thể hiện Biểu đồ Lớp tổng thể của Hệ thống Quản lý Showroom Ô tô Điện và Xăng kết nối mạch lạc giữa tầng Điều khiển (<<control>>) và tầng Thực thể cốt lõi (<<entity>>).")
    add_figure(doc, "p95_class_full.png",
               "Hình 2.47: Biểu đồ Lớp Tổng thể (UML Class Diagram) — Kiến trúc 3 Lớp Hệ thống Showroom",
               "Tác giả thiết kế đồng bộ từ 12 Biểu đồ Tuần tự và 28 thực thể", "fig_class", width_inches=6.20, cite_ref=14)
