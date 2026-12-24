using System.Security.Claims;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.SignalR;
using Microsoft.EntityFrameworkCore;
using NexSpace.Api.Data;
using NexSpace.Api.DTOs;
using NexSpace.Api.Hubs;
using NexSpace.Api.Models;

namespace NexSpace.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class EquipmentController : ControllerBase
{
    private readonly NexSpaceDbContext _db;
    private readonly IHubContext<SpaceHub> _hub;

    public EquipmentController(NexSpaceDbContext db, IHubContext<SpaceHub> hub)
    {
        _db = db;
        _hub = hub;
    }

    [HttpGet]
    public async Task<IActionResult> GetEquipment()
    {
        var list = await _db.Equipment.OrderBy(e => e.EquipmentCode).ToListAsync();
        return Ok(list);
    }

    [Authorize]
    [HttpPost]
    public async Task<IActionResult> AddEquipment([FromBody] Equipment eq)
    {
        _db.Equipment.Add(eq);
        await _db.SaveChangesAsync();
        return Ok(eq);
    }

    [Authorize]
    [HttpGet("tickets")]
    public async Task<IActionResult> GetTickets()
    {
        var tickets = await _db.MaintenanceTickets
            .Include(t => t.Space)
            .Include(t => t.Equipment)
            .Include(t => t.ReportedByStaff)
            .Include(t => t.AssignedToStaff)
            .OrderByDescending(t => t.CreatedAt)
            .Select(t => new
            {
                t.TicketId,
                t.TicketCode,
                t.Title,
                t.Description,
                t.Priority,
                t.Status,
                t.EstimatedCost,
                t.CreatedAt,
                t.ResolvedAt,
                spaceName = t.Space != null ? $"{t.Space.SpaceCode} - {t.Space.Name}" : null,
                equipmentName = t.Equipment != null ? $"{t.Equipment.EquipmentCode} - {t.Equipment.Name}" : null,
                reportedBy = t.ReportedByStaff.FullName,
                assignedTo = t.AssignedToStaff != null ? t.AssignedToStaff.FullName : null
            })
            .ToListAsync();

        return Ok(tickets);
    }

    [Authorize]
    [HttpPost("tickets")]
    public async Task<IActionResult> CreateTicket([FromBody] MaintenanceCreateRequest req)
    {
        var staffId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var seq = (await _db.MaintenanceTickets.CountAsync()) + 1;

        var ticket = new MaintenanceTicket
        {
            TicketCode = $"MT-{DateTime.Now:yyyy}-{seq:000}",
            SpaceId = req.SpaceId,
            EquipmentId = req.EquipmentId,
            ReportedByStaffId = staffId,
            AssignedToStaffId = req.AssignedToStaffId,
            Title = req.Title.Trim(),
            Description = req.Description?.Trim(),
            Priority = req.Priority,
            Status = "Open",
            EstimatedCost = req.EstimatedCost,
            CreatedAt = DateTime.Now
        };

        _db.MaintenanceTickets.Add(ticket);

        // Nếu báo sự cố mức High/Critical cho không gian -> tự động khóa trạng thái Maintenance trên Floorplan 2D!
        if (req.SpaceId.HasValue && (req.Priority == "High" || req.Priority == "Critical"))
        {
            var sp = await _db.Spaces.FindAsync(req.SpaceId.Value);
            if (sp != null) sp.Status = "Maintenance";
        }
        if (req.EquipmentId.HasValue)
        {
            var eq = await _db.Equipment.FindAsync(req.EquipmentId.Value);
            if (eq != null) eq.ConditionStatus = "UnderMaintenance";
        }

        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("FloorplanUpdated", new { eventType = "MAINTENANCE_CREATED", ticket.TicketCode });
        return Ok(ticket);
    }

    [Authorize]
    [HttpPatch("tickets/{id:int}")]
    public async Task<IActionResult> UpdateTicket(int id, [FromBody] MaintenanceStatusUpdateRequest req)
    {
        var ticket = await _db.MaintenanceTickets.FindAsync(id);
        if (ticket == null) return NotFound();

        ticket.Status = req.Status;
        if (req.AssignedToStaffId.HasValue) ticket.AssignedToStaffId = req.AssignedToStaffId;
        if (req.EstimatedCost.HasValue) ticket.EstimatedCost = req.EstimatedCost.Value;

        if (req.Status == "Resolved")
        {
            ticket.ResolvedAt = DateTime.Now;
            if (ticket.SpaceId.HasValue)
            {
                var sp = await _db.Spaces.FindAsync(ticket.SpaceId.Value);
                if (sp != null && sp.Status == "Maintenance") sp.Status = "Available";
            }
            if (ticket.EquipmentId.HasValue)
            {
                var eq = await _db.Equipment.FindAsync(ticket.EquipmentId.Value);
                if (eq != null) eq.ConditionStatus = "Good";
            }
        }

        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("FloorplanUpdated", new { eventType = "MAINTENANCE_UPDATED", ticket.TicketCode, ticket.Status });
        return Ok(ticket);
    }
}
