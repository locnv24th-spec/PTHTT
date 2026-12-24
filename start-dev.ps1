# Khởi chạy đồng thời Backend (.NET API :5280) và Frontend (React Vite :5173)
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Write-Host "Starting NexSpace Hub Backend API (http://localhost:5280/swagger)..." -ForegroundColor Cyan
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$root\src\NexSpace.Api'; dotnet run"

Start-Sleep -Seconds 2
Write-Host "Starting NexSpace Hub Frontend Web (http://localhost:5173)..." -ForegroundColor Green
Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd '$root\src\nexspace-web'; npm run dev"
