using System.Security.Claims;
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
public class AuthController : ControllerBase
{
    private readonly NexSpaceDbContext _db;
    private readonly AuthService _auth;

    public AuthController(NexSpaceDbContext db, AuthService auth)
    {
        _db = db;
        _auth = auth;
    }

    [HttpPost("login")]
    public async Task<ActionResult<AuthResponse>> Login([FromBody] LoginRequest req)
    {
        var email = req.Email.Trim().ToLowerInvariant();

        if (req.AccountType.Equals("member", StringComparison.OrdinalIgnoreCase))
        {
            var member = await _db.Members.Include(m => m.Tier)
                .FirstOrDefaultAsync(m => m.Email.ToLower() == email && m.IsActive);

            if (member == null || !_auth.VerifyPassword(req.Password, member.PasswordHash))
                return Unauthorized(new { message = "Email hoặc mật khẩu khách hàng không đúng." });

            var token = _auth.GenerateJwtToken("member", member.MemberId, member.MemberCode, member.Email, "MEMBER", Array.Empty<string>());
            return Ok(new AuthResponse(
                token, "member", member.MemberId, member.MemberCode, member.FullName, member.Email,
                "Member", member.Tier.Name, member.Points, member.CreditHoursBalance, new List<PermissionDto>()
            ));
        }
        else
        {
            var staff = await _db.Staff
                .Include(s => s.Role)
                .ThenInclude(r => r.RolePermissions)
                .ThenInclude(rp => rp.Feature)
                .FirstOrDefaultAsync(s => s.Email.ToLower() == email && s.IsActive);

            if (staff == null || !_auth.VerifyPassword(req.Password, staff.PasswordHash))
                return Unauthorized(new { message = "Email hoặc mật khẩu nhân viên không đúng." });

            var perms = staff.Role.RolePermissions
                .Where(rp => rp.CanView)
                .Select(rp => new PermissionDto(rp.Feature.Code, rp.Feature.NameVi, rp.Feature.NameEn, rp.Feature.ModuleGroup, rp.CanView, rp.CanEdit))
                .ToList();

            var token = _auth.GenerateJwtToken("staff", staff.StaffId, staff.StaffCode, staff.Email, staff.Role.Code, perms.Select(p => p.FeatureCode));
            return Ok(new AuthResponse(
                token, "staff", staff.StaffId, staff.StaffCode, staff.FullName, staff.Email,
                staff.Role.Name, null, 0, 0, perms
            ));
        }
    }

    [HttpPost("register")]
    public async Task<ActionResult<AuthResponse>> RegisterMember([FromBody] RegisterMemberRequest req)
    {
        var email = req.Email.Trim().ToLowerInvariant();
        if (await _db.Members.AnyAsync(m => m.Email.ToLower() == email))
            return BadRequest(new { message = "Email này đã được đăng ký thành viên." });

        var starterTier = await _db.MembershipTiers.OrderBy(t => t.MinPoints).FirstAsync();
        var nextNum = (await _db.Members.CountAsync()) + 1;
        var member = new Member
        {
            MemberCode = $"KH{nextNum:0000}",
            FullName = req.FullName.Trim(),
            Email = email,
            Phone = req.Phone.Trim(),
            CompanyName = req.CompanyName?.Trim(),
            Gender = string.IsNullOrWhiteSpace(req.Gender) ? "Nam" : req.Gender,
            IdentityNumber = req.IdentityNumber?.Trim(),
            PasswordHash = _auth.HashPassword(req.Password),
            Points = 0,
            CreditHoursBalance = starterTier.MonthlyFreeCredits,
            TierId = starterTier.TierId,
            RegisteredAt = DateTime.Now,
            IsActive = true
        };

        _db.Members.Add(member);
        await _db.SaveChangesAsync();

        var token = _auth.GenerateJwtToken("member", member.MemberId, member.MemberCode, member.Email, "MEMBER", Array.Empty<string>());
        return Ok(new AuthResponse(
            token, "member", member.MemberId, member.MemberCode, member.FullName, member.Email,
            "Member", starterTier.Name, member.Points, member.CreditHoursBalance, new List<PermissionDto>()
        ));
    }

    [Authorize]
    [HttpGet("me")]
    public async Task<ActionResult<object>> Me()
    {
        var accountType = User.FindFirstValue("account_type");
        var userId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);

        if (accountType == "member")
        {
            var m = await _db.Members.Include(x => x.Tier).FirstOrDefaultAsync(x => x.MemberId == userId);
            if (m == null) return NotFound();
            return Ok(new
            {
                accountType = "member",
                userId = m.MemberId,
                code = m.MemberCode,
                fullName = m.FullName,
                email = m.Email,
                phone = m.Phone,
                companyName = m.CompanyName,
                roleName = "Member",
                tierName = m.Tier.Name,
                tierColor = m.Tier.BadgeColor,
                tierDiscount = m.Tier.DiscountPercent,
                points = m.Points,
                creditHoursBalance = m.CreditHoursBalance,
                permissions = Array.Empty<PermissionDto>()
            });
        }
        else
        {
            var s = await _db.Staff
                .Include(x => x.Role).ThenInclude(r => r.RolePermissions).ThenInclude(rp => rp.Feature)
                .Include(x => x.Department)
                .Include(x => x.Branch)
                .FirstOrDefaultAsync(x => x.StaffId == userId);
            if (s == null) return NotFound();

            var perms = s.Role.RolePermissions
                .Where(rp => rp.CanView)
                .Select(rp => new PermissionDto(rp.Feature.Code, rp.Feature.NameVi, rp.Feature.NameEn, rp.Feature.ModuleGroup, rp.CanView, rp.CanEdit))
                .ToList();

            return Ok(new
            {
                accountType = "staff",
                userId = s.StaffId,
                code = s.StaffCode,
                fullName = s.FullName,
                email = s.Email,
                roleName = s.Role.Name,
                roleCode = s.Role.Code,
                departmentName = s.Department.Name,
                branchName = s.Branch.Name,
                permissions = perms
            });
        }
    }

    [Authorize]
    [HttpPost("change-password")]
    public async Task<IActionResult> ChangePassword([FromBody] ChangePasswordRequest req)
    {
        if (string.IsNullOrWhiteSpace(req.NewPassword) || req.NewPassword.Length < 6)
            return BadRequest(new { message = "Mật khẩu mới phải có ít nhất 6 ký tự." });

        var accountType = User.FindFirstValue("account_type");
        var userId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);

        if (accountType == "member")
        {
            var m = await _db.Members.FindAsync(userId);
            if (m == null || !_auth.VerifyPassword(req.CurrentPassword, m.PasswordHash))
                return BadRequest(new { message = "Mật khẩu hiện tại không đúng." });
            m.PasswordHash = _auth.HashPassword(req.NewPassword);
        }
        else
        {
            var s = await _db.Staff.FindAsync(userId);
            if (s == null || !_auth.VerifyPassword(req.CurrentPassword, s.PasswordHash))
                return BadRequest(new { message = "Mật khẩu hiện tại không đúng." });
            s.PasswordHash = _auth.HashPassword(req.NewPassword);
        }

        await _db.SaveChangesAsync();
        return Ok(new { message = "Đổi mật khẩu thành công!" });
    }
}
