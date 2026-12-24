using System.Security.Claims;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Data;
using AutoVerse.Api.DTOs;
using AutoVerse.Api.Models;
using AutoVerse.Api.Services;

namespace AutoVerse.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class AuthController : ControllerBase
{
    private readonly AutoVerseDbContext _db;
    private readonly AuthService _auth;
    private readonly AutonomousOpsService _ops;

    public AuthController(AutoVerseDbContext db, AuthService auth, AutonomousOpsService ops)
    {
        _db = db;
        _auth = auth;
        _ops = ops;
    }

    [HttpPost("login")]
    public async Task<ActionResult<AuthResponse>> Login([FromBody] LoginRequest req)
    {
        var email = req.Email.Trim().ToLowerInvariant();
        if (req.AccountType.Equals("customer", StringComparison.OrdinalIgnoreCase))
        {
            var cust = await _db.Customers.FirstOrDefaultAsync(c => c.Email.ToLower() == email && c.IsActive);
            if (cust == null || !_auth.VerifyPassword(req.Password, cust.PasswordHash))
                return Unauthorized(new { message = "Email hoặc mật khẩu khách hàng không đúng." });

            var token = _auth.GenerateToken("customer", cust.CustomerId, cust.CustomerCode, cust.Email, "CUSTOMER", Array.Empty<string>());
            return Ok(new AuthResponse(token, "customer", cust.CustomerId, cust.CustomerCode, cust.FullName, cust.Email, "Khách hàng", cust.VipTier, cust.LoyaltyPoints, new List<PermissionDto>()));
        }
        else
        {
            var emp = await _db.Employees
                .Include(e => e.Role).ThenInclude(r => r.RolePermissions).ThenInclude(rp => rp.Feature)
                .FirstOrDefaultAsync(e => e.Email.ToLower() == email && e.IsActive);

            if (emp == null || !_auth.VerifyPassword(req.Password, emp.PasswordHash))
                return Unauthorized(new { message = "Email hoặc mật khẩu nhân sự không đúng." });

            var perms = emp.Role.RolePermissions.Where(rp => rp.CanView)
                .Select(rp => new PermissionDto(rp.Feature.Code, rp.Feature.NameVi, rp.Feature.NameEn, rp.Feature.ModuleGroup, rp.CanView, rp.CanEdit))
                .ToList();

            var token = _auth.GenerateToken("employee", emp.EmployeeId, emp.EmployeeCode, emp.Email, emp.Role.Code, perms.Select(p => p.FeatureCode));
            return Ok(new AuthResponse(token, "employee", emp.EmployeeId, emp.EmployeeCode, emp.FullName, emp.Email, emp.Role.Name, null, 0, perms));
        }
    }

    [HttpPost("register")]
    public async Task<ActionResult<AuthResponse>> RegisterCustomer([FromBody] RegisterCustomerRequest req)
    {
        var email = req.Email.Trim().ToLowerInvariant();
        if (await _db.Customers.AnyAsync(c => c.Email.ToLower() == email))
            return BadRequest(new { message = "Email đã tồn tại trong hệ thống AutoVerse." });

        var nextNum = (await _db.Customers.CountAsync()) + 1;
        var cust = new Customer
        {
            CustomerCode = $"KH{nextNum:0000}",
            FullName = req.FullName.Trim(),
            Email = email,
            Phone = req.Phone.Trim(),
            City = req.City?.Trim() ?? "TP. Hồ Chí Minh",
            PreferredFuelType = req.PreferredFuelType ?? "EV",
            PasswordHash = _auth.HashPassword(req.Password),
            VipTier = "Silver",
            LoyaltyPoints = 500,
            RegisteredAt = DateTime.Now,
            IsActive = true
        };
        _db.Customers.Add(cust);
        await _db.SaveChangesAsync();

        var token = _auth.GenerateToken("customer", cust.CustomerId, cust.CustomerCode, cust.Email, "CUSTOMER", Array.Empty<string>());
        return Ok(new AuthResponse(token, "customer", cust.CustomerId, cust.CustomerCode, cust.FullName, cust.Email, "Khách hàng", cust.VipTier, cust.LoyaltyPoints, new List<PermissionDto>()));
    }

    [Authorize]
    [HttpGet("me")]
    public async Task<IActionResult> Me()
    {
        var type = User.FindFirstValue("account_type");
        var id = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        if (type == "customer")
        {
            var c = await _db.Customers.FindAsync(id);
            if (c == null) return NotFound();
            return Ok(new { accountType = "customer", userId = c.CustomerId, code = c.CustomerCode, fullName = c.FullName, email = c.Email, phone = c.Phone, city = c.City, vipTier = c.VipTier, loyaltyPoints = c.LoyaltyPoints, permissions = Array.Empty<PermissionDto>() });
        }
        var e = await _db.Employees
            .Include(x => x.Role).ThenInclude(r => r.RolePermissions).ThenInclude(rp => rp.Feature)
            .Include(x => x.Department).Include(x => x.Showroom)
            .FirstOrDefaultAsync(x => x.EmployeeId == id);
        if (e == null) return NotFound();
        var perms = e.Role.RolePermissions.Where(rp => rp.CanView)
            .Select(rp => new PermissionDto(rp.Feature.Code, rp.Feature.NameVi, rp.Feature.NameEn, rp.Feature.ModuleGroup, rp.CanView, rp.CanEdit)).ToList();
        return Ok(new { accountType = "employee", userId = e.EmployeeId, code = e.EmployeeCode, fullName = e.FullName, email = e.Email, roleName = e.Role.Name, department = e.Department.Name, showroom = e.Showroom.Name, permissions = perms });
    }
}
