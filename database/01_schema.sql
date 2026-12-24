-- =============================================================================
-- AUTOVERSE ENTERPRISE - HỆ SINH THÁI SHOWROOM XE XĂNG & XE ĐIỆN + DMS/ERP + AI
-- File: 01_schema.sql
-- DBMS: Microsoft SQL Server 2022/2025 Express
-- Quy mô: 24 Bảng chuẩn hóa 3NF cho Doanh nghiệp Kinh doanh & Dịch vụ Ô tô
-- =============================================================================

IF DB_ID(N'AutoVerseDB') IS NULL
BEGIN
    CREATE DATABASE AutoVerseDB;
END
GO

USE AutoVerseDB;
GO

-- Drop theo thứ tự khóa ngoại nếu khởi tạo lại
IF OBJECT_ID(N'dbo.AiConversations', N'U') IS NOT NULL DROP TABLE dbo.AiConversations;
IF OBJECT_ID(N'dbo.ServiceOrderParts', N'U') IS NOT NULL DROP TABLE dbo.ServiceOrderParts;
IF OBJECT_ID(N'dbo.ServiceAppointments', N'U') IS NOT NULL DROP TABLE dbo.ServiceAppointments;
IF OBJECT_ID(N'dbo.PartsInventory', N'U') IS NOT NULL DROP TABLE dbo.PartsInventory;
IF OBJECT_ID(N'dbo.ChargingStations', N'U') IS NOT NULL DROP TABLE dbo.ChargingStations;
IF OBJECT_ID(N'dbo.VehicleOrders', N'U') IS NOT NULL DROP TABLE dbo.VehicleOrders;
IF OBJECT_ID(N'dbo.Promotions', N'U') IS NOT NULL DROP TABLE dbo.Promotions;
IF OBJECT_ID(N'dbo.TradeInRequests', N'U') IS NOT NULL DROP TABLE dbo.TradeInRequests;
IF OBJECT_ID(N'dbo.TestDriveBookings', N'U') IS NOT NULL DROP TABLE dbo.TestDriveBookings;
IF OBJECT_ID(N'dbo.SalesLeads', N'U') IS NOT NULL DROP TABLE dbo.SalesLeads;
IF OBJECT_ID(N'dbo.Customers', N'U') IS NOT NULL DROP TABLE dbo.Customers;
IF OBJECT_ID(N'dbo.VehicleInventory', N'U') IS NOT NULL DROP TABLE dbo.VehicleInventory;
IF OBJECT_ID(N'dbo.VehicleTrimsAndColors', N'U') IS NOT NULL DROP TABLE dbo.VehicleTrimsAndColors;
IF OBJECT_ID(N'dbo.VehicleModels', N'U') IS NOT NULL DROP TABLE dbo.VehicleModels;
IF OBJECT_ID(N'dbo.VehicleCategories', N'U') IS NOT NULL DROP TABLE dbo.VehicleCategories;
IF OBJECT_ID(N'dbo.Brands', N'U') IS NOT NULL DROP TABLE dbo.Brands;
IF OBJECT_ID(N'dbo.Attendances', N'U') IS NOT NULL DROP TABLE dbo.Attendances;
IF OBJECT_ID(N'dbo.Employees', N'U') IS NOT NULL DROP TABLE dbo.Employees;
IF OBJECT_ID(N'dbo.RolePermissions', N'U') IS NOT NULL DROP TABLE dbo.RolePermissions;
IF OBJECT_ID(N'dbo.Features', N'U') IS NOT NULL DROP TABLE dbo.Features;
IF OBJECT_ID(N'dbo.Roles', N'U') IS NOT NULL DROP TABLE dbo.Roles;
IF OBJECT_ID(N'dbo.Departments', N'U') IS NOT NULL DROP TABLE dbo.Departments;
IF OBJECT_ID(N'dbo.Showrooms', N'U') IS NOT NULL DROP TABLE dbo.Showrooms;
IF OBJECT_ID(N'dbo.SystemSettings', N'U') IS NOT NULL DROP TABLE dbo.SystemSettings;
GO

-- 1. Hệ thống Showroom & Xưởng dịch vụ (Đa chi nhánh)
CREATE TABLE dbo.Showrooms (
    ShowroomId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(140) NOT NULL,
    City NVARCHAR(80) NOT NULL,
    Address NVARCHAR(250) NOT NULL,
    Hotline VARCHAR(25) NOT NULL,
    HasEvSupercharger BIT NOT NULL DEFAULT 1,
    HasServiceCenter BIT NOT NULL DEFAULT 1,
    IsActive BIT NOT NULL DEFAULT 1
);

-- 2. Phòng ban Doanh nghiệp
CREATE TABLE dbo.Departments (
    DepartmentId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(100) NOT NULL,
    Description NVARCHAR(300) NULL
);

-- 3. Chức vụ / Vai trò (Có lương cơ bản & % Hoa hồng bán xe)
CREATE TABLE dbo.Roles (
    RoleId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(30) NOT NULL UNIQUE,
    Name NVARCHAR(100) NOT NULL,
    IsExecutive BIT NOT NULL DEFAULT 0,
    BaseMonthlySalary DECIMAL(18,2) NOT NULL DEFAULT 12000000,
    CommissionRatePercent DECIMAL(5,2) NOT NULL DEFAULT 0
);

-- 4. Danh mục 16 Chức năng Doanh nghiệp (RBAC)
CREATE TABLE dbo.Features (
    FeatureId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(50) NOT NULL UNIQUE,
    NameVi NVARCHAR(120) NOT NULL,
    NameEn NVARCHAR(120) NOT NULL,
    ModuleGroup NVARCHAR(60) NOT NULL
);

-- 5. Ma trận Phân quyền Động (Roles x Features)
CREATE TABLE dbo.RolePermissions (
    RoleId INT NOT NULL FOREIGN KEY REFERENCES dbo.Roles(RoleId) ON DELETE CASCADE,
    FeatureId INT NOT NULL FOREIGN KEY REFERENCES dbo.Features(FeatureId) ON DELETE CASCADE,
    CanView BIT NOT NULL DEFAULT 1,
    CanEdit BIT NOT NULL DEFAULT 0,
    PRIMARY KEY (RoleId, FeatureId)
);

-- 6. Nhân sự Doanh nghiệp
CREATE TABLE dbo.Employees (
    EmployeeId INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeCode VARCHAR(20) NOT NULL UNIQUE,
    FullName NVARCHAR(120) NOT NULL,
    Gender NVARCHAR(10) NOT NULL DEFAULT N'Nam',
    Phone VARCHAR(20) NOT NULL,
    Email VARCHAR(120) NOT NULL UNIQUE,
    PasswordHash NVARCHAR(256) NOT NULL,
    HireDate DATE NOT NULL DEFAULT CAST(GETDATE() AS DATE),
    ShowroomId INT NOT NULL FOREIGN KEY REFERENCES dbo.Showrooms(ShowroomId),
    DepartmentId INT NOT NULL FOREIGN KEY REFERENCES dbo.Departments(DepartmentId),
    RoleId INT NOT NULL FOREIGN KEY REFERENCES dbo.Roles(RoleId),
    SalesTargetMonthly DECIMAL(18,2) NOT NULL DEFAULT 0,
    IsActive BIT NOT NULL DEFAULT 1
);

-- 7. Chấm công Nhân sự
CREATE TABLE dbo.Attendances (
    AttendanceId INT IDENTITY(1,1) PRIMARY KEY,
    EmployeeId INT NOT NULL FOREIGN KEY REFERENCES dbo.Employees(EmployeeId),
    WorkDate DATE NOT NULL,
    CheckInTime DATETIME2 NULL,
    CheckOutTime DATETIME2 NULL,
    WorkedHours DECIMAL(6,2) NOT NULL DEFAULT 0,
    Status VARCHAR(20) NOT NULL DEFAULT 'OnTime' CHECK (Status IN ('OnTime','Late','Absent','Leave')),
    Note NVARCHAR(250) NULL,
    CONSTRAINT UQ_Emp_WorkDate UNIQUE (EmployeeId, WorkDate)
);

-- 8. Thương hiệu / Hãng xe
CREATE TABLE dbo.Brands (
    BrandId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(20) NOT NULL UNIQUE,
    Name NVARCHAR(80) NOT NULL,
    Country NVARCHAR(60) NOT NULL,
    Segment NVARCHAR(50) NOT NULL, -- Luxury, Flagship EV, Performance
    Tagline NVARCHAR(200) NULL
);

-- 9. Phân khúc / Dòng dáng xe
CREATE TABLE dbo.VehicleCategories (
    CategoryId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(30) NOT NULL UNIQUE,
    NameVi NVARCHAR(100) NOT NULL,
    NameEn NVARCHAR(100) NOT NULL
);

-- 10. Danh mục Mẫu xe (Hỗ trợ đầy đủ thông số Xe Điện EV, Hybrid PHEV và Xe Xăng Petrol)
CREATE TABLE dbo.VehicleModels (
    ModelId INT IDENTITY(1,1) PRIMARY KEY,
    ModelCode VARCHAR(30) NOT NULL UNIQUE,
    Name NVARCHAR(140) NOT NULL,
    BrandId INT NOT NULL FOREIGN KEY REFERENCES dbo.Brands(BrandId),
    CategoryId INT NOT NULL FOREIGN KEY REFERENCES dbo.VehicleCategories(CategoryId),
    FuelType VARCHAR(20) NOT NULL CHECK (FuelType IN ('EV','Hybrid','Petrol')),
    BasePrice DECIMAL(18,2) NOT NULL CHECK (BasePrice > 0),
    Horsepower INT NOT NULL,
    TorqueNm INT NOT NULL DEFAULT 400,
    ZeroToHundredSec DECIMAL(4,1) NOT NULL,
    RangeKm INT NOT NULL, -- Quãng đường 1 lần sạc đầy (EV) hoặc 1 bình xăng (ICE/Hybrid)
    BatteryKwh DECIMAL(6,1) NULL, -- Dành cho EV / Hybrid
    FastChargeMins INT NULL, -- Thời gian sạc 10-80% (EV)
    FuelConsumptionLPer100Km DECIMAL(5,2) NULL, -- Lít/100km cho Petrol / Hybrid
    EnergyConsumptionKwhPer100Km DECIMAL(5,2) NULL, -- kWh/100km cho EV
    Seats INT NOT NULL DEFAULT 5,
    Drivetrain VARCHAR(20) NOT NULL DEFAULT 'AWD',
    Transmission NVARCHAR(60) NOT NULL DEFAULT N'1 cấp điện tử',
    WarrantyYears INT NOT NULL DEFAULT 5,
    ImageUrl NVARCHAR(300) NOT NULL,
    HeroTagline NVARCHAR(220) NULL,
    Description NVARCHAR(1000) NULL,
    IsFeatured BIT NOT NULL DEFAULT 0,
    IsActive BIT NOT NULL DEFAULT 1
);

-- 11. Cấu hình Màu sơn, Gói Nội thất & Mâm xe (Configurator)
CREATE TABLE dbo.VehicleTrimsAndColors (
    TrimOptionId INT IDENTITY(1,1) PRIMARY KEY,
    ModelId INT NOT NULL FOREIGN KEY REFERENCES dbo.VehicleModels(ModelId) ON DELETE CASCADE,
    OptionType VARCHAR(20) NOT NULL CHECK (OptionType IN ('Color','Interior','Wheel','TechPackage')),
    OptionName NVARCHAR(100) NOT NULL,
    ColorHex VARCHAR(20) NULL,
    PriceDelta DECIMAL(18,2) NOT NULL DEFAULT 0
);

-- 12. Kho xe Thực tế theo Số khung VIN (DMS Inventory)
CREATE TABLE dbo.VehicleInventory (
    InventoryId INT IDENTITY(1,1) PRIMARY KEY,
    VinNumber VARCHAR(32) NOT NULL UNIQUE,
    ModelId INT NOT NULL FOREIGN KEY REFERENCES dbo.VehicleModels(ModelId),
    ShowroomId INT NOT NULL FOREIGN KEY REFERENCES dbo.Showrooms(ShowroomId),
    ExteriorColor NVARCHAR(60) NOT NULL,
    InteriorTrim NVARCHAR(80) NOT NULL,
    ManufactureYear INT NOT NULL DEFAULT 2026,
    CostPrice DECIMAL(18,2) NOT NULL,
    SellingPrice DECIMAL(18,2) NOT NULL,
    Status VARCHAR(25) NOT NULL DEFAULT 'ShowroomDisplay'
        CHECK (Status IN ('ShowroomDisplay','InStock','TestDriveFleet','Reserved','Sold')),
    OdometerKm INT NOT NULL DEFAULT 0,
    BatterySoHPercent DECIMAL(5,2) NULL, -- Sức khỏe pin (%) với EV/Hybrid
    ArrivedDate DATE NOT NULL DEFAULT CAST(GETDATE() AS DATE)
);

-- 13. Khách hàng (Đồng bộ chung Web + Mobile App + CRM Doanh nghiệp)
CREATE TABLE dbo.Customers (
    CustomerId INT IDENTITY(1,1) PRIMARY KEY,
    CustomerCode VARCHAR(20) NOT NULL UNIQUE,
    FullName NVARCHAR(120) NOT NULL,
    Phone VARCHAR(20) NOT NULL,
    Email VARCHAR(120) NOT NULL UNIQUE,
    City NVARCHAR(80) NULL,
    PasswordHash NVARCHAR(256) NOT NULL,
    VipTier VARCHAR(20) NOT NULL DEFAULT 'Silver' CHECK (VipTier IN ('Silver','Gold','Platinum')),
    LoyaltyPoints INT NOT NULL DEFAULT 0,
    PreferredFuelType VARCHAR(20) NULL,
    RegisteredAt DATETIME2 NOT NULL DEFAULT GETDATE(),
    IsActive BIT NOT NULL DEFAULT 1
);

-- 14. CRM Sales Pipeline (Quản lý Khách hàng Tiềm năng)
CREATE TABLE dbo.SalesLeads (
    LeadId INT IDENTITY(1,1) PRIMARY KEY,
    LeadCode VARCHAR(25) NOT NULL UNIQUE,
    CustomerId INT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
    FullName NVARCHAR(120) NOT NULL,
    Phone VARCHAR(20) NOT NULL,
    Email VARCHAR(120) NULL,
    InterestedModelId INT NULL FOREIGN KEY REFERENCES dbo.VehicleModels(ModelId),
    AssignedSalesId INT NULL FOREIGN KEY REFERENCES dbo.Employees(EmployeeId),
    SourceChannel VARCHAR(30) NOT NULL DEFAULT 'WebShowroom'
        CHECK (SourceChannel IN ('WebShowroom','MobileApp','AiCopilot','WalkIn','Hotline')),
    Stage VARCHAR(30) NOT NULL DEFAULT 'New'
        CHECK (Stage IN ('New','Contacted','TestDriveScheduled','Negotiating','Won','Lost')),
    BudgetMax DECIMAL(18,2) NULL,
    Notes NVARCHAR(500) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETDATE(),
    UpdatedAt DATETIME2 NOT NULL DEFAULT GETDATE()
);

-- 15. Đặt lịch Lái thử tại Showroom + Mã QR Check-in
CREATE TABLE dbo.TestDriveBookings (
    BookingId INT IDENTITY(1,1) PRIMARY KEY,
    BookingCode VARCHAR(25) NOT NULL UNIQUE,
    CustomerId INT NOT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
    ModelId INT NOT NULL FOREIGN KEY REFERENCES dbo.VehicleModels(ModelId),
    ShowroomId INT NOT NULL FOREIGN KEY REFERENCES dbo.Showrooms(ShowroomId),
    AssignedSalesId INT NULL FOREIGN KEY REFERENCES dbo.Employees(EmployeeId),
    ScheduledAt DATETIME2 NOT NULL,
    QrCodeToken VARCHAR(64) NOT NULL UNIQUE,
    SourcePlatform VARCHAR(20) NOT NULL DEFAULT 'Web' CHECK (SourcePlatform IN ('Web','MobileApp','Showroom')),
    Status VARCHAR(20) NOT NULL DEFAULT 'Scheduled'
        CHECK (Status IN ('Scheduled','CheckedIn','Completed','Cancelled')),
    CustomerRating INT NULL CHECK (CustomerRating IS NULL OR (CustomerRating >= 1 AND CustomerRating <= 5)),
    Feedback NVARCHAR(400) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETDATE()
);

-- 16. Yêu cầu Định giá Thu cũ Đổi mới (Trade-In)
CREATE TABLE dbo.TradeInRequests (
    TradeInId INT IDENTITY(1,1) PRIMARY KEY,
    RequestCode VARCHAR(25) NOT NULL UNIQUE,
    CustomerId INT NOT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
    CurrentVehicleMake NVARCHAR(80) NOT NULL,
    CurrentVehicleModel NVARCHAR(100) NOT NULL,
    ManufactureYear INT NOT NULL,
    OdometerKm INT NOT NULL,
    ConditionGrade VARCHAR(20) NOT NULL CHECK (ConditionGrade IN ('Excellent','Good','Fair')),
    EstimatedValue DECIMAL(18,2) NOT NULL,
    TargetModelId INT NULL FOREIGN KEY REFERENCES dbo.VehicleModels(ModelId),
    Status VARCHAR(20) NOT NULL DEFAULT 'Pending' CHECK (Status IN ('Pending','Approved','Applied','Rejected')),
    CreatedAt DATETIME2 NOT NULL DEFAULT GETDATE()
);

-- 17. Khuyến mãi & Ưu đãi Doanh nghiệp
CREATE TABLE dbo.Promotions (
    PromotionId INT IDENTITY(1,1) PRIMARY KEY,
    Code VARCHAR(30) NOT NULL UNIQUE,
    Title NVARCHAR(150) NOT NULL,
    Description NVARCHAR(400) NULL,
    ApplicableFuelType VARCHAR(20) NOT NULL DEFAULT 'All' CHECK (ApplicableFuelType IN ('All','EV','Hybrid','Petrol')),
    DiscountAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    DiscountPercent DECIMAL(5,2) NOT NULL DEFAULT 0,
    StartDate DATETIME2 NOT NULL,
    EndDate DATETIME2 NOT NULL,
    IsActive BIT NOT NULL DEFAULT 1
);

-- 18. Đơn Đặt cọc & Hợp đồng Mua bán Xe (Gắn số VIN + Trả góp Ngân hàng + Hoa hồng Sales)
CREATE TABLE dbo.VehicleOrders (
    OrderId INT IDENTITY(1,1) PRIMARY KEY,
    OrderCode VARCHAR(25) NOT NULL UNIQUE,
    CustomerId INT NOT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
    InventoryId INT NOT NULL FOREIGN KEY REFERENCES dbo.VehicleInventory(InventoryId),
    SalesEmployeeId INT NULL FOREIGN KEY REFERENCES dbo.Employees(EmployeeId),
    PromotionId INT NULL FOREIGN KEY REFERENCES dbo.Promotions(PromotionId),
    ConfiguredOptionsJson NVARCHAR(500) NULL,
    VehicleBasePrice DECIMAL(18,2) NOT NULL,
    OptionsPrice DECIMAL(18,2) NOT NULL DEFAULT 0,
    DiscountAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    TradeInDeduction DECIMAL(18,2) NOT NULL DEFAULT 0,
    RegistrationTax DECIMAL(18,2) NOT NULL DEFAULT 0,
    TotalOnRoadPrice DECIMAL(18,2) NOT NULL,
    DepositAmount DECIMAL(18,2) NOT NULL,
    PaymentType VARCHAR(20) NOT NULL DEFAULT 'Full' CHECK (PaymentType IN ('Full','Installment')),
    LoanTermMonths INT NULL,
    InterestRatePercent DECIMAL(5,2) NULL,
    MonthlyInstallment DECIMAL(18,2) NULL,
    SalesCommissionAmount DECIMAL(18,2) NOT NULL DEFAULT 0,
    SourcePlatform VARCHAR(20) NOT NULL DEFAULT 'Web' CHECK (SourcePlatform IN ('Web','MobileApp','Showroom')),
    Status VARCHAR(25) NOT NULL DEFAULT 'Deposited'
        CHECK (Status IN ('Deposited','ContractSigned','FinancingApproved','Delivered','Cancelled')),
    CreatedAt DATETIME2 NOT NULL DEFAULT GETDATE(),
    DeliveredAt DATETIME2 NULL,
    RowVersion ROWVERSION NOT NULL
);

-- 19. Trạm Sạc Siêu nhanh EV tại Showroom
CREATE TABLE dbo.ChargingStations (
    StationId INT IDENTITY(1,1) PRIMARY KEY,
    StationCode VARCHAR(25) NOT NULL UNIQUE,
    ShowroomId INT NOT NULL FOREIGN KEY REFERENCES dbo.Showrooms(ShowroomId),
    Name NVARCHAR(100) NOT NULL,
    PowerKw INT NOT NULL DEFAULT 180,
    ConnectorType VARCHAR(30) NOT NULL DEFAULT 'CCS2 DC Fast',
    PricePerKwh DECIMAL(18,2) NOT NULL DEFAULT 3858,
    Status VARCHAR(20) NOT NULL DEFAULT 'Available' CHECK (Status IN ('Available','Charging','Maintenance'))
);

-- 20. Kho Phụ tùng Xe Xăng & Linh kiện Pin/Sạc Xe Điện
CREATE TABLE dbo.PartsInventory (
    PartId INT IDENTITY(1,1) PRIMARY KEY,
    PartCode VARCHAR(25) NOT NULL UNIQUE,
    Name NVARCHAR(140) NOT NULL,
    Category NVARCHAR(60) NOT NULL, -- EV Battery/Charger, Engine Oil, Brakes, Tires, Cabin
    ApplicableFuelType VARCHAR(20) NOT NULL DEFAULT 'All',
    UnitPrice DECIMAL(18,2) NOT NULL,
    StockQuantity INT NOT NULL DEFAULT 0 CHECK (StockQuantity >= 0),
    LowStockThreshold INT NOT NULL DEFAULT 10
);

-- 21. Lệnh Bảo dưỡng & Sửa chữa Xưởng Dịch vụ (Service Center)
CREATE TABLE dbo.ServiceAppointments (
    ServiceId INT IDENTITY(1,1) PRIMARY KEY,
    ServiceCode VARCHAR(25) NOT NULL UNIQUE,
    CustomerId INT NOT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
    ShowroomId INT NOT NULL FOREIGN KEY REFERENCES dbo.Showrooms(ShowroomId),
    TechnicianId INT NULL FOREIGN KEY REFERENCES dbo.Employees(EmployeeId),
    VehicleName NVARCHAR(140) NOT NULL,
    PlateOrVin VARCHAR(32) NOT NULL,
    FuelType VARCHAR(20) NOT NULL CHECK (FuelType IN ('EV','Hybrid','Petrol')),
    ServiceType NVARCHAR(100) NOT NULL,
    ScheduledAt DATETIME2 NOT NULL,
    BatteryHealthSoH DECIMAL(5,2) NULL,
    LaborCost DECIMAL(18,2) NOT NULL DEFAULT 0,
    PartsCost DECIMAL(18,2) NOT NULL DEFAULT 0,
    TotalCost DECIMAL(18,2) NOT NULL DEFAULT 0,
    Status VARCHAR(25) NOT NULL DEFAULT 'Booked'
        CHECK (Status IN ('Booked','InService','QualityCheck','Completed','Cancelled')),
    Notes NVARCHAR(400) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETDATE()
);

-- 22. Chi tiết Phụ tùng theo Lệnh Dịch vụ
CREATE TABLE dbo.ServiceOrderParts (
    ServiceId INT NOT NULL FOREIGN KEY REFERENCES dbo.ServiceAppointments(ServiceId) ON DELETE CASCADE,
    PartId INT NOT NULL FOREIGN KEY REFERENCES dbo.PartsInventory(PartId),
    Quantity INT NOT NULL CHECK (Quantity > 0),
    UnitPriceSnapshot DECIMAL(18,2) NOT NULL,
    LineTotal DECIMAL(18,2) NOT NULL,
    PRIMARY KEY (ServiceId, PartId)
);

-- 23. Lịch sử Tư vấn AI Copilot (Đồng bộ giữa Web & Mobile App)
CREATE TABLE dbo.AiConversations (
    ConversationId INT IDENTITY(1,1) PRIMARY KEY,
    SessionId VARCHAR(64) NOT NULL,
    CustomerId INT NULL FOREIGN KEY REFERENCES dbo.Customers(CustomerId),
    Channel VARCHAR(20) NOT NULL DEFAULT 'Web' CHECK (Channel IN ('Web','MobileApp')),
    UserMessage NVARCHAR(1000) NOT NULL,
    AiResponse NVARCHAR(MAX) NOT NULL,
    DetectedIntent VARCHAR(50) NULL,
    RecommendedModelCodes NVARCHAR(200) NULL,
    CreatedAt DATETIME2 NOT NULL DEFAULT GETDATE()
);

-- 24. Bảng Cấu hình & Tham số Doanh nghiệp Động
CREATE TABLE dbo.SystemSettings (
    SettingKey VARCHAR(60) PRIMARY KEY,
    SettingValue NVARCHAR(300) NOT NULL,
    Description NVARCHAR(300) NOT NULL,
    UpdatedAt DATETIME2 NOT NULL DEFAULT GETDATE()
);
GO
