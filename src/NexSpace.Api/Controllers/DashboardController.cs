using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using NexSpace.Api.Data;

namespace NexSpace.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class DashboardController : ControllerBase
{
    private readonly NexSpaceDbContext _db;

    public DashboardController(NexSpaceDbContext db) => _db = db;

    [HttpGet("summary")]
    public async Task<IActionResult> GetSummary()
    {
        var now = DateTime.Now;
        var today = DateTime.Today;

        var totalBookingRevenue = await _db.Bookings
            .Where(b => b.Status != "Cancelled" && b.Status != "NoShow")
            .SumAsync(b => (decimal?)b.TotalAmount) ?? 0m;

        var totalPantryRevenue = await _db.PantryOrders
            .SumAsync(o => (decimal?)o.TotalAmount) ?? 0m;

        var activeCheckedIn = await _db.Bookings.CountAsync(b => b.Status == "CheckedIn");
        var totalSpaces = await _db.Spaces.CountAsync(s => s.Status != "Inactive");
        var maintenanceSpaces = await _db.Spaces.CountAsync(s => s.Status == "Maintenance");
        var totalMembers = await _db.Members.CountAsync(m => m.IsActive);
        var openTickets = await _db.MaintenanceTickets.CountAsync(t => t.Status != "Resolved");
        var lowStockItems = await _db.PantryItems
            .Where(p => p.IsActive && p.StockQuantity <= p.LowStockThreshold)
            .Select(p => new { p.ItemId, p.ItemCode, p.Name, p.StockQuantity, p.LowStockThreshold, p.ImageEmoji })
            .ToListAsync();

        var bookings = await _db.Bookings
            .Where(b => b.Status != "Cancelled" && b.Status != "NoShow")
            .Select(b => new { Date = b.CreatedAt.Date, b.TotalAmount })
            .ToListAsync();

        var pantryOrders = await _db.PantryOrders
            .Select(o => new { Date = o.OrderDate.Date, o.TotalAmount })
            .ToListAsync();

        var last7Days = Enumerable.Range(-6, 7).Select(offset =>
        {
            var d = today.AddDays(offset);
            var bkRev = bookings.Where(x => x.Date == d).Sum(x => x.TotalAmount);
            var ptRev = pantryOrders.Where(x => x.Date == d).Sum(x => x.TotalAmount);
            return new
            {
                date = d.ToString("dd/MM"),
                bookingRevenue = bkRev,
                pantryRevenue = ptRev,
                total = bkRev + ptRev
            };
        }).ToList();

        var bySpaceType = await _db.Bookings
            .Include(b => b.Space).ThenInclude(s => s.SpaceType)
            .Where(b => b.Status != "Cancelled" && b.Status != "NoShow")
            .GroupBy(b => new { b.Space.SpaceType.NameVi, b.Space.SpaceType.ColorHex })
            .Select(g => new
            {
                name = g.Key.NameVi,
                color = g.Key.ColorHex,
                bookings = g.Count(),
                revenue = g.Sum(x => x.TotalAmount)
            })
            .ToListAsync();

        var liveBookings = await _db.Bookings
            .Include(b => b.Member)
            .Include(b => b.Space)
            .Where(b => b.Status == "CheckedIn" || (b.Status == "Confirmed" && b.EndTime >= now))
            .OrderBy(b => b.StartTime)
            .Take(8)
            .Select(b => new
            {
                b.BookingId,
                b.BookingCode,
                b.QrToken,
                memberName = b.Member.FullName,
                spaceCode = b.Space.SpaceCode,
                spaceName = b.Space.Name,
                b.StartTime,
                b.EndTime,
                b.Status,
                b.TotalAmount
            })
            .ToListAsync();

        var occupancyRate = totalSpaces > 0 ? Math.Round((decimal)activeCheckedIn / totalSpaces * 100m, 1) : 0m;

        return Ok(new
        {
            kpis = new
            {
                totalRevenue = totalBookingRevenue + totalPantryRevenue,
                bookingRevenue = totalBookingRevenue,
                pantryRevenue = totalPantryRevenue,
                activeCheckedIn,
                totalSpaces,
                maintenanceSpaces,
                occupancyRate,
                totalMembers,
                openTickets,
                lowStockCount = lowStockItems.Count
            },
            revenueChart = last7Days,
            spaceTypeChart = bySpaceType,
            lowStockItems,
            liveBookings
        });
    }
}
