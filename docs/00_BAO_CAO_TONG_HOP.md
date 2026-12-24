# BÁO CÁO ĐỒ ÁN MÔN HỌC
## PHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN

---

> **ĐỀ TÀI:**
> # PHÂN TÍCH, THIẾT KẾ VÀ XÂY DỰNG HỆ THỐNG QUẢN LÝ KHÔNG GIAN LÀM VIỆC CHUNG & TỔ CHỨC SỰ KIỆN THÔNG MINH (**NEXSPACE HUB**)

- **Mô hình báo cáo:** Kết hợp toàn diện chuẩn **Khảo sát – DFD – ERD – Đặc tả Màn hình chi tiết** (phong cách ĐH CNTT – UIT) và **UML 2.0 hướng đối tượng** (Use Case, Activity, Sequence, Class, State Machine – phong cách ĐH Bách Khoa).
- **Công nghệ cốt lõi:** C# ASP.NET Core 8 Web API + Entity Framework Core + Microsoft SQL Server Express (21 bảng chuẩn 3NF) + SignalR Realtime + React 19 TypeScript + Tailwind CSS.
- **Quy mô thực hiện:** Cá nhân thực hiện trọn gói theo tiêu chuẩn hệ thống cấp doanh nghiệp (tương đương dự án nhóm 3 thành viên).

---

## MỤC LỤC TỔNG HỢP BỘ TÀI LIỆU

| Chương | Nội dung chính | Tệp chi tiết |
| :---: | :--- | :--- |
| **Chương 1** | **Phát biểu bài toán & Khảo sát hiện trạng** *(Bối cảnh NexSpace, Sơ đồ phòng ban, Quy trình nghiệp vụ, Kế hoạch & Bảng hỏi phỏng vấn, Đánh giá hiện trạng, Yêu cầu Y1–Y16, Ràng buộc R1–R6, Ma trận chọn phương án A/B/C)* | [01_PHAT_BIEU_BAI_TOAN_KHAO_SAT.md](./01_PHAT_BIEU_BAI_TOAN_KHAO_SAT.md) |
| **Chương 2** | **Phân tích hệ thống kết hợp (DFD & UML 2.0)** *(BPC, DFD mức ngữ cảnh & mức đỉnh, Phân định Tự động/Thủ công, Use Case tổng quát & phân rã, Đặc tả Use Case, Activity, Sequence, Class 3 tầng, State Machine)* | [02_PHAN_TICH_UML_VA_DFD.md](./02_PHAN_TICH_UML_VA_DFD.md) |
| **Chương 3** | **Phân tích thiết kế Cơ sở dữ liệu (ERD & 3NF)** *(Biểu đồ ERD 21 bảng, Mô hình quan hệ Logic 3NF, Đặc tả chi tiết 21 bảng, Bảng tham số động, Views & Stored Procedures)* | [03_THIET_KE_CSDL_ERD.md](./03_THIET_KE_CSDL_ERD.md) |
| **Chương 4 & 5** | **Kiến trúc kỹ thuật, Đặc tả Màn hình & Kết luận** *(Clean 3-Layer + REST + SignalR, Sơ đồ luồng màn hình 2 cổng, Bảng đặc tả biến cố từng màn hình, Khắc phục hạn chế báo cáo mẫu, Hướng phát triển)* | [04_KIEN_TRUC_VA_DAC_TA_MAN_HINH.md](./04_KIEN_TRUC_VA_DAC_TA_MAN_HINH.md) |
| **Phụ lục** | **Hướng dẫn Triển khai, Chạy thử & Quản trị GitHub liên tục** *(Cài đặt, Tài khoản demo, Workflow Git/GitHub CLI chuẩn chuyên nghiệp)* | [05_HUONG_DAN_GITHUB_VA_TRIEN_KHAI.md](./05_HUONG_DAN_GITHUB_VA_TRIEN_KHAI.md) |

---

## ĐIỂM ĐỘT PHÁ SO VỚI CÁC BÁO CÁO MẪU TRUYỀN THỐNG

1. **Vượt khuôn khổ đề tài cũ:** Thay vì quản lý thư viện hay rạp phim truyền thống, **NexSpace Hub** giải quyết bài toán kinh tế chia sẻ hiện đại (Coworking Space + Smart Desk + Event Hall + Pantry POS + Equipment Rental).
2. **Bản đồ Mặt bằng 2D Tương tác (Interactive SVG Floorplan) & Realtime SignalR:** Tự động cập nhật trạng thái chỗ ngồi (*Trống / Đã đặt / Đang sử dụng / Bảo trì*) tức thì trên mọi trình duyệt — khắc phục triệt để hạn chế *"truy xuất đồng thời nhiều máy"* của phần mềm Desktop cũ.
3. **QR Pass Check-in / Check-out & Overtime Billing tự động:** Mỗi đơn đặt chỗ sinh mã QR duy nhất; khi check-out quá thời gian miễn phí (`OvertimeGraceMinutes`), hệ thống tự động tính phụ phí theo hệ số trong bảng `SystemParameters`.
4. **Định giá Động (Dynamic Pricing) & Ví Credit Giờ họp:** Tự động áp dụng hệ số giờ vàng / sáng sớm / cuối tuần, kết hợp chiết khấu Hạng thành viên (Starter / Pro / Enterprise VIP), Voucher khuyến mãi và trừ trực tiếp từ Ví Credit.
5. **Hoàn thiện triệt để 3 hạn chế lớn của báo cáo mẫu:**
   - Hoàn thiện **Chấm công vào/ra ca & Tính lương tự động** theo đơn giá chức vụ.
   - Hoàn thiện **Quản lý Thiết bị & Phiếu Bảo trì sự cố** (liên kết trực tiếp trạng thái khóa/mở không gian trên bản đồ 2D).
   - Thiết kế sẵn kiến trúc **Đa chi nhánh (`Branches`)**, sẵn sàng mở rộng thành chuỗi Coworking Space toàn quốc.
6. **Bảo mật & Quản trị cấp Doanh nghiệp:** Phân quyền động **RBAC** dạng ma trận Checkbox (`Chức vụ × 15 Chức năng`), băm mật khẩu SHA256 có muối, xác thực JWT Bearer, hỗ trợ **Đa ngôn ngữ (Tiếng Việt / English)** và **Sao lưu / Phục hồi dữ liệu JSON Snapshot**.
