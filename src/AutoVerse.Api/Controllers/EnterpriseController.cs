using System.Text;
using System.Text.Json;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Data;
using AutoVerse.Api.DTOs;
using AutoVerse.Api.Models;

namespace AutoVerse.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class EnterpriseController : ControllerBase
{
    private readonly AutoVerseDbContext _db;

    public EnterpriseController(AutoVerseDbContext db) => _db = db;

    // ==================== EXECUTIVE BI DASHBOARD ====================
    [HttpGet("dashboard")]
    public async Task<IActionResult> GetDashboard()
    {
        var orders = await _db.VehicleOrders
            .Include(o => o.Inventory).ThenInclude(i => i.Model)
            .Include(o => o.Customer)
            .Where(o => o.Status != "Cancelled")
            .ToListAsync();

        var serviceRev = await _db.ServiceAppointments.Where(s => s.Status != "Cancelled").SumAsync(s => (decimal?)s.TotalCost) ?? 0m;
        var vehicleRev = orders.Sum(o => o.TotalOnRoadPrice);
        var grossProfit = orders.Sum(o => Math.Max(0, o.TotalOnRoadPrice - o.Inventory.CostPrice - o.RegistrationTax));
        var totalVins = await _db.VehicleInventory.CountAsync();
        var availableVins = await _db.VehicleInventory.CountAsync(i => i.Status == "ShowroomDisplay" || i.Status == "InStock");
        var evVins = await _db.VehicleInventory.Include(i => i.Model).CountAsync(i => i.Model.FuelType == "EV");
        var activeLeads = await _db.SalesLeads.CountAsync(l => l.Stage != "Won" && l.Stage != "Lost");
        var aiChatsCount = await _db.AiConversations.CountAsync();
        var mobileSyncCount = orders.Count(o => o.SourcePlatform == "MobileApp")
            + await _db.TestDriveBookings.CountAsync(t => t.SourcePlatform == "MobileApp")
            + await _db.AiConversations.CountAsync(a => a.Channel == "MobileApp");

        var byFuelType = orders
            .GroupBy(o => o.Inventory.Model.FuelType)
            .Select(g => new
            {
                fuelType = g.Key,
                count = g.Count(),
                revenue = g.Sum(x => x.TotalOnRoadPrice),
                profit = g.Sum(x => Math.Max(0, x.TotalOnRoadPrice - x.Inventory.CostPrice - x.RegistrationTax))
            }).ToList();

        var funnel = await _db.SalesLeads
            .GroupBy(l => l.Stage)
            .Select(g => new { stage = g.Key, count = g.Count() })
            .ToListAsync();

        var lowStockParts = await _db.PartsInventory
            .Where(p => p.StockQuantity <= p.LowStockThreshold)
            .Select(p => new { p.PartId, p.PartCode, p.Name, p.StockQuantity, p.LowStockThreshold })
            .ToListAsync();

        var recentOrders = orders.OrderByDescending(o => o.CreatedAt).Take(6).Select(o => new
        {
            o.OrderCode, customerName = o.Customer.FullName, modelName = o.Inventory.Model.Name,
            fuelType = o.Inventory.Model.FuelType, vinNumber = o.Inventory.VinNumber,
            o.TotalOnRoadPrice, o.SourcePlatform, o.Status, o.CreatedAt
        }).ToList();

        return Ok(new
        {
            kpis = new
            {
                totalRevenue = vehicleRev + serviceRev,
                vehicleRevenue = vehicleRev,
                serviceRevenue = serviceRev,
                grossProfit,
                totalVins,
                availableVins,
                evVins,
                activeLeads,
                aiChatsCount,
                mobileSyncCount,
                lowStockPartsCount = lowStockParts.Count
            },
            byFuelType,
            funnel,
            lowStockParts,
            recentOrders
        });
    }

    // ==================== HR, ATTENDANCE & SALES COMMISSION PAYROLL ====================
    [HttpGet("hr-payroll")]
    public async Task<IActionResult> GetHrPayroll()
    {
        var emps = await _db.Employees.Include(e => e.Department).Include(e => e.Role).Include(e => e.Showroom).ToListAsync();
        var orders = await _db.VehicleOrders.Where(o => o.Status != "Cancelled").ToListAsync();
        var atts = await _db.Attendances.OrderByDescending(a => a.WorkDate).Take(30).ToListAsync();

        var payroll = emps.Select(e =>
        {
            var myOrders = orders.Where(o => o.SalesEmployeeId == e.EmployeeId).ToList();
            var comm = myOrders.Sum(o => o.SalesCommissionAmount);
            return new
            {
                e.EmployeeId, e.EmployeeCode, e.FullName, e.Email, e.Phone,
                department = e.Department.Name, role = e.Role.Name, showroom = e.Showroom.Name,
                baseSalary = e.Role.BaseMonthlySalary,
                commissionRate = e.Role.CommissionRatePercent,
                vehiclesSold = myOrders.Count,
                salesVolume = myOrders.Sum(o => o.TotalOnRoadPrice),
                commissionEarned = comm,
                totalPay = e.Role.BaseMonthlySalary + comm
            };
        }).OrderByDescending(x => x.totalPay).ToList();

        return Ok(new { payroll, recentAttendances = atts });
    }

    [HttpPost("attendance")]
    public async Task<IActionResult> RecordAttendance([FromBody] Dictionary<string, object> body)
    {
        var empId = int.Parse(body["employeeId"].ToString()!);
        var action = body["action"].ToString()!;
        var today = DateTime.Today;
        var existing = await _db.Attendances.FirstOrDefaultAsync(a => a.EmployeeId == empId && a.WorkDate == today);

        if (action == "checkin")
        {
            if (existing != null) return BadRequest(new { message = "Nhân viên đã chấm công vào ca hôm nay." });
            _db.Attendances.Add(new Attendance { EmployeeId = empId, WorkDate = today, CheckInTime = DateTime.Now, Status = "OnTime", Note = "Chấm công từ AutoVerse ERP" });
        }
        else
        {
            if (existing == null) return BadRequest(new { message = "Nhân viên chưa chấm công vào ca." });
            existing.CheckOutTime = DateTime.Now;
            existing.WorkedHours = Math.Round(Math.Max(1m, (decimal)(DateTime.Now - existing.CheckInTime!.Value).TotalHours), 2);
        }
        await _db.SaveChangesAsync();
        return Ok(new { message = "Ghi nhận chấm công thành công!" });
    }

    // ==================== CUSTOMERS, PROMOTIONS & SERVER NETWORK INFO ====================
    [AllowAnonymous]
    [HttpGet("server-info")]
    public IActionResult GetServerInfo()
    {
        var lanIp = System.Net.NetworkInformation.NetworkInterface.GetAllNetworkInterfaces()
            .Where(ni => ni.OperationalStatus == System.Net.NetworkInformation.OperationalStatus.Up
                         && ni.NetworkInterfaceType != System.Net.NetworkInformation.NetworkInterfaceType.Loopback
                         && !ni.Description.Contains("Virtual", StringComparison.OrdinalIgnoreCase))
            .SelectMany(ni => ni.GetIPProperties().UnicastAddresses)
            .FirstOrDefault(ua => ua.Address.AddressFamily == System.Net.Sockets.AddressFamily.InterNetwork
                                  && !ua.Address.ToString().StartsWith("169.254"))
            ?.Address.ToString() ?? "localhost";

        return Ok(new
        {
            status = "ONLINE",
            lanIp,
            webUrl = $"http://{lanIp}:5173",
            mobileAppUrl = $"http://{lanIp}:5174",
            apiSwaggerUrl = $"http://{lanIp}:5290/swagger",
            database = "Microsoft SQL Server Express (AutoVerseDB — 24 Tables)"
        });
    }

    [HttpGet("promotions")]
    public async Task<IActionResult> GetPromotions()
    {
        return Ok(await _db.Promotions.OrderByDescending(p => p.IsActive).ThenByDescending(p => p.PromotionId).ToListAsync());
    }

    [HttpPost("promotions")]
    public async Task<IActionResult> CreatePromotion([FromBody] Promotion req)
    {
        var code = req.Code.Trim().ToUpperInvariant();
        if (await _db.Promotions.AnyAsync(p => p.Code == code))
            return BadRequest(new { message = "Mã khuyến mãi đã tồn tại." });
        req.Code = code;
        req.IsActive = true;
        _db.Promotions.Add(req);
        await _db.SaveChangesAsync();
        return Ok(req);
    }

    [HttpPatch("promotions/{id:int}/toggle")]
    public async Task<IActionResult> TogglePromotion(int id)
    {
        var p = await _db.Promotions.FindAsync(id);
        if (p == null) return NotFound();
        p.IsActive = !p.IsActive;
        await _db.SaveChangesAsync();
        return Ok(p);
    }

    [HttpGet("customers")]
    public async Task<IActionResult> GetCustomers()
    {
        return Ok(await _db.Customers.OrderByDescending(c => c.LoyaltyPoints)
            .Select(c => new { c.CustomerId, c.CustomerCode, c.FullName, c.Phone, c.Email, c.City, c.VipTier, c.LoyaltyPoints, c.PreferredFuelType, c.RegisteredAt })
            .ToListAsync());
    }

    // ==================== DYNAMIC RBAC + SETTINGS + BACKUP ====================
    [HttpGet("rbac")]
    public async Task<IActionResult> GetRbac()
    {
        var roles = await _db.Roles.OrderBy(r => r.RoleId).Select(r => new { r.RoleId, r.Code, r.Name }).ToListAsync();
        var features = await _db.Features.OrderBy(f => f.FeatureId).ToListAsync();
        var permissions = await _db.RolePermissions.Select(rp => new { rp.RoleId, rp.FeatureId, rp.CanView, rp.CanEdit }).ToListAsync();
        return Ok(new { roles, features, permissions });
    }

    [HttpPut("rbac")]
    public async Task<IActionResult> UpdateRbac([FromBody] RbacUpdateRequest req)
    {
        var existing = await _db.RolePermissions.FindAsync(req.RoleId, req.FeatureId);
        if (!req.CanView && !req.CanEdit)
        {
            if (existing != null) _db.RolePermissions.Remove(existing);
        }
        else if (existing == null)
        {
            _db.RolePermissions.Add(new RolePermission { RoleId = req.RoleId, FeatureId = req.FeatureId, CanView = req.CanView, CanEdit = req.CanEdit });
        }
        else
        {
            existing.CanView = req.CanView;
            existing.CanEdit = req.CanEdit;
        }
        await _db.SaveChangesAsync();
        return Ok(new { message = "Đã lưu ma trận phân quyền RBAC vào SQL Server!" });
    }

    [HttpGet("settings")]
    public async Task<IActionResult> GetSettings()
    {
        return Ok(await _db.SystemSettings.OrderBy(s => s.SettingKey).ToListAsync());
    }

    [HttpPut("settings")]
    public async Task<IActionResult> UpdateSetting([FromBody] SettingUpdateRequest req)
    {
        var st = await _db.SystemSettings.FindAsync(req.SettingKey);
        if (st == null) return NotFound();
        st.SettingValue = req.SettingValue.Trim();
        st.UpdatedAt = DateTime.Now;
        await _db.SaveChangesAsync();
        return Ok(st);
    }

    [HttpGet("backup/export")]
    public async Task<IActionResult> ExportBackup()
    {
        var payload = new
        {
            exportedAt = DateTime.Now,
            database = "AutoVerseDB",
            tablesCount = 24,
            settings = await _db.SystemSettings.ToListAsync(),
            showrooms = await _db.Showrooms.ToListAsync(),
            models = await _db.VehicleModels.ToListAsync(),
            inventory = await _db.VehicleInventory.ToListAsync(),
            promotions = await _db.Promotions.ToListAsync()
        };
        var bytes = Encoding.UTF8.GetBytes(JsonSerializer.Serialize(payload, new JsonSerializerOptions { WriteIndented = true }));
        return File(bytes, "application/json", $"AutoVerseDB_Backup_{DateTime.Now:yyyyMMdd_HHmm}.json");
    }

    [HttpGet("export/orders-csv")]
    public async Task<IActionResult> ExportOrdersCsv()
    {
        var list = await _db.VehicleOrders.Include(o => o.Customer).Include(o => o.Inventory).ThenInclude(i => i.Model).OrderByDescending(o => o.CreatedAt).ToListAsync();
        var sb = new StringBuilder();
        sb.AppendLine("OrderCode,Customer,Model,FuelType,VIN,SourcePlatform,PaymentType,TotalOnRoadPrice,DepositAmount,SalesCommission,Status,CreatedAt");
        foreach (var o in list)
        {
            sb.AppendLine($"{o.OrderCode},\"{o.Customer.FullName}\",\"{o.Inventory.Model.Name}\",{o.Inventory.Model.FuelType},{o.Inventory.VinNumber},{o.SourcePlatform},{o.PaymentType},{o.TotalOnRoadPrice},{o.DepositAmount},{o.SalesCommissionAmount},{o.Status},{o.CreatedAt:yyyy-MM-dd HH:mm}");
        }
        var bytes = Encoding.UTF8.GetPreamble().Concat(Encoding.UTF8.GetBytes(sb.ToString())).ToArray();
        return File(bytes, "text/csv; charset=utf-8", $"AutoVerse_Sales_Report_{DateTime.Now:yyyyMMdd}.csv");
    }
}
