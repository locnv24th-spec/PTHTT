# AUTOVERSE ENTERPRISE — Flagship EV & Luxury Petrol Showroom • AI Copilot • DMS/ERP • Synced Mobile App

> Hệ sinh thái Doanh nghiệp Ô tô Xe Xăng & Xe Điện toàn diện: **1 Central Online Server (ASP.NET Core 8 + SQL Server 24 bảng 3NF + SignalR)** đồng bộ thời gian thực với **Luxury Web Platform** và **Mobile App PWA**, tích hợp **AutoVerse AI Copilot** và **3 sơ đồ thiết kế Draw.io** có ghi chú file mã nguồn dưới từng chức năng.

---

## Cấu trúc Hệ sinh thái
```text
autoverse-enterprise/
├── database/
│   ├── 01_schema.sql                      # 24 bảng chuẩn hóa 3NF (SQL Server Express)
│   ├── 02_seed.sql                        # Dữ liệu mẫu Showroom 3 miền, 6 mẫu xe EV/Hybrid/Petrol, 12 VIN
│   └── 03_views_procedures.sql            # Views Doanh thu EV/ICE, Lương Hoa hồng & SP nâng hạng VIP
├── docs/
│   ├── BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx # Báo cáo Đồ án chuẩn học thuật (Word DOCX: mục lục nhảy trang, 11 hình HD, 10 nguồn)
│   ├── BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.md   # Báo cáo Đồ án phiên bản Markdown có anchor mục lục & hình ảnh
│   ├── BAO_CAO_PTTKHTTT_AUTOVERSE.md           # Tài liệu tóm tắt PTTKHTTT
│   ├── CODE_MAP_CHUC_NANG_VA_FILE.md           # Bảng đối chiếu chi tiết từng chức năng -> file code
│   ├── images/                                 # 8 ảnh chụp thực tế HD + 3 sơ đồ kiến trúc/ERD 300 DPI
│   └── diagrams/
│       ├── 01_ERD_AutoVerse_24_Tables.drawio           # Sơ đồ ERD 24 bảng (mở bằng draw.io)
│       ├── 02_System_Architecture_And_CodeMap.drawio   # Kiến trúc vận hành + Note file code dưới mỗi chức năng
│       └── 03_UML_EndToEnd_Flow_And_Sync.drawio        # Luồng nghiệp vụ End-to-End & đồng bộ Web-App
├── src/
│   ├── AutoVerse.Api/                     # Central Online Server (.NET 8, EF Core, JWT, AI Copilot, SignalR :5290)
│   ├── autoverse-web/                     # Luxury Web Showroom + So sánh 3 xe + TCO + Lịch trả góp + ERP 8 Tab + In Hợp đồng A4 (:5173)
│   └── autoverse-mobile/                  # Synced Mobile App PWA (:5174 — Đặt cọc, Lái thử QR, AI Copilot, Đặt lịch 5S, Trạm sạc EV)
├── tools/
│   ├── generate_report.py                 # Script sinh tự động Báo cáo Word DOCX + Markdown + 3 sơ đồ PNG 300 DPI
│   └── requirements.txt                   # Thư viện Python cho bộ sinh báo cáo
├── start-online-ecosystem.ps1             # Script khởi chạy đồng thời Server + Web + Mobile App
├── start-public-tunnel.ps1                # Script mở Public HTTPS Internet Tunnel qua Cloudflare (cloudflared)
└── .gitignore
```

## Khởi chạy Toàn bộ Hệ sinh thái (1 lệnh duy nhất)
```powershell
.\start-online-ecosystem.ps1
```
- **Luxury Web Showroom & ERP:** http://localhost:5173
- **Synced Mobile App (PWA):** http://localhost:5174 *(hỗ trợ mở trực tiếp trên điện thoại cùng Wi-Fi qua IP LAN)*
- **Central Online API & Swagger Docs:** http://localhost:5290/swagger

### Đưa hệ thống lên Internet Công khai (Online Public HTTPS trong 5 giây)
Cài Cloudflare Tunnel (`winget install Cloudflare.cloudflared`) và chạy:
```powershell
cloudflared tunnel --url http://localhost:5173
```
*(Hoặc `cloudflared tunnel --url http://localhost:5174` cho link Mobile App Online công khai gửi cho giảng viên/khách test từ xa!)*

### Tài khoản Demo (Mật khẩu chung: `123456`)
- **CEO / Admin (Toàn quyền ERP + RBAC + AI Key):** `admin@autoverse.vn`
- **Sales Consultant (CRM, Lái thử QR, Hợp đồng):** `sales@autoverse.vn`
- **Kỹ sư Xưởng 5S & Pin EV:** `service@autoverse.vn`
- **Tài chính & Lương Hoa hồng:** `finance@autoverse.vn`
- **Khách hàng Platinum VIP (Web & Mobile App):** `customer@autoverse.vn`
