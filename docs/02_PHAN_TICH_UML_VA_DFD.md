# CHƯƠNG 2: PHÂN TÍCH HỆ THỐNG KẾT HỢP (DFD & UML 2.0)

Chương này kết hợp cả hai phương pháp chuẩn mực của môn PTTKHTTT: **Mô hình hóa chức năng & luồng dữ liệu (BPC/DFD)** và **Mô hình hóa hướng đối tượng (UML 2.0)**.

---

## 2.1. Sơ đồ Phân cấp Chức năng (BPC)

```mermaid
flowchart TD
    ROOT["Hệ thống Quản lý NexSpace Hub"]
    ROOT --> M1["1. Quản trị & Hệ thống"]
    ROOT --> M2["2. Quản lý Tài nguyên"]
    ROOT --> M3["3. Vận hành Đặt chỗ & QR"]
    ROOT --> M4["4. Quầy POS Pantry"]
    ROOT --> M5["5. Thành viên & Khuyến mãi"]
    ROOT --> M6["6. Nhân sự & Báo cáo"]

    M1 --> M1a["Đăng nhập JWT & Đổi mật khẩu"]
    M1 --> M1b["Ma trận Phân quyền RBAC"]
    M1 --> M1c["Tham số & Sao lưu/Phục hồi"]

    M2 --> M2a["Không gian & Tọa độ 2D"]
    M2 --> M2b["Bảng giá Động (Peak/Weekend)"]
    M2 --> M2c["Kho Thiết bị & Bảo trì sự cố"]

    M3 --> M3a["Xem Bản đồ 2D Realtime"]
    M3 --> M3b["Đặt phòng/chỗ & Thuê thiết bị"]
    M3 --> M3c["Check-in / Check-out QR & Overtime"]

    M4 --> M4a["Bán hàng POS & Trừ kho"]
    M4 --> M4b["Cảnh báo & Nhập tồn kho"]

    M5 --> M5a["Hồ sơ Thành viên & Nạp Credit"]
    M5 --> M5b["Tích điểm, Nâng hạng & Voucher"]

    M6 --> M6a["Chấm công vào/ra & Tính lương"]
    M6 --> M6b["Báo cáo Doanh thu & Xuất CSV/In A4"]
```

---

## 2.2. Mô hình hóa Xử lý với Biểu đồ Luồng Dữ liệu (DFD)

### 2.2.1. DFD Mức Ngữ cảnh (Level 0)

```mermaid
flowchart LR
    KH["Khách hàng / Thành viên"]
    LT["Lễ tân & POS"]
    KT["Kỹ thuật viên"]
    QT["Quản trị / Kế toán"]
    SYS(("0. Hệ thống<br/>Quản lý<br/>NexSpace Hub"))

    KH -->|"Yêu cầu đặt chỗ, Đăng ký, Mã QR"| SYS
    SYS -->|"Bản đồ trống, Báo giá, QR Pass, Điểm"| KH

    LT -->|"Check-in/out QR, Đơn POS"| SYS
    SYS -->|"Hóa đơn, Cảnh báo tồn kho, Overtime"| LT

    KT -->|"Phiếu bảo trì, Cập nhật trạng thái"| SYS
    SYS -->|"Danh sách sự cố, Tình trạng thiết bị"| KT

    QT -->|"Cấu hình RBAC, Giá động, Chấm công"| SYS
    SYS -->|"Báo cáo doanh thu, Bảng lương, Backup"| QT
```

### 2.2.2. DFD Mức Đỉnh (Level 1)

```mermaid
flowchart TD
    KH["Khách hàng"]
    NV["Nhân viên / Lễ tân"]
    KT["Kỹ thuật viên"]
    AD["Quản trị / Kế toán"]

    P1(("1.0<br/>Xác thực &<br/>Phân quyền"))
    P2(("2.0<br/>Đặt chỗ 2D &<br/>Tính giá Động"))
    P3(("3.0<br/>Check-in QR &<br/>Overtime"))
    P4(("4.0<br/>Bán hàng<br/>POS Pantry"))
    P5(("5.0<br/>Thiết bị &<br/>Bảo trì"))
    P6(("6.0<br/>Nhân sự,<br/>Lương & Báo cáo"))

    D1[("D1: Staff / Roles / RBAC")]
    D2[("D2: Spaces / Pricing / Equipment")]
    D3[("D3: Bookings / QR")]
    D4[("D4: Members / Credits / Promos")]
    D5[("D5: PantryItems / Orders")]
    D6[("D6: MaintenanceTickets")]
    D7[("D7: Attendances")]

    NV & AD & KT --> P1 <--> D1
    KH --> P2
    P2 <--> D2
    P2 <--> D4
    P2 --> D3
    P2 -->|"QR Pass"| KH

    KH & NV --> P3 <--> D3
    P3 -->|"Cộng điểm Overtime"| D4

    NV --> P4 <--> D5
    P4 -->|"Chiết khấu & Tích điểm"| D4

    KT --> P5 <--> D6
    P5 -->|"Khóa/Mở phòng 2D"| D2

    AD --> P6
    D3 & D5 & D6 & D7 --> P6
    P6 -->|"Báo cáo & Bảng lương"| AD
```

---

## 2.3. Mô hình hóa Nhu cầu với Biểu đồ Ca sử dụng (UML Use Case)

### 2.3.1. Biểu đồ Use Case Tổng quát

```mermaid
flowchart LR
    subgraph Actors
        Member["👤 Thành viên<br/>(Customer)"]
        Reception["👤 Lễ tân / POS"]
        Tech["👤 Kỹ thuật viên"]
        Accountant["👤 Kế toán / HR"]
        Admin["👤 Quản trị viên"]
    end

    subgraph NexSpaceSystem["Hệ thống NexSpace Hub"]
        UC_Auth(["Đăng nhập & Đổi mật khẩu"])
        UC_Reg(["Đăng ký Thành viên"])
        UC_Floor(["Xem Bản đồ 2D Realtime"])
        UC_Book(["Đặt chỗ / Phòng họp / Sự kiện"])
        UC_Quote(["Tính báo giá động & Credit"])
        UC_QR(["Check-in / Check-out QR & Overtime"])
        UC_POS(["Bán hàng POS Pantry & Trừ kho"])
        UC_Maint(["Quản lý Thiết bị & Bảo trì"])
        UC_HR(["Chấm công & Tính lương"])
        UC_Report(["Thống kê Doanh thu & Xuất CSV"])
        UC_RBAC(["Quản trị RBAC, Tham số & Backup"])
    end

    Member --> UC_Reg
    Member --> UC_Floor
    Member --> UC_Book
    UC_Book -.->|include| UC_Quote
    UC_Book -.->|include| UC_Auth

    Reception --> UC_Floor
    Reception --> UC_Book
    Reception --> UC_QR
    Reception --> UC_POS
    UC_QR -.->|include| UC_Auth
    UC_POS -.->|include| UC_Auth

    Tech --> UC_Maint
    UC_Maint -.->|include| UC_Auth

    Accountant --> UC_HR
    Accountant --> UC_Report
    UC_Report -.->|include| UC_Auth

    Admin --> UC_RBAC
    Admin --> UC_HR
    Admin --> UC_Report
    UC_RBAC -.->|include| UC_Auth
```

### 2.3.2. Đặc tả Chi tiết các Use Case Trọng tâm

#### UC-01: Đặt chỗ trên Bản đồ 2D & Tính giá Động
- **Tác nhân chính:** Thành viên (qua Customer Portal) hoặc Lễ tân (đặt hộ tại quầy).
- **Điều kiện trước:** Người dùng đã đăng nhập; Không gian có trạng thái `Available`.
- **Luồng sự kiện chính:**
  1. Người dùng chọn Chi nhánh, Tầng và khung giờ (`StartTime`, `EndTime`) trên Bản đồ 2D.
  2. Hệ thống truy vấn các đơn `Confirmed`/`CheckedIn` trùng khung giờ và tô màu trực quan từng vị trí.
  3. Người dùng nhấp vào một vị trí trống (`Available`), chọn thêm thiết bị đi kèm (tùy chọn), nhập mã khuyến mãi (tùy chọn) và số giờ Credit muốn trừ.
  4. Hệ thống gọi `POST /api/bookings/quote` áp dụng `PricingRules` + chiết khấu hạng thành viên + Credit để hiển thị báo giá tức thời.
  5. Người dùng bấm **Xác nhận đặt chỗ**. Hệ thống kiểm tra lại trùng lịch lần cuối (Concurrency Guard), tạo bản ghi `Bookings`, sinh `QrToken`, trừ Credit, cộng điểm & kiểm tra nâng hạng.
  6. Hệ thống phát sự kiện **SignalR `FloorplanUpdated`** tới mọi trình duyệt đang mở và hiển thị thẻ **QR Pass**.
- **Luồng ngoại lệ:**
  - Nếu khung giờ vừa bị người khác đặt trước 1 giây → Hệ thống trả mã HTTP `409 Conflict` và yêu cầu chọn lại.
  - Nếu mã Voucher hết hạn hoặc không đủ hạng thành viên → Thông báo lỗi cụ thể mà không trừ nhầm.

#### UC-02: Check-in / Check-out bằng QR Pass & Tính phí Overtime
- **Tác nhân chính:** Nhân viên Lễ tân.
- **Luồng sự kiện chính:**
  1. Lễ tân nhập hoặc quét mã `QrToken` (VD: `NEX-QR-LIVE01`).
  2. **Nếu Check-in:** Hệ thống kiểm tra trạng thái phải là `Confirmed`, ghi nhận `ActualCheckIn = Now`, đổi trạng thái thành `CheckedIn`, phát SignalR đổi màu phòng sang **Đang sử dụng (Đỏ/Cam)**.
  3. **Nếu Check-out:** Hệ thống ghi nhận `ActualCheckOut`, so sánh với `EndTime`. Nếu vượt quá `OvertimeGraceMinutes` (15 phút), hệ thống tự tính `OvertimeFee = HourlyRate × (OvertimeMinutes / 60) × OvertimeRateMultiplier`, cộng vào `TotalAmount`, cộng điểm thưởng thêm và chuyển trạng thái thành `Completed`.

---

## 2.4. Biểu đồ Hoạt động (UML Activity Diagram)

### Quy trình Đặt chỗ 2D, Check-in QR & Tính phí Overtime

```mermaid
flowchart TD
    Start((Bắt đầu)) --> A["Khách chọn Tầng & Khung giờ trên Bản đồ 2D"]
    A --> B["Nhấp chọn Không gian trống + Thiết bị + Voucher/Credit"]
    B --> C{"Kiểm tra trùng lịch<br/>& số dư Credit?"}
    C -->|Trùng lịch / Lỗi| D["Báo lỗi 409 Conflict / Chọn lại"] --> A
    C -->|Hợp lệ| E["Tạo Booking, trừ Credit, sinh QR Pass"]
    E --> F["Phát SignalR cập nhật Bản đồ 2D"]
    F --> G["Khách đến quầy xuất trình QR Pass"]
    G --> H["Lễ tân quét Check-in (Trạng thái: CheckedIn)"]
    H --> I["Khách sử dụng không gian / Gọi thêm POS Pantry"]
    I --> J["Lễ tân quét Check-out"]
    J --> K{"Quá giờ > 15 phút<br/>(Grace Period)?"}
    K -->|Có| L["Tính phụ phí Overtime (x1.5) & Cộng tổng hóa đơn"]
    K -->|Không| M["Ghi nhận hoàn tất đúng giờ"]
    L --> N["Cập nhật trạng thái Completed + Cộng điểm nâng hạng"]
    M --> N
    N --> End(((Kết thúc)))
```

---

## 2.5. Biểu đồ Trình tự (UML Sequence Diagram)

### 2.5.1. Sequence: Đặt phòng Chống trùng lịch & Cập nhật Realtime

```mermaid
sequenceDiagram
    actor User as Thành viên / Lễ tân
    participant UI as React Floorplan UI
    participant API as BookingsController
    participant SVC as BookingPricingService
    participant DB as SQL Server (NexSpaceDB)
    participant HUB as SignalR SpaceHub

    User->>UI: Chọn Space, Khung giờ, Thiết bị, Voucher
    UI->>API: POST /api/bookings/quote
    API->>SVC: CalculateQuoteAsync()
    SVC->>DB: Đọc Spaces, PricingRules, MemberTier, Promotions
    DB-->>SVC: Dữ liệu giá & ưu đãi
    SVC-->>UI: Trả về PriceQuoteResult

    User->>UI: Nhấn "Xác nhận Đặt chỗ"
    UI->>API: POST /api/bookings (JWT Bearer)
    API->>DB: Kiểm tra overlap Bookings (Start < EndTime & End > StartTime)
    alt Bị trùng lịch
        DB-->>API: hasConflict = true
        API-->>UI: 409 Conflict (Khung giờ đã có người đặt)
    else Hợp lệ
        API->>DB: INSERT Bookings + BookingEquipment + UPDATE Members
        DB-->>API: BookingId, QrToken
        API->>HUB: SendAsync("FloorplanUpdated")
        HUB-->>UI: Broadcast cập nhật trạng thái 2D cho mọi máy
        API-->>UI: 200 OK (BookingCode, QrToken)
    end
```

### 2.5.2. Sequence: Check-out QR & Tính phí Overtime

```mermaid
sequenceDiagram
    actor Staff as Lễ tân
    participant UI as QR Scanner Screen
    participant API as BookingsController
    participant DB as SQL Server
    participant HUB as SignalR SpaceHub

    Staff->>UI: Nhập/Quét mã QR (NEX-QR-...)
    UI->>API: POST /api/bookings/qr-checkout
    API->>DB: Tìm Booking theo QrToken (Status = CheckedIn)
    API->>DB: Đọc OvertimeGraceMinutes & OvertimeRateMultiplier
    API->>API: Tính extraMinutes = ActualCheckOut - EndTime
    opt extraMinutes > 15
        API->>API: OvertimeFee = HourlyRate * (extraMinutes/60) * 1.5
        API->>DB: Cộng OvertimeFee vào TotalAmount & Cộng điểm Member
    end
    API->>DB: UPDATE Status = 'Completed', ActualCheckOut = Now
    API->>HUB: Broadcast FloorplanUpdated
    API-->>UI: Trả về biên lai hoàn tất & số tiền Overtime (nếu có)
```

---

## 2.6. Biểu đồ Lớp Thiết kế 3 Tầng (UML Class Diagram)

```mermaid
classDiagram
    class BookingsController {
        -NexSpaceDbContext _db
        -BookingPricingService _pricing
        -IHubContext~SpaceHub~ _hub
        +GetBookings(status, mineOnly)
        +Quote(BookingQuoteRequest)
        +CreateBooking(BookingCreateRequest)
        +QrCheckIn(QrScanRequest)
        +QrCheckOut(QrScanRequest)
        +Cancel(id)
    }

    class BookingPricingService {
        -NexSpaceDbContext _db
        +GetNumericParamAsync(key, fallback)
        +CalculateQuoteAsync(req) PriceQuoteResult
        +AwardPointsAndUpgradeTierAsync(member, amount)
    }

    class AuthService {
        +HashPassword(password) string
        +VerifyPassword(password, hash) bool
        +GenerateJwtToken(...) string
    }

    class NexSpaceDbContext {
        +DbSet~Space~ Spaces
        +DbSet~Booking~ Bookings
        +DbSet~Member~ Members
        +DbSet~Staff~ Staff
        +DbSet~PantryOrder~ PantryOrders
        +DbSet~MaintenanceTicket~ MaintenanceTickets
        +DbSet~RolePermission~ RolePermissions
    }

    class Booking {
        +int BookingId
        +string BookingCode
        +string QrToken
        +DateTime StartTime
        +DateTime EndTime
        +string Status
        +decimal TotalAmount
        +decimal OvertimeFee
        +byte[] RowVersion
    }

    class Member {
        +int MemberId
        +string MemberCode
        +int Points
        +decimal CreditHoursBalance
        +int TierId
    }

    class Space {
        +int SpaceId
        +string SpaceCode
        +int PosX
        +int PosY
        +decimal HourlyRate
        +string Status
    }

    BookingsController --> BookingPricingService : sử dụng
    BookingsController --> NexSpaceDbContext : truy xuất
    BookingPricingService --> NexSpaceDbContext : truy vấn
    NexSpaceDbContext --> Booking : quản lý
    NexSpaceDbContext --> Member : quản lý
    NexSpaceDbContext --> Space : quản lý
    Booking "*" --> "1" Member : thuộc
    Booking "*" --> "1" Space : đặt tại
```

---

## 2.7. Biểu đồ Máy Trạng thái (UML State Machine Diagram)

### 2.7.1. Vòng đời Đơn Đặt chỗ (`Booking`)

```mermaid
stateDiagram-v2
    [*] --> Confirmed : Đặt chỗ thành công (Sinh QR Pass)
    Confirmed --> CheckedIn : Lễ tân quét QR Check-in
    Confirmed --> Cancelled : Khách/Nhân viên hủy (Hoàn Credit)
    Confirmed --> NoShow : Quá 30 phút không Check-in
    CheckedIn --> Completed : Quét QR Check-out (Tính Overtime nếu quá giờ)
    Completed --> [*]
    Cancelled --> [*]
    NoShow --> [*]
```

### 2.7.2. Vòng đời Phiếu Bảo trì (`MaintenanceTicket`)

```mermaid
stateDiagram-v2
    [*] --> Open : Lập phiếu sự cố (Khóa Space nếu High/Critical)
    Open --> InProgress : Phân công Kỹ thuật viên xử lý
    InProgress --> Resolved : Hoàn tất sửa chữa (Tự động mở lại Space/Equipment)
    Resolved --> [*]
```
