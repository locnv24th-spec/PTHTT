using Microsoft.EntityFrameworkCore;
using NexSpace.Api.Data;
using NexSpace.Api.DTOs;
using NexSpace.Api.Models;

namespace NexSpace.Api.Services;

public record PriceQuoteResult(
    decimal Hours,
    decimal MultiplierApplied,
    string? PricingRuleName,
    decimal BaseAmount,
    decimal EquipmentAmount,
    decimal TierDiscountPercent,
    decimal PromoDiscountPercent,
    decimal DiscountAmount,
    decimal CreditsUsed,
    decimal CreditDeductionAmount,
    decimal TotalAmount,
    int? PromotionId,
    string? PromoMessage
);

public class BookingPricingService
{
    private readonly NexSpaceDbContext _db;

    public BookingPricingService(NexSpaceDbContext db)
    {
        _db = db;
    }

    public async Task<decimal> GetNumericParamAsync(string key, decimal fallback)
    {
        var param = await _db.SystemParameters.FindAsync(key);
        return param != null && decimal.TryParse(param.ParamValue, out var v) ? v : fallback;
    }

    public async Task<PriceQuoteResult> CalculateQuoteAsync(BookingQuoteRequest req)
    {
        if (req.EndTime <= req.StartTime)
            throw new InvalidOperationException("Thời gian kết thúc phải lớn hơn thời gian bắt đầu.");

        var space = await _db.Spaces.Include(s => s.SpaceType).FirstOrDefaultAsync(s => s.SpaceId == req.SpaceId)
            ?? throw new InvalidOperationException("Không tìm thấy không gian.");

        var member = await _db.Members.Include(m => m.Tier).FirstOrDefaultAsync(m => m.MemberId == req.MemberId)
            ?? throw new InvalidOperationException("Không tìm thấy thành viên.");

        var hours = Math.Round((decimal)(req.EndTime - req.StartTime).TotalMinutes / 60m, 2);
        var isWeekend = req.StartTime.DayOfWeek is DayOfWeek.Saturday or DayOfWeek.Sunday;
        var startHour = req.StartTime.Hour;

        // Tìm quy tắc định giá động phù hợp nhất
        var rules = await _db.PricingRules
            .Where(r => r.IsActive && (r.SpaceTypeId == null || r.SpaceTypeId == space.SpaceTypeId))
            .ToListAsync();

        var matchedRule = rules
            .Where(r => (r.DayScope == "All" || (isWeekend && r.DayScope == "Weekend") || (!isWeekend && r.DayScope == "Weekday"))
                        && startHour >= r.StartHour && startHour < r.EndHour)
            .OrderByDescending(r => r.SpaceTypeId.HasValue)
            .FirstOrDefault();

        var multiplier = matchedRule?.Multiplier ?? 1.0m;
        var baseAmount = Math.Round(space.HourlyRate * hours * multiplier, 0);

        // Tính tiền thiết bị đi kèm
        decimal equipmentAmount = 0;
        if (req.EquipmentItems != null && req.EquipmentItems.Count > 0)
        {
            var eqIds = req.EquipmentItems.Select(e => e.EquipmentId).ToList();
            var eqList = await _db.Equipment.Where(e => eqIds.Contains(e.EquipmentId)).ToListAsync();
            foreach (var item in req.EquipmentItems)
            {
                var eq = eqList.FirstOrDefault(e => e.EquipmentId == item.EquipmentId);
                if (eq != null && item.Quantity > 0)
                {
                    equipmentAmount += Math.Round(eq.HourlyRentalRate * item.Quantity * hours, 0);
                }
            }
        }

        // Tính chiết khấu hạng thành viên & Voucher
        var tierDiscountPct = member.Tier?.DiscountPercent ?? 0m;
        decimal promoDiscountPct = 0m;
        int? promoId = null;
        string? promoMsg = null;

        if (!string.IsNullOrWhiteSpace(req.PromotionCode))
        {
            var code = req.PromotionCode.Trim().ToUpperInvariant();
            var promo = await _db.Promotions.FirstOrDefaultAsync(p => p.Code == code && p.IsActive);
            if (promo == null)
            {
                promoMsg = "Mã khuyến mãi không tồn tại.";
            }
            else if (DateTime.Now < promo.StartDate || DateTime.Now > promo.EndDate)
            {
                promoMsg = "Mã khuyến mãi đã hết hạn hoặc chưa áp dụng.";
            }
            else if (promo.UsedCount >= promo.UsageLimit)
            {
                promoMsg = "Mã khuyến mãi đã hết lượt sử dụng.";
            }
            else if (promo.MinTierId.HasValue && member.TierId < promo.MinTierId.Value)
            {
                promoMsg = "Hạng thành viên chưa đủ điều kiện áp dụng mã này.";
            }
            else
            {
                promoDiscountPct = promo.DiscountPercent;
                promoId = promo.PromotionId;
                promoMsg = $"Đã áp dụng mã {promo.Code} (-{promo.DiscountPercent:0}%)";
            }
        }

        // Lấy mức chiết khấu có lợi nhất (hoặc cộng dồn tối đa 35%)
        var effectiveDiscountPct = Math.Min(35m, Math.Max(tierDiscountPct, promoDiscountPct));
        var subTotal = baseAmount + equipmentAmount;
        var discountAmount = Math.Round(subTotal * effectiveDiscountPct / 100m, 0);

        // Áp dụng Ví Credit giờ họp
        var creditValuePerHour = await GetNumericParamAsync("CreditValuePerHourVnd", 150000m);
        var creditsUsed = Math.Max(0m, Math.Min(req.UseCredits, Math.Min(member.CreditHoursBalance, hours)));
        var creditDeduction = Math.Min(subTotal - discountAmount, Math.Round(creditsUsed * creditValuePerHour, 0));

        var total = Math.Max(0m, subTotal - discountAmount - creditDeduction);

        return new PriceQuoteResult(
            hours,
            multiplier,
            matchedRule?.Name,
            baseAmount,
            equipmentAmount,
            tierDiscountPct,
            promoDiscountPct,
            discountAmount,
            creditsUsed,
            creditDeduction,
            total,
            promoId,
            promoMsg
        );
    }

    public async Task AwardPointsAndUpgradeTierAsync(Member member, decimal paidAmount)
    {
        var pointsPer10k = await GetNumericParamAsync("PointsPer10kVnd", 1m);
        var earnedPoints = (int)Math.Floor(paidAmount / 10000m * pointsPer10k);
        if (earnedPoints <= 0) return;

        member.Points += earnedPoints;
        var newTier = await _db.MembershipTiers
            .Where(t => t.MinPoints <= member.Points)
            .OrderByDescending(t => t.MinPoints)
            .FirstOrDefaultAsync();

        if (newTier != null)
        {
            member.TierId = newTier.TierId;
        }
    }
}
