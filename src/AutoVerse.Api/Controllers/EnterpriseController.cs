using System.Text;
using System.Text.Json;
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
public class EnterpriseController : ControllerBase
{
    private readonly AutoVerseDbContext _db;
    private readonly AutonomousOpsService _ops;
    private readonly AuthService _auth;
    private readonly IHubContext<AutoVerseHub> _hub;

    public EnterpriseController(AutoVerseDbContext db, AutonomousOpsService ops, AuthService auth, IHubContext<AutoVerseHub> hub)
    {
        _db = db;
        _ops = ops;
        _auth = auth;
        _hub = hub;
    }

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
        var p1CriticalCount = await _db.PriorityWorkQueue.CountAsync(w => w.Status != "Completed" && w.PriorityTier == "P1_CRITICAL");
        var openQueueCount = await _db.PriorityWorkQueue.CountAsync(w => w.Status != "Completed");
        var activeAiInsights = await _db.AiManagementInsights.CountAsync(i => i.Status == "Active");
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
                p1CriticalCount,
                openQueueCount,
                activeAiInsights,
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

    // ==================== AUTONOMOUS PRIORITY ENGINE & AI MANAGEMENT OPS ====================
    [HttpGet("auto-ops")]
    public async Task<IActionResult> GetAutonomousOps()
    {
        var workQueue = await _db.PriorityWorkQueue
            .Include(w => w.AssignedEmployee).ThenInclude(e => e != null ? e.Role : null)
            .Include(w => w.Showroom)
            .OrderBy(w => w.Status == "Completed" ? 1 : 0)
            .ThenByDescending(w => w.PriorityScore)
            .ThenBy(w => w.SlaDueAt)
            .Select(w => new
            {
                w.WorkItemId, w.WorkCode, w.SourceType, w.SourceRefCode, w.Title,
                w.PriorityScore, w.PriorityTier, w.AutoReason, w.AiNextAction,
                w.SlaDueAt, w.Status, w.CreatedAt, w.CompletedAt,
                isOverdue = w.Status != "Completed" && w.SlaDueAt < DateTime.Now,
                minutesLeft = (int)Math.Round((w.SlaDueAt - DateTime.Now).TotalMinutes),
                assignedEmployeeId = w.AssignedEmployeeId,
                assignedName = w.AssignedEmployee != null ? w.AssignedEmployee.FullName : "Chờ Auto-Assign",
                assignedRole = w.AssignedEmployee != null ? w.AssignedEmployee.Role.Name : "",
                showroomName = w.Showroom != null ? w.Showroom.Name : "Toàn hệ thống"
            })
            .ToListAsync();

        var rules = await _db.AutomationRules.OrderByDescending(r => r.PriorityBoost).ToListAsync();
        var insights = await _db.AiManagementInsights
            .OrderBy(i => i.Status == "Active" ? 0 : 1)
            .ThenByDescending(i => i.EstimatedImpactVnd)
            .ToListAsync();
        var auditLogs = await _db.SystemAuditLogs.OrderByDescending(a => a.CreatedAt).Take(25).ToListAsync();

        var openItems = workQueue.Where(x => x.Status != "Completed").ToList();
        return Ok(new
        {
            stats = new
            {
                totalOpen = openItems.Count,
                p1Critical = openItems.Count(x => x.PriorityTier == "P1_CRITICAL"),
                overdueSla = openItems.Count(x => x.isOverdue),
                completedCount = workQueue.Count(x => x.Status == "Completed"),
                avgPriorityScore = openItems.Count > 0 ? Math.Round(openItems.Average(x => x.PriorityScore), 1) : 0,
                activeRules = rules.Count(r => r.IsActive),
                totalRuleTriggers = rules.Sum(r => r.ExecutionCount),
                potentialAiImpactVnd = insights.Where(i => i.Status == "Active").Sum(i => i.EstimatedImpactVnd)
            },
            workQueue,
            rules,
            insights,
            auditLogs
        });
    }

    [HttpPost("auto-ops/run")]
    public async Task<IActionResult> RunAutoPriorityEngine()
    {
        var check = await _ops.CheckStaffPermissionAsync(User, "AUTO_PRIORITY_ENGINE", requireEdit: false);
        if (!check.Allowed) return StatusCode(403, new { message = check.DenyReason });

        var res = await _ops.RunAutonomousOptimizationAsync(
            check.Actor?.EmployeeId,
            check.Actor?.FullName ?? "System Operator",
            check.Actor?.Role.Code ?? "STAFF");

        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "AUTO_PRIORITY_OPTIMIZED", sourcePlatform = "AI_ENGINE" });
        return Ok(res);
    }

    [HttpPatch("auto-ops/queue/{id:int}")]
    public async Task<IActionResult> UpdateWorkQueueItem(int id, [FromBody] Dictionary<string, object> body)
    {
        var item = await _db.PriorityWorkQueue.FindAsync(id);
        if (item == null) return NotFound();

        if (body.TryGetValue("status", out var stObj) && stObj != null)
        {
            item.Status = stObj.ToString()!;
            if (item.Status == "Completed") item.CompletedAt = DateTime.Now;
        }
        if (body.TryGetValue("assignedEmployeeId", out var empObj) && empObj != null && int.TryParse(empObj.ToString(), out var empId))
        {
            item.AssignedEmployeeId = empId;
        }
        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "WORK_QUEUE_UPDATED", sourcePlatform = "ERP" });
        return Ok(item);
    }

    [HttpPatch("auto-ops/rules/{id:int}/toggle")]
    public async Task<IActionResult> ToggleAutomationRule(int id)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "ADMIN_SYSTEM", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var rule = await _db.AutomationRules.FindAsync(id);
        if (rule == null) return NotFound();
        rule.IsActive = !rule.IsActive;
        await _db.SaveChangesAsync();

        await _ops.LogAuditAsync(perm.Actor?.EmployeeId, null, perm.Actor?.FullName ?? "Admin", perm.Actor?.Role.Code ?? "ADMIN",
            "TOGGLE_AUTO_RULE", "AUTO_PRIORITY_ENGINE", rule.RuleCode, $"Chuyển trạng thái luật tự động [{rule.Name}] sang {(rule.IsActive ? "BẬT" : "TẮT")}.");

        return Ok(rule);
    }

    [HttpPost("ai-insights/{id:int}/execute")]
    public async Task<IActionResult> ExecuteAiDirective(int id)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "BI_DASHBOARD", requireEdit: false);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });
        if (perm.Actor != null && perm.Actor.Role.Code is not ("ADMIN" or "DIRECTOR" or "SERVICE_ENG"))
            return StatusCode(403, new { message = $"Chỉ Ban Giám đốc, Quản trị viên hoặc Trưởng bộ phận kỹ thuật mới được phê duyệt lệnh thực thi tự động AI (Vai trò hiện tại: {perm.Actor.Role.Name})." });

        var result = await _ops.ExecuteAiDirectiveAsync(id, perm.Actor?.EmployeeId, perm.Actor?.FullName ?? "Executive", perm.Actor?.Role.Code ?? "ADMIN");
        if (!result.Ok) return BadRequest(new { message = result.Message });

        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "AI_DIRECTIVE_EXECUTED", sourcePlatform = "AI_OPS" });
        return Ok(new { message = result.Message });
    }

    // ==================== STAFF & ADMIN ACCOUNT MANAGEMENT (PHÂN QUYỀN NHÂN SỰ RÕ RÀNG) ====================
    [HttpGet("employees")]
    public async Task<IActionResult> GetEmployeesManagement()
    {
        var roles = await _db.Roles
            .Include(r => r.RolePermissions)
            .OrderBy(r => r.RoleId)
            .Select(r => new
            {
                r.RoleId, r.Code, r.Name, r.IsExecutive, r.BaseMonthlySalary, r.CommissionRatePercent,
                canViewCount = r.RolePermissions.Count(rp => rp.CanView),
                canEditCount = r.RolePermissions.Count(rp => rp.CanEdit)
            }).ToListAsync();

        var departments = await _db.Departments.OrderBy(d => d.DepartmentId).ToListAsync();
        var showrooms = await _db.Showrooms.OrderBy(s => s.ShowroomId).ToListAsync();
        var openTasks = await _db.PriorityWorkQueue
            .Where(w => w.Status != "Completed")
            .GroupBy(w => w.AssignedEmployeeId)
            .Select(g => new { EmpId = g.Key, Count = g.Count() })
            .ToDictionaryAsync(x => x.EmpId ?? 0, x => x.Count);

        var employees = await _db.Employees
            .Include(e => e.Role).ThenInclude(r => r.RolePermissions).ThenInclude(rp => rp.Feature)
            .Include(e => e.Department)
            .Include(e => e.Showroom)
            .OrderBy(e => e.RoleId).ThenBy(e => e.EmployeeId)
            .Select(e => new
            {
                e.EmployeeId, e.EmployeeCode, e.FullName, e.Gender, e.Phone, e.Email, e.HireDate,
                e.RoleId, roleCode = e.Role.Code, roleName = e.Role.Name, isExecutive = e.Role.IsExecutive,
                e.DepartmentId, departmentName = e.Department.Name,
                e.ShowroomId, showroomName = e.Showroom.Name,
                e.SalesTargetMonthly, e.IsActive,
                canViewModules = e.Role.RolePermissions.Count(rp => rp.CanView),
                canEditModules = e.Role.RolePermissions.Count(rp => rp.CanEdit),
                editModuleNames = e.Role.RolePermissions.Where(rp => rp.CanEdit).Select(rp => rp.Feature.NameVi).ToList(),
                viewOnlyModuleNames = e.Role.RolePermissions.Where(rp => rp.CanView && !rp.CanEdit).Select(rp => rp.Feature.NameVi).ToList()
            })
            .ToListAsync();

        var enriched = employees.Select(e => new
        {
            e.EmployeeId, e.EmployeeCode, e.FullName, e.Gender, e.Phone, e.Email, e.HireDate,
            e.RoleId, e.roleCode, e.roleName, e.isExecutive,
            e.DepartmentId, e.departmentName, e.ShowroomId, e.showroomName,
            e.SalesTargetMonthly, e.IsActive,
            e.canViewModules, e.canEditModules, e.editModuleNames, e.viewOnlyModuleNames,
            openQueueTasks = openTasks.GetValueOrDefault(e.EmployeeId, 0)
        });

        return Ok(new { employees = enriched, roles, departments, showrooms });
    }

    [HttpPost("employees")]
    public async Task<IActionResult> CreateEmployeeAccount([FromBody] EmployeeCreateRequest req)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "STAFF_ACCOUNTS", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var email = req.Email.Trim().ToLowerInvariant();
        if (await _db.Employees.AnyAsync(e => e.Email.ToLower() == email))
            return BadRequest(new { message = "Email nhân sự này đã tồn tại trong hệ thống." });

        var nextSeq = (await _db.Employees.CountAsync()) + 1;
        var emp = new Employee
        {
            EmployeeCode = $"EMP{nextSeq:000}",
            FullName = req.FullName.Trim(),
            Gender = string.IsNullOrWhiteSpace(req.Gender) ? "Nam" : req.Gender,
            Phone = req.Phone.Trim(),
            Email = email,
            PasswordHash = _auth.HashPassword(string.IsNullOrWhiteSpace(req.Password) ? "123456" : req.Password.Trim()),
            HireDate = DateTime.Today,
            ShowroomId = req.ShowroomId,
            DepartmentId = req.DepartmentId,
            RoleId = req.RoleId,
            SalesTargetMonthly = req.SalesTargetMonthly,
            IsActive = true
        };
        _db.Employees.Add(emp);
        await _db.SaveChangesAsync();

        var role = await _db.Roles.FindAsync(req.RoleId);
        await _ops.LogAuditAsync(perm.Actor?.EmployeeId, null, perm.Actor?.FullName ?? "Admin", perm.Actor?.Role.Code ?? "ADMIN",
            "CREATE_STAFF_ACCOUNT", "STAFF_ACCOUNTS", emp.EmployeeCode, $"Cấp mới tài khoản nhân sự {emp.FullName} ({emp.Email}) với vai trò [{role?.Name}].");

        return Ok(new { emp.EmployeeId, emp.EmployeeCode, emp.FullName, emp.Email, message = $"Đã tạo tài khoản nhân sự {emp.EmployeeCode} — {emp.FullName} thành công!" });
    }

    [HttpPatch("employees/{id:int}")]
    public async Task<IActionResult> UpdateEmployeeAccount(int id, [FromBody] EmployeeUpdateRequest req)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "STAFF_ACCOUNTS", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var emp = await _db.Employees.Include(e => e.Role).FirstOrDefaultAsync(e => e.EmployeeId == id);
        if (emp == null) return NotFound();

        if (emp.EmployeeCode == "EMP001" && !req.IsActive)
            return BadRequest(new { message = "Không thể khóa tài khoản Super Admin gốc (EMP001)." });

        emp.RoleId = req.RoleId;
        emp.DepartmentId = req.DepartmentId;
        emp.ShowroomId = req.ShowroomId;
        emp.SalesTargetMonthly = req.SalesTargetMonthly;
        emp.IsActive = req.IsActive;
        if (!string.IsNullOrWhiteSpace(req.NewPassword))
            emp.PasswordHash = _auth.HashPassword(req.NewPassword.Trim());

        await _db.SaveChangesAsync();

        var newRole = await _db.Roles.FindAsync(req.RoleId);
        await _ops.LogAuditAsync(perm.Actor?.EmployeeId, null, perm.Actor?.FullName ?? "Admin", perm.Actor?.Role.Code ?? "ADMIN",
            "UPDATE_STAFF_ROLE", "STAFF_ACCOUNTS", emp.EmployeeCode,
            $"Cập nhật phân quyền tài khoản {emp.FullName} -> Vai trò [{newRole?.Name}], Trạng thái: {(emp.IsActive ? "Hoạt động" : "Tạm khóa")}.");

        return Ok(new { message = $"Đã cập nhật phân quyền & thông tin cho {emp.FullName}!" });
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
                salesTarget = e.SalesTargetMonthly,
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
            database = "Microsoft SQL Server Express (AutoVerseDB — 28 Tables 3NF)"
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
        var perm = await _ops.CheckStaffPermissionAsync(User, "PROMOTIONS", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var code = req.Code.Trim().ToUpperInvariant();
        if (await _db.Promotions.AnyAsync(p => p.Code == code))
            return BadRequest(new { message = "Mã khuyến mãi đã tồn tại." });
        req.Code = code;
        req.IsActive = true;
        _db.Promotions.Add(req);
        await _db.SaveChangesAsync();

        await _ops.LogAuditAsync(perm.Actor?.EmployeeId, null, perm.Actor?.FullName ?? "Staff", perm.Actor?.Role.Code ?? "STAFF",
            "CREATE_PROMOTION", "PROMOTIONS", req.Code, $"Phát hành chiến dịch ưu đãi mới: {req.Code} ({req.Title}).");

        return Ok(req);
    }

    [HttpPatch("promotions/{id:int}/toggle")]
    public async Task<IActionResult> TogglePromotion(int id)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "PROMOTIONS", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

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

    // ==================== DYNAMIC RBAC (SEPARATE CANVIEW & CANEDIT) + SETTINGS + BACKUP ====================
    [HttpGet("rbac")]
    public async Task<IActionResult> GetRbac()
    {
        var roles = await _db.Roles.OrderBy(r => r.RoleId).Select(r => new { r.RoleId, r.Code, r.Name, r.IsExecutive }).ToListAsync();
        var features = await _db.Features.OrderBy(f => f.FeatureId).ToListAsync();
        var permissions = await _db.RolePermissions.Select(rp => new { rp.RoleId, rp.FeatureId, rp.CanView, rp.CanEdit }).ToListAsync();
        return Ok(new { roles, features, permissions });
    }

    [HttpPut("rbac")]
    public async Task<IActionResult> UpdateRbac([FromBody] RbacUpdateRequest req)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "ADMIN_SYSTEM", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var canView = req.CanView || req.CanEdit; // Nếu có quyền Sửa thì bắt buộc phải có quyền Xem
        var existing = await _db.RolePermissions.FindAsync(req.RoleId, req.FeatureId);
        if (!canView && !req.CanEdit)
        {
            if (existing != null) _db.RolePermissions.Remove(existing);
        }
        else if (existing == null)
        {
            _db.RolePermissions.Add(new RolePermission { RoleId = req.RoleId, FeatureId = req.FeatureId, CanView = canView, CanEdit = req.CanEdit });
        }
        else
        {
            existing.CanView = canView;
            existing.CanEdit = req.CanEdit;
        }
        await _db.SaveChangesAsync();

        var role = await _db.Roles.FindAsync(req.RoleId);
        var feat = await _db.Features.FindAsync(req.FeatureId);
        await _ops.LogAuditAsync(perm.Actor?.EmployeeId, null, perm.Actor?.FullName ?? "Admin", perm.Actor?.Role.Code ?? "ADMIN",
            "UPDATE_RBAC_PERMISSION", "ADMIN_SYSTEM", $"{role?.Code}:{feat?.Code}",
            $"Cập nhật quyền [{feat?.NameVi}] cho vai trò [{role?.Name}] -> Xem={canView}, Sửa={req.CanEdit}.");

        return Ok(new { message = "Đã lưu Ma trận Phân quyền RBAC (Xem / Sửa) vào SQL Server!" });
    }

    [HttpGet("settings")]
    public async Task<IActionResult> GetSettings()
    {
        return Ok(await _db.SystemSettings.OrderBy(s => s.SettingKey).ToListAsync());
    }

    [HttpPut("settings")]
    public async Task<IActionResult> UpdateSetting([FromBody] SettingUpdateRequest req)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "ADMIN_SYSTEM", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var st = await _db.SystemSettings.FindAsync(req.SettingKey);
        if (st == null) return NotFound();
        st.SettingValue = req.SettingValue.Trim();
        st.UpdatedAt = DateTime.Now;
        await _db.SaveChangesAsync();

        await _ops.LogAuditAsync(perm.Actor?.EmployeeId, null, perm.Actor?.FullName ?? "Admin", perm.Actor?.Role.Code ?? "ADMIN",
            "UPDATE_SYSTEM_SETTING", "ADMIN_SYSTEM", req.SettingKey, $"Thay đổi cấu hình hệ thống {req.SettingKey} = '{st.SettingValue}'.");

        return Ok(st);
    }

    [HttpGet("backup/export")]
    public async Task<IActionResult> ExportBackup()
    {
        var payload = new
        {
            exportedAt = DateTime.Now,
            database = "AutoVerseDB",
            tablesCount = 28,
            settings = await _db.SystemSettings.ToListAsync(),
            showrooms = await _db.Showrooms.ToListAsync(),
            models = await _db.VehicleModels.ToListAsync(),
            inventory = await _db.VehicleInventory.ToListAsync(),
            promotions = await _db.Promotions.ToListAsync(),
            automationRules = await _db.AutomationRules.ToListAsync(),
            priorityWorkQueue = await _db.PriorityWorkQueue.ToListAsync()
        };
        var bytes = Encoding.UTF8.GetBytes(JsonSerializer.Serialize(payload, new JsonSerializerOptions { WriteIndented = true }));
        return File(bytes, "application/json", $"AutoVerseDB_28Tables_Backup_{DateTime.Now:yyyyMMdd_HHmm}.json");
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
