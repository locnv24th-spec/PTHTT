using System.Security.Claims;
using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Data;
using AutoVerse.Api.Models;

namespace AutoVerse.Api.Services;

public class AutonomousOpsService
{
    private readonly AutoVerseDbContext _db;

    public AutonomousOpsService(AutoVerseDbContext db) => _db = db;

    // ==================== 1. LIVE SQL-BACKED RBAC & AUDIT GOVERNANCE ====================
    public async Task<(bool Allowed, Employee? Actor, string DenyReason)> CheckStaffPermissionAsync(
        ClaimsPrincipal user, string featureCode, bool requireEdit = false)
    {
        var accType = user.FindFirstValue("account_type");
        var idStr = user.FindFirstValue(ClaimTypes.NameIdentifier);
        if (accType != "employee" || !int.TryParse(idStr, out var empId))
            return (false, null, "Chức năng này chỉ dành cho tài khoản Nhân sự & Quản trị viên được phân quyền.");

        var emp = await _db.Employees
            .Include(e => e.Role).ThenInclude(r => r.RolePermissions).ThenInclude(rp => rp.Feature)
            .FirstOrDefaultAsync(e => e.EmployeeId == empId && e.IsActive);

        if (emp == null)
            return (false, null, "Tài khoản nhân sự không tồn tại hoặc đã bị khóa.");

        if (emp.Role.Code == "ADMIN")
            return (true, emp, string.Empty);

        var perm = emp.Role.RolePermissions.FirstOrDefault(rp => rp.Feature.Code == featureCode);
        if (perm == null || !perm.CanView)
            return (false, emp, $"Vai trò [{emp.Role.Name}] không có quyền truy cập phân hệ [{featureCode}].");

        if (requireEdit && !perm.CanEdit)
            return (false, emp, $"Vai trò [{emp.Role.Name}] chỉ được cấp Quyền Xem (Read-Only), không có quyền chỉnh sửa [{featureCode}].");

        return (true, emp, string.Empty);
    }

    public async Task LogAuditAsync(int? employeeId, int? customerId, string actorName, string actorRole,
        string actionCode, string moduleCode, string? targetRef, string summary, string channel = "WebERP")
    {
        _db.SystemAuditLogs.Add(new SystemAuditLog
        {
            EmployeeId = employeeId,
            CustomerId = customerId,
            ActorName = actorName,
            ActorRole = actorRole,
            ActionCode = actionCode,
            ModuleCode = moduleCode,
            TargetRef = targetRef,
            Summary = summary,
            Channel = channel,
            CreatedAt = DateTime.Now
        });
        await _db.SaveChangesAsync();
    }

    // ==================== 2. DETERMINISTIC MULTI-FACTOR AUTO-PRIORITY ENGINE ====================
    public (int Score, string Tier, string Reason, int SlaMins) ComputePriorityProfile(
        string? vipTier, decimal dealValueVnd, string stageOrType, string sourceChannel,
        bool hasDepositOrApprovedTradeIn, double waitingMinutes = 0)
    {
        int score = 35;
        var reasons = new List<string>();

        if (vipTier == "Platinum") { score += 26; reasons.Add("Platinum VIP (+26)"); }
        else if (vipTier == "Gold") { score += 16; reasons.Add("Gold VIP (+16)"); }
        else { score += 8; reasons.Add("Thành viên (+8)"); }

        if (dealValueVnd >= 2_800_000_000m) { score += 22; reasons.Add($"Giá trị Flagship {dealValueVnd / 1e9m:0.00} Tỷ (+22)"); }
        else if (dealValueVnd >= 1_500_000_000m) { score += 15; reasons.Add($"Phân khúc Cao cấp {dealValueVnd / 1e9m:0.00} Tỷ (+15)"); }
        else if (dealValueVnd > 0) { score += 9; reasons.Add("Ngân sách xác thực (+9)"); }

        if (hasDepositOrApprovedTradeIn) { score += 18; reasons.Add("Đã đặt cọc / Có Trade-In (+18)"); }
        else if (stageOrType is "Negotiating" or "TestDrive" or "TestDriveScheduled") { score += 12; reasons.Add("Ý định mua cao (+12)"); }

        if (sourceChannel is "AiCopilot" or "MobileApp") { score += 6; reasons.Add($"Tương tác số {sourceChannel} (+6)"); }

        if (waitingMinutes >= 45) { score += 12; reasons.Add("Tự động leo thang SLA (+12)"); }
        else if (waitingMinutes >= 20) { score += 6; reasons.Add("Ưu tiên thời gian chờ (+6)"); }

        score = Math.Clamp(score, 25, 99);

        string tier;
        int slaMins;
        if (score >= 85) { tier = "P1_CRITICAL"; slaMins = 15; }
        else if (score >= 70) { tier = "P2_HIGH"; slaMins = 45; }
        else if (score >= 52) { tier = "P3_STANDARD"; slaMins = 120; }
        else { tier = "P4_NURTURE"; slaMins = 360; }

        return (score, tier, string.Join(" • ", reasons), slaMins);
    }

    // ==================== 3. WORKLOAD-BALANCED AUTO-DISPATCH ====================
    public async Task<Employee?> SelectOptimalAssigneeAsync(string targetRoleCode, int? showroomId, decimal dealValueVnd)
    {
        var openCounts = await _db.PriorityWorkQueue
            .Where(w => w.Status == "Pending" || w.Status == "InProgress" || w.Status == "Escalated")
            .GroupBy(w => w.AssignedEmployeeId)
            .Select(g => new { EmpId = g.Key, Count = g.Count() })
            .ToDictionaryAsync(x => x.EmpId ?? 0, x => x.Count);

        var candidates = await _db.Employees
            .Include(e => e.Role)
            .Where(e => e.IsActive)
            .ToListAsync();

        IEnumerable<Employee> pool;
        if (dealValueVnd >= 3_000_000_000m && targetRoleCode == "SALES")
        {
            pool = candidates.Where(e => e.Role.Code is "DIRECTOR" or "SALES");
        }
        else
        {
            pool = candidates.Where(e => e.Role.Code == targetRoleCode);
            if (!pool.Any()) pool = candidates.Where(e => e.Role.Code is "SALES" or "DIRECTOR");
        }

        // Ưu tiên nhân sự cùng chi nhánh Showroom và có tải hàng đợi thấp nhất
        return pool
            .OrderBy(e => showroomId.HasValue && e.ShowroomId == showroomId.Value ? 0 : 1)
            .ThenBy(e => openCounts.GetValueOrDefault(e.EmployeeId, 0))
            .ThenByDescending(e => e.Role.IsExecutive)
            .FirstOrDefault();
    }

    public async Task<PriorityWorkItem> EnqueueOrUpdateWorkItemAsync(
        string sourceType, string sourceRefCode, string title, int score, string tier,
        string autoReason, string aiNextAction, int? showroomId, int? assignedEmployeeId,
        int slaMins, string? ruleCode = null)
    {
        var existing = await _db.PriorityWorkQueue.FirstOrDefaultAsync(w => w.SourceType == sourceType && w.SourceRefCode == sourceRefCode);
        if (existing != null)
        {
            existing.PriorityScore = Math.Max(existing.PriorityScore, score);
            existing.PriorityTier = tier;
            existing.AutoReason = autoReason;
            existing.AiNextAction = aiNextAction;
            if (assignedEmployeeId.HasValue) existing.AssignedEmployeeId = assignedEmployeeId;
        }
        else
        {
            var seq = (await _db.PriorityWorkQueue.CountAsync()) + 1;
            existing = new PriorityWorkItem
            {
                WorkCode = $"WQ-{DateTime.Now:yyyy}-{seq:000}",
                SourceType = sourceType,
                SourceRefCode = sourceRefCode,
                Title = title,
                PriorityScore = score,
                PriorityTier = tier,
                AutoReason = autoReason,
                AiNextAction = aiNextAction,
                ShowroomId = showroomId,
                AssignedEmployeeId = assignedEmployeeId,
                SlaDueAt = DateTime.Now.AddMinutes(slaMins),
                Status = "Pending",
                CreatedAt = DateTime.Now
            };
            _db.PriorityWorkQueue.Add(existing);
        }

        if (!string.IsNullOrWhiteSpace(ruleCode))
        {
            var rule = await _db.AutomationRules.FirstOrDefaultAsync(r => r.RuleCode == ruleCode && r.IsActive);
            if (rule != null)
            {
                rule.ExecutionCount += 1;
                rule.LastExecutedAt = DateTime.Now;
            }
        }

        await _db.SaveChangesAsync();
        return existing;
    }

    // ==================== 4. FULL AUTONOMOUS SCAN, SLA ESCALATION & WORKLOAD REBALANCE ====================
    public async Task<object> RunAutonomousOptimizationAsync(int? actorEmpId, string actorName, string actorRole)
    {
        int rescoredLeads = 0, escalatedItems = 0, autoDispatched = 0;

        var activeRules = await _db.AutomationRules.Where(r => r.IsActive).ToListAsync();
        var leads = await _db.SalesLeads
            .Include(l => l.Customer)
            .Include(l => l.InterestedModel)
            .Where(l => l.Stage != "Won" && l.Stage != "Lost")
            .ToListAsync();

        var approvedTradeCustomerIds = await _db.TradeInRequests
            .Where(t => t.Status == "Approved" || t.Status == "Pending")
            .Select(t => t.CustomerId)
            .Distinct()
            .ToListAsync();

        foreach (var lead in leads)
        {
            var dealVal = lead.BudgetMax ?? lead.InterestedModel?.BasePrice ?? 1_500_000_000m;
            var waitMins = (DateTime.Now - lead.UpdatedAt).TotalMinutes;
            var hasTrade = lead.CustomerId.HasValue && approvedTradeCustomerIds.Contains(lead.CustomerId.Value);
            var profile = ComputePriorityProfile(lead.Customer?.VipTier, dealVal, lead.Stage, lead.SourceChannel, hasTrade, waitMins);

            lead.PriorityScore = profile.Score;
            lead.PriorityTier = profile.Tier;
            lead.AutoPriorityReason = profile.Reason;
            lead.SlaDueAt ??= DateTime.Now.AddMinutes(profile.SlaMins);

            if (!lead.AssignedSalesId.HasValue)
            {
                var best = await SelectOptimalAssigneeAsync("SALES", 1, dealVal);
                if (best != null) { lead.AssignedSalesId = best.EmployeeId; autoDispatched++; }
            }
            rescoredLeads++;
        }

        // Tự động leo thang SLA (Escalation) cho các mục quá hạn hoặc chưa có người nhận
        var openItems = await _db.PriorityWorkQueue
            .Where(w => w.Status == "Pending" || w.Status == "InProgress" || w.Status == "Escalated")
            .ToListAsync();

        foreach (var item in openItems)
        {
            if (item.SlaDueAt < DateTime.Now && item.Status != "Completed")
            {
                item.PriorityScore = Math.Min(99, item.PriorityScore + 8);
                item.PriorityTier = "P1_CRITICAL";
                if (item.Status == "Pending") item.Status = "Escalated";
                item.SlaDueAt = DateTime.Now.AddMinutes(15);
                escalatedItems++;
            }
            if (!item.AssignedEmployeeId.HasValue)
            {
                var roleTarget = item.SourceType is "Service" or "Inventory" ? "SERVICE_ENG" : "SALES";
                var best = await SelectOptimalAssigneeAsync(roleTarget, item.ShowroomId, 2_000_000_000m);
                if (best != null) { item.AssignedEmployeeId = best.EmployeeId; autoDispatched++; }
            }
        }

        // Tự động quét kho phụ tùng dưới ngưỡng an toàn để tạo Work Item nếu chưa có
        var lowParts = await _db.PartsInventory.Where(p => p.StockQuantity <= p.LowStockThreshold).ToListAsync();
        if (lowParts.Count > 0)
        {
            var eng = await SelectOptimalAssigneeAsync("SERVICE_ENG", 3, 0);
            await EnqueueOrUpdateWorkItemAsync(
                "Inventory", lowParts.First().PartCode,
                $"Bổ sung khẩn cấp {lowParts.Count} mã phụ tùng dưới ngưỡng ({string.Join(", ", lowParts.Select(p => p.PartCode))})",
                89, "P1_CRITICAL",
                $"Hệ thống Auto-Stock phát hiện {lowParts.Count} vật tư <= ngưỡng an toàn",
                "AI Đề xuất: Bấm [Thực thi AI] để tự động lập phiếu nhập +15 đơn vị cho toàn bộ vật tư thiếu.",
                3, eng?.EmployeeId, 30, "RULE-AUTO-RESTOCK");
        }

        foreach (var r in activeRules)
        {
            r.ExecutionCount += 1;
            r.LastExecutedAt = DateTime.Now;
        }

        await _db.SaveChangesAsync();
        await LogAuditAsync(actorEmpId, null, actorName, actorRole, "AUTO_PRIORITY_OPTIMIZE", "AUTO_PRIORITY_ENGINE",
            $"{rescoredLeads}_LEADS", $"Chạy Auto-Ưu tiên & Phân bổ thông minh: chấm điểm lại {rescoredLeads} Leads, leo thang SLA {escalatedItems} mục, tự động gán {autoDispatched} tác vụ.");

        return new
        {
            rescoredLeads,
            escalatedItems,
            autoDispatched,
            lowStockAlerts = lowParts.Count,
            message = $"Đã chạy Auto-Ưu tiên thành công: tái chấm điểm {rescoredLeads} hồ sơ CRM, leo thang SLA {escalatedItems} nhiệm vụ, phân bổ tối ưu {autoDispatched} nhân sự!"
        };
    }

    // ==================== 5. 1-CLICK EXECUTION OF AI MANAGEMENT DIRECTIVES ====================
    public async Task<(bool Ok, string Message)> ExecuteAiDirectiveAsync(int insightId, int? actorEmpId, string actorName, string actorRole)
    {
        var insight = await _db.AiManagementInsights.FindAsync(insightId);
        if (insight == null) return (false, "Không tìm thấy đề xuất AI.");
        if (insight.Status == "Executed") return (true, "Đề xuất này đã được AI thực thi trước đó.");

        string outcome;
        switch (insight.ActionType)
        {
            case "AUTO_RESTOCK_PARTS":
                var lowParts = await _db.PartsInventory.Where(p => p.StockQuantity <= p.LowStockThreshold).ToListAsync();
                foreach (var p in lowParts) p.StockQuantity += 15;
                var invTasks = await _db.PriorityWorkQueue.Where(w => w.SourceType == "Inventory" && w.Status != "Completed").ToListAsync();
                foreach (var t in invTasks) { t.Status = "Completed"; t.CompletedAt = DateTime.Now; }
                outcome = $"AI đã tự động nhập bổ sung +15 đơn vị cho {lowParts.Count} mã phụ tùng thiếu hụt và đóng cảnh báo kho!";
                break;

            case "AUTO_DISPATCH_VIP":
                var director = await SelectOptimalAssigneeAsync("DIRECTOR", 1, 3_500_000_000m);
                var vipLeads = await _db.SalesLeads.Where(l => l.PriorityScore >= 85 && l.Stage != "Won").ToListAsync();
                foreach (var l in vipLeads)
                {
                    l.PriorityTier = "P1_CRITICAL";
                    l.SlaDueAt = DateTime.Now.AddMinutes(15);
                    if (director != null && (l.BudgetMax ?? 0) >= 3_000_000_000m) l.AssignedSalesId = director.EmployeeId;
                }
                outcome = $"AI đã đẩy {vipLeads.Count} hồ sơ VIP lên đỉnh hàng đợi P1_CRITICAL (SLA 15 phút) và phân công lãnh đạo Showroom giám sát!";
                break;

            case "PROMOTE_AGING_VIN":
                var models = await _db.VehicleModels.Where(m => m.BasePrice >= 2_400_000_000m).ToListAsync();
                foreach (var m in models) m.IsFeatured = true;
                if (!await _db.Promotions.AnyAsync(p => p.Code == "EXECUTIVEVIP80"))
                {
                    _db.Promotions.Add(new Promotion
                    {
                        Code = "EXECUTIVEVIP80",
                        Title = "Đặc quyền AI Executive Allocation (-80 Triệu)",
                        Description = "Ưu đãi giải phóng nhanh dòng xe Flagship sẵn VIN biên lợi nhuận cao do AI Quản trị đề xuất",
                        ApplicableFuelType = "All",
                        DiscountAmount = 80_000_000m,
                        DiscountPercent = 0,
                        StartDate = DateTime.Now,
                        EndDate = DateTime.Now.AddDays(45),
                        IsActive = true
                    });
                }
                outcome = $"AI đã kích hoạt gắn nhãn ưu tiên cho {models.Count} dòng xe Flagship và phát hành mã đặc quyền EXECUTIVEVIP80 (-80 triệu)!";
                break;

            default: // REBALANCE_WORKLOAD
                var salesStaff = await _db.Employees.Include(e => e.Role)
                    .Where(e => e.IsActive && (e.Role.Code == "SALES" || e.Role.Code == "DIRECTOR"))
                    .ToListAsync();
                var openQueue = await _db.PriorityWorkQueue
                    .Where(w => w.Status != "Completed" && (w.SourceType == "Lead" || w.SourceType == "Order" || w.SourceType == "TestDrive" || w.SourceType == "TradeIn"))
                    .OrderByDescending(w => w.PriorityScore)
                    .ToListAsync();
                if (salesStaff.Count > 0)
                {
                    for (int i = 0; i < openQueue.Count; i++)
                        openQueue[i].AssignedEmployeeId = salesStaff[i % salesStaff.Count].EmployeeId;
                }
                outcome = $"AI đã cân bằng tải tự động {openQueue.Count} nhiệm vụ kinh doanh đều cho {salesStaff.Count} nhân sự chủ chốt!";
                break;
        }

        insight.Status = "Executed";
        insight.ExecutedAt = DateTime.Now;
        await _db.SaveChangesAsync();

        await LogAuditAsync(actorEmpId, null, actorName, actorRole, $"AI_EXECUTE_{insight.ActionType}", "AI_ANALYTICS",
            insight.InsightCode, outcome);

        return (true, outcome);
    }
}
