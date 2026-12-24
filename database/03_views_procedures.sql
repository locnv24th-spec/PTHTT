-- =============================================================================
-- AUTOVERSE ENTERPRISE - VIEWS & STORED PROCEDURES DOANH NGHIỆP
-- File: 03_views_procedures.sql
-- =============================================================================

USE AutoVerseDB;
GO

-- View 1: Tổng hợp Doanh thu & Lợi nhuận theo Loại nhiên liệu (EV vs Hybrid vs Petrol)
CREATE OR ALTER VIEW dbo.vw_SalesByFuelType AS
SELECT
    vm.FuelType,
    COUNT(vo.OrderId) AS OrderCount,
    ISNULL(SUM(vo.TotalOnRoadPrice), 0) AS GrossSalesRevenue,
    ISNULL(SUM(vo.TotalOnRoadPrice - vi.CostPrice - vo.RegistrationTax), 0) AS EstimatedGrossProfit,
    ISNULL(SUM(vo.SalesCommissionAmount), 0) AS TotalCommission
FROM dbo.VehicleOrders vo
JOIN dbo.VehicleInventory vi ON vo.InventoryId = vi.InventoryId
JOIN dbo.VehicleModels vm ON vi.ModelId = vm.ModelId
WHERE vo.Status <> 'Cancelled'
GROUP BY vm.FuelType;
GO

-- View 2: Hiệu suất Doanh số & Hoa hồng theo Nhân viên Kinh doanh
CREATE OR ALTER VIEW dbo.vw_EmployeePayrollCommission AS
SELECT
    e.EmployeeId,
    e.EmployeeCode,
    e.FullName,
    d.Name AS DepartmentName,
    r.Name AS RoleName,
    r.BaseMonthlySalary,
    r.CommissionRatePercent,
    COUNT(vo.OrderId) AS VehiclesSold,
    ISNULL(SUM(vo.TotalOnRoadPrice), 0) AS TotalSalesVolume,
    ISNULL(SUM(vo.SalesCommissionAmount), 0) AS CommissionEarned,
    r.BaseMonthlySalary + ISNULL(SUM(vo.SalesCommissionAmount), 0) AS TotalEstimatedPay
FROM dbo.Employees e
JOIN dbo.Departments d ON e.DepartmentId = d.DepartmentId
JOIN dbo.Roles r ON e.RoleId = r.RoleId
LEFT JOIN dbo.VehicleOrders vo ON e.EmployeeId = vo.SalesEmployeeId AND vo.Status <> 'Cancelled'
GROUP BY e.EmployeeId, e.EmployeeCode, e.FullName, d.Name, r.Name, r.BaseMonthlySalary, r.CommissionRatePercent;
GO

-- Stored Procedure: Tự động nâng hạng Khách hàng VIP sau giao dịch mua xe / dịch vụ
CREATE OR ALTER PROCEDURE dbo.sp_UpgradeCustomerVipTier
    @CustomerId INT
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Pts INT;
    SELECT @Pts = LoyaltyPoints FROM dbo.Customers WHERE CustomerId = @CustomerId;

    UPDATE dbo.Customers
    SET VipTier = CASE
        WHEN @Pts >= 15000 THEN 'Platinum'
        WHEN @Pts >= 5000  THEN 'Gold'
        ELSE 'Silver'
    END
    WHERE CustomerId = @CustomerId;
END;
GO
