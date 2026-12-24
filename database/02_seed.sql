-- =============================================================================
-- NEXSPACE HUB - DỮ LIỆU MẪU THỰC TẾ (SEED DATA)
-- File: 02_seed.sql
-- Mật khẩu mặc định cho tất cả tài khoản mẫu: "123456"
-- Hash SHA256("NexSpace2026:123456") = 6E8F... (được đồng bộ chuẩn với Backend AuthService)
-- =============================================================================

USE NexSpaceDB;
GO

-- 1. Branches
INSERT INTO dbo.Branches (Code, Name, Address, Phone, OpenTime, CloseTime) VALUES
('BR-HCM1', N'NexSpace Quận 1 – Innovation Tower', N'68 Nguyễn Huệ, P. Bến Nghé, Quận 1, TP.HCM', '02838123456', '07:00', '22:00'),
('BR-TD1',  N'NexSpace Thủ Đức – Tech Campus',     N'180 Võ Văn Ngân, P. Bình Thọ, TP. Thủ Đức', '02838998877', '07:00', '22:00');

-- 2. Departments
INSERT INTO dbo.Departments (Code, Name, Description) VALUES
('PB01', N'Ban Điều Hành',        N'Quản trị chiến lược và vận hành toàn hệ thống'),
('PB02', N'Vận Hành & Lễ Tân',    N'Đón tiếp, check-in QR, điều phối không gian và POS Pantry'),
('PB03', N'Sự Kiện & Kinh Doanh', N'Quản lý đặt hội trường, chăm sóc thành viên và khuyến mãi'),
('PB04', N'Kỹ Thuật & Thiết Bị',  N'Quản lý thiết bị âm thanh, ánh sáng, mạng và bảo trì'),
('PB05', N'Tài Chính & Nhân Sự',  N'Kế toán doanh thu, chấm công và tính lương nhân sự');

-- 3. Roles
INSERT INTO dbo.Roles (Code, Name, IsManager, BaseHourlyRate) VALUES
('ADMIN',      N'Quản trị viên Hệ thống', 1, 120000),
('MANAGER',    N'Quản lý Cơ sở',          1, 95000),
('RECEPTION',  N'Nhân viên Lễ tân & POS', 0, 55000),
('EVENT_MGR',  N'Điều phối Sự kiện',      0, 75000),
('TECH',       N'Kỹ thuật viên',          0, 65000),
('ACCOUNTANT', N'Kế toán & Nhân sự',      0, 70000);

-- 4. Features (15 chức năng động cho Ma trận RBAC)
INSERT INTO dbo.Features (Code, NameVi, NameEn, ModuleGroup) VALUES
('DASHBOARD',    N'Tổng quan & KPI',              N'Executive Dashboard',      N'Điều hành'),
('FLOORPLAN',    N'Bản đồ 2D & Điều phối',        N'2D Interactive Floorplan', N'Vận hành'),
('BOOKINGS',     N'Quản lý Đặt chỗ & Sự kiện',    N'Bookings & Events',        N'Vận hành'),
('CHECKIN_QR',   N'Check-in / Check-out QR',      N'QR Pass Check-in',         N'Vận hành'),
('SPACES',       N'Quản lý Không gian',           N'Spaces Management',        N'Tài nguyên'),
('PRICING',      N'Bảng giá Động',                N'Dynamic Pricing',          N'Tài nguyên'),
('EQUIPMENT',    N'Kho Thiết bị Sự kiện',         N'Equipment Inventory',      N'Kỹ thuật'),
('MAINTENANCE',  N'Phiếu Bảo trì & Sự cố',        N'Maintenance Tickets',      N'Kỹ thuật'),
('PANTRY_POS',   N'Quầy POS Pantry & Teabreak',   N'Pantry POS & Inventory',   N'Bán hàng'),
('MEMBERS',      N'Quản lý Thành viên & Credit',  N'Members & Credits',        N'Khách hàng'),
('PROMOTIONS',   N'Khuyến mãi & Voucher',         N'Promotions & Vouchers',    N'Khách hàng'),
('HR_PAYROLL',   N'Nhân sự, Chấm công & Lương',   N'HR, Attendance & Payroll', N'Nội bộ'),
('REPORTS',      N'Báo cáo & Thống kê Doanh thu', N'Analytics & Reports',      N'Tài chính'),
('ADMIN_RBAC',   N'Phân quyền Động (RBAC)',       N'Dynamic Permissions',      N'Hệ thống'),
('ADMIN_BACKUP', N'Tham số & Sao lưu/Phục hồi',   N'Parameters & Backup',      N'Hệ thống');

-- 5. RolePermissions
-- ADMIN: toàn quyền
INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1 FROM dbo.Roles r CROSS JOIN dbo.Features f WHERE r.Code = 'ADMIN';

-- MANAGER: mọi quyền trừ ADMIN_RBAC
INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, CASE WHEN f.Code IN ('ADMIN_RBAC') THEN 0 ELSE 1 END
FROM dbo.Roles r CROSS JOIN dbo.Features f WHERE r.Code = 'MANAGER' AND f.Code <> 'ADMIN_RBAC';

-- RECEPTION: Dashboard, Floorplan, Bookings, Check-in QR, Pantry POS, Members
INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1
FROM dbo.Roles r JOIN dbo.Features f ON f.Code IN ('DASHBOARD','FLOORPLAN','BOOKINGS','CHECKIN_QR','PANTRY_POS','MEMBERS')
WHERE r.Code = 'RECEPTION';

-- EVENT_MGR: Dashboard, Floorplan, Bookings, Equipment, Promotions, Members, Pricing
INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, 1
FROM dbo.Roles r JOIN dbo.Features f ON f.Code IN ('DASHBOARD','FLOORPLAN','BOOKINGS','EQUIPMENT','PROMOTIONS','MEMBERS','PRICING')
WHERE r.Code = 'EVENT_MGR';

-- TECH: Dashboard, Floorplan (view), Spaces, Equipment, Maintenance
INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, CASE WHEN f.Code IN ('EQUIPMENT','MAINTENANCE','SPACES') THEN 1 ELSE 0 END
FROM dbo.Roles r JOIN dbo.Features f ON f.Code IN ('DASHBOARD','FLOORPLAN','SPACES','EQUIPMENT','MAINTENANCE')
WHERE r.Code = 'TECH';

-- ACCOUNTANT: Dashboard, HR_PAYROLL, REPORTS, BOOKINGS (view), PANTRY_POS (view)
INSERT INTO dbo.RolePermissions (RoleId, FeatureId, CanView, CanEdit)
SELECT r.RoleId, f.FeatureId, 1, CASE WHEN f.Code IN ('HR_PAYROLL','REPORTS') THEN 1 ELSE 0 END
FROM dbo.Roles r JOIN dbo.Features f ON f.Code IN ('DASHBOARD','HR_PAYROLL','REPORTS','BOOKINGS','PANTRY_POS')
WHERE r.Code = 'ACCOUNTANT';

-- 6. Staff (Password mặc định cho demo: "123456" -> SHA256("NexSpace2026:123456") sẽ được xác thực chuẩn bởi backend)
-- Dùng giá trị hash cố định được tính bằng SHA256 UTF8 của "NexSpace2026:123456":
-- Backend sẽ tính cùng công thức SHA256("NexSpace2026:" + password)
DECLARE @DefaultHash NVARCHAR(256) = LOWER(CONVERT(VARCHAR(64), HASHBYTES('SHA2_256', CAST('NexSpace2026:123456' AS VARCHAR(100))), 2));

INSERT INTO dbo.Staff (StaffCode, FullName, Gender, DateOfBirth, Phone, Email, IdentityNumber, PasswordHash, HireDate, BranchId, DepartmentId, RoleId, ManagerId) VALUES
('NV0001', N'Nguyễn Minh Khôi',   N'Nam', '1995-04-12', '0909100001', 'admin@nexspace.vn',      '079095001122', @DefaultHash, '2024-01-10', 1, 1, 1, NULL),
('NV0002', N'Trần Bảo Ngọc',      N'Nữ',  '1996-08-22', '0909100002', 'manager@nexspace.vn',    '079196003344', @DefaultHash, '2024-02-15', 1, 2, 2, 1),
('NV0003', N'Lê Hoàng Phúc',      N'Nam', '2000-01-18', '0909100003', 'reception@nexspace.vn',  '079200005566', @DefaultHash, '2024-06-01', 1, 2, 3, 2),
('NV0004', N'Phạm Thảo Vy',       N'Nữ',  '1998-11-05', '0909100004', 'event@nexspace.vn',      '079198007788', @DefaultHash, '2024-05-20', 1, 3, 4, 2),
('NV0005', N'Đỗ Quốc Hưng',       N'Nam', '1997-03-30', '0909100005', 'tech@nexspace.vn',       '079097009900', @DefaultHash, '2024-04-01', 1, 4, 5, 1),
('NV0006', N'Vũ Thị Thanh Mai',   N'Nữ',  '1994-09-14', '0909100006', 'accountant@nexspace.vn', '079194002211', @DefaultHash, '2024-03-01', 1, 5, 6, 1);

-- 7. Attendances (7 ngày gần nhất để có sẵn bảng chấm công & bảng lương)
INSERT INTO dbo.Attendances (StaffId, WorkDate, CheckInTime, CheckOutTime, WorkedHours, LateMinutes, Status, HourlyRateSnapshot, CalculatedPay, Note) VALUES
(2, CAST(DATEADD(DAY, -2, GETDATE()) AS DATE), DATEADD(HOUR, 8, CAST(CAST(DATEADD(DAY,-2,GETDATE()) AS DATE) AS DATETIME2)), DATEADD(HOUR, 17, CAST(CAST(DATEADD(DAY,-2,GETDATE()) AS DATE) AS DATETIME2)), 8.0, 0,  'OnTime', 95000, 760000, N'Ca hành chính'),
(3, CAST(DATEADD(DAY, -2, GETDATE()) AS DATE), DATEADD(MINUTE, 12, DATEADD(HOUR, 8, CAST(CAST(DATEADD(DAY,-2,GETDATE()) AS DATE) AS DATETIME2))), DATEADD(HOUR, 17, CAST(CAST(DATEADD(DAY,-2,GETDATE()) AS DATE) AS DATETIME2)), 7.8, 12, 'Late',   55000, 429000, N'Trễ 12 phút'),
(4, CAST(DATEADD(DAY, -2, GETDATE()) AS DATE), DATEADD(HOUR, 8, CAST(CAST(DATEADD(DAY,-2,GETDATE()) AS DATE) AS DATETIME2)), DATEADD(HOUR, 18, CAST(CAST(DATEADD(DAY,-2,GETDATE()) AS DATE) AS DATETIME2)), 9.0, 0,  'OnTime', 75000, 675000, N'Hỗ trợ setup sự kiện'),
(5, CAST(DATEADD(DAY, -1, GETDATE()) AS DATE), DATEADD(HOUR, 8, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), DATEADD(HOUR, 17, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), 8.0, 0,  'OnTime', 65000, 520000, N'Kiểm tra máy chiếu'),
(6, CAST(DATEADD(DAY, -1, GETDATE()) AS DATE), DATEADD(HOUR, 8, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), DATEADD(HOUR, 17, CAST(CAST(DATEADD(DAY,-1,GETDATE()) AS DATE) AS DATETIME2)), 8.0, 0,  'OnTime', 70000, 560000, N'Chốt doanh thu tuần'),
(3, CAST(GETDATE() AS DATE), DATEADD(HOUR, 7, CAST(CAST(GETDATE() AS DATE) AS DATETIME2)), NULL, 0, 0, 'OnTime', 55000, 0, N'Đang trực quầy sáng');

-- 8. MembershipTiers
INSERT INTO dbo.MembershipTiers (Code, Name, MinPoints, DiscountPercent, MonthlyFreeCredits, BadgeColor, Description) VALUES
('STARTER',    N'Starter Member',    0,    0.00,  2.0,  '#64748b', N'Thành viên mới — tích điểm mọi giao dịch, tặng 2 giờ Credit khởi đầu'),
('PRO',        N'Pro Creator',       1000, 8.00,  8.0,  '#3b82f6', N'Giảm 8% đặt chỗ & Pantry, tặng 8 giờ Credit phòng họp/tháng'),
('ENTERPRISE', N'Enterprise VIP',    3000, 15.00, 20.0, '#f59e0b', N'Giảm 15% toàn hệ thống, ưu tiên giữ hội trường, tặng 20 giờ Credit/tháng');

-- 9. Members
INSERT INTO dbo.Members (MemberCode, FullName, Gender, DateOfBirth, Phone, Email, CompanyName, IdentityNumber, PasswordHash, Points, CreditHoursBalance, TierId) VALUES
('KH0001', N'Dương Công Triết',  N'Nam', '1997-03-10', '0935052246', 'member@nexspace.vn',     N'NovaTech Startup',   '079097112233', @DefaultHash, 3450, 18.5, 3),
('KH0002', N'Nguyễn Phương Anh', N'Nữ',  '1999-07-19', '0918223344', 'anh.nguyen@studio.vn',   N'Pixel Craft Studio', '079199445566', @DefaultHash, 1620, 6.0,  2),
('KH0003', N'Trần Gia Bảo',      N'Nam', '2001-12-01', '0987654321', 'bao.tran@freelance.vn',  N'Freelance Dev',      '079201778899', @DefaultHash, 420,  2.0,  1),
('KH0004', N'Lâm Khánh Linh',    N'Nữ',  '1996-05-25', '0903445566', 'linh.lam@ventures.vn',   N'Saigon Ventures',    '079196889900', @DefaultHash, 2890, 11.0, 2),
('KH0005', N'Hoàng Đức Mạnh',    N'Nam', '1994-10-08', '0977112233', 'manh.hoang@ai-labs.vn',  N'VietAI Labs',        '079094334455', @DefaultHash, 4120, 24.0, 3);

-- 10. SpaceTypes
INSERT INTO dbo.SpaceTypes (Code, NameVi, NameEn, BaseHourlyRate, ColorHex, Description) VALUES
('HOT_DESK',     N'Bàn làm việc linh hoạt', N'Hot Desk',       45000,  '#06b6d4', N'Chỗ ngồi cá nhân không gian mở, Wifi 1Gbps, ổ cắm riêng'),
('DEDICATED',    N'Bàn cố định cao cấp',    N'Dedicated Desk', 70000,  '#6366f1', N'Bàn rộng màn hình 27 inch, tủ khóa cá nhân, ghế công thái học'),
('MEETING_ROOM', N'Phòng họp thông minh',   N'Meeting Room',   220000, '#8b5cf6', N'Phòng cách âm 6-12 người, TV 4K, bảng kính, hội nghị truyền hình'),
('PODCAST',      N'Phòng Podcast & Studio', N'Podcast Studio', 320000, '#ec4899', N'Tiêu âm chuyên nghiệp, micro Shure, đèn key-light quay dựng'),
('EVENT_HALL',   N'Hội trường Sự kiện',     N'Event Hall',     850000, '#f59e0b', N'Sức chứa 60-120 khách, sân khấu LED, âm thanh hội nghị chuyên nghiệp');

-- 11. Spaces (Tọa độ 2D trên bản đồ SVG 1000 x 560, Tầng 1 & Tầng 2)
INSERT INTO dbo.Spaces (SpaceCode, Name, BranchId, SpaceTypeId, FloorLevel, Capacity, HourlyRate, PosX, PosY, Width, Height, Amenities, Status) VALUES
-- Tầng 1: Khu Hot Desk (trái), Dedicated Desk (giữa trên), Meeting Rooms (phải), Event Hall (dưới phải)
('HD-01', N'Hot Desk A1',       1, 1, 1, 1,  45000,  40,  70,  95, 65,  N'Wifi 1Gbps, Ổ điện USB-C', 'Available'),
('HD-02', N'Hot Desk A2',       1, 1, 1, 1,  45000,  150, 70,  95, 65,  N'Wifi 1Gbps, Ổ điện USB-C', 'Available'),
('HD-03', N'Hot Desk A3',       1, 1, 1, 1,  45000,  260, 70,  95, 65,  N'Wifi 1Gbps, Ổ điện USB-C', 'Available'),
('HD-04', N'Hot Desk B1',       1, 1, 1, 1,  45000,  40,  155, 95, 65,  N'Wifi 1Gbps, View cửa kính', 'Available'),
('HD-05', N'Hot Desk B2',       1, 1, 1, 1,  45000,  150, 155, 95, 65,  N'Wifi 1Gbps, Gần Pantry', 'Available'),
('HD-06', N'Hot Desk B3',       1, 1, 1, 1,  45000,  260, 155, 95, 65,  N'Wifi 1Gbps, Khu yên tĩnh', 'Maintenance'),
('DD-01', N'Pro Desk D1',       1, 2, 1, 1,  70000,  40,  280, 145, 85, N'Màn hình 4K 27", Ghế Ergo, Tủ khóa', 'Available'),
('DD-02', N'Pro Desk D2',       1, 2, 1, 1,  70000,  205, 280, 145, 85, N'Màn hình 4K 27", Ghế Ergo, Tủ khóa', 'Available'),
('MR-01', N'Phòng họp Orion',   1, 3, 1, 6,  220000, 410, 70,  240, 150, N'Smart TV 65", Camera Zoom, Bảng kính', 'Available'),
('MR-02', N'Phòng họp Polaris', 1, 3, 1, 10, 280000, 680, 70,  270, 150, N'Smart TV 75", Loa hội nghị, Trà miễn phí', 'Available'),
('PS-01', N'Studio Podcast P1', 1, 4, 1, 4,  320000, 40,  400, 310, 120, N'4 Micro Shure, Mixer Rode, Đèn Softbox', 'Available'),
('EH-01', N'Hội trường Galaxy', 1, 5, 1, 80, 850000, 410, 270, 540, 250, N'Màn LED 150", 4 Mic không dây, Sân khấu, Khu Teabreak', 'Available'),
-- Tầng 2 (Branch 1)
('MR-03', N'Phòng họp Nebula',  1, 3, 2, 12, 300000, 60,  80,  360, 180, N'Phòng VIP, Bảng tương tác, Máy pha espresso', 'Available'),
('EH-02', N'Sky Workshop Hall', 1, 5, 2, 50, 680000, 470, 80,  460, 240, N'View thành phố, Máy chiếu 4K, Ghế xếp linh hoạt', 'Available');

-- 12. PricingRules (Định giá động)
INSERT INTO dbo.PricingRules (Name, SpaceTypeId, DayScope, StartHour, EndHour, Multiplier, IsActive) VALUES
(N'Ưu đãi Sáng sớm (Early Bird)',      NULL, 'Weekday', 7,  9,  0.85, 1),
(N'Giờ Vàng Cao điểm (Peak Hours)',    NULL, 'Weekday', 13, 17, 1.15, 1),
(N'Phụ thu Sự kiện Cuối tuần',         5,    'Weekend', 8,  22, 1.25, 1),
(N'Phụ thu Phòng họp Cuối tuần',       3,    'Weekend', 9,  21, 1.10, 1);

-- 13. Promotions
INSERT INTO dbo.Promotions (Code, Title, Description, DiscountPercent, MinTierId, StartDate, EndDate, UsageLimit, UsedCount, IsActive) VALUES
('WELCOME15',  N'Chào đón Thành viên mới',      N'Giảm 15% cho đơn đặt chỗ đầu tiên tại NexSpace', 15.00, 1, DATEADD(DAY, -30, GETDATE()), DATEADD(DAY, 90, GETDATE()), 500, 24, 1),
('PROMEET20',  N'Ưu đãi Phòng họp Pro Creator', N'Giảm 20% khi đặt phòng họp nhóm từ hạng Pro trở lên', 20.00, 2, DATEADD(DAY, -15, GETDATE()), DATEADD(DAY, 60, GETDATE()), 200, 11, 1),
('VIPGALAXY25',N'Đặc quyền Hội trường VIP',     N'Giảm 25% đặt Hội trường sự kiện cho thành viên Enterprise VIP', 25.00, 3, DATEADD(DAY, -10, GETDATE()), DATEADD(DAY, 120, GETDATE()), 50, 3, 1);

-- 14. Equipment
INSERT INTO dbo.Equipment (EquipmentCode, Name, Category, BranchId, HourlyRentalRate, TotalQuantity, AvailableQuantity, ConditionStatus) VALUES
('EQ-001', N'Máy chiếu Laser 4K Epson',     N'Trình chiếu', 1, 120000, 5, 4, 'Good'),
('EQ-002', N'Bộ Loa & 2 Mic Không dây JBL', N'Âm thanh',    1, 150000, 4, 4, 'Good'),
('EQ-003', N'Camera Livestream Sony 4K',    N'Quay dựng',   1, 200000, 3, 3, 'Good'),
('EQ-004', N'Bảng tương tác SmartBoard',    N'Hội họp',     1, 90000,  4, 3, 'NeedsCheck'),
('EQ-005', N'Màn hình rời Dell 27" 4K',     N'Làm việc',    1, 30000,  10, 9, 'Good'),
('EQ-006', N'Bộ phát Wifi Sự kiện Mesh',    N'Mạng',        1, 80000,  3, 3, 'Good');

-- 15. Bookings (bao gồm Completed những ngày trước, CheckedIn hiện tại, Confirmed sắp tới)
DECLARE @Today DATETIME2 = CAST(CAST(GETDATE() AS DATE) AS DATETIME2);

INSERT INTO dbo.Bookings (BookingCode, MemberId, SpaceId, StaffId, StartTime, EndTime, ActualCheckIn, ActualCheckOut, QrToken, Status, BaseAmount, EquipmentAmount, DiscountAmount, CreditsUsed, OvertimeMinutes, OvertimeFee, TotalAmount, PromotionId, Notes, CreatedAt) VALUES
('BK-2026-0001', 1, 9,  3, DATEADD(HOUR, 9, DATEADD(DAY,-4,@Today)),  DATEADD(HOUR, 12, DATEADD(DAY,-4,@Today)), DATEADD(HOUR, 9, DATEADD(DAY,-4,@Today)),  DATEADD(HOUR, 12, DATEADD(DAY,-4,@Today)), 'NEX-QR-1001A', 'Completed', 660000, 120000, 99000,  0,   0,  0,      681000,  NULL, N'Họp Sprint tuần 1', DATEADD(DAY,-5,@Today)),
('BK-2026-0002', 2, 11, 4, DATEADD(HOUR, 14, DATEADD(DAY,-3,@Today)), DATEADD(HOUR, 16, DATEADD(DAY,-3,@Today)), DATEADD(HOUR, 14, DATEADD(DAY,-3,@Today)), DATEADD(MINUTE, 35, DATEADD(HOUR, 16, DATEADD(DAY,-3,@Today))), 'NEX-QR-1002B', 'Completed', 736000, 200000, 58880,  0,   35, 280000, 1157120, NULL, N'Thu âm Podcast tập 12 (quá giờ 35p)', DATEADD(DAY,-4,@Today)),
('BK-2026-0003', 5, 12, 4, DATEADD(HOUR, 9, DATEADD(DAY,-2,@Today)),  DATEADD(HOUR, 13, DATEADD(DAY,-2,@Today)), DATEADD(HOUR, 9, DATEADD(DAY,-2,@Today)),  DATEADD(HOUR, 13, DATEADD(DAY,-2,@Today)), 'NEX-QR-1003C', 'Completed', 3400000, 600000, 850000, 0,  0,  0,      3150000, 3,    N'Hội thảo AI & Cloud 2026', DATEADD(DAY,-5,@Today)),
('BK-2026-0004', 3, 1,  3, DATEADD(HOUR, 8, DATEADD(DAY,-1,@Today)),  DATEADD(HOUR, 12, DATEADD(DAY,-1,@Today)), DATEADD(HOUR, 8, DATEADD(DAY,-1,@Today)),  DATEADD(HOUR, 12, DATEADD(DAY,-1,@Today)), 'NEX-QR-1004D', 'Completed', 180000, 0,      27000,  0,   0,  0,      153000,  1,    N'Làm việc buổi sáng', DATEADD(DAY,-2,@Today)),
-- Đang diễn ra hôm nay (CheckedIn & Confirmed quanh giờ hiện tại để Bản đồ 2D hiển thị sống động!)
('BK-2026-0005', 1, 9,  3, DATEADD(HOUR, -1, GETDATE()), DATEADD(HOUR, 2, GETDATE()), DATEADD(HOUR, -1, GETDATE()), NULL, 'NEX-QR-LIVE01', 'CheckedIn', 660000, 120000, 99000, 1.0, 0, 0, 461000, NULL, N'Demo sản phẩm khách hàng', DATEADD(HOUR, -3, GETDATE())),
('BK-2026-0006', 2, 2,  3, DATEADD(HOUR, -1, GETDATE()), DATEADD(HOUR, 3, GETDATE()), DATEADD(HOUR, -1, GETDATE()), NULL, 'NEX-QR-LIVE02', 'CheckedIn', 180000, 0,      14400, 0,   0, 0, 165600, NULL, N'Thiết kế UI/UX', DATEADD(HOUR, -2, GETDATE())),
('BK-2026-0007', 4, 10, 4, DATEADD(HOUR, 1, GETDATE()),  DATEADD(HOUR, 3, GETDATE()), NULL, NULL, 'NEX-QR-NEXT01', 'Confirmed', 560000, 90000,  44800, 0,   0, 0, 605200, NULL, N'Pitching gọi vốn Seed', DATEADD(HOUR, -4, GETDATE())),
('BK-2026-0008', 5, 12, 4, DATEADD(HOUR, 2, GETDATE()),  DATEADD(HOUR, 5, GETDATE()), NULL, NULL, 'NEX-QR-NEXT02', 'Confirmed', 2550000, 300000, 382500, 2.0, 0, 0, 2127500, NULL, N'Workshop Tech Talk', DATEADD(DAY, -1, GETDATE()));

-- 16. BookingEquipment
INSERT INTO dbo.BookingEquipment (BookingId, EquipmentId, Quantity, UnitRateSnapshot, LineTotal) VALUES
(1, 1, 1, 120000, 120000),
(2, 3, 1, 200000, 200000),
(3, 2, 2, 150000, 600000),
(5, 1, 1, 120000, 120000),
(7, 4, 1, 90000,  90000),
(8, 2, 1, 150000, 300000);

-- 17. MaintenanceTickets
INSERT INTO dbo.MaintenanceTickets (TicketCode, SpaceId, EquipmentId, ReportedByStaffId, AssignedToStaffId, Title, Description, Priority, Status, EstimatedCost, CreatedAt, ResolvedAt) VALUES
('MT-2026-001', 6,    NULL, 3, 5, N'Ổ cắm điện bàn HD-06 chập chờn', N'Khách báo ổ cắm USB-C bàn B3 mất nguồn, đã khóa tạm chỗ ngồi trên bản đồ', 'High',   'InProgress', 350000, DATEADD(DAY, -1, GETDATE()), NULL),
('MT-2026-002', NULL, 4,    4, 5, N'Hiệu chuẩn cảm ứng SmartBoard',   N'Bút cảm ứng hơi lệch ở góc phải màn hình',                                'Medium', 'Open',       200000, DATEADD(HOUR, -6, GETDATE()), NULL),
('MT-2026-003', 10,   NULL, 2, 5, N'Bảo dưỡng định kỳ điều hòa Polaris', N'Vệ sinh lưới lọc và kiểm tra cảm biến nhiệt độ',                       'Low',    'Resolved',   450000, DATEADD(DAY, -5, GETDATE()), DATEADD(DAY, -4, GETDATE()));

-- 18. PantryItems
INSERT INTO dbo.PantryItems (ItemCode, Name, Category, UnitPrice, StockQuantity, LowStockThreshold, ImageEmoji) VALUES
('PT-01', N'Cold Brew Cam Sả',          N'Coffee',        49000,  38, 10, N'🧋'),
('PT-02', N'Latte Hạnh Nhân Nóng/Đá',   N'Coffee',        55000,  42, 10, N'☕'),
('PT-03', N'Espresso Double Shot',      N'Coffee',        39000,  50, 12, N'⚡'),
('PT-04', N'Trà Đào Cam Sả',            N'Tea',           45000,  26, 10, N'🍑'),
('PT-05', N'Matcha Latte Nhật Bản',     N'Tea',           59000,  8,  10, N'🍵'), -- Cố tình < threshold để demo cảnh báo tồn kho!
('PT-06', N'Bánh Croissant Bơ Pháp',    N'Snack',         38000,  18, 8,  N'🥐'),
('PT-07', N'Sandwich Gà Nướng Phô Mai', N'Snack',         52000,  6,  8,  N'🥪'), -- Cố tình < threshold để demo cảnh báo tồn kho!
('PT-08', N'Combo Teabreak 10 Khách',   N'TeabreakCombo', 490000, 12, 3,  N'🍰'),
('PT-09', N'Combo Teabreak Hội trường', N'TeabreakCombo', 1450000,5,  2,  N'🥂');

-- 19. PantryOrders & 20. PantryOrderItems
INSERT INTO dbo.PantryOrders (OrderCode, MemberId, StaffId, BookingId, OrderDate, SubTotal, DiscountAmount, TotalAmount, PaymentMethod) VALUES
('POS-2026-001', 1, 3, 1, DATEADD(DAY,-4,GETDATE()), 208000,  31200,  176800,  'QR_Transfer'),
('POS-2026-002', 5, 3, 3, DATEADD(DAY,-2,GETDATE()), 1450000, 217500, 1232500, 'Card'),
('POS-2026-003', 2, 3, 6, DATEADD(HOUR,-1,GETDATE()),104000,  8320,   95680,   'Cash');

INSERT INTO dbo.PantryOrderItems (OrderId, ItemId, Quantity, UnitPriceSnapshot, LineTotal) VALUES
(1, 1, 2, 49000, 98000),
(1, 2, 2, 55000, 110000),
(2, 9, 1, 1450000, 1450000),
(3, 1, 1, 49000, 49000),
(3, 2, 1, 55000, 55000);

-- 21. SystemParameters (Bảng tham số động chuẩn PTTK)
INSERT INTO dbo.SystemParameters (ParamKey, ParamValue, Description) VALUES
('OvertimeGraceMinutes',     '15',   N'Số phút miễn phí trước khi tính phụ phí vượt giờ'),
('OvertimeRateMultiplier',   '1.5',  N'Hệ số nhân đơn giá giờ khi sử dụng vượt giờ'),
('PointsPer10kVnd',          '1',    N'Số điểm tích lũy nhận được cho mỗi 10.000 VNĐ thanh toán'),
('AutoCancelNoShowMinutes',  '30',   N'Số phút tự động hủy đơn đặt nếu khách không check-in'),
('MaxBookingDurationHours',  '12',   N'Thời lượng tối đa cho một lượt đặt chỗ (giờ)'),
('CreditValuePerHourVnd',    '150000', N'Giá trị quy đổi tối đa của 1 giờ Credit phòng họp (VNĐ)');
GO
