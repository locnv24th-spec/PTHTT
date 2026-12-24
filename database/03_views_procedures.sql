-- =============================================================================
-- NEXSPACE HUB - VIEWS & STORED PROCEDURES CHO BÁO CÁO & NGHIỆP VỤ
-- File: 03_views_procedures.sql
-- =============================================================================

USE NexSpaceDB;
GO

-- View 1: Tổng hợp doanh thu hàng ngày (Booking + Pantry)
CREATE OR ALTER VIEW dbo.vw_DailyRevenueSummary AS
SELECT
    CAST(DateKey AS DATE) AS ReportDate,
    SUM(BookingRevenue) AS BookingRevenue,
    SUM(PantryRevenue) AS PantryRevenue,
    SUM(BookingRevenue + PantryRevenue) AS TotalRevenue,
    SUM(BookingCount) AS BookingCount,
    SUM(OrderCount) AS OrderCount
FROM (
    SELECT CAST(CreatedAt AS DATE) AS DateKey, TotalAmount AS BookingRevenue, CAST(0 AS DECIMAL(18,2)) AS PantryRevenue, 1 AS BookingCount, 0 AS OrderCount
    FROM dbo.Bookings WHERE Status NOT IN ('Cancelled','NoShow')
    UNION ALL
    SELECT CAST(OrderDate AS DATE) AS DateKey, CAST(0 AS DECIMAL(18,2)) AS BookingRevenue, TotalAmount AS PantryRevenue, 0 AS BookingCount, 1 AS OrderCount
    FROM dbo.PantryOrders
) t
GROUP BY CAST(DateKey AS DATE);
GO

-- View 2: Thống kê hiệu suất sử dụng theo Không gian
CREATE OR ALTER VIEW dbo.vw_SpaceUtilization AS
SELECT
    s.SpaceId,
    s.SpaceCode,
    s.Name AS SpaceName,
    st.NameVi AS SpaceTypeName,
    COUNT(b.BookingId) AS TotalBookings,
    ISNULL(SUM(DATEDIFF(MINUTE, b.StartTime, b.EndTime)) / 60.0, 0) AS TotalBookedHours,
    ISNULL(SUM(b.TotalAmount), 0) AS TotalRevenue
FROM dbo.Spaces s
JOIN dbo.SpaceTypes st ON s.SpaceTypeId = st.SpaceTypeId
LEFT JOIN dbo.Bookings b ON s.SpaceId = b.SpaceId AND b.Status NOT IN ('Cancelled','NoShow')
GROUP BY s.SpaceId, s.SpaceCode, s.Name, st.NameVi;
GO

-- Stored Procedure: Tự động nâng hạng thành viên dựa trên điểm tích lũy
CREATE OR ALTER PROCEDURE dbo.sp_RecalculateMemberTier
    @MemberId INT
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Points INT;
    SELECT @Points = Points FROM dbo.Members WHERE MemberId = @MemberId;

    DECLARE @NewTierId INT;
    SELECT TOP 1 @NewTierId = TierId
    FROM dbo.MembershipTiers
    WHERE MinPoints <= @Points
    ORDER BY MinPoints DESC;

    IF @NewTierId IS NOT NULL
    BEGIN
        UPDATE dbo.Members SET TierId = @NewTierId WHERE MemberId = @MemberId;
    END
END;
GO
