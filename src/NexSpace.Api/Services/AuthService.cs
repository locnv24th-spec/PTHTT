using System.IdentityModel.Tokens.Jwt;
using System.Security.Claims;
using System.Security.Cryptography;
using System.Text;
using Microsoft.IdentityModel.Tokens;
using NexSpace.Api.DTOs;

namespace NexSpace.Api.Services;

public class AuthService
{
    private readonly IConfiguration _config;
    private const string SaltPrefix = "NexSpace2026:";

    public AuthService(IConfiguration config)
    {
        _config = config;
    }

    public string HashPassword(string password)
    {
        var bytes = Encoding.UTF8.GetBytes(SaltPrefix + password);
        var hash = SHA256.HashData(bytes);
        return Convert.ToHexString(hash).ToLowerInvariant();
    }

    public bool VerifyPassword(string password, string storedHash)
    {
        return string.Equals(HashPassword(password), storedHash, StringComparison.OrdinalIgnoreCase);
    }

    public string GenerateJwtToken(string accountType, int userId, string code, string email, string roleName, IEnumerable<string> featureCodes)
    {
        var keyStr = _config["Jwt:Key"] ?? "NexSpaceSuperSecretJwtSigningKey2026_AtLeast32Chars!";
        var key = new SymmetricSecurityKey(Encoding.UTF8.GetBytes(keyStr));
        var creds = new SigningCredentials(key, SecurityAlgorithms.HmacSha256);

        var claims = new List<Claim>
        {
            new(ClaimTypes.NameIdentifier, userId.ToString()),
            new(ClaimTypes.Email, email),
            new(ClaimTypes.Role, roleName),
            new("account_type", accountType),
            new("user_code", code)
        };

        foreach (var feat in featureCodes)
        {
            claims.Add(new Claim("perm", feat));
        }

        var token = new JwtSecurityToken(
            issuer: _config["Jwt:Issuer"] ?? "NexSpace.Api",
            audience: _config["Jwt:Audience"] ?? "NexSpace.Client",
            claims: claims,
            expires: DateTime.UtcNow.AddHours(12),
            signingCredentials: creds
        );

        return new JwtSecurityTokenHandler().WriteToken(token);
    }
}
