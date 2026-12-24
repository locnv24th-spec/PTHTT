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
public class SpacesController : ControllerBase
{
    private readonly NexSpaceDbContext _db;
    private readonly IHubContext<SpaceHub> _hub;

    public SpacesController(NexSpaceDbContext db, IHubContext<SpaceHub> hub)
    {
        _db = db;
        _hub = hub;
    }

    [HttpGet("meta")]
    public async Task<IActionResult> GetMetadata()
    {
        var branches = await _db.Branches.Where(b => b.IsActive).ToListAsync();
        var spaceTypes = await _db.SpaceTypes.ToListAsync();
        var pricingRules = await _db.PricingRules.Include(r => r.SpaceType).ToListAsync();
        return Ok(new { branches, spaceTypes, pricingRules });
    }

    [HttpGet("floorplan")]
    public async Task<IActionResult> GetFloorplan(
        [FromQuery] int branchId = 1,
        [FromQuery] int floorLevel = 1,
        [FromQuery] DateTime? startTime = null,
        [FromQuery] DateTime? endTime = null)
    {
        var start = startTime ?? DateTime.Now;
        var end = endTime ?? start.AddHours(2);

        var spaces = await _db.Spaces
            .Include(s => s.SpaceType)
            .Where(s => s.BranchId == branchId && s.FloorLevel == floorLevel && s.Status != "Inactive")
            .OrderBy(s => s.SpaceCode)
            .ToListAsync();

        var spaceIds = spaces.Select(s => s.SpaceId).ToList();

        var overlappingBookings = await _db.Bookings
            .Include(b => b.Member)
            .Where(b => spaceIds.Contains(b.SpaceId)
                        && (b.Status == "Confirmed" || b.Status == "CheckedIn" || b.Status == "Pending")
                        && b.StartTime < end && b.EndTime > start)
            .ToListAsync();

        var result = spaces.Select(s =>
        {
            var activeBk = overlappingBookings.FirstOrDefault(b => b.SpaceId == s.SpaceId);
            string liveStatus;
            if (s.Status == "Maintenance") liveStatus = "Maintenance";
            else if (activeBk == null) liveStatus = "Available";
            else if (activeBk.Status == "CheckedIn") liveStatus = "Occupied";
            else liveStatus = "Reserved";

            return new
            {
                s.SpaceId,
                s.SpaceCode,
                s.Name,
                s.BranchId,
                s.SpaceTypeId,
                spaceTypeCode = s.SpaceType.Code,
                spaceTypeNameVi = s.SpaceType.NameVi,
                spaceTypeNameEn = s.SpaceType.NameEn,
                colorHex = s.SpaceType.ColorHex,
                s.FloorLevel,
                s.Capacity,
                s.HourlyRate,
                s.PosX,
                s.PosY,
                s.Width,
                s.Height,
                s.Amenities,
                baseStatus = s.Status,
                liveStatus,
                currentBooking = activeBk == null ? null : new
                {
                    activeBk.BookingId,
                    activeBk.BookingCode,
                    activeBk.QrToken,
                    memberName = activeBk.Member.FullName,
                    activeBk.StartTime,
                    activeBk.EndTime,
                    activeBk.Status
                }
            };
        });

        return Ok(new { branchId, floorLevel, queryStart = start, queryEnd = end, spaces = result });
    }

    [HttpGet]
    public async Task<IActionResult> GetAll()
    {
        var spaces = await _db.Spaces
            .Include(s => s.SpaceType)
            .Include(s => s.Branch)
            .OrderBy(s => s.FloorLevel).ThenBy(s => s.SpaceCode)
            .Select(s => new
            {
                s.SpaceId, s.SpaceCode, s.Name, s.BranchId, branchName = s.Branch.Name,
                s.SpaceTypeId, spaceTypeName = s.SpaceType.NameVi, colorHex = s.SpaceType.ColorHex,
                s.FloorLevel, s.Capacity, s.HourlyRate, s.PosX, s.PosY, s.Width, s.Height, s.Amenities, s.Status
            })
            .ToListAsync();
        return Ok(spaces);
    }

    [Authorize]
    [HttpPost]
    public async Task<IActionResult> Create([FromBody] SpaceCreateUpdateRequest req)
    {
        if (await _db.Spaces.AnyAsync(s => s.SpaceCode == req.SpaceCode))
            return BadRequest(new { message = "Mã không gian đã tồn tại." });

        var space = new Space
        {
            SpaceCode = req.SpaceCode.Trim().ToUpperInvariant(),
            Name = req.Name.Trim(),
            BranchId = req.BranchId,
            SpaceTypeId = req.SpaceTypeId,
            FloorLevel = req.FloorLevel,
            Capacity = req.Capacity,
            HourlyRate = req.HourlyRate,
            PosX = req.PosX,
            PosY = req.PosY,
            Width = req.Width,
            Height = req.Height,
            Amenities = req.Amenities,
            Status = req.Status
        };
        _db.Spaces.Add(space);
        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("FloorplanUpdated", new { eventType = "SPACE_CREATED", spaceId = space.SpaceId });
        return Ok(space);
    }

    [Authorize]
    [HttpPut("{id:int}")]
    public async Task<IActionResult> Update(int id, [FromBody] SpaceCreateUpdateRequest req)
    {
        var space = await _db.Spaces.FindAsync(id);
        if (space == null) return NotFound();

        space.Name = req.Name.Trim();
        space.SpaceTypeId = req.SpaceTypeId;
        space.FloorLevel = req.FloorLevel;
        space.Capacity = req.Capacity;
        space.HourlyRate = req.HourlyRate;
        space.PosX = req.PosX;
        space.PosY = req.PosY;
        space.Width = req.Width;
        space.Height = req.Height;
        space.Amenities = req.Amenities;
        space.Status = req.Status;

        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("FloorplanUpdated", new { eventType = "SPACE_UPDATED", spaceId = space.SpaceId });
        return Ok(space);
    }

    [Authorize]
    [HttpPatch("{id:int}/status")]
    public async Task<IActionResult> ToggleStatus(int id, [FromBody] Dictionary<string, string> body)
    {
        var space = await _db.Spaces.FindAsync(id);
        if (space == null) return NotFound();
        if (body.TryGetValue("status", out var status))
        {
            space.Status = status;
            await _db.SaveChangesAsync();
            await _hub.Clients.All.SendAsync("FloorplanUpdated", new { eventType = "SPACE_STATUS", spaceId = space.SpaceId, status });
        }
        return Ok(space);
    }
}
