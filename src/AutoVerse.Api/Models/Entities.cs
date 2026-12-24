using System.ComponentModel.DataAnnotations;

namespace AutoVerse.Api.Models;

public class Showroom
{
    public int ShowroomId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string City { get; set; } = string.Empty;
    public string Address { get; set; } = string.Empty;
    public string Hotline { get; set; } = string.Empty;
    public bool HasEvSupercharger { get; set; } = true;
    public bool HasServiceCenter { get; set; } = true;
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
    public bool IsExecutive { get; set; }
    public decimal BaseMonthlySalary { get; set; }
    public decimal CommissionRatePercent { get; set; }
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

public class Employee
{
    public int EmployeeId { get; set; }
    public string EmployeeCode { get; set; } = string.Empty;
    public string FullName { get; set; } = string.Empty;
    public string Gender { get; set; } = "Nam";
    public string Phone { get; set; } = string.Empty;
    public string Email { get; set; } = string.Empty;
    public string PasswordHash { get; set; } = string.Empty;
    public DateTime HireDate { get; set; } = DateTime.Today;
    public int ShowroomId { get; set; }
    public Showroom Showroom { get; set; } = null!;
    public int DepartmentId { get; set; }
    public Department Department { get; set; } = null!;
    public int RoleId { get; set; }
    public Role Role { get; set; } = null!;
    public decimal SalesTargetMonthly { get; set; }
    public bool IsActive { get; set; } = true;
}

public class Attendance
{
    public int AttendanceId { get; set; }
    public int EmployeeId { get; set; }
    public Employee Employee { get; set; } = null!;
    public DateTime WorkDate { get; set; }
    public DateTime? CheckInTime { get; set; }
    public DateTime? CheckOutTime { get; set; }
    public decimal WorkedHours { get; set; }
    public string Status { get; set; } = "OnTime";
    public string? Note { get; set; }
}

public class Brand
{
    public int BrandId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string Country { get; set; } = string.Empty;
    public string Segment { get; set; } = string.Empty;
    public string? Tagline { get; set; }
}

public class VehicleCategory
{
    public int CategoryId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string NameVi { get; set; } = string.Empty;
    public string NameEn { get; set; } = string.Empty;
}

public class VehicleModel
{
    public int ModelId { get; set; }
    public string ModelCode { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public int BrandId { get; set; }
    public Brand Brand { get; set; } = null!;
    public int CategoryId { get; set; }
    public VehicleCategory Category { get; set; } = null!;
    public string FuelType { get; set; } = "EV"; // EV | Hybrid | Petrol
    public decimal BasePrice { get; set; }
    public int Horsepower { get; set; }
    public int TorqueNm { get; set; }
    public decimal ZeroToHundredSec { get; set; }
    public int RangeKm { get; set; }
    public decimal? BatteryKwh { get; set; }
    public int? FastChargeMins { get; set; }
    public decimal? FuelConsumptionLPer100Km { get; set; }
    public decimal? EnergyConsumptionKwhPer100Km { get; set; }
    public int Seats { get; set; }
    public string Drivetrain { get; set; } = "AWD";
    public string Transmission { get; set; } = string.Empty;
    public int WarrantyYears { get; set; }
    public string ImageUrl { get; set; } = string.Empty;
    public string? HeroTagline { get; set; }
    public string? Description { get; set; }
    public bool IsFeatured { get; set; }
    public bool IsActive { get; set; } = true;
    public ICollection<VehicleTrimOption> TrimOptions { get; set; } = new List<VehicleTrimOption>();
    public ICollection<VehicleInventoryItem> InventoryItems { get; set; } = new List<VehicleInventoryItem>();
}

public class VehicleTrimOption
{
    public int TrimOptionId { get; set; }
    public int ModelId { get; set; }
    public VehicleModel Model { get; set; } = null!;
    public string OptionType { get; set; } = "Color";
    public string OptionName { get; set; } = string.Empty;
    public string? ColorHex { get; set; }
    public decimal PriceDelta { get; set; }
}

public class VehicleInventoryItem
{
    public int InventoryId { get; set; }
    public string VinNumber { get; set; } = string.Empty;
    public int ModelId { get; set; }
    public VehicleModel Model { get; set; } = null!;
    public int ShowroomId { get; set; }
    public Showroom Showroom { get; set; } = null!;
    public string ExteriorColor { get; set; } = string.Empty;
    public string InteriorTrim { get; set; } = string.Empty;
    public int ManufactureYear { get; set; } = 2026;
    public decimal CostPrice { get; set; }
    public decimal SellingPrice { get; set; }
    public string Status { get; set; } = "ShowroomDisplay";
    public int OdometerKm { get; set; }
    public decimal? BatterySoHPercent { get; set; }
    public DateTime ArrivedDate { get; set; } = DateTime.Today;
}

public class Customer
{
    public int CustomerId { get; set; }
    public string CustomerCode { get; set; } = string.Empty;
    public string FullName { get; set; } = string.Empty;
    public string Phone { get; set; } = string.Empty;
    public string Email { get; set; } = string.Empty;
    public string? City { get; set; }
    public string PasswordHash { get; set; } = string.Empty;
    public string VipTier { get; set; } = "Silver";
    public int LoyaltyPoints { get; set; }
    public string? PreferredFuelType { get; set; }
    public DateTime RegisteredAt { get; set; } = DateTime.Now;
    public bool IsActive { get; set; } = true;
}

public class SalesLead
{
    public int LeadId { get; set; }
    public string LeadCode { get; set; } = string.Empty;
    public int? CustomerId { get; set; }
    public Customer? Customer { get; set; }
    public string FullName { get; set; } = string.Empty;
    public string Phone { get; set; } = string.Empty;
    public string? Email { get; set; }
    public int? InterestedModelId { get; set; }
    public VehicleModel? InterestedModel { get; set; }
    public int? AssignedSalesId { get; set; }
    public Employee? AssignedSales { get; set; }
    public string SourceChannel { get; set; } = "WebShowroom";
    public string Stage { get; set; } = "New";
    public decimal? BudgetMax { get; set; }
    public int PriorityScore { get; set; } = 55;
    public string PriorityTier { get; set; } = "P2_HIGH";
    public string? AutoPriorityReason { get; set; }
    public DateTime? SlaDueAt { get; set; }
    public string? Notes { get; set; }
    public DateTime CreatedAt { get; set; } = DateTime.Now;
    public DateTime UpdatedAt { get; set; } = DateTime.Now;
}

public class TestDriveBooking
{
    public int BookingId { get; set; }
    public string BookingCode { get; set; } = string.Empty;
    public int CustomerId { get; set; }
    public Customer Customer { get; set; } = null!;
    public int ModelId { get; set; }
    public VehicleModel Model { get; set; } = null!;
    public int ShowroomId { get; set; }
    public Showroom Showroom { get; set; } = null!;
    public int? AssignedSalesId { get; set; }
    public Employee? AssignedSales { get; set; }
    public DateTime ScheduledAt { get; set; }
    public string QrCodeToken { get; set; } = string.Empty;
    public string SourcePlatform { get; set; } = "Web";
    public string Status { get; set; } = "Scheduled";
    public int? CustomerRating { get; set; }
    public string? Feedback { get; set; }
    public DateTime CreatedAt { get; set; } = DateTime.Now;
}

public class TradeInRequest
{
    public int TradeInId { get; set; }
    public string RequestCode { get; set; } = string.Empty;
    public int CustomerId { get; set; }
    public Customer Customer { get; set; } = null!;
    public string CurrentVehicleMake { get; set; } = string.Empty;
    public string CurrentVehicleModel { get; set; } = string.Empty;
    public int ManufactureYear { get; set; }
    public int OdometerKm { get; set; }
    public string ConditionGrade { get; set; } = "Good";
    public decimal EstimatedValue { get; set; }
    public int? TargetModelId { get; set; }
    public VehicleModel? TargetModel { get; set; }
    public string Status { get; set; } = "Pending";
    public DateTime CreatedAt { get; set; } = DateTime.Now;
}

public class Promotion
{
    public int PromotionId { get; set; }
    public string Code { get; set; } = string.Empty;
    public string Title { get; set; } = string.Empty;
    public string? Description { get; set; }
    public string ApplicableFuelType { get; set; } = "All";
    public decimal DiscountAmount { get; set; }
    public decimal DiscountPercent { get; set; }
    public DateTime StartDate { get; set; }
    public DateTime EndDate { get; set; }
    public bool IsActive { get; set; } = true;
}

public class VehicleOrder
{
    public int OrderId { get; set; }
    public string OrderCode { get; set; } = string.Empty;
    public int CustomerId { get; set; }
    public Customer Customer { get; set; } = null!;
    public int InventoryId { get; set; }
    public VehicleInventoryItem Inventory { get; set; } = null!;
    public int? SalesEmployeeId { get; set; }
    public Employee? SalesEmployee { get; set; }
    public int? PromotionId { get; set; }
    public Promotion? Promotion { get; set; }
    public string? ConfiguredOptionsJson { get; set; }
    public decimal VehicleBasePrice { get; set; }
    public decimal OptionsPrice { get; set; }
    public decimal DiscountAmount { get; set; }
    public decimal TradeInDeduction { get; set; }
    public decimal RegistrationTax { get; set; }
    public decimal TotalOnRoadPrice { get; set; }
    public decimal DepositAmount { get; set; }
    public string PaymentType { get; set; } = "Full";
    public int? LoanTermMonths { get; set; }
    public decimal? InterestRatePercent { get; set; }
    public decimal? MonthlyInstallment { get; set; }
    public decimal SalesCommissionAmount { get; set; }
    public string SourcePlatform { get; set; } = "Web";
    public string Status { get; set; } = "Deposited";
    public DateTime CreatedAt { get; set; } = DateTime.Now;
    public DateTime? DeliveredAt { get; set; }
    [Timestamp]
    public byte[] RowVersion { get; set; } = Array.Empty<byte>();
}

public class ChargingStation
{
    public int StationId { get; set; }
    public string StationCode { get; set; } = string.Empty;
    public int ShowroomId { get; set; }
    public Showroom Showroom { get; set; } = null!;
    public string Name { get; set; } = string.Empty;
    public int PowerKw { get; set; }
    public string ConnectorType { get; set; } = string.Empty;
    public decimal PricePerKwh { get; set; }
    public string Status { get; set; } = "Available";
}

public class PartInventoryItem
{
    public int PartId { get; set; }
    public string PartCode { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string Category { get; set; } = string.Empty;
    public string ApplicableFuelType { get; set; } = "All";
    public decimal UnitPrice { get; set; }
    public int StockQuantity { get; set; }
    public int LowStockThreshold { get; set; }
}

public class ServiceAppointment
{
    public int ServiceId { get; set; }
    public string ServiceCode { get; set; } = string.Empty;
    public int CustomerId { get; set; }
    public Customer Customer { get; set; } = null!;
    public int ShowroomId { get; set; }
    public Showroom Showroom { get; set; } = null!;
    public int? TechnicianId { get; set; }
    public Employee? Technician { get; set; }
    public string VehicleName { get; set; } = string.Empty;
    public string PlateOrVin { get; set; } = string.Empty;
    public string FuelType { get; set; } = "EV";
    public string ServiceType { get; set; } = string.Empty;
    public DateTime ScheduledAt { get; set; }
    public decimal? BatteryHealthSoH { get; set; }
    public decimal LaborCost { get; set; }
    public decimal PartsCost { get; set; }
    public decimal TotalCost { get; set; }
    public string Status { get; set; } = "Booked";
    public string? Notes { get; set; }
    public DateTime CreatedAt { get; set; } = DateTime.Now;
    public ICollection<ServiceOrderPart> UsedParts { get; set; } = new List<ServiceOrderPart>();
}

public class ServiceOrderPart
{
    public int ServiceId { get; set; }
    public ServiceAppointment Service { get; set; } = null!;
    public int PartId { get; set; }
    public PartInventoryItem Part { get; set; } = null!;
    public int Quantity { get; set; }
    public decimal UnitPriceSnapshot { get; set; }
    public decimal LineTotal { get; set; }
}

public class AiConversation
{
    public int ConversationId { get; set; }
    public string SessionId { get; set; } = string.Empty;
    public int? CustomerId { get; set; }
    public Customer? Customer { get; set; }
    public string Channel { get; set; } = "Web";
    public string UserMessage { get; set; } = string.Empty;
    public string AiResponse { get; set; } = string.Empty;
    public string? DetectedIntent { get; set; }
    public string? RecommendedModelCodes { get; set; }
    public DateTime CreatedAt { get; set; } = DateTime.Now;
}

public class SystemSetting
{
    [Key]
    public string SettingKey { get; set; } = string.Empty;
    public string SettingValue { get; set; } = string.Empty;
    public string Description { get; set; } = string.Empty;
    public DateTime UpdatedAt { get; set; } = DateTime.Now;
}

public class AutomationRule
{
    public int RuleId { get; set; }
    public string RuleCode { get; set; } = string.Empty;
    public string Name { get; set; } = string.Empty;
    public string Category { get; set; } = "LeadScoring";
    public string ConditionExpression { get; set; } = string.Empty;
    public int PriorityBoost { get; set; } = 15;
    public int SlaMinutes { get; set; } = 30;
    public string? AutoAssignRoleCode { get; set; }
    public bool IsActive { get; set; } = true;
    public int ExecutionCount { get; set; }
    public DateTime? LastExecutedAt { get; set; }
}

public class PriorityWorkItem
{
    public int WorkItemId { get; set; }
    public string WorkCode { get; set; } = string.Empty;
    public string SourceType { get; set; } = "Lead";
    public string SourceRefCode { get; set; } = string.Empty;
    public string Title { get; set; } = string.Empty;
    public int PriorityScore { get; set; }
    public string PriorityTier { get; set; } = "P2_HIGH";
    public string AutoReason { get; set; } = string.Empty;
    public string AiNextAction { get; set; } = string.Empty;
    public int? ShowroomId { get; set; }
    public Showroom? Showroom { get; set; }
    public int? AssignedEmployeeId { get; set; }
    public Employee? AssignedEmployee { get; set; }
    public DateTime SlaDueAt { get; set; }
    public string Status { get; set; } = "Pending";
    public DateTime CreatedAt { get; set; } = DateTime.Now;
    public DateTime? CompletedAt { get; set; }
}

public class AiManagementInsight
{
    public int InsightId { get; set; }
    public string InsightCode { get; set; } = string.Empty;
    public string Domain { get; set; } = "Revenue";
    public string Severity { get; set; } = "Opportunity";
    public string Title { get; set; } = string.Empty;
    public string ExecutiveSummary { get; set; } = string.Empty;
    public string RecommendedAction { get; set; } = string.Empty;
    public string ActionType { get; set; } = "AUTO_DISPATCH_VIP";
    public decimal EstimatedImpactVnd { get; set; }
    public decimal ConfidencePercent { get; set; } = 92.5m;
    public int? GeneratedByEmployeeId { get; set; }
    public Employee? GeneratedByEmployee { get; set; }
    public string Status { get; set; } = "Active";
    public DateTime CreatedAt { get; set; } = DateTime.Now;
    public DateTime? ExecutedAt { get; set; }
}

public class SystemAuditLog
{
    public int AuditId { get; set; }
    public int? EmployeeId { get; set; }
    public Employee? Employee { get; set; }
    public int? CustomerId { get; set; }
    public Customer? Customer { get; set; }
    public string ActorName { get; set; } = string.Empty;
    public string ActorRole { get; set; } = string.Empty;
    public string ActionCode { get; set; } = string.Empty;
    public string ModuleCode { get; set; } = string.Empty;
    public string? TargetRef { get; set; }
    public string Summary { get; set; } = string.Empty;
    public string Channel { get; set; } = "WebERP";
    public DateTime CreatedAt { get; set; } = DateTime.Now;
}
