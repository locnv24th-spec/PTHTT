# BÁO CÁO PHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN QUY MÔ DOANH NGHIỆP
## ĐỀ TÀI: HỆ SINH THÁI SHOWROOM XE XĂNG & XE ĐIỆN TÍCH HỢP AI COPILOT, MOBILE APP & DMS/ERP (**AUTOVERSE ENTERPRISE**)

---

## 1. Tầm nhìn Đột phá & Quy mô Doanh nghiệp
**AutoVerse Enterprise** được thiết kế theo mô hình tập đoàn phân phối & dịch vụ ô tô đa thương hiệu hiện đại (kết hợp tinh hoa của *Tesla Direct Digital Showroom*, *Porsche Studio Configurator* và *Dealer Management System - DMS/ERP*), vận hành đồng bộ **3 nền tảng trên 1 nguồn dữ liệu duy nhất**:
1. **Central Online Server (`AutoVerse.Api` — C# ASP.NET Core 8 + SQL Server Express 24 bảng 3NF + SignalR Realtime):** Lắng nghe trên `0.0.0.0:5290`, phục vụ REST API bảo mật JWT, kho ảnh studio, tài liệu Swagger OpenAPI và đồng bộ WebSocket thời gian thực.
2. **Luxury Web Showroom & Enterprise ERP (`autoverse-web` — Cổng `5173`):** Giao diện cao cấp tông Obsidian & Champagne Gold cho khách hàng trưng bày/cấu hình xe xăng & xe điện, so sánh TCO 5 năm, trò chuyện cùng **AI Copilot**, đồng thời tích hợp trọn bộ **8 phân hệ Quản trị Doanh nghiệp (BI, Kho VIN, CRM, Hợp đồng/Trả góp, Xưởng 5S & Sạc EV, Lương Hoa hồng, Phân tích AI, RBAC & Backup)**.
3. **Synced Mobile App PWA (`autoverse-mobile` — Cổng `5174`):** Ứng dụng di động có thể cài trực tiếp lên màn hình chính điện thoại (PWA `manifest.json`), đồng bộ tức thời mọi đơn đặt cọc VIN, mã QR lái thử, trạng thái trạm sạc 350kW và lịch sử tư vấn AI Copilot với Web & ERP.

## 2. Bộ Sơ đồ Thiết kế Draw.io Đi kèm (`docs/diagrams/`)
Mở trực tiếp các tệp `.drawio` bằng https://app.diagrams.net hoặc trong VS Code để xem, chỉnh sửa và xuất ảnh độ phân giải cao chèn vào báo cáo Word/PDF:
- **Sơ đồ 1 — ERD 24 Bảng chuẩn hóa 3NF:** `docs/diagrams/01_ERD_AutoVerse_24_Tables.drawio`
- **Sơ đồ 2 — Kiến trúc Vận hành Hệ thống & Note File Code:** `docs/diagrams/02_System_Architecture_And_CodeMap.drawio`
- **Sơ đồ 3 — Luồng Nghiệp vụ End-to-End & Đồng bộ Realtime:** `docs/diagrams/03_UML_EndToEnd_Flow_And_Sync.drawio`
- **Bảng đối chiếu File Mã nguồn chi tiết:** `docs/CODE_MAP_CHUC_NANG_VA_FILE.md`

## 3. Kiến trúc AI Copilot Đồng hành (`AiAdvisorService.cs`)
- Hoạt động ở chế độ **Hybrid Live-DB RAG**: tự động phân tích câu hỏi tiếng Việt (ngân sách, số chỗ ngồi, so sánh xe điện vs xe xăng, tính TCO 5 năm, tính trả góp 8.5%/năm, kiểm tra số khung VIN còn trong kho, ưu đãi trước bạ 0% EV) dựa trên dữ liệu thời gian thực từ SQL Server.
- Hỗ trợ cắm thêm **Gemini API Key** ngay trong mục *Quản trị ERP → Cấu hình Hệ thống* để nâng cấp khả năng sinh ngôn ngữ tự nhiên mở rộng mà không cần sửa code.
- Lưu trữ toàn bộ lịch sử vào bảng `AiConversations` kèm thẻ nhận diện kênh (`Web` / `MobileApp`) để đội Marketing & Ban Giám Đốc phân tích xu hướng tìm kiếm của khách hàng.
