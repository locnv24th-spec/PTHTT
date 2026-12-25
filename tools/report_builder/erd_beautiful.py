"""
Publication-grade, A4-Portrait-Optimized Full 28-Table ERD Renderer (260 DPI).
- 100% exact SQL column names matching database/01_schema.sql & Data Dictionary.
- 100% REAL Foreign Key connectors only (zero non-FK workflow wires).
- Academic Crow's Foot (|---<) cardinality notation with clear 1 / N markers.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches

OUT_IMG = Path(r"C:\Users\Admin\.gemini\antigravity\scratch\autoverse-enterprise\docs\images\fig_03_full_erd_28_tables_structure.png")
BACKUP_IMG = Path(r"C:\Users\Admin\.gemini\antigravity\brain\3d07d984-d138-4128-ae3e-445b11e8600f\scratch\report_staging\images\fig_03_full_erd_28_tables_structure.png")

plt.rcParams["font.sans-serif"] = ["Arial", "Segoe UI", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False


def draw_card(ax, x, y, w, h, num, name, fields, h_color, b_color):
    """Draw a crisp, high-contrast ERD entity card with soft shadow, colored header & PK/FK pills."""
    ax.add_patch(patches.FancyBboxPatch(
        (x + 0.045, y - 0.045), w, h,
        boxstyle="round,pad=0.0,rounding_size=0.10",
        facecolor="#CBD5E1", edgecolor="none", alpha=0.45, zorder=2
    ))
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.0,rounding_size=0.10",
        facecolor="#FFFFFF", edgecolor=b_color, linewidth=1.6, zorder=3
    ))
    hh = 0.35
    ax.add_patch(patches.FancyBboxPatch(
        (x, y + h - hh), w, hh,
        boxstyle="round,pad=0.0,rounding_size=0.08",
        facecolor=h_color, edgecolor=b_color, linewidth=1.2, zorder=4
    ))
    ax.add_patch(patches.Rectangle(
        (x, y + h - hh), w, 0.10, facecolor=h_color, edgecolor="none", zorder=4
    ))
    ax.text(
        x + 0.12, y + h - hh / 2, f"[{num}] {name}",
        color="#FFFFFF", fontsize=9.0, fontweight="bold",
        ha="left", va="center", zorder=5
    )

    avail_h = h - hh - 0.10
    step = avail_h / max(1, len(fields))
    for i, (badge, text) in enumerate(fields):
        fy = y + h - hh - 0.07 - (i + 0.5) * step
        if badge:
            if badge == "PK":
                bg, fg = "#FEF3C7", "#92400E"
            elif badge == "PF":
                bg, fg = "#EDE9FE", "#5B21B6"
            elif badge == "FK":
                bg, fg = "#DBEAFE", "#1E40AF"
            else:  # UQ
                bg, fg = "#DCFCE7", "#166534"
            ax.add_patch(patches.FancyBboxPatch(
                (x + 0.08, fy - 0.10), 0.35, 0.20,
                boxstyle="round,pad=0.0,rounding_size=0.04",
                facecolor=bg, edgecolor="none", zorder=5
            ))
            ax.text(
                x + 0.255, fy, badge, color=fg, fontsize=6.8,
                fontweight="bold", ha="center", va="center", zorder=6
            )
            tx = x + 0.49
        else:
            tx = x + 0.12
        ax.text(
            tx, fy, text, color="#1E293B", fontsize=7.6,
            fontweight="bold" if badge in ("PK", "PF") else "normal",
            ha="left", va="center", zorder=5
        )


def draw_one_bar(ax, pt, direction, col, lw=1.6):
    """Draw the '1' cardinality perpendicular bar near the parent entity edge.
    direction = unit vector pointing AWAY from the parent edge along the connector."""
    x, y = pt
    dx, dy = direction
    ox, oy = x + dx * 0.07, y + dy * 0.07
    # perpendicular vector
    px, py = -dy * 0.065, dx * 0.065
    ax.plot([ox - px, ox + px], [oy - py, oy + py], color=col, lw=lw, zorder=7)


def draw_many_foot(ax, pt, direction, col, lw=1.5):
    """Draw classic Crow's Foot (3 prongs) touching the child entity edge.
    direction = unit vector pointing INTO the child entity edge."""
    x, y = pt
    dx, dy = direction
    # base of the crow's foot slightly before the entity border
    bx, by = x - dx * 0.12, y - dy * 0.12
    px, py = -dy * 0.075, dx * 0.075
    ax.plot([bx, x + px], [by, y + py], color=col, lw=lw, zorder=7)
    ax.plot([bx, x - px], [by, y - py], color=col, lw=lw, zorder=7)
    ax.plot([bx, x], [by, y], color=col, lw=lw, zorder=7)


def fk_path(ax, pts, col, lw=1.45, ls="-", label=None, label_pos=None):
    """Draw an orthogonal FK polyline from Parent (pts[0], '1') to Child (pts[-1], 'N')
    with true Crow's Foot notation (|---<)."""
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    ax.plot(xs, ys, color=col, lw=lw, linestyle=ls, zorder=2.5, solid_joinstyle="round")

    # Direction leaving parent (pts[0] -> pts[1])
    dx0 = pts[1][0] - pts[0][0]
    dy0 = pts[1][1] - pts[0][1]
    l0 = max(1e-6, (dx0 ** 2 + dy0 ** 2) ** 0.5)
    draw_one_bar(ax, pts[0], (dx0 / l0, dy0 / l0), col, lw=lw + 0.1)

    # Direction entering child (pts[-2] -> pts[-1])
    dx1 = pts[-1][0] - pts[-2][0]
    dy1 = pts[-1][1] - pts[-2][1]
    l1 = max(1e-6, (dx1 ** 2 + dy1 ** 2) ** 0.5)
    draw_many_foot(ax, pts[-1], (dx1 / l1, dy1 / l1), col, lw=lw)

    if label and label_pos:
        ax.text(
            label_pos[0], label_pos[1], label,
            color=col, fontsize=6.6, fontweight="bold",
            ha="center", va="center",
            bbox=dict(boxstyle="round,pad=0.14", facecolor="#FFFFFF", edgecolor=col, lw=0.7, alpha=0.95),
            zorder=8
        )


def draw_domain(ax, x, y, w, h, title, bg, border, tc):
    ax.add_patch(patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0.0,rounding_size=0.14",
        facecolor=bg, edgecolor=border, linewidth=1.8, zorder=1
    ))
    ax.text(
        x + 0.20, y + h - 0.22, title,
        color=tc, fontsize=10.0, fontweight="bold",
        ha="left", va="center", zorder=2
    )


def build_beautiful_erd():
    fig, ax = plt.subplots(figsize=(15.0, 20.6), dpi=260)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FFFFFF")
    ax.set_xlim(0, 15.0)
    ax.set_ylim(0, 20.6)
    ax.axis("off")

    # ===== TOP HEADER BANNER =====
    ax.add_patch(patches.FancyBboxPatch(
        (0.25, 19.64), 14.50, 0.76,
        boxstyle="round,pad=0.0,rounding_size=0.12",
        facecolor="#0F172A", edgecolor="#B45309", linewidth=2.2, zorder=2
    ))
    ax.text(
        7.50, 20.15,
        "SƠ ĐỒ THỰC THỂ – LIÊN KẾT (ERD) TOÀN BỘ 28 BẢNG CƠ SỞ DỮ LIỆU (CHUẨN 3NF)",
        color="#F8FAFC", fontsize=13.4, fontweight="bold", ha="center", va="center", zorder=3
    )
    ax.text(
        7.50, 19.82,
        "HỆ THỐNG QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG   |   Chuẩn Crow's Foot (1 – N) khớp 100% 01_schema.sql & Draw.io",
        color="#FCD34D", fontsize=9.1, fontweight="bold", ha="center", va="center", zorder=3
    )

    # ===== DOMAIN 1 (TOP): TỔ CHỨC, NHÂN SỰ, RBAC 2 CẤP & KIỂM TOÁN (8 BẢNG) =====
    # y: 15.32 -> 19.44 (h=4.12)
    draw_domain(ax, 0.25, 15.32, 14.50, 4.12,
                "PHÂN HỆ 1: TỔ CHỨC, TÀI KHOẢN NHÂN SỰ, PHÂN QUYỀN RBAC 2 CẤP (18×6) & NHẬT KÝ KIỂM TOÁN (8 BẢNG)",
                "#EFF6FF", "#1D4ED8", "#1E3A8A")

    # Row 1A (y=17.46, h=1.54)
    draw_card(ax, 0.45, 17.46, 3.30, 1.54, 1, "Showrooms", [
        ("PK", "ShowroomId : INT"),
        ("UQ", "Code : VARCHAR(20)"),
        ("", "Name, City, Address, Hotline"),
        ("", "HasEvSupercharger, HasServiceCenter"),
    ], "#1D4ED8", "#1E40AF")

    draw_card(ax, 4.05, 17.46, 3.25, 1.54, 2, "Departments", [
        ("PK", "DepartmentId : INT"),
        ("UQ", "Code : VARCHAR(20)"),
        ("", "Name : NVARCHAR(100)"),
        ("", "Description : NVARCHAR(300)"),
    ], "#1D4ED8", "#1E40AF")

    draw_card(ax, 7.60, 17.46, 3.35, 1.54, 3, "Roles (6 Vai trò)", [
        ("PK", "RoleId : INT  |  UQ Code"),
        ("", "Name, IsExecutive : BIT"),
        ("", "BaseMonthlySalary : DECIMAL"),
        ("", "CommissionRatePercent : DECIMAL"),
    ], "#1E3A8A", "#1E40AF")

    draw_card(ax, 11.25, 17.46, 3.30, 1.54, 4, "Features (18 Phân hệ)", [
        ("PK", "FeatureId : INT"),
        ("UQ", "Code : VARCHAR(50)"),
        ("", "NameVi, NameEn : NVARCHAR"),
        ("", "ModuleGroup : NVARCHAR(60)"),
    ], "#1D4ED8", "#1E40AF")

    # Row 1B (y=15.56, h=1.56) — leaving y=15.36..15.56 bottom rail for Employees -> SystemAuditLogs
    draw_card(ax, 0.45, 15.56, 3.65, 1.56, 6, "Employees (Nhân sự/Admin)", [
        ("PK", "EmployeeId  |  UQ EmployeeCode, Email"),
        ("FK", "ShowroomId, DepartmentId, RoleId"),
        ("", "FullName, Phone, HireDate, PasswordHash"),
        ("", "SalesTargetMonthly, IsActive"),
    ], "#1E3A8A", "#1E40AF")

    draw_card(ax, 4.38, 15.56, 2.95, 1.56, 7, "Attendances", [
        ("PK", "AttendanceId : INT"),
        ("FK", "EmployeeId -> Employees"),
        ("", "WorkDate, CheckInTime, CheckOutTime"),
        ("", "WorkedHours, Status, Note"),
    ], "#1D4ED8", "#1E40AF")

    draw_card(ax, 7.60, 15.56, 3.35, 1.56, 5, "RolePermissions (RBAC)", [
        ("PF", "RoleId -> Roles"),
        ("PF", "FeatureId -> Features"),
        ("", "CanView : BIT (Quyền Xem)"),
        ("", "CanEdit : BIT (Quyền Sửa)"),
    ], "#1E3A8A", "#1E40AF")

    draw_card(ax, 11.20, 15.56, 3.35, 1.56, 28, "SystemAuditLogs", [
        ("PK", "AuditId : INT"),
        ("FK", "EmployeeId -> Emp | CustomerId -> Cust"),
        ("", "ActorName, ActorRole, ActionCode"),
        ("", "ModuleCode, TargetRef, CreatedAt"),
    ], "#1E3A8A", "#1E40AF")

    # Domain 1 REAL FKs (7/7 intra-domain FKs, Crow's Foot 1 -> N)
    fk_path(ax, [(2.10, 17.46), (2.10, 17.12)], "#1D4ED8")                                # Showrooms -> Employees
    fk_path(ax, [(5.65, 17.46), (5.65, 17.31), (3.00, 17.31), (3.00, 17.12)], "#1D4ED8")  # Departments -> Employees
    fk_path(ax, [(8.35, 17.46), (8.35, 17.24), (3.65, 17.24), (3.65, 17.12)], "#1E3A8A")  # Roles -> Employees
    fk_path(ax, [(9.28, 17.46), (9.28, 17.12)], "#1E3A8A")                                # Roles -> RolePermissions
    fk_path(ax, [(12.90, 17.46), (12.90, 17.30), (10.30, 17.30), (10.30, 17.12)], "#1D4ED8")  # Features -> RolePermissions
    fk_path(ax, [(4.10, 16.34), (4.38, 16.34)], "#1D4ED8")                                # Employees -> Attendances
    fk_path(ax, [(2.25, 15.56), (2.25, 15.42), (12.85, 15.42), (12.85, 15.56)], "#1E3A8A", ls="--")  # Employees -> SystemAuditLogs

    # ===== DOMAIN 2 (ROW 2): DANH MỤC XE ĐIỆN/HYBRID/XĂNG & KHO SỐ KHUNG VIN (5 BẢNG) =====
    # y: 11.42 -> 15.10 (h=3.68)
    draw_domain(ax, 0.25, 11.42, 14.50, 3.68,
                "PHÂN HỆ 2: DANH MỤC XE ĐIỆN – HYBRID – XĂNG, CẤU HÌNH TÙY CHỌN & KHO SỐ KHUNG VIN (5 BẢNG)",
                "#FFFBEB", "#B45309", "#92400E")

    draw_card(ax, 0.45, 13.36, 3.12, 1.32, 8, "Brands (Thương hiệu)", [
        ("PK", "BrandId : INT  |  UQ Code"),
        ("", "Name, Country, Segment"),
        ("", "Tagline : NVARCHAR(200)"),
    ], "#B45309", "#92400E")

    draw_card(ax, 0.45, 11.64, 3.12, 1.44, 9, "VehicleCategories", [
        ("PK", "CategoryId : INT"),
        ("UQ", "Code : VARCHAR(30)"),
        ("", "NameVi, NameEn : NVARCHAR"),
    ], "#B45309", "#92400E")

    draw_card(ax, 3.92, 11.64, 4.92, 3.04, 10, "VehicleModels (8 Dòng EV / Hybrid / Xăng)", [
        ("PK", "ModelId : INT   |   UQ ModelCode : VARCHAR(30)"),
        ("FK", "BrandId -> Brands   |   FK CategoryId -> Categories"),
        ("", "Name : NVARCHAR(140)  |  FuelType [EV|Hybrid|Petrol]"),
        ("", "BasePrice : DECIMAL(18,2)  |  Horsepower, TorqueNm"),
        ("", "ZeroToHundredSec, RangeKm, BatteryKwh, FastChargeMins"),
        ("", "FuelConsumptionLPer100Km, EnergyConsumptionKwhPer100Km"),
        ("", "Seats, Drivetrain, Transmission, WarrantyYears, IsActive"),
    ], "#92400E", "#78350F")

    draw_card(ax, 9.18, 13.42, 5.34, 1.26, 11, "VehicleTrimsAndColors (Tùy chọn)", [
        ("PK", "TrimOptionId : INT   |   FK ModelId -> VehicleModels"),
        ("", "OptionType [Color|Interior|Wheel|TechPackage]"),
        ("", "OptionName, ColorHex, PriceDelta : DECIMAL(18,2)"),
    ], "#B45309", "#92400E")

    draw_card(ax, 9.18, 11.64, 5.34, 1.56, 12, "VehicleInventory (Kho Số khung VIN)", [
        ("PK", "InventoryId : INT   |   UQ VinNumber (Số khung)"),
        ("FK", "ModelId -> VehicleModels   |   FK ShowroomId -> Showrooms"),
        ("", "CostPrice (Ẩn Sales), SellingPrice, BatterySoHPercent"),
        ("", "Status [Display|InStock|Reserved|Sold], ArrivedDate"),
    ], "#92400E", "#78350F")

    # Domain 2 REAL FKs (4/4 intra-domain FKs, Crow's Foot 1 -> N)
    fk_path(ax, [(3.57, 14.02), (3.92, 14.02)], "#B45309")  # Brands -> VehicleModels
    fk_path(ax, [(3.57, 12.36), (3.92, 12.36)], "#B45309")  # VehicleCategories -> VehicleModels
    fk_path(ax, [(8.84, 14.05), (9.18, 14.05)], "#B45309")  # VehicleModels -> VehicleTrimsAndColors
    fk_path(ax, [(8.84, 12.42), (9.18, 12.42)], "#92400E")  # VehicleModels -> VehicleInventory

    # ===== DOMAIN 3 (ROW 3): KHÁCH HÀNG, CRM, LÁI THỬ QR, THU CŨ & HỢP ĐỒNG BÁN XE (6 BẢNG) =====
    # y: 7.26 -> 11.18 (h=3.92)
    draw_domain(ax, 0.25, 7.26, 14.50, 3.92,
                "PHÂN HỆ 3: KHÁCH HÀNG VIP, PHỄU CRM, LÁI THỬ QR PASS, THU CŨ TRADE-IN & HỢP ĐỒNG BÁN XE (6 BẢNG)",
                "#ECFDF5", "#047857", "#065F46")

    # Row 3A (y=9.28, h=1.48)
    draw_card(ax, 0.50, 9.28, 4.35, 1.48, 13, "Customers (Khách hàng & VIP)", [
        ("PK", "CustomerId : INT   |   UQ CustomerCode, Email"),
        ("", "FullName, Phone, City, PasswordHash"),
        ("", "VipTier [Silver|Gold|Platinum], LoyaltyPoints"),
        ("", "PreferredFuelType, RegisteredAt, IsActive"),
    ], "#065F46", "#047857")

    draw_card(ax, 5.20, 9.28, 4.45, 1.48, 14, "SalesLeads (Phễu CRM Auto-Priority)", [
        ("PK", "LeadId : INT   |   UQ LeadCode"),
        ("FK", "CustomerId (NULL), InterestedModelId, AssignedSalesId"),
        ("", "FullName, Phone, BudgetMax, Stage [New..Won]"),
        ("", "PriorityScore (0–100), PriorityTier [P1..P4], SlaDueAt"),
    ], "#047857", "#065F46")

    draw_card(ax, 9.95, 9.28, 4.55, 1.48, 15, "TestDriveBookings (Lái thử QR Pass)", [
        ("PK", "BookingId : INT   |   UQ BookingCode, QrCodeToken"),
        ("FK", "CustomerId, ModelId, ShowroomId, AssignedSalesId"),
        ("", "ScheduledAt, Status [Scheduled|CheckedIn|Completed]"),
        ("", "SourcePlatform, CustomerRating, Feedback"),
    ], "#047857", "#065F46")

    # Row 3B (y=7.46, h=1.48) — clean bus corridor at y=8.94..9.28 for Customers -> TestDrives & Orders!
    draw_card(ax, 0.50, 7.46, 4.35, 1.48, 16, "TradeInRequests (Thu cũ Đổi mới)", [
        ("PK", "TradeInId : INT   |   UQ RequestCode"),
        ("FK", "CustomerId -> Customers | TargetModelId -> Models"),
        ("", "CurrentVehicleMake, CurrentVehicleModel, Year, OdometerKm"),
        ("", "ConditionGrade, EstimatedValue, Status"),
    ], "#047857", "#065F46")

    draw_card(ax, 5.15, 7.46, 3.85, 1.48, 17, "Promotions (Mã Ưu đãi)", [
        ("PK", "PromotionId : INT   |   UQ Code"),
        ("", "Title, ApplicableFuelType"),
        ("", "DiscountAmount, DiscountPercent"),
        ("", "StartDate, EndDate, IsActive"),
    ], "#047857", "#065F46")

    draw_card(ax, 9.30, 7.46, 5.20, 1.48, 18, "VehicleOrders (Đặt cọc & Hợp đồng A4)", [
        ("PK", "OrderId : INT   |   UQ OrderCode"),
        ("FK", "CustomerId, InventoryId (VIN), SalesEmployeeId, PromotionId"),
        ("", "TotalOnRoadPrice, DepositAmount (5%), PaymentType"),
        ("", "Status [Deposited..Delivered], RowVersion (Khóa VIN)"),
    ], "#065F46", "#047857")

    # Domain 3 REAL FKs ONLY (5/5 intra-domain FKs, zero fake SalesLeads->TestDrives or TestDrives->Orders wires!)
    fk_path(ax, [(4.85, 10.02), (5.20, 10.02)], "#047857")                                # Customers -> SalesLeads
    fk_path(ax, [(2.67, 9.28), (2.67, 8.94)], "#047857")                                  # Customers -> TradeInRequests
    fk_path(ax, [(3.65, 9.28), (3.65, 9.15), (12.20, 9.15), (12.20, 9.28)], "#047857")    # Customers -> TestDriveBookings
    fk_path(ax, [(4.20, 9.28), (4.20, 9.07), (11.50, 9.07), (11.50, 8.94)], "#065F46")    # Customers -> VehicleOrders
    fk_path(ax, [(9.00, 8.20), (9.30, 8.20)], "#047857")                                  # Promotions -> VehicleOrders

    # ===== DOMAIN 4 (BOTTOM-LEFT): XƯỞNG 5S, PHỤ TÙNG & TRẠM SẠC EV (4 BẢNG) =====
    # x: 0.25 -> 7.30, y: 0.90 -> 7.04 (h=6.14)
    draw_domain(ax, 0.25, 0.90, 7.05, 6.14,
                "PHÂN HỆ 4: XƯỞNG 5S, KHO PHỤ TÙNG & TRẠM SẠC EV (4 BẢNG)",
                "#ECFEFF", "#0E7490", "#155E75")

    draw_card(ax, 0.50, 5.04, 6.60, 1.54, 19, "ChargingStations (Trạm sạc Siêu nhanh EV 350kW)", [
        ("PK", "StationId : INT   |   UQ StationCode"),
        ("FK", "ShowroomId -> Showrooms"),
        ("", "Name, PowerKw (180–350kW), ConnectorType (CCS2)"),
        ("", "PricePerKwh, Status [Available|Charging|Maintenance]"),
    ], "#0E7490", "#155E75")

    draw_card(ax, 0.50, 3.20, 6.60, 1.56, 21, "ServiceAppointments (Lệnh Bảo dưỡng 5S & Pin SoH)", [
        ("PK", "ServiceId : INT   |   UQ ServiceCode"),
        ("FK", "CustomerId -> Customers | ShowroomId | TechnicianId -> Emp"),
        ("", "VehicleName, PlateOrVin, FuelType, BatteryHealthSoH (%)"),
        ("", "ServiceType, LaborCost, PartsCost, TotalCost, Status"),
    ], "#155E75", "#0E7490")

    draw_card(ax, 0.50, 1.14, 3.15, 1.76, 20, "PartsInventory (Phụ tùng)", [
        ("PK", "PartId  |  UQ PartCode"),
        ("", "Name, Category, UnitPrice"),
        ("", "StockQuantity : INT"),
        ("", "LowStockThreshold : INT"),
        ("", "ApplicableFuelType"),
    ], "#0E7490", "#155E75")

    draw_card(ax, 3.92, 1.14, 3.18, 1.76, 22, "ServiceOrderParts (N–N)", [
        ("PF", "ServiceId -> ServiceAppointments"),
        ("PF", "PartId -> PartsInventory"),
        ("", "Quantity : INT (> 0)"),
        ("", "UnitPriceSnapshot : DECIMAL"),
        ("", "LineTotal : DECIMAL(18,2)"),
    ], "#155E75", "#0E7490")

    # Domain 4 REAL FKs (2/2 intra-domain FKs)
    fk_path(ax, [(3.65, 2.02), (3.92, 2.02)], "#0E7490")  # PartsInventory -> ServiceOrderParts
    fk_path(ax, [(5.50, 3.20), (5.50, 2.90)], "#155E75")  # ServiceAppointments -> ServiceOrderParts

    # ===== DOMAIN 5 (BOTTOM-RIGHT): AUTO-ƯU TIÊN SLA, AI HỖ TRỢ & THAM SỐ (5 BẢNG) =====
    # x: 7.55 -> 14.75, y: 0.90 -> 7.04 (h=6.14)
    # Note: ZERO fake intra-domain wires! AutomationRules & SystemSettings are standalone config tables;
    # PriorityWorkQueue, AiManagementInsights, AiConversations link via real cross-domain FKs to Showrooms/Employees/Customers!
    draw_domain(ax, 7.55, 0.90, 7.20, 6.14,
                "PHÂN HỆ 5: AUTO-ƯU TIÊN SLA, AI HỖ TRỢ & THAM SỐ (5 BẢNG)",
                "#F5F3FF", "#6D28D9", "#5B21B6")

    draw_card(ax, 7.75, 5.14, 3.30, 1.44, 25, "AutomationRules (6 Luật)", [
        ("PK", "RuleId  |  UQ RuleCode"),
        ("", "Name, Category"),
        ("", "PriorityBoost, SlaMinutes"),
        ("", "AutoAssignRoleCode, IsActive"),
    ], "#6D28D9", "#5B21B6")

    draw_card(ax, 11.25, 5.14, 3.30, 1.44, 24, "SystemSettings", [
        ("PK", "SettingKey : VARCHAR(60)"),
        ("", "SettingValue : NVARCHAR"),
        ("", "Description : NVARCHAR"),
        ("", "UpdatedAt : DATETIME2"),
    ], "#6D28D9", "#5B21B6")

    draw_card(ax, 7.75, 3.16, 6.80, 1.70, 26, "PriorityWorkQueue (Hàng đợi Công việc SLA 0–100đ)", [
        ("PK", "WorkItemId : INT   |   UQ WorkCode"),
        ("FK", "ShowroomId -> Showrooms   |   AssignedEmployeeId -> Employees"),
        ("", "SourceType [Lead|Order|TestDrive|TradeIn|Service], SourceRefCode"),
        ("", "PriorityScore (0–100), PriorityTier [P1..P4], SlaDueAt, Status"),
    ], "#5B21B6", "#4C1D95")

    draw_card(ax, 7.75, 1.14, 3.35, 1.74, 27, "AiManagementInsights", [
        ("PK", "InsightId | UQ InsightCode"),
        ("FK", "GeneratedByEmployeeId -> Emp"),
        ("", "Domain, ActionType"),
        ("", "Severity, EstimatedImpactVnd"),
        ("", "Status [Active|Executed]"),
    ], "#5B21B6", "#4C1D95")

    draw_card(ax, 11.30, 1.14, 3.25, 1.74, 23, "AiConversations", [
        ("PK", "ConversationId : INT"),
        ("FK", "CustomerId -> Customers (NULL)"),
        ("", "UserMessage, AiResponse"),
        ("", "DetectedIntent, Channel"),
        ("", "CreatedAt : DATETIME2"),
    ], "#6D28D9", "#5B21B6")

    # ===== CROSS-DOMAIN REAL FOREIGN KEYS (CLEAN OUTER GUTTERS, ZERO CROSSING BOXES!) =====
    # 1. VehicleModels [10] (1) ---> SalesLeads [14] (N) via InterestedModelId
    fk_path(ax, [(6.60, 11.64), (6.60, 10.76)], "#B45309", lw=1.5, ls="--",
            label="ModelId", label_pos=(6.60, 11.30))
    # 2. VehicleModels [10] (1) ---> TestDriveBookings [15] (N) via ModelId
    fk_path(ax, [(8.25, 11.64), (8.25, 11.30), (11.35, 11.30), (11.35, 10.76)], "#B45309", lw=1.45, ls="--")
    # 3. VehicleInventory [12] (1) ---> VehicleOrders [18] (N) via InventoryId (Khóa VIN) along right gutter
    fk_path(ax, [(14.52, 12.42), (14.64, 12.42), (14.64, 8.20), (14.50, 8.20)], "#92400E", lw=1.65, ls="--",
            label="VIN", label_pos=(14.64, 11.30))
    # 4. Customers [13] (1) ---> ServiceAppointments [21] (N) via CustomerId along left gutter
    fk_path(ax, [(0.50, 10.02), (0.37, 10.02), (0.37, 3.98), (0.50, 3.98)], "#047857", lw=1.55, ls="--",
            label="CustId", label_pos=(0.37, 7.15))

    # ===== BOTTOM LEGEND BAR =====
    ax.add_patch(patches.FancyBboxPatch(
        (0.25, 0.16), 14.50, 0.56,
        boxstyle="round,pad=0.0,rounding_size=0.08",
        facecolor="#F8FAFC", edgecolor="#94A3B8", linewidth=1.2, zorder=2
    ))
    # Draw mini Crow's Foot icon inside legend
    fk_path(ax, [(0.55, 0.44), (1.35, 0.44)], "#1E3A8A", lw=1.6)
    ax.text(
        8.15, 0.44,
        "CHÚ THÍCH:  |——< Quan hệ 1–N (Crow's Foot)   •   [PK] Khóa chính   •   [FK] Khóa ngoại (ghi rõ -> Bảng cha)   •   "
        "[PF] Khóa tổ hợp (N–N)   •   [UQ] Duy nhất   •   Nét đứt = FK liên phân hệ   •   28 Bảng 3NF (36 FK) + 2 Views + 1 SP",
        color="#0F172A", fontsize=7.9, fontweight="bold", ha="center", va="center", zorder=3
    )

    plt.tight_layout(pad=0.14)
    OUT_IMG.parent.mkdir(parents=True, exist_ok=True)
    BACKUP_IMG.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_IMG, dpi=260, bbox_inches="tight", facecolor="#FFFFFF")
    fig.savefig(BACKUP_IMG, dpi=260, bbox_inches="tight", facecolor="#FFFFFF")
    plt.close(fig)
    print(f"CROWSFOOT_ERD_SAVED: {OUT_IMG} ({OUT_IMG.stat().st_size} bytes)")


if __name__ == "__main__":
    build_beautiful_erd()
