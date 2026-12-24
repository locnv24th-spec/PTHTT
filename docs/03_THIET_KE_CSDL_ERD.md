# CHƯƠNG 3: PHÂN TÍCH THIẾT KẾ CƠ SỞ DỮ LIỆU (ERD & 3NF)

Cơ sở dữ liệu **NexSpaceDB** được triển khai trên **Microsoft SQL Server Express**, thiết kế đạt chuẩn hóa **3NF** với **21 bảng thực thể/liên kết**, **2 Views tổng hợp** và **1 Stored Procedure tự động nâng hạng thành viên** (toàn bộ mã SQL chạy trực tiếp nằm trong thư mục `database/`).

---

## 3.1. Mô hình Thực thể – Mối kết hợp (ERD 21 Bảng)

```mermaid
erDiagram
    Branches ||--o{ Staff : "làm việc tại"
    Branches ||--o{ Spaces : "sở hữu"
    Branches ||--o{ Equipment : "quản lý"
    Departments ||--o{ Staff : "thuộc phòng ban"
    Roles ||--o{ Staff : "giữ chức vụ"
    Roles ||--o{ RolePermissions : "được cấp"
    Features ||--o{ RolePermissions : "phân quyền"
    Staff ||--o{ Attendances : "chấm công"
    Staff ||--o{ Bookings : "hỗ trợ đặt"
    Staff ||--o{ PantryOrders : "thu ngân"
    Staff ||--o{ MaintenanceTickets : "báo cáo / xử lý"

    MembershipTiers ||--o{ Members : "xếp hạng"
    MembershipTiers ||--o{ Promotions : "áp dụng tối thiểu"
    Members ||--o{ Bookings : "đặt chỗ"
    Members ||--o{ PantryOrders : "mua hàng"

    SpaceTypes ||--o{ Spaces : "phân loại"
    SpaceTypes ||--o{ PricingRules : "quy tắc giá"
    Spaces ||--o{ Bookings : "được đặt"
    Spaces ||--o{ MaintenanceTickets : "bảo trì"
    Promotions ||--o{ Bookings : "giảm giá"

    Bookings ||--o{ BookingEquipment : "thuê kèm"
    Equipment ||--o{ BookingEquipment : "cho thuê"
    Equipment ||--o{ MaintenanceTickets : "bảo trì"
    Bookings ||--o{ PantryOrders : "giao tận phòng"

    PantryOrders ||--o{ PantryOrderItems : "chi tiết"
    PantryItems ||--o{ PantryOrderItems : "gồm món"
```

---

## 3.2. Mô hình Quan hệ Logic (Chuẩn hóa 3NF)

1. **Branches** (`BranchId` PK, Code UQ, Name, Address, Phone, OpenTime, CloseTime, IsActive)
2. **Departments** (`DepartmentId` PK, Code UQ, Name, Description)
3. **Roles** (`RoleId` PK, Code UQ, Name, IsManager, BaseHourlyRate)
4. **Features** (`FeatureId` PK, Code UQ, NameVi, NameEn, ModuleGroup)
5. **RolePermissions** (`RoleId` PK/FK, `FeatureId` PK/FK, CanView, CanEdit)
6. **Staff** (`StaffId` PK, StaffCode UQ, FullName, Gender, DateOfBirth, Phone, Email UQ, IdentityNumber, PasswordHash, HireDate, BranchId FK, DepartmentId FK, RoleId FK, ManagerId FK, IsActive)
7. **Attendances** (`AttendanceId` PK, StaffId FK, WorkDate, CheckInTime, CheckOutTime, WorkedHours, LateMinutes, Status, HourlyRateSnapshot, CalculatedPay, Note)
8. **MembershipTiers** (`TierId` PK, Code UQ, Name, MinPoints, DiscountPercent, MonthlyFreeCredits, BadgeColor, Description)
9. **Members** (`MemberId` PK, MemberCode UQ, FullName, Gender, DateOfBirth, Phone, Email UQ, CompanyName, IdentityNumber, PasswordHash, Points, CreditHoursBalance, TierId FK, RegisteredAt, IsActive)
10. **SpaceTypes** (`SpaceTypeId` PK, Code UQ, NameVi, NameEn, BaseHourlyRate, ColorHex, Description)
11. **Spaces** (`SpaceId` PK, SpaceCode UQ, Name, BranchId FK, SpaceTypeId FK, FloorLevel, Capacity, HourlyRate, PosX, PosY, Width, Height, Amenities, Status)
12. **PricingRules** (`RuleId` PK, Name, SpaceTypeId FK, DayScope, StartHour, EndHour, Multiplier, IsActive)
13. **Promotions** (`PromotionId` PK, Code UQ, Title, Description, DiscountPercent, MinTierId FK, StartDate, EndDate, UsageLimit, UsedCount, IsActive)
14. **Bookings** (`BookingId` PK, BookingCode UQ, MemberId FK, SpaceId FK, StaffId FK, StartTime, EndTime, ActualCheckIn, ActualCheckOut, QrToken UQ, Status, BaseAmount, EquipmentAmount, DiscountAmount, CreditsUsed, OvertimeMinutes, OvertimeFee, TotalAmount, PromotionId FK, Notes, CreatedAt, RowVersion)
15. **Equipment** (`EquipmentId` PK, EquipmentCode UQ, Name, Category, BranchId FK, HourlyRentalRate, TotalQuantity, AvailableQuantity, ConditionStatus)
16. **BookingEquipment** (`BookingId` PK/FK, `EquipmentId` PK/FK, Quantity, UnitRateSnapshot, LineTotal)
17. **MaintenanceTickets** (`TicketId` PK, TicketCode UQ, SpaceId FK, EquipmentId FK, ReportedByStaffId FK, AssignedToStaffId FK, Title, Description, Priority, Status, EstimatedCost, CreatedAt, ResolvedAt)
18. **PantryItems** (`ItemId` PK, ItemCode UQ, Name, Category, UnitPrice, StockQuantity, LowStockThreshold, ImageEmoji, IsActive)
19. **PantryOrders** (`OrderId` PK, OrderCode UQ, MemberId FK, StaffId FK, BookingId FK, OrderDate, SubTotal, DiscountAmount, TotalAmount, PaymentMethod)
20. **PantryOrderItems** (`OrderId` PK/FK, `ItemId` PK/FK, Quantity, UnitPriceSnapshot, LineTotal)
21. **SystemParameters** (`ParamKey` PK, ParamValue, Description, UpdatedAt)

---

## 3.3. Đặc tả Chi tiết các Bảng Trọng tâm

### 3.3.1. Bảng `Bookings` (Đơn Đặt chỗ, QR Pass & Overtime)
| STT | Tên thuộc tính | Kiểu dữ liệu SQL | Ràng buộc | Ý nghĩa |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `BookingId` | `INT IDENTITY` | `PRIMARY KEY` | Khóa chính tự tăng |
| 2 | `BookingCode` | `VARCHAR(25)` | `NOT NULL, UNIQUE` | Mã hiển thị (VD: `BK-2026-0005`) |
| 3 | `MemberId` | `INT` | `FK -> Members` | Khách hàng đặt chỗ |
| 4 | `SpaceId` | `INT` | `FK -> Spaces` | Không gian được đặt |
| 5 | `StartTime` / `EndTime` | `DATETIME2` | `CHECK (EndTime > StartTime)` | Khung giờ đặt chỗ |
| 6 | `QrToken` | `VARCHAR(64)` | `NOT NULL, UNIQUE` | Mã QR Pass duy nhất để Check-in/out |
| 7 | `Status` | `VARCHAR(20)` | `CHECK IN ('Pending','Confirmed','CheckedIn','Completed','Cancelled','NoShow')` | Trạng thái vòng đời |
| 8 | `CreditsUsed` | `DECIMAL(8,2)` | `DEFAULT 0` | Số giờ Credit khách đã quy đổi |
| 9 | `OvertimeMinutes` / `OvertimeFee` | `INT` / `DECIMAL(18,2)` | `DEFAULT 0` | Số phút & phụ phí sử dụng quá giờ |
| 10 | `TotalAmount` | `DECIMAL(18,2)` | `DEFAULT 0` | Tổng tiền thanh toán sau giảm giá + Overtime |
| 11 | `RowVersion` | `ROWVERSION` | `NOT NULL` | Khóa lạc quan chống ghi đè đồng thời |

### 3.3.2. Bảng `Spaces` (Không gian & Tọa độ Bản đồ 2D)
| STT | Tên thuộc tính | Kiểu dữ liệu SQL | Ràng buộc | Ý nghĩa |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `SpaceId` | `INT IDENTITY` | `PRIMARY KEY` | Mã định danh không gian |
| 2 | `SpaceCode` | `VARCHAR(20)` | `UNIQUE, NOT NULL` | Mã phòng/bàn (`HD-01`, `MR-01`, `EH-01`...) |
| 3 | `FloorLevel` | `INT` | `DEFAULT 1` | Số tầng trên bản đồ 2D |
| 4 | `Capacity` | `INT` | `CHECK (Capacity > 0)` | Sức chứa tối đa (người) |
| 5 | `HourlyRate` | `DECIMAL(18,2)` | `CHECK (>= 0)` | Đơn giá thuê theo giờ (VNĐ) |
| 6 | `PosX, PosY, Width, Height` | `INT` | `NOT NULL` | Tọa độ & kích thước hiển thị trực tiếp trên SVG Floorplan 2D |
| 7 | `Status` | `VARCHAR(20)` | `CHECK IN ('Available','Maintenance','Inactive')` | Trạng thái vận hành thực tế |

### 3.3.3. Bảng `RolePermissions` (Ma trận Phân quyền Động RBAC)
| STT | Tên thuộc tính | Kiểu dữ liệu SQL | Ràng buộc | Ý nghĩa |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `RoleId` | `INT` | `PK, FK -> Roles` | Mã chức vụ |
| 2 | `FeatureId` | `INT` | `PK, FK -> Features` | Mã chức năng (15 module) |
| 3 | `CanView` | `BIT` | `DEFAULT 1` | Quyền xem / hiển thị menu chức năng |
| 4 | `CanEdit` | `BIT` | `DEFAULT 0` | Quyền thêm / sửa / xóa dữ liệu |

### 3.3.4. Bảng Tham số Động `SystemParameters`
| `ParamKey` | Giá trị khởi tạo | Ý nghĩa nghiệp vụ |
| :--- | :---: | :--- |
| `OvertimeGraceMinutes` | `15` | Số phút ân hạn miễn phí trước khi tính phí quá giờ |
| `OvertimeRateMultiplier` | `1.5` | Hệ số nhân đơn giá giờ khi khách check-out trễ |
| `PointsPer10kVnd` | `1` | Số điểm tích lũy nhận được cho mỗi 10.000 VNĐ thanh toán |
| `AutoCancelNoShowMinutes` | `30` | Thời gian chờ tối đa trước khi đánh dấu khách không đến (`NoShow`) |
| `MaxBookingDurationHours` | `12` | Thời lượng đặt liên tục tối đa trong một lượt |
| `CreditValuePerHourVnd` | `150000` | Giá trị quy đổi của 1 giờ Credit thành tiền mặt (VNĐ) |

---

## 3.4. Views & Stored Procedures Tích hợp
- **`dbo.vw_DailyRevenueSummary`**: Tổng hợp doanh thu gộp hằng ngày từ cả `Bookings` và `PantryOrders`.
- **`dbo.vw_SpaceUtilization`**: Thống kê số lượt đặt, tổng số giờ khai thác và tổng doanh thu theo từng bàn/phòng.
- **`dbo.sp_RecalculateMemberTier`**: Stored Procedure tự động tính toán và nâng hạng thành viên (`Starter` → `Pro` → `Enterprise VIP`) khi điểm tích lũy đạt mốc.
