using Microsoft.EntityFrameworkCore;
using AutoVerse.Api.Models;

namespace AutoVerse.Api.Data;

public class AutoVerseDbContext : DbContext
{
    public AutoVerseDbContext(DbContextOptions<AutoVerseDbContext> options) : base(options) { }

    public DbSet<Showroom> Showrooms => Set<Showroom>();
    public DbSet<Department> Departments => Set<Department>();
    public DbSet<Role> Roles => Set<Role>();
    public DbSet<Feature> Features => Set<Feature>();
    public DbSet<RolePermission> RolePermissions => Set<RolePermission>();
    public DbSet<Employee> Employees => Set<Employee>();
    public DbSet<Attendance> Attendances => Set<Attendance>();
    public DbSet<Brand> Brands => Set<Brand>();
    public DbSet<VehicleCategory> VehicleCategories => Set<VehicleCategory>();
    public DbSet<VehicleModel> VehicleModels => Set<VehicleModel>();
    public DbSet<VehicleTrimOption> VehicleTrimsAndColors => Set<VehicleTrimOption>();
    public DbSet<VehicleInventoryItem> VehicleInventory => Set<VehicleInventoryItem>();
    public DbSet<Customer> Customers => Set<Customer>();
    public DbSet<SalesLead> SalesLeads => Set<SalesLead>();
    public DbSet<TestDriveBooking> TestDriveBookings => Set<TestDriveBooking>();
    public DbSet<TradeInRequest> TradeInRequests => Set<TradeInRequest>();
    public DbSet<Promotion> Promotions => Set<Promotion>();
    public DbSet<VehicleOrder> VehicleOrders => Set<VehicleOrder>();
    public DbSet<ChargingStation> ChargingStations => Set<ChargingStation>();
    public DbSet<PartInventoryItem> PartsInventory => Set<PartInventoryItem>();
    public DbSet<ServiceAppointment> ServiceAppointments => Set<ServiceAppointment>();
    public DbSet<ServiceOrderPart> ServiceOrderParts => Set<ServiceOrderPart>();
    public DbSet<AiConversation> AiConversations => Set<AiConversation>();
    public DbSet<SystemSetting> SystemSettings => Set<SystemSetting>();
    public DbSet<AutomationRule> AutomationRules => Set<AutomationRule>();
    public DbSet<PriorityWorkItem> PriorityWorkQueue => Set<PriorityWorkItem>();
    public DbSet<AiManagementInsight> AiManagementInsights => Set<AiManagementInsight>();
    public DbSet<SystemAuditLog> SystemAuditLogs => Set<SystemAuditLog>();

    protected override void OnModelCreating(ModelBuilder b)
    {
        base.OnModelCreating(b);

        b.Entity<Showroom>().ToTable("Showrooms").HasKey(x => x.ShowroomId);
        b.Entity<Department>().ToTable("Departments").HasKey(x => x.DepartmentId);
        b.Entity<Role>().ToTable("Roles").HasKey(x => x.RoleId);
        b.Entity<Feature>().ToTable("Features").HasKey(x => x.FeatureId);
        b.Entity<RolePermission>().ToTable("RolePermissions").HasKey(x => new { x.RoleId, x.FeatureId });
        b.Entity<Employee>().ToTable("Employees").HasKey(x => x.EmployeeId);
        b.Entity<Attendance>().ToTable("Attendances").HasKey(x => x.AttendanceId);
        b.Entity<Brand>().ToTable("Brands").HasKey(x => x.BrandId);
        b.Entity<VehicleCategory>().ToTable("VehicleCategories").HasKey(x => x.CategoryId);
        b.Entity<VehicleModel>().ToTable("VehicleModels").HasKey(x => x.ModelId);
        b.Entity<VehicleTrimOption>().ToTable("VehicleTrimsAndColors").HasKey(x => x.TrimOptionId);
        b.Entity<VehicleInventoryItem>().ToTable("VehicleInventory").HasKey(x => x.InventoryId);
        b.Entity<Customer>().ToTable("Customers").HasKey(x => x.CustomerId);
        b.Entity<SalesLead>().ToTable("SalesLeads").HasKey(x => x.LeadId);
        b.Entity<TestDriveBooking>().ToTable("TestDriveBookings").HasKey(x => x.BookingId);
        b.Entity<TradeInRequest>().ToTable("TradeInRequests").HasKey(x => x.TradeInId);
        b.Entity<Promotion>().ToTable("Promotions").HasKey(x => x.PromotionId);
        b.Entity<VehicleOrder>().ToTable("VehicleOrders").HasKey(x => x.OrderId);
        b.Entity<VehicleOrder>().Property(x => x.RowVersion).IsRowVersion();
        b.Entity<ChargingStation>().ToTable("ChargingStations").HasKey(x => x.StationId);
        b.Entity<PartInventoryItem>().ToTable("PartsInventory").HasKey(x => x.PartId);
        b.Entity<ServiceAppointment>().ToTable("ServiceAppointments").HasKey(x => x.ServiceId);
        b.Entity<ServiceOrderPart>().ToTable("ServiceOrderParts").HasKey(x => new { x.ServiceId, x.PartId });
        b.Entity<AiConversation>().ToTable("AiConversations").HasKey(x => x.ConversationId);
        b.Entity<SystemSetting>().ToTable("SystemSettings").HasKey(x => x.SettingKey);
        b.Entity<AutomationRule>().ToTable("AutomationRules").HasKey(x => x.RuleId);
        b.Entity<PriorityWorkItem>().ToTable("PriorityWorkQueue").HasKey(x => x.WorkItemId);
        b.Entity<AiManagementInsight>().ToTable("AiManagementInsights").HasKey(x => x.InsightId);
        b.Entity<SystemAuditLog>().ToTable("SystemAuditLogs").HasKey(x => x.AuditId);

        b.Entity<VehicleModel>()
            .HasMany(m => m.TrimOptions)
            .WithOne(t => t.Model)
            .HasForeignKey(t => t.ModelId);

        b.Entity<VehicleModel>()
            .HasMany(m => m.InventoryItems)
            .WithOne(i => i.Model)
            .HasForeignKey(i => i.ModelId);
    }
}
