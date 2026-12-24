# CHƯƠNG 4 & 5: KIẾN TRÚC KỸ THUẬT, ĐẶC TẢ MÀN HÌNH & KẾT LUẬN

---

## 4.1. Kiến trúc Hệ thống 3 Tầng Hiện đại (Clean 3-Layer + Realtime)

Hệ thống kết hợp mô hình **3-Layer kinh điển** (Presentation – Business Logic – Data Access) với kiến trúc **Client-Server REST API + SignalR WebSocket** để đáp ứng đa nền tảng và truy xuất đồng thời:

```mermaid
flowchart LR
    subgraph Client["Presentation Layer (React 19 + TypeScript + Tailwind CSS)"]
        CP["Cổng Khách hàng<br/>(Customer Portal)"]
        SP["Cổng Nhân viên & Quản trị<br/>(Staff & Admin Portal)"]
    end

    subgraph Server["Business Logic Layer (C# ASP.NET Core 8 Web API)"]
        AUTH["JWT Auth & RBAC Middleware"]
        CTRL["10 REST Controllers"]
        SVC["BookingPricingService<br/>AuthService"]
        HUB["SignalR SpaceHub<br/>(Realtime Broadcast)"]
    end

    subgraph Data["Data Access Layer (EF Core 8 + SQL Server)"]
        CTX["NexSpaceDbContext"]
        SQL[("Microsoft SQL Server Express<br/>NexSpaceDB — 21 Tables")]
    end

    CP & SP <-->|"HTTPS / JSON + JWT"| AUTH --> CTRL
    CP & SP <-->|"WebSocket Realtime"| HUB
    CTRL --> SVC --> CTX <--> SQL
    CTRL --> HUB
```

### Các Giải pháp Kỹ thuật Nổi bật
1. **Bảo mật:** Băm mật khẩu `SHA256` kèm salt (`NexSpace2026:`) và xác thực không trạng thái **JWT Bearer Token** chứa danh sách `perm` claims từ bảng `RolePermissions`.
2. **Đa ngôn ngữ (i18n):** Chuyển đổi tức thì toàn bộ giao diện giữa **Tiếng Việt (`VI`)** và **Tiếng Anh (`EN`)** không cần tải lại trang.
3. **Đồng bộ Realtime:** Mọi thao tác Đặt chỗ, Hủy đơn, Check-in/Check-out QR hoặc Khóa phòng bảo trì đều phát tín hiệu qua **SignalR (`/hubs/space`)** giúp Bản đồ 2D trên mọi trình duyệt tự động cập nhật ngay lập tức.

---

## 4.2. Sơ đồ Luồng Màn hình (2 Phân hệ Độc lập)

```mermaid
flowchart TD
    LOGIN["Màn hình Đăng nhập Dual-Portal<br/>(Chọn Cổng Nhân viên / Cổng Khách hàng / Đăng ký)"]

    LOGIN -->|"Đăng nhập Nhân viên"| STAFF_SHELL["Cổng Quản trị Nội bộ (Staff Portal)"]
    LOGIN -->|"Đăng nhập Khách hàng"| CUST_SHELL["Cổng Thành viên (Customer Portal)"]

    STAFF_SHELL --> S1["1. Dashboard KPI & Biểu đồ"]
    STAFF_SHELL --> S2["2. Bản đồ 2D & Đặt hộ"]
    STAFF_SHELL --> S3["3. Quét QR Check-in/out & Overtime"]
    STAFF_SHELL --> S4["4. Quản lý Không gian & Bảo trì"]
    STAFF_SHELL --> S5["5. Quầy POS Pantry & Tồn kho"]
    STAFF_SHELL --> S6["6. Thành viên, Credit & Khuyến mãi"]
    STAFF_SHELL --> S7["7. Nhân sự, Chấm công & Bảng lương"]
    STAFF_SHELL --> S8["8. Báo cáo Doanh thu (CSV / In A4)"]
    STAFF_SHELL --> S9["9. Quản trị RBAC, Tham số & Backup"]

    CUST_SHELL --> C1["1. Khám phá & Đặt chỗ trên Bản đồ 2D"]
    CUST_SHELL --> C2["2. Thẻ QR Pass & Lịch sử Đặt chỗ"]
    CUST_SHELL --> C3["3. Ví Credit, Hạng VIP & Ưu đãi"]
    CUST_SHELL --> C4["4. Hồ sơ cá nhân & Đổi mật khẩu"]
```

---

## 4.3. Đặc tả Biến cố các Màn hình Trọng tâm

### 4.3.1. Màn hình Đăng nhập & Chọn Cổng (`LoginPage`)
| STT | Điều kiện kích hoạt | Xử lý hệ thống | Ghi chú |
| :-: | :--- | :--- | :--- |
| 0 | Khởi động ứng dụng | Hiển thị form đăng nhập kèm 2 tab: **Cổng Nhân viên** và **Cổng Khách hàng**, cùng các nút **Đăng nhập nhanh Demo** (Admin, Lễ tân, Kỹ thuật, Kế toán, Khách VIP). | Hỗ trợ đổi ngôn ngữ VI/EN ngay từ màn hình login. |
| 1 | Bấm **Đăng nhập** | Gửi `POST /api/auth/login`. Nếu hợp lệ: lưu JWT Token, nạp danh sách quyền `permissions` và điều hướng vào Cổng tương ứng. | Nếu sai mật khẩu: báo lỗi cụ thể, không tải lại trang. |
| 2 | Chọn tab **Đăng ký thành viên** | Nhập Họ tên, Email, SĐT, Công ty, Mật khẩu → `POST /api/auth/register` tự động cấp mã `KHxxxx`, hạng `Starter` và tặng `2.0 giờ Credit`. | Kiểm tra trùng Email phía server. |

### 4.3.2. Màn hình Bản đồ Mặt bằng 2D Tương tác (`FloorplanView`)
| STT | Điều kiện kích hoạt | Xử lý hệ thống | Ghi chú |
| :-: | :--- | :--- | :--- |
| 0 | Mở màn hình / đổi Tầng / đổi Khung giờ | Gọi `GET /api/spaces/floorplan?floorLevel=...&startTime=...&endTime=...`. Render sơ đồ SVG tỷ lệ 1000×560 với mã màu: Xanh ngọc (*Trống*), Vàng (*Đã đặt*), Đỏ (*Đang sử dụng*), Xám gạch (*Bảo trì*). | Tự động lắng nghe sự kiện SignalR `FloorplanUpdated`. |
| 1 | Nhấp chọn 1 Không gian trống | Mở bảng chi tiết bên phải hiển thị sức chứa, tiện ích, đơn giá; cho phép chọn thiết bị thuê kèm, nhập mã Voucher và kéo số giờ Credit muốn trừ. | Tự gọi `POST /api/bookings/quote` mỗi khi tham số thay đổi. |
| 2 | Bấm **Xác nhận Đặt chỗ** | Gọi `POST /api/bookings`. Kiểm tra trùng lịch → Tạo Booking → Trừ Credit → Cộng điểm → Hiển thị **Modal QR Pass** có mã QR thực tế. | Bắt lỗi `409 Conflict` nếu trùng lịch. |

### 4.3.3. Màn hình Quét QR Check-in / Check-out & Overtime (`QrCheckInView`)
| STT | Điều kiện kích hoạt | Xử lý hệ thống | Ghi chú |
| :-: | :--- | :--- | :--- |
| 1 | Nhập mã `QrToken` (hoặc bấm chọn nhanh từ danh sách đơn trong ngày) → Bấm **Check-in** | Gọi `POST /api/bookings/qr-checkin`. Chuyển đơn sang `CheckedIn`, ghi nhận `ActualCheckIn`, cập nhật màu trên Floorplan 2D. | Chỉ chấp nhận đơn `Confirmed`. |
| 2 | Bấm **Check-out** (có tùy chọn *Mô phỏng quá giờ +45 phút* để kiểm thử Overtime) | Gọi `POST /api/bookings/qr-checkout`. Tính phút vượt qua mốc `OvertimeGraceMinutes` (15p) × `1.5` đơn giá giờ, cộng dồn vào hóa đơn & chuyển sang `Completed`. | Hiển thị biên lai chi tiết ngay sau khi check-out. |

### 4.3.4. Màn hình Quầy POS Pantry (`PantryPosView`)
| STT | Điều kiện kích hoạt | Xử lý hệ thống | Ghi chú |
| :-: | :--- | :--- | :--- |
| 0 | Mở màn hình | Tải danh sách món kèm thẻ cảnh báo đỏ với các món `StockQuantity <= LowStockThreshold`. | Có nút **+Nhập kho nhanh (+20)** ngay trên thẻ món. |
| 1 | Nhấp chọn món ăn/đồ uống | Thêm vào Giỏ hàng bên phải, tăng/giảm số lượng, chọn Khách hàng thành viên để tự động áp chiết khấu hạng VIP. | Hỗ trợ cả khách vãng lai. |
| 2 | Bấm **Thanh toán POS** | Gọi `POST /api/pantry/checkout`. Trừ tồn kho, lưu hóa đơn, cộng điểm tích lũy thành viên và làm mới lịch sử hóa đơn. | Chặn thanh toán nếu vượt quá tồn kho thực tế. |

### 4.3.5. Màn hình Quản trị Phân quyền RBAC & Sao lưu (`AdminSettingsView`)
| STT | Điều kiện kích hoạt | Xử lý hệ thống | Ghi chú |
| :-: | :--- | :--- | :--- |
| 1 | Tích/Bỏ tích ô Checkbox trong ma trận `Chức vụ × 15 Chức năng` | Gọi `PUT /api/admin/rbac-matrix` lưu trực tiếp vào bảng `RolePermissions`. Khi nhân viên chức vụ đó đăng nhập sẽ chỉ thấy các menu được cấp. | Trực quan tương đương màn hình Quyền hạn của Tiny Cinema. |
| 2 | Chỉnh sửa tham số động (`SystemParameters`) | Gọi `PUT /api/admin/parameters` cập nhật tức thời hệ số Overtime, điểm thưởng, giá trị Credit mà không cần sửa code. | Có ghi thời gian cập nhật gần nhất. |
| 3 | Bấm **Sao lưu dữ liệu (Export JSON)** / **Phục hồi tham số** | Tải tệp `NexSpaceDB_Backup_yyyyMMdd.json` về máy hoặc chọn tệp JSON để khôi phục tham số hệ thống. | Hoạt động an toàn trên mọi cấu hình phân quyền Windows. |

---

## 5. KẾT LUẬN & HƯỚNG PHÁT TRIỂN

### 5.1. Kết quả Đạt được
- Hoàn thành trọn vẹn quy trình **Phân tích – Thiết kế – Cài đặt – Kiểm thử** cho hệ thống **NexSpace Hub** với 21 bảng SQL Server 3NF, 10 nhóm REST API (tài liệu Swagger đầy đủ), đồng bộ SignalR Realtime và giao diện React TypeScript 2 cổng chuyên nghiệp.
- **Khắc phục triệt để 100% hạn chế của 2 báo cáo mẫu gốc:**
  1. Đã hoàn thiện nghiệp vụ **Chấm công & Tính lương** hoàn chỉnh (thay vì chỉ dừng ở mức giao diện).
  2. Đã hoàn thiện **Quản lý Thiết bị & Phiếu Bảo trì** đồng bộ khóa/mở không gian trên bản đồ 2D.
  3. Đã xử lý **truy xuất đồng thời nhiều người dùng** qua kiến trúc Web Client-Server + Concurrency Check + SignalR.
  4. Đã thiết kế sẵn kiến trúc **Đa chi nhánh (`Branches`)**.

### 5.2. Hướng Phát triển Tương lai
- Tích hợp cổng thanh toán trực tuyến thật (**VNPay / MoMo / VietQR Webhook**) tự động đối soát giao dịch.
- Kết nối khóa cửa thông minh IoT (**Smart Lock / NFC**) tự động mở cửa phòng họp khi mã `QrToken` đang trong khung giờ `CheckedIn`.
- Ứng dụng AI dự báo khung giờ cao điểm và tự động đề xuất mức giá linh hoạt tối ưu doanh thu.

### 5.3. Tài liệu Tham khảo
1. Nguyễn Văn Ba (2005), *Phân tích và thiết kế hệ thống thông tin* & *Phát triển hệ thống hướng đối tượng với UML 2.0*, NXB ĐHQG Hà Nội.
2. Microsoft Learn (2025), *ASP.NET Core 8 Web API, Entity Framework Core & SignalR Documentation*.
3. React & TypeScript Official Documentation (2025).
