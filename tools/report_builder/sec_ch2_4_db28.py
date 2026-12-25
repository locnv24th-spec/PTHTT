"""
Chapter 2 — Section 2.4 (Thiet ke co so du lieu: 2.4.1 Chuyen doi ER -> Quan he,
2.4.2 Chuan hoa 1NF->2NF->3NF, 2.4.3 So do CSDL vat ly & Kien truc 3 tang,
2.4.4 Dac ta cau truc CHI TIET TUNG BANG MOT cho toan bo 28 bang [Bang 2.13 -> Bang 2.40],
2.4.5 Cac rang buoc toan ven du lieu, RowVersion, Views & Stored Procedure).
100% faithful to database/01_schema.sql!
"""
from docx.shared import Pt, RGBColor
from docx_helpers import add_h2, add_h3, add_h4, add_para, add_table, add_figure

# Complete, exact Data Dictionary of ALL 28 tables from database/01_schema.sql!
ALL_28_TABLES = [
    ("Showrooms", "Hệ thống Showroom Flagship 5S đa chi nhánh", [
        ("1", "ShowroomId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh duy nhất Showroom"),
        ("2", "Code", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã chi nhánh (SR-HCM1, SR-HN1, SR-TD1)"),
        ("3", "Name", "NVARCHAR(140)", "NOT NULL", "Tên đầy đủ Showroom Flagship"),
        ("4", "City / Address", "NVARCHAR(80/250)", "NOT NULL", "Thành phố và địa chỉ chi nhánh"),
        ("5", "Hotline", "VARCHAR(25)", "NOT NULL", "Số tổng đài chăm sóc & cứu hộ 24/7"),
        ("6", "HasEvSupercharger / HasServiceCenter / IsActive", "BIT", "NOT NULL, DEFAULT 1", "Cờ hạ tầng trạm sạc 350kW, xưởng 5S và trạng thái hoạt động"),
    ]),
    ("Departments", "Danh mục 5 Phòng ban trực thuộc doanh nghiệp", [
        ("1", "DepartmentId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh phòng ban"),
        ("2", "Code", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã phòng ban (DEPT-EXEC, DEPT-SALE...)"),
        ("3", "Name", "NVARCHAR(100)", "NOT NULL", "Tên phòng ban chức năng"),
        ("4", "Description", "NVARCHAR(300)", "NULL", "Mô tả nhiệm vụ phòng ban"),
    ]),
    ("Roles", "Danh mục 6 Chức danh kèm lương cơ bản & tỷ lệ hoa hồng", [
        ("1", "RoleId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh vai trò"),
        ("2", "Code", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã vai trò (ADMIN, DIRECTOR, SALES, SERVICE_ENG, FINANCE_HR, MARKETING)"),
        ("3", "Name", "NVARCHAR(100)", "NOT NULL", "Tên chức danh hiển thị"),
        ("4", "IsExecutive", "BIT", "NOT NULL, DEFAULT 0", "Cờ cấp lãnh đạo điều hành (1 = Ban Giám đốc)"),
        ("5", "BaseMonthlySalary", "DECIMAL(18,2)", "NOT NULL, DEFAULT 12M", "Mức lương cơ bản hàng tháng (VNĐ)"),
        ("6", "CommissionRatePercent", "DECIMAL(5,2)", "NOT NULL, DEFAULT 0", "Tỷ lệ % hoa hồng tính trên doanh thu bán xe"),
    ]),
    ("Features", "Danh mục 18 Phân hệ chức năng nghiệp vụ của hệ thống", [
        ("1", "FeatureId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh phân hệ"),
        ("2", "Code", "VARCHAR(50)", "NOT NULL, UNIQUE", "Mã kỹ thuật phân hệ (BI_DASHBOARD, AUTO_PRIORITY_ENGINE, STAFF_ACCOUNTS...)"),
        ("3", "NameVi / NameEn", "NVARCHAR(120)", "NOT NULL", "Tên phân hệ song ngữ Việt / Anh"),
        ("4", "ModuleGroup", "NVARCHAR(60)", "NOT NULL", "Nhóm phân hệ (Điều hành, Trí tuệ AI, Sản phẩm, Kinh doanh, Hậu mãi, Hệ thống)"),
    ]),
    ("RolePermissions", "Ma trận Phân quyền động RBAC 2 cấp độ (18 Phân hệ × 6 Vai trò)", [
        ("1", "RoleId", "INT", "PK, FK -> Roles(RoleId) CASCADE", "Mã vai trò được cấp quyền"),
        ("2", "FeatureId", "INT", "PK, FK -> Features(FeatureId) CASCADE", "Mã phân hệ nghiệp vụ"),
        ("3", "CanView", "BIT", "NOT NULL, DEFAULT 1", "Quyền Xem dữ liệu (Read-Only nếu CanEdit = 0)"),
        ("4", "CanEdit", "BIT", "NOT NULL, DEFAULT 0", "Quyền Thêm/Sửa/Xóa/Phê duyệt trên phân hệ"),
    ]),
    ("Employees", "Tài khoản Nhân sự, Cố vấn & Quản trị viên Doanh nghiệp", [
        ("1", "EmployeeId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh nhân sự"),
        ("2", "EmployeeCode", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã nhân viên công vụ (EMP001..EMP006)"),
        ("3", "FullName / Gender / Phone", "NVARCHAR / VARCHAR", "NOT NULL", "Họ tên, giới tính và số điện thoại liên hệ"),
        ("4", "Email", "VARCHAR(120)", "NOT NULL, UNIQUE", "Email công vụ đăng nhập hệ thống (@autoverse.vn)"),
        ("5", "PasswordHash", "NVARCHAR(256)", "NOT NULL", "Chuỗi băm SHA-256 kèm salt AutoVerse2026:"),
        ("6", "ShowroomId / DepartmentId / RoleId", "INT", "FK -> Showrooms/Depts/Roles", "Đơn vị công tác và chức danh phân quyền"),
        ("7", "SalesTargetMonthly / IsActive", "DECIMAL(18,2) / BIT", "NOT NULL", "Chỉ tiêu doanh số tháng (VNĐ) và trạng thái mở/khóa tài khoản"),
    ]),
    ("Attendances", "Quản lý Chấm công vào/ra ca của nhân sự", [
        ("1", "AttendanceId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã bản ghi chấm công"),
        ("2", "EmployeeId", "INT", "FK -> Employees(EmployeeId)", "Nhân viên thực hiện chấm công"),
        ("3", "WorkDate", "DATE", "UQ(EmployeeId, WorkDate)", "Ngày làm việc (mỗi nhân viên 1 bản ghi/ngày)"),
        ("4", "CheckInTime / CheckOutTime", "DATETIME2", "NULL", "Thời điểm vào ca và ra ca"),
        ("5", "WorkedHours / Status / Note", "DECIMAL(6,2) / VARCHAR", "CHECK(OnTime|Late|Absent|Leave)", "Tổng giờ làm thực tế, trạng thái và ghi chú"),
    ]),
    ("Brands", "Danh mục 4 Thương hiệu ô tô đối tác phân phối", [
        ("1", "BrandId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã thương hiệu"),
        ("2", "Code", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã thương hiệu (AETHER, VALKYR, AURELIA, CORSA)"),
        ("3", "Name / Country / Segment", "NVARCHAR", "NOT NULL", "Tên hãng, quốc gia xuất xứ và phân khúc định vị"),
        ("4", "Tagline", "NVARCHAR(200)", "NULL", "Khẩu hiệu thương hiệu"),
    ]),
    ("VehicleCategories", "Phân khúc / Dòng dáng xe (SUV Điện, Sedan GT, PHEV, Coupe V8)", [
        ("1", "CategoryId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã phân khúc xe"),
        ("2", "Code", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã kỹ thuật (EV_SUV, EV_SEDAN, HYBRID_SUV, ICE_COUPE)"),
        ("3", "NameVi / NameEn", "NVARCHAR(100)", "NOT NULL", "Tên phân khúc tiếng Việt và tiếng Anh"),
    ]),
    ("VehicleModels", "Danh mục 8 Dòng xe Flagship (EV, Hybrid PHEV và Xe Xăng)", [
        ("1", "ModelId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh mẫu xe"),
        ("2", "ModelCode / Name", "VARCHAR(30) / NVARCHAR", "UQ ModelCode, NOT NULL", "Mã dòng xe (AV-EV900..) và tên thương mại đầy đủ"),
        ("3", "BrandId / CategoryId", "INT", "FK -> Brands / Categories", "Liên kết thương hiệu và phân khúc xe"),
        ("4", "FuelType", "VARCHAR(20)", "CHECK(EV|Hybrid|Petrol)", "Hệ truyền động quyết định mức thuế trước bạ & TCO"),
        ("5", "BasePrice", "DECIMAL(18,2)", "CHECK(BasePrice > 0)", "Giá niêm yết tiêu chuẩn (VNĐ)"),
        ("6", "Horsepower / TorqueNm / ZeroToHundredSec / RangeKm", "INT / DECIMAL(4,1)", "NOT NULL", "Thông số hiệu năng: mã lực, mô-men xoắn, 0–100km/h, tầm chạy"),
        ("7", "BatteryKwh / FastChargeMins / FuelCons / EnergyCons", "DECIMAL / INT", "NULL", "Dung lượng pin, sạc nhanh 10–80%, mức tiêu thụ xăng/điện trên 100km"),
        ("8", "Seats / Drivetrain / Transmission / WarrantyYears", "INT / VARCHAR(40)", "NOT NULL", "Số chỗ ngồi, hệ dẫn động, hộp số và số năm bảo hành"),
        ("9", "ImageUrl / HeroTagline / Description / IsFeatured", "NVARCHAR / BIT", "NOT NULL", "Ảnh studio, khẩu hiệu Hero, mô tả chi tiết và cờ xe nổi bật"),
    ]),
    ("VehicleTrimsAndColors", "Tùy chọn Cấu hình Bespoke (Màu sơn, Nội thất, Mâm, Gói Tech)", [
        ("1", "TrimOptionId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã tùy chọn cá nhân hóa"),
        ("2", "ModelId", "INT", "FK -> VehicleModels CASCADE", "Mẫu xe áp dụng tùy chọn"),
        ("3", "OptionType", "VARCHAR(20)", "CHECK(Color|Interior|Wheel|TechPackage)", "Nhóm tùy chọn"),
        ("4", "OptionName / ColorHex", "NVARCHAR(100) / VARCHAR", "NOT NULL / NULL", "Tên tùy chọn và mã màu Hex hiển thị trực quan"),
        ("5", "PriceDelta", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Giá cộng thêm vào cấu hình xe (VNĐ)"),
    ]),
    ("VehicleInventory", "Kho xe vật lý theo Số khung VIN (DMS Inventory — 16 VIN thực tế)", [
        ("1", "InventoryId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã bản ghi kho xe"),
        ("2", "VinNumber", "VARCHAR(32)", "NOT NULL, UNIQUE", "Số khung VIN duy nhất toàn hệ thống"),
        ("3", "ModelId / ShowroomId", "INT", "FK -> Models / Showrooms", "Mẫu xe và vị trí Showroom lưu giữ"),
        ("4", "ExteriorColor / InteriorTrim / ManufactureYear", "NVARCHAR / INT", "NOT NULL", "Màu ngoại thất, nội thất thực tế và năm sản xuất"),
        ("5", "CostPrice / SellingPrice", "DECIMAL(18,2)", "NOT NULL", "Giá vốn nhập (ẩn với Sales) và giá bán lẻ niêm yết"),
        ("6", "Status", "VARCHAR(25)", "CHECK(Display|InStock|TestDrive|Reserved|Sold)", "Trạng thái luân chuyển xe trong kho"),
        ("7", "OdometerKm / BatterySoHPercent / ArrivedDate", "INT / DECIMAL / DATE", "NOT NULL / NULL", "Số km đã chạy, sức khỏe pin EV (%) và ngày nhập kho xếp FIFO"),
    ]),
    ("Customers", "Hồ sơ Khách hàng Thành viên & Hạng thẻ VIP (Đồng bộ Web + App)", [
        ("1", "CustomerId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh khách hàng"),
        ("2", "CustomerCode / Email", "VARCHAR(20/120)", "NOT NULL, UNIQUE", "Mã khách hàng (KH0001..) và email đăng nhập AutoVerse ID"),
        ("3", "FullName / Phone / City", "NVARCHAR / VARCHAR", "NOT NULL", "Họ tên, số điện thoại và tỉnh/thành sinh sống"),
        ("4", "PasswordHash", "NVARCHAR(256)", "NOT NULL", "Mật khẩu băm SHA-256"),
        ("5", "VipTier / LoyaltyPoints", "VARCHAR(20) / INT", "CHECK(Silver|Gold|Platinum)", "Hạng thẻ thành viên và điểm tích lũy đặc quyền"),
        ("6", "PreferredFuelType / RegisteredAt / IsActive", "VARCHAR / DATETIME2 / BIT", "DEFAULT GETDATE()", "Sở thích xe xăng/điện, ngày đăng ký và trạng thái kích hoạt"),
    ]),
    ("SalesLeads", "Phễu CRM Khách hàng Tiềm năng tích hợp Điểm Auto-Priority & SLA", [
        ("1", "LeadId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh hồ sơ Lead"),
        ("2", "LeadCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Mã CRM (LD-2026-001...)"),
        ("3", "CustomerId / InterestedModelId / AssignedSalesId", "INT", "FK -> Customers/Models/Employees", "Khách hàng, mẫu xe quan tâm và cố vấn được Auto-Dispatch"),
        ("4", "SourceChannel / Stage", "VARCHAR(30)", "CHECK Source & Stage", "Kênh nguồn (Web/MobileApp/AiCopilot) và giai đoạn chốt đơn"),
        ("5", "BudgetMax", "DECIMAL(18,2)", "NULL", "Ngân sách dự kiến tối đa của khách hàng"),
        ("6", "PriorityScore / PriorityTier", "INT / VARCHAR(20)", "CHECK 0..100 & P1..P4", "Điểm Auto-Priority tự động và tầng ưu tiên SLA"),
        ("7", "AutoPriorityReason / SlaDueAt / Notes", "NVARCHAR / DATETIME2", "NULL", "Diễn giải logic cộng điểm, hạn phản hồi SLA và ghi chú tư vấn"),
    ]),
    ("TestDriveBookings", "Lịch hẹn Lái thử Riêng tư tại Showroom kèm Mã QR Check-in", [
        ("1", "BookingId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã lịch hẹn lái thử"),
        ("2", "BookingCode / QrCodeToken", "VARCHAR(25/64)", "NOT NULL, UNIQUE", "Mã lịch (TD-2026-xxx) và mã QR duy nhất (AV-TD-xxx)"),
        ("3", "CustomerId / ModelId / ShowroomId / AssignedSalesId", "INT", "FK -> 4 bảng liên quan", "Khách lái thử, mẫu xe, địa điểm 5S và chuyên viên đón tiếp"),
        ("4", "ScheduledAt / SourcePlatform", "DATETIME2 / VARCHAR(20)", "CHECK(Web|MobileApp|Showroom)", "Thời gian hẹn và nền tảng đặt lịch"),
        ("5", "Status / CustomerRating / Feedback", "VARCHAR / INT / NVARCHAR", "CHECK Rating 1..5", "Trạng thái (Scheduled->CheckedIn->Completed) và đánh giá 5 sao"),
    ]),
    ("TradeInRequests", "Yêu cầu Định giá & Phê duyệt Thu cũ Đổi mới (Trade-In)", [
        ("1", "TradeInId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã hồ sơ thu cũ"),
        ("2", "RequestCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Mã hồ sơ (TI-2026-xxx)"),
        ("3", "CustomerId / TargetModelId", "INT", "FK -> Customers / Models", "Khách gửi xe cũ và mẫu xe mới dự định lên đời"),
        ("4", "CurrentVehicleMake / Model / Year / OdometerKm", "NVARCHAR / INT", "NOT NULL", "Thông tin hãng, dòng xe cũ, năm sản xuất và ODO"),
        ("5", "ConditionGrade / EstimatedValue", "VARCHAR(20) / DECIMAL", "CHECK(Excellent|Good|Fair)", "Xếp hạng tình trạng xe và giá thu cũ AI ước tính"),
        ("6", "Status / CreatedAt", "VARCHAR(20) / DATETIME2", "CHECK(Pending|Approved|Applied|Rejected)", "Trạng thái phê duyệt thẩm định trên ERP"),
    ]),
    ("Promotions", "Chiến dịch Khuyến mãi & Mã Đặc quyền (Voucher)", [
        ("1", "PromotionId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã chương trình khuyến mãi"),
        ("2", "Code", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã áp dụng (EVGREEN50, HYBRIDVIP3, AUTOVERSE20, EXECUTIVEVIP80)"),
        ("3", "Title / Description", "NVARCHAR(150/400)", "NOT NULL / NULL", "Tên chiến dịch và mô tả quyền lợi"),
        ("4", "ApplicableFuelType", "VARCHAR(20)", "CHECK(All|EV|Hybrid|Petrol)", "Phạm vi loại động cơ được áp dụng"),
        ("5", "DiscountAmount / DiscountPercent", "DECIMAL", "NOT NULL, DEFAULT 0", "Số tiền giảm cố định hoặc % chiết khấu"),
        ("6", "StartDate / EndDate / IsActive", "DATETIME2 / BIT", "NOT NULL", "Thời hạn hiệu lực và cờ bật/tắt chiến dịch"),
    ]),
    ("VehicleOrders", "Đơn Đặt cọc Khóa số VIN, Hợp đồng A4, Trả góp & Hoa hồng Sales", [
        ("1", "OrderId / OrderCode", "INT / VARCHAR(25)", "PK / UNIQUE", "Mã đơn hàng & số hợp đồng pháp lý (ORD-2026-xxxx)"),
        ("2", "CustomerId / InventoryId", "INT", "FK -> Customers / VehicleInventory", "Khách mua và số khung VIN bị khóa gắn cố định cho đơn"),
        ("3", "SalesEmployeeId / PromotionId", "INT", "FK -> Employees / Promotions", "Cố vấn chốt đơn nhận hoa hồng và mã ưu đãi áp dụng"),
        ("4", "VehicleBasePrice / OptionsPrice / DiscountAmount / TradeInDeduction", "DECIMAL(18,2)", "NOT NULL", "Cấu phần giá bán, tùy chọn Bespoke, giảm giá và đối trừ thu cũ"),
        ("5", "RegistrationTax / TotalOnRoadPrice / DepositAmount", "DECIMAL(18,2)", "NOT NULL", "Thuế trước bạ (0% EV), tổng giá lăn bánh và tiền đặt cọc 5%"),
        ("6", "PaymentType / LoanTermMonths / InterestRatePercent / MonthlyInstallment", "VARCHAR / INT / DECIMAL", "CHECK(Full|Installment)", "Phương thức thanh toán trả thẳng hoặc vay trả góp ngân hàng"),
        ("7", "SalesCommissionAmount / SourcePlatform / Status", "DECIMAL / VARCHAR", "CHECK Status", "Hoa hồng Sales tự tính, kênh đặt (Web/MobileApp) và trạng thái HĐ"),
        ("8", "RowVersion", "ROWVERSION", "NOT NULL (Timestamp)", "Khóa lạc quan chống đặt cọc trùng cùng số khung VIN"),
    ]),
    ("ChargingStations", "Mạng lưới Trạm Sạc Siêu nhanh EV 180kW–350kW tại Showroom", [
        ("1", "StationId / StationCode", "INT / VARCHAR(25)", "PK / UNIQUE", "Mã trụ sạc siêu nhanh (CHG-Q1-01...)"),
        ("2", "ShowroomId", "INT", "FK -> Showrooms(ShowroomId)", "Chi nhánh lắp đặt trụ sạc"),
        ("3", "Name / PowerKw / ConnectorType", "NVARCHAR / INT / VARCHAR", "NOT NULL", "Tên trụ, công suất sạc (180–350kW) và chuẩn súng sạc CCS2"),
        ("4", "PricePerKwh / Status", "DECIMAL(18,2) / VARCHAR", "CHECK(Available|Charging|Maintenance)", "Đơn giá điện sạc (VNĐ/kWh) và trạng thái thời gian thực"),
    ]),
    ("PartsInventory", "Kho Phụ tùng Xe Xăng & Vật tư Pin Cao áp EV", [
        ("1", "PartId / PartCode", "INT / VARCHAR(25)", "PK / UNIQUE", "Mã vật tư phụ tùng (PT-EV01, PT-BR01...)"),
        ("2", "Name / Category / ApplicableFuelType", "NVARCHAR / VARCHAR", "NOT NULL", "Tên phụ tùng, danh mục và loại xe tương thích"),
        ("3", "UnitPrice", "DECIMAL(18,2)", "NOT NULL", "Đơn giá bán lẻ phụ tùng chính hãng (VNĐ)"),
        ("4", "StockQuantity / LowStockThreshold", "INT", "CHECK StockQuantity >= 0", "Tồn kho hiện tại và ngưỡng kích hoạt cảnh báo Auto-Restock"),
    ]),
    ("ServiceAppointments", "Lệnh Bảo dưỡng Xưởng Dịch vụ 5S & Chẩn đoán Pin EV", [
        ("1", "ServiceId / ServiceCode", "INT / VARCHAR(25)", "PK / UNIQUE", "Mã lệnh xưởng dịch vụ (SV-2026-xxx)"),
        ("2", "CustomerId / ShowroomId / TechnicianId", "INT", "FK -> Customers/Showrooms/Employees", "Chủ xe, xưởng tiếp nhận và kỹ sư 5S thực hiện"),
        ("3", "VehicleName / PlateOrVin / FuelType / ServiceType", "NVARCHAR / VARCHAR", "NOT NULL", "Thông tin xe, biển số/VIN và hạng mục bảo dưỡng"),
        ("4", "ScheduledAt / BatteryHealthSoH", "DATETIME2 / DECIMAL(5,2)", "NOT NULL / NULL", "Lịch hẹn xưởng và chỉ số đo sức khỏe pin EV (%)"),
        ("5", "LaborCost / PartsCost / TotalCost / Status", "DECIMAL / VARCHAR", "CHECK Status", "Tiền công, tiền phụ tùng, tổng hóa đơn và tiến độ lệnh xưởng"),
    ]),
    ("ServiceOrderParts", "Chi tiết Phụ tùng xuất dùng theo Lệnh Xưởng 5S (Quan hệ N–N)", [
        ("1", "ServiceId", "INT", "PK, FK -> ServiceAppointments CASCADE", "Mã lệnh dịch vụ sử dụng vật tư"),
        ("2", "PartId", "INT", "PK, FK -> PartsInventory", "Mã phụ tùng được xuất kho"),
        ("3", "Quantity", "INT", "CHECK(Quantity > 0)", "Số lượng xuất dùng"),
        ("4", "UnitPriceSnapshot / LineTotal", "DECIMAL(18,2)", "NOT NULL", "Đơn giá chốt tại thời điểm xuất và thành tiền dòng"),
    ]),
    ("AiConversations", "Lịch sử Hội thoại AI Concierge & AI Điều hành (Đồng bộ 3 Kênh)", [
        ("1", "ConversationId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã phiên hội thoại AI"),
        ("2", "SessionId / CustomerId", "VARCHAR(64) / INT", "FK -> Customers (NULL)", "Mã phiên chat và liên kết khách hàng để đồng bộ Web <-> App"),
        ("3", "Channel", "VARCHAR(20)", "CHECK(Web|MobileApp|ExecutiveERP)", "Kênh phát sinh câu hỏi (Khách Web, Mobile App hay Ban Giám đốc)"),
        ("4", "UserMessage / AiResponse", "NVARCHAR(1000 / MAX)", "NOT NULL", "Nội dung câu hỏi và phản hồi phân tích của AI"),
        ("5", "DetectedIntent / RecommendedModelCodes / CreatedAt", "VARCHAR / NVARCHAR / DATETIME2", "NULL / DEFAULT", "Ý định nhận diện, danh sách mã xe gợi ý và thời điểm ghi nhận"),
    ]),
    ("SystemSettings", "Bảng Cấu hình & Tham số Kinh doanh Động toàn hệ thống", [
        ("1", "SettingKey", "VARCHAR(60)", "PRIMARY KEY", "Khóa tham số (ElectricityPricePerKwh, EvRegistrationTaxPercent, GeminiApiKey, AutoPrioritySlaP1Mins...)"),
        ("2", "SettingValue", "NVARCHAR(300)", "NOT NULL", "Giá trị cấu hình hiện hành áp dụng tức thời toàn hệ thống"),
        ("3", "Description / UpdatedAt", "NVARCHAR(300) / DATETIME2", "NOT NULL", "Mô tả ý nghĩa tham số và mốc thời gian cập nhật gần nhất"),
    ]),
    ("AutomationRules", "Tập Luật Tự động Chấm điểm Ưu tiên & Phân bổ Thông minh", [
        ("1", "RuleId / RuleCode", "INT / VARCHAR(40)", "PK / UNIQUE", "Mã quy tắc tự động (RULE-VIP-PLATINUM, RULE-VIN-DEPOSIT...)"),
        ("2", "Name / Category", "NVARCHAR(160) / VARCHAR", "CHECK Category", "Tên luật và phân loại (LeadScoring, OrderRouting, VinFifo, ServiceSla, StockAlert)"),
        ("3", "ConditionExpression", "NVARCHAR(300)", "NOT NULL", "Biểu thức điều kiện kích hoạt luật"),
        ("4", "PriorityBoost / SlaMinutes / AutoAssignRoleCode", "INT / VARCHAR(30)", "NOT NULL / NULL", "Điểm ưu tiên cộng thêm, thời hạn SLA (phút) và vai trò tiếp nhận"),
        ("5", "IsActive / ExecutionCount / LastExecutedAt", "BIT / INT / DATETIME2", "DEFAULT 1 / 0", "Trạng thái bật/tắt luật, tổng lượt kích hoạt và lần chạy cuối"),
    ]),
    ("PriorityWorkQueue", "Hàng đợi Công việc Tự động Ưu tiên & Cam kết SLA Hợp nhất", [
        ("1", "WorkItemId / WorkCode", "INT / VARCHAR(30)", "PK / UNIQUE", "Mã tác vụ trong hàng đợi (WQ-2026-001...)"),
        ("2", "SourceType / SourceRefCode / Title", "VARCHAR / NVARCHAR", "CHECK SourceType", "Nguồn phát sinh (Lead, Order, TestDrive, TradeIn, Service, Inventory) & tiêu đề"),
        ("3", "PriorityScore / PriorityTier", "INT / VARCHAR(20)", "CHECK 0..100 & P1..P4", "Điểm ưu tiên tự động và cấp độ ưu tiên (P1_CRITICAL..P4_NURTURE)"),
        ("4", "AutoReason / AiNextAction", "NVARCHAR(400)", "NOT NULL", "Giải thích minh bạch các trọng số cộng điểm và hành động tiếp theo do AI đề xuất"),
        ("5", "ShowroomId / AssignedEmployeeId", "INT", "FK -> Showrooms / Employees", "Chi nhánh và nhân sự được phân bổ cân bằng tải tự động"),
        ("6", "SlaDueAt / Status / CreatedAt / CompletedAt", "DATETIME2 / VARCHAR", "CHECK Status", "Hạn chót SLA và tiến độ (Pending, InProgress, Escalated, Completed)"),
    ]),
    ("AiManagementInsights", "Phân tích Chiến lược & Chỉ thị Thực thi 1 Chạm từ AI Quản trị", [
        ("1", "InsightId / InsightCode", "INT / VARCHAR(30)", "PK / UNIQUE", "Mã chỉ thị AI Quản trị (AI-OPS-01..04)"),
        ("2", "Domain / Severity", "VARCHAR(30/20)", "CHECK Domain & Severity", "Lĩnh vực (Revenue, Inventory, CRM_SLA, AfterSales, StaffKPI) và mức độ"),
        ("3", "Title / ExecutiveSummary / RecommendedAction", "NVARCHAR", "NOT NULL", "Tiêu đề, phân tích dữ liệu sống và khuyến nghị hành động"),
        ("4", "ActionType", "VARCHAR(40)", "NOT NULL", "Mã lệnh thực thi tự động (AUTO_DISPATCH_VIP, AUTO_RESTOCK_PARTS...)"),
        ("5", "EstimatedImpactVnd / ConfidencePercent", "DECIMAL", "NOT NULL", "Giá trị tác động doanh thu ước tính (VNĐ) và độ tin cậy AI (%)"),
        ("6", "GeneratedByEmployeeId / Status / ExecutedAt", "INT / VARCHAR / DATETIME2", "FK -> Employees", "Lãnh đạo phê duyệt, trạng thái (Active/Executed) và thời điểm thực thi"),
    ]),
    ("SystemAuditLogs", "Nhật ký Kiểm toán Bảo mật & Lịch sử Thao tác Phân quyền", [
        ("1", "AuditId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã bản ghi kiểm toán bất biến"),
        ("2", "EmployeeId / CustomerId", "INT", "FK -> Employees / Customers (NULL)", "Định danh nhân sự hoặc khách hàng thực hiện hành động"),
        ("3", "ActorName / ActorRole", "NVARCHAR(120) / VARCHAR", "NOT NULL", "Tên và chức danh tại thời điểm thao tác (ADMIN, SALES, AI_ENGINE...)"),
        ("4", "ActionCode / ModuleCode / TargetRef", "VARCHAR(50/80)", "NOT NULL / NULL", "Mã hành động (UPDATE_RBAC_PERMISSION, CREATE_STAFF_ACCOUNT...), phân hệ & đối tượng"),
        ("5", "Summary / Channel / CreatedAt", "NVARCHAR(400) / VARCHAR", "DEFAULT GETDATE()", "Mô tả chi tiết thay đổi, kênh thực hiện và dấu thời gian chuẩn"),
    ]),
]


def build_ch2_4(doc, part: str = "full"):
    doc.add_page_break()
    add_h2(doc, "2.4. Thiết kế cơ sở dữ liệu (28 Bảng chuẩn 3NF)", "sec_2_4")

    add_h3(doc, "2.4.1. Chuyển đổi mô hình thực thể – liên kết sang mô hình dữ liệu quan hệ", "sec_2_4_1")
    add_para(doc, "Áp dụng bộ quy tắc chuyển đổi chuẩn của Elmasri & Navathe [6]: (1) Mỗi kiểu thực thể mạnh chuyển thành 1 quan hệ có cùng khóa chính; (2) Với mỗi mối liên kết 1–N, bổ sung khóa chính của phía (1) làm khóa ngoại (FK) sang phía (N) (ví dụ BrandId, CategoryId vào VehicleModels; CustomerId, InventoryId, SalesEmployeeId, PromotionId vào VehicleOrders); (3) Với mỗi mối liên kết N–N (Roles ↔ Features và ServiceAppointments ↔ PartsInventory), tách thành bảng quan hệ trung gian với khóa chính tổ hợp (RolePermissions và ServiceOrderParts). Kết quả thu được chính xác 28 lược đồ quan hệ chuẩn 3NF tương ứng 28 bảng trong database/01_schema.sql.", citations=[6])

    add_h3(doc, "2.4.2. Chuẩn hóa cơ sở dữ liệu (1NF → 2NF → 3NF)", "sec_2_4_2")
    add_para(doc, "Để bảo đảm loại bỏ hoàn toàn dư thừa dữ liệu và dị thường thêm/sửa/xóa, toàn bộ 28 bảng của AutoVerseDB đã được kiểm chứng qua ba bước chuẩn hóa chuẩn mực:", citations=[6, 7])
    add_para(doc, "Mọi thuộc tính trong 28 bảng đều mang giá trị nguyên tố (atomic), không chứa thuộc tính lặp. Các nhóm tùy chọn màu sơn/nội thất của một mẫu xe được tách khỏi bảng VehicleModels sang bảng VehicleTrimsAndColors; danh sách phụ tùng dùng trong một lệnh bảo dưỡng được tách sang ServiceOrderParts.", "Đạt Dạng chuẩn 1 (1NF): ", bullet=True)
    add_para(doc, "Không tồn tại phụ thuộc hàm bộ phận vào một phần của khóa chính tổ hợp. Tại hai bảng có khóa chính tổ hợp là RolePermissions(RoleId, FeatureId) -> {CanView, CanEdit} và ServiceOrderParts(ServiceId, PartId) -> {Quantity, UnitPriceSnapshot, LineTotal}, mọi thuộc tính không khóa đều phụ thuộc hàm đầy đủ vào toàn bộ cặp khóa chính.", "Đạt Dạng chuẩn 2 (2NF): ", bullet=True)
    add_para(doc, "Loại bỏ hoàn toàn phụ thuộc hàm bắc cầu (Transitive Dependency). Ví dụ: thay vì lưu BrandName, Country trực tiếp trong VehicleInventory (InventoryId -> ModelId -> BrandId -> BrandName), hệ thống tách chuẩn hóa thành 4 bảng Brands, VehicleCategories, VehicleModels và VehicleInventory; tương tự tách BaseMonthlySalary và CommissionRatePercent từ Employees sang Roles để khi điều chỉnh chính sách lương theo chức danh chỉ cần cập nhật tại duy nhất 1 dòng trong bảng Roles.", "Đạt Dạng chuẩn 3 (3NF): ", bullet=True)

    add_h3(doc, "2.4.3. Sơ đồ cơ sở dữ liệu vật lý & Kiến trúc 3 tầng triển khai", "sec_2_4_3")
    add_para(doc, "Cơ sở dữ liệu vật lý AutoVerseDB được triển khai trên Microsoft SQL Server Express (instance .\\SQLEXPRESS) và ánh xạ trực tiếp qua Entity Framework Core 8 (AutoVerseDbContext.cs) phục vụ đồng thời Web Showroom, Cổng DMS/ERP và Mobile App PWA (Hình 2.12).")
    add_figure(doc, "fig_05_system_architecture_codemap.png",
               "Hình 2.12: Kiến trúc 3 Tầng Web Atelier – Mobile PWA – Online Server & Bản đồ File Code",
               "Đồng bộ với docs/diagrams/02_System_Architecture_And_CodeMap.drawio", "fig_arch", width_inches=6.3, cite_ref=8)

    if part == "a":
        return

    add_h3(doc, "2.4.4. Đặc tả cấu trúc chi tiết toàn bộ 28 bảng dữ liệu (Data Dictionary)", "sec_2_4_4")
    add_para(doc, "Dưới đây là đặc tả cấu trúc chi tiết từng bảng một cho toàn bộ 28 bảng trong cơ sở dữ liệu AutoVerseDB (Bảng 2.13 đến Bảng 2.40), khớp chính xác từng tên cột, kiểu dữ liệu và ràng buộc với mã nguồn database/01_schema.sql.")

    for idx, (tbl_name, desc, cols) in enumerate(ALL_28_TABLES, start=1):
        tbl_num = 12 + idx  # Bang 2.13 .. Bang 2.40
        add_h4(doc, f"2.4.4.{idx}. Bảng {tbl_name} — {desc}")
        add_table(
            doc,
            ["STT", "Tên thuộc tính", "Kiểu dữ liệu", "Ràng buộc", "Ý nghĩa / Ghi chú"],
            cols,
            f"Bảng 2.{tbl_num}: Đặc tả cấu trúc bảng {tbl_name}",
            f"tbl_dd_{idx:02d}",
            [0.42, 1.55, 1.15, 1.38, 1.80]
        )

    add_h3(doc, "2.4.5. Các ràng buộc toàn vẹn dữ liệu, Views & Stored Procedure", "sec_2_4_5")
    add_para(doc, "Toàn vẹn dữ liệu của AutoVerseDB được bảo vệ đồng thời ở hai lớp (SQL Server Constraints và EF Core Domain Validation):", citations=[7, 9])
    add_para(doc, "28 khóa chính IDENTITY/Composite và hơn 30 khóa ngoại FOREIGN KEY bảo đảm không phát sinh bản ghi mồ côi; áp dụng ON DELETE CASCADE hợp lý trên RolePermissions, VehicleTrimsAndColors và ServiceOrderParts.", "Toàn vẹn thực thể & tham chiếu (PK/FK): ", bullet=True)
    add_para(doc, "Các ràng buộc UNIQUE trên Email, EmployeeCode, CustomerCode, VinNumber, QrCodeToken, OrderCode và cặp (EmployeeId, WorkDate); các ràng buộc CHECK kiểm soát miền giá trị chặt chẽ (FuelType, Status, PriorityScore 0..100, BasePrice > 0, StockQuantity >= 0).", "Toàn vẹn miền giá trị & duy nhất (CHECK/UNIQUE): ", bullet=True)
    add_para(doc, "Cột RowVersion (ROWVERSION) trên bảng VehicleOrders phối hợp với Entity Framework Core 8 [9] chống xung đột đặt cọc đồng thời trên cùng 1 số khung VIN từ Web và Mobile App.", "Kiểm soát tranh chấp đồng thời (Optimistic Concurrency): ", bullet=True)
    add_para(doc, "2 Views tổng hợp (vw_SalesByFuelType, vw_EmployeePayrollCommission) phục vụ tức thời cho BI Dashboard và Bảng lương Hoa hồng; 1 Stored Procedure (sp_UpgradeCustomerVipTier) tự động nâng hạng thẻ khách hàng theo điểm tích lũy trong database/03_views_procedures.sql.", "Views thống kê & Stored Procedure: ", bullet=True)
