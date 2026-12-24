namespace NexSpace.Api.DTOs;

public record LoginRequest(string Email, string Password, string AccountType); // "staff" | "member"

public record RegisterMemberRequest(
    string FullName,
    string Email,
    string Phone,
    string Password,
    string? CompanyName,
    string? Gender,
    string? IdentityNumber
);

public record ChangePasswordRequest(string CurrentPassword, string NewPassword);

public record AuthResponse(
    string Token,
    string AccountType,
    int UserId,
    string Code,
    string FullName,
    string Email,
    string RoleName,
    string? TierName,
    int Points,
    decimal CreditHoursBalance,
    List<PermissionDto> Permissions
);

public record PermissionDto(string FeatureCode, string NameVi, string NameEn, string ModuleGroup, bool CanView, bool CanEdit);

public record SpaceCreateUpdateRequest(
    string SpaceCode,
    string Name,
    int BranchId,
    int SpaceTypeId,
    int FloorLevel,
    int Capacity,
    decimal HourlyRate,
    int PosX,
    int PosY,
    int Width,
    int Height,
    string? Amenities,
    string Status
);

public record BookingEquipmentRequest(int EquipmentId, int Quantity);

public record BookingQuoteRequest(
    int SpaceId,
    int MemberId,
    DateTime StartTime,
    DateTime EndTime,
    string? PromotionCode,
    decimal UseCredits,
    List<BookingEquipmentRequest>? EquipmentItems
);

public record BookingCreateRequest(
    int SpaceId,
    int? MemberId,
    DateTime StartTime,
    DateTime EndTime,
    string? PromotionCode,
    decimal UseCredits,
    string? Notes,
    List<BookingEquipmentRequest>? EquipmentItems
);

public record QrScanRequest(string QrToken, int? SimulatedExtraMinutes);

public record MaintenanceCreateRequest(
    int? SpaceId,
    int? EquipmentId,
    int? AssignedToStaffId,
    string Title,
    string? Description,
    string Priority,
    decimal EstimatedCost
);

public record MaintenanceStatusUpdateRequest(string Status, int? AssignedToStaffId, decimal? EstimatedCost);

public record PantryItemCreateRequest(
    string ItemCode,
    string Name,
    string Category,
    decimal UnitPrice,
    int StockQuantity,
    int LowStockThreshold,
    string ImageEmoji
);

public record PantryOrderLineRequest(int ItemId, int Quantity);

public record PantryCheckoutRequest(
    int? MemberId,
    int? BookingId,
    string PaymentMethod,
    List<PantryOrderLineRequest> Items
);

public record MemberTopUpRequest(decimal AddCredits, int AddPoints);

public record PromotionCreateRequest(
    string Code,
    string Title,
    string? Description,
    decimal DiscountPercent,
    int? MinTierId,
    DateTime StartDate,
    DateTime EndDate,
    int UsageLimit
);

public record StaffCreateRequest(
    string FullName,
    string Gender,
    string Phone,
    string Email,
    string IdentityNumber,
    int BranchId,
    int DepartmentId,
    int RoleId,
    string? Password
);

public record AttendanceActionRequest(int StaffId, string Action, string? Note); // "checkin" | "checkout"

public record RolePermissionUpdateRequest(int RoleId, int FeatureId, bool CanView, bool CanEdit);

public record ParameterUpdateRequest(string ParamKey, string ParamValue);
