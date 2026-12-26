"""
Chapter 2 — Section 2.4 (Thiet ke co so du lieu: 2.4.1 Chuyen doi ER -> Quan he,
2.4.2 Chuan hoa 1NF->2NF->3NF, 2.4.3 So do CSDL vat ly kho ngang A4 & Kien truc 3 tang,
2.4.4 Dac ta cau truc CHI TIET 1 COT SQL = 1 DONG cho toan bo 28 bang [Bang 2.14 -> Bang 2.41],
2.4.5 Cac rang buoc toan ven du lieu, 36 FK, RowVersion, Views & Stored Procedure).
100% faithful to database/01_schema.sql (28 tables, 293 columns, 36 Foreign Keys)!
"""
from docx_helpers import add_h2, add_h3, add_h4, add_para, add_table, add_figure, add_landscape_figure_page

# Complete, 100% exact 1-SQL-column = 1-row Data Dictionary of ALL 28 tables from database/01_schema.sql!
ALL_28_TABLES = [
    ("Showrooms", "Hệ thống Showroom Flagship 5S đa chi nhánh", [
        ("1", "ShowroomId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh duy nhất Showroom"),
        ("2", "Code", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã chi nhánh (SR-HCM1, SR-HN1, SR-TD1)"),
        ("3", "Name", "NVARCHAR(140)", "NOT NULL", "Tên đầy đủ Showroom Flagship"),
        ("4", "City", "NVARCHAR(80)", "NOT NULL", "Tỉnh/Thành phố đặt chi nhánh"),
        ("5", "Address", "NVARCHAR(250)", "NOT NULL", "Địa chỉ chi tiết của Showroom"),
        ("6", "Hotline", "VARCHAR(25)", "NOT NULL", "Số tổng đài chăm sóc và cứu hộ 24/7"),
        ("7", "HasEvSupercharger", "BIT", "NOT NULL, DEFAULT 1", "Cờ có trạm sạc nhanh EV 180–350kW"),
        ("8", "HasServiceCenter", "BIT", "NOT NULL, DEFAULT 1", "Cờ có xưởng bảo dưỡng tiêu chuẩn 5S"),
        ("9", "IsActive", "BIT", "NOT NULL, DEFAULT 1", "Trạng thái hoạt động của chi nhánh"),
    ]),
    ("Departments", "Danh mục 5 Phòng ban trực thuộc doanh nghiệp", [
        ("1", "DepartmentId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh phòng ban"),
        ("2", "Code", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã phòng ban (DEPT-EXEC, DEPT-SALE...)"),
        ("3", "Name", "NVARCHAR(100)", "NOT NULL", "Tên phòng ban chức năng"),
        ("4", "Description", "NVARCHAR(300)", "NULL", "Mô tả nhiệm vụ và phạm vi phụ trách"),
    ]),
    ("Roles", "Danh mục 6 Chức danh kèm lương cơ bản và tỷ lệ hoa hồng", [
        ("1", "RoleId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh chức danh/vai trò"),
        ("2", "Code", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã vai trò (ADMIN, DIRECTOR, SALES, SERVICE_ENG, FINANCE_HR, MARKETING)"),
        ("3", "Name", "NVARCHAR(100)", "NOT NULL", "Tên chức danh hiển thị trong hệ thống"),
        ("4", "IsExecutive", "BIT", "NOT NULL, DEFAULT 0", "Cờ cấp lãnh đạo điều hành (1 = Ban Giám đốc)"),
        ("5", "BaseMonthlySalary", "DECIMAL(18,2)", "NOT NULL, DEFAULT 12000000", "Mức lương cơ bản hàng tháng (VNĐ)"),
        ("6", "CommissionRatePercent", "DECIMAL(5,2)", "NOT NULL, DEFAULT 0", "Tỷ lệ % hoa hồng tính trên doanh thu bán xe"),
    ]),
    ("Features", "Danh mục 18 Phân hệ chức năng nghiệp vụ của hệ thống", [
        ("1", "FeatureId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh phân hệ chức năng"),
        ("2", "Code", "VARCHAR(50)", "NOT NULL, UNIQUE", "Mã kỹ thuật phân hệ (BI_DASHBOARD, AUTO_PRIORITY_ENGINE, STAFF_ACCOUNTS...)"),
        ("3", "NameVi", "NVARCHAR(120)", "NOT NULL", "Tên hiển thị tiếng Việt của phân hệ"),
        ("4", "NameEn", "NVARCHAR(120)", "NOT NULL", "Tên tiếng Anh chuẩn hóa của phân hệ"),
        ("5", "ModuleGroup", "NVARCHAR(60)", "NOT NULL", "Nhóm phân hệ (Điều hành, AI, Sản phẩm, Kinh doanh, Hậu mãi, Hệ thống)"),
    ]),
    ("RolePermissions", "Ma trận Phân quyền động RBAC 2 cấp độ (18 Phân hệ × 6 Vai trò)", [
        ("1", "RoleId", "INT", "PK, FK -> Roles(RoleId) CASCADE", "Mã vai trò được cấp quyền truy cập"),
        ("2", "FeatureId", "INT", "PK, FK -> Features(FeatureId) CASCADE", "Mã phân hệ nghiệp vụ áp dụng quyền"),
        ("3", "CanView", "BIT", "NOT NULL, DEFAULT 1", "Quyền Xem dữ liệu (chế độ Chỉ xem nếu CanEdit = 0)"),
        ("4", "CanEdit", "BIT", "NOT NULL, DEFAULT 0", "Quyền Thêm/Sửa/Xóa/Phê duyệt trên phân hệ"),
    ]),
    ("Employees", "Tài khoản Nhân sự, Cố vấn và Quản trị viên Doanh nghiệp", [
        ("1", "EmployeeId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh nhân sự"),
        ("2", "EmployeeCode", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã nhân viên công vụ (EMP001..EMP006)"),
        ("3", "FullName", "NVARCHAR(120)", "NOT NULL", "Họ và tên đầy đủ của nhân sự"),
        ("4", "Gender", "NVARCHAR(10)", "NOT NULL, DEFAULT N'Nam'", "Giới tính nhân sự"),
        ("5", "Phone", "VARCHAR(20)", "NOT NULL", "Số điện thoại liên hệ công việc"),
        ("6", "Email", "VARCHAR(120)", "NOT NULL, UNIQUE", "Email công vụ dùng đăng nhập hệ thống"),
        ("7", "PasswordHash", "NVARCHAR(256)", "NOT NULL", "Chuỗi băm mật khẩu SHA-256 kèm salt"),
        ("8", "HireDate", "DATE", "NOT NULL, DEFAULT GETDATE()", "Ngày chính thức vào làm việc"),
        ("9", "ShowroomId", "INT", "NOT NULL, FK -> Showrooms(ShowroomId)", "Chi nhánh Showroom công tác"),
        ("10", "DepartmentId", "INT", "NOT NULL, FK -> Departments(DepartmentId)", "Phòng ban trực thuộc"),
        ("11", "RoleId", "INT", "NOT NULL, FK -> Roles(RoleId)", "Chức danh quyết định quyền RBAC và lương/hoa hồng"),
        ("12", "SalesTargetMonthly", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Chỉ tiêu doanh số khoán hàng tháng (VNĐ)"),
        ("13", "IsActive", "BIT", "NOT NULL, DEFAULT 1", "Trạng thái kích hoạt (0 = tạm khóa tài khoản)"),
    ]),
    ("Attendances", "Quản lý Chấm công vào/ra ca của nhân sự", [
        ("1", "AttendanceId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã bản ghi chấm công"),
        ("2", "EmployeeId", "INT", "NOT NULL, FK -> Employees(EmployeeId)", "Nhân viên thực hiện chấm công"),
        ("3", "WorkDate", "DATE", "NOT NULL, UQ(EmployeeId, WorkDate)", "Ngày làm việc (mỗi nhân sự 1 bản ghi/ngày)"),
        ("4", "CheckInTime", "DATETIME2", "NULL", "Thời điểm chấm công vào ca"),
        ("5", "CheckOutTime", "DATETIME2", "NULL", "Thời điểm chấm công kết thúc ca"),
        ("6", "WorkedHours", "DECIMAL(6,2)", "NOT NULL, DEFAULT 0", "Tổng số giờ làm việc thực tế trong ngày"),
        ("7", "Status", "VARCHAR(20)", "NOT NULL, CHECK(OnTime|Late|Absent|Leave)", "Trạng thái chuyên cần trong ngày"),
        ("8", "Note", "NVARCHAR(250)", "NULL", "Ghi chú giải trình đi muộn/nghỉ phép"),
    ]),
    ("Brands", "Danh mục 4 Thương hiệu ô tô đối tác phân phối", [
        ("1", "BrandId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh thương hiệu"),
        ("2", "Code", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã thương hiệu (AETHER, VALKYR, AURELIA, CORSA)"),
        ("3", "Name", "NVARCHAR(80)", "NOT NULL", "Tên thương hiệu ô tô"),
        ("4", "Country", "NVARCHAR(60)", "NOT NULL", "Quốc gia xuất xứ hãng xe"),
        ("5", "Segment", "NVARCHAR(50)", "NOT NULL", "Phân khúc định vị (Luxury, Flagship EV, Performance)"),
        ("6", "Tagline", "NVARCHAR(200)", "NULL", "Khẩu hiệu nhận diện thương hiệu"),
    ]),
    ("VehicleCategories", "Phân khúc và dòng dáng xe (SUV Điện, Sedan GT, PHEV, Coupe V8)", [
        ("1", "CategoryId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh phân khúc xe"),
        ("2", "Code", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã kỹ thuật phân khúc (EV_SUV, EV_SEDAN, HYBRID_SUV, ICE_COUPE)"),
        ("3", "NameVi", "NVARCHAR(100)", "NOT NULL", "Tên phân khúc tiếng Việt"),
        ("4", "NameEn", "NVARCHAR(100)", "NOT NULL", "Tên phân khúc tiếng Anh"),
    ]),
    ("VehicleModels", "Danh mục 8 Dòng xe Flagship (EV, Hybrid PHEV và Xe Xăng)", [
        ("1", "ModelId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh mẫu xe"),
        ("2", "ModelCode", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã dòng xe duy nhất (AV-EV900...)"),
        ("3", "Name", "NVARCHAR(140)", "NOT NULL", "Tên thương mại đầy đủ của mẫu xe"),
        ("4", "BrandId", "INT", "NOT NULL, FK -> Brands(BrandId)", "Thương hiệu sản xuất mẫu xe"),
        ("5", "CategoryId", "INT", "NOT NULL, FK -> VehicleCategories(CategoryId)", "Phân khúc/dòng dáng xe"),
        ("6", "FuelType", "VARCHAR(20)", "NOT NULL, CHECK(EV|Hybrid|Petrol)", "Loại động cơ quyết định lệ phí trước bạ và TCO"),
        ("7", "BasePrice", "DECIMAL(18,2)", "NOT NULL, CHECK(BasePrice > 0)", "Giá bán lẻ niêm yết tiêu chuẩn (VNĐ)"),
        ("8", "Horsepower", "INT", "NOT NULL", "Công suất cực đại (Mã lực – HP)"),
        ("9", "TorqueNm", "INT", "NOT NULL, DEFAULT 400", "Mô-men xoắn cực đại (Nm)"),
        ("10", "ZeroToHundredSec", "DECIMAL(4,1)", "NOT NULL", "Thời gian tăng tốc từ 0 đến 100 km/h (giây)"),
        ("11", "RangeKm", "INT", "NOT NULL", "Tầm hoạt động sau 1 lần sạc đầy/bình xăng (km)"),
        ("12", "BatteryKwh", "DECIMAL(6,1)", "NULL", "Dung lượng bộ pin cao áp đối với EV/Hybrid (kWh)"),
        ("13", "FastChargeMins", "INT", "NULL", "Thời gian sạc nhanh DC từ 10% lên 80% (phút)"),
        ("14", "FuelConsumptionLPer100Km", "DECIMAL(5,2)", "NULL", "Mức tiêu hao nhiên liệu xăng (Lít/100km)"),
        ("15", "EnergyConsumptionKwhPer100Km", "DECIMAL(5,2)", "NULL", "Mức tiêu thụ điện năng (kWh/100km)"),
        ("16", "Seats", "INT", "NOT NULL, DEFAULT 5", "Số chỗ ngồi thiết kế"),
        ("17", "Drivetrain", "VARCHAR(40)", "NOT NULL, DEFAULT 'AWD'", "Hệ dẫn động (AWD, RWD, FWD)"),
        ("18", "Transmission", "NVARCHAR(60)", "NOT NULL, DEFAULT N'1 cấp điện tử'", "Loại hộp số trang bị"),
        ("19", "WarrantyYears", "INT", "NOT NULL, DEFAULT 5", "Số năm bảo hành tiêu chuẩn chính hãng"),
        ("20", "ImageUrl", "NVARCHAR(300)", "NOT NULL", "Đường dẫn ảnh minh họa đại diện mẫu xe"),
        ("21", "HeroTagline", "NVARCHAR(220)", "NULL", "Khẩu hiệu trình diễn trên màn hình trang chủ"),
        ("22", "Description", "NVARCHAR(1000)", "NULL", "Mô tả chi tiết thiết kế và công nghệ an toàn"),
        ("23", "IsFeatured", "BIT", "NOT NULL, DEFAULT 0", "Cờ đánh dấu mẫu xe nổi bật trên Hero banner"),
        ("24", "IsActive", "BIT", "NOT NULL, DEFAULT 1", "Trạng thái đang kinh doanh hay ngừng phân phối"),
    ]),
    ("VehicleTrimsAndColors", "Tùy chọn Cấu hình Bespoke (Màu sơn, Nội thất, Mâm, Gói công nghệ)", [
        ("1", "TrimOptionId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã tùy chọn cá nhân hóa"),
        ("2", "ModelId", "INT", "NOT NULL, FK -> VehicleModels CASCADE", "Mẫu xe áp dụng tùy chọn cấu hình"),
        ("3", "OptionType", "VARCHAR(20)", "NOT NULL, CHECK(Color|Interior|Wheel|TechPackage)", "Nhóm hạng mục tùy chọn"),
        ("4", "OptionName", "NVARCHAR(100)", "NOT NULL", "Tên tùy chọn hiển thị cho khách hàng"),
        ("5", "ColorHex", "VARCHAR(20)", "NULL", "Mã màu Hex hiển thị trực quan cho màu sơn/nội thất"),
        ("6", "PriceDelta", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Giá cộng thêm vào tổng cấu hình xe (VNĐ)"),
    ]),
    ("VehicleInventory", "Kho xe vật lý theo Số khung VIN (DMS Inventory — 16 VIN thực tế)", [
        ("1", "InventoryId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh bản ghi xe trong kho"),
        ("2", "VinNumber", "VARCHAR(32)", "NOT NULL, UNIQUE", "Số khung VIN duy nhất toàn hệ thống"),
        ("3", "ModelId", "INT", "NOT NULL, FK -> VehicleModels(ModelId)", "Mẫu xe tương ứng của chiếc xe vật lý"),
        ("4", "ShowroomId", "INT", "NOT NULL, FK -> Showrooms(ShowroomId)", "Chi nhánh Showroom đang lưu kho/trưng bày"),
        ("5", "ExteriorColor", "NVARCHAR(60)", "NOT NULL", "Màu sơn ngoại thất thực tế của số VIN"),
        ("6", "InteriorTrim", "NVARCHAR(80)", "NOT NULL", "Chất liệu và tông màu nội thất thực tế"),
        ("7", "ManufactureYear", "INT", "NOT NULL, DEFAULT 2026", "Năm sản xuất của chiếc xe"),
        ("8", "CostPrice", "DECIMAL(18,2)", "NOT NULL", "Giá vốn nhập kho (ẩn hoàn toàn đối với vai trò Sales)"),
        ("9", "SellingPrice", "DECIMAL(18,2)", "NOT NULL", "Giá bán lẻ niêm yết của chiếc xe vật lý"),
        ("10", "Status", "VARCHAR(25)", "NOT NULL, CHECK(ShowroomDisplay|InStock|TestDriveFleet|Reserved|Sold)", "Trạng thái luân chuyển xe trong kho VIN"),
        ("11", "OdometerKm", "INT", "NOT NULL, DEFAULT 0", "Số km đã di chuyển thực tế (0 km đối với xe mới)"),
        ("12", "BatterySoHPercent", "DECIMAL(5,2)", "NULL", "Chỉ số sức khỏe pin cao áp (%) đối với EV/Hybrid"),
        ("13", "ArrivedDate", "DATE", "NOT NULL, DEFAULT GETDATE()", "Ngày nhập kho làm cơ sở sắp xếp ưu tiên xuất FIFO"),
    ]),
    ("Customers", "Hồ sơ Khách hàng Thành viên và Hạng thẻ VIP", [
        ("1", "CustomerId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh khách hàng"),
        ("2", "CustomerCode", "VARCHAR(20)", "NOT NULL, UNIQUE", "Mã khách hàng thành viên (KH0001...)"),
        ("3", "FullName", "NVARCHAR(120)", "NOT NULL", "Họ và tên khách hàng"),
        ("4", "Phone", "VARCHAR(20)", "NOT NULL", "Số điện thoại liên hệ chính"),
        ("5", "Email", "VARCHAR(120)", "NOT NULL, UNIQUE", "Email đăng nhập tài khoản khách hàng"),
        ("6", "City", "NVARCHAR(80)", "NULL", "Tỉnh/Thành phố cư trú phục vụ ước tính thuế biển số"),
        ("7", "PasswordHash", "NVARCHAR(256)", "NOT NULL", "Chuỗi băm mật khẩu SHA-256"),
        ("8", "VipTier", "VARCHAR(20)", "NOT NULL, CHECK(Silver|Gold|Platinum)", "Hạng thẻ thành viên VIP hưởng trọng số SLA"),
        ("9", "LoyaltyPoints", "INT", "NOT NULL, DEFAULT 0", "Điểm tích lũy dùng nâng hạng thẻ tự động"),
        ("10", "PreferredFuelType", "VARCHAR(20)", "NULL", "Nhu cầu động cơ ưa thích (EV/Hybrid/Petrol)"),
        ("11", "RegisteredAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm đăng ký tài khoản thành viên"),
        ("12", "IsActive", "BIT", "NOT NULL, DEFAULT 1", "Trạng thái kích hoạt tài khoản khách hàng"),
    ]),
    ("SalesLeads", "Phễu CRM Khách hàng Tiềm năng tích hợp Auto-Priority và SLA", [
        ("1", "LeadId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh hồ sơ khách hàng tiềm năng"),
        ("2", "LeadCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Mã hồ sơ CRM duy nhất (LD-2026-001...)"),
        ("3", "CustomerId", "INT", "NULL, FK -> Customers(CustomerId)", "Liên kết khách thành viên (NULL với khách vãng lai chưa đăng ký)"),
        ("4", "FullName", "NVARCHAR(120)", "NOT NULL", "Họ tên người liên hệ lưu vết tại thời điểm phát sinh Lead"),
        ("5", "Phone", "VARCHAR(20)", "NOT NULL", "Số điện thoại liên hệ tư vấn trực tiếp"),
        ("6", "Email", "VARCHAR(120)", "NULL", "Email nhận báo giá của khách tiềm năng"),
        ("7", "InterestedModelId", "INT", "NULL, FK -> VehicleModels(ModelId)", "Mẫu xe khách hàng đang quan tâm"),
        ("8", "AssignedSalesId", "INT", "NULL, FK -> Employees(EmployeeId)", "Chuyên viên Sales được phân bổ qua Auto-Dispatch"),
        ("9", "SourceChannel", "VARCHAR(30)", "NOT NULL, CHECK(WebShowroom|MobileApp|AiCopilot|WalkIn|Hotline)", "Kênh nguồn phát sinh nhu cầu khách hàng"),
        ("10", "Stage", "VARCHAR(30)", "NOT NULL, CHECK(New|Contacted|TestDriveScheduled|Negotiating|Won|Lost)", "Giai đoạn xử lý trong phễu bán hàng CRM"),
        ("11", "BudgetMax", "DECIMAL(18,2)", "NULL", "Ngân sách dự kiến tối đa của khách hàng (VNĐ)"),
        ("12", "PriorityScore", "INT", "NOT NULL, CHECK(0..100), DEFAULT 55", "Điểm ưu tiên tự động do Bộ máy Auto-Priority chấm"),
        ("13", "PriorityTier", "VARCHAR(20)", "NOT NULL, CHECK(P1_CRITICAL|P2_HIGH|P3_STANDARD|P4_NURTURE)", "Tầng ưu tiên quyết định thời hạn cam kết SLA"),
        ("14", "AutoPriorityReason", "NVARCHAR(350)", "NULL", "Chuỗi diễn giải minh bạch các trọng số đã cộng điểm"),
        ("15", "SlaDueAt", "DATETIME2", "NULL", "Mốc thời hạn tối đa phải phản hồi khách hàng"),
        ("16", "Notes", "NVARCHAR(500)", "NULL", "Ghi chú chi tiết quá trình tư vấn của Sales"),
        ("17", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm khởi tạo hồ sơ Lead"),
        ("18", "UpdatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm cập nhật trạng thái gần nhất"),
    ]),
    ("TestDriveBookings", "Lịch hẹn Lái thử Riêng tư tại Showroom kèm Mã QR Check-in", [
        ("1", "BookingId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh lịch hẹn lái thử"),
        ("2", "BookingCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Mã lịch hẹn (TD-2026-xxx)"),
        ("3", "CustomerId", "INT", "NOT NULL, FK -> Customers(CustomerId)", "Khách hàng đăng ký trải nghiệm lái thử"),
        ("4", "ModelId", "INT", "NOT NULL, FK -> VehicleModels(ModelId)", "Mẫu xe điện/xăng đăng ký lái thử"),
        ("5", "ShowroomId", "INT", "NOT NULL, FK -> Showrooms(ShowroomId)", "Chi nhánh Showroom 5S đón tiếp khách"),
        ("6", "AssignedSalesId", "INT", "NULL, FK -> Employees(EmployeeId)", "Chuyên viên được phân công tiếp đón"),
        ("7", "ScheduledAt", "DATETIME2", "NOT NULL", "Ngày và khung giờ hẹn lái thử"),
        ("8", "QrCodeToken", "VARCHAR(64)", "NOT NULL, UNIQUE", "Mã chuỗi QR Pass duy nhất để quét Check-in"),
        ("9", "SourcePlatform", "VARCHAR(20)", "NOT NULL, CHECK(Web|MobileApp|Showroom)", "Kênh khởi tạo lịch hẹn lái thử"),
        ("10", "Status", "VARCHAR(20)", "NOT NULL, CHECK(Scheduled|CheckedIn|Completed|Cancelled)", "Trạng thái thực hiện lịch hẹn lái thử"),
        ("11", "CustomerRating", "INT", "NULL, CHECK(1..5)", "Điểm hài lòng của khách hàng (1 đến 5 sao)"),
        ("12", "Feedback", "NVARCHAR(400)", "NULL", "Ý kiến đóng góp sau khi trải nghiệm xe"),
        ("13", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm hệ thống ghi nhận lịch hẹn"),
    ]),
    ("TradeInRequests", "Yêu cầu Định giá và Phê duyệt Thu cũ Đổi mới (Trade-In)", [
        ("1", "TradeInId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh yêu cầu thu cũ đổi mới"),
        ("2", "RequestCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Mã hồ sơ thẩm định (TI-2026-xxx)"),
        ("3", "CustomerId", "INT", "NOT NULL, FK -> Customers(CustomerId)", "Khách hàng gửi thông tin xe cũ cần bán lại"),
        ("4", "CurrentVehicleMake", "NVARCHAR(80)", "NOT NULL", "Hãng sản xuất của chiếc xe cũ"),
        ("5", "CurrentVehicleModel", "NVARCHAR(100)", "NOT NULL", "Dòng xe/phiên bản của chiếc xe cũ"),
        ("6", "ManufactureYear", "INT", "NOT NULL", "Năm sản xuất của xe cũ"),
        ("7", "OdometerKm", "INT", "NOT NULL", "Số km đã vận hành thực tế của xe cũ"),
        ("8", "ConditionGrade", "VARCHAR(20)", "NOT NULL, CHECK(Excellent|Good|Fair)", "Phân loại tình trạng thẩm định (Xuất sắc/Tốt/Khá)"),
        ("9", "EstimatedValue", "DECIMAL(18,2)", "NOT NULL", "Giá trị thu cũ đề xuất khấu trừ vào xe mới (VNĐ)"),
        ("10", "TargetModelId", "INT", "NULL, FK -> VehicleModels(ModelId)", "Mẫu xe mới khách hàng dự định nâng cấp"),
        ("11", "Status", "VARCHAR(20)", "NOT NULL, CHECK(Pending|Approved|Applied|Rejected)", "Trạng thái phê duyệt thẩm định xe cũ"),
        ("12", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm khách gửi yêu cầu định giá"),
    ]),
    ("Promotions", "Chiến dịch Khuyến mãi và Mã Đặc quyền (Voucher)", [
        ("1", "PromotionId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh chương trình ưu đãi"),
        ("2", "Code", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã áp dụng ưu đãi (EVGREEN50, HYBRIDVIP3...)"),
        ("3", "Title", "NVARCHAR(150)", "NOT NULL", "Tên chiến dịch khuyến mãi"),
        ("4", "Description", "NVARCHAR(400)", "NULL", "Mô tả chi tiết điều kiện hưởng ưu đãi"),
        ("5", "ApplicableFuelType", "VARCHAR(20)", "NOT NULL, CHECK(All|EV|Hybrid|Petrol)", "Nhóm loại động cơ được phép áp dụng"),
        ("6", "DiscountAmount", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Số tiền chiết khấu cố định trừ trực tiếp (VNĐ)"),
        ("7", "DiscountPercent", "DECIMAL(5,2)", "NOT NULL, DEFAULT 0", "Tỷ lệ phần trăm chiết khấu trên giá xe"),
        ("8", "StartDate", "DATETIME2", "NOT NULL", "Thời điểm bắt đầu hiệu lực chương trình"),
        ("9", "EndDate", "DATETIME2", "NOT NULL", "Thời điểm kết thúc hiệu lực chương trình"),
        ("10", "IsActive", "BIT", "NOT NULL, DEFAULT 1", "Cờ kích hoạt hay tạm ngừng chiến dịch"),
    ]),
    ("VehicleOrders", "Đơn Đặt cọc Khóa số VIN, Hợp đồng A4, Trả góp và Hoa hồng Sales", [
        ("1", "OrderId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh đơn đặt cọc/hợp đồng"),
        ("2", "OrderCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Số hiệu hợp đồng pháp lý (ORD-2026-xxxx)"),
        ("3", "CustomerId", "INT", "NOT NULL, FK -> Customers(CustomerId)", "Khách hàng đứng tên hợp đồng mua xe"),
        ("4", "InventoryId", "INT", "NOT NULL, FK -> VehicleInventory(InventoryId)", "Số khung VIN vật lý bị khóa cố định cho đơn"),
        ("5", "SalesEmployeeId", "INT", "NULL, FK -> Employees(EmployeeId)", "Chuyên viên Sales chốt đơn và hưởng hoa hồng"),
        ("6", "PromotionId", "INT", "NULL, FK -> Promotions(PromotionId)", "Mã chương trình khuyến mãi được áp dụng"),
        ("7", "ConfiguredOptionsJson", "NVARCHAR(500)", "NULL", "Chuỗi JSON lưu vết các tùy chọn Bespoke đã chốt"),
        ("8", "VehicleBasePrice", "DECIMAL(18,2)", "NOT NULL", "Giá bán cơ bản của xe tại thời điểm đặt cọc"),
        ("9", "OptionsPrice", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Tổng tiền các tùy chọn màu sơn/nội thất/công nghệ"),
        ("10", "DiscountAmount", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Tổng tiền giảm giá từ khuyến mãi (VNĐ)"),
        ("11", "TradeInDeduction", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Giá trị khấu trừ từ hồ sơ thu cũ đổi mới (VNĐ)"),
        ("12", "RegistrationTax", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Lệ phí trước bạ (0% cho EV; 10%–12% cho xăng/Hybrid)"),
        ("13", "TotalOnRoadPrice", "DECIMAL(18,2)", "NOT NULL", "Tổng giá trị lăn bánh phải thanh toán (VNĐ)"),
        ("14", "DepositAmount", "DECIMAL(18,2)", "NOT NULL", "Số tiền đặt cọc giữ số khung VIN (mặc định 5%)"),
        ("15", "PaymentType", "VARCHAR(20)", "NOT NULL, CHECK(Full|Installment)", "Hình thức thanh toán trả thẳng hay vay trả góp"),
        ("16", "LoanTermMonths", "INT", "NULL", "Kỳ hạn vay ngân hàng tính bằng tháng (36–84)"),
        ("17", "InterestRatePercent", "DECIMAL(5,2)", "NULL", "Lãi suất vay tham chiếu (%/năm)"),
        ("18", "MonthlyInstallment", "DECIMAL(18,2)", "NULL", "Số tiền ước tính trả góp gốc và lãi hàng tháng"),
        ("19", "SalesCommissionAmount", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Tiền hoa hồng bán xe tự tính cho chuyên viên Sales"),
        ("20", "SourcePlatform", "VARCHAR(20)", "NOT NULL, CHECK(Web|MobileApp|Showroom)", "Kênh khách hàng khởi tạo đơn đặt cọc"),
        ("21", "Status", "VARCHAR(25)", "NOT NULL, CHECK(Deposited|ContractSigned|FinancingApproved|Delivered|Cancelled)", "Trạng thái vòng đời đơn hàng và hợp đồng"),
        ("22", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm xác nhận đặt cọc khóa số VIN"),
        ("23", "DeliveredAt", "DATETIME2", "NULL", "Thời điểm hoàn tất bàn giao xe cho khách hàng"),
        ("24", "RowVersion", "ROWVERSION", "NOT NULL", "Dấu phiên bản khóa lạc quan chống đặt trùng VIN"),
    ]),
    ("ChargingStations", "Mạng lưới Trạm Sạc Siêu nhanh EV 180kW–350kW tại Showroom", [
        ("1", "StationId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh trụ sạc nhanh EV"),
        ("2", "StationCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Mã trụ sạc (CHG-Q1-01, CHG-HN-01...)"),
        ("3", "ShowroomId", "INT", "NOT NULL, FK -> Showrooms(ShowroomId)", "Chi nhánh Showroom lắp đặt trụ sạc"),
        ("4", "Name", "NVARCHAR(100)", "NOT NULL", "Tên hiển thị vị trí trụ sạc"),
        ("5", "PowerKw", "INT", "NOT NULL, DEFAULT 180", "Công suất sạc cực đại (180kW – 350kW)"),
        ("6", "ConnectorType", "VARCHAR(30)", "NOT NULL, DEFAULT 'CCS2 DC Fast'", "Chuẩn đầu súng sạc nhanh hỗ trợ"),
        ("7", "PricePerKwh", "DECIMAL(18,2)", "NOT NULL, DEFAULT 3858", "Đơn giá điện sạc công bố (VNĐ/kWh)"),
        ("8", "Status", "VARCHAR(20)", "NOT NULL, CHECK(Available|Charging|Maintenance)", "Trạng thái vận hành hiện tại của trụ sạc"),
    ]),
    ("PartsInventory", "Kho Phụ tùng Xe Xăng và Vật tư Pin Cao áp EV", [
        ("1", "PartId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh phụ tùng/vật tư"),
        ("2", "PartCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Mã vật tư kho xưởng (PT-EV01, PT-BR01...)"),
        ("3", "Name", "NVARCHAR(140)", "NOT NULL", "Tên phụ tùng chính hãng"),
        ("4", "Category", "NVARCHAR(60)", "NOT NULL", "Nhóm vật tư (EV Battery/Charger, Engine Oil, Brakes, Tires)"),
        ("5", "ApplicableFuelType", "VARCHAR(20)", "NOT NULL, DEFAULT 'All'", "Loại động cơ tương thích (All, EV, Hybrid, Petrol)"),
        ("6", "UnitPrice", "DECIMAL(18,2)", "NOT NULL", "Đơn giá bán lẻ vật tư niêm yết (VNĐ)"),
        ("7", "StockQuantity", "INT", "NOT NULL, CHECK(StockQuantity >= 0)", "Số lượng tồn kho khả dụng hiện tại"),
        ("8", "LowStockThreshold", "INT", "NOT NULL, DEFAULT 10", "Ngưỡng tồn kho tối thiểu kích hoạt cảnh báo nhập hàng"),
    ]),
    ("ServiceAppointments", "Lệnh Bảo dưỡng Xưởng Dịch vụ 5S và Chẩn đoán Pin EV", [
        ("1", "ServiceId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh lệnh bảo dưỡng/sửa chữa"),
        ("2", "ServiceCode", "VARCHAR(25)", "NOT NULL, UNIQUE", "Mã lệnh xưởng dịch vụ 5S (SV-2026-xxx)"),
        ("3", "CustomerId", "INT", "NOT NULL, FK -> Customers(CustomerId)", "Chủ xe mang phương tiện vào bảo dưỡng"),
        ("4", "ShowroomId", "INT", "NOT NULL, FK -> Showrooms(ShowroomId)", "Chi nhánh xưởng dịch vụ 5S tiếp nhận"),
        ("5", "TechnicianId", "INT", "NULL, FK -> Employees(EmployeeId)", "Kỹ sư 5S được phân công thực hiện lệnh xưởng"),
        ("6", "VehicleName", "NVARCHAR(140)", "NOT NULL", "Tên dòng xe tiếp nhận bảo dưỡng"),
        ("7", "PlateOrVin", "VARCHAR(32)", "NOT NULL", "Biển số đăng ký hoặc số khung VIN của xe"),
        ("8", "FuelType", "VARCHAR(20)", "NOT NULL, CHECK(EV|Hybrid|Petrol)", "Loại động cơ để áp dụng quy trình 5S phù hợp"),
        ("9", "ServiceType", "NVARCHAR(100)", "NOT NULL", "Gói hạng mục bảo dưỡng/sửa chữa/kiểm tra pin"),
        ("10", "ScheduledAt", "DATETIME2", "NOT NULL", "Thời gian hẹn đưa xe vào xưởng 5S"),
        ("11", "BatteryHealthSoH", "DECIMAL(5,2)", "NULL", "Chỉ số sức khỏe pin đo thực tế (%) đối với xe EV/Hybrid"),
        ("12", "LaborCost", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Chi phí tiền công kỹ thuật viên (VNĐ)"),
        ("13", "PartsCost", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Tổng chi phí phụ tùng xuất dùng từ ServiceOrderParts"),
        ("14", "TotalCost", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Tổng giá trị quyết toán lệnh dịch vụ (VNĐ)"),
        ("15", "Status", "VARCHAR(25)", "NOT NULL, CHECK(Booked|InService|QualityCheck|Completed|Cancelled)", "Trạng thái tiến độ sửa chữa tại xưởng 5S"),
        ("16", "Notes", "NVARCHAR(400)", "NULL", "Ghi chú chẩn đoán kỹ thuật và khuyến nghị kỳ sau"),
        ("17", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm tạo lệnh dịch vụ 5S"),
    ]),
    ("ServiceOrderParts", "Chi tiết Phụ tùng xuất dùng theo Lệnh Xưởng 5S (Quan hệ N–N)", [
        ("1", "ServiceId", "INT", "PK, FK -> ServiceAppointments CASCADE", "Mã lệnh dịch vụ sử dụng phụ tùng"),
        ("2", "PartId", "INT", "PK, FK -> PartsInventory(PartId)", "Mã phụ tùng được xuất từ kho xưởng"),
        ("3", "Quantity", "INT", "NOT NULL, CHECK(Quantity > 0)", "Số lượng vật tư thực tế xuất dùng"),
        ("4", "UnitPriceSnapshot", "DECIMAL(18,2)", "NOT NULL", "Đơn giá chốt lưu vết tại thời điểm xuất kho"),
        ("5", "LineTotal", "DECIMAL(18,2)", "NOT NULL", "Thành tiền dòng vật tư (Quantity × UnitPriceSnapshot)"),
    ]),
    ("AiConversations", "Lịch sử Hội thoại AI Tư vấn và AI Hỗ trợ Quản trị", [
        ("1", "ConversationId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh lượt hội thoại AI"),
        ("2", "SessionId", "VARCHAR(64)", "NOT NULL", "Mã phiên hội thoại gom nhóm câu hỏi liên tiếp"),
        ("3", "CustomerId", "INT", "NULL, FK -> Customers(CustomerId)", "Liên kết khách hàng thành viên (NULL nếu khách vãng lai)"),
        ("4", "Channel", "VARCHAR(20)", "NOT NULL, CHECK(Web|MobileApp|ExecutiveERP)", "Kênh phát sinh hội thoại (Web, Di động hay Cổng quản trị)"),
        ("5", "UserMessage", "NVARCHAR(1000)", "NOT NULL", "Nội dung câu hỏi người dùng gửi vào"),
        ("6", "AiResponse", "NVARCHAR(MAX)", "NOT NULL", "Nội dung phân tích và tư vấn phản hồi từ AI"),
        ("7", "DetectedIntent", "VARCHAR(50)", "NULL", "Nhóm ý định nhận diện (TCO, TradeIn, Finance, Inventory...)"),
        ("8", "RecommendedModelCodes", "NVARCHAR(200)", "NULL", "Danh sách mã dòng xe AI đề xuất kèm theo"),
        ("9", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm ghi nhận lượt hội thoại"),
    ]),
    ("SystemSettings", "Bảng Cấu hình và Tham số Kinh doanh Động toàn hệ thống", [
        ("1", "SettingKey", "VARCHAR(60)", "PRIMARY KEY", "Khóa tham số cấu hình (ElectricityPricePerKwh, EvRegistrationTaxPercent...)"),
        ("2", "SettingValue", "NVARCHAR(300)", "NOT NULL", "Giá trị cấu hình hiện hành áp dụng toàn hệ thống"),
        ("3", "Description", "NVARCHAR(300)", "NOT NULL", "Mô tả ý nghĩa nghiệp vụ của tham số"),
        ("4", "UpdatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm quản trị viên cập nhật gần nhất"),
    ]),
    ("AutomationRules", "Tập Luật Tự động Chấm điểm Ưu tiên và Phân bổ Thông minh", [
        ("1", "RuleId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh quy tắc tự động"),
        ("2", "RuleCode", "VARCHAR(40)", "NOT NULL, UNIQUE", "Mã kỹ thuật quy tắc (RULE-VIP-PLATINUM, RULE-VIN-DEPOSIT...)"),
        ("3", "Name", "NVARCHAR(160)", "NOT NULL", "Tên mô tả quy tắc nghiệp vụ"),
        ("4", "Category", "VARCHAR(30)", "NOT NULL, CHECK(LeadScoring|OrderRouting|VinFifoAllocation|ServiceSla|StockAlert)", "Nhóm nghiệp vụ áp dụng quy tắc"),
        ("5", "ConditionExpression", "NVARCHAR(300)", "NOT NULL", "Biểu thức điều kiện kích hoạt luật tự động"),
        ("6", "PriorityBoost", "INT", "NOT NULL, DEFAULT 15", "Số điểm ưu tiên cộng thêm khi thỏa điều kiện"),
        ("7", "SlaMinutes", "INT", "NOT NULL, DEFAULT 30", "Thời hạn cam kết phản hồi SLA tính bằng phút"),
        ("8", "AutoAssignRoleCode", "VARCHAR(30)", "NULL", "Mã vai trò đích nhận phân bổ công việc tự động"),
        ("9", "IsActive", "BIT", "NOT NULL, DEFAULT 1", "Trạng thái bật hoặc tạm tắt quy tắc"),
        ("10", "ExecutionCount", "INT", "NOT NULL, DEFAULT 0", "Tổng số lần quy tắc đã được kích hoạt thực thi"),
        ("11", "LastExecutedAt", "DATETIME2", "NULL", "Mốc thời gian gần nhất quy tắc được kích hoạt"),
    ]),
    ("PriorityWorkQueue", "Hàng đợi Công việc Tự động Ưu tiên và Cam kết SLA Hợp nhất", [
        ("1", "WorkItemId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh tác vụ trong hàng đợi ưu tiên"),
        ("2", "WorkCode", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã công việc duy nhất (WQ-2026-001...)"),
        ("3", "SourceType", "VARCHAR(30)", "NOT NULL, CHECK(Lead|Order|TestDrive|TradeIn|Service|Inventory)", "Loại nghiệp vụ nguồn phát sinh tác vụ"),
        ("4", "SourceRefCode", "VARCHAR(30)", "NOT NULL", "Mã chứng từ nguồn liên kết (ORD-xxx, LD-xxx, TD-xxx)"),
        ("5", "Title", "NVARCHAR(200)", "NOT NULL", "Tiêu đề ngắn gọn hiển thị trên hàng đợi SLA"),
        ("6", "PriorityScore", "INT", "NOT NULL, CHECK(0..100)", "Điểm ưu tiên tự động làm tiêu chí sắp xếp giảm dần"),
        ("7", "PriorityTier", "VARCHAR(20)", "NOT NULL, CHECK(P1_CRITICAL|P2_HIGH|P3_STANDARD|P4_NURTURE)", "Cấp độ ưu tiên SLA tương ứng với thang điểm"),
        ("8", "AutoReason", "NVARCHAR(400)", "NOT NULL", "Diễn giải minh bạch lý do cộng điểm từ tập luật"),
        ("9", "AiNextAction", "NVARCHAR(400)", "NOT NULL", "Hành động xử lý tiếp theo do AI khuyến nghị"),
        ("10", "ShowroomId", "INT", "NULL, FK -> Showrooms(ShowroomId)", "Chi nhánh Showroom chịu trách nhiệm xử lý"),
        ("11", "AssignedEmployeeId", "INT", "NULL, FK -> Employees(EmployeeId)", "Nhân sự được gán cân bằng tải qua Auto-Dispatch"),
        ("12", "SlaDueAt", "DATETIME2", "NOT NULL", "Mốc hạn chót SLA cần hoàn tất xử lý"),
        ("13", "Status", "VARCHAR(20)", "NOT NULL, CHECK(Pending|InProgress|Completed|Escalated)", "Trạng thái tiến độ xử lý tác vụ"),
        ("14", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm tác vụ được đẩy vào hàng đợi"),
        ("15", "CompletedAt", "DATETIME2", "NULL", "Thời điểm nhân sự hoàn tất tác vụ"),
    ]),
    ("AiManagementInsights", "Phân tích Chiến lược và Chỉ thị Thực thi 1 Chạm từ AI Quản trị", [
        ("1", "InsightId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh chỉ thị AI hỗ trợ quản trị"),
        ("2", "InsightCode", "VARCHAR(30)", "NOT NULL, UNIQUE", "Mã chỉ thị chiến lược (AI-OPS-01..04)"),
        ("3", "Domain", "VARCHAR(30)", "NOT NULL, CHECK(Revenue|Inventory|CRM_SLA|AfterSales|StaffKPI)", "Lĩnh vực quản trị được phân tích"),
        ("4", "Severity", "VARCHAR(20)", "NOT NULL, CHECK(Critical|Opportunity|Optimization)", "Mức độ cấp thiết của khuyến nghị"),
        ("5", "Title", "NVARCHAR(200)", "NOT NULL", "Tiêu đề tóm tắt chỉ thị điều hành"),
        ("6", "ExecutiveSummary", "NVARCHAR(800)", "NOT NULL", "Nội dung phân tích số liệu sống từ cơ sở dữ liệu"),
        ("7", "RecommendedAction", "NVARCHAR(400)", "NOT NULL", "Hành động điều chỉnh cụ thể đề xuất cho lãnh đạo"),
        ("8", "ActionType", "VARCHAR(40)", "NOT NULL", "Mã lệnh thực thi tự động (AUTO_DISPATCH_VIP, AUTO_RESTOCK_PARTS...)"),
        ("9", "EstimatedImpactVnd", "DECIMAL(18,2)", "NOT NULL, DEFAULT 0", "Ước tính tác động doanh thu/chi phí (VNĐ)"),
        ("10", "ConfidencePercent", "DECIMAL(5,2)", "NOT NULL, DEFAULT 92.5", "Độ tin cậy dự báo của mô hình phân tích (%)"),
        ("11", "GeneratedByEmployeeId", "INT", "NULL, FK -> Employees(EmployeeId)", "Lãnh đạo yêu cầu phân tích hoặc phê duyệt thực thi"),
        ("12", "Status", "VARCHAR(20)", "NOT NULL, CHECK(Active|Executed|Dismissed)", "Trạng thái xử lý chỉ thị (Đang chờ/Đã thực thi/Bỏ qua)"),
        ("13", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Thời điểm AI khởi tạo chỉ thị"),
        ("14", "ExecutedAt", "DATETIME2", "NULL", "Thời điểm lãnh đạo phê duyệt kích hoạt thực thi"),
    ]),
    ("SystemAuditLogs", "Nhật ký Kiểm toán Bảo mật và Lịch sử Thao tác Phân quyền", [
        ("1", "AuditId", "INT IDENTITY(1,1)", "PRIMARY KEY", "Mã định danh bản ghi kiểm toán bất biến"),
        ("2", "EmployeeId", "INT", "NULL, FK -> Employees(EmployeeId)", "Nhân sự/Admin thực hiện thao tác (NULL nếu là khách)"),
        ("3", "CustomerId", "INT", "NULL, FK -> Customers(CustomerId)", "Khách hàng thực hiện giao dịch (NULL nếu là nội bộ)"),
        ("4", "ActorName", "NVARCHAR(120)", "NOT NULL", "Họ tên người thao tác lưu vết tại thời điểm phát sinh"),
        ("5", "ActorRole", "VARCHAR(50)", "NOT NULL", "Chức danh/vai trò tại thời điểm ghi nhật ký"),
        ("6", "ActionCode", "VARCHAR(50)", "NOT NULL", "Mã hành động (UPDATE_RBAC_PERMISSION, CREATE_STAFF...)"),
        ("7", "ModuleCode", "VARCHAR(50)", "NOT NULL", "Mã phân hệ nghiệp vụ bị tác động"),
        ("8", "TargetRef", "VARCHAR(80)", "NULL", "Mã định danh bản ghi đích bị thay đổi"),
        ("9", "Summary", "NVARCHAR(400)", "NOT NULL", "Mô tả chi tiết nội dung thay đổi dữ liệu"),
        ("10", "Channel", "VARCHAR(25)", "NOT NULL, DEFAULT 'WebERP'", "Kênh phát sinh thao tác kiểm toán"),
        ("11", "CreatedAt", "DATETIME2", "NOT NULL, DEFAULT GETDATE()", "Dấu thời gian chính xác của sự kiện kiểm toán"),
    ]),
]


def _add_relational_schema_line(doc, tbl_name: str, cols_spec: list):
    """Render 1 formal relational schema line: TABLE (PK_underlined, Attr, FK_italic)
    matching Vietnamese University Database standards (PK underlined, FK italic)."""
    from docx.shared import Pt, RGBColor, Cm
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.left_indent = Cm(0.55)
    p.paragraph_format.first_line_indent = Cm(-0.35)
    p.paragraph_format.space_before = Pt(1.0)
    p.paragraph_format.space_after = Pt(2.0)
    p.paragraph_format.line_spacing = 1.22

    rn = p.add_run(f"{tbl_name} (")
    rn.bold = True; rn.font.name = "Times New Roman"; rn.font.size = Pt(11.5)
    rn.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    for i, (_stt, col_name, _dtype, constraint, _desc) in enumerate(cols_spec):
        if i > 0:
            rc = p.add_run(", ")
            rc.font.name = "Times New Roman"; rc.font.size = Pt(11.5); rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        is_pk = ("PRIMARY KEY" in constraint) or constraint.startswith("PK")
        is_fk = ("FK ->" in constraint) or ("FK," in constraint)
        r = p.add_run(col_name)
        r.font.name = "Times New Roman"; r.font.size = Pt(11.5); r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
        if is_pk:
            r.underline = True
        if is_fk:
            r.italic = True

    rend = p.add_run(")")
    rend.bold = True; rend.font.name = "Times New Roman"; rend.font.size = Pt(11.5)
    rend.font.color.rgb = RGBColor(0x00, 0x00, 0x00)


def build_ch2_4(doc, part: str = "full"):
    add_h2(doc, "2.4. Thiết kế cơ sở dữ liệu (28 Bảng chuẩn 3NF)", "sec_2_4", page_break_before=True)

    add_h3(doc, "2.4.1. Chuyển đổi mô hình thực thể – liên kết sang mô hình dữ liệu quan hệ", "sec_2_4_1")
    add_para(doc, "Áp dụng bộ quy tắc chuyển đổi chuẩn từ học liệu Cơ sở Dữ liệu của Trường CNTT&TT (ĐH Bách Khoa Hà Nội) và Trường ĐH Công nghệ (ĐHQG Hà Nội) [9, 10]: (1) Mỗi kiểu thực thể mạnh trong ERD mức quan niệm (Hình 2.9) chuyển thành một lược đồ quan hệ giữ nguyên khóa chính (PK); (2) Với mỗi mối liên kết 1–N, bổ sung khóa chính của phía (1) làm khóa ngoại (FK) sang phía (N) — tổng cộng 36 khóa ngoại tường minh trên toàn hệ thống như tổng hợp tại Bảng 2.17; (3) Với hai mối liên kết N–N giữa Roles với Features và giữa ServiceAppointments với PartsInventory, tách thành hai bảng quan hệ trung gian có khóa chính tổ hợp là RolePermissions và ServiceOrderParts.", citations=[9, 10])
    add_table(doc, ["Nhóm phân hệ", "Mối liên kết chuyển đổi", "Cách ánh xạ khóa ngoại (Tổng 36 FK)"], [
        ["1. Tổ chức & RBAC (8 bảng)", "Showrooms / Depts / Roles — Employees (1–N)\nRoles ↔ Features (N–N); Employees — Attendances/Audit", "Employees(ShowroomId, DepartmentId, RoleId); RolePermissions(RoleId, FeatureId) CASCADE; Attendances(EmployeeId); SystemAuditLogs(EmployeeId, CustomerId NULL)"],
        ["2. Xe & Kho VIN (5 bảng)", "Brands / Categories — VehicleModels (1–N)\nVehicleModels — Trims / Inventory; Showrooms — Inventory", "VehicleModels(BrandId, CategoryId); VehicleTrimsAndColors(ModelId) CASCADE; VehicleInventory(ModelId, ShowroomId)"],
        ["3. Khách hàng & Bán hàng (6 bảng)", "Customers — Leads / TestDrives / TradeIns / Orders (1–N)\nModels / Showrooms / Employees / Inventory / Promos", "SalesLeads(CustomerId NULL, InterestedModelId, AssignedSalesId); TestDriveBookings(4 FK); TradeInRequests(CustomerId, TargetModelId); VehicleOrders(CustomerId, InventoryId, SalesEmployeeId, PromotionId)"],
        ["4. Xưởng 5S & Sạc EV (4 bảng)", "Showrooms — ChargingStations / ServiceAppointments\nServiceAppointments ↔ PartsInventory (N–N)", "ChargingStations(ShowroomId); ServiceAppointments(CustomerId, ShowroomId, TechnicianId); ServiceOrderParts(ServiceId, PartId) CASCADE"],
        ["5. Auto-Priority & AI (5 bảng)", "Showrooms / Employees — PriorityWorkQueue (1–N)\nEmployees — AiInsights; Customers — AiConversations", "PriorityWorkQueue(ShowroomId, AssignedEmployeeId); AiManagementInsights(GeneratedByEmployeeId); AiConversations(CustomerId NULL)"],
    ], "Bảng 2.17: Kết quả Chuyển đổi các Liên kết ERD sang Khóa ngoại (36 FK)", "tbl_er_to_fk", [1.35, 2.25, 2.60], compact=True)
    add_para(doc, "Kết quả chuyển đổi đầy đủ 28 lược đồ quan hệ chuẩn 3NF được trình bày theo đúng quy ước học thuật (khóa chính gạch chân, khóa ngoại in nghiêng) [9, 10]:", citations=[9, 10])
    for tbl_name, _desc, cols_spec in ALL_28_TABLES:
        _add_relational_schema_line(doc, tbl_name, cols_spec)

    add_h3(doc, "2.4.2. Chuẩn hóa cơ sở dữ liệu (1NF → 2NF → 3NF)", "sec_2_4_2")
    add_para(doc, "Để loại bỏ hoàn toàn dư thừa dữ liệu và các dị thường thêm/sửa/xóa, toàn bộ 28 bảng dữ liệu của hệ thống đã được chứng minh chuẩn hóa qua ba dạng chuẩn tuần tự dựa trên lý thuyết phụ thuộc hàm (FD) theo học liệu của ĐH Công nghệ – ĐHQGHN và Khoa CNTT – ĐH Kinh tế Quốc dân [9, 11]:", citations=[9, 11])
    add_para(doc, "Mọi thuộc tính trong 28 bảng đều mang giá trị đơn nguyên (atomic), không chứa tập hợp hay thuộc tính lặp. Cụ thể: các tùy chọn màu sơn, nội thất và gói công nghệ của một mẫu xe không lưu dồn thành chuỗi ngăn cách dấu phẩy trong bảng VehicleModels mà được tách sang bảng VehicleTrimsAndColors với từng thuộc tính nguyên tử (mã tùy chọn, mã mẫu xe, nhóm tùy chọn, tên tùy chọn, mã màu và giá cộng thêm); tương tự, danh sách nhiều phụ tùng xuất dùng trong một lệnh xưởng 5S được tách thành bảng ServiceOrderParts.", "1. Chứng minh đạt Dạng chuẩn 1 (1NF): ", bullet=True)
    add_para(doc, "Mọi thuộc tính không khóa đều phụ thuộc hàm đầy đủ vào toàn bộ khóa chính (không tồn tại phụ thuộc bộ phận). Xét hai bảng có khóa chính tổ hợp: (a) Bảng RolePermissions có khóa tổ hợp (RoleId, FeatureId) xác định hai cột quyền CanView và CanEdit — cả hai cột đều không thể xác định nếu chỉ biết riêng RoleId hoặc riêng FeatureId; (b) Bảng ServiceOrderParts có khóa tổ hợp (ServiceId, PartId) xác định số lượng, đơn giá tại thời điểm xuất và thành tiền dòng, đảm bảo lưu chính xác giá vật tư cho từng lệnh xưởng.", "2. Chứng minh đạt Dạng chuẩn 2 (2NF): ", bullet=True)
    add_para(doc, "Không tồn tại phụ thuộc hàm bắc cầu (Transitive Dependency) giữa các thuộc tính không khóa. Chứng minh trên ba chuỗi phụ thuộc hàm điển hình: (a) Nếu gộp hãng xe vào kho VIN sẽ phát sinh bắc cầu từ mã kho qua mã mẫu xe đến tên hãng và quốc gia, nên hệ thống tách chuẩn hóa thành bốn bảng độc lập là Brands, VehicleCategories, VehicleModels và VehicleInventory; (b) Nếu lưu lương cơ bản và tỷ lệ hoa hồng trực tiếp trong bảng Employees sẽ phát sinh bắc cầu qua mã chức danh RoleId, nên hệ thống đưa hai thuộc tính chính sách này về bảng Roles để cập nhật một nơi áp dụng cho toàn bộ nhân sự cùng chức danh; (c) Tương tự tách thông tin chi nhánh 5S về bảng Showrooms và quy tắc chấm điểm SLA về bảng AutomationRules độc lập với hàng đợi PriorityWorkQueue. Riêng bảng SalesLeads lưu kèm họ tên, số điện thoại và email cùng khóa ngoại CustomerId cho phép NULL là chủ đích nghiệp vụ để tiếp nhận khách vãng lai chưa đăng ký tài khoản trong bảng Customers và lưu vết liên hệ tại thời điểm phát sinh cơ hội bán hàng.", "3. Chứng minh đạt Dạng chuẩn 3 (3NF): ", bullet=True)

    add_h3(doc, "2.4.3. Sơ đồ cơ sở dữ liệu vật lý & Kiến trúc 3 tầng logic", "sec_2_4_3")
    add_para(doc, "Từ kết quả chuyển đổi và chuẩn hóa 3NF tại Mục 2.4.1–2.4.2, toàn bộ 28 bảng dữ liệu với đầy đủ kiểu dữ liệu SQL, khóa chính (PK), khóa duy nhất (UQ), 36 khóa ngoại (FK) theo ký hiệu chân quạ chuẩn Crow's Foot (|——<) cùng 2 Views và 1 Stored Procedure được trực quan hóa trên trang khổ ngang A4 (Landscape A4) tại Hình 2.20 nhằm bảo đảm độ rõ nét tối đa của từng tên cột và đường liên kết (đồng bộ 100% với file gốc Draw.io tại docs/diagrams/01_ERD_Full_Web_Management_28_Tables.drawio). Cơ sở dữ liệu AutoVerseDB này được đặt tại Tầng Dữ liệu trong mô hình Kiến trúc Thiết kế 3 Tầng Logic tại Hình 2.21 để bảo đảm tính độc lập dữ liệu, kiểm soát phân quyền và khả năng mở rộng lâu dài cho Showroom.", citations=[8, 10, 17])

    # Dedicated Landscape A4 page for crisp, legible 28-Table Physical Relational Schema!
    add_landscape_figure_page(
        doc,
        "fig_03_full_erd_28_tables_structure.png",
        "Hình 2.20: Sơ đồ Lược đồ Cơ sở dữ liệu Quan hệ Vật lý Toàn bộ 28 Bảng (Chuẩn 3NF – Khổ ngang A4)",
        "Tác giả thiết kế và đồng bộ 100% với database/01_schema.sql & file Draw.io (36 FK)",
        "fig_erd28",
        width_inches=8.90,
        cite_ref=10
    )

    add_figure(
        doc,
        "fig_05_system_architecture_codemap.png",
        "Hình 2.21: Mô hình Kiến trúc Thiết kế 3 Tầng Logic của Hệ thống Quản lý Showroom",
        "Tác giả thiết kế mô hình kiến trúc tổng thể 3 tầng",
        "fig_arch",
        width_inches=6.15,
        cite_ref=17
    )

    if part == "a":
        return

    add_h3(doc, "2.4.4. Đặc tả cấu trúc chi tiết toàn bộ 28 bảng dữ liệu (Data Dictionary)", "sec_2_4_4")
    add_para(doc, "Dưới đây là đặc tả cấu trúc chi tiết từng bảng một theo nguyên tắc chặt chẽ 1 cột SQL = 1 dòng đặc tả riêng biệt cho toàn bộ 28 bảng (tổng cộng 293 thuộc tính) trong cơ sở dữ liệu AutoVerseDB (Bảng 2.18 đến Bảng 2.45), khớp 100% với tệp định nghĩa cơ sở dữ liệu database/01_schema.sql.")

    for idx, (tbl_name, desc, cols) in enumerate(ALL_28_TABLES, start=1):
        tbl_num = 17 + idx  # Bang 2.18 .. Bang 2.45
        # Let keep_with_next flow naturally (no forced empty page_break paragraphs -> eliminates sparse half-empty pages!)
        add_h4(doc, f"2.4.4.{idx}. Bảng {tbl_name} — {desc}")
        add_table(
            doc,
            ["STT", "Tên thuộc tính", "Kiểu dữ liệu", "Ràng buộc", "Ý nghĩa / Ghi chú"],
            cols,
            f"Bảng 2.{tbl_num}: Đặc tả cấu trúc bảng {tbl_name} — {desc}",
            f"tbl_dd_{idx:02d}",
            [0.40, 1.48, 1.08, 1.46, 1.78],
            compact=True
        )

    add_h3(doc, "2.4.5. Các ràng buộc toàn vẹn dữ liệu, Views & Stored Procedure", "sec_2_4_5")
    add_para(doc, "Toàn vẹn dữ liệu của 28 bảng được bảo vệ chặt chẽ ở tầng cơ sở dữ liệu quan hệ theo nguyên tắc thiết kế CSDL của ĐH Bách Khoa Hà Nội và ĐH Kinh tế Quốc dân [10, 11] thông qua 4 nhóm cơ chế chính:", citations=[10, 11])
    add_para(doc, "Toàn bộ 28 khóa chính (IDENTITY/Composite) và chính xác 36 khóa ngoại FOREIGN KEY (đồng bộ hoàn toàn giữa kịch bản SQL, Hình 2.20 và tệp thiết kế Draw.io) bảo đảm không phát sinh bản ghi mồ côi khi xóa hoặc cập nhật; áp dụng cơ chế ON DELETE CASCADE có kiểm soát trên RolePermissions, VehicleTrimsAndColors và ServiceOrderParts, đồng thời cấm xóa (RESTRICT/NO ACTION) đối với các bảng phát sinh chứng từ tài chính như VehicleOrders và VehicleInventory.", "Toàn vẹn thực thể & tham chiếu (28 PK / 36 FK): ", bullet=True)
    add_para(doc, "Các ràng buộc UNIQUE ngăn trùng lặp địa chỉ Email, mã nhân viên (EmployeeCode), mã khách hàng (CustomerCode), số khung xe (VinNumber), mã kiểm tra lái thử (QrCodeToken), mã hợp đồng (OrderCode) và cặp chấm công theo ngày; các ràng buộc CHECK kiểm soát nghiêm ngặt miền giá trị hợp lệ (loại nhiên liệu chỉ nhận EV, Hybrid hoặc Petrol; điểm ưu tiên nằm trong khoảng 0 đến 100; giá bán dương; tồn kho không âm; số lượng xuất lớn hơn 0 và đánh giá từ 1 đến 5 sao).", "Toàn vẹn miền giá trị và duy nhất (CHECK, UNIQUE): ", bullet=True)
    add_para(doc, "Cột RowVersion (ROWVERSION) trên bảng VehicleOrders kết hợp giao dịch ACID hỗ trợ cơ chế khóa lạc quan, ngăn chặn triệt để tình huống 2 khách hàng đặt cọc đồng thời cùng 1 số khung VIN.", "Kiểm soát tranh chấp đồng thời (Optimistic Concurrency): ", bullet=True)
    add_para(doc, "Thiết kế 2 khung nhìn tổng hợp (vw_SalesByFuelType tổng hợp doanh thu và biên lợi nhuận theo ba nhóm xe Điện, Hybrid và Xăng; vw_EmployeePayrollCommission tự động cộng lương cơ bản và hoa hồng theo chức danh) cùng 1 thủ tục lưu trữ (sp_UpgradeCustomerVipTier) tự động nâng hạng thẻ Silver → Gold → Platinum ngay khi khách tích lũy đủ điểm.", "Views thống kê và Stored Procedure: ", bullet=True)
