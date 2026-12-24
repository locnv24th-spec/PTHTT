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
public class MembersController : ControllerBase
{
    private readonly NexSpaceDbContext _db;
    private readonly BookingPricingService _pricing;

    public MembersController(NexSpaceDbContext db, BookingPricingService pricing)
    {
        _db = db;
        _pricing = pricing;
    }

    [Authorize]
    [HttpGet]
    public async Task<IActionResult> GetMembers([FromQuery] string? q = null)
    {
        var query = _db.Members.Include(m => m.Tier).AsQueryable();
        if (!string.IsNullOrWhiteSpace(q))
        {
            var term = q.Trim().ToLowerInvariant();
            query = query.Where(m => m.FullName.ToLower().Contains(term) || m.MemberCode.ToLower().Contains(term) || m.Phone.Contains(term) || m.Email.ToLower().Contains(term));
        }

        var list = await query
            .OrderByDescending(m => m.Points)
            .Select(m => new
            {
                m.MemberId, m.MemberCode, m.FullName, m.Gender, m.Phone, m.Email, m.CompanyName,
                m.Points, m.CreditHoursBalance, m.RegisteredAt, m.IsActive,
                tier = new { m.Tier.TierId, m.Tier.Code, m.Tier.Name, m.Tier.DiscountPercent, m.Tier.BadgeColor }
            })
            .ToListAsync();
        return Ok(list);
    }

    [HttpGet("tiers")]
    public async Task<IActionResult> GetTiers()
    {
        return Ok(await _db.MembershipTiers.OrderBy(t => t.MinPoints).ToListAsync());
    }

    [Authorize]
    [HttpPost("{id:int}/topup")]
    public async Task<IActionResult> TopUp(int id, [FromBody] MemberTopUpRequest req)
    {
        var member = await _db.Members.FindAsync(id);
        if (member == null) return NotFound();

        if (req.AddCredits > 0) member.CreditHoursBalance += req.AddCredits;
        if (req.AddPoints > 0)
        {
            member.Points += req.AddPoints;
            var newTier = await _db.MembershipTiers
                .Where(t => t.MinPoints <= member.Points)
                .OrderByDescending(t => t.MinPoints)
                .FirstOrDefaultAsync();
            if (newTier != null) member.TierId = newTier.TierId;
        }
        await _db.SaveChangesAsync();
        return Ok(new { message = "Đã nạp Credit / Điểm thành công!", member.Points, member.CreditHoursBalance });
    }

    [HttpGet("promotions")]
    public async Task<IActionResult> GetPromotions()
    {
        var promos = await _db.Promotions
            .Include(p => p.MinTier)
            .OrderByDescending(p => p.IsActive).ThenByDescending(p => p.EndDate)
            .Select(p => new
            {
                p.PromotionId, p.Code, p.Title, p.Description, p.DiscountPercent,
                minTierId = p.MinTierId,
                minTierName = p.MinTier != null ? p.MinTier.Name : "Tất cả hạng",
                p.StartDate, p.EndDate, p.UsageLimit, p.UsedCount, p.IsActive
            })
            .ToListAsync();
        return Ok(promos);
    }

    [Authorize]
    [HttpPost("promotions")]
    public async Task<IActionResult> CreatePromotion([FromBody] PromotionCreateRequest req)
    {
        var code = req.Code.Trim().ToUpperInvariant();
        if (await _db.Promotions.AnyAsync(p => p.Code == code))
            return BadRequest(new { message = "Mã khuyến mãi đã tồn tại." });

        var promo = new Promotion
        {
            Code = code,
            Title = req.Title.Trim(),
            Description = req.Description?.Trim(),
            DiscountPercent = req.DiscountPercent,
            MinTierId = req.MinTierId,
            StartDate = req.StartDate,
            EndDate = req.EndDate,
            UsageLimit = req.UsageLimit,
            IsActive = true
        };
        _db.Promotions.Add(promo);
        await _db.SaveChangesAsync();
        return Ok(promo);
    }

    [Authorize]
    [HttpPatch("promotions/{id:int}/toggle")]
    public async Task<IActionResult> TogglePromotion(int id)
    {
        var promo = await _db.Promotions.FindAsync(id);
        if (promo == null) return NotFound();
        promo.IsActive = !promo.IsActive;
        await _db.SaveChangesAsync();
        return Ok(promo);
    }
}
