-- =============================================================================
-- AUTOVERSE ENTERPRISE - DỮ LIỆU MẪU QUY MÔ DOANH NGHIỆP (SEED DATA)
-- Mật khẩu chung cho tất cả tài khoản demo: "123456"
-- =============================================================================

USE AutoVerseDB;
GO

DECLARE @DefaultHash NVARCHAR(256) = LOWER(CONVERT(VARCHAR(64), HASHBYTES('SHA2_256', CAST('AutoVerse2026:123456' AS VARCHAR(100))), 2));

-- 1. Showrooms
INSERT INTO dbo.Showrooms (Code, Name, City, Address, Hotline, HasEvSupercharger, HasServiceCenter) VALUES
('SR-HCM1', N'AutoVerse Flagship Quận 1',    N'TP. Hồ Chí Minh', N'88 Đồng Khởi, P. Bến Nghé, Quận 1, TP.HCM',       '1900-888-001', 1, 1),
('SR-HN1',  N'AutoVerse Flagship Tràng Tiền',N'Hà Nội',          N'24 Tràng Tiền, Q. Hoàn Kiếm, Hà Nội',             '1900-888-002', 1, 1),
('SR-TD1',  N'AutoVerse EV Hub & Xưởng 5S',  N'TP. Thủ Đức',     N'368 Xa Lộ Hà Nội, P. An Phú, TP. Thủ Đức',        '1900-888-003', 1, 1);

-- 2. Departments
INSERT INTO dbo.Departments (Code, Name, Description) VALUES
('DEPT-EXEC', N'Ban Giám Đốc & Điều Hành',     N'Chiến lược kinh doanh, quản trị hệ thống và phân quyền'),
('DEPT-SALE', N'Khối Kinh Doanh & Showroom',   N'Tư vấn xe xăng/điện, lái thử, hợp đồng và CRM'),
('DEPT-SERV', N'Xưởng Dịch Vụ & Kỹ Thuật EV',  N'Bảo dưỡng xe xăng, chẩn đoán pin EV và quản lý kho phụ tùng'),
('DEPT-FIN',  N'Tài Chính, Ngân Hàng & Nhân Sự', N'Công nợ, giải ngân trả góp, chấm công và hoa hồng bán xe'),
('DEPT-MKT',  N'Marketing, AI & Trải Nghiệm KH', N'Chiến dịch ưu đãi, dữ liệu AI Copilot và CSKH VIP');

-- 3. Roles
INSERT INTO dbo.Roles (Code, Name, IsExecutive, BaseMonthlySalary, CommissionRatePercent) VALUES
('ADMIN',      N'Giám đốc Hệ thống (CEO/Admin)', 1, 45000000, 0.00),
('DIRECTOR',   N'Giám đốc Showroom',             1, 32000000, 0.50),
('SALES',      N'Chuyên viên Tư vấn Bán hàng',   0, 14000000, 1.20),
('SERVICE_ENG',N'Kỹ sư Dịch vụ & Pin EV',        0, 18000000, 0.30),
('FINANCE_HR', N'Kế toán, Tài chính & Nhân sự',  0, 19000000, 0.00),
('MARKETING',  N'Quản trị CRM & Khuyến mãi',     0, 16000000, 0.00);

-- 4. Features (16 Chức năng Doanh nghiệp)
INSERT INTO dbo.Features (Code, NameVi, NameEn, ModuleGroup) VALUES
('BI_DASHBOARD',   N'Trung tâm Điều hành BI',         N'Executive BI Command Center', N'Điều hành'),
('VEHICLES_CAT',   N'Danh mục Mẫu xe & Cấu hình',     N'Vehicle Catalog & Trims',     N'Sản phẩm'),
('VIN_INVENTORY',  N'Kho xe theo Số khung VIN',       N'VIN Fleet Inventory',         N'Sản phẩm'),
('CRM_PIPELINE',   N'CRM & Phễu Khách tiềm năng',     N'CRM & Sales Pipeline',        N'Kinh doanh'),
('TEST_DRIVES',    N'Điều phối Lái thử & QR Pass',    N'Test Drive & QR Check-in',    N'Kinh doanh'),
('ORDERS_CONTRACT',N'Đặt cọc, Hợp đồng & Trả góp',    N'Orders, Contracts & Loans',   N'Kinh doanh'),
('TRADE_IN',       N'Định giá Thu cũ Đổi mới',        N'Trade-in Valuations',         N'Kinh doanh'),
('SERVICE_CENTER', N'Xưởng Dịch vụ & Bảo dưỡng EV',   N'Service & EV Workshop',       N'Hậu mãi'),
('PARTS_STOCK',    N'Kho Phụ tùng & Pin EV',          N'Parts & EV Battery Stock',    N'Hậu mãi'),
('EV_CHARGING',    N'Mạng lưới Trạm Sạc Siêu nhanh',  N'EV Supercharger Network',     N'Hạ tầng EV'),
('CUSTOMERS_VIP',  N'Khách hàng & Hạng VIP',          N'Customers & Loyalty VIP',     N'Khách hàng'),
('PROMOTIONS',     N'Chiến dịch Khuyến mãi',          N'Promotions & Campaigns',      N'Khách hàng'),
('AI_ANALYTICS',   N'Nhật ký & Huấn luyện AI Copilot',N'AI Copilot Analytics',        N'Trí tuệ AI'),
('HR_COMMISSION',  N'Nhân sự, Chấm công & Hoa hồng',  N'HR, Payroll & Commissions',   N'Nội bộ'),
('FINANCE_REPORTS',N'Báo cáo Doanh thu & Xuất CSV',   N'Financial Reports & Export',  N'Tài chính'),
('ADMIN_SYSTEM',   N'Phân quyền RBAC, Cấu hình & Backup', N'RBAC, Settings & Backup', N'Hệ thống');

-- 5. RolePermissions
INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1 FROM dbo.Roles r CROSS JOIN dbo.Features f WHERE r.Code = 'ADMIN';

INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1 FROM dbo.Roles r CROSS JOIN dbo.Features f WHERE r.Code = 'DIRECTOR' AND f.Code <> 'ADMIN_SYSTEM';

INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1
FROM dbo.Roles r JOIN dbo.Features f ON f.Code IN ('BI_DASHBOARD','VEHICLES_CAT','VIN_INVENTORY','CRM_PIPELINE','TEST_DRIVES','ORDERS_CONTRACT','TRADE_IN','CUSTOMERS_VIP','AI_ANALYTICS')
WHERE r.Code = 'SALES';

INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1
FROM dbo.Roles r JOIN dbo.Features f ON f.Code IN ('BI_DASHBOARD','VIN_INVENTORY','SERVICE_CENTER','PARTS_STOCK','EV_CHARGING')
WHERE r.Code = 'SERVICE_ENG';

INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1
FROM dbo.Roles r JOIN dbo.Features f ON f.Code IN ('BI_DASHBOARD','ORDERS_CONTRACT','HR_COMMISSION','FINANCE_REPORTS','CUSTOMERS_VIP')
WHERE r.Code = 'FINANCE_HR';

INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1
FROM dbo.Roles r JOIN dbo.Features f ON f.Code IN ('BI_DASHBOARD','CRM_PIPELINE','CUSTOMERS_VIP','PROMOTIONS','AI_ANALYTICS')
WHERE r.Code = 'MARKETING';

-- 6. Employees
INSERT INTO dbo.Employees (EmployeeCode, FullName, Gender, Phone, Email, PasswordHash, HireDate, ShowroomId, DepartmentId, RoleId, SalesTargetMonthly) VALUES
('EMP001', N'Nguyễn Văn Lộc',     N'Nam', '0909888001', 'admin@autoverse.vn',   @DefaultHash, '2024-01-05', 1, 1, 1, 0),
('EMP002', N'Trần Khánh Vy',      N'Nữ',  '0909888002', 'director@autoverse.vn',@DefaultHash, '2024-02-10', 1, 1, 2, 15000000000),
('EMP003', N'Lê Minh Tuấn',       N'Nam', '0909888003', 'sales@autoverse.vn',   @DefaultHash, '2024-04-15', 1, 2, 3, 6000000000),
('EMP004', N'Phạm Hoàng Nam',     N'Nam', '0909888004', 'service@autoverse.vn', @DefaultHash, '2024-03-20', 3, 3, 4, 0),
('EMP005', N'Đỗ Thanh Huyền',     N'Nữ',  '0909888005', 'finance@autoverse.vn', @DefaultHash, '2024-02-01', 1, 4, 5, 0),
('EMP006', N'Võ Ngọc Anh',        N'Nữ',  '0909888006', 'marketing@autoverse.vn',@DefaultHash,'2024-05-01', 1, 5, 6, 0);

-- 7. Attendances
INSERT INTO dbo.Attendances (EmployeeId, WorkDate, CheckInTime, CheckOutTime, WorkedHours, Status, Note) VALUES
(2, CAST(DATEADD(DAY, -1, GETDATE()) AS DATE), DATEADD(HOUR, 8, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), DATEADD(HOUR, 17, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), 8.5, 'OnTime', N'Họp giao ban đầu tuần'),
(3, CAST(DATEADD(DAY, -1, GETDATE()) AS DATE), DATEADD(HOUR, 8, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), DATEADD(HOUR, 18, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), 9.5, 'OnTime', N'Bàn giao xe khách VIP'),
(4, CAST(DATEADD(DAY, -1, GETDATE()) AS DATE), DATEADD(HOUR, 8, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), DATEADD(HOUR, 17, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), 8.5, 'OnTime', N'Kiểm tra pin EV xưởng 5S'),
(3, CAST(GETDATE() AS DATE), DATEADD(HOUR, 8, CAST(CAST(GETDATE() AS DATE) AS DATETIME2)), NULL, 0, 'OnTime', N'Đang trực Showroom Q1');

-- 8. Brands
INSERT INTO dbo.Brands (Code, Name, Country, Segment, Tagline) VALUES
('AETHER',  N'Aether Motors (EV)',  N'Đức / Việt Nam', N'Flagship EV',  N'Zero Emission. Pure Horizon.'),
('VALKYR',  N'Valkyr GT (EV)',      N'Thụy Điển',      N'Performance EV', N'Electric Precision Engineering'),
('AURELIA', N'Aurelia Motors',      N'Nhật Bản / Đức', N'Luxury Hybrid', N'Mastery of Dual Power'),
('CORSA',   N'Corsa Atelier',       N'Ý',              N'Supercar ICE',  N'Born on Track. Sculpted for Road.');

-- 9. VehicleCategories
INSERT INTO dbo.VehicleCategories (Code, NameVi, NameEn) VALUES
('EV_SUV',     N'SUV Điện Hạng Sang',      N'Flagship Electric SUV'),
('EV_SEDAN',   N'Sedan Điện Hiệu Năng Cao',N'Electric GT Fastback'),
('HYBRID_SUV', N'SUV Xăng Lai Điện (PHEV)',N'Executive Hybrid SUV'),
('ICE_COUPE',  N'Coupe Xăng Thể Thao V8',  N'V8 Twin-Turbo Coupe');

-- 10. VehicleModels (6 mẫu xe Flagship: 3 Xe Điện EV, 1 Hybrid PHEV, 2 Xe Xăng ICE dùng bộ ảnh studio cao cấp)
INSERT INTO dbo.VehicleModels (
    ModelCode, Name, BrandId, CategoryId, FuelType, BasePrice, Horsepower, TorqueNm, ZeroToHundredSec,
    RangeKm, BatteryKwh, FastChargeMins, FuelConsumptionLPer100Km, EnergyConsumptionKwhPer100Km,
    Seats, Drivetrain, Transmission, WarrantyYears, ImageUrl, HeroTagline, Description, IsFeatured
) VALUES
('AV-EV900', N'Aether X9 Horizon AWD', 1, 1, 'EV', 1890000000, 536, 760, 4.1,
 620, 108.0, 24, NULL, 17.4, 7, 'Dual-Motor AWD', N'1 cấp điện tử 800V', 10, '/images/ev-suv.jpg',
 N'SUV Điện 7 chỗ đầu bảng — Sạc siêu nhanh 800V chỉ 24 phút, tự hành ADAS Level 2+',
 N'Aether X9 Horizon kết hợp khoang lái hạng thương gia 7 chỗ rộng rãi, hệ thống treo khí nén chủ động và công nghệ pin LFP thế hệ mới cho tầm hoạt động 620 km mỗi lần sạc.', 1),

('AV-GT700', N'Valkyr S7 Apex GT', 2, 2, 'EV', 1650000000, 670, 880, 3.1,
 685, 98.5, 22, NULL, 14.8, 5, 'Dual-Motor AWD', N'2 cấp hiệu năng cao', 8, '/images/ev-sedan.jpg',
 N'Sedan Điện Fastback 0–100 km/h trong 3.1 giây — Hệ số cản gió kỷ lục 0.20 Cd',
 N'Thiết kế khí động học sắc lẹm cùng màn hình OLED cong 32 inch, hệ thống âm thanh vòm 21 loa và khả năng sạc siêu nhanh 270 kW.', 1),

('AV-HYB80', N'Aurelia Sovereign 450h+ PHEV', 3, 3, 'Hybrid', 2480000000, 462, 690, 4.8,
 1050, 28.4, 35, 3.80, 12.5, 5, 'E-Four AWD', N'Tự động 8 cấp Hybrid', 6, '/images/ice-suv.jpg',
 N'SUV Xăng Lai Điện đẳng cấp doanh nhân — Đi thuần điện 115 km nội đô, tổng tầm 1.050 km',
 N'Sự kết hợp hoàn hảo giữa động cơ xăng V6 3.0L tăng áp êm ái và mô-tơ điện thông minh, nội thất da Nappa thủ công và ghế massage thương gia.', 1),

('AV-V8GT', N'Corsa Veloce R8 Twin-Turbo', 4, 4, 'Petrol', 3690000000, 612, 740, 3.3,
 540, NULL, NULL, 11.40, NULL, 4, 'RWD / Active Diff', N'Ly hợp kép 8 cấp DCT', 5, '/images/ice-coupe.jpg',
 N'Coupe Xăng V8 4.0L tăng áp kép — Cảm xúc cơ khí thuần khiết & ống xả titan',
 N'Dành cho người đam mê tốc độ và âm thanh động cơ V8 nguyên bản: khung gầm nhôm-carbon siêu nhẹ, phanh gốm carbon và chế độ đường đua Track Mode.', 1),

('AV-EV500', N'Aether E5 Urban Pro', 1, 1, 'EV', 920000000, 245, 380, 6.4,
 490, 72.0, 28, NULL, 14.5, 5, 'RWD', N'1 cấp điện tử', 10, '/images/ev-suv.jpg',
 N'Crossover Điện đô thị tối ưu chi phí — Miễn 100% lệ phí trước bạ, nuôi xe chỉ 450đ/km',
 N'Lựa chọn lý tưởng cho gia đình trẻ và di chuyển hàng ngày trong thành phố: trợ lý giọng nói AI tiếng Việt, camera 360 độ 3D và cốp rộng 540 lít.', 0),

('AV-ICE60', N'Aurelia Grandeur 350 Turbo', 3, 3, 'Petrol', 1580000000, 315, 480, 6.2,
 780, NULL, NULL, 8.60, NULL, 7, 'AWD', N'Tự động 9 cấp', 5, '/images/ice-suv.jpg',
 N'SUV Xăng 7 chỗ bền bỉ đường trường — Chinh phục mọi địa hình không lo trạm sạc',
 N'Động cơ xăng 2.5L Turbo mạnh mẽ, khung gầm chắc chắn, cách âm kính 2 lớp và chi phí bảo dưỡng định kỳ hợp lý trên toàn quốc.', 0);

-- 11. VehicleTrimsAndColors (Tùy chọn cấu hình màu sơn, nội thất, mâm cho Configurator)
INSERT INTO dbo.VehicleTrimsAndColors (ModelId, OptionType, OptionName, ColorHex, PriceDelta) VALUES
-- Cho AV-EV900
(1, 'Color',    N'Liquid Titanium Silver', '#cbd5e1', 0),
(1, 'Color',    N'Obsidian Carbon Black',  '#18181b', 25000000),
(1, 'Color',    N'Arctic Glacier White',   '#f8fafc', 18000000),
(1, 'Color',    N'Aurora Deep Teal',       '#0f766e', 35000000),
(1, 'Interior', N'Da Nappa Đen Carbon',    '#1e293b', 0),
(1, 'Interior', N'Da Nappa Kem Champagne', '#e4c590', 45000000),
(1, 'TechPackage', N'Gói Tự hành ProPilot + HUD AR', '#06b6d4', 85000000),
-- Cho AV-GT700
(2, 'Color',    N'Midnight Emerald Metallic', '#064e3b', 0),
(2, 'Color',    N'Quantum Silver',            '#94a3b8', 20000000),
(2, 'Color',    N'Stealth Matte Graphite',    '#27272a', 55000000),
(2, 'Interior', N'Alcantara Đen Thể Thao',    '#111827', 0),
(2, 'TechPackage', N'Gói Pin Performance + Mâm Carbon 21"', '#10b981', 110000000),
-- Cho AV-HYB80
(3, 'Color',    N'Champagne Bronze Executive', '#b48a5a', 0),
(3, 'Color',    N'Imperial Obsidian Black',    '#09090b', 30000000),
(3, 'Interior', N'Da Semi-Aniline Nâu Cognac', '#78350f', 65000000),
-- Cho AV-V8GT
(4, 'Color',    N'Rosso Corsa Crimson',        '#991b1b', 0),
(4, 'Color',    N'Bianco Pearl',               '#f1f5f9', 40000000),
(4, 'TechPackage', N'Gói Phanh Gốm Carbon + Ống xả Titan', '#f59e0b', 240000000),
-- Cho AV-EV500 & AV-ICE60
(5, 'Color',    N'Titanium Mist',              '#94a3b8', 0),
(5, 'Color',    N'Emerald Pulse',              '#10b981', 15000000),
(6, 'Color',    N'Champagne Gold',             '#d4a373', 0),
(6, 'Color',    N'Graphite Metallic',          '#334155', 15000000);

-- 12. VehicleInventory (Kho xe vật lý theo Số khung VIN thực tế)
INSERT INTO dbo.VehicleInventory (VinNumber, ModelId, ShowroomId, ExteriorColor, InteriorTrim, ManufactureYear, CostPrice, SellingPrice, Status, OdometerKm, BatterySoHPercent) VALUES
('AVEV900VN26000001', 1, 1, N'Liquid Titanium Silver',   N'Da Nappa Kem Champagne', 2026, 1620000000, 1935000000, 'ShowroomDisplay', 12,  100.0),
('AVEV900VN26000002', 1, 1, N'Obsidian Carbon Black',    N'Da Nappa Đen Carbon',    2026, 1600000000, 1915000000, 'InStock',         5,   100.0),
('AVEV900VN26000003', 1, 3, N'Aurora Deep Teal',         N'Da Nappa Đen Carbon',    2026, 1610000000, 1925000000, 'TestDriveFleet',  840, 99.6),
('AVGT700SE26000001', 2, 1, N'Midnight Emerald Metallic',N'Alcantara Đen Thể Thao', 2026, 1410000000, 1650000000, 'ShowroomDisplay', 10,  100.0),
('AVGT700SE26000002', 2, 2, N'Stealth Matte Graphite',   N'Alcantara Đen Thể Thao', 2026, 1450000000, 1705000000, 'Sold',            15,  100.0),
('AVHYB80JP26000001', 3, 1, N'Champagne Bronze Executive',N'Da Semi-Aniline Nâu',   2026, 2120000000, 2545000000, 'ShowroomDisplay', 8,   100.0),
('AVHYB80JP26000002', 3, 2, N'Imperial Obsidian Black',  N'Da Nappa Đen',           2026, 2100000000, 2510000000, 'Sold',            18,  100.0),
('AVV8GTIT260000001', 4, 1, N'Rosso Corsa Crimson',      N'Da Thể Thao Đỏ Đen',     2026, 3150000000, 3690000000, 'ShowroomDisplay', 14,  NULL),
('AVV8GTIT260000002', 4, 1, N'Bianco Pearl',             N'Da Đen Carbon',          2026, 3190000000, 3730000000, 'Reserved',        6,   NULL),
('AVEV500VN26000001', 5, 3, N'Titanium Mist',            N'Nội thất Xám Đô thị',    2026, 780000000,  920000000,  'ShowroomDisplay', 9,   100.0),
('AVEV500VN26000002', 5, 1, N'Emerald Pulse',            N'Nội thất Đen',           2026, 790000000,  935000000,  'Sold',            11,  100.0),
('AVICE60JP26000001', 6, 3, N'Champagne Gold',           N'Da Nâu Sang Trọng',      2026, 1340000000, 1580000000, 'ShowroomDisplay', 15,  NULL);

-- 13. Customers
INSERT INTO dbo.Customers (CustomerCode, FullName, Phone, Email, City, PasswordHash, VipTier, LoyaltyPoints, PreferredFuelType) VALUES
('KH0001', N'Nguyễn Hoàng Minh',  '0912345678', 'customer@autoverse.vn',  N'TP. Hồ Chí Minh', @DefaultHash, 'Platinum', 18500, 'EV'),
('KH0002', N'Trần Thị Thu Hà',    '0988112233', 'ha.tran@enterprise.vn',  N'Hà Nội',          @DefaultHash, 'Gold',     9200,  'Hybrid'),
('KH0003', N'Phạm Quốc Đại',      '0903556677', 'dai.pham@capital.vn',    N'TP. Hồ Chí Minh', @DefaultHash, 'Platinum', 24000, 'Petrol'),
('KH0004', N'Lý Gia Hân',         '0938998877', 'han.ly@techcorp.vn',     N'TP. Thủ Đức',     @DefaultHash, 'Silver',   2100,  'EV');

-- 14. SalesLeads (CRM Pipeline)
INSERT INTO dbo.SalesLeads (LeadCode, CustomerId, FullName, Phone, Email, InterestedModelId, AssignedSalesId, SourceChannel, Stage, BudgetMax, Notes) VALUES
('LD-2026-001', 1, N'Nguyễn Hoàng Minh', '0912345678', 'customer@autoverse.vn', 1, 3, 'AiCopilot',   'Negotiating',        2100000000, N'Khách đã so sánh TCO xe điện X9 vs xe xăng, rất hài lòng chi phí sạc'),
('LD-2026-002', 2, N'Trần Thị Thu Hà',   '0988112233', 'ha.tran@enterprise.vn', 3, 3, 'WebShowroom', 'Won',                2600000000, N'Đã ký hợp đồng & nhận xe Aurelia 450h+'),
('LD-2026-003', 3, N'Phạm Quốc Đại',     '0903556677', 'dai.pham@capital.vn',   4, 2, 'MobileApp',   'Negotiating',        4000000000, N'Đã đặt cọc giữ VIN Corsa Veloce R8 màu trắng'),
('LD-2026-004', 4, N'Lý Gia Hân',        '0938998877', 'han.ly@techcorp.vn',    5, 3, 'MobileApp',   'TestDriveScheduled', 1000000000, N'Đặt lịch lái thử Aether E5 từ Mobile App');

-- 15. TestDriveBookings
INSERT INTO dbo.TestDriveBookings (BookingCode, CustomerId, ModelId, ShowroomId, AssignedSalesId, ScheduledAt, QrCodeToken, SourcePlatform, Status, CustomerRating, Feedback) VALUES
('TD-2026-001', 1, 1, 1, 3, DATEADD(HOUR, 2, GETDATE()),  'AV-TD-QR8801', 'Web',       'Scheduled', NULL, NULL),
('TD-2026-002', 4, 5, 3, 3, DATEADD(HOUR, 4, GETDATE()),  'AV-TD-QR8802', 'MobileApp', 'Scheduled', NULL, NULL),
('TD-2026-003', 3, 4, 1, 2, DATEADD(DAY, -2, GETDATE()),  'AV-TD-QR8803', 'Web',       'Completed', 5,    N'Âm thanh V8 và cảm giác lái quá xuất sắc!');

-- 16. TradeInRequests
INSERT INTO dbo.TradeInRequests (RequestCode, CustomerId, CurrentVehicleMake, CurrentVehicleModel, ManufactureYear, OdometerKm, ConditionGrade, EstimatedValue, TargetModelId, Status) VALUES
('TI-2026-001', 1, N'Mercedes-Benz', N'GLC 300 4MATIC', 2022, 32000, 'Excellent', 1380000000, 1, 'Approved'),
('TI-2026-002', 4, N'Mazda',         N'CX-5 2.0 Premium', 2021, 48000, 'Good',    640000000,  5, 'Pending');

-- 17. Promotions
INSERT INTO dbo.Promotions (Code, Title, Description, ApplicableFuelType, DiscountAmount, DiscountPercent, StartDate, EndDate, IsActive) VALUES
('EVGREEN50',   N'Trợ giá Chuyển đổi Xanh EV',      N'Giảm ngay 50 triệu + tặng bộ sạc tại nhà Wallbox 11kW & miễn 100% trước bạ', 'EV',     50000000, 0, DATEADD(DAY,-30,GETDATE()), DATEADD(DAY,90,GETDATE()), 1),
('HYBRIDVIP3',  N'Ưu đãi Khách hàng Hybrid VIP',    N'Chiết khấu 3% giá trị xe Hybrid + 3 năm bảo dưỡng miễn phí',                 'Hybrid', 0,        3, DATEADD(DAY,-15,GETDATE()), DATEADD(DAY,60,GETDATE()), 1),
('AUTOVERSE20', N'Quà tặng Đặt cọc Online App/Web', N'Giảm trực tiếp 20 triệu khi đặt cọc giữ VIN trực tuyến qua Web hoặc Mobile App','All', 20000000, 0, DATEADD(DAY,-10,GETDATE()), DATEADD(DAY,120,GETDATE()), 1);

-- 18. VehicleOrders (Đơn bán xe thực tế đã giao & đang đặt cọc)
INSERT INTO dbo.VehicleOrders (
    OrderCode, CustomerId, InventoryId, SalesEmployeeId, PromotionId, ConfiguredOptionsJson,
    VehicleBasePrice, OptionsPrice, DiscountAmount, TradeInDeduction, RegistrationTax, TotalOnRoadPrice,
    DepositAmount, PaymentType, LoanTermMonths, InterestRatePercent, MonthlyInstallment,
    SalesCommissionAmount, SourcePlatform, Status, CreatedAt, DeliveredAt
) VALUES
('ORD-2026-0001', 1, 5, 3, 1, N'{"color":"Stealth Matte Graphite"}',
 1650000000, 55000000, 50000000, 0, 0, 1655000000,
 100000000, 'Full', NULL, NULL, NULL, 19860000, 'Web', 'Delivered', DATEADD(DAY,-12,GETDATE()), DATEADD(DAY,-5,GETDATE())),

('ORD-2026-0002', 2, 7, 3, 2, N'{"color":"Imperial Obsidian Black"}',
 2480000000, 30000000, 75300000, 0, 248000000, 2682700000,
 200000000, 'Installment', 60, 8.5, 42150000, 32192400, 'Web', 'Delivered', DATEADD(DAY,-8,GETDATE()), DATEADD(DAY,-2,GETDATE())),

('ORD-2026-0003', 4, 11, 3, 1, N'{"color":"Emerald Pulse"}',
 920000000, 15000000, 50000000, 0, 0, 885000000,
 50000000, 'Installment', 48, 8.0, 17400000, 10620000, 'MobileApp', 'Delivered', DATEADD(DAY,-4,GETDATE()), DATEADD(DAY,-1,GETDATE())),

('ORD-2026-0004', 3, 9, 2, 3, N'{"color":"Bianco Pearl","tech":"Carbon Ceramic"}',
 3690000000, 40000000, 20000000, 0, 369000000, 4079000000,
 250000000, 'Full', NULL, NULL, NULL, 20395000, 'MobileApp', 'Deposited', DATEADD(HOUR,-5,GETDATE()), NULL);

-- 19. ChargingStations
INSERT INTO dbo.ChargingStations (StationCode, ShowroomId, Name, PowerKw, ConnectorType, PricePerKwh, Status) VALUES
('CHG-Q1-01', 1, N'Trụ Siêu Nhanh Q1 #01 (350kW)', 350, 'CCS2 DC Ultra', 3858, 'Available'),
('CHG-Q1-02', 1, N'Trụ Siêu Nhanh Q1 #02 (250kW)', 250, 'CCS2 DC Fast',  3858, 'Charging'),
('CHG-TD-01', 3, N'Trụ Siêu Nhanh Thủ Đức #01',    180, 'CCS2 DC Fast',  3858, 'Available'),
('CHG-HN-01', 2, N'Trụ Siêu Nhanh Tràng Tiền #01', 250, 'CCS2 DC Fast',  3858, 'Maintenance');

-- 20. PartsInventory
INSERT INTO dbo.PartsInventory (PartCode, Name, Category, ApplicableFuelType, UnitPrice, StockQuantity, LowStockThreshold) VALUES
('PT-EV01', N'Bộ sạc Wallbox AC 11kW Thông minh',  N'EV Charger',  'EV',     14500000, 18, 5),
('PT-EV02', N'Dung dịch làm mát Pin cao áp EV',    N'EV Battery',  'EV',     1850000,  7,  10), -- Cảnh báo tồn kho!
('PT-IC01', N'Dầu động cơ Tổng hợp 0W-40 V8',      N'Engine Oil',  'Petrol', 3200000,  42, 10),
('PT-IC02', N'Bộ lọc gió động cơ & điều hòa HEPA', N'Cabin',       'All',    1650000,  28, 8),
('PT-BR01', N'Bộ má phanh Gốm-Carbon Hiệu năng',   N'Brakes',      'All',    19500000, 4,  6),  -- Cảnh báo tồn kho!
('PT-TR01', N'Lốp Michelin Pilot Sport EV 21"',    N'Tires',       'EV',     9800000,  16, 8);

-- 21. ServiceAppointments & 22. ServiceOrderParts
INSERT INTO dbo.ServiceAppointments (ServiceCode, CustomerId, ShowroomId, TechnicianId, VehicleName, PlateOrVin, FuelType, ServiceType, ScheduledAt, BatteryHealthSoH, LaborCost, PartsCost, TotalCost, Status, Notes) VALUES
('SV-2026-001', 1, 3, 4, N'Valkyr S7 Apex GT',            '51K-888.99', 'EV',     N'Kiểm tra Pin cao áp & Cập nhật phần mềm OTA', DATEADD(DAY,-2,GETDATE()), 99.4, 1500000, 1850000, 3350000, 'Completed', N'Pin hoạt động hoàn hảo, SoH 99.4%'),
('SV-2026-002', 2, 1, 4, N'Aurelia Sovereign 450h+ PHEV', '30K-668.88', 'Hybrid', N'Bảo dưỡng định kỳ mốc 10.000 km',             DATEADD(HOUR,3,GETDATE()), 98.8, 2200000, 4850000, 7050000, 'InService', N'Thay dầu tổng hợp & lọc gió HEPA'),
('SV-2026-003', 3, 1, 4, N'Corsa Veloce R8 Twin-Turbo',   '51A-999.88', 'Petrol', N'Kiểm tra hệ thống phanh & cân bằng động',     DATEADD(DAY,1,GETDATE()),  NULL, 3500000, 0,       3500000, 'Booked',    N'Khách yêu cầu kiểm tra trước chuyến tour Đà Lạt');

INSERT INTO dbo.ServiceOrderParts (ServiceId, PartId, Quantity, UnitPriceSnapshot, LineTotal) VALUES
(1, 2, 1, 1850000, 1850000),
(2, 3, 1, 3200000, 3200000),
(2, 4, 1, 1650000, 1650000);

-- 23. AiConversations mẫu (Đồng bộ Web & Mobile App)
INSERT INTO dbo.AiConversations (SessionId, CustomerId, Channel, UserMessage, AiResponse, DetectedIntent, RecommendedModelCodes) VALUES
('sess-demo-01', 1, 'Web',
 N'Tư vấn giúp tôi chọn SUV 7 chỗ dưới 2 tỷ, nên mua xe điện hay xe xăng?',
 N'Với ngân sách dưới 2 tỷ cho SUV 7 chỗ, AutoVerse AI đề xuất 2 lựa chọn nổi bật trong kho hiện tại: 1) **Aether X9 Horizon AWD (1.89 tỷ - Xe Điện EV)**: miễn 100% trước bạ, 536 mã lực, tầm 620 km, tiết kiệm khoảng 195 triệu tiền nhiên liệu sau 5 năm. 2) **Aurelia Grandeur 350 Turbo (1.58 tỷ - Xe Xăng)**: phù hợp đi tỉnh xa liên tục. Bạn muốn xem bảng so sánh chi phí nuôi xe 5 năm (TCO) không?',
 'RECOMMEND_SUV_COMPARE', 'AV-EV900,AV-ICE60');

-- 24. SystemSettings
INSERT INTO dbo.SystemSettings (SettingKey, SettingValue, Description) VALUES
('ElectricityPricePerKwh',    '3858', N'Đơn giá điện sạc siêu nhanh (VNĐ/kWh) để tính TCO xe điện'),
('PetrolPricePerLiter',       '22500',N'Đơn giá xăng RON95 tham chiếu (VNĐ/lít) để tính TCO xe xăng'),
('EvRegistrationTaxPercent',  '0',    N'Thuế trước bạ Xe Điện thuần (%) - Chính sách ưu đãi EV'),
('IceRegistrationTaxPercent', '10',   N'Thuế trước bạ Xe Xăng / Hybrid (%)'),
('DefaultBankInterestRate',   '8.5',  N'Lãi suất vay mua xe ngân hàng mặc định (%/năm)'),
('DepositPercent',            '5',    N'Tỷ lệ đặt cọc giữ số khung VIN trực tuyến (%)'),
('AiProviderMode',            'SmartLiveDB', N'Chế độ AI Copilot (SmartLiveDB hoặc GeminiAPI)'),
('GeminiApiKey',              '',     N'Tùy chọn: Nhập Gemini API Key để kích hoạt LLM sinh ngôn ngữ mở rộng');
GO
