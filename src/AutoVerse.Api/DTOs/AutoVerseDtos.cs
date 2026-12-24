namespace AutoVerse.Api.DTOs;

public record LoginRequest(string Email, string Password, string AccountType); // "employee" | "customer"

public record RegisterCustomerRequest(string FullName, string Email, string Phone, string Password, string? City, string? PreferredFuelType);

public record PermissionDto(string FeatureCode, string NameVi, string NameEn, string ModuleGroup, bool CanView, bool CanEdit);

public record AuthResponse(
    string Token,
    string AccountType,
    int UserId,
    string Code,
    string FullName,
    string Email,
    string RoleName,
    string? VipTier,
    int LoyaltyPoints,
    List<PermissionDto> Permissions
);

public record AiChatRequest(string SessionId, string Message, string Channel, int? CustomerId);

public record TestDriveCreateRequest(int ModelId, int ShowroomId, DateTime ScheduledAt, string SourcePlatform, string? Notes);

public record VehicleOrderCreateRequest(
    int InventoryId,
    decimal OptionsPrice,
    string? ConfiguredOptionsJson,
    string? PromotionCode,
    decimal TradeInDeduction,
    string PaymentType, // "Full" | "Installment"
    int? LoanTermMonths,
    decimal? DownPaymentPercent,
    string SourcePlatform
);

public record TradeInCreateRequest(
    string CurrentVehicleMake,
    string CurrentVehicleModel,
    int ManufactureYear,
    int OdometerKm,
    string ConditionGrade,
    int? TargetModelId
);

public record LeadCreateRequest(string FullName, string Phone, string? Email, int? InterestedModelId, string SourceChannel, decimal? BudgetMax, string? Notes);

public record ServiceCreateRequest(int ShowroomId, string VehicleName, string PlateOrVin, string FuelType, string ServiceType, DateTime ScheduledAt, string? Notes);

public record AddInventoryVinRequest(
    string VinNumber,
    int ModelId,
    int ShowroomId,
    string ExteriorColor,
    string InteriorTrim,
    int ManufactureYear,
    decimal CostPrice,
    decimal SellingPrice,
    string Status
);

public record RbacUpdateRequest(int RoleId, int FeatureId, bool CanView, bool CanEdit);

public record SettingUpdateRequest(string SettingKey, string SettingValue);
