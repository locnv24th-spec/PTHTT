# BÁO CÁO ĐỒ ÁN MÔN HỌC: PHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN
## ĐỀ TÀI: HỆ SINH THÁI SHOWROOM XE XĂNG & XE ĐIỆN TÍCH HỢP AI COPILOT, MOBILE APP ĐỒNG BỘ & QUẢN TRỊ DOANH NGHIỆP (AUTOVERSE ENTERPRISE)

> **Bản Word chuẩn định dạng nộp bài (có Mục lục & Danh mục Hình ảnh bấm nhảy trang):** [BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx](./BAO_CAO_DO_AN_AUTOVERSE_ENTERPRISE.docx)  
> **Bộ 3 sơ đồ Draw.io có Note chỉ rõ từng File Code:** [01_ERD_AutoVerse_24_Tables.drawio](./diagrams/01_ERD_AutoVerse_24_Tables.drawio) • [02_System_Architecture_And_CodeMap.drawio](./diagrams/02_System_Architecture_And_CodeMap.drawio) • [03_UML_EndToEnd_Flow_And_Sync.drawio](./diagrams/03_UML_EndToEnd_Flow_And_Sync.drawio)

---

## MỤC LỤC (BẤM ĐỂ NHẢY TRỰC TIẾP ĐẾN NỘI DUNG)
- [CHƯƠNG 1: Phát biểu bài toán, Khảo sát & Chọn phương án](#chuong-1)
- [CHƯƠNG 2: Phân tích Hệ thống kết hợp DFD, UML 2.0 & Đồng bộ Realtime](#chuong-2)
- [CHƯƠNG 3: Phân tích Thiết kế Cơ sở dữ liệu 24 Bảng 3NF (AutoVerseDB)](#chuong-3)
- [CHƯƠNG 4: Kiến trúc Kỹ thuật, AI Copilot & Bản đồ Mã nguồn (Code Map)](#chuong-4)
- [CHƯƠNG 5: Thiết kế Giao diện & Kết quả Thực nghiệm (8 Ảnh thực tế)](#chuong-5)
- [CHƯƠNG 6: Kết luận, Triển khai Online Server & Quy trình GitHub](#chuong-6)
- [TÀI LIỆU THAM KHẢO (10 Nguồn chính thức có Link thật)](#tai-lieu-tham-khao)

### DANH MỤC HÌNH ẢNH & SƠ ĐỒ (BẤM NHẢY TỚI HÌNH)
- [Hình 1: Sơ đồ Tổng quan Cơ sở dữ liệu ERD 24 bảng chuẩn hóa 3NF (AutoVerseDB)](#fig_1)
- [Hình 2: Kiến trúc vận hành 3 tầng Online Server + Web + Mobile App + AI Copilot kèm ghi chú File Code](#fig_2)
- [Hình 3: Luồng vận hành End-to-End 5 bước & Cơ chế đồng bộ Realtime SignalR](#fig_3)
- [Hình 4: Giao diện Trang chủ Luxury Showroom Xe Xăng & Xe Điện (Web :5173) với trạng thái LIVE SYNC](#fig_4)
- [Hình 5: Danh mục Showroom & Ma trận So sánh Song song 3 Dòng xe (Điện EV vs Hybrid vs Xăng)](#fig_5)
- [Hình 6: Biểu đồ So sánh Chi phí Sở hữu 5 Năm (TCO) & Bảng Lịch Trả góp Ngân hàng từng năm](#fig_6)
- [Hình 7: Trợ lý AutoVerse AI Copilot phân tích TCO Xe Điện vs Xe Xăng và đề xuất thẻ xe trực tiếp từ SQL Server](#fig_7)
- [Hình 8: Trung tâm Điều hành Doanh nghiệp (Executive BI Dashboard) — Doanh thu, Lợi nhuận, Kho VIN & Đồng bộ Mobile App](#fig_8)
- [Hình 9: Chức năng Xuất & In Hợp đồng Đặt cọc – Mua bán Xe Ô tô chuẩn khổ A4 từ Cổng ERP](#fig_9)
- [Hình 10: Ma trận Phân quyền Động RBAC (16 Chức năng × 6 Vai trò), Cấu hình Động & Sao lưu JSON](#fig_10)
- [Hình 11: Ứng dụng Di động AutoVerse Mobile App (PWA :5174) đồng bộ chung nguồn dữ liệu SQL Server & SignalR](#fig_11)

---

<a id="chuong-1"></a>
## CHƯƠNG 1: PHÁT BIỂU BÀI TOÁN, KHẢO SÁT & CHỌN PHƯƠNG ÁN
Theo **Nghị định 51/2025/NĐ-CP** (ngày 01/03/2025) [1], ô tô điện chạy pin tại Việt Nam tiếp tục được **miễn 100% lệ phí trước bạ (0%) đến hết 28/02/2027**, đồng thời theo báo cáo **IEA Global EV Outlook 2025** [2], nhu cầu so sánh tổng chi phí sở hữu (TCO) giữa xe điện và xe xăng tăng mạnh. AutoVerse Enterprise giải quyết trọn vẹn bài toán kinh doanh xe xăng & xe điện ở quy mô doanh nghiệp đa chi nhánh (3 Showroom 5S, 5 phòng ban, 24 bảng CSDL).

<a id="chuong-2"></a>
## CHƯƠNG 2: PHÂN TÍCH HỆ THỐNG KẾT HỢP (DFD, UML 2.0 & ĐỒNG BỘ REALTIME)
Hệ thống vận hành xuyên suốt 5 bước từ AI Tư vấn → Cấu hình xe & Số khung VIN → Lái thử QR / Đặt cọc chống trùng → Duyệt ERP & In Hợp đồng A4 → Hậu mãi Xưởng 5S & Trạm sạc 350kW, đồng bộ thời gian thực qua SignalR Hub (`/hubs/autoverse`) [3].

<a id="fig_3"></a>
![Hình 3: Luồng vận hành End-to-End 5 bước & Cơ chế đồng bộ Realtime SignalR](./images/diagram_03_endtoend_sync.png)
*Hình 3: Luồng vận hành End-to-End 5 bước & Cơ chế đồng bộ Realtime SignalR — Nguồn: Thiết kế bởi nhóm tác giả (khớp file docs/diagrams/03_UML_EndToEnd_Flow_And_Sync.drawio)*

<a id="chuong-3"></a>
## CHƯƠNG 3: PHÂN TÍCH THIẾT KẾ CƠ SỞ DỮ LIỆU 24 BẢNG 3NF (AUTOVERSEDB)
Triển khai thực tế trên **Microsoft SQL Server Express** [5] với 24 bảng chuẩn hóa 3NF, 2 Views tổng hợp (`vw_SalesByFuelType`, `vw_EmployeePayrollCommission`) và Stored Procedure tự nâng hạng VIP (`sp_UpgradeCustomerVipTier`).

<a id="fig_1"></a>
![Hình 1: Sơ đồ Tổng quan Cơ sở dữ liệu ERD 24 bảng chuẩn hóa 3NF (AutoVerseDB)](./images/diagram_01_erd_24_tables.png)
*Hình 1: Sơ đồ Tổng quan Cơ sở dữ liệu ERD 24 bảng chuẩn hóa 3NF (AutoVerseDB) — Nguồn: Thiết kế bởi nhóm tác giả (khớp file docs/diagrams/01_ERD_AutoVerse_24_Tables.drawio & database/01_schema.sql)*

<a id="chuong-4"></a>
## CHƯƠNG 4: KIẾN TRÚC KỸ THUẬT, AI COPILOT & BẢN ĐỒ MÃ NGUỒN (CODE MAP)
Chi tiết đối chiếu 15 chức năng ↔ đường dẫn file mã nguồn xem thêm tại [CODE_MAP_CHUC_NANG_VA_FILE.md](./CODE_MAP_CHUC_NANG_VA_FILE.md).

<a id="fig_2"></a>
![Hình 2: Kiến trúc vận hành 3 tầng Online Server + Web + Mobile App + AI Copilot kèm ghi chú File Code](./images/diagram_02_system_architecture.png)
*Hình 2: Kiến trúc vận hành 3 tầng Online Server + Web + Mobile App + AI Copilot kèm ghi chú File Code — Nguồn: Thiết kế bởi nhóm tác giả (khớp file docs/diagrams/02_System_Architecture_And_CodeMap.drawio)*

<a id="chuong-5"></a>
## CHƯƠNG 5: THIẾT KẾ GIAO DIỆN & KẾT QUẢ THỰC NGHIỆM (ẢNH CHỤP THỰC TẾ)

<a id="fig_4"></a>
![Hình 4: Giao diện Trang chủ Luxury Showroom Xe Xăng & Xe Điện (Web :5173) với trạng thái LIVE SYNC](./images/screen_01_hero_showroom.png)
**Hình 4: Giao diện Trang chủ Luxury Showroom Xe Xăng & Xe Điện (Web :5173) với trạng thái LIVE SYNC**  
*Nguồn: Ảnh chụp thực tế từ hệ thống AutoVerse Web (src/autoverse-web/src/components/ShowroomPage.tsx)*

<a id="fig_5"></a>
![Hình 5: Danh mục Showroom & Ma trận So sánh Song song 3 Dòng xe (Điện EV vs Hybrid vs Xăng)](./images/screen_02_vehicles_compare.png)
**Hình 5: Danh mục Showroom & Ma trận So sánh Song song 3 Dòng xe (Điện EV vs Hybrid vs Xăng)**  
*Nguồn: Ảnh chụp thực tế từ hệ thống AutoVerse Web (src/autoverse-web/src/components/CompareAndFinanceSection.tsx)*

<a id="fig_6"></a>
![Hình 6: Biểu đồ So sánh Chi phí Sở hữu 5 Năm (TCO) & Bảng Lịch Trả góp Ngân hàng từng năm](./images/screen_03_tco_loan.png)
**Hình 6: Biểu đồ So sánh Chi phí Sở hữu 5 Năm (TCO) & Bảng Lịch Trả góp Ngân hàng từng năm**  
*Nguồn: Ảnh chụp thực tế từ hệ thống AutoVerse Web (API /api/vehicles/tco-compare & /api/vehicles/loan-schedule)*

<a id="fig_7"></a>
![Hình 7: Trợ lý AutoVerse AI Copilot phân tích TCO Xe Điện vs Xe Xăng và đề xuất thẻ xe trực tiếp từ SQL Server](./images/screen_04_ai_copilot.png)
**Hình 7: Trợ lý AutoVerse AI Copilot phân tích TCO Xe Điện vs Xe Xăng và đề xuất thẻ xe trực tiếp từ SQL Server**  
*Nguồn: Ảnh chụp thực tế từ hệ thống (src/AutoVerse.Api/Services/AiAdvisorService.cs & AiCopilotWidget.tsx)*

<a id="fig_8"></a>
![Hình 8: Trung tâm Điều hành Doanh nghiệp (Executive BI Dashboard) — Doanh thu, Lợi nhuận, Kho VIN & Đồng bộ Mobile App](./images/screen_05_erp_bi.png)
**Hình 8: Trung tâm Điều hành Doanh nghiệp (Executive BI Dashboard) — Doanh thu, Lợi nhuận, Kho VIN & Đồng bộ Mobile App**  
*Nguồn: Ảnh chụp thực tế từ Cổng ERP (src/autoverse-web/src/components/EnterpriseErpPortal.tsx)*

<a id="fig_9"></a>
![Hình 9: Chức năng Xuất & In Hợp đồng Đặt cọc – Mua bán Xe Ô tô chuẩn khổ A4 từ Cổng ERP](./images/screen_06_erp_contract.png)
**Hình 9: Chức năng Xuất & In Hợp đồng Đặt cọc – Mua bán Xe Ô tô chuẩn khổ A4 từ Cổng ERP**  
*Nguồn: Ảnh chụp thực tế từ Cổng ERP (src/AutoVerse.Api/Controllers/SalesController.cs & EnterpriseErpPortal.tsx)*

<a id="fig_10"></a>
![Hình 10: Ma trận Phân quyền Động RBAC (16 Chức năng × 6 Vai trò), Cấu hình Động & Sao lưu JSON](./images/screen_07_erp_rbac.png)
**Hình 10: Ma trận Phân quyền Động RBAC (16 Chức năng × 6 Vai trò), Cấu hình Động & Sao lưu JSON**  
*Nguồn: Ảnh chụp thực tế từ Cổng ERP (src/AutoVerse.Api/Controllers/EnterpriseController.cs)*

<a id="fig_11"></a>
![Hình 11: Ứng dụng Di động AutoVerse Mobile App (PWA :5174) đồng bộ chung nguồn dữ liệu SQL Server & SignalR](./images/screen_08_mobile_app.png)
**Hình 11: Ứng dụng Di động AutoVerse Mobile App (PWA :5174) đồng bộ chung nguồn dữ liệu SQL Server & SignalR**  
*Nguồn: Ảnh chụp thực tế từ Mobile App PWA (src/autoverse-mobile/src/App.tsx & public/manifest.json)*

<a id="chuong-6"></a>
## CHƯƠNG 6: KẾT LUẬN, TRIỂN KHAI ONLINE SERVER & QUY TRÌNH GITHUB
- Khởi chạy trọn bộ Online Server (`0.0.0.0:5290`), Web (`:5173`) & Mobile App (`:5174`) bằng `..\start-online-ecosystem.ps1`.
- Mở đường hầm HTTPS công khai gửi giảng viên/khách truy cập từ xa bằng `..\start-public-tunnel.ps1` (Cloudflare Tunnel).

<a id="tai-lieu-tham-khao"></a>
## TÀI LIỆU THAM KHẢO (NGUỒN CHÍNH THỨC)
- **[1] Chính phủ Nước CHXHCN Việt Nam (2025)** — *Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 sửa đổi, bổ sung Nghị định 10/2022/NĐ-CP tiếp tục áp dụng lệ phí trước bạ 0% cho ô tô điện chạy pin đến 28/02/2027*: [https://baochinhphu.vn/](https://baochinhphu.vn/)
- **[2] International Energy Agency — IEA (2025)** — *Global EV Outlook 2025 — Báo cáo xu hướng xe điện, pin và hạ tầng sạc toàn cầu*: [https://www.iea.org/reports/global-ev-outlook-2025](https://www.iea.org/reports/global-ev-outlook-2025)
- **[3] Microsoft Learn (2025)** — *Overview of ASP.NET Core SignalR — Kiến trúc đồng bộ thời gian thực WebSocket trên .NET 8*: [https://learn.microsoft.com/en-us/aspnet/core/signalr/index](https://learn.microsoft.com/en-us/aspnet/core/signalr/index)
- **[4] Microsoft Learn (2025)** — *Entity Framework Core Documentation — Mô hình ORM, Code-First/DB-First và Concurrency Token (RowVersion)*: [https://learn.microsoft.com/en-us/ef/core/](https://learn.microsoft.com/en-us/ef/core/)
- **[5] Microsoft Learn (2025)** — *Microsoft SQL Server Technical Documentation — Chuẩn hóa CSDL quan hệ, Views và Stored Procedures*: [https://learn.microsoft.com/en-us/sql/sql-server/](https://learn.microsoft.com/en-us/sql/sql-server/)
- **[6] Meta Open Source (2025)** — *React Official Documentation — Xây dựng giao diện SPA hiện đại với React 19 & TypeScript*: [https://react.dev/](https://react.dev/)
- **[7] IETF Network Working Group (2015)** — *RFC 7519 — JSON Web Token (JWT) Standard cho xác thực phiên không trạng thái*: [https://datatracker.ietf.org/doc/html/rfc7519](https://datatracker.ietf.org/doc/html/rfc7519)
- **[8] Object Management Group — OMG (2017)** — *Unified Modeling Language (OMG UML) Version 2.5.1 Specification*: [https://www.omg.org/spec/UML/](https://www.omg.org/spec/UML/)
- **[9] Google Chrome Developers / web.dev (2025)** — *Progressive Web Apps (PWA) — Kiến trúc ứng dụng di động cài đặt đa nền tảng*: [https://web.dev/explore/progressive-web-apps](https://web.dev/explore/progressive-web-apps)
- **[10] Google AI for Developers (2025)** — *Gemini API Documentation — Tích hợp mô hình ngôn ngữ lớn (LLM) với dữ liệu doanh nghiệp (RAG)*: [https://ai.google.dev/gemini-api/docs](https://ai.google.dev/gemini-api/docs)