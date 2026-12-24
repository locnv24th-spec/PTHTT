using Microsoft.EntityFrameworkCore;
using NexSpace.Api.Models;

namespace NexSpace.Api.Data;

public class NexSpaceDbContext : DbContext
{
    public NexSpaceDbContext(DbContextOptions<NexSpaceDbContext> options) : base(options) { }

    public DbSet<Branch> Branches => Set<Branch>();
    public DbSet<Department> Departments => Set<Department>();
    public DbSet<Role> Roles => Set<Role>();
    public DbSet<Feature> Features => Set<Feature>();
    public DbSet<RolePermission> RolePermissions => Set<RolePermission>();
    public DbSet<Staff> Staff => Set<Staff>();
    public DbSet<Attendance> Attendances => Set<Attendance>();
    public DbSet<MembershipTier> MembershipTiers => Set<MembershipTier>();
    public DbSet<Member> Members => Set<Member>();
    public DbSet<SpaceType> SpaceTypes => Set<SpaceType>();
    public DbSet<Space> Spaces => Set<Space>();
    public DbSet<PricingRule> PricingRules => Set<PricingRule>();
    public DbSet<Promotion> Promotions => Set<Promotion>();
    public DbSet<Booking> Bookings => Set<Booking>();
    public DbSet<Equipment> Equipment => Set<Equipment>();
    public DbSet<BookingEquipment> BookingEquipment => Set<BookingEquipment>();
    public DbSet<MaintenanceTicket> MaintenanceTickets => Set<MaintenanceTicket>();
    public DbSet<PantryItem> PantryItems => Set<PantryItem>();
    public DbSet<PantryOrder> PantryOrders => Set<PantryOrder>();
    public DbSet<PantryOrderItem> PantryOrderItems => Set<PantryOrderItem>();
    public DbSet<SystemParameter> SystemParameters => Set<SystemParameter>();

    protected override void OnModelCreating(ModelBuilder modelBuilder)
    {
        base.OnModelCreating(modelBuilder);

        modelBuilder.Entity<Branch>().HasKey(x => x.BranchId);
        modelBuilder.Entity<Department>().HasKey(x => x.DepartmentId);
        modelBuilder.Entity<Role>().HasKey(x => x.RoleId);
        modelBuilder.Entity<Feature>().HasKey(x => x.FeatureId);
        modelBuilder.Entity<RolePermission>().HasKey(x => new { x.RoleId, x.FeatureId });
        modelBuilder.Entity<Staff>().ToTable("Staff").HasKey(x => x.StaffId);
        modelBuilder.Entity<Attendance>().HasKey(x => x.AttendanceId);
        modelBuilder.Entity<MembershipTier>().HasKey(x => x.TierId);
        modelBuilder.Entity<Member>().HasKey(x => x.MemberId);
        modelBuilder.Entity<SpaceType>().HasKey(x => x.SpaceTypeId);
        modelBuilder.Entity<Space>().HasKey(x => x.SpaceId);
        modelBuilder.Entity<PricingRule>().HasKey(x => x.RuleId);
        modelBuilder.Entity<Promotion>().HasKey(x => x.PromotionId);
        modelBuilder.Entity<Booking>().HasKey(x => x.BookingId);
        modelBuilder.Entity<Equipment>().ToTable("Equipment").HasKey(x => x.EquipmentId);
        modelBuilder.Entity<BookingEquipment>().ToTable("BookingEquipment").HasKey(x => new { x.BookingId, x.EquipmentId });
        modelBuilder.Entity<MaintenanceTicket>().HasKey(x => x.TicketId);
        modelBuilder.Entity<PantryItem>().HasKey(x => x.ItemId);
        modelBuilder.Entity<PantryOrder>().HasKey(x => x.OrderId);
        modelBuilder.Entity<PantryOrderItem>().HasKey(x => new { x.OrderId, x.ItemId });
        modelBuilder.Entity<SystemParameter>().HasKey(x => x.ParamKey);

        modelBuilder.Entity<MaintenanceTicket>()
            .HasOne(t => t.ReportedByStaff)
            .WithMany()
            .HasForeignKey(t => t.ReportedByStaffId)
            .OnDelete(DeleteBehavior.Restrict);

        modelBuilder.Entity<MaintenanceTicket>()
            .HasOne(t => t.AssignedToStaff)
            .WithMany()
            .HasForeignKey(t => t.AssignedToStaffId)
            .OnDelete(DeleteBehavior.Restrict);

        modelBuilder.Entity<Staff>()
            .HasOne(s => s.Manager)
            .WithMany()
            .HasForeignKey(s => s.ManagerId)
            .OnDelete(DeleteBehavior.Restrict);

        modelBuilder.Entity<Booking>()
            .Property(b => b.RowVersion)
            .IsRowVersion();
    }
}
