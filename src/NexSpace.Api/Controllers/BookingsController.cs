using System.Security.Claims;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.SignalR;
using Microsoft.EntityFrameworkCore;
using NexSpace.Api.Data;
using NexSpace.Api.DTOs;
using NexSpace.Api.Hubs;
using NexSpace.Api.Models;
using NexSpace.Api.Services;

namespace NexSpace.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class BookingsController : ControllerBase
{
    private readonly NexSpaceDbContext _db;
    private readonly BookingPricingService _pricing;
    private readonly IHubContext<SpaceHub> _hub;

    public BookingsController(NexSpaceDbContext db, BookingPricingService pricing, IHubContext<SpaceHub> hub)
    {
        _db = db;
        _pricing = pricing;
        _hub = hub;
    }

    [HttpGet]
    public async Task<IActionResult> GetBookings([FromQuery] string? status = null, [FromQuery] bool mineOnly = false)
    {
        var accountType = User.FindFirstValue("account_type");
        var userId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);

        var query = _db.Bookings
            .Include(b => b.Member).ThenInclude(m => m.Tier)
            .Include(b => b.Space).ThenInclude(s => s.SpaceType)
            .Include(b => b.BookingEquipments).ThenInclude(be => be.Equipment)
            .Include(b => b.Promotion)
            .AsQueryable();

        if (accountType == "member" || mineOnly)
        {
            query = query.Where(b => b.MemberId == userId);
        }

        if (!string.IsNullOrWhiteSpace(status) && status != "All")
        {
            query = query.Where(b => b.Status == status);
        }

        var list = await query
            .OrderByDescending(b => b.CreatedAt)
            .Select(b => new
            {
                b.BookingId,
                b.BookingCode,
                b.QrToken,
                b.Status,
                b.StartTime,
                b.EndTime,
                b.ActualCheckIn,
                b.ActualCheckOut,
                b.BaseAmount,
                b.EquipmentAmount,
                b.DiscountAmount,
                b.CreditsUsed,
                b.OvertimeMinutes,
                b.OvertimeFee,
                b.TotalAmount,
                b.Notes,
                b.CreatedAt,
                promotionCode = b.Promotion != null ? b.Promotion.Code : null,
                member = new { b.Member.MemberId, b.Member.MemberCode, b.Member.FullName, b.Member.Phone, tierName = b.Member.Tier.Name },
                space = new { b.Space.SpaceId, b.Space.SpaceCode, b.Space.Name, typeName = b.Space.SpaceType.NameVi, b.Space.HourlyRate },
                equipments = b.BookingEquipments.Select(e => new { e.EquipmentId, e.Equipment.Name, e.Quantity, e.LineTotal })
            })
            .ToListAsync();

        return Ok(list);
    }

    [HttpPost("quote")]
    public async Task<ActionResult<PriceQuoteResult>> Quote([FromBody] BookingQuoteRequest req)
    {
        try
        {
            var accountType = User.FindFirstValue("account_type");
            var userId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
            var memberId = accountType == "member" ? userId : req.MemberId;

            var quote = await _pricing.CalculateQuoteAsync(req with { MemberId = memberId });
            return Ok(quote);
        }
        catch (InvalidOperationException ex)
        {
            return BadRequest(new { message = ex.Message });
        }
    }

    [HttpPost]
    public async Task<IActionResult> CreateBooking([FromBody] BookingCreateRequest req)
    {
        var accountType = User.FindFirstValue("account_type");
        var userId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var memberId = accountType == "member" ? userId : (req.MemberId ?? throw new InvalidOperationException("Cần chọn khách hàng."));
        int? staffId = accountType == "staff" ? userId : null;

        var space = await _db.Spaces.FindAsync(req.SpaceId);
        if (space == null || space.Status != "Available")
            return BadRequest(new { message = "Không gian hiện không sẵn sàng (đang bảo trì hoặc ngừng hoạt động)." });

        // Kiểm tra chống trùng lịch (Concurrency & Overlap Guard)
        var hasConflict = await _db.Bookings.AnyAsync(b =>
            b.SpaceId == req.SpaceId &&
            (b.Status == "Confirmed" || b.Status == "CheckedIn" || b.Status == "Pending") &&
            b.StartTime < req.EndTime && b.EndTime > req.StartTime);

        if (hasConflict)
            return Conflict(new { message = "Khung giờ này đã có người đặt trước! Vui lòng chọn khung giờ hoặc không gian khác." });

        PriceQuoteResult quote;
        try
        {
            quote = await _pricing.CalculateQuoteAsync(new BookingQuoteRequest(
                req.SpaceId, memberId, req.StartTime, req.EndTime, req.PromotionCode, req.UseCredits, req.EquipmentItems
            ));
        }
        catch (InvalidOperationException ex)
        {
            return BadRequest(new { message = ex.Message });
        }

        var member = await _db.Members.FindAsync(memberId);
        if (member == null) return NotFound(new { message = "Không tìm thấy khách hàng." });

        if (quote.CreditsUsed > 0)
        {
            if (member.CreditHoursBalance < quote.CreditsUsed)
                return BadRequest(new { message = "Số dư Credit giờ họp không đủ." });
            member.CreditHoursBalance -= quote.CreditsUsed;
        }

        if (quote.PromotionId.HasValue)
        {
            var promo = await _db.Promotions.FindAsync(quote.PromotionId.Value);
            if (promo != null) promo.UsedCount += 1;
        }

        var seq = (await _db.Bookings.CountAsync()) + 1;
        var booking = new Booking
        {
            BookingCode = $"BK-{DateTime.Now:yyyy}-{seq:0000}",
            MemberId = memberId,
            SpaceId = req.SpaceId,
            StaffId = staffId,
            StartTime = req.StartTime,
            EndTime = req.EndTime,
            QrToken = $"NEX-QR-{Guid.NewGuid().ToString("N")[..8].ToUpperInvariant()}",
            Status = "Confirmed",
            BaseAmount = quote.BaseAmount,
            EquipmentAmount = quote.EquipmentAmount,
            DiscountAmount = quote.DiscountAmount,
            CreditsUsed = quote.CreditsUsed,
            TotalAmount = quote.TotalAmount,
            PromotionId = quote.PromotionId,
            Notes = req.Notes,
            CreatedAt = DateTime.Now
        };

        _db.Bookings.Add(booking);
        await _db.SaveChangesAsync();

        if (req.EquipmentItems != null && req.EquipmentItems.Count > 0)
        {
            var eqIds = req.EquipmentItems.Select(x => x.EquipmentId).ToList();
            var eqMap = await _db.Equipment.Where(e => eqIds.Contains(e.EquipmentId)).ToDictionaryAsync(e => e.EquipmentId);
            foreach (var item in req.EquipmentItems.Where(x => x.Quantity > 0))
            {
                if (eqMap.TryGetValue(item.EquipmentId, out var eq))
                {
                    _db.BookingEquipment.Add(new BookingEquipment
                    {
                        BookingId = booking.BookingId,
                        EquipmentId = eq.EquipmentId,
                        Quantity = item.Quantity,
                        UnitRateSnapshot = eq.HourlyRentalRate,
                        LineTotal = Math.Round(eq.HourlyRentalRate * item.Quantity * quote.Hours, 0)
                    });
                }
            }
            await _db.SaveChangesAsync();
        }

        await _pricing.AwardPointsAndUpgradeTierAsync(member, booking.TotalAmount);
        await _db.SaveChangesAsync();

        await _hub.Clients.All.SendAsync("FloorplanUpdated", new
        {
            eventType = "BOOKING_CREATED",
            booking.BookingCode,
            booking.SpaceId,
            booking.Status
        });

        return Ok(new
        {
            booking.BookingId,
            booking.BookingCode,
            booking.QrToken,
            booking.Status,
            booking.TotalAmount,
            booking.CreditsUsed,
            newMemberPoints = member.Points,
            newCreditBalance = member.CreditHoursBalance
        });
    }

    [HttpPost("qr-checkin")]
    public async Task<IActionResult> QrCheckIn([FromBody] QrScanRequest req)
    {
        var token = req.QrToken.Trim().ToUpperInvariant();
        var booking = await _db.Bookings
            .Include(b => b.Member)
            .Include(b => b.Space)
            .FirstOrDefaultAsync(b => b.QrToken == token || b.BookingCode == token);

        if (booking == null)
            return NotFound(new { message = $"Không tìm thấy mã QR / mã đặt chỗ: {req.QrToken}" });

        if (booking.Status != "Confirmed" && booking.Status != "Pending")
            return BadRequest(new { message = $"Đơn {booking.BookingCode} đang ở trạng thái '{booking.Status}', không thể Check-in." });

        booking.Status = "CheckedIn";
        booking.ActualCheckIn = DateTime.Now;
        await _db.SaveChangesAsync();

        await _hub.Clients.All.SendAsync("FloorplanUpdated", new { eventType = "CHECKED_IN", booking.BookingCode, booking.SpaceId });

        return Ok(new
        {
            message = $"Check-in thành công cho {booking.Member.FullName} tại {booking.Space.Name}!",
            booking.BookingCode,
            booking.Status,
            booking.ActualCheckIn,
            memberName = booking.Member.FullName,
            spaceName = booking.Space.Name
        });
    }

    [HttpPost("qr-checkout")]
    public async Task<IActionResult> QrCheckOut([FromBody] QrScanRequest req)
    {
        var token = req.QrToken.Trim().ToUpperInvariant();
        var booking = await _db.Bookings
            .Include(b => b.Member)
            .Include(b => b.Space)
            .FirstOrDefaultAsync(b => b.QrToken == token || b.BookingCode == token);

        if (booking == null)
            return NotFound(new { message = $"Không tìm thấy mã QR / mã đặt chỗ: {req.QrToken}" });

        if (booking.Status != "CheckedIn")
            return BadRequest(new { message = $"Đơn {booking.BookingCode} chưa Check-in (trạng thái: {booking.Status})." });

        var actualOut = DateTime.Now;
        if (req.SimulatedExtraMinutes.HasValue && req.SimulatedExtraMinutes.Value > 0)
        {
            // Hỗ trợ giả lập quá giờ khi demo tính năng Overtime Billing cho giảng viên!
            actualOut = booking.EndTime.AddMinutes(req.SimulatedExtraMinutes.Value);
        }

        booking.ActualCheckOut = actualOut;
        var graceMins = (int)await _pricing.GetNumericParamAsync("OvertimeGraceMinutes", 15m);
        var overtimeMult = await _pricing.GetNumericParamAsync("OvertimeRateMultiplier", 1.5m);

        var extraMinutes = (int)Math.Floor((actualOut - booking.EndTime).TotalMinutes);
        if (extraMinutes > graceMins)
        {
            booking.OvertimeMinutes = extraMinutes;
            booking.OvertimeFee = Math.Round(booking.Space.HourlyRate * (extraMinutes / 60m) * overtimeMult, 0);
            booking.TotalAmount += booking.OvertimeFee;
            await _pricing.AwardPointsAndUpgradeTierAsync(booking.Member, booking.OvertimeFee);
        }

        booking.Status = "Completed";
        await _db.SaveChangesAsync();

        await _hub.Clients.All.SendAsync("FloorplanUpdated", new { eventType = "CHECKED_OUT", booking.BookingCode, booking.SpaceId });

        return Ok(new
        {
            message = booking.OvertimeFee > 0
                ? $"Check-out thành công! Quá giờ {booking.OvertimeMinutes} phút — Phụ phí: {booking.OvertimeFee:N0} VNĐ."
                : $"Check-out đúng giờ thành công cho {booking.Member.FullName}!",
            booking.BookingCode,
            booking.Status,
            booking.ActualCheckOut,
            booking.OvertimeMinutes,
            booking.OvertimeFee,
            booking.TotalAmount
        });
    }

    [HttpPost("{id:int}/cancel")]
    public async Task<IActionResult> Cancel(int id)
    {
        var booking = await _db.Bookings.Include(b => b.Member).FirstOrDefaultAsync(b => b.BookingId == id);
        if (booking == null) return NotFound();
        if (booking.Status is "Completed" or "Cancelled")
            return BadRequest(new { message = "Không thể hủy đơn đã hoàn tất hoặc đã hủy." });

        booking.Status = "Cancelled";
        if (booking.CreditsUsed > 0)
        {
            booking.Member.CreditHoursBalance += booking.CreditsUsed;
        }
        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("FloorplanUpdated", new { eventType = "BOOKING_CANCELLED", booking.BookingCode, booking.SpaceId });
        return Ok(new { message = "Đã hủy đơn đặt chỗ và hoàn lại Credit (nếu có)." });
    }
}
