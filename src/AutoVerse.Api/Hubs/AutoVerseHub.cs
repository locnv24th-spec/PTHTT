using Microsoft.AspNetCore.SignalR;

namespace AutoVerse.Api.Hubs;

/// <summary>
/// Hub đồng bộ thời gian thực (WebSocket SignalR) giữa Web Showroom, Mobile App và Cổng ERP Doanh nghiệp.
/// </summary>
public class AutoVerseHub : Hub
{
    public async Task BroadcastSync(string eventType, string sourcePlatform, object payload)
    {
        await Clients.All.SendAsync("DataSynced", new
        {
            eventType,
            sourcePlatform,
            payload,
            timestamp = DateTime.Now
        });
    }
}
