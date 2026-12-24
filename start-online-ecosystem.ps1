$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$lanIp = (Get-NetIPAddress -AddressFamily IPv4 | Where-Object { $_.InterfaceAlias -notmatch 'Loopback|vEthernet' -and $_.IPAddress -notlike '169.*' } | Select-Object -First 1 -ExpandProperty IPAddress)

Write-Host "=== KHOI CHAY HE SINH THAI AUTOVERSE ENTERPRISE ===" -ForegroundColor Yellow
Write-Host "1. Central Online API Server : http://localhost:5290/swagger" -ForegroundColor Cyan
Write-Host "2. Luxury Web Showroom & ERP : http://localhost:5173" -ForegroundColor Green
Write-Host "3. Synced Mobile App (PWA)   : http://localhost:5174" -ForegroundColor Magenta
if ($lanIp) {
    Write-Host "   -> Mo Mobile App tren Dien thoai cung Wi-Fi: http://${lanIp}:5174" -ForegroundColor Cyan
}

Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$root\src\AutoVerse.Api'; dotnet run"
Start-Sleep -Seconds 2
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$root\src\autoverse-web'; npm run dev -- --host"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$root\src\autoverse-mobile'; npm run dev -- --host"
