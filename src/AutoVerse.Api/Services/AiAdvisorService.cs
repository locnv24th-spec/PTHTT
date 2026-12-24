using System.Text;
using System.Text.Json;
using System.Text.RegularExpressions;
using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Data;
using AutoVerse.Api.DTOs;
using AutoVerse.Api.Models;

namespace AutoVerse.Api.Services;

public class AiAdvisorService
{
    private readonly AutoVerseDbContext _db;
    private readonly IHttpClientFactory _httpFactory;

    public AiAdvisorService(AutoVerseDbContext db, IHttpClientFactory httpFactory)
    {
        _db = db;
        _httpFactory = httpFactory;
    }

    public async Task<object> ChatAsync(AiChatRequest req, int? authCustomerId)
    {
        var msg = req.Message.Trim();
        var lower = msg.ToLowerInvariant();

        var models = await _db.VehicleModels
            .Include(m => m.Brand)
            .Include(m => m.Category)
            .Include(m => m.InventoryItems)
            .Where(m => m.IsActive)
            .ToListAsync();

        var promos = await _db.Promotions.Where(p => p.IsActive).ToListAsync();
        var settings = await _db.SystemSettings.ToDictionaryAsync(s => s.SettingKey, s => s.SettingValue);
        var elecPrice = decimal.TryParse(settings.GetValueOrDefault("ElectricityPricePerKwh", "3858"), out var ep) ? ep : 3858m;
        var petrolPrice = decimal.TryParse(settings.GetValueOrDefault("PetrolPricePerLiter", "22500"), out var pp) ? pp : 22500m;
        var bankRate = decimal.TryParse(settings.GetValueOrDefault("DefaultBankInterestRate", "8.5"), out var br) ? br : 8.5m;
        var geminiKey = settings.GetValueOrDefault("GeminiApiKey", "");

        // 1. Phân tích ngữ cảnh & lọc xe thông minh trực tiếp từ SQL Server
        string intent = "GENERAL_CONCIERGE";
        var matched = new List<VehicleModel>();

        // Phát hiện ngân sách (VD: "1 tỷ", "2 tỷ", "1.5 tỷ", "dưới 2 tỷ")
        decimal? maxBudgetVnd = null;
        var budgetMatch = Regex.Match(lower, @"(\d+(?:[.,]\d+)?)\s*(?:tỷ|ty|b)");
        if (budgetMatch.Success)
        {
            var rawVal = budgetMatch.Groups[1].Value.Replace(',', '.');
            if (decimal.TryParse(rawVal, System.Globalization.NumberStyles.Any, System.Globalization.CultureInfo.InvariantCulture, out var bil))
            {
                maxBudgetVnd = bil * 1_000_000_000m;
            }
        }

        bool askEv = lower.Contains("điện") || lower.Contains("dien") || lower.Contains("ev") || lower.Contains("pin") || lower.Contains("sạc");
        bool askIce = lower.Contains("xăng") || lower.Contains("xang") || lower.Contains("petrol") || lower.Contains("v8") || lower.Contains("turbo");
        bool askHybrid = lower.Contains("hybrid") || lower.Contains("phev") || lower.Contains("lai");
        bool askCompare = lower.Contains("so sánh") || lower.Contains("so sanh") || lower.Contains("tco") || lower.Contains("tiết kiệm") || lower.Contains("nên mua");
        bool askLoan = lower.Contains("trả góp") || lower.Contains("tra gop") || lower.Contains("vay") || lower.Contains("lãi suất");
        bool ask7Seat = lower.Contains("7 chỗ") || lower.Contains("7 cho") || lower.Contains("gia đình") || lower.Contains("gia dinh");
        bool askPromo = lower.Contains("khuyến mãi") || lower.Contains("khuyen mai") || lower.Contains("ưu đãi") || lower.Contains("trước bạ") || lower.Contains("voucher");
        bool askTestDrive = lower.Contains("lái thử") || lower.Contains("lai thu") || lower.Contains("showroom");
        bool askStock = lower.Contains("kho") || lower.Contains("vin") || lower.Contains("sẵn xe") || lower.Contains("còn xe");

        var query = models.AsEnumerable();
        if (maxBudgetVnd.HasValue) query = query.Where(m => m.BasePrice <= maxBudgetVnd.Value + 100_000_000m);
        if (ask7Seat) query = query.Where(m => m.Seats >= 7);
        if (askEv && !askIce && !askCompare) query = query.Where(m => m.FuelType == "EV");
        else if (askIce && !askEv && !askCompare) query = query.Where(m => m.FuelType == "Petrol");
        else if (askHybrid && !askCompare) query = query.Where(m => m.FuelType == "Hybrid");

        matched = query.OrderByDescending(m => m.IsFeatured).Take(3).ToList();
        if (matched.Count == 0) matched = models.OrderByDescending(m => m.IsFeatured).Take(3).ToList();

        // 2. Tạo câu trả lời AI chuyên sâu dựa trên dữ liệu sống
        string reply;
        if (askCompare || (askEv && askIce))
        {
            intent = "COMPARE_EV_VS_ICE_TCO";
            var evSample = models.FirstOrDefault(m => m.FuelType == "EV") ?? models.First();
            var iceSample = models.FirstOrDefault(m => m.FuelType == "Petrol") ?? models.Last();
            matched = new List<VehicleModel> { evSample, iceSample };

            // Tính TCO 5 năm (100.000 km = 20.000 km/năm)
            var evEnergy5y = (evSample.EnergyConsumptionKwhPer100Km ?? 16m) * 1000m * elecPrice;
            var iceFuel5y = (iceSample.FuelConsumptionLPer100Km ?? 9.5m) * 1000m * petrolPrice;
            var evTax = 0m;
            var iceTax = iceSample.BasePrice * 0.10m;
            var savings5y = (iceFuel5y + iceTax + 45_000_000m) - (evEnergy5y + evTax + 15_000_000m);

            reply =
                $"**Phân tích AI — So sánh Xe Điện (EV) vs Xe Xăng (ICE) sau 5 năm (100.000 km):**\n\n" +
                $"• **Xe Điện ({evSample.Name} — {evSample.BasePrice / 1e9m:0.00} tỷ):** Lệ phí trước bạ **0%**, tiền điện 5 năm chỉ ~**{evEnergy5y / 1e6m:0.0} triệu** (tính theo {elecPrice:N0}đ/kWh), bảo dưỡng tối giản (~15 triệu/5 năm), sạc siêu nhanh 10–80% trong {evSample.FastChargeMins} phút.\n" +
                $"• **Xe Xăng ({iceSample.Name} — {iceSample.BasePrice / 1e9m:0.00} tỷ):** Lệ phí trước bạ 10% (~{iceTax / 1e6m:0.0} triệu), tiền xăng 5 năm ~**{iceFuel5y / 1e6m:0.0} triệu** ({petrolPrice:N0}đ/lít), bảo dưỡng động cơ ~45 triệu. Ưu điểm: tiếp nhiên liệu 3 phút, cảm giác cơ khí thuần khiết.\n\n" +
                $"💡 **Kết luận AI:** Chọn **Xe Điện EV** giúp bạn tiết kiệm tổng cộng khoảng **{savings5y / 1e6m:0.0} triệu VNĐ trong 5 năm**. Nếu thường xuyên đi liên tỉnh xa nhưng vẫn muốn tiết kiệm trong phố, dòng **Hybrid PHEV (Aurelia Sovereign 450h+ — tầm 1.050 km)** là lựa chọn cân bằng hoàn hảo!";
        }
        else if (askLoan)
        {
            intent = "FINANCE_LOAN_ADVICE";
            var car = matched.First();
            var down = car.BasePrice * 0.20m;
            var loan = car.BasePrice * 0.80m;
            var r = (double)(bankRate / 100m / 12m);
            var n = 60;
            var monthly = (decimal)((double)loan * (r * Math.Pow(1 + r, n)) / (Math.Pow(1 + r, n) - 1));

            reply =
                $"**Tư vấn Trả góp Ngân hàng cho {car.Name} ({car.BasePrice / 1e9m:0.00} tỷ):**\n\n" +
                $"• **Trả trước tối thiểu 20%:** {down / 1e6m:N0} triệu VNĐ\n" +
                $"• **Số tiền vay (80%):** {loan / 1e6m:N0} triệu VNĐ trong **60 tháng (5 năm)**\n" +
                $"• **Lãi suất ưu đãi đối tác AutoVerse:** {bankRate}%/năm\n" +
                $"• **Ước tính góp hàng tháng:** ~**{monthly / 1e6m:0.1} triệu VNĐ/tháng**\n\n" +
                $"👉 Bạn có thể mở thẻ **Công cụ Tính Trả góp & TCO** hoặc bấm trực tiếp vào xe bên dưới để xem bảng lịch trả nợ chi tiết từng kỳ và đặt cọc giữ số VIN online!";
        }
        else if (askPromo)
        {
            intent = "PROMOTIONS_INQUIRY";
            var lines = promos.Select(p => $"• Mã **`{p.Code}`** ({p.ApplicableFuelType}): **{p.Title}** — {p.Description}");
            reply = $"**Các chương trình Ưu đãi AutoVerse đang áp dụng hôm nay:**\n\n" + string.Join("\n", lines) +
                    "\n\n✨ Đặc biệt: Tất cả dòng **Xe Điện thuần (EV)** đang hưởng **0% lệ phí trước bạ** và miễn phí sạc 1 năm tại mạng lưới Trạm Sạc Siêu nhanh AutoVerse 350kW!";
        }
        else if (askTestDrive)
        {
            intent = "TEST_DRIVE_BOOKING";
            reply =
                $"**Đặt lịch Lái thử Xe Xăng & Xe Điện tại AutoVerse Flagship:**\n\n" +
                $"• Showroom TP.HCM: **88 Đồng Khởi, Quận 1** & **368 Xa Lộ Hà Nội, Thủ Đức**\n" +
                $"• Showroom Hà Nội: **24 Tràng Tiền, Hoàn Kiếm**\n" +
                $"• Khi đặt lịch trên **Web** hoặc **Mobile App**, hệ thống sẽ cấp ngay **Mã QR Pass** đồng bộ thời gian thực với quầy lễ tân. Bấm vào bất kỳ mẫu xe nào bên dưới → chọn **Đặt lịch Lái thử**!";
        }
        else if (askStock)
        {
            intent = "INVENTORY_CHECK";
            var stockLines = models.Select(m =>
            {
                var ready = m.InventoryItems.Count(i => i.Status is "ShowroomDisplay" or "InStock");
                return $"• **{m.Name}** ({m.FuelType}): hiện còn **{ready} xe sẵn số VIN** giao ngay (Giá từ {m.BasePrice / 1e9m:0.00} tỷ)";
            });
            reply = "**Tình trạng Kho xe Thực tế theo Số khung VIN (Đồng bộ DMS):**\n\n" + string.Join("\n", stockLines);
        }
        else
        {
            intent = maxBudgetVnd.HasValue ? "BUDGET_RECOMMENDATION" : "VEHICLE_RECOMMENDATION";
            var intro = maxBudgetVnd.HasValue
                ? $"Dựa trên ngân sách khoảng **{maxBudgetVnd.Value / 1e9m:0.0} tỷ**, AutoVerse AI lọc ra các mẫu xe phù hợp nhất đang có sẵn tại Showroom:\n\n"
                : $"Chào bạn! Tôi là **AutoVerse AI Copilot** — trợ lý chuyên gia về Xe Điện (EV), Hybrid và Xe Xăng cao cấp. Dưới đây là những dòng xe nổi bật nhất hệ thống:\n\n";

            var recs = matched.Select(m =>
            {
                var ready = m.InventoryItems.Count(i => i.Status is "ShowroomDisplay" or "InStock");
                var spec = m.FuelType == "EV"
                    ? $"{m.Horsepower} HP • Tầm {m.RangeKm} km • Sạc nhanh {m.FastChargeMins}p"
                    : $"{m.Horsepower} HP • 0-100km/h {m.ZeroToHundredSec}s • {m.FuelConsumptionLPer100Km}L/100km";
                return $"• **{m.Name}** ({m.FuelType} | {m.Seats} chỗ) — **{m.BasePrice / 1e9m:0.00} tỷ** | {spec} *(Còn {ready} VIN sẵn giao)*";
            });

            reply = intro + string.Join("\n", recs) +
                    "\n\n💬 Bạn có thể hỏi tiếp: *\"So sánh chi phí nuôi xe điện vs xe xăng 5 năm\"*, *\"Tính trả góp xe X9\"*, hoặc *\"Khuyến mãi tháng này\"*!";
        }

        // 3. Nếu Admin có cấu hình GeminiApiKey thật -> gọi Gemini API kết hợp Live Catalog RAG!
        if (!string.IsNullOrWhiteSpace(geminiKey))
        {
            var llmReply = await TryCallGeminiAsync(geminiKey, msg, models, reply);
            if (!string.IsNullOrWhiteSpace(llmReply))
            {
                reply = llmReply;
            }
        }

        // 4. Lưu lịch sử hội thoại vào SQL Server (Đồng bộ giữa Web & Mobile App!)
        var customerId = authCustomerId ?? req.CustomerId;
        var convo = new AiConversation
        {
            SessionId = string.IsNullOrWhiteSpace(req.SessionId) ? Guid.NewGuid().ToString("N")[..12] : req.SessionId,
            CustomerId = customerId,
            Channel = req.Channel == "MobileApp" ? "MobileApp" : "Web",
            UserMessage = msg,
            AiResponse = reply,
            DetectedIntent = intent,
            RecommendedModelCodes = string.Join(",", matched.Select(m => m.ModelCode)),
            CreatedAt = DateTime.Now
        };
        _db.AiConversations.Add(convo);
        await _db.SaveChangesAsync();

        return new
        {
            convo.ConversationId,
            convo.SessionId,
            convo.Channel,
            convo.DetectedIntent,
            reply,
            createdAt = convo.CreatedAt,
            recommendedVehicles = matched.Select(m => new
            {
                m.ModelId,
                m.ModelCode,
                m.Name,
                m.FuelType,
                m.BasePrice,
                m.Horsepower,
                m.RangeKm,
                m.Seats,
                m.ImageUrl,
                availableCount = m.InventoryItems.Count(i => i.Status is "ShowroomDisplay" or "InStock")
            })
        };
    }

    private async Task<string?> TryCallGeminiAsync(string apiKey, string userMsg, List<VehicleModel> models, string fallbackSummary)
    {
        try
        {
            var catalogSummary = string.Join("; ", models.Select(m =>
                $"{m.Name} ({m.FuelType}, {m.BasePrice / 1e9m:0.00} tỷ, {m.Horsepower}HP, {m.Seats} chỗ, tầm {m.RangeKm}km)"));

            var prompt =
                $"Bạn là AutoVerse AI Copilot chuyên gia tư vấn bán xe xăng & xe điện sang trọng bằng tiếng Việt. " +
                $"Danh mục xe thực tế hiện có: {catalogSummary}. " +
                $"Thông tin tham khảo: {fallbackSummary}. " +
                $"Hãy trả lời ngắn gọn, sang trọng, thuyết phục câu hỏi của khách: \"{userMsg}\"";

            var client = _httpFactory.CreateClient();
            client.Timeout = TimeSpan.FromSeconds(12);
            var url = $"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={apiKey}";
            var payload = new
            {
                contents = new[] { new { parts = new[] { new { text = prompt } } } }
            };
            var res = await client.PostAsync(url, new StringContent(JsonSerializer.Serialize(payload), Encoding.UTF8, "application/json"));
            if (!res.IsSuccessStatusCode) return null;

            using var doc = JsonDocument.Parse(await res.Content.ReadAsStringAsync());
            return doc.RootElement
                .GetProperty("candidates")[0]
                .GetProperty("content")
                .GetProperty("parts")[0]
                .GetProperty("text")
                .GetString();
        }
        catch
        {
            return null;
        }
    }

    // ==================== AI EXECUTIVE MANAGEMENT COPILOT (HỖ TRỢ QUẢN TRỊ & ĐIỀU HÀNH DOANH NGHIỆP) ====================
    public async Task<object> ExecutiveChatAsync(string question, string actorName, string actorRole)
    {
        var q = question.Trim();
        var lower = q.ToLowerInvariant();

        var orders = await _db.VehicleOrders.Include(o => o.Inventory).ThenInclude(i => i.Model).Where(o => o.Status != "Cancelled").ToListAsync();
        var inventory = await _db.VehicleInventory.Include(i => i.Model).ToListAsync();
        var leads = await _db.SalesLeads.Include(l => l.InterestedModel).Include(l => l.AssignedSales).Where(l => l.Stage != "Won" && l.Stage != "Lost").OrderByDescending(l => l.PriorityScore).ToListAsync();
        var queue = await _db.PriorityWorkQueue.Include(w => w.AssignedEmployee).Where(w => w.Status != "Completed").OrderByDescending(w => w.PriorityScore).ToListAsync();
        var lowParts = await _db.PartsInventory.Where(p => p.StockQuantity <= p.LowStockThreshold).ToListAsync();
        var insights = await _db.AiManagementInsights.Where(i => i.Status == "Active").OrderByDescending(i => i.EstimatedImpactVnd).ToListAsync();
        var settings = await _db.SystemSettings.ToDictionaryAsync(s => s.SettingKey, s => s.SettingValue);
        var geminiKey = settings.GetValueOrDefault("GeminiApiKey", "");

        var totalRev = orders.Sum(o => o.TotalOnRoadPrice);
        var grossProfit = orders.Sum(o => Math.Max(0, o.TotalOnRoadPrice - o.Inventory.CostPrice - o.RegistrationTax));
        var readyVins = inventory.Count(i => i.Status is "ShowroomDisplay" or "InStock");
        var p1Tasks = queue.Count(w => w.PriorityTier == "P1_CRITICAL");

        string reply;
        if (lower.Contains("ưu tiên") || lower.Contains("sla") || lower.Contains("khẩn") || lower.Contains("lead") || lower.Contains("gọi"))
        {
            var topLeads = leads.Take(3).Select(l =>
                $"• **[{l.PriorityTier} — {l.PriorityScore}/100đ] {l.FullName}** ({l.LeadCode}): Quan tâm **{l.InterestedModel?.Name ?? "Flagship"}**, ngân sách **{(l.BudgetMax ?? 0) / 1e9m:0.00} Tỷ**, phụ trách: **{l.AssignedSales?.FullName ?? "Chờ Auto-Assign"}** — *{l.AutoPriorityReason}*");
            reply =
                $"**Báo cáo AI Điều hành — Danh sách Hồ sơ Auto-Ưu tiên Cao nhất hiện tại ({p1Tasks} tác vụ P1_CRITICAL):**\n\n" +
                string.Join("\n", topLeads) +
                $"\n\n**Khuyến nghị Hành động:** Hệ thống đang có **{queue.Count} nhiệm vụ mở** trong Hàng đợi SLA. Bạn có thể bấm **\"Chạy Auto-Ưu tiên & Phân bổ\"** ở tab *Auto-Ưu tiên & AI Ops* để tự động leo thang các hồ sơ sắp chạm hạn SLA 15 phút.";
        }
        else if (lower.Contains("kho") || lower.Contains("vin") || lower.Contains("tồn") || lower.Contains("phụ tùng"))
        {
            var byFuel = inventory.Where(i => i.Status is "ShowroomDisplay" or "InStock")
                .GroupBy(i => i.Model.FuelType)
                .Select(g => $"• **{g.Key}**: {g.Count()} VIN sẵn giao (Tổng giá trị vốn: **{g.Sum(x => x.CostPrice) / 1e9m:0.00} Tỷ**, biên gộp dự kiến: **+{g.Sum(x => x.SellingPrice - x.CostPrice) / 1e9m:0.00} Tỷ**)");
            var partAlert = lowParts.Count == 0
                ? "• Kho phụ tùng 5S ổn định 100%, không có mã vật tư dưới ngưỡng."
                : $"• **Cảnh báo Phụ tùng ({lowParts.Count} mã thiếu):** {string.Join(", ", lowParts.Select(p => $"{p.Name} (còn {p.StockQuantity}/{p.LowStockThreshold})"))} — nên bấm **Thực thi AI Bổ sung Kho** ngay.";
            reply =
                $"**Phân tích AI Quản trị Tồn kho VIN & Vật tư 5S ({readyVins}/{inventory.Count} xe sẵn giao):**\n\n" +
                string.Join("\n", byFuel) + "\n" + partAlert;
        }
        else if (lower.Contains("nhân sự") || lower.Contains("kpi") || lower.Contains("hoa hồng") || lower.Contains("sales"))
        {
            var emps = await _db.Employees.Include(e => e.Role).Where(e => e.IsActive).ToListAsync();
            var lines = emps.Where(e => e.Role.Code is "DIRECTOR" or "SALES").Select(e =>
            {
                var sold = orders.Where(o => o.SalesEmployeeId == e.EmployeeId).ToList();
                var vol = sold.Sum(o => o.TotalOnRoadPrice);
                var openW = queue.Count(w => w.AssignedEmployeeId == e.EmployeeId);
                var pct = e.SalesTargetMonthly > 0 ? Math.Round(vol * 100m / e.SalesTargetMonthly, 1) : 100m;
                return $"• **{e.FullName}** ({e.Role.Name}): Doanh số **{vol / 1e9m:0.00} Tỷ** (Đạt **{pct}% KPI**), Hoa hồng **{sold.Sum(x => x.SalesCommissionAmount):N0}đ**, đang giữ **{openW} tác vụ SLA**";
            });
            reply = "**Đánh giá Hiệu suất Nhân sự & Cân bằng Tải Auto-Dispatch:**\n\n" + string.Join("\n", lines);
        }
        else
        {
            reply =
                $"**Bản tin Điều hành Toàn cảnh từ AutoVerse AI Management ({actorName} — {actorRole}):**\n\n" +
                $"• **Doanh thu Lũy kế:** **{totalRev / 1e9m:0.00} Tỷ VNĐ** | **Lợi nhuận gộp:** **+{grossProfit / 1e9m:0.00} Tỷ VNĐ**\n" +
                $"• **Năng lực Kho VIN:** **{readyVins} xe sẵn số VIN** trên 8 dòng xe (EV, Hybrid PHEV, Petrol V6/V8)\n" +
                $"• **Hàng đợi Auto-Ưu tiên:** **{queue.Count} nhiệm vụ đang mở** (trong đó **{p1Tasks} nhiệm vụ P1_CRITICAL** cam kết SLA 15 phút)\n" +
                $"• **Đề xuất Chiến lược AI chờ duyệt:** **{insights.Count} chỉ thị tự động** (ước tính tác động doanh thu **{(insights.Sum(i => i.EstimatedImpactVnd) / 1e9m):0.00} Tỷ VNĐ**)\n\n" +
                $"Bạn có thể hỏi sâu hơn: *\"Hồ sơ VIP nào cần ưu tiên gọi ngay?\"*, *\"Phân tích vốn tồn kho VIN & phụ tùng\"*, hoặc *\"Đánh giá KPI & cân bằng tải nhân sự Sales\"*.";
        }

        if (!string.IsNullOrWhiteSpace(geminiKey))
        {
            var llm = await TryCallGeminiAsync(geminiKey, $"[Vai trò quản lý: {actorRole}] {q}", await _db.VehicleModels.ToListAsync(), reply);
            if (!string.IsNullOrWhiteSpace(llm)) reply = llm;
        }

        _db.AiConversations.Add(new AiConversation
        {
            SessionId = "exec-erp",
            Channel = "ExecutiveERP",
            UserMessage = $"[{actorRole}] {q}",
            AiResponse = reply,
            DetectedIntent = "EXECUTIVE_MANAGEMENT_COPILOT",
            CreatedAt = DateTime.Now
        });
        await _db.SaveChangesAsync();

        return new
        {
            reply,
            summaryMetrics = new { totalRev, grossProfit, readyVins, openQueue = queue.Count, p1Tasks, activeInsights = insights.Count },
            createdAt = DateTime.Now
        };
    }
}
