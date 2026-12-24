using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.SignalR;
using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Data;
using AutoVerse.Api.DTOs;
using AutoVerse.Api.Hubs;
using AutoVerse.Api.Models;
using AutoVerse.Api.Services;

namespace AutoVerse.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class VehiclesController : ControllerBase
{
    private readonly AutoVerseDbContext _db;
    private readonly IHubContext<AutoVerseHub> _hub;
    private readonly AutonomousOpsService _ops;

    public VehiclesController(AutoVerseDbContext db, IHubContext<AutoVerseHub> hub, AutonomousOpsService ops)
    {
        _db = db;
        _hub = hub;
        _ops = ops;
    }

    [HttpGet("meta")]
    public async Task<IActionResult> GetMeta()
    {
        var brands = await _db.Brands.ToListAsync();
        var categories = await _db.VehicleCategories.ToListAsync();
        var showrooms = await _db.Showrooms.Where(s => s.IsActive).ToListAsync();
        var promotions = await _db.Promotions.Where(p => p.IsActive).ToListAsync();
        return Ok(new { brands, categories, showrooms, promotions });
    }

    [HttpGet("models")]
    public async Task<IActionResult> GetModels([FromQuery] string? fuelType = null, [FromQuery] string? search = null)
    {
        var q = _db.VehicleModels
            .Include(m => m.Brand)
            .Include(m => m.Category)
            .Include(m => m.TrimOptions)
            .Include(m => m.InventoryItems).ThenInclude(i => i.Showroom)
            .Where(m => m.IsActive)
            .AsQueryable();

        if (!string.IsNullOrWhiteSpace(fuelType) && fuelType != "All")
            q = q.Where(m => m.FuelType == fuelType);

        if (!string.IsNullOrWhiteSpace(search))
        {
            var term = search.Trim().ToLowerInvariant();
            q = q.Where(m => m.Name.ToLower().Contains(term) || m.Brand.Name.ToLower().Contains(term) || m.ModelCode.ToLower().Contains(term));
        }

        var list = await q.OrderByDescending(m => m.IsFeatured).ThenBy(m => m.BasePrice)
            .Select(m => new
            {
                m.ModelId, m.ModelCode, m.Name, m.FuelType, m.BasePrice,
                m.Horsepower, m.TorqueNm, m.ZeroToHundredSec, m.RangeKm,
                m.BatteryKwh, m.FastChargeMins, m.FuelConsumptionLPer100Km, m.EnergyConsumptionKwhPer100Km,
                m.Seats, m.Drivetrain, m.Transmission, m.WarrantyYears,
                m.ImageUrl, m.HeroTagline, m.Description, m.IsFeatured,
                brand = new { m.Brand.BrandId, m.Brand.Name, m.Brand.Country, m.Brand.Segment },
                category = new { m.Category.CategoryId, m.Category.NameVi, m.Category.NameEn },
                trimOptions = m.TrimOptions.Select(t => new { t.TrimOptionId, t.OptionType, t.OptionName, t.ColorHex, t.PriceDelta }),
                availableVins = m.InventoryItems
                    .Where(i => i.Status == "ShowroomDisplay" || i.Status == "InStock")
                    .OrderBy(i => i.ArrivedDate)
                    .ThenByDescending(i => i.BatterySoHPercent ?? 100m)
                    .Select(i => new { i.InventoryId, i.VinNumber, i.ExteriorColor, i.InteriorTrim, i.SellingPrice, i.Status, i.BatterySoHPercent, showroomName = i.Showroom.Name, showroomCity = i.Showroom.City }),
                availableCount = m.InventoryItems.Count(i => i.Status == "ShowroomDisplay" || i.Status == "InStock"),
                autoRecommendationScore = (m.IsFeatured ? 30 : 12)
                    + (m.FuelType == "EV" ? 22 : m.FuelType == "Hybrid" ? 18 : 14)
                    + (m.InventoryItems.Count(i => i.Status == "ShowroomDisplay" || i.Status == "InStock") * 12)
            })
            .ToListAsync();

        return Ok(list);
    }

    // Công cụ so sánh TCO 5 năm (Total Cost of Ownership): Xe Điện vs Xe Xăng + Tính Trả góp
    [HttpGet("tco-compare")]
    public async Task<IActionResult> CompareTco([FromQuery] int modelAId = 1, [FromQuery] int modelBId = 6, [FromQuery] int annualKm = 20000, [FromQuery] int years = 5)
    {
        var settings = await _db.SystemSettings.ToDictionaryAsync(s => s.SettingKey, s => s.SettingValue);
        var elecPrice = decimal.TryParse(settings.GetValueOrDefault("ElectricityPricePerKwh", "3858"), out var ep) ? ep : 3858m;
        var petrolPrice = decimal.TryParse(settings.GetValueOrDefault("PetrolPricePerLiter", "22500"), out var pp) ? pp : 22500m;
        var evTaxPct = decimal.TryParse(settings.GetValueOrDefault("EvRegistrationTaxPercent", "0"), out var et) ? et : 0m;
        var iceTaxPct = decimal.TryParse(settings.GetValueOrDefault("IceRegistrationTaxPercent", "10"), out var it) ? it : 10m;

        var models = await _db.VehicleModels.Where(m => m.ModelId == modelAId || m.ModelId == modelBId).ToListAsync();
        object CalcFor(VehicleModel m)
        {
            var totalKm = annualKm * years;
            var regTax = Math.Round(m.BasePrice * (m.FuelType == "EV" ? evTaxPct : iceTaxPct) / 100m, 0);
            decimal energyCost;
            if (m.FuelType == "EV")
                energyCost = Math.Round((totalKm / 100m) * (m.EnergyConsumptionKwhPer100Km ?? 16m) * elecPrice, 0);
            else if (m.FuelType == "Hybrid")
                energyCost = Math.Round((totalKm / 100m) * (((m.FuelConsumptionLPer100Km ?? 4m) * petrolPrice * 0.6m) + ((m.EnergyConsumptionKwhPer100Km ?? 12m) * elecPrice * 0.4m)), 0);
            else
                energyCost = Math.Round((totalKm / 100m) * (m.FuelConsumptionLPer100Km ?? 9.5m) * petrolPrice, 0);

            var maintPerYear = m.FuelType == "EV" ? 3_000_000m : (m.FuelType == "Hybrid" ? 6_500_000m : 9_500_000m);
            var totalMaint = maintPerYear * years;
            var totalTco = m.BasePrice + regTax + energyCost + totalMaint;
            var costPerKm = totalKm > 0 ? Math.Round((energyCost + totalMaint) / totalKm, 0) : 0;

            return new
            {
                m.ModelId, m.Name, m.FuelType, m.BasePrice,
                registrationTax = regTax,
                energyCost,
                maintenanceCost = totalMaint,
                totalTco,
                runningCostPerKm = costPerKm
            };
        }

        return Ok(new
        {
            annualKm, years, elecPrice, petrolPrice,
            comparison = models.Select(CalcFor).ToList()
        });
    }

    // Lịch trả góp ngân hàng chi tiết từng năm (Amortization Schedule)
    [HttpGet("loan-schedule")]
    public IActionResult GetLoanSchedule(
        [FromQuery] decimal price = 1890000000,
        [FromQuery] decimal downPaymentPercent = 20,
        [FromQuery] int termMonths = 60,
        [FromQuery] decimal annualRate = 8.5m)
    {
        var downPayment = Math.Round(price * Math.Clamp(downPaymentPercent, 10m, 80m) / 100m, 0);
        var principal = Math.Max(0, price - downPayment);
        var r = (double)(annualRate / 100m / 12m);
        var monthlyPayment = termMonths > 0 && r > 0
            ? Math.Round((decimal)((double)principal * (r * Math.Pow(1 + r, termMonths)) / (Math.Pow(1 + r, termMonths) - 1)), 0)
            : 0m;

        decimal balance = principal;
        decimal totalInterest = 0;
        var yearlySchedule = new List<object>();

        int totalYears = (int)Math.Ceiling(termMonths / 12.0);
        for (int yr = 1; yr <= totalYears; yr++)
        {
            decimal yrPrincipal = 0, yrInterest = 0;
            int monthsThisYear = Math.Min(12, termMonths - (yr - 1) * 12);
            for (int m = 0; m < monthsThisYear; m++)
            {
                var interestM = Math.Round(balance * (decimal)r, 0);
                var principalM = Math.Min(balance, monthlyPayment - interestM);
                yrInterest += interestM;
                yrPrincipal += principalM;
                balance = Math.Max(0, balance - principalM);
                totalInterest += interestM;
            }
            yearlySchedule.Add(new
            {
                year = $"Năm {yr}",
                principalPaid = yrPrincipal,
                interestPaid = yrInterest,
                remainingBalance = balance
            });
        }

        return Ok(new
        {
            price, downPaymentPercent, downPayment, principal, termMonths, annualRate,
            monthlyPayment,
            totalInterest,
            totalPayable = downPayment + principal + totalInterest,
            yearlySchedule
        });
    }

    // Thêm mẫu xe mới vào Showroom (ERP Admin)
    [Authorize]
    [HttpPost("models")]
    public async Task<IActionResult> CreateModel([FromBody] VehicleModel req)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "VEHICLES_CAT", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var code = req.ModelCode.Trim().ToUpperInvariant();
        if (await _db.VehicleModels.AnyAsync(m => m.ModelCode == code))
            return BadRequest(new { message = "Mã dòng xe đã tồn tại." });
        req.ModelCode = code;
        req.IsActive = true;
        if (string.IsNullOrWhiteSpace(req.ImageUrl))
            req.ImageUrl = req.FuelType == "EV" ? "/images/ev-suv.jpg" : "/images/ice-suv.jpg";
        _db.VehicleModels.Add(req);
        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "MODEL_ADDED", sourcePlatform = "ERP", payload = new { req.ModelCode, req.Name } });
        return Ok(req);
    }

    // Kho xe theo số VIN (DMS Inventory)
    [Authorize]
    [HttpGet("inventory")]
    public async Task<IActionResult> GetInventory([FromQuery] string? status = null)
    {
        var q = _db.VehicleInventory
            .Include(i => i.Model).ThenInclude(m => m.Brand)
            .Include(i => i.Showroom)
            .AsQueryable();

        if (!string.IsNullOrWhiteSpace(status) && status != "All")
            q = q.Where(i => i.Status == status);

        var list = await q.OrderByDescending(i => i.InventoryId)
            .Select(i => new
            {
                i.InventoryId, i.VinNumber, i.ExteriorColor, i.InteriorTrim, i.ManufactureYear,
                i.CostPrice, i.SellingPrice, margin = i.SellingPrice - i.CostPrice,
                i.Status, i.OdometerKm, i.BatterySoHPercent, i.ArrivedDate,
                modelName = i.Model.Name, fuelType = i.Model.FuelType, brandName = i.Model.Brand.Name,
                showroomName = i.Showroom.Name, showroomCity = i.Showroom.City
            })
            .ToListAsync();
        return Ok(list);
    }

    [Authorize]
    [HttpPost("inventory")]
    public async Task<IActionResult> AddInventoryVin([FromBody] AddInventoryVinRequest req)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "VIN_INVENTORY", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var vin = req.VinNumber.Trim().ToUpperInvariant();
        if (await _db.VehicleInventory.AnyAsync(i => i.VinNumber == vin))
            return BadRequest(new { message = "Số khung VIN này đã tồn tại trong kho." });

        var item = new VehicleInventoryItem
        {
            VinNumber = vin,
            ModelId = req.ModelId,
            ShowroomId = req.ShowroomId,
            ExteriorColor = req.ExteriorColor.Trim(),
            InteriorTrim = req.InteriorTrim.Trim(),
            ManufactureYear = req.ManufactureYear,
            CostPrice = req.CostPrice,
            SellingPrice = req.SellingPrice,
            Status = string.IsNullOrWhiteSpace(req.Status) ? "InStock" : req.Status,
            BatterySoHPercent = 100.0m,
            ArrivedDate = DateTime.Today
        };
        _db.VehicleInventory.Add(item);
        await _db.SaveChangesAsync();
        await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "VIN_ADDED", sourcePlatform = "ERP", payload = new { item.VinNumber } });
        return Ok(item);
    }

    [Authorize]
    [HttpPatch("inventory/{id:int}/status")]
    public async Task<IActionResult> UpdateVinStatus(int id, [FromBody] Dictionary<string, string> body)
    {
        var perm = await _ops.CheckStaffPermissionAsync(User, "VIN_INVENTORY", requireEdit: true);
        if (!perm.Allowed) return StatusCode(403, new { message = perm.DenyReason });

        var item = await _db.VehicleInventory.FindAsync(id);
        if (item == null) return NotFound();
        if (body.TryGetValue("status", out var st))
        {
            item.Status = st;
            await _db.SaveChangesAsync();
            await _hub.Clients.All.SendAsync("DataSynced", new { eventType = "VIN_STATUS_CHANGED", sourcePlatform = "ERP", payload = new { item.VinNumber, st } });
        }
        return Ok(item);
    }
}
