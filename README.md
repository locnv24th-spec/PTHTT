# NexSpace Hub — Smart Coworking Space & Event Management Platform

> **Đồ án Phân tích Thiết kế Hệ thống Thông tin (PTTKHTTT)** — Kết hợp chuẩn Khảo sát/DFD/ERD/Đặc tả Màn hình + UML 2.0 hướng đối tượng + Sản phẩm Full-stack cấp Doanh nghiệp.

[![.NET](https://img.shields.io/badge/.NET-8.0%20ASP.NET%20Core-512BD4?logo=dotnet)](#)
[![SQL Server](https://img.shields.io/badge/Database-SQL%20Server%203NF%20(21%20Tables)-CC2927?logo=microsoftsqlserver)](#)
[![React](https://img.shields.io/badge/Frontend-React%2019%20%2B%20TypeScript-61DAFB?logo=react)](#)
[![SignalR](https://img.shields.io/badge/Realtime-SignalR%20WebSocket-06b6d4)](#)

---

## Tính năng Đột phá
- **2 Phân hệ Độc lập:** Cổng Quản trị Nội bộ (**Staff Portal**) & Cổng Thành viên (**Customer Portal**).
- **Bản đồ Mặt bằng 2D Tương tác (SVG Interactive Floorplan) + SignalR Realtime:** Theo dõi trạng thái *Trống / Đã đặt / Đang sử dụng / Bảo trì* theo từng tầng & khung giờ, chống đặt trùng lịch đồng thời (Concurrency Guard).
- **Định giá Động (Dynamic Pricing) & Ví Credit Giờ họp:** Tự động áp dụng hệ số giờ vàng/sáng sớm/cuối tuần, chiết khấu hạng VIP (*Starter / Pro / Enterprise*), Voucher và quy đổi giờ Credit.
- **QR Pass Check-in / Check-out & Overtime Billing:** Tự động sinh mã QR cho mỗi đơn đặt chỗ; khi check-out trễ hơn thời gian ân hạn, tự động tính phụ phí theo bảng `SystemParameters`.
- **Quầy POS Pantry & Cảnh báo Tồn kho:** Bán hàng trừ kho tự động, chiết khấu VIP, tích điểm nâng hạng, cảnh báo đỏ các món sắp hết.
- **Quản lý Thiết bị & Phiếu Bảo trì:** Lập phiếu sự cố mức `High/Critical` tự động khóa không gian trên Bản đồ 2D và mở khóa khi chuyển `Resolved`.
- **Chấm công & Tính lương Nhân sự:** Chấm công vào/ra ca, tính đi trễ và tự động tổng hợp bảng lương theo đơn giá chức vụ.
- **Ma trận Phân quyền Động (RBAC) + Đa ngôn ngữ (VI/EN) + Sao lưu/Phục hồi JSON Snapshot + Báo cáo xuất CSV/In A4.**

---

## Cấu trúc Thư mục
```text
nexspace-hub/
├── database/
│   ├── 01_schema.sql              # 21 bảng chuẩn hóa 3NF cho SQL Server
│   ├── 02_seed.sql                # Dữ liệu mẫu thực tế (UTF-8 tiếng Việt)
│   └── 03_views_procedures.sql    # Views báo cáo & Stored Procedure nâng hạng VIP
├── docs/
│   ├── 00_BAO_CAO_TONG_HOP.md              # Bìa & Mục lục tổng hợp báo cáo
│   ├── 01_PHAT_BIEU_BAI_TOAN_KHAO_SAT.md   # Chương 1: Khảo sát, Phỏng vấn, Chọn phương án
│   ├── 02_PHAN_TICH_UML_VA_DFD.md          # Chương 2: BPC, DFD, Use Case, Activity, Sequence, Class, State
│   ├── 03_THIET_KE_CSDL_ERD.md             # Chương 3: ERD 21 bảng & Đặc tả CSDL
│   ├── 04_KIEN_TRUC_VA_DAC_TA_MAN_HINH.md  # Chương 4 & 5: Kiến trúc, Đặc tả màn hình, Kết luận
│   └── 05_HUONG_DAN_GITHUB_VA_TRIEN_KHAI.md# Hướng dẫn chạy & Workflow GitHub liên tục
├── src/
│   ├── NexSpace.Api/              # Backend C# ASP.NET Core 8 + EF Core + JWT + SignalR + Swagger
│   └── nexspace-web/              # Frontend React 19 + TypeScript + Vite + Tailwind + Recharts + QR
├── start-dev.ps1                  # Script khởi chạy nhanh cả Backend & Frontend
└── .gitignore
```

---

## Khởi chạy nhanh (Windows)
1. **Khởi tạo CSDL SQL Server** *(chỉ chạy 1 lần)*:
   ```powershell
   sqlcmd -S ".\SQLEXPRESS" -E -b -f 65001 -i .\database\01_schema.sql
   sqlcmd -S ".\SQLEXPRESS" -E -b -f 65001 -i .\database\02_seed.sql
   sqlcmd -S ".\SQLEXPRESS" -E -b -f 65001 -i .\database\03_views_procedures.sql
   ```
2. **Chạy hệ thống:**
   ```powershell
   .\start-dev.ps1
   ```
   - **Ứng dụng Web:** http://localhost:5173
   - **Swagger API Docs:** http://localhost:5280/swagger

### Tài khoản Demo (Mật khẩu chung: `123456`)
- **Admin:** `admin@nexspace.vn` (Staff Portal)
- **Lễ tân & POS:** `reception@nexspace.vn` (Staff Portal)
- **Kỹ thuật viên:** `tech@nexspace.vn` (Staff Portal)
- **Kế toán & Lương:** `accountant@nexspace.vn` (Staff Portal)
- **Khách VIP (18.5h Credit):** `member@nexspace.vn` (Customer Portal)
