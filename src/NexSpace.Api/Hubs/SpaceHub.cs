using Microsoft.AspNetCore.SignalR;

namespace NexSpace.Api.Hubs;

public class SpaceHub : Hub
{
    public async Task NotifyFloorplanChanged(string eventType, object payload)
    {
        await Clients.All.SendAsync("FloorplanUpdated", new { eventType, payload, timestamp = DateTime.Now });
    }
}
