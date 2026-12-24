using System.Text;
using Microsoft.AspNetCore.Authentication.JwtBearer;
using Microsoft.EntityFrameworkCore;
using Microsoft.IdentityModel.Tokens;
using Microsoft.OpenApi.Models;
using AutoVerse.Api.Data;
using AutoVerse.Api.Hubs;
using AutoVerse.Api.Services;

var builder = WebApplication.CreateBuilder(args);

builder.Services.AddDbContext<AutoVerseDbContext>(options =>
    options.UseSqlServer(builder.Configuration.GetConnectionString("DefaultConnection")));

builder.Services.AddHttpClient();
builder.Services.AddScoped<AuthService>();
builder.Services.AddScoped<AiAdvisorService>();
builder.Services.AddScoped<AutonomousOpsService>();

var jwtKey = builder.Configuration["Jwt:Key"] ?? "AutoVerseEnterpriseJwtSecretKey2026_SuperLongSafeKey!";
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(options =>
    {
        options.TokenValidationParameters = new TokenValidationParameters
        {
            ValidateIssuer = true,
            ValidateAudience = true,
            ValidateLifetime = true,
            ValidateIssuerSigningKey = true,
            ValidIssuer = builder.Configuration["Jwt:Issuer"] ?? "AutoVerse.Api",
            ValidAudience = builder.Configuration["Jwt:Audience"] ?? "AutoVerse.Clients",
            IssuerSigningKey = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(jwtKey))
        };
    });

builder.Services.AddAuthorization();
builder.Services.AddControllers();
builder.Services.AddSignalR();

// CORS mở cho Web Showroom (5173), Mobile App PWA (5174), LAN IP và Tunnel online
builder.Services.AddCors(options =>
{
    options.AddPolicy("AutoVerseClients", policy =>
    {
        policy.SetIsOriginAllowed(_ => true)
              .AllowAnyHeader()
              .AllowAnyMethod()
              .AllowCredentials();
    });
});

builder.Services.AddEndpointsApiExplorer();
builder.Services.AddSwaggerGen(c =>
{
    c.SwaggerDoc("v1", new OpenApiInfo
    {
        Title = "AutoVerse Enterprise API (Web + Mobile + AI Copilot)",
        Version = "v2.0",
        Description = "Central Online API Server đồng bộ Web Showroom Xe Xăng/Điện, Mobile App PWA, AI Copilot và Hệ thống Quản trị Doanh nghiệp DMS/ERP"
    });
    c.AddSecurityDefinition("Bearer", new OpenApiSecurityScheme
    {
        Description = "Nhập: Bearer {JWT_Token}",
        Name = "Authorization",
        In = ParameterLocation.Header,
        Type = SecuritySchemeType.ApiKey,
        Scheme = "Bearer"
    });
    c.AddSecurityRequirement(new OpenApiSecurityRequirement
    {
        {
            new OpenApiSecurityScheme { Reference = new OpenApiReference { Type = ReferenceType.SecurityScheme, Id = "Bearer" } },
            Array.Empty<string>()
        }
    });
});

var app = builder.Build();

app.UseSwagger();
app.UseSwaggerUI(c =>
{
    c.SwaggerEndpoint("/swagger/v1/swagger.json", "AutoVerse Enterprise API v2.0");
    c.RoutePrefix = "swagger";
});

app.UseStaticFiles(); // Phục vụ ảnh xe studio (/images/*.jpg) cho cả Web & Mobile App
app.UseCors("AutoVerseClients");
app.UseAuthentication();
app.UseAuthorization();

app.MapControllers();
app.MapHub<AutoVerseHub>("/hubs/autoverse");
app.MapGet("/api/health", () => Results.Ok(new
{
    status = "ONLINE",
    service = "AutoVerse.Enterprise.Api",
    database = "SQL Server Express (AutoVerseDB - 24 Tables)",
    timestamp = DateTime.Now
}));

// Bind 0.0.0.0:5290 để cả Web, Mobile App trên máy lẫn điện thoại thật cùng Wi-Fi/Tunnel đều truy cập được!
app.Run("http://0.0.0.0:5290");
