# CHƯƠNG 1: PHÁT BIỂU BÀI TOÁN & KHẢO SÁT HIỆN TRẠNG

## 1.1. Bối cảnh và Nội dung Đề tài

**NexSpace Hub** là tổ hợp Không gian Làm việc Chung (Coworking Space) và Trung tâm Tổ chức Sự kiện công nghệ cao với hai cơ sở đầu tiên tại Quận 1 và TP. Thủ Đức (TP. Hồ Chí Minh). NexSpace cung cấp đa dạng tài nguyên theo giờ:
- **Hot Desk & Dedicated Desk:** Bàn làm việc cá nhân linh hoạt và bàn cố định có màn hình 4K.
- **Meeting Room & Podcast Studio:** Phòng họp thông minh 6–12 người và phòng thu âm tiêu âm.
- **Event Hall:** Hội trường sự kiện sức chứa 50–80 khách kèm cho thuê thiết bị trình chiếu, âm thanh, livestream.
- **Smart Pantry POS:** Quầy cà phê, đồ ăn nhẹ và gói Teabreak sự kiện giao tận phòng.

Ban Điều Hành yêu cầu xây dựng một **Hệ thống Thông tin Quản lý Toàn diện** với **2 phân hệ tách biệt**:
1. **Cổng Khách hàng (Customer Portal):** Cho phép khách vãng lai/thành viên xem bản đồ mặt bằng 2D trực quan theo khung giờ, đặt chỗ/phòng họp/sự kiện, chọn thiết bị đi kèm, áp dụng Voucher hoặc trừ Ví Credit giờ họp, nhận mã **QR Pass**, theo dõi điểm tích lũy và lịch sử giao dịch.
2. **Cổng Quản trị & Điều hành Nội bộ (Staff & Admin Portal):** Cho phép nhân viên các phòng ban thao tác đúng phân quyền động (RBAC): điều phối mặt bằng 2D, quét mã QR Check-in/Check-out & tính phí quá giờ (Overtime), bán hàng POS Pantry, quản lý bảo trì thiết bị, chấm công & tính lương, sao lưu dữ liệu và xem báo cáo tài chính trực quan.

---

## 1.2. Khảo sát Hiện trạng

### 1.2.1. Sơ đồ Cơ cấu Phòng ban

```mermaid
flowchart TD
    NS["Tổ hợp NexSpace Hub"]
    NS --> BDH["Ban Điều Hành<br/>(Quản trị viên / Quản lý cơ sở)"]
    NS --> VHLT["Phòng Vận Hành & Lễ Tân<br/>(Lễ tân / Điều phối / POS)"]
    NS --> SKKD["Phòng Sự Kiện & Kinh Doanh<br/>(Điều phối sự kiện / CSKH / Marketing)"]
    NS --> KTTB["Phòng Kỹ Thuật & Thiết Bị<br/>(Kỹ thuật viên hạ tầng & bảo trì)"]
    NS --> TCNS["Phòng Tài Chính & Nhân Sự<br/>(Kế toán / Chấm công & Lương)"]
```

### 1.2.2. Các Quy trình Nghiệp vụ Hiện tại
1. **Nghiệp vụ Đặt chỗ & Điều phối Không gian:** Khách nhắn tin hoặc gọi lễ tân hỏi phòng trống → Lễ tân kiểm tra file Excel lịch đặt → Báo giá thủ công theo khung giờ và hạng thành viên → Khi khách đến không có QR nên xác minh chậm, khó kiểm soát giờ ra dẫn đến thất thoát phí quá giờ (Overtime).
2. **Nghiệp vụ Cho thuê Thiết bị & Bảo trì:** Thiết bị (máy chiếu, loa, SmartBoard) ghi sổ mượn tay; khi bàn/phòng bị hỏng ổ điện hoặc máy lạnh, lễ tân vẫn lỡ đặt cho khách do không đồng bộ trạng thái bảo trì.
3. **Nghiệp vụ Quầy Pantry & Teabreak:** Ghi bill giấy, không tự động trừ kho dẫn đến thiếu nguyên liệu giờ cao điểm; chưa cộng điểm tích lũy thống nhất với hóa đơn đặt phòng.
4. **Nghiệp vụ Chăm sóc Thành viên & Gói Credit:** Quy định tích **1 điểm / 10.000 VNĐ** với 3 hạng:
   - `0 – 999 điểm`: **Starter Member** (0% chiết khấu, tặng 2 giờ Credit khởi đầu).
   - `1.000 – 2.999 điểm`: **Pro Creator** (chiết khấu 8%, tặng 8 giờ Credit/tháng).
   - `Từ 3.000 điểm trở lên`: **Enterprise VIP** (chiết khấu 15%, tặng 20 giờ Credit/tháng).
5. **Nghiệp vụ Nhân sự, Chấm công & Kế toán:** Chấm công bằng bảng giấy cuối tháng mới tổng hợp, hay nhầm giờ trễ và tính lương chậm; báo cáo doanh thu tổng hợp rời rạc giữa Booking và Pantry.

---

## 1.3. Kế hoạch và Ghi nhận Phỏng vấn Khảo sát

### Bảng Kế hoạch Phỏng vấn
| STT | Chủ đề khảo sát | Đối tượng phỏng vấn | Mục tiêu thu thập |
| :-: | :--- | :--- | :--- |
| 1 | Quy trình đặt phòng & Định giá động | Quản lý cơ sở | Quy tắc giờ vàng, cuối tuần, chống đặt trùng và chính sách hủy/đổi |
| 2 | Check-in/Check-out & Phí quá giờ | Trưởng nhóm Lễ tân | Thời gian ân hạn (grace period) và công thức tính phí quá giờ |
| 3 | Quản lý thiết bị & Sự cố phòng | Kỹ thuật viên trưởng | Quy trình khóa không gian khi hỏng và mở lại sau khi sửa xong |
| 4 | Chính sách thành viên & Ví Credit | Điều phối Sự kiện | Cách tích điểm, nâng hạng tự động, quy đổi Credit và điều kiện Voucher |
| 5 | Chấm công, Lương & Báo cáo | Kế toán – Nhân sự | Quy định đi trễ, đơn giá giờ theo chức vụ và các mẫu báo cáo cần xuất |

### Ghi nhận Câu hỏi & Trả lời trọng tâm
| Chủ đề | Câu hỏi khảo sát | Ghi nhận thực tế từ đại diện NexSpace |
| :--- | :--- | :--- |
| **Định giá động** | Giá phòng có thay đổi theo khung giờ không? | Có. Sáng sớm (7h–9h ngày thường) giảm 15% (`x0.85`); giờ vàng (13h–17h) tăng 15% (`x1.15`); Hội trường cuối tuần tăng 25% (`x1.25`). |
| **Overtime** | Khách ngồi quá giờ đặt thì xử lý thế nào? | Ân hạn miễn phí 15 phút đầu. Nếu vượt quá 15 phút sẽ tính phụ phí theo số phút vượt nhân với `1.5 lần` đơn giá giờ của không gian đó. |
| **Bảo trì** | Khi một bàn hoặc phòng gặp sự cố điện/mạng? | Kỹ thuật viên lập phiếu bảo trì mức `High/Critical` thì hệ thống phải **khóa ngay** vị trí đó trên bản đồ để khách không đặt nhầm; khi đổi trạng thái `Resolved` thì tự mở lại. |
| **Tồn kho Pantry** | Làm sao tránh hết món bất ngờ? | Mỗi món có ngưỡng cảnh báo (`LowStockThreshold`); khi tồn kho `<= ngưỡng` phải cảnh báo đỏ ngay trên Dashboard và màn hình POS. |
| **Đa cơ sở** | Tương lai có mở thêm chi nhánh không? | Có. Hệ thống bắt buộc thiết kế sẵn bảng Chi nhánh (`Branches`) để quản lý tập trung nhiều cơ sở trên một cơ sở dữ liệu duy nhất. |

---

## 1.4. Đánh giá Hiện trạng
- **Thiếu:** Thiếu công cụ xem mặt bằng trực quan theo thời gian thực; thiếu cơ chế khóa chống đặt trùng khi nhiều nhân viên/khách đặt cùng lúc; thiếu cảnh báo tồn kho và theo dõi bảo trì.
- **Kém hiệu lực:** Quy trình đặt phòng, bán nước và chấm công rời rạc gây sai sót số liệu doanh thu và mất nhiều thời gian tra cứu lịch sử khách hàng.
- **Tốn kém:** Tốn nhân lực trực tổng đài báo phòng trống thủ công và thất thoát doanh thu do không kiểm soát được thời gian sử dụng vượt khung (Overtime).

---

## 1.5. Xác định Yêu cầu, Ràng buộc & Chọn lựa Phương án Thiết kế

### 1.5.1. Danh mục Yêu cầu Hệ thống
| Mã | Phân loại | Mô tả yêu cầu |
| :-: | :--- | :--- |
| **Y1** | Căn bản | Lưu trữ tập trung toàn bộ dữ liệu: Chi nhánh, Không gian, Thiết bị, Thành viên, Nhân sự, Đặt chỗ, POS, Bảo trì. |
| **Y2** | Căn bản | Bản đồ mặt bằng 2D tương tác thể hiện trực quan trạng thái Trống / Đã đặt / Đang sử dụng / Bảo trì theo khung giờ. |
| **Y3** | Căn bản | Kiểm tra chống trùng lịch tự động (Concurrency Guard) và tính giá động theo khung giờ/hạng thành viên/Voucher/Credit. |
| **Y4** | Căn bản | Cấp mã **QR Pass** cho từng đơn đặt chỗ; hỗ trợ Check-in, Check-out và tự động tính phí Overtime. |
| **Y5** | Căn bản | Quản lý quầy POS Pantry trừ kho tự động, cộng điểm tích lũy và nâng hạng thành viên tự động. |
| **Y6** | Căn bản | Phân quyền động (RBAC) theo ma trận Chức vụ × Chức năng; tách riêng Cổng Khách hàng và Cổng Nhân viên. |
| **Y7** | Cần thiết | Quản lý Chấm công vào/ra ca, phát hiện đi trễ và tự động tính bảng lương nhân viên. |
| **Y8** | Cần thiết | Quản lý Phiếu bảo trì sự cố đồng bộ trạng thái không gian/thiết bị. |
| **Y9** | Cần thiết | Cảnh báo tồn kho Pantry sắp hết và cập nhật trạng thái mặt bằng **Realtime (SignalR)** giữa các máy. |
| **Y10** | Cần thiết | Hệ thống Báo cáo tài chính, hiệu suất sử dụng không gian, xuất file CSV/Excel và in báo cáo chuẩn A4. |
| **Y11** | Mong muốn | Bảo mật nâng cao: Băm mật khẩu có muối (SHA256), xác thực phiên bằng JWT Token. |
| **Y12** | Mong muốn | Hỗ trợ đa ngôn ngữ giao diện (**Tiếng Việt / English**) chuyển đổi tức thì. |
| **Y13** | Mong muốn | Sao lưu dữ liệu cấu hình & nghiệp vụ ra tệp Snapshot và phục hồi nhanh từ giao diện Admin. |

### 1.5.2. Các Ràng buộc của Hệ thống
- **R1:** Tổng chi phí triển khai phần mềm & hạ tầng ban đầu tối ưu (dùng SQL Server Express & mã nguồn mở .NET/React).
- **R2:** Hỗ trợ truy cập đồng thời từ nhiều thiết bị (PC quầy lễ tân, máy tính bảng kỹ thuật viên, điện thoại khách hàng).
- **R3:** Giao diện trực quan, dễ thao tác cho cả nhân viên mới và khách hàng tự đặt chỗ.
- **R4:** Dễ bảo trì, tách lớp rõ ràng (Presentation – Business/API – Data Access) và có tài liệu API chuẩn OpenAPI/Swagger.

### 1.5.3. Ma trận Đánh giá & Chọn Phương án Thiết kế

| Tiêu chí | Trọng số | Phương án A (Desktop WinForms cục bộ) | Phương án B (Desktop WPF + LAN SQL Server) | **Phương án C (ASP.NET Core API + SQL Server + React Realtime)** |
| :--- | :-: | :-: | :-: | :-: |
| Đáp ứng Y1 → Y6 (Cốt lõi) | 30 | 3 (90) | 4 (120) | **5 (150)** |
| Đáp ứng Y7 → Y10 (Nâng cao & Realtime) | 25 | 2 (50) | 3 (75) | **5 (125)** |
| Đáp ứng Y11 → Y13 (Bảo mật, i18n, Backup) | 15 | 2 (30) | 4 (60) | **5 (75)** |
| Truy cập đa nền tảng & Đồng thời (R2) | 15 | 1 (15) | 3 (45) | **5 (75)** |
| Khả năng mở rộng & Chi phí (R1, R4) | 15 | 4 (60) | 4 (60) | **5 (75)** |
| **TỔNG ĐIỂM (Thang 500)** | **100** | **245** | **360** | **500 (ĐƯỢC CHỌN)** |

**Kết luận:** Chọn **Phương án C** — Giữ trọn nền tảng tin cậy **C# .NET + Microsoft SQL Server** của hệ thống doanh nghiệp, đồng thời đột phá lên kiến trúc **Web Full-stack Realtime (ASP.NET Core + SignalR + React TypeScript)** để đáp ứng hoàn hảo 100% yêu cầu chức năng và phi chức năng.
