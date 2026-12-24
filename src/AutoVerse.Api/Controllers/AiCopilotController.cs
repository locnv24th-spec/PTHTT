using System.Security.Claims;
using Microsoft.AspNetCore.Authorization;
using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Data;
using AutoVerse.Api.DTOs;
using AutoVerse.Api.Services;

namespace AutoVerse.Api.Controllers;

[ApiController]
[Route("api/[controller]")]
public class AiCopilotController : ControllerBase
{
    private readonly AiAdvisorService _ai;
    private readonly AutoVerseDbContext _db;
    private readonly AutonomousOpsService _ops;

    public AiCopilotController(AiAdvisorService ai, AutoVerseDbContext db, AutonomousOpsService ops)
    {
        _ai = ai;
        _db = db;
        _ops = ops;
    }

    [Authorize]
    [HttpPost("executive-chat")]
    public async Task<IActionResult> ExecutiveChat([FromBody] ExecutiveAiChatRequest req)
    {
        if (string.IsNullOrWhiteSpace(req.Message))
            return BadRequest(new { message = "Vui lòng nhập nội dung cần AI Quản trị phân tích." });

        var check = await _ops.CheckStaffPermissionAsync(User, "BI_DASHBOARD", requireEdit: false);
        var actorName = check.Actor?.FullName ?? "Ban Điều Hành";
        var actorRole = check.Actor?.Role.Name ?? "Executive";

        var result = await _ai.ExecutiveChatAsync(req.Message, actorName, actorRole);
        return Ok(result);
    }

    [HttpPost("chat")]
    public async Task<IActionResult> Chat([FromBody] AiChatRequest req)
    {
        if (string.IsNullOrWhiteSpace(req.Message))
            return BadRequest(new { message = "Vui lòng nhập câu hỏi cần tư vấn." });

        int? authCustomerId = null;
        if (User.Identity?.IsAuthenticated == true && User.FindFirstValue("account_type") == "customer")
        {
            authCustomerId = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
        }

        var result = await _ai.ChatAsync(req, authCustomerId);
        return Ok(result);
    }

    [HttpGet("history")]
    public async Task<IActionResult> GetHistory([FromQuery] string? sessionId = null)
    {
        var q = _db.AiConversations.AsQueryable();
        if (User.Identity?.IsAuthenticated == true && User.FindFirstValue("account_type") == "customer")
        {
            var cid = int.Parse(User.FindFirstValue(ClaimTypes.NameIdentifier)!);
            q = q.Where(x => x.CustomerId == cid || (sessionId != null && x.SessionId == sessionId));
        }
        else if (!string.IsNullOrWhiteSpace(sessionId))
        {
            q = q.Where(x => x.SessionId == sessionId);
        }

        var list = await q.OrderByDescending(x => x.CreatedAt).Take(20).ToListAsync();
        list.Reverse();
        return Ok(list);
    }

    [Authorize]
    [HttpGet("analytics")]
    public async Task<IActionResult> GetAiAnalytics()
    {
        var all = await _db.AiConversations.Include(c => c.Customer).OrderByDescending(c => c.CreatedAt).Take(50).ToListAsync();
        var byIntent = all.GroupBy(x => x.DetectedIntent ?? "OTHER")
            .Select(g => new { intent = g.Key, count = g.Count() })
            .OrderByDescending(x => x.count).ToList();
        var byChannel = all.GroupBy(x => x.Channel)
            .Select(g => new { channel = g.Key, count = g.Count() }).ToList();

        return Ok(new
        {
            totalConversations = all.Count,
            byIntent,
            byChannel,
            recentLogs = all.Select(x => new
            {
                x.ConversationId, x.Channel, x.DetectedIntent, x.UserMessage, x.AiResponse,
                x.RecommendedModelCodes, x.CreatedAt,
                customerName = x.Customer != null ? x.Customer.FullName : "Khách vãng lai"
            })
        });
    }
}
