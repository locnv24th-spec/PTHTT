using System.Security.Claims;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.SignalR;
using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Data;
using AutoVerse.Api.DTOs;
using AutoVerse.Api.Hubs;
using AutoVerse.Api.Models;
using AutoVerse.Api.Services;

namespace AutoVerse.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class SalesController : ControllerBase
{
    private readonly AutoVerseDbContext _db;
    private readonly IHubContext<AutoVerseHub> _hub;
    private readonly AutonomousOpsService _ops;
    private readonly AuthService _auth;

    public SalesController(AutoVerseDbContext db, IHubContext<AutoVerseHub> hub, AutonomousOpsService ops, AuthService auth)
    {
        _db = db;
        _hub = hub;
        _ops = ops;
        _auth = auth;
    }

    // ==================== PRIVATE CONCIERGE & GUEST TEST-DRIVE BOOKING (KHÔNG BẮT BUỘC ĐĂNG NHẬP TRƯỚC) ====================
    [AllowAnonymous]
    [HttpPost("concierge-booking")]
    public async Task<IActionResult> ConciergeBooking([FromBody] GuestConciergeBookingRequest req)
    {
        if (string.IsNullOrWhiteSpace(req.FullName) || string.IsNullOrWhiteSpace(req.Phone))
            return BadRequest(new { message = "Vui lòng nhập Họ tên và Số điện thoại liên hệ." });

        var model = await _db.VehicleModels.FindAsync(req.ModelId);
        if (model == null) return NotFound(new { message = "Không tìm thấy mẫu xe đã chọn." });

        Customer? cust = null;
        if (User.Identity?.IsAuthenticated == true && User.FindFirstValue("account_type") == "customer")
        {
            var cid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
            cust = await _db.Customers.FindAsync(cid);
        }
        var phoneTrim = req.Phone.Trim();
        var emailTrim = string.IsNullOrWhiteSpace(req.Email) ? $"vip.{phoneTrim}@client.autoverse.vn" : req.Email.Trim().ToLowerInvariant();
        cust ??= await _db.Customers.FirstOrDefaultAsync(c => c.Phone == phoneTrim || c.Email.ToLower() == emailTrim);

        if (cust == null)
        {
            var nextNum = (await _db.Customers.CountAsync()) + 1;
            cust = new Customer
            {
                CustomerCode = $"KH{nextNum:0000}",
                FullName = req.FullName.Trim(),
                Phone = phoneTrim,
                Email = emailTrim,
                City = "TP. Hồ Chí Minh",
                PasswordHash = _auth.HashPassword("123456"),
                VipTier = model.BasePrice >= 2_500_000_000m ? "Gold" : "Silver",
                LoyaltyPoints = 1000,
                PreferredFuelType = model.FuelType,
                RegisteredAt = DateTime.Now,
                IsActive = true
            };
            _db.Customers.Add(cust);
            await _db.SaveChangesAsync();
        }

        var dealValue = req.BudgetMax ?? model.BasePrice;
        var assignee = await _ops.SelectOptimalAssigneeAsync("SALES", req.ShowroomId, dealValue);
        var profile = _ops.ComputePriorityProfile(cust.VipTier, dealValue, req.RequestType == "TestDrive" ? "TestDriveScheduled" : "New",
            req.SourcePlatform == "MobileApp" ? "MobileApp" : "WebShowroom", false);

        string? qrCodeToken = null;
        string? bookingCode = null;
        if (req.RequestType == "TestDrive")
        {
            var seq = (await _db.TestDriveBookings.CountAsync()) + 1;
            var td = new TestDriveBooking
            {
                BookingCode = $"TD-{DateTime.Now:yyyy}-{seq:000}",
                CustomerId = cust.CustomerId,
                ModelId = model.ModelId,
                ShowroomId = req.ShowroomId,
                AssignedSalesId = assignee?.EmployeeId ?? 3,
                ScheduledAt = req.ScheduledAt ?? DateTime.Now.AddDays(1),
                QrCodeToken = $"AV-VIP-{Guid.NewGuid().ToString("N")[..6].ToUpperInvariant()}",
                SourcePlatform = req.SourcePlatform == "MobileApp" ? "MobileApp" : "Web",
                Status = "Scheduled",
                Feedback = req.Notes,
                CreatedAt = DateTime.Now
            };
            _db.TestDriveBookings.Add(td);
            qrCodeToken = td.QrCodeToken;
            bookingCode = td.BookingCode;
        }

        var leadSeq = (await _db.SalesLeads.CountAsync()) + 1;
        var lead = new SalesLead
        {
            LeadCode = $"LD-{DateTime.Now:yyyy}-{leadSeq:000}",
            CustomerId = cust.CustomerId,
            FullName = cust.FullName,
            Phone = cust.Phone,
            Email = cust.Email,
            InterestedModelId = model.ModelId,
            AssignedSalesId = assignee?.EmployeeId ?? 3,
            SourceChannel = req.SourcePlatform == "MobileApp" ? "MobileApp" : "WebShowroom",
            Stage = req.RequestType == "TestDrive" ? "TestDriveScheduled" : "New",
            BudgetMax = dealValue,
            PriorityScore = profile.Score,
            PriorityTier = profile.Tier,
            AutoPriorityReason = profile.Reason,
            SlaDueAt = DateTime.Now.AddMinutes(profile.SlaMins),
            Notes = string.IsNullOrWhiteSpace(req.Notes) ? $"Yêu cầu {req.RequestType} cho {model.Name}" : req.Notes,
            CreatedAt = DateTime.Now,
            UpdatedAt = DateTime.Now
        };
        _db.SalesLeads.Add(lead);
        await _db.SaveChangesAsync();

        await _ops.EnqueueOrUpdateWorkItemAsync(
            req.RequestType == "TestDrive" ? "TestDrive" : "Lead",
            bookingCode ?? lead.LeadCode,
            $"[Auto {profile.Tier}] {(req.RequestType == "TestDrive" ? "Đón tiếp Lái thử" : "Tư vấn Báo giá Riêng")} {model.Name} — KH {cust.FullName}",
            profile.Score, profile.Tier, profile.Reason,
            $"AI Đề xuất: Liên hệ xác nhận với KH {cust.FullName} ({cust.Phone}) trong {profile.SlaMins} phút; chuẩn bị báo giá lăn bánh & phương án tài chính.",
            req.ShowroomId, assignee?.EmployeeId, profile.SlaMins,
            req.RequestType == "TestDrive" ? "RULE-QR-TESTDRIVE" : "RULE-VIP-PLATINUM");

        await _hub.Clients.All.SendAsync("DataSynced", new
        {
            eventType = req.RequestType == "TestDrive" ? "VIP_TEST_DRIVE_BOOKED" : "CONCIERGE_LEAD_CREATED",
            sourcePlatform = req.SourcePlatform,
            payload = new { lead.LeadCode, bookingCode, qrCodeToken, priorityTier = profile.Tier, assignedTo = assignee?.FullName }
        });

        return Ok(new
        {
            lead.LeadCode,
            bookingCode,
            qrCodeToken,
            priorityScore = profile.Score,
            priorityTier = profile.Tier,
            slaMinutes = profile.SlaMins,
            assignedAdvisor = assignee?.FullName ?? "Chuyên viên AutoVerse Concierge",
            message = req.RequestType == "TestDrive"
                ? $"Đã xác nhận lịch trải nghiệm lái thử riêng tư! Chuyên viên {assignee?.FullName ?? "Concierge"} sẽ đón tiếp quý khách."
                : $"Đã ghi nhận yêu cầu tư vấn riêng! Hệ thống Auto-Priority ({profile.Tier}) đã phân công {assignee?.FullName ?? "Chuyên viên Senior"} phản hồi trong {profile.SlaMins} phút."
        });
    }

    // ==================== TEST DRIVES (Đồng bộ Web <-> Mobile App <-> ERP) ====================
    [HttpGet("test-drives")]
    public async Task<IActionResult> GetTestDrives([FromQuery] bool mineOnly = false)
    {
        var type = User.FindFirstValue("account_type");
        var uid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var q = _db.TestDriveBookings
            .Include(t => t.Customer)
            .Include(t => t.Model)
            .Include(t => t.Showroom)
            .AsQueryable();

        if (type == "customer" || mineOnly) q = q.Where(t => t.CustomerId == uid);

        var list = await q.OrderByDescending(t => t.CreatedAt)
            .Select(t => new
            {
                t.BookingId, t.BookingCode, t.QrCodeToken, t.ScheduledAt, t.SourcePlatform,
                t.Status, t.CustomerRating, t.Feedback, t.CreatedAt,
                customerName = t.Customer.FullName, customerPhone = t.Customer.Phone,
                modelName = t.Model.Name, fuelType = t.Model.FuelType, imageUrl = t.Model.ImageUrl,
                showroomName = t.Showroom.Name, showroomCity = t.Showroom.City
            })
            .ToListAsync();
        return Ok(list);
    }

    [HttpPost("test-drives")]
    public async Task<IActionResult> BookTestDrive([FromBody] TestDriveCreateRequest req)
    {
        var type = User.FindFirstValue("account_type");
        var uid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var customerId = type == "customer" ? uid : (await _db.Customers.Select(c => c.CustomerId).FirstAsync());

        var seq = (await _db.TestDriveBookings.CountAsync()) + 1;
        var td = new TestDriveBooking
        {
            BookingCode = $"TD-{DateTime.Now:yyyy}-{seq:000}",
            CustomerId = customerId,
            ModelId = req.ModelId,
            ShowroomId = req.ShowroomId,
            AssignedSalesId = 3,
            ScheduledAt = req.ScheduledAt,
            QrCodeToken = $"AV-TD-{Guid.NewGuid().ToString("N")[..6].ToUpperInvariant()}",
            SourcePlatform = req.SourcePlatform == "MobileApp" ? "MobileApp" : "Web",
            Status = "Scheduled",
            Feedback = req.Notes,
            CreatedAt = DateTime.Now
        };
        _db.TestDriveBookings.Add(td);

        // Tự động tạo Lead trong CRM nếu chưa có
        var cust = await _db.Customers.FindAsync(customerId);
        var leadSeq = (await _db.SalesLeads.CountAsync()) + 1;
        _db.SalesLeads.Add(new SalesLead
        {
            LeadCode = $"LD-{DateTime.Now:yyyy}-{leadSeq:000}",
            CustomerId = customerId,
            FullName = cust?.FullName ?? "Khách hàng",
            Phone = cust?.Phone ?? "",
            Email = cust?.Email,
            InterestedModelId = req.ModelId,
            AssignedSalesId = 3,
            SourceChannel = td.SourcePlatform == "MobileApp" ? "MobileApp" : "WebShowroom",
            Stage = "TestDriveScheduled",
            Notes = $"Đặt lịch lái thử {td.BookingCode} từ {td.SourcePlatform}",
            CreatedAt = DateTime.Now,
            UpdatedAt = DateTime.Now
        });

        await _db.SaveChangesAsync();

        var tdModel = await _db.VehicleModels.FindAsync(req.ModelId);
        var tdAssignee = await _ops.SelectOptimalAssigneeAsync("SALES", req.ShowroomId, tdModel?.BasePrice ?? 1_800_000_000m);
        var tdPrio = _ops.ComputePriorityProfile(cust?.VipTier, tdModel?.BasePrice ?? 1_800_000_000m, "TestDriveScheduled", td.SourcePlatform, false);
        await _ops.EnqueueOrUpdateWorkItemAsync(
            "TestDrive", td.BookingCode,
            $"Chuẩn bị Xe Lái thử {tdModel?.Name} & Đón QR {td.QrCodeToken} — KH {cust?.FullName}",
            tdPrio.Score, tdPrio.Tier, tdPrio.Reason,
            $"AI Đề xuất: Điều xe lái thử sẵn sàng trước giờ hẹn, chuẩn bị bảng TCO 5 năm cho KH {cust?.FullName}.",
            req.ShowroomId, tdAssignee?.EmployeeId ?? 3, tdPrio.SlaMins, "RULE-QR-TESTDRIVE");

        await _hub.Clients.All.SendAsync("DataSynced", new
        {
            eventType = "TEST_DRIVE_BOOKED",
            sourcePlatform = td.SourcePlatform,
            payload = new { td.BookingCode, td.QrCodeToken, customerName = cust?.FullName }
        });

        return Ok(new { td.BookingId, td.BookingCode, td.QrCodeToken, td.Status, message = $"Đặt lịch lái thử thành công! Mã QR: {td.QrCodeToken}" });
    }

    [HttpPost("test-drives/qr-checkin")]
    public async Task<IActionResult> QrCheckInTestDrive([FromBody] Dictionary<string, string> body)
    {
        var token = (body.GetValueOrDefault("qrToken") ?? "").Trim().ToUpperInvariant();
        var td = await _db.TestDriveBookings.Include(t => t.Customer).Include(t => t.Model)
            .FirstOrDefaultAsync(t => t.QrCodeToken == token || t.BookingCode == token);
        if (td == null) return NotFound(new { message = "Không tìm thấy lịch lái thử với mã QR này." });

        td.Status = td.Status == "Scheduled" ? "CheckedIn" : "Completed";
        await _db.SaveChangesAsync();

        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "TEST_DRIVE_UPDATED", sourcePlatform = "ERP", payload = new { td.BookingCode, td.Status } });
        return Ok(new { message = $"Đã cập nhật lịch {td.BookingCode} ({td.Customer.FullName} - {td.Model.Name}) sang '{td.Status}'!", td.Status });
    }

    // ==================== VEHICLE ORDERS & ONLINE VIN DEPOSIT ====================
    [HttpGet("orders")]
    public async Task<IActionResult> GetOrders([FromQuery] bool mineOnly = false)
    {
        var type = User.FindFirstValue("account_type");
        var uid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var q = _db.VehicleOrders
            .Include(o => o.Customer)
            .Include(o => o.Inventory).ThenInclude(i => i.Model)
            .Include(o => o.SalesEmployee)
            .AsQueryable();

        if (type == "customer" || mineOnly) q = q.Where(o => o.CustomerId == uid);

        var list = await q.OrderByDescending(o => o.CreatedAt)
            .Select(o => new
            {
                o.OrderId, o.OrderCode, o.Status, o.SourcePlatform, o.CreatedAt, o.DeliveredAt,
                o.VehicleBasePrice, o.OptionsPrice, o.DiscountAmount, o.TradeInDeduction, o.RegistrationTax,
                o.TotalOnRoadPrice, o.DepositAmount, o.PaymentType, o.LoanTermMonths, o.InterestRatePercent,
                o.MonthlyInstallment, o.SalesCommissionAmount, o.ConfiguredOptionsJson,
                customerName = o.Customer.FullName, customerPhone = o.Customer.Phone, vipTier = o.Customer.VipTier,
                vinNumber = o.Inventory.VinNumber, exteriorColor = o.Inventory.ExteriorColor,
                modelName = o.Inventory.Model.Name, fuelType = o.Inventory.Model.FuelType, imageUrl = o.Inventory.Model.ImageUrl,
                salesName = o.SalesEmployee != null ? o.SalesEmployee.FullName : "Trực tuyến"
            })
            .ToListAsync();
        return Ok(list);
    }

    [HttpPost("orders")]
    public async Task<IActionResult> CreateOrder([FromBody] VehicleOrderCreateRequest req)
    {
        var type = User.FindFirstValue("account_type");
        var uid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var customerId = type == "customer" ? uid : (await _db.Customers.Select(c => c.CustomerId).FirstAsync());

        var inv = await _db.VehicleInventory.Include(i => i.Model).FirstOrDefaultAsync(i => i.InventoryId == req.InventoryId);
        if (inv == null) return NotFound(new { message = "Không tìm thấy xe theo số VIN." });
        if (inv.Status != "ShowroomDisplay" && inv.Status != "InStock")
            return Conflict(new { message = $"Xe số VIN {inv.VinNumber} hiện không còn sẵn (trạng thái: {inv.Status})." });

        var settings = await _db.SystemSettings.ToDictionaryAsync(s => s.SettingKey, s => s.SettingValue);
        var evTaxPct = decimal.TryParse(settings.GetValueOrDefault("EvRegistrationTaxPercent", "0"), out var et) ? et : 0m;
        var iceTaxPct = decimal.TryParse(settings.GetValueOrDefault("IceRegistrationTaxPercent", "10"), out var it) ? it : 10m;
        var depositPct = decimal.TryParse(settings.GetValueOrDefault("DepositPercent", "5"), out var dp) ? dp : 5m;
        var bankRate = decimal.TryParse(settings.GetValueOrDefault("DefaultBankInterestRate", "8.5"), out var br) ? br : 8.5m;

        decimal discount = 0;
        int? promoId = null;
        if (!string.IsNullOrWhiteSpace(req.PromotionCode))
        {
            var code = req.PromotionCode.Trim().ToUpperInvariant();
            var promo = await _db.Promotions.FirstOrDefaultAsync(p => p.Code == code && p.IsActive);
            if (promo != null && (promo.ApplicableFuelType == "All" || promo.ApplicableFuelType == inv.Model.FuelType))
            {
                promoId = promo.PromotionId;
                discount = promo.DiscountAmount > 0 ? promo.DiscountAmount : Math.Round(inv.SellingPrice * promo.DiscountPercent / 100m, 0);
            }
        }

        var basePrice = inv.SellingPrice;
        var regTax = Math.Round(basePrice * (inv.Model.FuelType == "EV" ? evTaxPct : iceTaxPct) / 100m, 0);
        var totalOnRoad = Math.Max(0, basePrice + req.OptionsPrice - discount - req.TradeInDeduction + regTax);
        var deposit = Math.Round(totalOnRoad * depositPct / 100m, 0);

        decimal? monthly = null;
        int? termMonths = null;
        if (req.PaymentType == "Installment")
        {
            termMonths = req.LoanTermMonths ?? 60;
            var downPct = Math.Clamp(req.DownPaymentPercent ?? 20m, 15m, 80m);
            var loanPrincipal = totalOnRoad * (1m - downPct / 100m);
            var r = (double)(bankRate / 100m / 12m);
            monthly = Math.Round((decimal)((double)loanPrincipal * (r * Math.Pow(1 + r, termMonths.Value)) / (Math.Pow(1 + r, termMonths.Value) - 1)), 0);
        }

        // Khóa số VIN ngay lập tức + Auto-Dispatch nhân sự tối ưu (Chống trùng đơn giữa Web & Mobile App!)
        inv.Status = "Reserved";
        var optimalEmp = type == "employee"
            ? await _db.Employees.Include(e => e.Role).FirstOrDefaultAsync(e => e.EmployeeId == uid)
            : await _ops.SelectOptimalAssigneeAsync("SALES", inv.ShowroomId, totalOnRoad);
        var salesId = optimalEmp?.EmployeeId ?? 3;
        var salesEmp = optimalEmp ?? await _db.Employees.Include(e => e.Role).FirstOrDefaultAsync(e => e.EmployeeId == salesId);
        var commission = Math.Round(totalOnRoad * (salesEmp?.Role.CommissionRatePercent ?? 1.0m) / 100m, 0);

        var seq = (await _db.VehicleOrders.CountAsync()) + 1;
        var order = new VehicleOrder
        {
            OrderCode = $"ORD-{DateTime.Now:yyyy}-{seq:0000}",
            CustomerId = customerId,
            InventoryId = inv.InventoryId,
            SalesEmployeeId = salesId,
            PromotionId = promoId,
            ConfiguredOptionsJson = req.ConfiguredOptionsJson,
            VehicleBasePrice = basePrice,
            OptionsPrice = req.OptionsPrice,
            DiscountAmount = discount,
            TradeInDeduction = req.TradeInDeduction,
            RegistrationTax = regTax,
            TotalOnRoadPrice = totalOnRoad,
            DepositAmount = deposit,
            PaymentType = req.PaymentType,
            LoanTermMonths = termMonths,
            InterestRatePercent = req.PaymentType == "Installment" ? bankRate : null,
            MonthlyInstallment = monthly,
            SalesCommissionAmount = commission,
            SourcePlatform = req.SourcePlatform == "MobileApp" ? "MobileApp" : "Web",
            Status = "Deposited",
            CreatedAt = DateTime.Now
        };
        _db.VehicleOrders.Add(order);

        var cust = await _db.Customers.FindAsync(customerId);
        if (cust != null)
        {
            cust.LoyaltyPoints += 2500;
            if (cust.LoyaltyPoints >= 15000) cust.VipTier = "Platinum";
            else if (cust.LoyaltyPoints >= 5000) cust.VipTier = "Gold";
        }

        await _db.SaveChangesAsync();

        var prio = _ops.ComputePriorityProfile(cust?.VipTier, totalOnRoad, "Negotiating", order.SourcePlatform, true);
        await _ops.EnqueueOrUpdateWorkItemAsync(
            "Order", order.OrderCode,
            $"Hoàn tất Hợp đồng A4 & Bàn giao VIN {inv.VinNumber} ({inv.Model.Name}) — KH {cust?.FullName}",
            prio.Score, prio.Tier, prio.Reason,
            $"AI Đề xuất: Xác nhận khoản đặt cọc {deposit:N0}đ, xuất Hợp đồng A4 cho KH {cust?.FullName} trong {prio.SlaMins} phút.",
            inv.ShowroomId, salesId, prio.SlaMins, "RULE-VIN-DEPOSIT");

        await _hub.Clients.All.SendAsync("DataSynced", new
        {
            eventType = "ORDER_DEPOSITED",
            sourcePlatform = order.SourcePlatform,
            payload = new { order.OrderCode, inv.VinNumber, modelName = inv.Model.Name, order.TotalOnRoadPrice }
        });

        return Ok(new { order.OrderId, order.OrderCode, inv.VinNumber, order.DepositAmount, order.TotalOnRoadPrice, order.MonthlyInstallment, message = $"Đặt cọc giữ số khung VIN {inv.VinNumber} thành công!" });
    }

    [HttpPatch("orders/{id:int}/status")]
    public async Task<IActionResult> UpdateOrderStatus(int id, [FromBody] Dictionary<string, string> body)
    {
        var order = await _db.VehicleOrders.Include(o => o.Inventory).FirstOrDefaultAsync(o => o.OrderId == id);
        if (order == null) return NotFound();
        var st = body.GetValueOrDefault("status") ?? "";
        order.Status = st;
        if (st == "Delivered")
        {
            order.DeliveredAt = DateTime.Now;
            order.Inventory.Status = "Sold";
        }
        else if (st == "Cancelled")
        {
            order.Inventory.Status = "ShowroomDisplay";
        }
        await _db.SaveChangesAsync();

        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "ORDER_STATUS_UPDATED", sourcePlatform = "ERP", payload = new { order.OrderCode, st } });
        return Ok(order);
    }

    // ==================== CRM LEADS & TRADE-IN ====================
    [HttpGet("leads")]
    public async Task<IActionResult> GetLeads()
    {
        var list = await _db.SalesLeads
            .Include(l => l.InterestedModel)
            .Include(l => l.AssignedSales)
            .OrderByDescending(l => l.PriorityScore)
            .ThenByDescending(l => l.UpdatedAt)
            .Select(l => new
            {
                l.LeadId, l.LeadCode, l.FullName, l.Phone, l.Email, l.SourceChannel, l.Stage, l.BudgetMax,
                l.PriorityScore, l.PriorityTier, l.AutoPriorityReason, l.SlaDueAt,
                l.Notes, l.CreatedAt,
                modelName = l.InterestedModel != null ? l.InterestedModel.Name : "Chưa chọn",
                salesName = l.AssignedSales != null ? l.AssignedSales.FullName : "Chưa gán"
            }).ToListAsync();
        return Ok(list);
    }

    [HttpPost("leads")]
    public async Task<IActionResult> CreateLead([FromBody] LeadCreateRequest req)
    {
        var seq = (await _db.SalesLeads.CountAsync()) + 1;
        var lead = new SalesLead
        {
            LeadCode = $"LD-{DateTime.Now:yyyy}-{seq:000}",
            FullName = req.FullName.Trim(),
            Phone = req.Phone.Trim(),
            Email = req.Email?.Trim(),
            InterestedModelId = req.InterestedModelId,
            AssignedSalesId = 3,
            SourceChannel = req.SourceChannel,
            Stage = "New",
            BudgetMax = req.BudgetMax,
            Notes = req.Notes,
            CreatedAt = DateTime.Now,
            UpdatedAt = DateTime.Now
        };
        _db.SalesLeads.Add(lead);
        await _db.SaveChangesAsync();
        return Ok(lead);
    }

    [HttpPatch("leads/{id:int}/stage")]
    public async Task<IActionResult> UpdateLeadStage(int id, [FromBody] Dictionary<string, string> body)
    {
        var lead = await _db.SalesLeads.FindAsync(id);
        if (lead == null) return NotFound();
        if (body.TryGetValue("stage", out var stage))
        {
            lead.Stage = stage;
            lead.UpdatedAt = DateTime.Now;
            await _db.SaveChangesAsync();
        }
        return Ok(lead);
    }

    [HttpGet("trade-ins")]
    public async Task<IActionResult> GetTradeIns()
    {
        var list = await _db.TradeInRequests.Include(t => t.Customer).Include(t => t.TargetModel)
            .OrderByDescending(t => t.CreatedAt)
            .Select(t => new
            {
                t.TradeInId, t.RequestCode, customerName = t.Customer.FullName,
                t.CurrentVehicleMake, t.CurrentVehicleModel, t.ManufactureYear, t.OdometerKm,
                t.ConditionGrade, t.EstimatedValue, targetModelName = t.TargetModel != null ? t.TargetModel.Name : null,
                t.Status, t.CreatedAt
            }).ToListAsync();
        return Ok(list);
    }

    [HttpPost("trade-ins")]
    public async Task<IActionResult> SubmitTradeIn([FromBody] TradeInCreateRequest req)
    {
        var type = User.FindFirstValue("account_type");
        var uid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var customerId = type == "customer" ? uid : 1;

        // Công thức AI ước tính giá thu cũ dựa theo năm sản xuất, ODO và tình trạng
        var age = Math.Max(0, DateTime.Now.Year - req.ManufactureYear);
        decimal baseEstimate = 1_100_000_000m * (decimal)Math.Pow(0.88, age);
        var kmPenalty = Math.Min(0.25m, (req.OdometerKm / 10000m) * 0.015m);
        var gradeFactor = req.ConditionGrade == "Excellent" ? 1.08m : (req.ConditionGrade == "Good" ? 1.0m : 0.85m);
        var estimated = Math.Round(Math.Max(180_000_000m, baseEstimate * (1m - kmPenalty) * gradeFactor) / 1_000_000m) * 1_000_000m;

        var seq = (await _db.TradeInRequests.CountAsync()) + 1;
        var ti = new TradeInRequest
        {
            RequestCode = $"TI-{DateTime.Now:yyyy}-{seq:000}",
            CustomerId = customerId,
            CurrentVehicleMake = req.CurrentVehicleMake.Trim(),
            CurrentVehicleModel = req.CurrentVehicleModel.Trim(),
            ManufactureYear = req.ManufactureYear,
            OdometerKm = req.OdometerKm,
            ConditionGrade = req.ConditionGrade,
            EstimatedValue = estimated,
            TargetModelId = req.TargetModelId,
            Status = "Pending",
            CreatedAt = DateTime.Now
        };
        _db.TradeInRequests.Add(ti);
        await _db.SaveChangesAsync();

        var tiCust = await _db.Customers.FindAsync(customerId);
        var tiAssignee = await _ops.SelectOptimalAssigneeAsync("SALES", 1, estimated);
        var tiPrio = _ops.ComputePriorityProfile(tiCust?.VipTier, estimated, "Negotiating", "WebShowroom", true);
        await _ops.EnqueueOrUpdateWorkItemAsync(
            "TradeIn", ti.RequestCode,
            $"Thẩm định & Phê duyệt Giá Thu cũ {ti.CurrentVehicleMake} {ti.CurrentVehicleModel} ({estimated / 1e6m:N0}tr) — KH {tiCust?.FullName}",
            tiPrio.Score, tiPrio.Tier, tiPrio.Reason,
            $"AI Đề xuất: Kiểm định hồ sơ thu cũ {ti.RequestCode} và gửi báo giá đối trừ xe mới trong {tiPrio.SlaMins} phút.",
            1, tiAssignee?.EmployeeId ?? 3, tiPrio.SlaMins, "RULE-VIP-PLATINUM");

        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "TRADEIN_SUBMITTED", sourcePlatform = type == "customer" ? "CustomerPortal" : "ERP", payload = new { ti.RequestCode, ti.EstimatedValue } });
        return Ok(ti);
    }

    [HttpPatch("trade-ins/{id:int}/status")]
    public async Task<IActionResult> UpdateTradeInStatus(int id, [FromBody] Dictionary<string, string> body)
    {
        var ti = await _db.TradeInRequests.FindAsync(id);
        if (ti == null) return NotFound();
        if (body.TryGetValue("status", out var st))
        {
            ti.Status = st;
            await _db.SaveChangesAsync();
            await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "TRADEIN_UPDATED", sourcePlatform = "ERP", payload = new { ti.RequestCode, st } });
        }
        return Ok(ti);
    }
}
