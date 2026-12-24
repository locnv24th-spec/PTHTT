-- =============================================================================
-- NEXSPACE HUB - HỆ THỐNG QUẢN LÝ COWORKING SPACE & TỔ CHỨC SỰ KIỆN
-- File: 01_schema.sql
-- DBMS: Microsoft SQL Server 2022/2025 Express
-- Mô hình dữ liệu chuẩn hóa 3NF gồm 21 bảng nghiệp vụ
-- =============================================================================

IF DB_ID(N'NexSpaceDB') IS NULL
BEGIN
    CREATE DATABASE NexSpaceDB;
END
GO

USE NexSpaceDB;
GO

-- Xóa bảng theo thứ tự khóa ngoại nếu chạy lại từ đầu
IF OBJECT_ID(N'dbo.PantryOrderItems', N'U') IS NOT NULL DROP TABLE dbo.PantryOrderItems;
IF OBJECT_ID(N'dbo.PantryOrders', N'U') IS NOT NULL DROP TABLE dbo.PantryOrders;
IF OBJECT_ID(N'dbo.PantryItems', N'U') IS NOT NULL DROP TABLE dbo.PantryItems;
IF OBJECT_ID(N'dbo.MaintenanceTickets', N'U') IS NOT NULL DROP TABLE dbo.MaintenanceTickets;
IF OBJECT_ID(N'dbo.BookingEquipment', N'U') IS NOT NULL DROP TABLE dbo.BookingEquipment;
IF OBJECT_ID(N'dbo.Equipment', N'U') IS NOT NULL DROP TABLE dbo.Equipment;
IF OBJECT_ID(N'dbo.Bookings', N'U') IS NOT NULL DROP TABLE dbo.Bookings;
IF OBJECT_ID(N'dbo.Promotions', N'U') IS NOT NULL DROP TABLE dbo.Promotions;
IF OBJECT_ID(N'dbo.PricingRules', N'U') IS NOT NULL DROP TABLE dbo.PricingRules;
IF OBJECT_ID(N'dbo.Spaces', N'U') IS NOT NULL DROP TABLE dbo.Spaces;
IF OBJECT_ID(N'dbo.SpaceTypes', N'U') IS NOT NULL DROP TABLE dbo.SpaceTypes;
IF OBJECT_ID(N'dbo.Members', N'U') IS NOT NULL DROP TABLE dbo.Members;
IF OBJECT_ID(N'dbo.MembershipTiers', N'U') IS NOT NULL DROP TABLE dbo.MembershipTiers;
IF OBJECT_ID(N'dbo.Attendances', N'U') IS NOT NULL DROP TABLE dbo.Attendances;
IF OBJECT_ID(N'dbo.Staff', N'U') IS NOT NULL DROP TABLE dbo.Staff;
IF OBJECT_ID(N'dbo.RolePermissions', N'U') IS NOT NULL DROP TABLE dbo.RolePermissions;
IF OBJECT_ID(N'dbo.Features', N'U') IS NOT NULL DROP TABLE dbo.Features;
IF OBJECT_ID(N'dbo.Roles', N'U') IS NOT NULL DROP TABLE dbo.Roles;
IF OBJECT_ID(N'dbo.Departments', N'U') IS NOT NULL DROP TABLE dbo.Departments;
IF OBJECT_ID(N'dbo.Branches', N'U') IS NOT NULL DROP TABLE dbo.Branches;
IF OBJECT_ID(N'dbo.SystemParameters', N'U') IS NOT NULL DROP TABLE dbo.SystemParameters;
GO

-- 1. Chi nhánh / Cơ sở (Hỗ trợ mở rộng chuỗi đa cơ sở)
CREATE TABLE dbo.Branches (
    BranchId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(120) NOT NULL,
    Address NVARCHAR(250) NOT NULL,
    Phone VARCHAR(20) NOT NULL,
    OpenTime TIME NOT NULL DEFAULT '07:00:00',
    CloseTime TIME NOT NULL DEFAULT '22:00:00',
    IsActive BIT NOT NULL DEFAULT 1
);

-- 2. Phòng ban
CREATE TABLE dbo.Departments (
    DepartmentId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(100) NOT NULL,
    Description NVARCHAR(300) NULL
);

-- 3. Chức vụ / Vai trò
CREATE TABLE dbo.Roles (
    RoleId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(30) NOT NULL UNIQUE,
    Name NVARCHAR(100) NOT NULL,
    IsManager BIT NOT NULL DEFAULT 0,
    BaseHourlyRate DECIMAL(18,2) NOT NULL DEFAULT 50000 CHECK (BaseHourlyRate >= 0)
);

-- 4. Danh mục Chức năng hệ thống (RBAC)
CREATE TABLE dbo.Features (
    FeatureId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(50) NOT NULL UNIQUE,
    NameVi NVARCHAR(120) NOT NULL,
    NameEn NVARCHAR(120) NOT NULL,
    ModuleGroup NVARCHAR(60) NOT NULL
);

-- 5. Ma trận Phân quyền động (Chức vụ x Chức năng)
CREATE TABLE dbo.RolePermissions (
    RoleId INT NOT NULL FOREIGN KEY REFERENCES dbo.Roles(RoleId) ON DELETE CASCADE,
    FeatureId INT NOT NULL FOREIGN KEY REFERENCES dbo.Features(FeatureId) ON DELETE CASCADE,
    CanView BIT NOT NULL DEFAULT 1,
    CanEdit BIT NOT NULL DEFAULT 0,
    PRIMARY KEY (RoleId, FeatureId)
);

-- 6. Nhân viên
CREATE TABLE dbo.Staff (
    StaffId INT IDENTITY(1,1) PRIMARY KEY,
    StaffCode VARCHAR(20) NOT NULL UNIQUE,
    FullName NVARCHAR(120) NOT NULL,
    Gender NVARCHAR(10) NOT NULL DEFAULT N'Nam',
    DateOfBirth DATE NULL,
    Phone VARCHAR(20) NOT NULL,
    Email VARCHAR(120) NOT NULL UNIQUE,
    IdentityNumber VARCHAR(20) NOT NULL,
    PasswordHash NVARCHAR(256) NOT NULL,
    HireDate DATE NOT NULL DEFAULT CAST(GETDATE() AS DATE),
    BranchId INT NOT NULL FOREIGN KEY REFERENCES dbo.Branches(BranchId),
    DepartmentId INT NOT NULL FOREIGN KEY REFERENCES dbo.Departments(DepartmentId),
    RoleId INT NOT NULL FOREIGN KEY REFERENCES dbo.Roles(RoleId),
    ManagerId INT NULL FOREIGN KEY REFERENCES dbo.Staff(StaffId),
    IsActive BIT NOT NULL DEFAULT 1
);

-- 7. Chấm công & Tính lương theo ca
CREATE TABLE dbo.Attendances (
    AttendanceId INT IDENTITY(1,1) PRIMARY KEY,
    StaffId INT NOT NULL FOREIGN KEY REFERENCES dbo.Staff(StaffId),
    WorkDate DATE NOT NULL,
    CheckInTime DATETIME2 NULL,
    CheckOutTime DATETIME2 NULL,
    WorkedHours DECIMAL(6,2) NOT NULL DEFAULT 0 CHECK (WorkedHours >= 0),
    LateMinutes INT NOT NULL DEFAULT 0 CHECK (LateMinutes >= 0),
    Status VARCHAR(20) NOT NULL DEFAULT 'OnTime' CHECK (Status IN ('OnTime','Late','Absent','Leave')),
    HourlyRateSnapshot DECIMAL(18,2) NOT NULL DEFAULT 0,
    CalculatedPay DECIMAL(18,2) NOT NULL DEFAULT 0,
    Note NVARCHAR(250) NULL,
    CONSTRAINT UQ_Attendance_Staff_Date UNIQUE (StaffId, WorkDate)
);

-- 8. Hạng thành viên (Loyalty & Credit)
CREATE TABLE dbo.MembershipTiers (
    TierId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(80) NOT NULL,
    MinPoints INT NOT NULL DEFAULT 0 CHECK (MinPoints >= 0),
    DiscountPercent DECIMAL(5,2) NOT NULL DEFAULT 0 CHECK (DiscountPercent >= 0 AND DiscountPercent <= 100),
    MonthlyFreeCredits DECIMAL(6,2) NOT NULL DEFAULT 0,
    BadgeColor VARCHAR(20) NOT NULL DEFAULT '#64748b',
    Description NVARCHAR(300) NULL
);

-- 9. Khách hàng / Thành viên
CREATE TABLE dbo.Members (
    MemberId INT IDENTITY(1,1) PRIMARY KEY,
    MemberCode VARCHAR(20) NOT NULL UNIQUE,
    FullName NVARCHAR(120) NOT NULL,
    Gender NVARCHAR(10) NOT NULL DEFAULT N'Nam',
    DateOfBirth DATE NULL,
    Phone VARCHAR(20) NOT NULL,
    Email VARCHAR(120) NOT NULL UNIQUE,
    CompanyName NVARCHAR(150) NULL,
    IdentityNumber VARCHAR(20) NULL,
    PasswordHash NVARCHAR(256) NOT NULL,
    Points INT NOT NULL DEFAULT 0 CHECK (Points >= 0),
    CreditHoursBalance DECIMAL(8,2) NOT NULL DEFAULT 0 CHECK (CreditHoursBalance >= 0),
    TierId INT NOT NULL FOREIGN KEY REFERENCES dbo.MembershipTiers(TierId),
    RegisteredAt DATETIME2 NOT NULL DEFAULT GETDATE(),
    IsActive BIT NOT NULL DEFAULT 1
);

-- 10. Loại không gian
CREATE TABLE dbo.SpaceTypes (
    SpaceTypeId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(30) NOT NULL UNIQUE,
    NameVi NVARCHAR(100) NOT NULL,
    NameEn NVARCHAR(100) NOT NULL,
    BaseHourlyRate DECIMAL(18,2) NOT NULL CHECK (BaseHourlyRate >= 0),
    ColorHex VARCHAR(20) NOT NULL DEFAULT '#3b82f6',
    Description NVARCHAR(300) NULL
);

-- 11. Không gian / Bàn / Phòng trên Bản đồ 2D
CREATE TABLE dbo.Spaces (
    SpaceId INT IDENTITY(1,1) PRIMARY KEY,
    SpaceCode VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(100) NOT NULL,
    BranchId INT NOT NULL FOREIGN KEY REFERENCES dbo.Branches(BranchId),
    SpaceTypeId INT NOT NULL FOREIGN KEY REFERENCES dbo.SpaceTypes(SpaceTypeId),
    FloorLevel INT NOT NULL DEFAULT 1,
    Capacity INT NOT NULL DEFAULT 1 CHECK (Capacity > 0),
    HourlyRate DECIMAL(18,2) NOT NULL CHECK (HourlyRate >= 0),
    PosX INT NOT NULL DEFAULT 0,
    PosY INT NOT NULL DEFAULT 0,
    Width INT NOT NULL DEFAULT 100,
    Height INT NOT NULL DEFAULT 80,
    Amenities NVARCHAR(300) NULL,
    Status VARCHAR(20) NOT NULL DEFAULT 'Available' CHECK (Status IN ('Available','Maintenance','Inactive'))
);

-- 12. Quy tắc định giá động theo khung giờ / ngày
CREATE TABLE dbo.PricingRules (
    RuleId INT IDENTITY(1,1) PRIMARY KEY,
    Name NVARCHAR(120) NOT NULL,
    SpaceTypeId INT NULL FOREIGN KEY REFERENCES dbo.SpaceTypes(SpaceTypeId),
    DayScope VARCHAR(20) NOT NULL DEFAULT 'All' CHECK (DayScope IN ('All','Weekday','Weekend')),
    StartHour INT NOT NULL CHECK (StartHour >= 0 AND StartHour <= 23),
    EndHour INT NOT NULL CHECK (EndHour >= 1 AND EndHour <= 24),
    Multiplier DECIMAL(5,2) NOT NULL DEFAULT 1.00 CHECK (Multiplier > 0),
    IsActive BIT NOT NULL DEFAULT 1,
    CONSTRAINT CK_PricingRules_Hours CHECK (EndHour > StartHour)
);

-- 13. Chương trình Khuyến mãi / Voucher
CREATE TABLE dbo.Promotions (
    PromotionId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(30) NOT NULL UNIQUE,
    Title NVARCHAR(150) NOT NULL,
    Description NVARCHAR(400) NULL,
    DiscountPercent DECIMAL(5,2) NOT NULL CHECK (DiscountPercent > 0 AND DiscountPercent <= 100),
    MinTierId INT NULL FOREIGN KEY REFERENCES dbo.MembershipTiers(TierId),
    StartDate DATETIME2 NOT NULL,
    EndDate DATETIME2 NOT NULL,
    UsageLimit INT NOT NULL DEFAULT 100,
    UsedCount INT NOT NULL DEFAULT 0,
    IsActive BIT NOT NULL DEFAULT 1,
    CONSTRAINT CK_Promotions_Dates CHECK (EndDate >= StartDate)
);

-- 14. Đơn Đặt chỗ / Phòng họp / Sự kiện (QR Pass + Overtime + Concurrency)
CREATE TABLE dbo.Bookings (
    BookingId INT IDENTITY(1,1) PRIMARY KEY,
    BookingCode VARCHAR(25) NOT NULL UNIQUE,
    MemberId INT NOT NULL FOREIGN KEY REFERENCES dbo.Members(MemberId),
    SpaceId INT NOT NULL FOREIGN KEY REFERENCES dbo.Spaces(SpaceId),
    StaffId INT NULL FOREIGN KEY REFERENCES dbo.Staff(StaffId),
    StartTime DATETIME2 NOT NULL,
    EndTime DATETIME2 NOT NULL,
    ActualCheckIn DATETIME2 NULL,
    ActualCheckOut DATETIME2 NULL,
    QrToken VARCHAR(64) NOT NULL UNIQUE,
    Status VARCHAR(20) NOT NULL DEFAULT 'Confirmed'
        CHECK (Status IN ('Pending','Confirmed','CheckedIn','Completed','Cancelled','NoShow')),
    BaseAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    EquipmentAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    DiscountAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    CreditsUsed DECIMAL(8,2) NOT NULL DEFAULT 0,
    OvertimeMinutes INT NOT NULL DEFAULT 0,
    OvertimeFee DECIMAL(18,2) NOT NULL DEFAULT 0,
    TotalAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    PromotionId INT NULL FOREIGN KEY REFERENCES dbo.Promotions(PromotionId),
    Notes NVARCHAR(400) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETDATE(),
    RowVersion ROWVERSION NOT NULL,
    CONSTRAINT CK_Bookings_Time CHECK (EndTime > StartTime)
);

CREATE INDEX IX_Bookings_Space_Time ON dbo.Bookings(SpaceId, StartTime, EndTime, Status);
CREATE INDEX IX_Bookings_Member ON dbo.Bookings(MemberId, CreatedAt DESC);

-- 15. Thiết bị cho thuê & hạ tầng
CREATE TABLE dbo.Equipment (
    EquipmentId INT IDENTITY(1,1) PRIMARY KEY,
    EquipmentCode VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(120) NOT NULL,
    Category NVARCHAR(60) NOT NULL,
    BranchId INT NOT NULL FOREIGN KEY REFERENCES dbo.Branches(BranchId),
    HourlyRentalRate DECIMAL(18,2) NOT NULL DEFAULT 0 CHECK (HourlyRentalRate >= 0),
    TotalQuantity INT NOT NULL DEFAULT 1 CHECK (TotalQuantity >= 0),
    AvailableQuantity INT NOT NULL DEFAULT 1 CHECK (AvailableQuantity >= 0),
    ConditionStatus VARCHAR(25) NOT NULL DEFAULT 'Good'
        CHECK (ConditionStatus IN ('Good','NeedsCheck','UnderMaintenance'))
);

-- 16. Chi tiết thuê thiết bị trong Booking
CREATE TABLE dbo.BookingEquipment (
    BookingId INT NOT NULL FOREIGN KEY REFERENCES dbo.Bookings(BookingId) ON DELETE CASCADE,
    EquipmentId INT NOT NULL FOREIGN KEY REFERENCES dbo.Equipment(EquipmentId),
    Quantity INT NOT NULL DEFAULT 1 CHECK (Quantity > 0),
    UnitRateSnapshot DECIMAL(18,2) NOT NULL DEFAULT 0,
    LineTotal DECIMAL(18,2) NOT NULL DEFAULT 0,
    PRIMARY KEY (BookingId, EquipmentId)
);

-- 17. Phiếu Bảo trì thiết bị & sự cố không gian
CREATE TABLE dbo.MaintenanceTickets (
    TicketId INT IDENTITY(1,1) PRIMARY KEY,
    TicketCode VARCHAR(25) NOT NULL UNIQUE,
    SpaceId INT NULL FOREIGN KEY REFERENCES dbo.Spaces(SpaceId),
    EquipmentId INT NULL FOREIGN KEY REFERENCES dbo.Equipment(EquipmentId),
    ReportedByStaffId INT NOT NULL FOREIGN KEY REFERENCES dbo.Staff(StaffId),
    AssignedToStaffId INT NULL FOREIGN KEY REFERENCES dbo.Staff(StaffId),
    Title NVARCHAR(150) NOT NULL,
    Description NVARCHAR(500) NULL,
    Priority VARCHAR(20) NOT NULL DEFAULT 'Medium' CHECK (Priority IN ('Low','Medium','High','Critical')),
    Status VARCHAR(20) NOT NULL DEFAULT 'Open' CHECK (Status IN ('Open','InProgress','Resolved')),
    EstimatedCost DECIMAL(18,2) NOT NULL DEFAULT 0,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETDATE(),
    ResolvedAt DATETIME2 NULL
);

-- 18. Thực đơn Quầy Pantry & Teabreak
CREATE TABLE dbo.PantryItems (
    ItemId INT IDENTITY(1,1) PRIMARY KEY,
    ItemCode VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(120) NOT NULL,
    Category NVARCHAR(50) NOT NULL,
    UnitPrice DECIMAL(18,2) NOT NULL CHECK (UnitPrice >= 0),
    StockQuantity INT NOT NULL DEFAULT 0 CHECK (StockQuantity >= 0),
    LowStockThreshold INT NOT NULL DEFAULT 10,
    ImageEmoji NVARCHAR(10) NOT NULL DEFAULT N'☕',
    IsActive BIT NOT NULL DEFAULT 1
);

-- 19. Hóa đơn Quầy POS Pantry
CREATE TABLE dbo.PantryOrders (
    OrderId INT IDENTITY(1,1) PRIMARY KEY,
    OrderCode VARCHAR(25) NOT NULL UNIQUE,
    MemberId INT NULL FOREIGN KEY REFERENCES dbo.Members(MemberId),
    StaffId INT NOT NULL FOREIGN KEY REFERENCES dbo.Staff(StaffId),
    BookingId INT NULL FOREIGN KEY REFERENCES dbo.Bookings(BookingId),
    OrderDate DATETIME2 NOT NULL DEFAULT GETDATE(),
    SubTotal DECIMAL(18,2) NOT NULL DEFAULT 0,
    DiscountAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    TotalAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    PaymentMethod VARCHAR(30) NOT NULL DEFAULT 'QR_Transfer'
);

-- 20. Chi tiết Hóa đơn Pantry
CREATE TABLE dbo.PantryOrderItems (
    OrderId INT NOT NULL FOREIGN KEY REFERENCES dbo.PantryOrders(OrderId) ON DELETE CASCADE,
    ItemId INT NOT NULL FOREIGN KEY REFERENCES dbo.PantryItems(ItemId),
    Quantity INT NOT NULL CHECK (Quantity > 0),
    UnitPriceSnapshot DECIMAL(18,2) NOT NULL,
    LineTotal DECIMAL(18,2) NOT NULL,
    PRIMARY KEY (OrderId, ItemId)
);

-- 21. Bảng Tham số hệ thống động
CREATE TABLE dbo.SystemParameters (
    ParamKey VARCHAR(60) PRIMARY KEY,
    ParamValue NVARCHAR(150) NOT NULL,
    Description NVARCHAR(300) NOT NULL,
    UpdatedAt DATETIME2 NOT NULL DEFAULT GETDATE()
);
GO
