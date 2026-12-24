# Tạo đường hầm Online HTTPS Công khai miễn phí bằng Cloudflare Tunnel (đã cài sẵn)
$cf = "C:\Program Files (x86)\cloudflared\cloudflared.exe"
if (-not (Test-Path $cf)) { $cf = (Get-Command cloudflared -ErrorAction SilentlyContinue).Source }
if (-not $cf) { Write-Host "Khong tim thay cloudflared. Chay: winget install Cloudflare.cloudflared" -ForegroundColor Red; exit 1 }

Write-Host "=== MO LINK ONLINE HTTPS CONG KHAI CHO WEB SHOWROOM & MOBILE APP ===" -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Write-Host 'PUBLIC ONLINE WEB SHOWROOM (port 5173):' -ForegroundColor Green; & '$cf' tunnel --url http://localhost:5173 --protocol http2 --edge-ip-version 4"
Start-Process powershell -ArgumentList "-NoExit", "-Command", "Write-Host 'PUBLIC ONLINE MOBILE APP PWA (port 5174):' -ForegroundColor Cyan; & '$cf' tunnel --url http://localhost:5174 --protocol http2 --edge-ip-version 4"
