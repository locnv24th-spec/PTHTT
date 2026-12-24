using System.ComponentModel.DataAnnotations;
using System.ComponentModel.DataAnnotations.Schema;

namespace NexSpace.Api.Models;

public class Branch
{
    public int BranchId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string Address { get; set; } = string.Empty;
    public string Phone { get; set; } = string.Empty;
    public TimeSpan OpenTime { get; set; }
    public TimeSpan CloseTime { get; set; }
    public bool IsActive { get; set; } = true;
}

public class Department
{
    public int DepartmentId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string? Description { get; set; }
}

public class Role
{
    public int RoleId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public bool IsManager { get; set; }
    public decimal BaseHourlyRate { get; set; }
    public ICollection<RolePermission> RolePermissions { get; set; } = new List<RolePermission>();
}

public class Feature
{
    public int FeatureId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string NameVi { get; set; } = string.Empty;
    public string NameEn { get; set; } = string.Empty;
    public string ModuleGroup { get; set; } = string.Empty;
}

public class RolePermission
{
    public int RoleId { get; set; }
    public Role Role { get; set; } = null!;
    public int FeatureId { get; set; }
    public Feature Feature { get; set; } = null!;
    public bool CanView { get; set; }
    public bool CanEdit { get; set; }
}

public class Staff
{
    public int StaffId { get; set; }
    public string StaffCode { get; set; } = string.Empty;
    public string FullName { get; set; } = string.Empty;
    public string Gender { get; set; } = "Nam";
    public DateTime? DateOfBirth { get; set; }
    public string Phone { get; set; } = string.Empty;
    public string Email { get; set; } = string.Empty;
    public string IdentityNumber { get; set; } = string.Empty;
    public string PasswordHash { get; set; } = string.Empty;
    public DateTime HireDate { get; set; } = DateTime.Today;
    public int BranchId { get; set; }
    public Branch Branch { get; set; } = null!;
    public int DepartmentId { get; set; }
    public Department Department { get; set; } = null!;
    public int RoleId { get; set; }
    public Role Role { get; set; } = null!;
    public int? ManagerId { get; set; }
    public Staff? Manager { get; set; }
    public bool IsActive { get; set; } = true;
}

public class Attendance
{
    public int AttendanceId { get; set; }
    public int StaffId { get; set; }
    public Staff Staff { get; set; } = null!;
    public DateTime WorkDate { get; set; }
    public DateTime? CheckInTime { get; set; }
    public DateTime? CheckOutTime { get; set; }
    public decimal WorkedHours { get; set; }
    public int LateMinutes { get; set; }
    public string Status { get; set; } = "OnTime";
    public decimal HourlyRateSnapshot { get; set; }
    public decimal CalculatedPay { get; set; }
    public string? Note { get; set; }
}

public class MembershipTier
{
    public int TierId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public int MinPoints { get; set; }
    public decimal DiscountPercent { get; set; }
    public decimal MonthlyFreeCredits { get; set; }
    public string BadgeColor { get; set; } = "#64748b";
    public string? Description { get; set; }
}

public class Member
{
    public int MemberId { get; set; }
    public string MemberCode { get; set; } = string.Empty;
    public string FullName { get; set; } = string.Empty;
    public string Gender { get; set; } = "Nam";
    public DateTime? DateOfBirth { get; set; }
    public string Phone { get; set; } = string.Empty;
    public string Email { get; set; } = string.Empty;
    public string? CompanyName { get; set; }
    public string? IdentityNumber { get; set; }
    public string PasswordHash { get; set; } = string.Empty;
    public int Points { get; set; }
    public decimal CreditHoursBalance { get; set; }
    public int TierId { get; set; }
    public MembershipTier Tier { get; set; } = null!;
    public DateTime RegisteredAt { get; set; } = DateTime.Now;
    public bool IsActive { get; set; } = true;
}

public class SpaceType
{
    public int SpaceTypeId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string NameVi { get; set; } = string.Empty;
    public string NameEn { get; set; } = string.Empty;
    public decimal BaseHourlyRate { get; set; }
    public string ColorHex { get; set; } = "#3b82f6";
    public string? Description { get; set; }
}

public class Space
{
    public int SpaceId { get; set; }
    public string SpaceCode { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public int BranchId { get; set; }
    public Branch Branch { get; set; } = null!;
    public int SpaceTypeId { get; set; }
    public SpaceType SpaceType { get; set; } = null!;
    public int FloorLevel { get; set; } = 1;
    public int Capacity { get; set; } = 1;
    public decimal HourlyRate { get; set; }
    public int PosX { get; set; }
    public int PosY { get; set; }
    public int Width { get; set; }
    public int Height { get; set; }
    public string? Amenities { get; set; }
    public string Status { get; set; } = "Available";
}

public class PricingRule
{
    public int RuleId { get; set; }
    public string Name { get; set; } = string.Empty;
    public int? SpaceTypeId { get; set; }
    public SpaceType? SpaceType { get; set; }
    public string DayScope { get; set; } = "All";
    public int StartHour { get; set; }
    public int EndHour { get; set; }
    public decimal Multiplier { get; set; } = 1.0m;
    public bool IsActive { get; set; } = true;
}

public class Promotion
{
    public int PromotionId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string Title { get; set; } = string.Empty;
    public string? Description { get; set; }
    public decimal DiscountPercent { get; set; }
    public int? MinTierId { get; set; }
    public MembershipTier? MinTier { get; set; }
    public DateTime StartDate { get; set; }
    public DateTime EndDate { get; set; }
    public int UsageLimit { get; set; } = 100;
    public int UsedCount { get; set; }
    public bool IsActive { get; set; } = true;
}

public class Booking
{
    public int BookingId { get; set; }
    public string BookingCode { get; set; } = string.Empty;
    public int MemberId { get; set; }
    public Member Member { get; set; } = null!;
    public int SpaceId { get; set; }
    public Space Space { get; set; } = null!;
    public int? StaffId { get; set; }
    public Staff? Staff { get; set; }
    public DateTime StartTime { get; set; }
    public DateTime EndTime { get; set; }
    public DateTime? ActualCheckIn { get; set; }
    public DateTime? ActualCheckOut { get; set; }
    public string QrToken { get; set; } = string.Empty;
    public string Status { get; set; } = "Confirmed";
    public decimal BaseAmount { get; set; }
    public decimal EquipmentAmount { get; set; }
    public decimal DiscountAmount { get; set; }
    public decimal CreditsUsed { get; set; }
    public int OvertimeMinutes { get; set; }
    public decimal OvertimeFee { get; set; }
    public decimal TotalAmount { get; set; }
    public int? PromotionId { get; set; }
    public Promotion? Promotion { get; set; }
    public string? Notes { get; set; }
    public DateTime CreatedAt { get; set; } = DateTime.Now;
    [Timestamp]
    public byte[] RowVersion { get; set; } = Array.Empty<byte>();
    public ICollection<BookingEquipment> BookingEquipments { get; set; } = new List<BookingEquipment>();
}

public class Equipment
{
    public int EquipmentId { get; set; }
    public string EquipmentCode { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string Category { get; set; } = string.Empty;
    public int BranchId { get; set; }
    public Branch Branch { get; set; } = null!;
    public decimal HourlyRentalRate { get; set; }
    public int TotalQuantity { get; set; }
    public int AvailableQuantity { get; set; }
    public string ConditionStatus { get; set; } = "Good";
}

public class BookingEquipment
{
    public int BookingId { get; set; }
    public Booking Booking { get; set; } = null!;
    public int EquipmentId { get; set; }
    public Equipment Equipment { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitRateSnapshot { get; set; }
    public decimal LineTotal { get; set; }
}

public class MaintenanceTicket
{
    public int TicketId { get; set; }
    public string TicketCode { get; set; } = string.Empty;
    public int? SpaceId { get; set; }
    public Space? Space { get; set; }
    public int? EquipmentId { get; set; }
    public Equipment? Equipment { get; set; }
    public int ReportedByStaffId { get; set; }
    public Staff ReportedByStaff { get; set; } = null!;
    public int? AssignedToStaffId { get; set; }
    public Staff? AssignedToStaff { get; set; }
    public string Title { get; set; } = string.Empty;
    public string? Description { get; set; }
    public string Priority { get; set; } = "Medium";
    public string Status { get; set; } = "Open";
    public decimal EstimatedCost { get; set; }
    public DateTime CreatedAt { get; set; } = DateTime.Now;
    public DateTime? ResolvedAt { get; set; }
}

public class PantryItem
{
    public int ItemId { get; set; }
    public string ItemCode { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string Category { get; set; } = string.Empty;
    public decimal UnitPrice { get; set; }
    public int StockQuantity { get; set; }
    public int LowStockThreshold { get; set; } = 10;
    public string ImageEmoji { get; set; } = "☕";
    public bool IsActive { get; set; } = true;
}

public class PantryOrder
{
    public int OrderId { get; set; }
    public string OrderCode { get; set; } = string.Empty;
    public int? MemberId { get; set; }
    public Member? Member { get; set; }
    public int StaffId { get; set; }
    public Staff Staff { get; set; } = null!;
    public int? BookingId { get; set; }
    public Booking? Booking { get; set; }
    public DateTime OrderDate { get; set; } = DateTime.Now;
    public decimal SubTotal { get; set; }
    public decimal DiscountAmount { get; set; }
    public decimal TotalAmount { get; set; }
    public string PaymentMethod { get; set; } = "QR_Transfer";
    public ICollection<PantryOrderItem> Items { get; set; } = new List<PantryOrderItem>();
}

public class PantryOrderItem
{
    public int OrderId { get; set; }
    public PantryOrder Order { get; set; } = null!;
    public int ItemId { get; set; }
    public PantryItem Item { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitPriceSnapshot { get; set; }
    public decimal LineTotal { get; set; }
}

public class SystemParameter
{
    [Key]
    public string ParamKey { get; set; } = string.Empty;
    public string ParamValue { get; set; } = string.Empty;
    public string Description { get; set; } = string.Empty;
    public DateTime UpdatedAt { get; set; } = DateTime.Now;
}
