"""
Stage 1 Module (9.5/10 Academic Style):
- Official DLA Cover Page (Page 1 framed) + Inner Cover Page (Page 2 unframed): 100% ALL-UPPERCASE, NO table box!
- Acknowledgements (Loi cam on) + Student Signature Block
- Lecturer Evaluation Sheet (Nhan xet GV) + GVHD Signature Block
- Clickable TOC, Separate LOF (74 Figures), Separate LOT (76 Tables), Separate Abbreviations (Roman i, ii...)
- Loi mo dau (5 official items)
- Chapter 1 (Co so ly thuyet: Pedagogical 4-part rhythm per diagram, 11 pastel figures & 13 tables, Arabic 1, 2...)
"""
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from docx_helpers import (
    add_page_border_to_section, remove_page_border_from_section, clear_header_footer,
    configure_header_footer, add_word_toc_field, add_h1, add_h2, add_h3, add_para,
    add_table, add_figure, add_toc_entry, set_chapter, IMG_DIR, BACKUP_IMG_DIR
)
from sec_ch2_4_db28 import ALL_28_TABLES

# 17 100% REAL, LIVE-VERIFIED (HTTP 200) VIETNAMESE SOURCES (3 formal groups) with 2-way links!
REFERENCES = [
    # Group 1: Văn bản Quy phạm Pháp luật Việt Nam (6 nguồn)
    (1, "law", "Chính phủ nước CHXHCN Việt Nam (2025).",
     "Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 sửa đổi, bổ sung một số điều của Nghị định số 10/2022/NĐ-CP quy định về lệ phí trước bạ (gia hạn mức thu 0% đối với ô tô điện chạy pin đến hết ngày 28/02/2027).",
     "Cổng Thông tin Điện tử Chính phủ — Xây dựng chính sách, pháp luật.",
     "https://xaydungchinhsach.chinhphu.vn/nghi-dinh-so-51-2025-nd-cp-sua-doi-bo-sung-quy-dinh-ve-le-phi-truoc-ba-119250302081211221.htm", "sec_2_1_1", "Lời mở đầu, 2.1.1 & 2.5.4"),
    (2, "law", "Chính phủ nước CHXHCN Việt Nam (2022).",
     "Nghị định số 10/2022/NĐ-CP ngày 15/01/2022 quy định về lệ phí trước bạ (mức thu lần đầu 10% – tối đa 15%, áp dụng 12% tại Hà Nội đối với ô tô chở người từ 9 chỗ ngồi trở xuống).",
     "Cổng Thông tin Điện tử tỉnh Hưng Yên.",
     "https://hungyen.gov.vn/nghi-dinh-ve-le-phi-truoc-ba-c280937.html", "sec_2_1_8", "Mục 2.1.8 & 2.5.4"),
    (3, "law", "Bộ Tài chính (2023).",
     "Thông tư số 60/2023/TT-BTC ngày 07/09/2023 quy định mức thu, chế độ thu, nộp, miễn, quản lý lệ phí đăng ký, cấp biển phương tiện giao thông cơ giới đường bộ (mức thu 20 triệu đồng tại Khu vực I: Hà Nội và TP. Hồ Chí Minh).",
     "Cổng Thông tin Sở Tài chính Thành phố Hà Nội.",
     "https://sotaichinh.hanoi.gov.vn/thay-doi-muc-le-phi-cap-giay-dang-ky-xe-bien-so-dinh-danh-tu-ngay-22-10-2023-203329.html", "sec_2_1_8", "Mục 2.1.8 & 2.5.4"),
    (4, "law", "Quốc hội nước CHXHCN Việt Nam (2023).",
     "Luật số 20/2023/QH15 — Luật Giao dịch điện tử (quy định về thông điệp dữ liệu, hợp đồng điện tử và bảo đảm an toàn thông tin mạng trong giao dịch điện tử).",
     "Cổng Thông tin Điện tử Chính phủ.",
     "https://vanban.chinhphu.vn/?pageid=27160&docid=208421", "sec_2_1_7", "Mục 2.1.4 & 2.1.7"),
    (5, "law", "Chính phủ nước CHXHCN Việt Nam (2023).",
     "Nghị định số 13/2023/NĐ-CP ngày 17/04/2023 về Bảo vệ dữ liệu cá nhân (nguyên tắc thu thập, xử lý và bảo mật thông tin khách hàng).",
     "Cổng Thông tin Điện tử Tòa án nhân dân tối cao.",
     "https://www.toaan.gov.vn/webcenter/ShowProperty?nodeId=/UCMServer/TAND324004", "sec_2_1_7", "Mục 2.1.7 & 2.5.11"),
    (6, "law", "Thủ tướng Chính phủ (2021).",
     "Quyết định số 127/QĐ-TTg ngày 26/01/2021 ban hành Chiến lược quốc gia về nghiên cứu, phát triển và ứng dụng Trí tuệ nhân tạo đến năm 2030.",
     "Cổng Thông tin Điện tử Chính phủ.",
     "https://vanban.chinhphu.vn/default.aspx?pageid=27160&docid=202565", "sec_2_5_6", "Mục 2.5.6 & 2.5.8"),

    # Group 2: Giáo trình và Học liệu Đại học Việt Nam (5 nguồn)
    (7, "edu", "Trường Đại học Công nghệ Thông tin — ĐHQG TP. Hồ Chí Minh (UIT).",
     "Giới thiệu Giáo trình Phân tích và Thiết kế Hệ thống Thông tin.",
     "Cổng Thông tin Chính thức Trường Đại học Công nghệ Thông tin (ĐHQG TP.HCM).",
     "https://www.uit.edu.vn/bai-viet/moi-tuan-mot-quyen-sach-giao-trinh-so-3-giao-trinh-phan-tich-thiet-ke-he-thong-thong-tin", "sec_1_1_1", "Mục 1.1 & 1.2"),
    (8, "edu", "Học viện Công nghệ Bưu chính Viễn thông — PTIT (2013).",
     "Giáo trình Phân tích và Thiết kế Hệ thống Thông tin (Phương pháp hướng cấu trúc BFD, DFD, ERD và phương pháp hướng đối tượng UML).",
     "Kho lưu trữ học liệu mở PTIT.",
     "https://github.com/0xl4p/Giao-Trinh-PTIT/blob/main/Gi%C3%A1o%20tr%C3%ACnh%20ph%C3%A2n%20t%C3%ADch%20v%C3%A0%20thi%E1%BA%BFt%20k%E1%BA%BF%20h%E1%BB%87%20th%E1%BB%91ng%20th%C3%B4ng%20tin%20-%202013.pdf", "sec_1_1_4", "Mục 1.1.4, 1.2 & 2.2"),
    (9, "edu", "Trường Đại học Công nghệ — ĐHQG Hà Nội (UET-VNU).",
     "Bài giảng Cơ sở Dữ liệu: Lý thuyết Thiết kế và Chuẩn hóa Cơ sở Dữ liệu (08-normalize.pdf).",
     "Cổng học liệu Trường Đại học Công nghệ — ĐHQG Hà Nội.",
     "https://uet.vnu.edu.vn/~chaunh/slide/08-normalize.pdf", "sec_2_4_2", "Mục 1.2.3 & 2.4.2"),
    (10, "edu", "Trường Công nghệ Thông tin và Truyền thông — Đại học Bách Khoa Hà Nội (SoICT-HUST).",
     "Bài giảng Lý thuyết Thiết kế Cơ sở Dữ liệu Quan hệ và Ràng buộc Toàn vẹn (6-LTThietKeCSDL.pdf).",
     "Cổng học liệu Đại học Bách Khoa Hà Nội.",
     "https://users.soict.hust.edu.vn/phuongnh/csdl/6-LTThietKeCSDL.pdf", "sec_2_4_1", "Mục 2.4.1 & 2.4.5"),
    (11, "edu", "Khoa Công nghệ Thông tin — Trường Đại học Kinh tế Quốc dân (FIT-NEU).",
     "Chuẩn hóa Cơ sở Dữ liệu: Phụ thuộc hàm và các Dạng chuẩn từ 1NF đến BCNF.",
     "Cổng học thuật Khoa Công nghệ Thông tin — ĐH Kinh tế Quốc dân.",
     "https://fit.neu.edu.vn/post/chuan-hoa-co-so-du-lieu-phu-thuoc-ham-va-dang-chuan-1nf-den-bcnf", "sec_2_4_2", "Mục 2.4.2"),

    # Group 3: Báo chí Chuyên ngành và Tài liệu Kỹ thuật Tiếng Việt (6 nguồn)
    (12, "vn_tech", "Báo điện tử VnExpress (2026).",
     "Thị trường ôtô Việt Nam lập kỷ lục doanh số (hơn 604.000 xe năm 2025; VAMA đạt 375.736 xe; VinFast đạt 175.099 xe thuần điện).",
     "Báo VnExpress — Chuyên mục Xe.",
     "https://vnexpress.net/thi-truong-oto-viet-nam-lap-ky-luc-doanh-so-5005631.html", "sec_lmd", "Lời mở đầu & 2.1.1"),
    (13, "vn_tech", "Báo điện tử VnExpress (2025).",
     "Thị trường ôtô Việt 2025: Năm của điện hóa và sự chuyển dịch mạnh sang xe điện – Hybrid (chiếm khoảng 30% doanh số toàn ngành).",
     "Báo VnExpress — Chuyên mục Xe.",
     "https://vnexpress.net/thi-truong-oto-viet-2025-nam-cua-dien-hoa-va-xe-trung-quoc-5000553.html", "sec_2_1_1", "Lời mở đầu & 2.1.1"),
    (14, "vn_tech", "Cộng đồng Công nghệ Viblo Việt Nam.",
     "Bài 2: UML và các khái niệm cơ bản — Phân tích Biểu đồ Use Case, Activity, Sequence và Class Diagram.",
     "Nền tảng tri thức công nghệ Viblo.asia.",
     "https://viblo.asia/p/bai-2-uml-va-cac-khai-niem-co-ban-phan-2-gdJzvpgjJz5", "sec_1_3_1", "Mục 1.3 & 2.3"),
    (15, "vn_tech", "Cộng đồng Công nghệ Viblo Việt Nam.",
     "Phân quyền hệ thống với RBAC (Role-Based Access Control): Thiết kế mô hình Users – Roles – Permissions và kiểm soát truy cập theo vai trò.",
     "Nền tảng tri thức công nghệ Viblo.asia.",
     "https://viblo.asia/p/phan-quyen-he-thong-voi-rbac-hieu-chuan-toi-day-nhung-cu-lua-dev-moi-hay-mac-phai-yZJZlvD2Vjm", "sec_2_5_11", "Mục 2.1.8 & 2.5.11"),
    (16, "vn_tech", "Cộng đồng Công nghệ Viblo Việt Nam.",
     "10 quy tắc vàng trong thiết kế giao diện UI/UX (Phần 1).",
     "Nền tảng tri thức công nghệ Viblo.asia.",
     "https://viblo.asia/p/10-quy-tac-vang-trong-thiet-ke-uiux-phan-1-aAY4qv2pJPw", "sec_2_5_2", "Mục 2.5 & 2.5.2"),
    (17, "vn_tech", "Cộng đồng Công nghệ Viblo Việt Nam.",
     "Khái quát về tiêu chuẩn chất lượng sản phẩm phần mềm ISO/IEC 25010 (tương đương TCVN).",
     "Nền tảng tri thức công nghệ Viblo.asia.",
     "https://viblo.asia/p/khai-quat-ve-iso-25010-tieu-chuan-chat-luong-danh-cho-san-pham-phan-mem-OeVKBr90KkW", "sec_kl", "Mục 2.1.7 & Kết luận"),
]

# 12 Canonical Use Cases shared across TOC, LOF, LOT, Chapter 2.3 & Appendix!
UC_META = [
    (1,  "UC01", "Đăng nhập và Xác thực đa vai trò"),
    (2,  "UC02", "Quản lý Danh mục 8 Dòng xe và Khuyến mãi"),
    (3,  "UC03", "Tra cứu Xe, Cấu hình Lăn bánh và Tính TCO 5 năm"),
    (4,  "UC04", "Quản lý Kho Số khung VIN (FIFO, Pin SoH %, Ẩn giá vốn)"),
    (5,  "UC05", "Quản lý Hồ sơ Khách hàng VIP và Phễu CRM Auto-Priority"),
    (6,  "UC06", "Đặt lịch Lái thử QR Pass và Quét Check-in Showroom"),
    (7,  "UC07", "Thẩm định và Phê duyệt Thu cũ Đổi mới (Trade-In)"),
    (8,  "UC08", "Đặt cọc Khóa số khung VIN (RowVersion) và Hợp đồng A4"),
    (9,  "UC09", "Điều phối Auto-Ưu tiên SLA và Phê duyệt 4 Chỉ thị AI"),
    (10, "UC10", "Tiếp nhận Xưởng 5S, Đo Pin SoH %, Phụ tùng và Trạm sạc 350kW"),
    (11, "UC11", "Chấm công, Tính Lương Hoa hồng và Báo cáo Executive BI"),
    (12, "UC12", "Quản lý Tài khoản Nhân sự, Ma trận RBAC 18×6 và Audit Logs"),
]

TOC_ITEMS = [
    ("LỜI CẢM ƠN", "sec_camon", 0),
    ("NHẬN XÉT CỦA GIẢNG VIÊN", "sec_nhanxet", 0),
    ("DANH MỤC HÌNH ẢNH", "sec_lof", 0),
    ("DANH MỤC BẢNG BIỂU", "sec_lot", 0),
    ("DANH MỤC TỪ VIẾT TẮT", "sec_abbr", 0),
    ("LỜI MỞ ĐẦU", "sec_lmd", 0),
    ("CHƯƠNG 1. CƠ SỞ LÝ THUYẾT", "ch1", 0),
    ("1.1. Giới thiệu về phân tích và thiết kế hệ thống thông tin", "sec_1_1", 1),
    ("1.1.1. Khái niệm hệ thống thông tin", "sec_1_1_1", 2),
    ("1.1.2. Các thành phần của hệ thống thông tin", "sec_1_1_2", 2),
    ("1.1.3. Vai trò của phân tích và thiết kế hệ thống thông tin", "sec_1_1_3", 2),
    ("1.1.4. Quy trình phân tích và thiết kế hệ thống thông tin", "sec_1_1_4", 2),
    ("1.2. Phân tích và thiết kế hệ thống theo hướng cấu trúc", "sec_1_2", 1),
    ("1.2.1. Sơ đồ phân cấp chức năng (Business Function Diagram – BFD)", "sec_1_2_1", 2),
    ("1.2.2. Sơ đồ luồng dữ liệu (Data Flow Diagram – DFD)", "sec_1_2_2", 2),
    ("1.2.3. Sơ đồ thực thể – liên kết (Entity Relationship Diagram – ERD)", "sec_1_2_3", 2),
    ("1.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_1_3", 1),
    ("1.3.1. Biểu đồ ca sử dụng (Use Case Diagram)", "sec_1_3_1", 2),
    ("1.3.2. Biểu đồ hoạt động (Activity Diagram)", "sec_1_3_2", 2),
    ("1.3.3. Biểu đồ tuần tự (Sequence Diagram)", "sec_1_3_3", 2),
    ("1.3.4. Biểu đồ lớp (Class Diagram)", "sec_1_3_4", 2),
    ("CHƯƠNG 2. NỘI DUNG THỰC HIỆN", "ch2", 0),
    ("2.1. Mô tả bài toán", "sec_2_1", 1),
    ("2.1.1. Giới thiệu bài toán quản lý Showroom ô tô điện và xăng", "sec_2_1_1", 2),
    ("2.1.2. Khảo sát hiện trạng hệ thống và cơ cấu tổ chức", "sec_2_1_2", 2),
    ("2.1.3. Mô tả các quy trình nghiệp vụ cốt lõi", "sec_2_1_3", 2),
    ("2.1.4. Các biểu mẫu sử dụng trong hệ thống", "sec_2_1_4", 2),
    ("2.1.5. Đánh giá hiện trạng và đề xuất giải pháp", "sec_2_1_5", 2),
    ("2.1.6. Xác định yêu cầu chức năng", "sec_2_1_6", 2),
    ("2.1.7. Xác định yêu cầu phi chức năng", "sec_2_1_7", 2),
    ("2.1.8. Xác định các quy tắc nghiệp vụ, Auto-Priority và phân quyền RBAC", "sec_2_1_8", 2),
    ("2.2. Phân tích và thiết kế hệ thống theo hướng cấu trúc", "sec_2_2", 1),
    ("2.2.1. Sơ đồ phân cấp chức năng (BFD)", "sec_2_2_1", 2),
    ("2.2.2. Sơ đồ luồng dữ liệu (DFD mức ngữ cảnh, mức 0 và mức 1)", "sec_2_2_2", 2),
    ("2.2.2.1. Sơ đồ luồng dữ liệu mức ngữ cảnh (DFD Context Diagram)", "sec_2_2_2_1", 3),
    ("2.2.2.2. Sơ đồ luồng dữ liệu mức 0 (DFD Level 0)", "sec_2_2_2_2", 3),
    ("2.2.2.3. Sơ đồ luồng dữ liệu mức 1 (Phân rã đầy đủ 5 tiến trình 1.0 → 5.0)", "sec_2_2_2_3", 3),
    ("2.2.3. Sơ đồ thực thể – liên kết (ERD toàn bộ 28 thực thể)", "sec_2_2_3", 2),
    ("2.2.3.1. Xác định các thực thể và thuộc tính", "sec_2_2_3_1", 3),
    ("2.2.3.2. Xác định các mối liên kết giữa các thực thể", "sec_2_2_3_2", 3),
    ("2.2.3.3. Xây dựng sơ đồ thực thể – liên kết (ERD mức quan niệm)", "sec_2_2_3_3", 3),
    ("2.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_2_3", 1),
    ("2.3.1. Biểu đồ ca sử dụng (Use Case tổng quát, 12 chi tiết và 12 đặc tả)", "sec_2_3_1", 2),
    ("2.3.1.1. Xác định các tác nhân (Actors)", "sec_2_3_1_1", 3),
    ("2.3.1.2. Xác định các ca sử dụng (12 Ca sử dụng trọng tâm)", "sec_2_3_1_2", 3),
    ("2.3.1.3. Biểu đồ Use Case tổng quát", "sec_2_3_1_3", 3),
    ("2.3.1.4. Biểu đồ Use Case chi tiết (12 biểu đồ cho UC01 → UC12)", "sec_2_3_1_4", 3),
    ("2.3.1.5. Đặc tả chi tiết 12 ca sử dụng (Bảng 2.16 → Bảng 2.27)", "sec_2_3_1_5", 3),
    ("2.3.2. Biểu đồ hoạt động (Activity Diagram cho 12 ca sử dụng)", "sec_2_3_2", 2),
] + [
    (f"2.3.2.{idx}. Biểu đồ hoạt động {code} — {title}", f"sec_2_3_2_{idx:02d}", 3)
    for idx, code, title in UC_META
] + [
    ("2.3.3. Biểu đồ tuần tự (Sequence Diagram 3 lớp BCE cho 12 ca sử dụng)", "sec_2_3_3", 2),
] + [
    (f"2.3.3.{idx}. Biểu đồ tuần tự {code} — {title}", f"sec_2_3_3_{idx:02d}", 3)
    for idx, code, title in UC_META
] + [
    ("2.3.4. Biểu đồ lớp (Class Diagram)", "sec_2_3_4", 2),
    ("2.3.4.1. Xác định các lớp theo kiến trúc 3 tầng BCE", "sec_2_3_4_1", 3),
    ("2.3.4.2. Xác định thuộc tính và phương thức của các lớp", "sec_2_3_4_2", 3),
    ("2.3.4.3. Xác định mối quan hệ giữa các lớp", "sec_2_3_4_3", 3),
    ("2.3.4.4. Xây dựng biểu đồ lớp tổng thể", "sec_2_3_4_4", 3),
    ("2.4. Thiết kế cơ sở dữ liệu (28 bảng chuẩn 3NF)", "sec_2_4", 1),
    ("2.4.1. Chuyển đổi mô hình thực thể – liên kết sang mô hình dữ liệu quan hệ", "sec_2_4_1", 2),
    ("2.4.2. Chuẩn hóa cơ sở dữ liệu (1NF → 2NF → 3NF)", "sec_2_4_2", 2),
    ("2.4.3. Sơ đồ cơ sở dữ liệu vật lý và kiến trúc 3 tầng logic", "sec_2_4_3", 2),
    ("2.4.4. Đặc tả cấu trúc chi tiết toàn bộ 28 bảng dữ liệu (Data Dictionary)", "sec_2_4_4", 2),
] + [
    (f"2.4.4.{idx}. Bảng {tbl_name} — {desc}", f"sec_2_4_4_{idx:02d}", 3)
    for idx, (tbl_name, desc, _cols) in enumerate(ALL_28_TABLES, start=1)
] + [
    ("2.4.5. Các ràng buộc toàn vẹn dữ liệu, Views và Stored Procedure", "sec_2_4_5", 2),
    ("2.5. Thiết kế giao diện màn hình (11 nhóm giao diện mẫu HTML minh họa)", "sec_2_5", 1),
    ("2.5.1. Giao diện đăng nhập, đăng ký khách hàng và xác thực nhân sự", "sec_2_5_1", 2),
    ("2.5.2. Giao diện trang chủ Showroom ô tô điện và xăng (mẫu HTML)", "sec_2_5_2", 2),
    ("2.5.3. Giao diện danh mục 8 dòng xe điện/xăng và sắp xếp ưu tiên", "sec_2_5_3", 2),
    ("2.5.4. Giao diện cấu hình xe theo tỉnh/thành và phiếu báo giá A4", "sec_2_5_4", 2),
    ("2.5.5. Giao diện so sánh 3 xe, phân tích TCO 5 năm và lịch trả góp", "sec_2_5_5", 2),
    ("2.5.6. Giao diện đặt lịch lái thử (QR Pass) và trợ lý AI tư vấn", "sec_2_5_6", 2),
    ("2.5.7. Giao diện Trung tâm Điều hành Executive BI và báo cáo thống kê", "sec_2_5_7", 2),
    ("2.5.8. Giao diện điều phối Auto-Ưu tiên SLA và AI hỗ trợ quản trị", "sec_2_5_8", 2),
    ("2.5.9. Giao diện quản lý kho VIN, CRM, Hợp đồng A4 và Xưởng 5S / Sạc EV", "sec_2_5_9", 2),
    ("2.5.10. Giao diện quản lý tài khoản nhân sự, 6 vai trò và bảng lương hoa hồng", "sec_2_5_10", 2),
    ("2.5.11. Giao diện ma trận phân quyền RBAC 18×6 và giao diện di động mẫu HTML", "sec_2_5_11", 2),
    ("KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "sec_kl", 0),
    ("TÀI LIỆU THAM KHẢO", "sec_refs", 0),
    ("PHỤ LỤC: BẢNG ĐỐI CHIẾU CA SỬ DỤNG VÀ BIỂU ĐỒ", "sec_phuluc", 0),
]

FIGURES_LIST = [
    # Chapter 1 (11 Figures)
    ("Hình 1.1: Mô hình xử lý cơ bản (Input – Process – Output) của Hệ thống thông tin", "fig_ch1_ipo"),
    ("Hình 1.2: Năm thành phần cấu thành Hệ thống thông tin doanh nghiệp", "fig_ch1_5parts"),
    ("Hình 1.3: Quy trình 5 bước Phân tích và Thiết kế Hệ thống thông tin", "fig_ch1_sdlc"),
    ("Hình 1.4: Ví dụ minh họa Sơ đồ Phân cấp Chức năng (BFD)", "fig_ch1_bfd"),
    ("Hình 1.5: Ví dụ minh họa Sơ đồ Luồng dữ liệu Mức ngữ cảnh (DFD Context)", "fig_ch1_dfd_ctx"),
    ("Hình 1.6: Ví dụ minh họa Sơ đồ Luồng dữ liệu Mức 0 (DFD Level 0)", "fig_ch1_dfd_l0"),
    ("Hình 1.7: Ví dụ minh họa Sơ đồ Thực thể – Liên kết (ERD chuẩn Chen)", "fig_ch1_erd"),
    ("Hình 1.8: Ví dụ minh họa Biểu đồ Ca sử dụng (UML Use Case Diagram)", "fig_ch1_uc"),
    ("Hình 1.9: Ví dụ minh họa Biểu đồ Hoạt động (UML Activity Diagram)", "fig_ch1_act"),
    ("Hình 1.10: Ví dụ minh họa Biểu đồ Tuần tự (UML Sequence Diagram 3 lớp BCE)", "fig_ch1_seq"),
    ("Hình 1.11: Ví dụ minh họa Biểu đồ Lớp (UML Class Diagram)", "fig_ch1_cls"),
    # Chapter 2.2 (9 Figures: 2.1 -> 2.9)
    ("Hình 2.1: Sơ đồ Phân cấp Chức năng (BFD) Hệ thống Quản lý Showroom Ô tô Điện và Xăng", "fig_bfd"),
    ("Hình 2.2: Sơ đồ Luồng dữ liệu Mức Ngữ cảnh (DFD Context Diagram)", "fig_dfd_ctx"),
    ("Hình 2.3: Sơ đồ Luồng dữ liệu Mức 0 (DFD Level 0 — 5 Tiến trình và 5 Kho dữ liệu)", "fig_dfd_l0"),
    ("Hình 2.4: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 1.0 (Danh mục Xe và Kho VIN)", "fig_dfd_l1_1"),
    ("Hình 2.5: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 2.0 (Bán hàng, CRM và Hợp đồng A4)", "fig_dfd_l1_2"),
    ("Hình 2.6: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 3.0 (Auto-Ưu tiên SLA và AI Hỗ trợ)", "fig_dfd_l1_3"),
    ("Hình 2.7: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 4.0 (Xưởng Dịch vụ 5S và Trạm Sạc EV)", "fig_dfd_l1_4"),
    ("Hình 2.8: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 5.0 (Nhân sự, Lương và RBAC 18×6)", "fig_dfd_l1_5"),
    ("Hình 2.9: Sơ đồ Thực thể – Liên kết (ERD Mức Quan niệm) Toàn bộ 28 Thực thể Hệ thống", "fig_erd28_concept"),
    # Chapter 2.3 (38 Figures: 2.10 -> 2.47)
    ("Hình 2.10: Biểu đồ Ca sử dụng Tổng quát (Use Case Overview — 12 Ca sử dụng và 6 Nhóm Tác nhân)", "fig_uc_gen"),
] + [
    (f"Hình 2.{10 + idx}: Biểu đồ Ca sử dụng Chi tiết {code} — {title}", f"fig_uc_{idx:02d}")
    for idx, code, title in UC_META
] + [
    (f"Hình 2.{22 + idx}: Biểu đồ Hoạt động {code} — {title}", f"fig_act_{idx:02d}")
    for idx, code, title in UC_META
] + [
    (f"Hình 2.{34 + idx}: Biểu đồ Tuần tự {code} — {title}", f"fig_seq_{idx:02d}")
    for idx, code, title in UC_META
] + [
    ("Hình 2.47: Biểu đồ Lớp Tổng thể (UML Class Diagram) — Kiến trúc 3 Lớp Hệ thống Showroom", "fig_class"),
    # Chapter 2.4 (2 Figures: 2.48 -> 2.49)
    ("Hình 2.48: Sơ đồ Lược đồ Cơ sở dữ liệu Quan hệ Vật lý Toàn bộ 28 Bảng (Chuẩn 3NF – Khổ ngang A4)", "fig_erd28"),
    ("Hình 2.49: Mô hình Kiến trúc Thiết kế 3 Tầng Logic của Hệ thống Quản lý Showroom", "fig_arch"),
    # Chapter 2.5 (14 Figures: 2.50 -> 2.63)
    ("Hình 2.50: Giao diện mẫu HTML — Đăng nhập, Đăng ký Khách hàng và Xác thực Nhân sự", "fig_ui_login"),
    ("Hình 2.51: Giao diện mẫu HTML — Trang chủ Showroom Ô tô Điện và Xăng", "fig_ui_hero"),
    ("Hình 2.52: Giao diện mẫu HTML — Danh mục 8 Dòng xe Điện/Hybrid/Xăng và Sắp xếp Ưu tiên", "fig_ui_col"),
    ("Hình 2.53: Giao diện mẫu HTML — Cấu hình Xe theo Tỉnh/Thành và Phiếu Báo giá Lăn bánh A4", "fig_ui_cfg"),
    ("Hình 2.54: Giao diện mẫu HTML — Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO) Xe Điện và Xe Xăng", "fig_ui_tco"),
    ("Hình 2.55: Giao diện mẫu HTML — Đặt lịch Lái thử QR Pass và Trợ lý AI Tư vấn", "fig_ui_ai"),
    ("Hình 2.56: Giao diện thiết kế — Trung tâm Điều hành Thống kê (Executive BI)", "fig_ui_bi"),
    ("Hình 2.57: Giao diện thiết kế — Điều phối Auto-Ưu tiên SLA và AI Hỗ trợ Quản trị", "fig_ui_ops"),
    ("Hình 2.58: Giao diện thiết kế — Quản lý Kho Số khung VIN (FIFO, Pin SoH %) và Kiểm soát Ẩn Giá vốn", "fig_ui_vin"),
    ("Hình 2.59: Giao diện thiết kế — Phễu CRM Auto-Priority, Quét QR Check-in và Hợp đồng Mua bán A4", "fig_ui_crm_hd"),
    ("Hình 2.60: Giao diện thiết kế — Xưởng Dịch vụ 5S, Cảnh báo Kho Phụ tùng và Trạm Sạc EV 350kW", "fig_ui_5s"),
    ("Hình 2.61: Giao diện thiết kế — Quản lý Tài khoản Nhân sự, 6 Vai trò và Giám sát SLA", "fig_ui_staff"),
    ("Hình 2.62: Giao diện thiết kế — Ma trận Phân quyền RBAC 2 Cấp (18×6) và Nhật ký Kiểm toán", "fig_ui_rbac"),
    ("Hình 2.63: Giao diện mẫu HTML Di động — Tra cứu Xe, Ví QR Pass và Trạm sạc EV", "fig_ui_mob"),
]

TABLES_LIST = [
    # Chapter 1 (13 Tables: 1.1 -> 1.13)
    ("Bảng 1.1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_abbr"),
    ("Bảng 1.2: Phân loại các loại Hệ thống thông tin quản lý tiêu biểu", "tbl_ch1_is_types"),
    ("Bảng 1.3: So sánh giữa Phân tích hệ thống và Thiết kế hệ thống", "tbl_ch1_an_des"),
    ("Bảng 1.4: Các bước chính trong Quy trình Phân tích và Thiết kế Hệ thống thông tin", "tbl_ch1_steps"),
    ("Bảng 1.5: Bảng ký hiệu chuẩn trong Sơ đồ Phân cấp Chức năng (BFD)", "tbl_ch1_sym_bfd"),
    ("Bảng 1.6: Bảng ký hiệu chuẩn trong Sơ đồ Luồng dữ liệu (DFD)", "tbl_ch1_sym_dfd"),
    ("Bảng 1.7: Bảng ký hiệu chuẩn trong Sơ đồ Thực thể – Liên kết (ERD)", "tbl_ch1_sym_erd"),
    ("Bảng 1.8: Bảng ký hiệu và quan hệ chuẩn trong Biểu đồ Ca sử dụng (Use Case)", "tbl_ch1_sym_uc"),
    ("Bảng 1.9: Bảng ký hiệu chuẩn trong Biểu đồ Hoạt động (Activity Diagram)", "tbl_ch1_sym_act"),
    ("Bảng 1.10: Bảng ký hiệu chuẩn trong Biểu đồ Tuần tự (Sequence Diagram)", "tbl_ch1_sym_seq"),
    ("Bảng 1.11: Bảng ký hiệu và mối quan hệ chuẩn trong Biểu đồ Lớp (Class Diagram)", "tbl_ch1_sym_cls"),
    ("Bảng 1.12: So sánh phương pháp Phân tích Hướng cấu trúc và Hướng đối tượng", "tbl_cmp_method"),
    ("Bảng 1.13: Tóm tắt câu hỏi trọng tâm mà mỗi sơ đồ PTTKHTTT trả lời", "tbl_ch1_summary"),
    # Chapter 2.1 (9 Tables: 2.1 -> 2.9)
    ("Bảng 2.1: Cơ cấu tổ chức 5 Phòng ban và 6 Chức danh vận hành tại Showroom", "tbl_org"),
    ("Bảng 2.2: Danh mục 6 Biểu mẫu nghiệp vụ chuẩn sử dụng trong hệ thống", "tbl_forms"),
    ("Bảng 2.3: Đánh giá hiện trạng — Vấn đề, Hậu quả và Giải pháp đề xuất", "tbl_gap_sol"),
    ("Bảng 2.4: Danh mục 12 Yêu cầu Chức năng trọng tâm (YC01 – YC12)", "tbl_fr"),
    ("Bảng 2.5: Tổng hợp Yêu cầu Phi chức năng của hệ thống", "tbl_nfr"),
    ("Bảng 2.6: Các Quy tắc Nghiệp vụ cốt lõi (QT01 – QT12) và Công thức tính toán", "tbl_biz_rules"),
    ("Bảng 2.7: Đặc tả 6 Luật Nghiệp vụ Auto-Ưu tiên và Phân bổ SLA (AutomationRules)", "tbl_rules"),
    ("Bảng 2.8: Danh mục 4 Chỉ thị Nghiệp vụ AI Hỗ trợ Quản trị (AiManagementInsights)", "tbl_ai_ops"),
    ("Bảng 2.9: Ma trận Phân quyền 6 Vai trò Nhân sự và Admin (Tách biệt Quyền Xem và Sửa)", "tbl_rbac6"),
    # Chapter 2.2 (4 Tables: 2.10 -> 2.13)
    ("Bảng 2.10: Mô tả chi tiết 5 Nhóm Chức năng Cấp 1 trong Sơ đồ BFD", "tbl_bfd_desc"),
    ("Bảng 2.11: Danh mục 5 Kho dữ liệu DFD (D1 – D5) ánh xạ sang 28 Bảng CSDL", "tbl_dfd_stores"),
    ("Bảng 2.12: Tổng hợp 28 Thực thể dữ liệu và phân nhóm nghiệp vụ", "tbl_ent28"),
    ("Bảng 2.13: Danh mục các Mối liên kết trọng tâm giữa các thực thể trong ERD", "tbl_rels"),
    # Chapter 2.3 (17 Tables: 2.14 -> 2.30)
    ("Bảng 2.14: Danh mục 6 Nhóm Tác nhân (Actors) tương tác với hệ thống", "tbl_actors"),
    ("Bảng 2.15: Danh mục 12 Ca sử dụng trọng tâm (UC01 – UC12)", "tbl_uc_list"),
] + [
    (f"Bảng 2.{15 + idx}: Đặc tả Ca sử dụng {code} — {title}", f"tbl_uc_{idx:02d}")
    for idx, code, title in UC_META
] + [
    ("Bảng 2.28: Phân loại 3 Nhóm lớp trong Kiến trúc Hướng đối tượng BCE", "tbl_class_3grp"),
    ("Bảng 2.29: Đặc tả Thuộc tính và Phương thức các Lớp cốt lõi trong Biểu đồ Lớp", "tbl_classes"),
    ("Bảng 2.30: Tổng hợp Mối quan hệ và Bội số giữa các Lớp trong Biểu đồ Lớp", "tbl_class_rels"),
    # Chapter 2.4 (31 Tables: 2.31 -> 2.61)
    ("Bảng 2.31: Kết quả Chuyển đổi các Liên kết ERD sang Khóa ngoại (36 FK)", "tbl_er_to_fk"),
] + [
    (f"Bảng 2.{31 + idx}: Đặc tả cấu trúc bảng {tbl_name} — {desc}", f"tbl_dd_{idx:02d}")
    for idx, (tbl_name, desc, _cols) in enumerate(ALL_28_TABLES, start=1)
] + [
    ("Bảng 2.60: Tổng hợp các Ràng buộc Toàn vẹn Dữ liệu trên AutoVerseDB", "tbl_constraints"),
    ("Bảng 2.61: Đặc tả Khung nhìn (Views) và Thủ tục lưu trữ (Stored Procedure)", "tbl_views_sp"),
    # Chapter 2.5 (1 Table: 2.62)
    ("Bảng 2.62: Tổng hợp Đặc tả Thành phần Nhập liệu, Ràng buộc và Tác vụ của 11 Nhóm Giao diện", "tbl_ui_spec"),
    # Appendix (1 Table: PL.1)
    ("Bảng PL.1: Bảng Đối chiếu Toàn bộ 12 Ca sử dụng (UC01 – UC12) với Biểu đồ và Giao diện", "tbl_pl_trace"),
]


def _allowed_in_step(bm: str, step: int) -> bool:
    if step >= 12:
        return True
    buckets = [
        {"sec_camon", "sec_nhanxet", "sec_lof", "sec_lot", "sec_abbr", "sec_lmd", "ch1",
         "sec_1_1", "sec_1_1_1", "sec_1_1_2", "sec_1_1_3", "sec_1_1_4",
         "sec_1_2", "sec_1_2_1", "sec_1_2_2", "sec_1_2_3",
         "sec_1_3", "sec_1_3_1", "sec_1_3_2", "sec_1_3_3", "sec_1_3_4",
         "fig_ch1_ipo", "fig_ch1_5parts", "fig_ch1_sdlc", "fig_ch1_bfd", "fig_ch1_dfd_ctx",
         "fig_ch1_dfd_l0", "fig_ch1_erd", "fig_ch1_uc", "fig_ch1_act", "fig_ch1_seq", "fig_ch1_cls",
         "tbl_abbr", "tbl_ch1_is_types", "tbl_ch1_an_des", "tbl_ch1_steps", "tbl_ch1_sym_bfd",
         "tbl_ch1_sym_dfd", "tbl_ch1_sym_erd", "tbl_ch1_sym_uc", "tbl_ch1_sym_act",
         "tbl_ch1_sym_seq", "tbl_ch1_sym_cls", "tbl_cmp_method", "tbl_ch1_summary"},
        {"ch2", "sec_2_1", "sec_2_1_1", "sec_2_1_2", "sec_2_1_3", "sec_2_1_4", "tbl_org", "tbl_forms"},
        {"sec_2_1_5", "sec_2_1_6", "sec_2_1_7", "sec_2_1_8", "tbl_gap_sol", "tbl_fr", "tbl_nfr", "tbl_biz_rules", "tbl_rules", "tbl_ai_ops", "tbl_rbac6"},
        {"sec_2_2", "sec_2_2_1", "sec_2_2_2", "sec_2_2_2_1", "sec_2_2_2_2", "sec_2_2_2_3", "fig_bfd", "fig_dfd_ctx", "fig_dfd_l0", "fig_dfd_l1_1", "fig_dfd_l1_2", "fig_dfd_l1_3", "fig_dfd_l1_4", "fig_dfd_l1_5", "tbl_bfd_desc", "tbl_dfd_stores"},
        {"sec_2_2_3", "sec_2_2_3_1", "sec_2_2_3_2", "sec_2_2_3_3", "fig_erd28_concept", "tbl_ent28", "tbl_rels"},
        {"sec_2_3", "sec_2_3_1", "sec_2_3_1_1", "sec_2_3_1_2", "sec_2_3_1_3", "sec_2_3_1_4", "sec_2_3_1_5", "fig_uc_gen", "tbl_actors", "tbl_uc_list"} | {f"fig_uc_{i:02d}" for i in range(1, 13)} | {f"tbl_uc_{i:02d}" for i in range(1, 13)},
        {"sec_2_3_2", "sec_2_3_3", "sec_2_3_4", "sec_2_3_4_1", "sec_2_3_4_2", "sec_2_3_4_3", "sec_2_3_4_4", "fig_class", "tbl_class_3grp", "tbl_classes", "tbl_class_rels"} | {f"sec_2_3_2_{i:02d}" for i in range(1, 13)} | {f"sec_2_3_3_{i:02d}" for i in range(1, 13)} | {f"fig_act_{i:02d}" for i in range(1, 13)} | {f"fig_seq_{i:02d}" for i in range(1, 13)},
        {"sec_2_4", "sec_2_4_1", "sec_2_4_2", "sec_2_4_3", "tbl_er_to_fk", "fig_erd28", "fig_arch"},
        {"sec_2_4_4", "sec_2_4_5", "tbl_constraints", "tbl_views_sp"} | {f"sec_2_4_4_{i:02d}" for i in range(1, 29)} | {f"tbl_dd_{i:02d}" for i in range(1, 29)},
        {"sec_2_5", "sec_2_5_1", "sec_2_5_2", "sec_2_5_3", "sec_2_5_4", "sec_2_5_5", "sec_2_5_6",
         "fig_ui_login", "fig_ui_hero", "fig_ui_col", "fig_ui_cfg", "fig_ui_tco", "fig_ui_ai"},
        {"sec_2_5_7", "sec_2_5_8", "sec_2_5_9", "sec_2_5_10", "sec_2_5_11",
         "fig_ui_bi", "fig_ui_ops", "fig_ui_vin", "fig_ui_crm_hd", "fig_ui_5s", "fig_ui_staff", "fig_ui_rbac", "fig_ui_mob", "tbl_ui_spec"},
    ]
    allowed = set()
    for i in range(min(step, len(buckets))):
        allowed |= buckets[i]
    return bm in allowed


def _render_dla_cover_content(doc, is_inner_cover: bool = False):
    """Official DLA Cover Page (Page 1 & Page 2 inner cover, both framed via Section 0 pgBorders offsetFrom='text'):
    - 100% ALL-UPPERCASE text, NO table box/gridlines
    - Top 3 header lines: bold, centered, 0 pt paragraph spacing
    - Report type: 16 pt centered; Topic title: 16 pt bold centered
    - Info lines: Left Tab stop at 7.6 cm aligning all colons (:) strictly in a vertical column!
    - Footer location & year: centered."""
    top_lines = [
        ("BỘ GIÁO DỤC VÀ ĐÀO TẠO", 13.5),
        ("TRƯỜNG ĐẠI HỌC KINH TẾ CÔNG NGHIỆP LONG AN", 14.0),
        ("KHOA CÔNG NGHỆ", 14.0),
    ]
    for i, (txt, sz) in enumerate(top_lines):
        ptop = doc.add_paragraph()
        ptop.alignment = WD_ALIGN_PARAGRAPH.CENTER
        ptop.paragraph_format.space_before = Pt(0)
        ptop.paragraph_format.space_after = Pt(0)
        ptop.paragraph_format.line_spacing = 1.35
        if is_inner_cover and i == 0:
            ptop.paragraph_format.page_break_before = True
        r = ptop.add_run(txt)
        r.bold = True; r.font.name = "Times New Roman"; r.font.size = Pt(sz)
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    logo_path = IMG_DIR / "dla_logo.png"
    if not logo_path.exists():
        logo_path = BACKUP_IMG_DIR / "dla_logo.png"
    if logo_path.exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(18)
        p_logo.paragraph_format.space_after = Pt(22)
        p_logo.add_run().add_picture(str(logo_path), width=Inches(1.38))

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(6)
    p2.paragraph_format.space_after = Pt(18)
    p2.paragraph_format.line_spacing = 1.45
    ra = p2.add_run("BÁO CÁO HỌC PHẦN\n")
    ra.bold = True; ra.font.name = "Times New Roman"; ra.font.size = Pt(16); ra.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    rb = p2.add_run("PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG THÔNG TIN")
    rb.bold = True; rb.font.name = "Times New Roman"; rb.font.size = Pt(14); rb.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(8)
    p_title.paragraph_format.space_after = Pt(36)
    p_title.paragraph_format.line_spacing = 1.45
    rc = p_title.add_run("ĐỀ TÀI:\n")
    rc.bold = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(14); rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    rd = p_title.add_run("PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG\nQUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG")
    rd.bold = True; rd.font.name = "Times New Roman"; rd.font.size = Pt(16); rd.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    # Info block with Left Tab stop aligning all colons (:) strictly vertically!
    info_pairs = [
        ("GIẢNG VIÊN HƯỚNG DẪN", ": THS. NGÔ VĂN LINH"),
        ("SINH VIÊN THỰC HIỆN", ": NGUYỄN VÕ PHƯỚC LỘC"),
        ("MSSV", ": 2452010004"),
        ("LỚP", ": 24TH"),
    ]
    if is_inner_cover:
        info_pairs.append(("CHUYÊN NGÀNH", ": CÔNG NGHỆ THÔNG TIN"))
        info_pairs.append(("HỆ ĐÀO TẠO", ": ĐẠI HỌC CHÍNH QUY"))

    for label, val in info_pairs:
        pi = doc.add_paragraph()
        pi.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pi.paragraph_format.left_indent = Cm(1.2)
        pi.paragraph_format.space_before = Pt(4)
        pi.paragraph_format.space_after = Pt(6)
        pi.paragraph_format.line_spacing = 1.35
        pPr = pi._p.get_or_add_pPr()
        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "left")
        tab.set(qn("w:pos"), str(int(7.8 * 567)))  # Aligns ':' cleanly at 7.8 cm inside 15.5 cm text box!
        tabs.append(tab)
        pPr.append(tabs)
        rl = pi.add_run(f"{label}\t{val}")
        rl.bold = True; rl.font.name = "Times New Roman"; rl.font.size = Pt(13)
        rl.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p_bot = doc.add_paragraph()
    p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bot.paragraph_format.space_before = Pt(52 if is_inner_cover else 86)
    p_bot.paragraph_format.space_after = Pt(0)
    rbot = p_bot.add_run("TÂY NINH, 2026")
    rbot.bold = True; rbot.font.name = "Times New Roman"; rbot.font.size = Pt(13.5)
    rbot.font.color.rgb = RGBColor(0x00, 0x00, 0x00)


def build_front_matter_and_chapter1(doc, step: int = 12):
    # --- SECTION 1: COVER PAGE 1 (FRAMED) + INNER COVER PAGE 2 (UNFRAMED), NO PAGE NUMBERS ---
    s0 = doc.sections[0]
    s0.page_width = Cm(21.0); s0.page_height = Cm(29.7)
    s0.top_margin = Cm(2.0); s0.bottom_margin = Cm(2.0)
    s0.left_margin = Cm(3.5); s0.right_margin = Cm(2.0)
    s0.different_first_page_header_footer = False
    clear_header_footer(s0)
    add_page_border_to_section(s0)

    _render_dla_cover_content(doc, is_inner_cover=False)
    _render_dla_cover_content(doc, is_inner_cover=True)

    # --- SECTION 2: FRONT MATTER (LỜI CẢM ƠN -> LỜI MỞ ĐẦU), ROMAN NUMERALS (i, ii...) ---
    s1 = doc.add_section(WD_SECTION.NEW_PAGE)
    s1.page_width = Cm(21.0); s1.page_height = Cm(29.7)
    s1.top_margin = Cm(2.0); s1.bottom_margin = Cm(2.0)
    s1.left_margin = Cm(3.5); s1.right_margin = Cm(2.0)
    s1.different_first_page_header_footer = False
    remove_page_border_from_section(s1)
    configure_header_footer(s1, num_fmt="lowerRoman", start_at=1)

    add_h1(doc, "LỜI CẢM ƠN", "sec_camon")
    add_para(doc, "Đầu tiên, em xin gửi lời cảm ơn chân thành đến tập thể quý Thầy Cô Trường Đại học Kinh tế Công nghiệp Long An (DLA) và quý Thầy Cô Khoa Công nghệ đã tận tâm giảng dạy, trang bị những kiến thức nền tảng vững chắc về Phân tích Thiết kế Hệ thống Thông tin, Cơ sở dữ liệu quan hệ chuẩn hóa và Kỹ thuật phát triển phần mềm hiện đại.")
    add_para(doc, "Đặc biệt, em xin bày tỏ lòng biết ơn sâu sắc nhất tới Thầy ThS. Ngô Văn Linh – Giảng viên hướng dẫn học phần Phân tích và Thiết kế Hệ thống Thông tin (Lớp 24TH). Thầy đã trực tiếp hướng dẫn chi tiết về phương pháp tiếp cận bài toán, cấu trúc chuẩn mực của một bản đặc tả phân tích thiết kế hướng cấu trúc (BFD, DFD, ERD) kết hợp hướng đối tượng (UML Use Case, Activity, Sequence, Class), cũng như những yêu cầu thực tiễn để bản thiết kế sát với hoạt động doanh nghiệp.")
    add_para(doc, "Trong suốt quá trình thực hiện đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\", em đã nỗ lực vận dụng tối đa kiến thức đã học kết hợp tìm hiểu quy trình quản trị đại lý ô tô hiện đại. Tuy nhiên do thời gian và kinh nghiệm thực tế còn hạn chế, báo cáo khó tránh khỏi những thiếu sót. Em rất mong nhận được những nhận xét, góp ý quý báu từ Thầy để hoàn thiện hơn nữa kiến thức và hành trang nghề nghiệp của mình.")
    add_para(doc, "Em xin chân thành cảm ơn!")

    def _make_borderless_sig_table(left_w=2.8, right_w=3.4):
        tb = doc.add_table(rows=1, cols=2)
        tb.alignment = WD_TABLE_ALIGNMENT.CENTER
        tb._tbl.tblPr.append(parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            '<w:top w:val="none"/><w:bottom w:val="none"/>'
            '<w:left w:val="none"/><w:right w:val="none"/>'
            '<w:insideH w:val="none"/><w:insideV w:val="none"/>'
            '</w:tblBorders>'
        ))
        tb.rows[0]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        tb.rows[0].cells[0].width = Inches(left_w)
        tb.rows[0].cells[1].width = Inches(right_w)
        return tb.rows[0].cells[0], tb.rows[0].cells[1]

    def _add_sig_line(cell, text, bold=False, italic=False, size=12.5, space_before=0, space_after=2, first=False):
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.2
        r = p.add_run(text)
        r.bold = bold; r.italic = italic
        r.font.name = "Times New Roman"; r.font.size = Pt(size)
        r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    c_sv_l, c_sv_r = _make_borderless_sig_table(2.7, 3.3)
    c_sv_l.paragraphs[0].text = ""
    _add_sig_line(c_sv_r, "Tây Ninh, ngày .... tháng .... năm 2026", italic=True, size=12, space_before=8, space_after=3, first=True)
    _add_sig_line(c_sv_r, "SINH VIÊN THỰC HIỆN", bold=True, size=12.5, space_after=2)
    _add_sig_line(c_sv_r, "(Ký và ghi rõ họ tên)", italic=True, size=11, space_after=56)
    _add_sig_line(c_sv_r, "Nguyễn Võ Phước Lộc", bold=True, size=13, space_after=2)
    _add_sig_line(c_sv_r, "MSSV: 2452010004 – Lớp: 24TH", size=11.5, space_after=0)

    add_h1(doc, "NHẬN XÉT CỦA GIẢNG VIÊN", "sec_nhanxet", page_break_before=True)
    for _ in range(14):
        pd = doc.add_paragraph()
        pd.paragraph_format.space_before = Pt(3)
        pd.paragraph_format.space_after = Pt(7)
        pd.paragraph_format.line_spacing = 1.22
        pPr = pd._p.get_or_add_pPr()
        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "right"); tab.set(qn("w:leader"), "dot")
        tab.set(qn("w:pos"), str(int(15.4 * 567)))
        tabs.append(tab); pPr.append(tabs)
        r_dot = pd.add_run("\t"); r_dot.font.name = "Times New Roman"; r_dot.font.size = Pt(13)

    c_gv_l, c_gv_r = _make_borderless_sig_table(2.7, 3.3)
    _add_sig_line(c_gv_l, "ĐIỂM ĐÁNH GIÁ", bold=True, size=12.5, space_before=14, space_after=8, first=True)
    _add_sig_line(c_gv_l, "Điểm bằng số: ............ / 10", bold=True, size=12, space_after=8)
    _add_sig_line(c_gv_l, "Điểm bằng chữ: ........................", size=11.5, space_after=0)
    _add_sig_line(c_gv_r, "Tây Ninh, ngày .... tháng .... năm 2026", italic=True, size=12, space_before=14, space_after=3, first=True)
    _add_sig_line(c_gv_r, "GIẢNG VIÊN HƯỚNG DẪN", bold=True, size=12.5, space_after=2)
    _add_sig_line(c_gv_r, "(Ký và ghi rõ họ tên)", italic=True, size=11, space_after=56)
    _add_sig_line(c_gv_r, "ThS. Ngô Văn Linh", bold=True, size=13, space_after=0)

    # MỤC LỤC, DANH MỤC HÌNH ẢNH, DANH MỤC BẢNG BIỂU, TỪ VIẾT TẮT (MỖI MỤC RIÊNG TRANG!)
    add_h1(doc, "MỤC LỤC", "sec_toc", page_break_before=True)
    add_word_toc_field(doc)
    for title, bm, lvl in TOC_ITEMS:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, title, bm, level=lvl)

    add_h1(doc, "DANH MỤC HÌNH ẢNH", "sec_lof", page_break_before=True)
    for cap, bm in FIGURES_LIST:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, cap, bm, level=1, is_list=True)

    add_h1(doc, "DANH MỤC BẢNG BIỂU", "sec_lot", page_break_before=True)
    for cap, bm in TABLES_LIST:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, cap, bm, level=1, is_list=True)

    add_h1(doc, "DANH MỤC TỪ VIẾT TẮT", "sec_abbr", page_break_before=True)
    add_table(doc, ["Viết tắt", "Tiếng Anh đầy đủ", "Giải nghĩa trong báo cáo học phần"], [
        ["HTTT / PTTK", "Information System / System Analysis & Design", "Hệ thống thông tin / Phân tích thiết kế hệ thống thông tin"],
        ["BFD / DFD / ERD", "Business Function / Data Flow / Entity-Relationship Diagram", "Sơ đồ phân cấp chức năng / Luồng dữ liệu / Thực thể – liên kết"],
        ["UML / BCE", "Unified Modeling Language / Boundary-Control-Entity", "Ngôn ngữ mô hình hóa thống nhất / Kiến trúc 3 lớp Biên – Điều khiển – Thực thể"],
        ["EV / PHEV / ICE", "Electric / Plug-in Hybrid / Internal Combustion Engine", "Xe thuần điện / Xe xăng lai điện sạc ngoài / Xe động cơ xăng"],
        ["VIN", "Vehicle Identification Number", "Số khung định danh duy nhất cho từng xe vật lý trong kho"],
        ["DMS / ERP", "Dealer Management System / Enterprise Resource Planning", "Hệ thống quản trị đại lý ô tô và nguồn lực doanh nghiệp"],
        ["TCO", "Total Cost of Ownership", "Tổng chi phí sở hữu xe 5 năm (mua xe, thuế, điện/xăng, bảo dưỡng)"],
        ["SLA", "Service Level Agreement", "Cam kết thời gian phản hồi tối đa theo tầng ưu tiên (P1: 15 phút)"],
        ["RBAC", "Role-Based Access Control", "Kiểm soát truy cập theo vai trò (tách biệt CanView và CanEdit)"],
        ["RAG", "Retrieval-Augmented Generation", "Kỹ thuật trợ lý AI truy xuất dữ liệu trực tiếp từ CSDL trước khi phản hồi"],
        ["SoH / FIFO", "State of Health / First-In First-Out", "Sức khỏe pin cao áp EV (%) / Quy tắc ưu tiên xuất kho nhập trước"],
        ["HTML / UI", "HyperText Markup Language / User Interface", "Giao diện Web và di động mẫu dựng bằng HTML minh họa thiết kế màn hình"],
        ["3NF", "Third Normal Form", "Dạng chuẩn bậc 3 trong thiết kế cơ sở dữ liệu quan hệ"],
    ], "Bảng 1.1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_abbr", [1.2, 2.2, 2.9])

    # ================= LỜI MỞ ĐẦU =================
    add_h1(doc, "LỜI MỞ ĐẦU", "sec_lmd", page_break_before=True)
    add_para(doc, "Thị trường ô tô Việt Nam đang bước vào giai đoạn chuyển dịch mạnh mẽ nhất lịch sử khi các dòng xe động cơ đốt trong (ICE) song hành cùng xe xăng lai điện (Hybrid) và xe thuần điện (EV). Theo thống kê thị trường ô tô Việt Nam năm 2025 do Báo VnExpress tổng hợp từ số liệu toàn ngành, tổng doanh số ô tô tại Việt Nam đã lập kỷ lục mới với hơn 604.000 xe bán ra (tăng khoảng 22% so với năm 2024), trong đó khối thành viên VAMA đạt 375.736 xe và riêng mảng xe thuần điện VinFast bứt phá lên 175.099 xe; nhóm xe điện hóa (EV và Hybrid) đã chiếm khoảng 30% tổng thị phần toàn ngành [12, 13]. Bên cạnh đó, Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 của Chính phủ tiếp tục gia hạn chính sách miễn 100% lệ phí trước bạ lần đầu cho ô tô điện chạy pin đến hết ngày 28/02/2027 [1], song song với quy định mức thu 10%–12% đối với ô tô xăng tại Nghị định 10/2022/NĐ-CP [2]. Trong bối cảnh đó, các Showroom ô tô hiện đại buộc phải kinh doanh và bảo dưỡng đồng thời cả xe điện lẫn xe xăng trên cùng một hệ thống quản lý thống nhất. Chính vì vậy, đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\" được lựa chọn để giải quyết bài toán thực tiễn cấp thiết này.", "1. Lý do chọn đề tài: ", citations=[1, 2, 12, 13])
    add_para(doc, "Đề tài hướng tới ba mục tiêu trọng tâm của học phần Phân tích và Thiết kế Hệ thống Thông tin: (i) Khảo sát, đặc tả đầy đủ các yêu cầu nghiệp vụ cốt lõi của một Showroom ô tô điện và xăng (trưng bày, cấu hình xe, tính chi phí sở hữu 5 năm TCO, đặt cọc khóa số khung VIN, lái thử QR, thu cũ đổi mới Trade-In, bảo dưỡng xưởng 5S/trạm sạc, cơ chế Auto-Ưu tiên SLA, AI hỗ trợ tư vấn/quản trị và phân quyền RBAC 2 cấp); (ii) Mô hình hóa đồng bộ theo cả hai phương pháp Hướng cấu trúc (BFD, DFD mức ngữ cảnh/0/1, ERD 28 thực thể) và Hướng đối tượng (UML Use Case tổng quát và 12 chi tiết kèm 12 bảng đặc tả, 12 biểu đồ Hoạt động, 12 biểu đồ Tuần tự 3 lớp BCE và Biểu đồ Lớp); (iii) Thiết kế cơ sở dữ liệu quan hệ 28 bảng chuẩn 3NF kèm thiết kế trực quan 11 nhóm giao diện màn hình mẫu HTML minh họa.", "2. Mục tiêu đề tài: ")
    add_para(doc, "Đối tượng nghiên cứu là toàn bộ quy trình nghiệp vụ kinh doanh, trưng bày, định giá lăn bánh, đặt cọc khóa VIN, lái thử QR, thu cũ đổi mới (Trade-In), bảo dưỡng xưởng dịch vụ 5S, quản lý trạm sạc EV, điều phối ưu tiên tự động SLA, chấm công tính hoa hồng và quản trị phân quyền nhân sự tại Showroom ô tô điện và xăng. Phạm vi nghiên cứu bao phủ mô hình 3 chi nhánh 5S, 5 phòng ban, 6 chức danh nhân sự, 8 dòng xe (EV, Hybrid, Xăng) và 28 thực thể dữ liệu cốt lõi.", "3. Đối tượng và phạm vi nghiên cứu: ")
    add_para(doc, "Đề tài sử dụng kết hợp các phương pháp chuẩn hóa từ hệ thống giáo trình đại học và tài liệu chuyên ngành tại Việt Nam: (a) Khảo sát quy trình bán lẻ – hậu mãi ô tô điện và xăng gắn với hành lang pháp lý Việt Nam (Nghị định 51/2025/NĐ-CP, Nghị định 10/2022/NĐ-CP, Thông tư 60/2023/TT-BTC, Luật Giao dịch điện tử 2023); (b) Phân tích và mô hình hóa theo hướng cấu trúc và hướng đối tượng UML dựa trên giáo trình Phân tích và Thiết kế HTTT của Trường ĐH CNTT – ĐHQG TP.HCM, Học viện Công nghệ Bưu chính Viễn thông PTIT và tài liệu UML tiếng Việt [7, 8, 14]; (c) Thiết kế và chuẩn hóa cơ sở dữ liệu quan hệ bậc 3 dựa trên học liệu Cơ sở Dữ liệu của ĐH Công nghệ – ĐHQGHN, ĐH Bách Khoa Hà Nội và ĐH Kinh tế Quốc dân [9, 10, 11]; (d) Thiết kế bản mẫu giao diện HTML minh họa theo 10 nguyên tắc vàng UI/UX [16].", "4. Phương pháp thực hiện: ", citations=[7, 8, 9, 10, 11, 14, 16])
    add_para(doc, "Báo cáo gồm 5 phần chính: Lời mở đầu; Chương 1 – Cơ sở lý thuyết (trình bày có hệ thống lý thuyết HTTT, bảng ký hiệu, các bước xây dựng, ví dụ minh họa và cách đọc cho toàn bộ các sơ đồ hướng cấu trúc và hướng đối tượng); Chương 2 – Nội dung thực hiện (2.1 Mô tả bài toán và biểu mẫu, 2.2 Hướng cấu trúc, 2.3 Hướng đối tượng đầy đủ 12 ca sử dụng, 2.4 Thiết kế CSDL 28 bảng 3NF và 2.5 Thiết kế 11 nhóm giao diện màn hình); Kết luận và Hướng phát triển; Tài liệu tham khảo (17 nguồn Việt Nam chính thống) cùng Phụ lục đối chiếu toàn bộ ca sử dụng và biểu đồ.", "5. Bố cục báo cáo: ")

    # --- SECTION 3: CHƯƠNG 1 TRỞ ĐI — ARABIC NUMERALS (1, 2, 3...) ---
    s2 = doc.add_section(WD_SECTION.NEW_PAGE)
    s2.page_width = Cm(21.0); s2.page_height = Cm(29.7)
    s2.top_margin = Cm(2.0); s2.bottom_margin = Cm(2.0)
    s2.left_margin = Cm(3.5); s2.right_margin = Cm(2.0)
    s2.different_first_page_header_footer = False
    remove_page_border_from_section(s2)
    configure_header_footer(s2, num_fmt="decimal", start_at=1)

    set_chapter(1)
    # ================= CHƯƠNG 1. CƠ SỞ LÝ THUYẾT (PHONG CÁCH SƯ PHẠM 9.5/10!) =================
    add_h1(doc, "CHƯƠNG 1. CƠ SỞ LÝ THUYẾT", "ch1")

    add_h2(doc, "1.1. Giới thiệu về phân tích và thiết kế hệ thống thông tin", "sec_1_1")

    add_h3(doc, "1.1.1. Khái niệm hệ thống thông tin", "sec_1_1_1")
    add_para(doc, "Theo Giáo trình Phân tích và Thiết kế Hệ thống Thông tin của Trường Đại học Công nghệ Thông tin (ĐHQG TP.HCM) và Học viện Công nghệ Bưu chính Viễn thông (PTIT) [7, 8], Hệ thống thông tin (Information System – IS) là tập hợp các thành phần có tổ chức và liên kết chặt chẽ nhằm thu thập dữ liệu đầu vào (Input), xử lý biến đổi và lưu trữ (Process & Storage), đồng thời phân phối thông tin đầu ra (Output) kèm vòng phản hồi kiểm soát (Feedback) phục vụ tác nghiệp và ra quyết định quản trị (Hình 1.1).", citations=[7, 8])
    add_figure(doc, "p95_ch1_01_ipo.png",
               "Hình 1.1: Mô hình xử lý cơ bản (Input – Process – Output) của Hệ thống thông tin",
               "Tổng hợp theo Giáo trình PTTKHTTT — UIT & PTIT", "fig_ch1_ipo", width_inches=5.75, cite_ref=7)
    add_para(doc, "Dựa vào cấp độ quản lý và mục tiêu hỗ trợ doanh nghiệp, các hệ thống thông tin quản lý phổ biến được phân thành bốn nhóm chính như tổng hợp tại Bảng 1.2.")
    add_table(doc, ["Loại HTTT", "Tên tiếng Anh", "Chức năng chính", "Ví dụ thực tế trong Showroom ô tô"], [
        ["Hệ thống xử lý giao dịch (TPS)", "Transaction Processing System", "Ghi nhận, kiểm tra và lưu trữ các giao dịch hàng ngày chính xác", "Đặt cọc khóa VIN, Check-in lái thử QR, lập lệnh xưởng 5S"],
        ["Hệ thống thông tin quản lý (MIS)", "Management Information System", "Tổng hợp dữ liệu giao dịch thành báo cáo định kỳ cho cấp quản lý", "Báo cáo doanh thu theo EV/Hybrid/Xăng, bảng lương hoa hồng"],
        ["Hệ thống hỗ trợ quyết định (DSS)", "Decision Support System", "Phân tích kịch bản, dự báo và khuyến nghị hành động tối ưu", "Bộ máy Auto-Ưu tiên SLA, 4 Chỉ thị AI Quản trị, phân tích TCO"],
        ["Hệ thống điều hành cấp cao (EIS)", "Executive Information System", "Hiển thị nhanh chỉ số KPI chiến lược hợp nhất cho Ban Giám đốc", "Bảng điều khiển Executive BI đa chi nhánh theo thời gian thực"],
    ], "Bảng 1.2: Phân loại các loại Hệ thống thông tin quản lý tiêu biểu", "tbl_ch1_is_types", [1.35, 1.45, 1.75, 1.75], compact=True)

    add_h3(doc, "1.1.2. Các thành phần của hệ thống thông tin", "sec_1_1_2")
    add_para(doc, "Một hệ thống thông tin hoàn chỉnh hoạt động hiệu quả nhờ sự phối hợp đồng bộ của năm thành phần nền tảng xoay quanh trục Dữ liệu trung tâm như minh họa tại Hình 1.2 [7, 8]:", citations=[7, 8])
    add_para(doc, "Máy chủ xử lý, máy chủ cơ sở dữ liệu, hệ thống mạng, máy tính tại Showroom, máy quét mã QR Check-in và điện thoại di động của khách hàng.", "1. Phần cứng (Hardware): ", bullet=True)
    add_para(doc, "Hệ quản trị cơ sở dữ liệu quan hệ, phần mềm cổng quản trị Showroom (DMS/ERP), giao diện Web trưng bày xe và giao diện di động khách hàng.", "2. Phần mềm (Software): ", bullet=True)
    add_para(doc, "Nguồn tài nguyên cốt lõi chứa hồ sơ 8 dòng xe, 16 số khung VIN, khách hàng VIP, hợp đồng, lịch bảo dưỡng 5S, phụ tùng và nhật ký kiểm toán.", "3. Dữ liệu (Data): ", bullet=True)
    add_para(doc, "Các quy tắc nghiệp vụ (tính thuế trước bạ 0% cho EV và 10%–12% cho xe xăng), quy trình phê duyệt Trade-In, cam kết SLA và chính sách phân quyền.", "4. Quy trình và Chính sách (Procedures): ", bullet=True)
    add_para(doc, "Khách hàng, Chuyên viên Sales, Marketing, Kỹ sư Xưởng 5S, Tài chính – HR, Ban Giám đốc và đội ngũ quản trị kỹ thuật.", "5. Con người (People): ", bullet=True)
    add_figure(doc, "p95_ch1_02_5parts.png",
               "Hình 1.2: Năm thành phần cấu thành Hệ thống thông tin doanh nghiệp",
               "Tổng hợp theo Giáo trình PTTKHTTT — PTIT", "fig_ch1_5parts", width_inches=5.65, cite_ref=8)

    add_h3(doc, "1.1.3. Vai trò của phân tích và thiết kế hệ thống thông tin", "sec_1_1_3")
    add_para(doc, "Phân tích và thiết kế hệ thống thông tin là cầu nối bắt buộc giữa nhu cầu vận hành thực tế của doanh nghiệp với sản phẩm phần mềm cuối cùng [7, 8]. Trong đó, hoạt động Phân tích tập trung trả lời câu hỏi hệ thống cần làm gì (What), còn hoạt động Thiết kế trả lời câu hỏi hệ thống thực hiện bằng cách nào (How). Sự khác biệt bổ trợ giữa hai giai đoạn được đối chiếu rõ tại Bảng 1.3.", citations=[7, 8])
    add_table(doc, ["Tiêu chí", "Phân tích hệ thống (System Analysis)", "Thiết kế hệ thống (System Design)"], [
        ["Câu hỏi trung tâm", "Hệ thống cần làm những gì? (What)", "Hệ thống sẽ được xây dựng như thế nào? (How)"],
        ["Mục tiêu chính", "Hiểu đúng hiện trạng, chuẩn hóa yêu cầu và quy tắc nghiệp vụ", "Đề xuất kiến trúc phần mềm, CSDL chuẩn 3NF và giao diện tối ưu"],
        ["Sản phẩm đầu ra", "Bảng yêu cầu, BFD, DFD, ERD quan niệm, Use Case và đặc tả", "Lược đồ quan hệ 3NF, Data Dictionary, Sequence, Class, Giao diện"],
        ["Góc nhìn ưu tiên", "Đứng từ góc nhìn nghiệp vụ của doanh nghiệp và người dùng", "Đứng từ góc nhìn kỹ thuật, hiệu năng, bảo mật và toàn vẹn dữ liệu"],
    ], "Bảng 1.3: So sánh giữa Phân tích hệ thống và Thiết kế hệ thống", "tbl_ch1_an_des", [1.3, 2.5, 2.5], compact=True)

    add_h3(doc, "1.1.4. Quy trình phân tích và thiết kế hệ thống thông tin", "sec_1_1_4")
    add_para(doc, "Theo Giáo trình Phân tích và Thiết kế Hệ thống Thông tin của Học viện Công nghệ Bưu chính Viễn thông (PTIT) [8], quy trình xây dựng hệ thống thông tin được tổ chức thành năm bước tuần tự khép kín có phản hồi kiểm chứng ở từng chặng (Hình 1.3 và Bảng 1.4).", citations=[8])
    add_figure(doc, "p95_ch1_03_sdlc.png",
               "Hình 1.3: Quy trình 5 bước Phân tích và Thiết kế Hệ thống thông tin",
               "Tổng hợp theo Giáo trình PTTKHTTT — PTIT", "fig_ch1_sdlc", width_inches=6.05, cite_ref=8)
    add_table(doc, ["Bước", "Tên giai đoạn", "Nội dung thực hiện trọng tâm", "Sản phẩm bàn giao"], [
        ["1", "Khảo sát hiện trạng", "Thu thập quy trình, biểu mẫu, phỏng vấn phòng ban, nhận diện bất cập", "Báo cáo hiện trạng, danh mục biểu mẫu và bài toán"],
        ["2", "Phân tích yêu cầu", "Xác định yêu cầu chức năng, phi chức năng và quy tắc nghiệp vụ", "Bảng YC01..YC12, NFR, quy tắc QT01..QT12"],
        ["3", "Mô hình hóa nghiệp vụ", "Xây dựng sơ đồ hướng cấu trúc (BFD, DFD, ERD) và UML (Use Case, Activity)", "Bộ sơ đồ phân tích nhất quán giữa các phòng ban"],
        ["4", "Thiết kế hệ thống", "Thiết kế Sequence, Class, CSDL chuẩn 3NF, ràng buộc và giao diện màn hình", "Lược đồ 28 bảng 3NF, Data Dictionary, bản mẫu UI"],
        ["5", "Cài đặt và Kiểm thử", "Lập trình, kiểm thử chức năng, kiểm thử bảo mật RBAC và bàn giao", "Hệ thống vận hành ổn định, tài liệu hướng dẫn"],
    ], "Bảng 1.4: Các bước chính trong Quy trình Phân tích và Thiết kế Hệ thống thông tin", "tbl_ch1_steps", [0.45, 1.35, 2.45, 2.05], compact=True)

    # ================= 1.2 HƯỚNG CẤU TRÚC (NHỊP 4 PHẦN: KHÁI NIỆM -> KÝ HIỆU -> CÁC BƯỚC -> VÍ DỤ & CÁCH ĐỌC) =================
    add_h2(doc, "1.2. Phân tích và thiết kế hệ thống theo hướng cấu trúc", "sec_1_2")
    add_para(doc, "Phương pháp hướng cấu trúc tiếp cận bài toán theo tư duy phân rã từ trên xuống (Top-Down), tách biệt rõ góc nhìn chức năng – luồng xử lý (BFD, DFD) và góc nhìn cấu trúc dữ liệu (ERD) [7, 8]. Đây là nền tảng đặc biệt hiệu quả để kiểm soát đầy đủ phạm vi nghiệp vụ và thiết kế cơ sở dữ liệu quan hệ chuẩn hóa.", citations=[7, 8])

    add_h3(doc, "1.2.1. Sơ đồ phân cấp chức năng (Business Function Diagram – BFD)", "sec_1_2_1")
    add_para(doc, "Sơ đồ phân cấp chức năng (BFD) là biểu đồ dạng cây biểu diễn cấu trúc phân rã các chức năng nghiệp vụ của hệ thống từ mức tổng quát xuống mức chi tiết [8]. BFD chỉ tập trung xác định hệ thống cần có những chức năng nào mà chưa mô tả trình tự thời gian hay luồng dữ liệu. Bảng 1.5 tóm tắt các ký hiệu chuẩn sử dụng khi vẽ BFD.", citations=[8])
    add_table(doc, ["Thành phần", "Ký hiệu sử dụng", "Ý nghĩa và quy tắc trình bày"], [
        ["Chức năng gốc (Mức 0)", "Hình chữ nhật nằm trên cùng (tô màu nhấn)", "Ghi tên toàn hệ thống, là nút gốc duy nhất của sơ đồ"],
        ["Nhóm chức năng (Mức 1)", "Hình chữ nhật xếp ngang dưới nút gốc", "Đánh số 1, 2, 3... ứng với các phân hệ nghiệp vụ lớn"],
        ["Chức năng lá (Mức 2)", "Hình chữ nhật liệt kê dọc dưới từng nhóm", "Đánh số 1.1, 1.2... bắt đầu bằng động từ hành động ngắn gọn"],
        ["Đường phân cấp", "Đoạn thẳng gấp khúc nối từ trên xuống", "Thể hiện quan hệ bao hàm (cha – con), không mang ý nghĩa thứ tự chạy"],
    ], "Bảng 1.5: Bảng ký hiệu chuẩn trong Sơ đồ Phân cấp Chức năng (BFD)", "tbl_ch1_sym_bfd", [1.55, 1.95, 2.80], compact=True)
    add_para(doc, "Bước 1: Xác định tên hệ thống tại nút gốc. Bước 2: Gom nhóm toàn bộ yêu cầu chức năng thành 4 đến 6 phân hệ lớn (Mức 1) bảo đảm không trùng lắp. Bước 3: Phân rã mỗi phân hệ thành các chức năng tác nghiệp cụ thể (Mức 2) ngắn gọn và rõ nghĩa. Bước 4: Rà soát tính đầy đủ so với danh mục yêu cầu chức năng.", "Các bước xây dựng BFD: ", bullet=True)
    add_figure(doc, "p95_ch1_04_bfd.png",
               "Hình 1.4: Ví dụ minh họa Sơ đồ Phân cấp Chức năng (BFD)",
               "Minh họa chuẩn hóa theo Giáo trình PTTKHTTT — PTIT", "fig_ch1_bfd", width_inches=5.85, cite_ref=8)
    add_para(doc, "Đọc từ đỉnh cây xuống các nhánh trái sang phải: hệ thống bán hàng minh họa tại Hình 1.4 gồm 3 nhóm chức năng lớn (Quản lý sản phẩm, Quản lý bán hàng, Báo cáo thống kê) và mỗi nhóm lại phân rã thành 3 chức năng tác nghiệp lá.", "Cách đọc sơ đồ minh họa: ", bullet=True)

    add_h3(doc, "1.2.2. Sơ đồ luồng dữ liệu (Data Flow Diagram – DFD)", "sec_1_2_2")
    add_para(doc, "Sơ đồ luồng dữ liệu (DFD) mô tả con đường di chuyển, biến đổi và lưu trữ dữ liệu xuyên suốt các tiến trình nghiệp vụ của hệ thống [8]. DFD sử dụng bốn ký hiệu chuẩn mực theo Bảng 1.6 và tuân thủ nguyên tắc cân bằng luồng dữ liệu (Balancing) giữa các mức Ngữ cảnh, Mức 0 và Mức 1.", citations=[8])
    add_table(doc, ["Thành phần", "Ký hiệu sử dụng", "Ý nghĩa và quy tắc đặt tên"], [
        ["Tác nhân ngoài (External Entity)", "Hình chữ nhật (nền xanh nhạt)", "Cá nhân, phòng ban hoặc hệ thống ngoài tương tác với hệ thống (danh từ)"],
        ["Tiến trình (Process)", "Hình elip / tròn chia 2 ngăn (mã số + tên)", "Hoạt động xử lý biến đổi dữ liệu đầu vào thành đầu ra (động từ)"],
        ["Kho dữ liệu (Data Store)", "Hai đường song song mở bên phải (D1, D2...)", "Nơi lưu trữ dữ liệu lâu dài; dữ liệu không tự đi thẳng giữa hai kho"],
        ["Luồng dữ liệu (Data Flow)", "Mũi tên liền nét có ghi nhãn danh từ", "Gói dữ liệu di chuyển giữa tác nhân, tiến trình và kho dữ liệu"],
    ], "Bảng 1.6: Bảng ký hiệu chuẩn trong Sơ đồ Luồng dữ liệu (DFD)", "tbl_ch1_sym_dfd", [1.75, 1.95, 2.60], compact=True)
    add_para(doc, "Bước 1: Vẽ DFD Mức ngữ cảnh gồm 1 tiến trình số 0 duy nhất và các tác nhân ngoài kèm luồng dữ liệu vào/ra. Bước 2: Vẽ DFD Mức 0 bằng cách mở rộng tiến trình 0 thành các tiến trình chính (1.0, 2.0...) tương ứng các nhánh cấp 1 của BFD và bổ sung các kho dữ liệu D1, D2... Bước 3: Phân rã từng tiến trình chính thành DFD Mức 1 (1.1, 1.2...) bảo đảm giữ nguyên toàn bộ luồng dữ liệu biên với mức cha.", "Các bước xây dựng DFD: ", bullet=True)
    add_figure(doc, "p95_ch1_05_dfd_ctx.png",
               "Hình 1.5: Ví dụ minh họa Sơ đồ Luồng dữ liệu Mức ngữ cảnh (DFD Context)",
               "Minh họa chuẩn hóa theo Giáo trình PTTKHTTT — PTIT", "fig_ch1_dfd_ctx", width_inches=5.75, cite_ref=8)
    add_figure(doc, "p95_ch1_06_dfd_l0.png",
               "Hình 1.6: Ví dụ minh họa Sơ đồ Luồng dữ liệu Mức 0 (DFD Level 0)",
               "Minh họa chuẩn hóa theo Giáo trình PTTKHTTT — PTIT", "fig_ch1_dfd_l0", width_inches=5.85, cite_ref=8)
    add_para(doc, "Tại Hình 1.5, toàn bộ hệ thống được nhìn như một hộp đen (tiến trình 0) trao đổi dữ liệu với hai tác nhân Khách hàng và Nhân viên; sang Hình 1.6, hộp đen này được phân rã thành 3 tiến trình (1.0, 2.0, 3.0) đọc/ghi vào 3 kho dữ liệu D1, D2, D3 mà vẫn bảo toàn đầy đủ các luồng vào/ra với hai tác nhân ngoài.", "Cách đọc sơ đồ minh họa: ", bullet=True)

    add_h3(doc, "1.2.3. Sơ đồ thực thể – liên kết (Entity Relationship Diagram – ERD)", "sec_1_2_3")
    add_para(doc, "Theo học liệu Cơ sở Dữ liệu của ĐH Công nghệ – ĐHQGHN và ĐH Bách Khoa Hà Nội [9, 10], Sơ đồ thực thể – liên kết (ERD) biểu diễn cấu trúc dữ liệu mức quan niệm độc lập với phần mềm quản trị CSDL, làm cầu nối trực tiếp sang bước thiết kế các bảng quan hệ chuẩn 3NF. Các ký hiệu chuẩn Chen được trình bày tại Bảng 1.7.", citations=[9, 10])
    add_table(doc, ["Thành phần", "Ký hiệu sử dụng", "Ý nghĩa và bản số liên kết"], [
        ["Thực thể (Entity)", "Hình chữ nhật ghi danh từ in hoa", "Đối tượng nghiệp vụ cần lưu trữ thông tin (KHÁCH HÀNG, ĐƠN HÀNG...)"],
        ["Thuộc tính (Attribute)", "Hình elip nối với thực thể", "Đặc trưng mô tả thực thể; thuộc tính khóa chính được gạch chân"],
        ["Mối liên kết (Relationship)", "Hình thoi ghi động từ liên kết", "Biểu diễn quan hệ ngữ nghĩa giữa hai hay nhiều thực thể (Đặt, Gồm, Thuộc)"],
        ["Bản số (Cardinality)", "Nhãn 1 – 1, 1 – n, n – n ở hai đầu cạnh", "Quy định số lượng thể hiện tối đa tham gia vào mối liên kết"],
    ], "Bảng 1.7: Bảng ký hiệu chuẩn trong Sơ đồ Thực thể – Liên kết (ERD)", "tbl_ch1_sym_erd", [1.65, 1.95, 2.70], compact=True)
    add_para(doc, "Bước 1: Liệt kê các đối tượng cần lưu trữ từ biểu mẫu và DFD để xác định tập thực thể. Bước 2: Gán các thuộc tính thiết yếu và chọn thuộc tính khóa chính duy nhất cho mỗi thực thể. Bước 3: Xác định các mối liên kết giữa các thực thể và bản số (1–1, 1–n, n–n). Bước 4: Rà soát các liên kết n–n (có thuộc tính riêng như Số lượng) để chuẩn bị tách thành bảng trung gian khi sang pha thiết kế CSDL.", "Các bước xây dựng ERD: ", bullet=True)
    add_figure(doc, "p95_ch1_07_erd.png",
               "Hình 1.7: Ví dụ minh họa Sơ đồ Thực thể – Liên kết (ERD chuẩn Chen)",
               "Minh họa theo Bài giảng Cơ sở Dữ liệu — ĐH Bách Khoa Hà Nội", "fig_ch1_erd", width_inches=5.85, cite_ref=10)
    add_para(doc, "Đọc theo cặp thực thể qua hình thoi: một Khách hàng đặt nhiều Đơn hàng (1–n); một Đơn hàng gồm nhiều Sản phẩm và một Sản phẩm nằm trong nhiều Đơn hàng (n–n kèm thuộc tính Số lượng); nhiều Sản phẩm thuộc về một Danh mục (n–1).", "Cách đọc sơ đồ minh họa: ", bullet=True)

    # ================= 1.3 HƯỚNG ĐỐI TƯỢNG (UML 4 SƠ ĐỒ THEO NHỊP 4 PHẦN!) =================
    add_h2(doc, "1.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_1_3")
    add_para(doc, "Phương pháp phân tích và thiết kế hướng đối tượng (OOAD) sử dụng Ngôn ngữ mô hình hóa thống nhất UML, nhìn nhận hệ thống như tập hợp các đối tượng đóng gói cả dữ liệu (thuộc tính) lẫn hành vi (phương thức) dựa trên bốn trụ cột: Đóng gói (Encapsulation), Kế thừa (Inheritance), Đa hình (Polymorphism) và Trừu tượng hóa (Abstraction) [8, 14].", citations=[8, 14])

    add_h3(doc, "1.3.1. Biểu đồ ca sử dụng (Use Case Diagram)", "sec_1_3_1")
    add_para(doc, "Biểu đồ ca sử dụng mô tả các chức năng mà hệ thống cung cấp dưới góc nhìn của người dùng bên ngoài (Tác nhân), giúp thống nhất phạm vi hệ thống giữa khách hàng và nhóm phát triển [14]. Các ký hiệu chuẩn được liệt kê tại Bảng 1.8.", citations=[14])
    add_table(doc, ["Thành phần", "Ký hiệu UML", "Ý nghĩa sử dụng"], [
        ["Tác nhân (Actor)", "Hình người que (Stick figure)", "Vai trò con người hoặc hệ thống ngoài tương tác trực tiếp với hệ thống"],
        ["Ca sử dụng (Use Case)", "Hình elip ghi động từ + tân ngữ", "Một chức năng hoàn chỉnh mang lại kết quả có giá trị cho tác nhân"],
        ["Đường biên (Boundary)", "Khung hình chữ nhật bao quanh", "Phân tách ranh giới bên trong hệ thống và các tác nhân bên ngoài"],
        ["Quan hệ <<include>>", "Mũi tên nét đứt từ UC chính → UC phụ", "Chức năng phụ bắt buộc phải thực thi mỗi khi chạy UC chính (vd: Đăng nhập)"],
        ["Quan hệ <<extend>>", "Mũi tên nét đứt từ UC mở rộng → UC chính", "Chức năng tùy chọn chỉ kích hoạt khi thỏa điều kiện (vd: Áp mã giảm giá)"],
    ], "Bảng 1.8: Bảng ký hiệu và quan hệ chuẩn trong Biểu đồ Ca sử dụng (Use Case)", "tbl_ch1_sym_uc", [1.55, 1.85, 2.90], compact=True)
    add_para(doc, "Bước 1: Xác định toàn bộ các nhóm Tác nhân tương tác với hệ thống. Bước 2: Liệt kê các Ca sử dụng chính ứng với từng tác nhân và đặt trong khung đường biên hệ thống. Bước 3: Phân rã từng Ca sử dụng lớn sang biểu đồ chi tiết để chỉ rõ quan hệ <<include>> và <<extend>>. Bước 4: Viết bảng Đặc tả Ca sử dụng đầy đủ Tiền điều kiện, Luồng chính, Luồng thay thế và Hậu điều kiện.", "Các bước xây dựng Use Case: ", bullet=True)
    add_figure(doc, "p95_ch1_08_uc.png",
               "Hình 1.8: Ví dụ minh họa Biểu đồ Ca sử dụng (UML Use Case Diagram)",
               "Minh họa theo Giáo trình PTTKHTTT PTIT & Tài liệu UML", "fig_ch1_uc", width_inches=5.75, cite_ref=14)
    add_para(doc, "Trong Hình 1.8, Khách hàng thực hiện tra cứu sản phẩm và đặt mua hàng; khi đặt mua hàng hệ thống bắt buộc kiểm tra Đăng nhập (<<include>>), còn Áp mã giảm giá là hành động tùy chọn mở rộng (<<extend>>).", "Cách đọc sơ đồ minh họa: ", bullet=True)

    add_h3(doc, "1.3.2. Biểu đồ hoạt động (Activity Diagram)", "sec_1_3_2")
    add_para(doc, "Biểu đồ hoạt động mô hình hóa dòng chảy từng bước xử lý của một ca sử dụng hoặc quy trình nghiệp vụ từ lúc bắt đầu đến lúc kết thúc, làm rõ trách nhiệm của từng bên thông qua các làn dọc (Swimlanes) và các điểm rẽ nhánh điều kiện [14] (Bảng 1.9).", citations=[14])
    add_table(doc, ["Thành phần", "Ký hiệu UML", "Ý nghĩa và quy ước màu sắc trong báo cáo"], [
        ["Nút bắt đầu / kết thúc", "Chấm tròn đen đặc / Vòng tròn đồng tâm", "Đánh dấu điểm khởi phát và điểm kết thúc của luồng hoạt động"],
        ["Hoạt động (Action)", "Hình chữ nhật bo góc (xanh lá nhạt)", "Một bước xử lý nghiệp vụ bình thường trong làn trách nhiệm tương ứng"],
        ["Xử lý ngoại lệ / lỗi", "Hình chữ nhật bo góc (hồng phấn nhạt)", "Bước báo lỗi, từ chối hoặc yêu cầu nhập lại khi không thỏa điều kiện"],
        ["Nút rẽ nhánh (Decision)", "Hình thoi (vàng kem) kèm nhãn [Có]/[Không]", "Kiểm tra điều kiện logic để tách thành luồng chính và luồng ngoại lệ"],
        ["Làn phân trách nhiệm", "Các cột dọc (Swimlanes) có tiêu đề xanh", "Phân tách rạch ròi bước do Người dùng thực hiện và bước do Hệ thống xử lý"],
    ], "Bảng 1.9: Bảng ký hiệu chuẩn trong Biểu đồ Hoạt động (Activity Diagram)", "tbl_ch1_sym_act", [1.55, 1.95, 2.80], compact=True)
    add_para(doc, "Bước 1: Xác định các làn trách nhiệm (thường gồm làn Tác nhân và làn Hệ thống). Bước 2: Đặt nút bắt đầu và vẽ tuần tự các bước của luồng chính bằng mũi tên hướng xuống. Bước 3: Chèn hình thoi điều kiện tại các điểm kiểm tra hợp lệ/tồn kho/quyền truy cập và vẽ nhánh [Không] xử lý lỗi rõ ràng. Bước 4: Hội tụ tất cả nhánh về nút kết thúc.", "Các bước xây dựng Activity Diagram: ", bullet=True)
    add_figure(doc, "p95_ch1_09_act.png",
               "Hình 1.9: Ví dụ minh họa Biểu đồ Hoạt động (UML Activity Diagram)",
               "Minh họa theo Tài liệu UML Tiếng Việt", "fig_ch1_act", width_inches=5.45, cite_ref=14)
    add_para(doc, "Theo dõi từ chấm đen ở cột Khách hàng: khách chọn sản phẩm và gửi đơn; sang cột Hệ thống, hệ thống kiểm tra tồn kho tại nút rẽ nhánh — nếu [Không] sẽ báo hết hàng ở ô hồng phấn bên trái, nếu [Có] sẽ lưu đơn, xuất hóa đơn và đi tới nút kết thúc.", "Cách đọc sơ đồ minh họa: ", bullet=True)

    add_h3(doc, "1.3.3. Biểu đồ tuần tự (Sequence Diagram)", "sec_1_3_3")
    add_para(doc, "Biểu đồ tuần tự thể hiện chi tiết trình tự trao đổi thông điệp theo trục thời gian từ trên xuống dưới giữa Tác nhân và ba lớp đối tượng kiến trúc BCE (<<boundary>> Giao diện, <<control>> Điều khiển nghiệp vụ, <<entity>> Thực thể dữ liệu) [14] (Bảng 1.10).", citations=[14])
    add_table(doc, ["Thành phần", "Ký hiệu UML", "Ý nghĩa trong mô hình 3 lớp BCE"], [
        ["Đường đời (Lifeline)", "Hộp đối tượng trên cùng + đường nét đứt dọc", "Thể hiện sự tồn tại theo thời gian của Tác nhân, Frm, Ctl và Entity"],
        ["Thanh kích hoạt", "Hình chữ nhật hẹp nằm dọc trên lifeline", "Khoảng thời gian đối tượng đang trực tiếp xử lý thông điệp"],
        ["Thông điệp gọi đồng bộ", "Mũi tên nét liền kèm tên phương thức()", "Lời gọi xử lý từ trái sang phải (vd: taoDonHang(), kiemTraTon())"],
        ["Thông điệp phản hồi", "Mũi tên nét đứt quay về bên trái", "Dữ liệu hoặc kết quả trả về cho đối tượng gọi trước đó"],
        ["Khung kết hợp (alt / opt)", "Khung chữ nhật chia ngăn điều kiện [guard]", "Mô tả rẽ nhánh nếu – ngược lại (alt) hoặc tùy chọn (opt) ngay trên biểu đồ"],
    ], "Bảng 1.10: Bảng ký hiệu chuẩn trong Biểu đồ Tuần tự (Sequence Diagram)", "tbl_ch1_sym_seq", [1.55, 1.95, 2.80], compact=True)
    add_para(doc, "Bước 1: Đặt Tác nhân ở ngoài cùng bên trái, tiếp theo là lớp Giao diện (:Frm...), lớp Điều khiển (:Ctl...) và các lớp Thực thể dữ liệu. Bước 2: Vẽ các thông điệp gọi tuần tự từ trên xuống khớp với Luồng chính của bảng Đặc tả Ca sử dụng. Bước 3: Bổ sung khung alt cho kịch bản thành công và kịch bản lỗi, sau đó trả kết quả hiển thị về Tác nhân.", "Các bước xây dựng Sequence Diagram: ", bullet=True)
    add_figure(doc, "p95_ch1_10_seq.png",
               "Hình 1.10: Ví dụ minh họa Biểu đồ Tuần tự (UML Sequence Diagram 3 lớp BCE)",
               "Minh họa theo Tài liệu UML Tiếng Việt", "fig_ch1_seq", width_inches=5.85, cite_ref=14)
    add_para(doc, "Đọc từ trên xuống theo trục thời gian: Khách hàng thao tác trên :FrmDatHang, màn hình gọi taoDonHang() tới :CtlDatHang, bộ điều khiển hỏi :SanPham bằng kiemTraTon(); trong khung alt, nếu [còn hàng] thì gọi luuDon() tới :DonHang rồi trả kết quả, ngược lại [hết hàng] thì trả thông báo lỗi về giao diện.", "Cách đọc sơ đồ minh họa: ", bullet=True)

    add_h3(doc, "1.3.4. Biểu đồ lớp (Class Diagram)", "sec_1_3_4")
    add_para(doc, "Biểu đồ lớp là biểu đồ cấu trúc tĩnh trung tâm của UML [8, 14], mô tả các lớp đối tượng (Tên lớp, Thuộc tính kèm phạm vi truy cập và kiểu dữ liệu, Phương thức nghiệp vụ) cùng các mối quan hệ giữa chúng như tổng hợp tại Bảng 1.11.", citations=[8, 14])
    add_table(doc, ["Thành phần / Quan hệ", "Ký hiệu UML", "Ý nghĩa và phạm vi truy cập"], [
        ["Hộp lớp (Class)", "Hình chữ nhật 3 ngăn (Tên | Thuộc tính | Phương thức)", "Phạm vi: (-) private, (+) public, (#) protected; gắn stereotype nếu cần"],
        ["Kết hợp (Association)", "Đoạn thẳng liền nét kèm bội số (1, 0..*, 1..*)", "Hai lớp có liên kết nghiệp vụ với nhau (vd: Khách hàng – Đơn hàng)"],
        ["Hợp thành (Composition)", "Đoạn thẳng có hình thoi đen đặc ở phía chủ thể", "Quan hệ sở hữu chặt: lớp con không tồn tại độc lập nếu lớp cha bị xóa"],
        ["Tập hợp (Aggregation)", "Đoạn thẳng có hình thoi trắng rỗng ở phía chủ thể", "Quan hệ toàn thể – bộ phận lỏng: lớp thành phần vẫn tồn tại độc lập"],
        ["Phụ thuộc (Dependency)", "Mũi tên nét đứt từ lớp dùng → lớp được dùng", "Lớp Điều khiển (<<control>>) sử dụng lớp Thực thể (<<entity>>) khi xử lý"],
    ], "Bảng 1.11: Bảng ký hiệu và mối quan hệ chuẩn trong Biểu đồ Lớp (Class Diagram)", "tbl_ch1_sym_cls", [1.55, 2.05, 2.70], compact=True)
    add_para(doc, "Bước 1: Xác định tập các lớp Thực thể (từ ERD), lớp Điều khiển và lớp Giao diện (từ các biểu đồ tuần tự). Bước 2: Bổ sung đầy đủ thuộc tính cốt lõi và phương thức nghiệp vụ cho từng lớp. Bước 3: Xác định quan hệ (kết hợp, hợp thành, phụ thuộc) cùng bội số chính xác ở hai đầu liên kết.", "Các bước xây dựng Class Diagram: ", bullet=True)
    add_figure(doc, "p95_ch1_11_cls.png",
               "Hình 1.11: Ví dụ minh họa Biểu đồ Lớp (UML Class Diagram)",
               "Minh họa theo Giáo trình PTTKHTTT PTIT & Tài liệu UML", "fig_ch1_cls", width_inches=5.75, cite_ref=14)
    add_para(doc, "Trong Hình 1.11, một KhachHang có thể đặt nhiều DonHang (1 – 0..*); mỗi DonHang sở hữu hợp thành (thoi đen) từ một đến nhiều ChiTietDon (1 – 1..*); và mỗi ChiTietDon tham chiếu tới đúng một SanPham (0..* – 1).", "Cách đọc sơ đồ minh họa: ", bullet=True)

    add_para(doc, "Để tổng kết Chương 1 trước khi áp dụng trọn bộ vào bài toán thực tế tại Chương 2, Bảng 1.12 đối chiếu hai phương pháp Hướng cấu trúc và Hướng đối tượng, còn Bảng 1.13 tóm tắt câu hỏi trọng tâm mà mỗi sơ đồ trả lời trong bản báo cáo này.")
    add_table(doc, ["Tiêu chí so sánh", "Hướng cấu trúc (Structured)", "Hướng đối tượng (OOAD / UML)", "Ứng dụng kết hợp trong báo cáo"], [
        ["Trọng tâm mô hình", "Tách riêng Tiến trình (DFD) và Dữ liệu (ERD)", "Đóng gói Dữ liệu + Hành vi trong Đối tượng", "Dùng song song cả 2 để đạt độ phủ 100%"],
        ["Công cụ sơ đồ chính", "BFD, DFD (Ngữ cảnh/0/1), ERD", "Use Case, Activity, Sequence, Class", "Trình bày trọn bộ tại Mục 2.2 và Mục 2.3"],
        ["Điểm mạnh nổi bật", "Rất rõ luồng dữ liệu và thiết kế CSDL 3NF", "Trực quan hóa tương tác người dùng và lớp", "CSDL 28 bảng từ ERD; luồng BCE từ UML"],
        ["Tính mở rộng", "Khó tái sử dụng khi thêm module phức tạp", "Dễ mở rộng các lớp nghiệp vụ AI và RBAC", "Tích hợp liền mạch Auto-Priority và AI"],
    ], "Bảng 1.12: So sánh phương pháp Phân tích Hướng cấu trúc và Hướng đối tượng", "tbl_cmp_method", [1.3, 1.65, 1.65, 1.7], compact=True)
    add_table(doc, ["Tên sơ đồ / biểu đồ", "Thuộc phương pháp", "Câu hỏi trọng tâm mà sơ đồ trả lời"], [
        ["BFD (Phân cấp chức năng)", "Hướng cấu trúc", "Hệ thống gồm những nhóm chức năng và chức năng con nào?"],
        ["DFD (Ngữ cảnh, Mức 0, Mức 1)", "Hướng cấu trúc", "Dữ liệu đi từ đâu, qua tiến trình nào để xử lý và lưu vào kho nào?"],
        ["ERD (Thực thể – Liên kết)", "Hướng cấu trúc", "Hệ thống cần lưu trữ những đối tượng dữ liệu và mối liên kết nào?"],
        ["Use Case Diagram & Đặc tả", "Hướng đối tượng", "Ai sử dụng hệ thống và họ tương tác để làm những việc gì?"],
        ["Activity Diagram (Swimlanes)", "Hướng đối tượng", "Quy trình xử lý từng bước, điểm rẽ nhánh và xử lý lỗi diễn ra ra sao?"],
        ["Sequence Diagram (3 lớp BCE)", "Hướng đối tượng", "Giao diện, bộ điều khiển và thực thể trao đổi thông điệp theo thứ tự nào?"],
        ["Class Diagram", "Hướng đối tượng", "Các lớp phần mềm có thuộc tính, phương thức và quan hệ cấu trúc ra sao?"],
    ], "Bảng 1.13: Tóm tắt câu hỏi trọng tâm mà mỗi sơ đồ PTTKHTTT trả lời", "tbl_ch1_summary", [1.85, 1.35, 3.10], compact=True)
