using System.Text;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using NexSpace.Api.Data;

namespace NexSpace.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
[Authorize]
public class ReportsController : ControllerBase
{
    private readonly NexSpaceDbContext _db;

    public ReportsController(NexSpaceDbContext db) => _db = db;

    [HttpGet("analytics")]
    public async Task<IActionResult> GetAnalytics()
    {
        var bookings = await _db.Bookings
            .Include(b => b.Space).ThenInclude(s => s.SpaceType)
            .Include(b => b.Member).ThenInclude(m => m.Tier)
            .Where(b => b.Status != "Cancelled" && b.Status != "NoShow")
            .ToListAsync();

        var spacePerformance = bookings
            .GroupBy(b => new { b.Space.SpaceCode, b.Space.Name, TypeName = b.Space.SpaceType.NameVi })
            .Select(g => new
            {
                g.Key.SpaceCode,
                g.Key.Name,
                g.Key.TypeName,
                bookingCount = g.Count(),
                totalHours = Math.Round(g.Sum(x => (x.EndTime - x.StartTime).TotalHours), 1),
                overtimeFees = g.Sum(x => x.OvertimeFee),
                revenue = g.Sum(x => x.TotalAmount)
            })
            .OrderByDescending(x => x.revenue)
            .ToList();

        var topPantry = await _db.PantryOrderItems
            .Include(i => i.Item)
            .GroupBy(i => new { i.Item.ItemCode, i.Item.Name, i.Item.Category })
            .Select(g => new
            {
                g.Key.ItemCode,
                g.Key.Name,
                g.Key.Category,
                quantitySold = g.Sum(x => x.Quantity),
                revenue = g.Sum(x => x.LineTotal)
            })
            .OrderByDescending(x => x.revenue)
            .ToListAsync();

        var topMembers = await _db.Members
            .Include(m => m.Tier)
            .OrderByDescending(m => m.Points)
            .Take(10)
            .Select(m => new
            {
                m.MemberCode, m.FullName, m.CompanyName, m.Points, m.CreditHoursBalance,
                tierName = m.Tier.Name, tierColor = m.Tier.BadgeColor
            })
            .ToListAsync();

        var totalBookingRev = bookings.Sum(b => b.TotalAmount);
        var totalPantryRev = await _db.PantryOrders.SumAsync(o => (decimal?)o.TotalAmount) ?? 0m;
        var totalOvertimeRev = bookings.Sum(b => b.OvertimeFee);
        var totalPayroll = await _db.Attendances.SumAsync(a => (decimal?)a.CalculatedPay) ?? 0m;
        var totalMaintenanceCost = await _db.MaintenanceTickets.SumAsync(t => (decimal?)t.EstimatedCost) ?? 0m;

        return Ok(new
        {
            financialSummary = new
            {
                totalBookingRev,
                totalPantryRev,
                totalOvertimeRev,
                grossRevenue = totalBookingRev + totalPantryRev,
                totalPayroll,
                totalMaintenanceCost,
                estimatedProfit = (totalBookingRev + totalPantryRev) - totalPayroll - totalMaintenanceCost
            },
            spacePerformance,
            topPantry,
            topMembers
        });
    }

    [HttpGet("export/bookings-csv")]
    public async Task<IActionResult> ExportBookingsCsv()
    {
        var list = await _db.Bookings
            .Include(b => b.Member)
            .Include(b => b.Space)
            .OrderByDescending(b => b.CreatedAt)
            .ToListAsync();

        var sb = new StringBuilder();
        sb.AppendLine("BookingCode,MemberCode,MemberName,SpaceCode,SpaceName,StartTime,EndTime,Status,CreditsUsed,OvertimeFee,TotalAmount");
        foreach (var b in list)
        {
            sb.AppendLine($"{b.BookingCode},{b.Member.MemberCode},\"{b.Member.FullName}\",{b.Space.SpaceCode},\"{b.Space.Name}\",{b.StartTime:yyyy-MM-dd HH:mm},{b.EndTime:yyyy-MM-dd HH:mm},{b.Status},{b.CreditsUsed},{b.OvertimeFee},{b.TotalAmount}");
        }

        // UTF-8 BOM để mở bằng Microsoft Excel không bị lỗi font tiếng Việt
        var bom = Encoding.UTF8.GetPreamble();
        var body = Encoding.UTF8.GetBytes(sb.ToString());
        var bytes = bom.Concat(body).ToArray();
        return File(bytes, "text/csv; charset=utf-8", $"NexSpace_Bookings_Report_{DateTime.Now:yyyyMMdd}.csv");
    }
}
