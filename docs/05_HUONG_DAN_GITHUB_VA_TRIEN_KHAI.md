# HƯỚNG DẪN TRIỂN KHAI, CHẠY DỰ ÁN & CẬP NHẬT LIÊN TỤC TRÊN GITHUB

---

## PHẦN 1: HƯỚNG DẪN CHẠY DỰ ÁN NEXSPACE HUB TRÊN WINDOWS

### 1.1. Yêu cầu môi trường (Đã kiểm tra & sẵn sàng trên máy bạn)
- Microsoft SQL Server Express (`.\SQLEXPRESS`) đang chạy.
- .NET SDK 8.0+ (máy bạn đang có .NET 11 SDK + Runtime 8.0).
- Node.js 20+ (máy bạn đang có Node v24).
- Git & GitHub CLI (`gh`).

### 1.2. Khởi tạo lại Cơ sở dữ liệu (khi cài trên máy mới)
Mở PowerShell tại thư mục gốc `nexspace-hub` và chạy:
```powershell
sqlcmd -S ".\SQLEXPRESS" -E -b -f 65001 -i .\database\01_schema.sql
sqlcmd -S ".\SQLEXPRESS" -E -b -f 65001 -i .\database\02_seed.sql
sqlcmd -S ".\SQLEXPRESS" -E -b -f 65001 -i .\database\03_views_procedures.sql
```

### 1.3. Chạy Backend (C# ASP.NET Core API) & Frontend (React)
- **Terminal 1 — Chạy Backend API (cổng `5280`):**
  ```powershell
  cd src\NexSpace.Api
  dotnet run
  ```
  - Kiểm tra Swagger API Docs tại: `http://localhost:5280/swagger`
- **Terminal 2 — Chạy Frontend Web (cổng `5173`):**
  ```powershell
  cd src\nexspace-web
  npm run dev
  ```
  - Mở ứng dụng tại: `http://localhost:5173`

### 1.4. Tài khoản Demo Đăng nhập (Mật khẩu chung: `123456`)
| Phân hệ | Vai trò | Email | Mật khẩu |
| :--- | :--- | :--- | :---: |
| **Staff Portal** | Quản trị viên (Toàn quyền + RBAC + Backup) | `admin@nexspace.vn` | `123456` |
| **Staff Portal** | Lễ tân & POS (Floorplan, QR Check-in, POS) | `reception@nexspace.vn` | `123456` |
| **Staff Portal** | Kỹ thuật viên (Không gian, Thiết bị, Bảo trì) | `tech@nexspace.vn` | `123456` |
| **Staff Portal** | Kế toán & Nhân sự (Chấm công, Lương, Báo cáo) | `accountant@nexspace.vn` | `123456` |
| **Customer Portal** | Khách hàng Enterprise VIP (18.5h Credit) | `member@nexspace.vn` | `123456` |

---

## PHẦN 2: ĐƯA DỰ ÁN LÊN GITHUB SIÊU NHANH (ĐÃ CÀI SẴN `gh` CLI)

### Bước 1: Cập nhật tên & email Git của bạn (chỉ làm 1 lần)
```powershell
git config --global user.name "Ho Ten Cua Ban"
git config --global user.email "email_github_cua_ban@gmail.com"
```

### Bước 2: Đăng nhập GitHub qua GitHub CLI (`gh`)
Mở PowerShell mới (để nhận biến môi trường `gh` vừa cài) và chạy:
```powershell
gh auth login
```
Chọn lần lượt:
1. `GitHub.com`
2. `HTTPS`
3. `Yes` (Authenticate Git with your GitHub credentials)
4. `Login with a web browser` → Copy mã 8 ký tự, nhấn Enter, dán mã vào trình duyệt để xác nhận.

### Bước 3: Tạo Repository mới trên GitHub & Đẩy toàn bộ dự án lên chỉ bằng 1 lệnh!
Di chuyển vào thư mục dự án và chạy:
```powershell
cd C:\Users\Admin\.gemini\antigravity\scratch\nexspace-hub
gh repo create nexspace-hub --public --source=. --remote=origin --push
```
*(Nếu muốn để chế độ riêng tư, thay `--public` thành `--private`)*.

> **Cách thay thế không dùng `gh`:** Tạo repo trống trên https://github.com/new rồi chạy:
> ```powershell
> git remote add origin https://github.com/<username-cua-ban>/nexspace-hub.git
> git push -u origin main
> ```

---

## PHẦN 3: QUY TRÌNH CẬP NHẬT DỰ ÁN LIÊN TỤC MỖI NGÀY

### 3.1. Cập nhật nhanh hàng ngày (khi làm cá nhân)
Mỗi khi bạn bổ sung tính năng, chỉnh sửa báo cáo hoặc cập nhật SQL:
```powershell
# Kiểm tra file đã sửa / thêm mới
git status

# Đưa toàn bộ thay đổi vào vùng chờ commit
git add .

# Ghi mốc lịch sử theo chuẩn Conventional Commits
git commit -m "feat: bo sung bieu do doanh thu theo quy"

# Đẩy lên GitHub ngay lập tức
git push
```

### 3.2. Quy ước đặt tên Commit chuyên nghiệp (Rất ăn điểm khi chấm đồ án)
| Tiền tố | Ý nghĩa | Ví dụ |
| :--- | :--- | :--- |
| `feat:` | Thêm chức năng mới | `feat: them chuc nang xuat hoa don PDF` |
| `fix:` | Sửa lỗi | `fix: sua loi tinh gio overtime khi qua nua dem` |
| `docs:` | Cập nhật báo cáo / tài liệu | `docs: bo sung bieu do sequence dang ky thanh vien` |
| `style:` | Sửa giao diện CSS / bố cục | `style: toi uu giao dien ban do 2D tren mobile` |
| `refactor:` | Tối ưu cấu trúc code | `refactor: tach BookingPricingService cho gon` |
| `chore:` | Cập nhật cấu hình / packages | `chore: cap nhat .gitignore va script khoi tao` |

### 3.3. Phát triển tính năng lớn bằng Nhánh (Feature Branch Workflow)
Giúp nhánh `main` luôn chạy ổn định 100% trước ngày bảo vệ đồ án:
```powershell
# 1. Tạo nhánh mới từ main
git checkout -b feat/tich-hop-vnpay

# 2. Code & commit nhiều lần thoải mái trên nhánh này
git add .
git commit -m "feat: them API tao link thanh toan VNPay"
git push -u origin feat/tich-hop-vnpay

# 3. Khi test chạy mượt -> Tạo Pull Request ngay từ terminal (hoặc trên web GitHub)
gh pr create --fill

# 4. Gộp vào main và cập nhật lại máy
gh pr merge --merge
git checkout main
git pull origin main
```

### 3.4. Đánh dấu phiên bản nộp bài (Git Tag / Release)
Trước khi nộp báo cáo hoặc bảo vệ đồ án, tạo một mốc Release đẹp trên GitHub:
```powershell
git tag -a v1.0.0 -m "Phien ban hoan thien bao ve do an PTTKHTTT"
git push origin v1.0.0
```
