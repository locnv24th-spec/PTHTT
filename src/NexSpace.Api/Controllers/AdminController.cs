using System.Text.Json;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using NexSpace.Api.Data;
using NexSpace.Api.DTOs;
using NexSpace.Api.Models;

namespace NexSpace.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class AdminController : ControllerBase
{
    private readonly NexSpaceDbContext _db;

    public AdminController(NexSpaceDbContext db) => _db = db;

    [HttpGet("rbac-matrix")]
    public async Task<IActionResult> GetRbacMatrix()
    {
        var roles = await _db.Roles.OrderBy(r => r.RoleId).Select(r => new { r.RoleId, r.Code, r.Name, r.IsManager }).ToListAsync();
        var features = await _db.Features.OrderBy(f => f.FeatureId).ToListAsync();
        var permissions = await _db.RolePermissions.Select(rp => new { rp.RoleId, rp.FeatureId, rp.CanView, rp.CanEdit }).ToListAsync();
        return Ok(new { roles, features, permissions });
    }

    [HttpPut("rbac-matrix")]
    public async Task<IActionResult> UpdatePermission([FromBody] RolePermissionUpdateRequest req)
    {
        var existing = await _db.RolePermissions.FindAsync(req.RoleId, req.FeatureId);
        if (!req.CanView && !req.CanEdit)
        {
            if (existing != null) _db.RolePermissions.Remove(existing);
        }
        else if (existing == null)
        {
            _db.RolePermissions.Add(new RolePermission
            {
                RoleId = req.RoleId,
                FeatureId = req.FeatureId,
                CanView = req.CanView,
                CanEdit = req.CanEdit
            });
        }
        else
        {
            existing.CanView = req.CanView;
            existing.CanEdit = req.CanEdit;
        }
        await _db.SaveChangesAsync();
        return Ok(new { message = "Đã cập nhật ma trận phân quyền thành công!" });
    }

    [HttpGet("parameters")]
    public async Task<IActionResult> GetParameters()
    {
        return Ok(await _db.SystemParameters.OrderBy(p => p.ParamKey).ToListAsync());
    }

    [HttpPut("parameters")]
    public async Task<IActionResult> UpdateParameter([FromBody] ParameterUpdateRequest req)
    {
        var param = await _db.SystemParameters.FindAsync(req.ParamKey);
        if (param == null) return NotFound();
        param.ParamValue = req.ParamValue.Trim();
        param.UpdatedAt = DateTime.Now;
        await _db.SaveChangesAsync();
        return Ok(param);
    }

    // Sao lưu toàn bộ dữ liệu nghiệp vụ ra file JSON Snapshot (hoạt động độc lập quyền ổ đĩa SQL Server)
    [HttpGet("backup/export")]
    public async Task<IActionResult> ExportBackup()
    {
        var snapshot = new
        {
            exportedAt = DateTime.Now,
            database = "NexSpaceDB",
            counts = new
            {
                branches = await _db.Branches.CountAsync(),
                staff = await _db.Staff.CountAsync(),
                members = await _db.Members.CountAsync(),
                spaces = await _db.Spaces.CountAsync(),
                bookings = await _db.Bookings.CountAsync(),
                pantryOrders = await _db.PantryOrders.CountAsync(),
                maintenanceTickets = await _db.MaintenanceTickets.CountAsync()
            },
            parameters = await _db.SystemParameters.ToListAsync(),
            branches = await _db.Branches.ToListAsync(),
            spaceTypes = await _db.SpaceTypes.ToListAsync(),
            spaces = await _db.Spaces.ToListAsync(),
            pricingRules = await _db.PricingRules.ToListAsync(),
            membershipTiers = await _db.MembershipTiers.ToListAsync(),
            promotions = await _db.Promotions.ToListAsync(),
            equipment = await _db.Equipment.ToListAsync(),
            pantryItems = await _db.PantryItems.ToListAsync()
        };

        var json = JsonSerializer.Serialize(snapshot, new JsonSerializerOptions { WriteIndented = true });
        var bytes = System.Text.Encoding.UTF8.GetBytes(json);
        return File(bytes, "application/json", $"NexSpaceDB_Backup_{DateTime.Now:yyyyMMdd_HHmmss}.json");
    }

    // Khôi phục bảng Tham số hệ thống từ bản sao lưu JSON
    [HttpPost("backup/restore-params")]
    public async Task<IActionResult> RestoreParameters([FromBody] JsonElement payload)
    {
        if (!payload.TryGetProperty("parameters", out var paramsEl) || paramsEl.ValueKind != JsonValueKind.Array)
            return BadRequest(new { message = "Tệp sao lưu không hợp lệ (thiếu trường parameters)." });

        int updated = 0;
        foreach (var item in paramsEl.EnumerateArray())
        {
            if (item.TryGetProperty("ParamKey", out var keyEl) && item.TryGetProperty("ParamValue", out var valEl))
            {
                var key = keyEl.GetString();
                var val = valEl.GetString();
                if (!string.IsNullOrWhiteSpace(key) && val != null)
                {
                    var p = await _db.SystemParameters.FindAsync(key);
                    if (p != null)
                    {
                        p.ParamValue = val;
                        p.UpdatedAt = DateTime.Now;
                        updated++;
                    }
                }
            }
        }
        await _db.SaveChangesAsync();
        return Ok(new { message = $"Đã phục hồi thành công {updated} tham số hệ thống từ tệp sao lưu!" });
    }
}
