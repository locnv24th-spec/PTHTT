# BÁO CÁO ĐỒ ÁN MÔN HỌC: PHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN
## Đề tài: Hệ sinh thái Showroom Ô tô Xe Điện (EV) – Hybrid – Xe Xăng Hạng Sang, Tích hợp AI Quản trị, Cơ chế Auto-Ưu tiên SLA, Mobile App PWA & Hệ thống DMS/ERP (AutoVerse Atelier v3.0 — 28 Bảng 3NF)

> **Mã nguồn GitHub:** https://github.com/locnv24th-spec/autoverse-enterprise  
> **File Báo cáo Word chuẩn nộp (có mục lục nhảy trang, lời cảm ơn, nhận xét GV):** `docs/BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx`  
> **Sơ đồ ERD 28 bảng Draw.io gốc:** `docs/diagrams/01_ERD_Full_Web_Management_28_Tables.drawio`

---

## MỤC LỤC (Bấm để nhảy thẳng đến từng phần)
- [Lời nói đầu & Giới thiệu](#gioi-thieu)
- [Chương 1. Phát biểu bài toán & Khảo sát hiện trạng](#chuong-1)
- [Chương 2. Phân tích thiết kế thành phần xử lý (Use Case, DFD, Auto-Priority & Sequence)](#chuong-2)
- [Chương 3. Phân tích thiết kế thành phần dữ liệu (ERD Toàn bộ 28 Bảng 3NF & Data Dictionary)](#chuong-3)
- [Chương 4. Kiến trúc 3 tầng, Phân quyền RBAC 2 cấp (18×6) & Bản đồ Mã nguồn (Code Map)](#chuong-4)
- [Chương 5. Thiết kế giao diện & Kết quả triển khai thực nghiệm (v3.0)](#chuong-5)
- [Chương 6. Kết luận & Hướng phát triển](#chuong-6)
- [Tài liệu tham khảo (12 nguồn thật)](#tai-lieu-tham-khao)

---

<a id="gioi-thieu"></a>
## Lời nói đầu & Giới thiệu
Hệ sinh thái **AutoVerse Atelier & Autonomous DMS (v3.0)** giải quyết bài toán chuyển đổi số toàn diện cho doanh nghiệp kinh doanh song song **Xe Thuần Điện (EV)**, **Hybrid (PHEV)** và **Xe Xăng Hiệu năng cao (ICE)** trong bối cảnh doanh số EV toàn cầu vượt mốc 17 triệu xe (IEA 2025) và Việt Nam gia hạn ưu đãi **0% lệ phí trước bạ EV đến 28/02/2027** theo Nghị định 51/2025/NĐ-CP. Toàn bộ **Web Showroom Hạng Sang**, **Cổng Điều hành DMS/ERP 10 Tab** và **Mobile App PWA** đồng bộ thời gian thực trên **1 nguồn SQL Server 28 bảng chuẩn 3NF**.

---

<a id="chuong-1"></a>
## Chương 1. Phát biểu bài toán & Khảo sát hiện trạng
- **Quy mô nghiệp vụ:** 3 Showroom Flagship 5S (TP.HCM, Hà Nội, Thủ Đức), 5 phòng ban, 6 chức danh phân quyền rõ ràng (`ADMIN`, `DIRECTOR`, `SALES`, `SERVICE_ENG`, `FINANCE_HR`, `MARKETING`), 8 dòng xe Flagship và 16 số khung VIN thực tế.

![Hình 1: Sơ đồ Phân cấp Chức năng BFD & Cơ cấu Phòng ban](images/fig_01_org_and_bfd.png)
*Hình 1: Sơ đồ Phân cấp Chức năng (BFD) & Cơ cấu Phòng ban AutoVerse Enterprise.*

---

<a id="chuong-2"></a>
## Chương 2. Phân tích thiết kế thành phần xử lý (Use Case, DFD, Auto-Priority & Sequence)

![Hình 2: Biểu đồ Use Case Tổng quát & DFD Level 0](images/fig_02_usecase_and_dfd.png)
*Hình 2: Biểu đồ Use Case Tổng quát & Luồng Dữ liệu Mức Đỉnh (DFD Level 0).*

### Cơ chế Auto-Ưu tiên Tự động (0–100đ) & AI Quản trị Điều hành
Công thức chấm điểm đa yếu tố trong `AutonomousOpsService.cs`:
`PriorityScore = clamp(35 + W_VIP + W_Deal + W_Intent + W_Channel + W_Wait, 25, 99)` → Tự động phân tầng **`P1_CRITICAL` (SLA 15 phút)**, **`P2_HIGH` (45 phút)**, **`P3_STANDARD` (120 phút)**, cân bằng tải **Auto-Dispatch** và kích hoạt thực thi 1 chạm 4 chỉ thị AI Quản trị (`AUTO_DISPATCH_VIP`, `AUTO_RESTOCK_PARTS`, `PROMOTE_AGING_VIN`, `REBALANCE_WORKLOAD`).

![Hình 4: Cơ chế Logic Auto-Ưu tiên, AI Quản trị & Phân quyền RBAC 2 cấp](images/fig_04_autopriority_ai_rbac_flow.png)
*Hình 4: Cơ chế Logic Auto-Ưu tiên (0–100đ), SLA, AI Quản trị & Phân quyền RBAC 2 Cấp.*

![Hình 6: Biểu đồ Trình tự Đặt cọc Khóa VIN & Đồng bộ Realtime](images/fig_06_sequence_vin_sync.png)
*Hình 6: Biểu đồ Trình tự (UML Sequence) Đặt cọc Khóa VIN & Đồng bộ Realtime Web – App – ERP.*

---

<a id="chuong-3"></a>
## Chương 3. Phân tích thiết kế thành phần dữ liệu (ERD Toàn bộ 28 Bảng 3NF & Data Dictionary)
Toàn bộ **28 bảng chuẩn hóa 3NF** (khớp 100% với `database/01_schema.sql` và `docs/diagrams/01_ERD_Full_Web_Management_28_Tables.drawio`) được thể hiện chi tiết cấu trúc khóa chính `PK`, khóa ngoại `FK`, khóa duy nhất `UQ` và quan hệ `(1 — N)` tại Hình 3:

![Hình 3: Sơ đồ Cấu trúc ERD Toàn bộ 28 Bảng Quản lý Hệ thống AutoVerseDB (3NF)](images/fig_03_full_erd_28_tables_structure.png)
*Hình 3: Sơ đồ Cấu trúc ERD Toàn bộ 28 Bảng Quản lý Hệ thống AutoVerseDB (3NF).*

- **Phân hệ 1 (8 bảng):** `Showrooms`, `Departments`, `Roles`, `Features`, `RolePermissions`, `Employees`, `Attendances`, `SystemAuditLogs`
- **Phân hệ 2 (5 bảng):** `Brands`, `VehicleCategories`, `VehicleModels`, `VehicleTrimsAndColors`, `VehicleInventory`
- **Phân hệ 3 (5 bảng):** `AutomationRules`, `PriorityWorkQueue`, `AiManagementInsights`, `AiConversations`, `SystemSettings`
- **Phân hệ 4 (6 bảng):** `Customers`, `SalesLeads`, `TestDriveBookings`, `TradeInRequests`, `Promotions`, `VehicleOrders` (`RowVersion`)
- **Phân hệ 5 (4 bảng + Views/SP):** `ChargingStations`, `PartsInventory`, `ServiceAppointments`, `ServiceOrderParts` + `vw_SalesByFuelType`, `vw_EmployeePayrollCommission`, `sp_UpgradeCustomerVipTier`.

---

<a id="chuong-4"></a>
## Chương 4. Kiến trúc 3 tầng, Phân quyền RBAC 2 cấp (18×6) & Bản đồ Mã nguồn (Code Map)

![Hình 5: Kiến trúc 3 Tầng & Bản đồ Mã nguồn](images/fig_05_system_architecture_codemap.png)
*Hình 5: Kiến trúc 3 Tầng Web Atelier – Mobile PWA – Online Server & Note File Mã nguồn.*

Xem bảng đối chiếu chi tiết 23 chức năng ↔ file mã nguồn tại `docs/CODE_MAP_CHUC_NANG_VA_FILE.md`.

---

<a id="chuong-5"></a>
## Chương 5. Thiết kế giao diện & Kết quả triển khai thực nghiệm (v3.0)

![Hình 7: Trang chủ Showroom AutoVerse Bespoke Atelier](images/v3_01_hero_atelier.png)
*Hình 7: Trang chủ Showroom Hạng Sang AutoVerse Bespoke Atelier (v3.0 — loại bỏ 100% nhãn Demo).*

![Hình 8: Bộ sưu tập 8 Dòng xe & Auto-Priority](images/v3_02_collection_autopriority.png)
*Hình 8: Bộ sưu tập 8 Dòng xe Điện/Hybrid/Xăng kèm Bộ lọc & Đề xuất Ưu tiên Tự động.*

![Hình 9: Cấu hình Bespoke & Phiếu Báo Giá A4](images/v3_03_configurator_quotation_a4.png)
*Hình 9: Tính lăn bánh theo Tỉnh/Thành (Hà Nội) & Phiếu Báo Giá Lăn Bánh Chính Thức A4.*

![Hình 10: Phân tích TCO 5 Năm](images/v3_04_tco_compare_finance.png)
*Hình 10: Biểu đồ Phân tích Chi phí Sở hữu 5 Năm (TCO) Xe Điện vs Xe Xăng.*

![Hình 11: Concierge Riêng tư & AI Concierge](images/v3_05_concierge_ai.png)
*Hình 11: Đặt lịch Lái thử Riêng tư (Auto-Priority SLA) & Trợ lý AI Concierge.*

![Hình 12: Cổng Điều hành Executive BI](images/v3_06_erp_bi_command.png)
*Hình 12: Cổng Điều hành Doanh nghiệp — Trung tâm Executive BI Command.*

![Hình 13: Auto-Ưu tiên SLA & AI Quản trị](images/v3_07_erp_autopriority_ai_ops.png)
*Hình 13: Phân hệ Auto-Ưu tiên SLA, Chỉ thị AI Quản trị 1 Chạm & Executive AI Copilot.*

![Hình 14: Quản lý Tài khoản Nhân sự & 6 Vai trò](images/v3_08_erp_staff_accounts.png)
*Hình 14: Quản lý Tài khoản Nhân sự, 6 Vai trò & Giám sát Tải SLA.*

![Hình 15: Ma trận RBAC 2 Cấp 18×6 & Audit Logs](images/v3_09_erp_rbac_audit.png)
*Hình 15: Ma trận Phân quyền Động RBAC 2 Cấp (`XEM + SỬA` / `CHỈ XEM`) & Kiểm toán.*

![Hình 16: Mobile App PWA Đồng bộ SYNC](images/v3_10_mobile_pwa_sync.png)
*Hình 16: Ứng dụng Di động AutoVerse Mobile PWA đồng bộ thời gian thực.*

---

<a id="chuong-6"></a>
## Chương 6. Kết luận & Hướng phát triển
Hệ thống đã vượt qua toàn bộ **12/12 kịch bản kiểm thử tích hợp, phân quyền RBAC Read-Only và triển khai Online HTTPS với 0 lỗi console và 0 lỗi HTTP**.

---

<a id="tai-lieu-tham-khao"></a>
## Tài liệu tham khảo (12 nguồn chính thống)
- **[1]** Chính phủ nước CHXHCN Việt Nam (2025). Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 sửa đổi, bổ sung Nghị định 10/2022/NĐ-CP: gia hạn mức thu lệ phí trước bạ lần đầu 0% đối với ô tô điện chạy pin đến hết ngày 28/02/2027. — [https://vanban.chinhphu.vn/?pageid=27160&docid=212872](https://vanban.chinhphu.vn/?pageid=27160&docid=212872)
- **[2]** International Energy Agency — IEA (2025). Global EV Outlook 2025: Expanding sales in diverse markets (Doanh số xe điện toàn cầu vượt mốc 17 triệu xe, chiếm hơn 20% thị phần ô tô mới). — [https://www.iea.org/reports/global-ev-outlook-2025](https://www.iea.org/reports/global-ev-outlook-2025)
- **[3]** Microsoft Learn (2025). Overview of ASP.NET Core SignalR — Kiến trúc WebSocket đồng bộ thời gian thực giữa Server và đa nền tảng Client. — [https://learn.microsoft.com/en-us/aspnet/core/signalr/introduction](https://learn.microsoft.com/en-us/aspnet/core/signalr/introduction)
- **[4]** Microsoft Learn (2025). Entity Framework Core — Handling Concurrency Conflicts (RowVersion / Timestamp) chống đặt trùng bản ghi trong hệ thống thương mại điện tử. — [https://learn.microsoft.com/en-us/ef/core/saving/concurrency](https://learn.microsoft.com/en-us/ef/core/saving/concurrency)
- **[5]** Microsoft Learn (2025). SQL Server Database Normalization Basics (1NF, 2NF, 3NF) & Indexing Best Practices. — [https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description](https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description)
- **[6]** IETF — Jones, M., Bradley, J., & Sakimura, N. (2015). RFC 7519: JSON Web Token (JWT) Standard for Stateless API Authentication & Role Claims. — [https://datatracker.ietf.org/doc/html/rfc7519](https://datatracker.ietf.org/doc/html/rfc7519)
- **[7]** NIST (2024). Role-Based Access Control (RBAC) Standard — Mô hình kiểm soát truy cập theo vai trò tách biệt quyền Xem (View) và Sửa (Edit). — [https://csrc.nist.gov/projects/role-based-access-control](https://csrc.nist.gov/projects/role-based-access-control)
- **[8]** React Team / Meta (2025). React Official Documentation — Component Architecture, Hooks & Concurrent UI Rendering. — [https://react.dev/](https://react.dev/)
- **[9]** Object Management Group — OMG (2017). Unified Modeling Language (UML) Specification Version 2.5.1 (Use Case, Activity, Sequence, Class Diagrams). — [https://www.omg.org/spec/UML/2.5.1/](https://www.omg.org/spec/UML/2.5.1/)
- **[10]** Google web.dev (2025). Progressive Web Apps (PWA) Architecture — Web App Manifest & Cross-Device Installation. — [https://web.dev/explore/progressive-web-apps](https://web.dev/explore/progressive-web-apps)
- **[11]** Google AI for Developers (2025). Gemini API Documentation — Generating Content with Live Retrieval-Augmented Context (RAG). — [https://ai.google.dev/gemini-api/docs](https://ai.google.dev/gemini-api/docs)
- **[12]** Cloudflare Developers (2025). Cloudflare Tunnel (cloudflared) — Secure Outbound-Only Public HTTPS Exposure for Local Servers. — [https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/](https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/)
