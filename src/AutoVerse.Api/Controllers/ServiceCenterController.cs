using System.Security.Claims;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.SignalR;
using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Data;
using AutoVerse.Api.DTOs;
using AutoVerse.Api.Hubs;
using AutoVerse.Api.Models;

namespace AutoVerse.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class ServiceCenterController : ControllerBase
{
    private readonly AutoVerseDbContext _db;
    private readonly IHubContext<AutoVerseHub> _hub;

    public ServiceCenterController(AutoVerseDbContext db, IHubContext<AutoVerseHub> hub)
    {
        _db = db;
        _hub = hub;
    }

    [HttpGet("charging-stations")]
    public async Task<IActionResult> GetChargingStations()
    {
        var list = await _db.ChargingStations.Include(c => c.Showroom)
            .Select(c => new { c.StationId, c.StationCode, c.Name, c.PowerKw, c.ConnectorType, c.PricePerKwh, c.Status, showroomName = c.Showroom.Name, city = c.Showroom.City })
            .ToListAsync();
        return Ok(list);
    }

    [Authorize]
    [HttpPatch("charging-stations/{id:int}/status")]
    public async Task<IActionResult> ToggleStation(int id, [FromBody] Dictionary<string, string> body)
    {
        var st = await _db.ChargingStations.FindAsync(id);
        if (st == null) return NotFound();
        st.Status = body.GetValueOrDefault("status") ?? "Available";
        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "CHARGER_UPDATED", sourcePlatform = "ERP", payload = new { st.StationCode, st.Status } });
        return Ok(st);
    }

    [Authorize]
    [HttpGet("parts")]
    public async Task<IActionResult> GetParts()
    {
        var list = await _db.PartsInventory.OrderBy(p => p.Category).ThenBy(p => p.Name)
            .Select(p => new { p.PartId, p.PartCode, p.Name, p.Category, p.ApplicableFuelType, p.UnitPrice, p.StockQuantity, p.LowStockThreshold, isLowStock = p.StockQuantity <= p.LowStockThreshold })
            .ToListAsync();
        return Ok(list);
    }

    [Authorize]
    [HttpPatch("parts/{id:int}/restock")]
    public async Task<IActionResult> RestockPart(int id, [FromBody] Dictionary<string, int> body)
    {
        var part = await _db.PartsInventory.FindAsync(id);
        if (part == null) return NotFound();
        part.StockQuantity += Math.Max(1, body.GetValueOrDefault("addQuantity", 15));
        await _db.SaveChangesAsync();
        return Ok(part);
    }

    [Authorize]
    [HttpGet("appointments")]
    public async Task<IActionResult> GetAppointments([FromQuery] bool mineOnly = false)
    {
        var type = User.FindFirstValue("account_type");
        var uid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var q = _db.ServiceAppointments
            .Include(a => a.Customer).Include(a => a.Showroom).Include(a => a.Technician)
            .Include(a => a.UsedParts).ThenInclude(p => p.Part)
            .AsQueryable();

        if (type == "customer" || mineOnly) q = q.Where(a => a.CustomerId == uid);

        var list = await q.OrderByDescending(a => a.CreatedAt)
            .Select(a => new
            {
                a.ServiceId, a.ServiceCode, a.VehicleName, a.PlateOrVin, a.FuelType, a.ServiceType,
                a.ScheduledAt, a.BatteryHealthSoH, a.LaborCost, a.PartsCost, a.TotalCost, a.Status, a.Notes,
                customerName = a.Customer.FullName, showroomName = a.Showroom.Name,
                technicianName = a.Technician != null ? a.Technician.FullName : "Chưa phân công",
                usedParts = a.UsedParts.Select(u => new { u.Part.Name, u.Quantity, u.LineTotal })
            }).ToListAsync();
        return Ok(list);
    }

    [Authorize]
    [HttpPost("appointments")]
    public async Task<IActionResult> CreateAppointment([FromBody] ServiceCreateRequest req)
    {
        var type = User.FindFirstValue("account_type");
        var uid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var customerId = type == "customer" ? uid : 1;

        var seq = (await _db.ServiceAppointments.CountAsync()) + 1;
        var appt = new ServiceAppointment
        {
            ServiceCode = $"SV-{DateTime.Now:yyyy}-{seq:000}",
            CustomerId = customerId,
            ShowroomId = req.ShowroomId,
            TechnicianId = 4,
            VehicleName = req.VehicleName.Trim(),
            PlateOrVin = req.PlateOrVin.Trim().ToUpperInvariant(),
            FuelType = req.FuelType,
            ServiceType = req.ServiceType.Trim(),
            ScheduledAt = req.ScheduledAt,
            BatteryHealthSoH = req.FuelType == "Petrol" ? null : 99.2m,
            LaborCost = 1800000,
            PartsCost = 0,
            TotalCost = 1800000,
            Status = "Booked",
            Notes = req.Notes,
            CreatedAt = DateTime.Now
        };
        _db.ServiceAppointments.Add(appt);
        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "SERVICE_BOOKED", sourcePlatform = type == "customer" ? "CustomerApp" : "ERP", payload = new { appt.ServiceCode } });
        return Ok(appt);
    }

    [Authorize]
    [HttpPatch("appointments/{id:int}/status")]
    public async Task<IActionResult> UpdateServiceStatus(int id, [FromBody] Dictionary<string, string> body)
    {
        var appt = await _db.ServiceAppointments.FindAsync(id);
        if (appt == null) return NotFound();
        appt.Status = body.GetValueOrDefault("status") ?? appt.Status;
        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "SERVICE_UPDATED", sourcePlatform = "ERP", payload = new { appt.ServiceCode, appt.Status } });
        return Ok(appt);
    }
}
