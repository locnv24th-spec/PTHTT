using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using NexSpace.Api.Data;
using NexSpace.Api.DTOs;
using NexSpace.Api.Models;
using NexSpace.Api.Services;

namespace NexSpace.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class HrController : ControllerBase
{
    private readonly NexSpaceDbContext _db;
    private readonly AuthService _auth;

    public HrController(NexSpaceDbContext db, AuthService auth)
    {
        _db = db;
        _auth = auth;
    }

    [HttpGet("meta")]
    public async Task<IActionResult> GetMeta()
    {
        var departments = await _db.Departments.ToListAsync();
        var roles = await _db.Roles.ToListAsync();
        var branches = await _db.Branches.ToListAsync();
        return Ok(new { departments, roles, branches });
    }

    [HttpGet("staff")]
    public async Task<IActionResult> GetStaff()
    {
        var list = await _db.Staff
            .Include(s => s.Department)
            .Include(s => s.Role)
            .Include(s => s.Branch)
            .OrderBy(s => s.StaffCode)
            .Select(s => new
            {
                s.StaffId, s.StaffCode, s.FullName, s.Gender, s.Phone, s.Email, s.IdentityNumber,
                s.HireDate, s.IsActive,
                department = new { s.Department.DepartmentId, s.Department.Name },
                role = new { s.Role.RoleId, s.Role.Code, s.Role.Name, s.Role.BaseHourlyRate },
                branch = new { s.Branch.BranchId, s.Branch.Name }
            })
            .ToListAsync();
        return Ok(list);
    }

    [HttpPost("staff")]
    public async Task<IActionResult> CreateStaff([FromBody] StaffCreateRequest req)
    {
        var email = req.Email.Trim().ToLowerInvariant();
        if (await _db.Staff.AnyAsync(s => s.Email.ToLower() == email))
            return BadRequest(new { message = "Email nhân viên đã tồn tại." });

        var nextNum = (await _db.Staff.CountAsync()) + 1;
        var staff = new Staff
        {
            StaffCode = $"NV{nextNum:0000}",
            FullName = req.FullName.Trim(),
            Gender = string.IsNullOrWhiteSpace(req.Gender) ? "Nam" : req.Gender,
            Phone = req.Phone.Trim(),
            Email = email,
            IdentityNumber = req.IdentityNumber.Trim(),
            PasswordHash = _auth.HashPassword(string.IsNullOrWhiteSpace(req.Password) ? "123456" : req.Password),
            HireDate = DateTime.Today,
            BranchId = req.BranchId,
            DepartmentId = req.DepartmentId,
            RoleId = req.RoleId,
            IsActive = true
        };
        _db.Staff.Add(staff);
        await _db.SaveChangesAsync();
        return Ok(staff);
    }

    [HttpGet("attendance")]
    public async Task<IActionResult> GetAttendance()
    {
        var list = await _db.Attendances
            .Include(a => a.Staff).ThenInclude(s => s.Role)
            .OrderByDescending(a => a.WorkDate).ThenByDescending(a => a.CheckInTime)
            .Take(50)
            .Select(a => new
            {
                a.AttendanceId,
                a.StaffId,
                staffCode = a.Staff.StaffCode,
                staffName = a.Staff.FullName,
                roleName = a.Staff.Role.Name,
                a.WorkDate,
                a.CheckInTime,
                a.CheckOutTime,
                a.WorkedHours,
                a.LateMinutes,
                a.Status,
                a.HourlyRateSnapshot,
                a.CalculatedPay,
                a.Note
            })
            .ToListAsync();
        return Ok(list);
    }

    [HttpPost("attendance")]
    public async Task<IActionResult> RecordAttendance([FromBody] AttendanceActionRequest req)
    {
        var staff = await _db.Staff.Include(s => s.Role).FirstOrDefaultAsync(s => s.StaffId == req.StaffId);
        if (staff == null) return NotFound(new { message = "Không tìm thấy nhân viên." });

        var today = DateTime.Today;
        var now = DateTime.Now;
        var existing = await _db.Attendances.FirstOrDefaultAsync(a => a.StaffId == req.StaffId && a.WorkDate == today);

        if (req.Action.Equals("checkin", StringComparison.OrdinalIgnoreCase))
        {
            if (existing != null)
                return BadRequest(new { message = $"{staff.FullName} đã chấm công vào ca hôm nay." });

            var shiftStart = today.AddHours(8); // Ca chuẩn 08:00
            var lateMins = Math.Max(0, (int)Math.Floor((now - shiftStart).TotalMinutes));
            var status = lateMins > 15 ? "Late" : "OnTime";

            var att = new Attendance
            {
                StaffId = staff.StaffId,
                WorkDate = today,
                CheckInTime = now,
                LateMinutes = lateMins,
                Status = status,
                HourlyRateSnapshot = staff.Role.BaseHourlyRate,
                CalculatedPay = 0,
                Note = string.IsNullOrWhiteSpace(req.Note) ? (lateMins > 15 ? $"Trễ {lateMins} phút" : "Đúng giờ") : req.Note
            };
            _db.Attendances.Add(att);
            await _db.SaveChangesAsync();
            return Ok(new { message = $"Chấm công vào ca thành công cho {staff.FullName}!", att });
        }
        else
        {
            if (existing == null)
                return BadRequest(new { message = $"{staff.FullName} chưa chấm công vào ca hôm nay." });
            if (existing.CheckOutTime.HasValue)
                return BadRequest(new { message = $"{staff.FullName} đã chấm công ra ca rồi." });

            existing.CheckOutTime = now;
            var rawHours = (decimal)(now - existing.CheckInTime!.Value).TotalMinutes / 60m;
            // Tối thiểu ghi nhận 1 giờ khi demo check-in / check-out liên tiếp
            existing.WorkedHours = Math.Round(Math.Max(1.0m, rawHours), 2);
            existing.CalculatedPay = Math.Round(existing.WorkedHours * existing.HourlyRateSnapshot, 0);
            if (!string.IsNullOrWhiteSpace(req.Note)) existing.Note = req.Note;

            await _db.SaveChangesAsync();
            return Ok(new
            {
                message = $"Chấm công ra ca cho {staff.FullName}: {existing.WorkedHours} giờ — Lương ca: {existing.CalculatedPay:N0} VNĐ",
                existing
            });
        }
    }

    [HttpGet("payroll")]
    public async Task<IActionResult> GetPayrollSummary()
    {
        var staffList = await _db.Staff.Include(s => s.Department).Include(s => s.Role).ToListAsync();
        var attendances = await _db.Attendances.ToListAsync();

        var payroll = staffList.Select(s =>
        {
            var records = attendances.Where(a => a.StaffId == s.StaffId).ToList();
            return new
            {
                s.StaffId,
                s.StaffCode,
                s.FullName,
                department = s.Department.Name,
                role = s.Role.Name,
                hourlyRate = s.Role.BaseHourlyRate,
                shiftsWorked = records.Count,
                lateCount = records.Count(r => r.Status == "Late"),
                totalHours = records.Sum(r => r.WorkedHours),
                totalPay = records.Sum(r => r.CalculatedPay)
            };
        }).OrderByDescending(x => x.totalPay).ToList();

        return Ok(payroll);
    }
}
