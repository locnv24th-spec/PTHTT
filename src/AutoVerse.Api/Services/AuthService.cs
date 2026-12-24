using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;
using System.Security.Cryptography;
using System.Text;
using Microsoft.IdentityModel.Tokens;

namespace AutoVerse.Api.Services;

public class AuthService
{
    private readonly IConfiguration _config;
    private const string SaltPrefix = "AutoVerse2026:";

    public AuthService(IConfiguration config) => _config = config;

    public string HashPassword(string password)
    {
        var hash = SHA256.HashData(Encoding.UTF8.GetBytes(SaltPrefix + password));
        return Convert.ToHexString(hash).ToLowerInvariant();
    }

    public bool VerifyPassword(string password, string storedHash) =>
        string.Equals(HashPassword(password), storedHash, StringComparison.OrdinalIgnoreCase);

    public string GenerateToken(string accountType, int userId, string code, string email, string roleCode, IEnumerable<string> perms)
    {
        var keyStr = _config["Jwt:Key"] ?? "AutoVerseEnterpriseJwtSecretKey2026_SuperLongSafeKey!";
        var creds = new SigningCredentials(new SymmetricSecurityKey(Encoding.UTF8.GetBytes(keyStr)), SecurityAlgorithms.HmacSha256);
        var claims = new List<Claim>
        {
            new(ClaimTypes.NameIdentifier, userId.ToString()),
            new(ClaimTypes.Email, email),
            new(ClaimTypes.Role, roleCode),
            new("account_type", accountType),
            new("user_code", code)
        };
        foreach (var p in perms) claims.Add(new Claim("perm", p));

        var token = new JwtSecurityToken(
            issuer: _config["Jwt:Issuer"] ?? "AutoVerse.Api",
            audience: _config["Jwt:Audience"] ?? "AutoVerse.Clients",
            claims: claims,
            expires: DateTime.UtcNow.AddHours(24),
            signingCredentials: creds
        );
        return new JwtSecurityTokenHandler().WriteToken(token);
    }
}
