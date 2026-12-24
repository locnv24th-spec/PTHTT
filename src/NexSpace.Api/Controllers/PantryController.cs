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
[Authorize]
public class PantryController : ControllerBase
{
    private readonly NexSpaceDbContext _db;
    private readonly BookingPricingService _pricing;

    public PantryController(NexSpaceDbContext db, BookingPricingService pricing)
    {
        _db = db;
        _pricing = pricing;
    }

    [HttpGet("items")]
    public async Task<IActionResult> GetItems()
    {
        var items = await _db.PantryItems
            .Where(i => i.IsActive)
            .OrderBy(i => i.Category).ThenBy(i => i.Name)
            .Select(i => new
            {
                i.ItemId, i.ItemCode, i.Name, i.Category, i.UnitPrice,
                i.StockQuantity, i.LowStockThreshold, i.ImageEmoji,
                isLowStock = i.StockQuantity <= i.LowStockThreshold
            })
            .ToListAsync();
        return Ok(items);
    }

    [HttpPost("items")]
    public async Task<IActionResult> CreateItem([FromBody] PantryItemCreateRequest req)
    {
        var item = new PantryItem
        {
            ItemCode = req.ItemCode.Trim().ToUpperInvariant(),
            Name = req.Name.Trim(),
            Category = req.Category,
            UnitPrice = req.UnitPrice,
            StockQuantity = req.StockQuantity,
            LowStockThreshold = req.LowStockThreshold,
            ImageEmoji = string.IsNullOrWhiteSpace(req.ImageEmoji) ? "☕" : req.ImageEmoji,
            IsActive = true
        };
        _db.PantryItems.Add(item);
        await _db.SaveChangesAsync();
        return Ok(item);
    }

    [HttpPatch("items/{id:int}/restock")]
    public async Task<IActionResult> Restock(int id, [FromBody] Dictionary<string, int> body)
    {
        var item = await _db.PantryItems.FindAsync(id);
        if (item == null) return NotFound();
        if (body.TryGetValue("addQuantity", out var qty) && qty > 0)
        {
            item.StockQuantity += qty;
            await _db.SaveChangesAsync();
        }
        return Ok(item);
    }

    [HttpPost("checkout")]
    public async Task<IActionResult> Checkout([FromBody] PantryCheckoutRequest req)
    {
        if (req.Items == null || req.Items.Count == 0)
            return BadRequest(new { message = "Giỏ hàng trống." });

        var staffId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        var itemIds = req.Items.Select(x => x.ItemId).ToList();
        var dbItems = await _db.PantryItems.Where(x => itemIds.Contains(x.ItemId)).ToDictionaryAsync(x => x.ItemId);

        decimal subTotal = 0;
        var lines = new List<PantryOrderItem>();

        foreach (var line in req.Items.Where(x => x.Quantity > 0))
        {
            if (!dbItems.TryGetValue(line.ItemId, out var dbItem))
                return BadRequest(new { message = $"Không tìm thấy món ID {line.ItemId}" });
            if (dbItem.StockQuantity < line.Quantity)
                return BadRequest(new { message = $"Món '{dbItem.Name}' chỉ còn {dbItem.StockQuantity} trong kho." });

            dbItem.StockQuantity -= line.Quantity;
            var lineTotal = dbItem.UnitPrice * line.Quantity;
            subTotal += lineTotal;
            lines.Add(new PantryOrderItem
            {
                ItemId = dbItem.ItemId,
                Quantity = line.Quantity,
                UnitPriceSnapshot = dbItem.UnitPrice,
                LineTotal = lineTotal
            });
        }

        Member? member = null;
        decimal discount = 0;
        if (req.MemberId.HasValue)
        {
            member = await _db.Members.Include(m => m.Tier).FirstOrDefaultAsync(m => m.MemberId == req.MemberId.Value);
            if (member != null)
            {
                discount = Math.Round(subTotal * member.Tier.DiscountPercent / 100m, 0);
            }
        }

        var total = Math.Max(0, subTotal - discount);
        var seq = (await _db.PantryOrders.CountAsync()) + 1;
        var order = new PantryOrder
        {
            OrderCode = $"POS-{DateTime.Now:yyyy}-{seq:000}",
            MemberId = member?.MemberId,
            StaffId = staffId,
            BookingId = req.BookingId,
            OrderDate = DateTime.Now,
            SubTotal = subTotal,
            DiscountAmount = discount,
            TotalAmount = total,
            PaymentMethod = string.IsNullOrWhiteSpace(req.PaymentMethod) ? "QR_Transfer" : req.PaymentMethod,
            Items = lines
        };

        _db.PantryOrders.Add(order);
        if (member != null)
        {
            await _pricing.AwardPointsAndUpgradeTierAsync(member, total);
        }
        await _db.SaveChangesAsync();

        return Ok(new
        {
            order.OrderId,
            order.OrderCode,
            order.SubTotal,
            order.DiscountAmount,
            order.TotalAmount,
            message = $"Thanh toán thành công hóa đơn {order.OrderCode}!"
        });
    }

    [HttpGet("orders")]
    public async Task<IActionResult> GetOrders()
    {
        var orders = await _db.PantryOrders
            .Include(o => o.Member)
            .Include(o => o.Staff)
            .Include(o => o.Items).ThenInclude(i => i.Item)
            .OrderByDescending(o => o.OrderDate)
            .Take(30)
            .Select(o => new
            {
                o.OrderId,
                o.OrderCode,
                o.OrderDate,
                memberName = o.Member != null ? o.Member.FullName : "Khách vãng lai",
                staffName = o.Staff.FullName,
                o.SubTotal,
                o.DiscountAmount,
                o.TotalAmount,
                o.PaymentMethod,
                items = o.Items.Select(i => new { i.Item.Name, i.Quantity, i.LineTotal })
            })
            .ToListAsync();
        return Ok(orders);
    }
}
