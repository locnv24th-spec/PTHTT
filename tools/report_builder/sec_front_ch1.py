"""
Stage 1 Module: Formal University Cover Page (matching BaoCaoPTTK_Mau_V2.pdf),
Acknowledgements (Loi cam on), Lecturer Evaluation Sheet (Nhan xet GV),
Clickable TOC / List of Figures / List of Tables, Abbreviations,
Loi mo dau, and Chapter 1 (Co so ly thuyet: 1.1 -> 1.3.4).
"""
from docx.shared import Inches, Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import parse_xml
from docx.oxml.ns import nsdecls
from docx_helpers import (
    add_page_border_to_section, remove_page_border_from_section, clear_header_footer,
    configure_header_footer, add_word_toc_field, add_h1, add_h2, add_h3, add_para,
    add_table, add_figure, add_internal_link, add_bookmark, add_toc_entry,
    set_chapter, IMG_DIR, BACKUP_IMG_DIR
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
    ("2.1.2. Khảo sát hiện trạng hệ thống & Cơ cấu phòng ban", "sec_2_1_2", 2),
    ("2.1.3. Mô tả các quy trình nghiệp vụ cốt lõi", "sec_2_1_3", 2),
    ("2.1.4. Các biểu mẫu sử dụng trong hệ thống", "sec_2_1_4", 2),
    ("2.1.5. Đánh giá hiện trạng và đề xuất giải pháp", "sec_2_1_5", 2),
    ("2.1.6. Xác định yêu cầu chức năng", "sec_2_1_6", 2),
    ("2.1.7. Xác định yêu cầu phi chức năng", "sec_2_1_7", 2),
    ("2.1.8. Xác định các quy tắc nghiệp vụ (Business Rules, Auto-Priority & RBAC)", "sec_2_1_8", 2),
    ("2.2. Phân tích và thiết kế hệ thống theo hướng cấu trúc", "sec_2_2", 1),
    ("2.2.1. Sơ đồ phân cấp chức năng (BFD)", "sec_2_2_1", 2),
    ("2.2.2. Sơ đồ luồng dữ liệu (DFD)", "sec_2_2_2", 2),
    ("2.2.3. Sơ đồ thực thể – liên kết (ERD Toàn bộ 28 Thực thể)", "sec_2_2_3", 2),
    ("2.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_2_3", 1),
    ("2.3.1. Biểu đồ ca sử dụng (Use Case Diagram)", "sec_2_3_1", 2),
    ("2.3.2. Biểu đồ hoạt động (Activity Diagram) & Cơ chế Auto-Priority", "sec_2_3_2", 2),
    ("2.3.3. Biểu đồ tuần tự (Sequence Diagram)", "sec_2_3_3", 2),
    ("2.3.4. Biểu đồ lớp (Class Diagram)", "sec_2_3_4", 2),
    ("2.4. Thiết kế cơ sở dữ liệu (28 Bảng chuẩn 3NF)", "sec_2_4", 1),
    ("2.4.1. Chuyển đổi mô hình thực thể – liên kết sang mô hình dữ liệu quan hệ", "sec_2_4_1", 2),
    ("2.4.2. Chuẩn hóa cơ sở dữ liệu (1NF → 2NF → 3NF)", "sec_2_4_2", 2),
    ("2.4.3. Sơ đồ cơ sở dữ liệu vật lý & Kiến trúc 3 tầng logic", "sec_2_4_3", 2),
    ("2.4.4. Đặc tả cấu trúc chi tiết toàn bộ 28 bảng dữ liệu (Data Dictionary)", "sec_2_4_4", 2),
    ("2.4.5. Các ràng buộc toàn vẹn dữ liệu, Views & Stored Procedure", "sec_2_4_5", 2),
    ("2.5. Thiết kế giao diện màn hình (11 Nhóm Giao diện mẫu HTML minh họa)", "sec_2_5", 1),
    ("2.5.1. Giao diện đăng nhập, đăng ký khách hàng & xác thực nhân sự", "sec_2_5_1", 2),
    ("2.5.2. Giao diện trang chủ Showroom ô tô điện và xăng (mẫu HTML)", "sec_2_5_2", 2),
    ("2.5.3. Giao diện danh mục 8 dòng xe điện/xăng & sắp xếp ưu tiên", "sec_2_5_3", 2),
    ("2.5.4. Giao diện cấu hình xe theo tỉnh/thành & phiếu báo giá A4", "sec_2_5_4", 2),
    ("2.5.5. Giao diện so sánh 3 xe, phân tích TCO 5 năm & lịch trả góp", "sec_2_5_5", 2),
    ("2.5.6. Giao diện đặt lịch lái thử (QR Pass) & trợ lý AI tư vấn", "sec_2_5_6", 2),
    ("2.5.7. Giao diện Trung tâm Điều hành Executive BI & báo cáo thống kê", "sec_2_5_7", 2),
    ("2.5.8. Giao diện điều phối Auto-Ưu tiên SLA & AI hỗ trợ quản trị", "sec_2_5_8", 2),
    ("2.5.9. Giao diện quản lý kho VIN, CRM, Hợp đồng A4 & Xưởng 5S / Sạc EV", "sec_2_5_9", 2),
    ("2.5.10. Giao diện quản lý tài khoản nhân sự, 6 vai trò & bảng lương hoa hồng", "sec_2_5_10", 2),
    ("2.5.11. Giao diện ma trận phân quyền RBAC 18×6 & giao diện di động mẫu HTML", "sec_2_5_11", 2),
    ("KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "sec_kl", 0),
    ("TÀI LIỆU THAM KHẢO (17 NGUỒN CHÍNH THỐNG)", "sec_refs", 0),
]

FIGURES_LIST = [
    ("Hình 1.1: Mô hình 5 Thành phần Hệ thống Thông tin và Quy trình 7 Giai đoạn SDLC", "fig_ch1_sdlc"),
    ("Hình 1.2: Ví dụ minh họa Sơ đồ Phân cấp Chức năng (BFD) chuẩn 3 mức", "fig_ch1_bfd"),
    ("Hình 1.3: Ví dụ minh họa Sơ đồ Luồng dữ liệu (DFD) chuẩn Gane–Sarson", "fig_ch1_dfd"),
    ("Hình 1.4: Ví dụ minh họa Sơ đồ Thực thể – Liên kết (ERD) và Phân rã Quan hệ N–N", "fig_ch1_erd"),
    ("Hình 1.5: Ví dụ minh họa Biểu đồ Ca sử dụng (OMG UML Use Case Diagram)", "fig_ch1_uc"),
    ("Hình 1.6: Ví dụ minh họa Biểu đồ Hoạt động (UML Activity Diagram — Swimlanes)", "fig_ch1_act"),
    ("Hình 1.7: Ví dụ minh họa Biểu đồ Tuần tự (UML Sequence Diagram)", "fig_ch1_seq"),
    ("Hình 1.8: Ví dụ minh họa Biểu đồ Lớp (OMG UML Class Diagram)", "fig_ch1_cls"),
    ("Hình 2.1: Sơ đồ Quy trình Nghiệp vụ Tổng quát của Showroom Ô tô Điện và Xăng", "fig_biz_proc"),
    ("Hình 2.2: Sơ đồ Phân cấp Chức năng (BFD) và Cơ cấu Phòng ban Showroom", "fig_bfd"),
    ("Hình 2.3: Sơ đồ Luồng dữ liệu Mức Ngữ cảnh (DFD Context Diagram)", "fig_dfd_ctx"),
    ("Hình 2.4: Sơ đồ Luồng dữ liệu Mức 0 (DFD Level 0 — 5 Tiến trình và 5 Kho dữ liệu)", "fig_dfd_l0"),
    ("Hình 2.5: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 1.0 (Danh mục Xe và Kho VIN)", "fig_dfd_l1_p1"),
    ("Hình 2.6: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 2.0 và 3.0 (Bán hàng/VIN và Auto-Priority)", "fig_dfd_l1"),
    ("Hình 2.7: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 4.0 (Xưởng Dịch vụ 5S và Trạm Sạc EV)", "fig_dfd_l1_p4"),
    ("Hình 2.8: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 5.0 (Nhân sự, Lương và RBAC 18×6)", "fig_dfd_l1_p5"),
    ("Hình 2.9: Sơ đồ Thực thể – Liên kết (ERD Mức Quan niệm) Toàn bộ 28 Thực thể Hệ thống", "fig_erd28_concept"),
    ("Hình 2.10: Biểu đồ Ca sử dụng Tổng quát (Use Case Diagram — 8 Tác nhân và 8 Cụm UC)", "fig_uc_gen"),
    ("Hình 2.11: Biểu đồ Ca sử dụng Chi tiết 3 Phân hệ (<<include>> và <<extend>>)", "fig_uc_det"),
    ("Hình 2.12: Biểu đồ Hoạt động 1 — Đặt cọc Khóa số VIN, Auto-Priority và Hợp đồng A4", "fig_act"),
    ("Hình 2.13: Biểu đồ Hoạt động 2 — Đặt lịch Lái thử QR Pass, Auto-Priority và Check-in", "fig_act_td"),
    ("Hình 2.14: Biểu đồ Hoạt động 3 — Tiếp nhận Xưởng 5S, Đo Pin SoH % và Xuất Phụ tùng", "fig_act_5s"),
    ("Hình 2.15: Cơ chế Nghiệp vụ Auto-Ưu tiên (0–100đ), SLA, AI Hỗ trợ Quản trị và RBAC 2 Cấp", "fig_auto_logic"),
    ("Hình 2.16: Biểu đồ Tuần tự 1 — Đặt cọc Khóa số khung VIN", "fig_seq"),
    ("Hình 2.17: Biểu đồ Tuần tự 2 — Đặt lịch Lái thử QR Pass và Phân bổ Auto-Dispatch", "fig_seq_td"),
    ("Hình 2.18: Biểu đồ Tuần tự 3 — Xưởng 5S, Xuất Phụ tùng và Cảnh báo Tồn kho", "fig_seq_5s"),
    ("Hình 2.19: Biểu đồ Lớp Chi tiết (UML Class Diagram) của Hệ thống Quản lý Showroom", "fig_class"),
    ("Hình 2.20: Sơ đồ Lược đồ Cơ sở dữ liệu Quan hệ Vật lý Toàn bộ 28 Bảng (Chuẩn 3NF – Khổ ngang A4)", "fig_erd28"),
    ("Hình 2.21: Mô hình Kiến trúc Thiết kế 3 Tầng Logic của Hệ thống Quản lý Showroom", "fig_arch"),
    ("Hình 2.22: Giao diện mẫu HTML — Đăng nhập, Đăng ký Khách hàng và Xác thực Nhân sự", "fig_ui_login"),
    ("Hình 2.23: Giao diện mẫu HTML — Trang chủ Showroom Ô tô Điện và Xăng", "fig_ui_hero"),
    ("Hình 2.24: Giao diện mẫu HTML — Danh mục 8 Dòng xe Điện/Hybrid/Xăng và Sắp xếp Ưu tiên", "fig_ui_col"),
    ("Hình 2.25: Giao diện mẫu HTML — Cấu hình Xe theo Tỉnh/Thành và Phiếu Báo giá Lăn bánh A4", "fig_ui_cfg"),
    ("Hình 2.26: Giao diện mẫu HTML — Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO) Xe Điện và Xe Xăng", "fig_ui_tco"),
    ("Hình 2.27: Giao diện mẫu HTML — Đặt lịch Lái thử QR Pass và Trợ lý AI Tư vấn", "fig_ui_ai"),
    ("Hình 2.28: Giao diện thiết kế — Trung tâm Điều hành Thống kê (Executive BI)", "fig_ui_bi"),
    ("Hình 2.29: Giao diện thiết kế — Điều phối Auto-Ưu tiên SLA và AI Hỗ trợ Quản trị", "fig_ui_ops"),
    ("Hình 2.30: Giao diện thiết kế — Quản lý Kho Số khung VIN (FIFO, Pin SoH %) và Kiểm soát Ẩn Giá vốn", "fig_ui_vin"),
    ("Hình 2.31: Giao diện thiết kế — Phễu CRM Auto-Priority, Quét QR Check-in và Hợp đồng Mua bán A4", "fig_ui_crm_hd"),
    ("Hình 2.32: Giao diện thiết kế — Xưởng Dịch vụ 5S, Cảnh báo Kho Phụ tùng và Trạm Sạc EV 350kW", "fig_ui_5s"),
    ("Hình 2.33: Giao diện thiết kế — Quản lý Tài khoản Nhân sự, 6 Vai trò và Giám sát SLA", "fig_ui_staff"),
    ("Hình 2.34: Giao diện thiết kế — Ma trận Phân quyền RBAC 2 Cấp (18×6) và Nhật ký Kiểm toán", "fig_ui_rbac"),
    ("Hình 2.35: Giao diện mẫu HTML Di động — Tra cứu Xe, Ví QR Pass và Trạm sạc EV", "fig_ui_mob"),
]

TABLES_LIST = [
    ("Bảng 1.1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_abbr"),
    ("Bảng 1.2: So sánh phương pháp Phân tích Hướng cấu trúc và Hướng đối tượng", "tbl_cmp_method"),
    ("Bảng 2.1: Cơ cấu tổ chức 5 Phòng ban và 6 Chức danh vận hành tại Showroom", "tbl_org"),
    ("Bảng 2.2: Danh mục 6 Biểu mẫu nghiệp vụ chuẩn sử dụng trong hệ thống", "tbl_forms"),
    ("Bảng 2.3: Đối chiếu Hạn chế Hiện trạng và Giải pháp Đề xuất", "tbl_gap_sol"),
    ("Bảng 2.4: Tổng hợp Yêu cầu Chức năng theo 5 Khối nghiệp vụ", "tbl_fr"),
    ("Bảng 2.5: Tổng hợp Yêu cầu Phi chức năng của hệ thống", "tbl_nfr"),
    ("Bảng 2.6: Đặc tả 6 Luật Nghiệp vụ Auto-Ưu tiên và Phân bổ SLA", "tbl_rules"),
    ("Bảng 2.7: Danh mục 4 Chỉ thị Nghiệp vụ AI Hỗ trợ Quản trị", "tbl_ai_ops"),
    ("Bảng 2.8: Ma trận Phân quyền 6 Vai trò Nhân sự và Admin (Tách biệt Quyền Xem và Sửa)", "tbl_rbac6"),
    ("Bảng 2.9: Tổng hợp 28 Thực thể dữ liệu và phân nhóm nghiệp vụ", "tbl_ent28"),
    ("Bảng 2.10: Danh mục các Mối liên kết (Relationships) trọng tâm giữa các thực thể", "tbl_rels"),
    ("Bảng 2.11: Danh mục 8 Tác nhân (Actors) tương tác với hệ thống", "tbl_actors"),
    ("Bảng 2.12: Danh mục 12 Ca sử dụng trọng tâm của Hệ thống Quản lý Showroom", "tbl_uc_list"),
    ("Bảng 2.13: Đặc tả Chi tiết 6 Ca sử dụng Khối Khách hàng và Bán hàng (UC-A1 – UC-A6)", "tbl_uc_spec_1"),
    ("Bảng 2.14: Đặc tả Chi tiết 6 Ca sử dụng Khối Vận hành, AI Quản trị và Phân quyền (UC-B1 – UC-C4)", "tbl_uc_spec_2"),
    ("Bảng 2.15: Đặc tả các Lớp thực thể và Lớp xử lý nghiệp vụ cốt lõi", "tbl_classes"),
    ("Bảng 2.16: Tổng hợp các Mối quan hệ và Bội số giữa các Lớp trong Biểu đồ Lớp", "tbl_class_rels"),
    ("Bảng 2.17: Kết quả Chuyển đổi các Liên kết ERD sang Khóa ngoại (36 FK)", "tbl_er_to_fk"),
] + [
    (f"Bảng 2.{17 + idx}: Đặc tả cấu trúc bảng {tbl_name} — {desc}", f"tbl_dd_{idx:02d}")
    for idx, (tbl_name, desc, _cols) in enumerate(ALL_28_TABLES, start=1)
] + [
    ("Bảng 2.46: Tổng hợp Đặc tả Thành phần Nhập liệu, Ràng buộc và Tác vụ của 11 Nhóm Giao diện", "tbl_ui_spec"),
]


def _allowed_in_step(bm: str, step: int) -> bool:
    if step >= 12:
        return True
    buckets = [
        # Step 1: Front matter + Loi mo dau + Chuong 1
        {"sec_camon", "sec_nhanxet", "sec_lof", "sec_lot", "sec_abbr", "sec_lmd", "ch1",
         "sec_1_1", "sec_1_1_1", "sec_1_1_2", "sec_1_1_3", "sec_1_1_4",
         "sec_1_2", "sec_1_2_1", "sec_1_2_2", "sec_1_2_3",
         "sec_1_3", "sec_1_3_1", "sec_1_3_2", "sec_1_3_3", "sec_1_3_4",
         "fig_ch1_sdlc", "fig_ch1_bfd", "fig_ch1_dfd", "fig_ch1_erd",
         "fig_ch1_uc", "fig_ch1_act", "fig_ch1_seq", "fig_ch1_cls",
         "tbl_abbr", "tbl_cmp_method"},
        # Step 2: 2.1.1 - 2.1.4
        {"ch2", "sec_2_1", "sec_2_1_1", "sec_2_1_2", "sec_2_1_3", "sec_2_1_4", "fig_biz_proc", "tbl_org", "tbl_forms"},
        # Step 3: 2.1.5 - 2.1.8
        {"sec_2_1_5", "sec_2_1_6", "sec_2_1_7", "sec_2_1_8", "tbl_gap_sol", "tbl_fr", "tbl_nfr", "tbl_rules", "tbl_ai_ops", "tbl_rbac6"},
        # Step 4: 2.2.1 - 2.2.2 (BFD + DFD)
        {"sec_2_2", "sec_2_2_1", "sec_2_2_2", "fig_bfd", "fig_dfd_ctx", "fig_dfd_l0", "fig_dfd_l1_p1", "fig_dfd_l1", "fig_dfd_l1_p4", "fig_dfd_l1_p5"},
        # Step 5: 2.2.3 (ERD 28 thuc the muc quan niem)
        {"sec_2_2_3", "fig_erd28_concept", "tbl_ent28", "tbl_rels"},
        # Step 6: 2.3.1 (Use Case)
        {"sec_2_3", "sec_2_3_1", "fig_uc_gen", "fig_uc_det", "tbl_actors", "tbl_uc_list", "tbl_uc_spec_1", "tbl_uc_spec_2"},
        # Step 7: 2.3.2 - 2.3.4 (Activity, Sequence, Class)
        {"sec_2_3_2", "sec_2_3_3", "sec_2_3_4", "fig_act", "fig_act_td", "fig_act_5s", "fig_auto_logic", "fig_seq", "fig_seq_td", "fig_seq_5s", "fig_class", "tbl_classes", "tbl_class_rels"},
        # Step 8: 2.4.1 - 2.4.3 (ER->Relational, 3NF, Physical ERD Landscape + Arch)
        {"sec_2_4", "sec_2_4_1", "sec_2_4_2", "sec_2_4_3", "tbl_er_to_fk", "fig_erd28", "fig_arch"},
        # Step 9: 2.4.4 - 2.4.5 (28 Tables Data Dictionary & Constraints)
        {"sec_2_4_4", "sec_2_4_5"} | {f"tbl_dd_{i:02d}" for i in range(1, 29)},
        # Step 10: 2.5.1 - 2.5.6 (Customer UI)
        {"sec_2_5", "sec_2_5_1", "sec_2_5_2", "sec_2_5_3", "sec_2_5_4", "sec_2_5_5", "sec_2_5_6",
         "fig_ui_login", "fig_ui_hero", "fig_ui_col", "fig_ui_cfg", "fig_ui_tco", "fig_ui_ai"},
        # Step 11: 2.5.7 - 2.5.11
        {"sec_2_5_7", "sec_2_5_8", "sec_2_5_9", "sec_2_5_10", "sec_2_5_11",
         "fig_ui_bi", "fig_ui_ops", "fig_ui_vin", "fig_ui_crm_hd", "fig_ui_5s", "fig_ui_staff", "fig_ui_rbac", "fig_ui_mob", "tbl_ui_spec"},
    ]
    allowed = set()
    for i in range(min(step, len(buckets))):
        allowed |= buckets[i]
    return bm in allowed


def _render_dla_cover_content(doc, is_inner_cover: bool = False):
    """Render official DLA cover page (Page 1 framed, Page 2 inner cover / bìa lót unframed).
    100% ALL-UPPERCASE text with balanced Vietnamese university academic layout."""
    from docx.oxml import OxmlElement

    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(6)
    p1.paragraph_format.space_after = Pt(16)
    p1.paragraph_format.line_spacing = 1.4
    if is_inner_cover:
        p1.paragraph_format.page_break_before = True
    r1 = p1.add_run("BỘ GIÁO DỤC VÀ ĐÀO TẠO\n")
    r1.bold = True; r1.font.name = "Times New Roman"; r1.font.size = Pt(13.5); r1.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    r2 = p1.add_run("TRƯỜNG ĐẠI HỌC KINH TẾ CÔNG NGHIỆP LONG AN\n")
    r2.bold = True; r2.font.name = "Times New Roman"; r2.font.size = Pt(14); r2.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    r3 = p1.add_run("KHOA CÔNG NGHỆ")
    r3.bold = True; r3.font.name = "Times New Roman"; r3.font.size = Pt(14); r3.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    logo_path = IMG_DIR / "dla_logo.png"
    if not logo_path.exists():
        logo_path = BACKUP_IMG_DIR / "dla_logo.png"
    if logo_path.exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(4)
        p_logo.paragraph_format.space_after = Pt(24)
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
    p_title.paragraph_format.space_after = Pt(34)
    p_title.paragraph_format.line_spacing = 1.45
    rc = p_title.add_run("ĐỀ TÀI:\n")
    rc.bold = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(13.5); rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    rd = p_title.add_run(
        "PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG\n"
        "QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG"
    )
    rd.bold = True; rd.font.name = "Times New Roman"; rd.font.size = Pt(15.5); rd.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    info_lines = [
        (Cm(1.4), "GIẢNG VIÊN HƯỚNG DẪN: THS. NGÔ VĂN LINH"),
        (Cm(1.4), "SINH VIÊN THỰC HIỆN:"),
        (Cm(2.6), "NGUYỄN VÕ PHƯỚC LỘC - 2452010004"),
        (Cm(1.4), "LỚP: 24TH"),
    ]
    if is_inner_cover:
        info_lines.append((Cm(1.4), "CHUYÊN NGÀNH: CÔNG NGHỆ THÔNG TIN"))
        info_lines.append((Cm(1.4), "HỆ ĐÀO TẠO: ĐẠI HỌC CHÍNH QUY"))

    for ind, text in info_lines:
        pi = doc.add_paragraph()
        pi.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pi.paragraph_format.left_indent = ind
        pi.paragraph_format.space_before = Pt(4)
        pi.paragraph_format.space_after = Pt(6)
        pi.paragraph_format.line_spacing = 1.35
        ri = pi.add_run(text)
        ri.bold = True; ri.font.name = "Times New Roman"; ri.font.size = Pt(13)
        ri.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p_bot = doc.add_paragraph()
    p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bot.paragraph_format.space_before = Pt(46 if is_inner_cover else 82)
    p_bot.paragraph_format.space_after = Pt(0)
    rbot = p_bot.add_run("TÂY NINH, 2026")
    rbot.bold = True; rbot.font.name = "Times New Roman"; rbot.font.size = Pt(13.5)
    rbot.font.color.rgb = RGBColor(0x00, 0x00, 0x00)


def build_front_matter_and_chapter1(doc, step: int = 12):
    # --- SECTION 1: COVER PAGE (FRAMED) + INNER COVER PAGE / BÌA LÓT (UNFRAMED), CHUẨN A4 (21x29.7cm), NO PAGE NUMBERS ---
    s0 = doc.sections[0]
    s0.page_width = Cm(21.0); s0.page_height = Cm(29.7)
    s0.top_margin = Cm(2.0); s0.bottom_margin = Cm(2.0)
    s0.left_margin = Cm(3.0); s0.right_margin = Cm(2.0)
    s0.different_first_page_header_footer = False
    clear_header_footer(s0)
    add_page_border_to_section(s0)  # w:display="firstPage" -> frame ONLY on Page 1 (Bìa chính)!

    # Trang 1: Bìa chính
    _render_dla_cover_content(doc, is_inner_cover=False)

    # Trang 2: Trang bìa lót (Inner Cover Page — page_break_before on first para avoids blank page!)
    _render_dla_cover_content(doc, is_inner_cover=True)

    # --- SECTION 2: FRONT MATTER (LỜI CẢM ƠN -> LỜI MỞ ĐẦU): CHUẨN A4, ROMAN NUMERALS (i, ii, iii...) ---
    s1 = doc.add_section(WD_SECTION.NEW_PAGE)
    s1.page_width = Cm(21.0); s1.page_height = Cm(29.7)
    s1.top_margin = Cm(2.0); s1.bottom_margin = Cm(2.0)
    s1.left_margin = Cm(3.0); s1.right_margin = Cm(2.0)
    s1.different_first_page_header_footer = False
    remove_page_border_from_section(s1)
    configure_header_footer(s1, num_fmt="lowerRoman", start_at=1)

    # LỜI CẢM ƠN
    add_h1(doc, "LỜI CẢM ƠN", "sec_camon")
    add_para(doc, "Đầu tiên, em xin gửi lời cảm ơn chân thành đến tập thể quý Thầy Cô Trường Đại học Kinh tế Công nghiệp Long An (DLA) và quý Thầy Cô Khoa Công nghệ đã tận tâm giảng dạy, trang bị những kiến thức nền tảng vững chắc về Phân tích Thiết kế Hệ thống Thông tin, Cơ sở dữ liệu quan hệ chuẩn hóa và Kỹ thuật phát triển phần mềm hiện đại.")
    add_para(doc, "Đặc biệt, em xin bày tỏ lòng biết ơn sâu sắc nhất tới Thầy ThS. Ngô Văn Linh – Giảng viên hướng dẫn học phần Phân tích và Thiết kế Hệ thống Thông tin (Lớp 24TH). Thầy đã trực tiếp hướng dẫn chi tiết về phương pháp tiếp cận bài toán, cấu trúc chuẩn mực của một bản đặc tả phân tích thiết kế hướng cấu trúc (BFD, DFD, ERD) kết hợp hướng đối tượng (UML Use Case, Activity, Sequence, Class), cũng như những yêu cầu thực tiễn để bản thiết kế sát với hoạt động doanh nghiệp.")
    add_para(doc, "Trong suốt quá trình thực hiện đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\", em đã nỗ lực vận dụng tối đa kiến thức đã học kết hợp tìm hiểu quy trình quản trị đại lý ô tô hiện đại. Tuy nhiên do thời gian và kinh nghiệm thực tế còn hạn chế, báo cáo khó tránh khỏi những thiếu sót. Em rất mong nhận được những nhận xét, góp ý quý báu từ Thầy để hoàn thiện hơn nữa kiến thức và hành trang nghề nghiệp của mình.")
    add_para(doc, "Em xin chân thành cảm ơn!")

    from docx.oxml import OxmlElement, parse_xml
    from docx.oxml.ns import qn, nsdecls
    from docx.enum.table import WD_TABLE_ALIGNMENT

    def _make_borderless_sig_table(left_w=3.0, right_w=3.2):
        tb = doc.add_table(rows=1, cols=2)
        tb.alignment = WD_TABLE_ALIGNMENT.CENTER
        tb._tbl.tblPr.append(parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            '<w:top w:val="none"/><w:bottom w:val="none"/>'
            '<w:left w:val="none"/><w:right w:val="none"/>'
            '<w:insideH w:val="none"/><w:insideV w:val="none"/>'
            '</w:tblBorders>'
        ))
        trPr = tb.rows[0]._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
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
        return p

    # Khối ký tên Sinh viên thực hiện (bên phải, có khoảng trống ký tay + ghi sẵn họ tên)
    c_sv_l, c_sv_r = _make_borderless_sig_table(2.8, 3.4)
    c_sv_l.paragraphs[0].text = ""
    _add_sig_line(c_sv_r, "Tây Ninh, ngày .... tháng .... năm 2026", italic=True, size=12, space_before=8, space_after=3, first=True)
    _add_sig_line(c_sv_r, "SINH VIÊN THỰC HIỆN", bold=True, size=12.5, space_after=2)
    _add_sig_line(c_sv_r, "(Ký và ghi rõ họ tên)", italic=True, size=11, space_after=56)
    _add_sig_line(c_sv_r, "Nguyễn Võ Phước Lộc", bold=True, size=13, space_after=2)
    _add_sig_line(c_sv_r, "MSSV: 2452010004 – Lớp: 24TH", size=11.5, space_after=0)

    # NHẬN XÉT CỦA GIẢNG VIÊN (14 dòng chấm tab-leader + khung Điểm & Chữ ký GVHD trọn trên 1 trang A4)
    add_h1(doc, "NHẬN XÉT CỦA GIẢNG VIÊN", "sec_nhanxet", page_break_before=True)
    for _ in range(14):
        pd = doc.add_paragraph()
        pd.paragraph_format.space_before = Pt(3)
        pd.paragraph_format.space_after = Pt(7)
        pd.paragraph_format.line_spacing = 1.22
        pPr = pd._p.get_or_add_pPr()
        tabs = OxmlElement("w:tabs")
        tab = OxmlElement("w:tab")
        tab.set(qn("w:val"), "right")
        tab.set(qn("w:leader"), "dot")
        tab.set(qn("w:pos"), str(int(16.0 * 567)))
        tabs.append(tab)
        pPr.append(tabs)
        r_dot = pd.add_run("\t")
        r_dot.font.name = "Times New Roman"; r_dot.font.size = Pt(13)

    # Khối Điểm đánh giá (trái) & Chữ ký Giảng viên hướng dẫn (phải, có chỗ trống ký + ghi sẵn họ tên GVHD)
    c_gv_l, c_gv_r = _make_borderless_sig_table(2.8, 3.4)
    _add_sig_line(c_gv_l, "ĐIỂM ĐÁNH GIÁ", bold=True, size=12.5, space_before=14, space_after=8, first=True)
    _add_sig_line(c_gv_l, "Điểm bằng số: ............ / 10", bold=True, size=12, space_after=8)
    _add_sig_line(c_gv_l, "Điểm bằng chữ: ........................", size=11.5, space_after=0)

    _add_sig_line(c_gv_r, "Tây Ninh, ngày .... tháng .... năm 2026", italic=True, size=12, space_before=14, space_after=3, first=True)
    _add_sig_line(c_gv_r, "GIẢNG VIÊN HƯỚNG DẪN", bold=True, size=12.5, space_after=2)
    _add_sig_line(c_gv_r, "(Ký và ghi rõ họ tên)", italic=True, size=11, space_after=56)
    _add_sig_line(c_gv_r, "ThS. Ngô Văn Linh", bold=True, size=13, space_after=0)

    # MỤC LỤC
    add_h1(doc, "MỤC LỤC", "sec_toc", page_break_before=True)
    add_word_toc_field(doc)
    for title, bm, lvl in TOC_ITEMS:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, title, bm, level=lvl)

    # DANH MỤC HÌNH ẢNH
    add_h1(doc, "DANH MỤC HÌNH ẢNH", "sec_lof", page_break_before=True)
    for cap, bm in FIGURES_LIST:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, cap, bm, level=1, is_list=True)

    # DANH MỤC BẢNG BIỂU (RIÊNG TRANG!)
    add_h1(doc, "DANH MỤC BẢNG BIỂU", "sec_lot", page_break_before=True)
    for cap, bm in TABLES_LIST:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, cap, bm, level=1, is_list=True)

    # DANH MỤC TỪ VIẾT TẮT (RIÊNG TRANG!)
    add_h1(doc, "DANH MỤC TỪ VIẾT TẮT", "sec_abbr", page_break_before=True)
    add_table(doc, ["Viết tắt", "Tiếng Anh đầy đủ", "Giải nghĩa trong báo cáo học phần"], [
        ["HTTT / PTTK", "Information System / System Analysis & Design", "Hệ thống thông tin / Phân tích thiết kế hệ thống thông tin"],
        ["BFD / DFD / ERD", "Business Function / Data Flow / Entity-Relationship Diagram", "Sơ đồ phân cấp chức năng / Luồng dữ liệu / Thực thể – liên kết"],
        ["UML", "Unified Modeling Language", "Ngôn ngữ mô hình hóa thống nhất hướng đối tượng (OMG 2.5.1)"],
        ["EV / PHEV / ICE", "Electric / Plug-in Hybrid / Internal Combustion Engine", "Xe thuần điện / Xe xăng lai điện sạc ngoài / Xe động cơ xăng"],
        ["VIN", "Vehicle Identification Number", "Số khung định danh duy nhất cho từng xe vật lý trong kho"],
        ["DMS / ERP", "Dealer Management System / Enterprise Resource Planning", "Hệ thống quản trị đại lý ô tô và nguồn lực doanh nghiệp"],
        ["TCO", "Total Cost of Ownership", "Tổng chi phí sở hữu xe 5 năm (mua xe, thuế, điện/xăng, bảo dưỡng)"],
        ["SLA", "Service Level Agreement", "Cam kết thời gian phản hồi tối đa theo tầng ưu tiên (P1: 15 phút)"],
        ["RBAC", "Role-Based Access Control", "Kiểm soát truy cập theo vai trò (tách biệt CanView và CanEdit)"],
        ["RAG", "Retrieval-Augmented Generation", "Kỹ thuật trợ lý AI truy xuất dữ liệu trực tiếp từ CSDL trước khi phản hồi"],
        ["SoH / FIFO", "State of Health / First-In First-Out", "Sức khỏe pin cao áp EV (%) / Quy tắc ưu tiên xuất kho nhập trước"],
        ["HTML / UI", "HyperText Markup Language / User Interface", "Giao diện Web & di động mẫu dựng bằng HTML để minh họa thiết kế màn hình"],
        ["3NF", "Third Normal Form", "Dạng chuẩn bậc 3 trong thiết kế cơ sở dữ liệu quan hệ"],
    ], "Bảng 1.1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_abbr", [1.2, 2.2, 2.9])

    # ================= LỜI MỞ ĐẦU (ĐÚNG 5 MỤC THEO ẢNH GIẢNG VIÊN!) =================
    add_h1(doc, "LỜI MỞ ĐẦU", "sec_lmd", page_break_before=True)
    add_para(doc, "Thị trường ô tô Việt Nam đang bước vào giai đoạn chuyển dịch mạnh mẽ nhất lịch sử khi các dòng xe động cơ đốt trong (ICE) song hành cùng xe xăng lai điện (Hybrid) và xe thuần điện (EV). Theo thống kê thị trường ô tô Việt Nam năm 2025 do Báo VnExpress tổng hợp từ số liệu toàn ngành, tổng doanh số ô tô tại Việt Nam đã lập kỷ lục mới với hơn 604.000 xe bán ra (tăng khoảng 22% so với năm 2024), trong đó khối thành viên VAMA đạt 375.736 xe và riêng mảng xe thuần điện VinFast bứt phá lên 175.099 xe; nhóm xe điện hóa (EV và Hybrid) đã chiếm khoảng 30% tổng thị phần toàn ngành [12, 13]. Bên cạnh đó, Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 của Chính phủ tiếp tục gia hạn chính sách miễn 100% lệ phí trước bạ lần đầu cho ô tô điện chạy pin đến hết ngày 28/02/2027 [1], song song với quy định mức thu 10%–12% đối với ô tô xăng tại Nghị định 10/2022/NĐ-CP [2]. Trong bối cảnh đó, các Showroom ô tô hiện đại buộc phải kinh doanh và bảo dưỡng đồng thời cả xe điện lẫn xe xăng trên cùng một hệ thống quản lý thống nhất. Tuy nhiên, nhiều đại lý hiện vẫn vận hành rời rạc bằng bảng tính Excel quản lý kho số khung VIN, chăm sóc khách hàng thủ công và thiếu kiểm soát phân quyền. Chính vì vậy, đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\" được lựa chọn để giải quyết bài toán thực tiễn cấp thiết này.", "1. Lý do chọn đề tài: ", citations=[1, 2, 12, 13])
    add_para(doc, "Đề tài hướng tới ba mục tiêu trọng tâm của học phần Phân tích và Thiết kế Hệ thống Thông tin: (i) Khảo sát, đặc tả đầy đủ các yêu cầu nghiệp vụ cốt lõi của một Showroom ô tô điện và xăng (trưng bày, cấu hình xe, tính chi phí sở hữu 5 năm TCO, đặt cọc khóa số khung VIN, lái thử QR, bảo dưỡng xưởng 5S/trạm sạc, cơ chế Auto-Ưu tiên SLA, AI hỗ trợ tư vấn/quản trị và phân quyền 2 cấp); (ii) Mô hình hóa bài bản theo cả hai phương pháp Hướng cấu trúc (BFD, DFD mức ngữ cảnh/0/1, ERD 28 thực thể) và Hướng đối tượng (UML Use Case, Activity, Sequence, Class); (iii) Thiết kế cơ sở dữ liệu quan hệ 28 bảng đạt chuẩn 3NF kèm thiết kế trực quan 11 nhóm giao diện màn hình (sử dụng bản mẫu giao diện HTML minh họa cho Web khách hàng, giao diện di động khách hàng và cổng quản trị Showroom).", "2. Mục tiêu đề tài: ")
    add_para(doc, "Đối tượng nghiên cứu là toàn bộ quy trình nghiệp vụ kinh doanh, trưng bày, định giá lăn bánh, đặt cọc khóa VIN, lái thử QR, thu cũ đổi mới (Trade-In), bảo dưỡng xưởng dịch vụ 5S, quản lý trạm sạc EV, điều phối ưu tiên tự động SLA, chấm công tính hoa hồng và quản trị phân quyền nhân sự tại Showroom ô tô điện và xăng. Phạm vi nghiên cứu bao phủ mô hình 3 chi nhánh 5S, 5 phòng ban, 6 chức danh nhân sự, 8 dòng xe (EV, Hybrid, Xăng) và 28 thực thể dữ liệu cốt lõi.", "3. Đối tượng và phạm vi nghiên cứu: ")
    add_para(doc, "Đề tài sử dụng kết hợp các phương pháp chuẩn hóa từ hệ thống giáo trình đại học và tài liệu chuyên ngành tại Việt Nam: (a) Khảo sát quy trình bán lẻ – hậu mãi ô tô điện và xăng gắn với hành lang pháp lý Việt Nam (Nghị định 51/2025/NĐ-CP, Nghị định 10/2022/NĐ-CP, Thông tư 60/2023/TT-BTC, Luật Giao dịch điện tử 2023); (b) Phân tích và mô hình hóa theo hướng cấu trúc và hướng đối tượng UML dựa trên giáo trình Phân tích và Thiết kế HTTT của Trường ĐH CNTT – ĐHQG TP.HCM, Học viện Công nghệ Bưu chính Viễn thông PTIT và tài liệu UML tiếng Việt [7, 8, 14]; (c) Thiết kế và chuẩn hóa cơ sở dữ liệu quan hệ bậc 3 dựa trên học liệu Cơ sở Dữ liệu của ĐH Công nghệ – ĐHQGHN, ĐH Bách Khoa Hà Nội và ĐH Kinh tế Quốc dân [9, 10, 11]; (d) Thiết kế bản mẫu giao diện HTML minh họa theo 10 nguyên tắc vàng UI/UX [16].", "4. Phương pháp thực hiện: ", citations=[7, 8, 9, 10, 11, 14, 16])
    add_para(doc, "Báo cáo được tổ chức chặt chẽ theo đúng khung chuẩn học thuật gồm: Lời mở đầu; Chương 1 – Cơ sở lý thuyết (trình bày hệ thống lý thuyết về HTTT, phương pháp hướng cấu trúc và hướng đối tượng); Chương 2 – Nội dung thực hiện (gồm 5 phần lớn: 2.1 Mô tả bài toán và các yêu cầu nghiệp vụ, 2.2 Phân tích thiết kế hướng cấu trúc, 2.3 Phân tích thiết kế hướng đối tượng, 2.4 Thiết kế cơ sở dữ liệu 28 bảng 3NF và 2.5 Thiết kế 11 nhóm giao diện màn hình minh họa HTML); Kết luận – Hướng phát triển và Tài liệu tham khảo có liên kết trích dẫn hai chiều.", "5. Bố cục báo cáo: ")

    # --- SECTION 3: CHƯƠNG 1 TRỞ ĐI — CHUẨN A4, ĐÁNH SỐ TRANG BÌNH THƯỜNG (1, 2, 3...) BẮT ĐẦU TỪ TRANG 1 ---
    s2 = doc.add_section(WD_SECTION.NEW_PAGE)
    s2.page_width = Cm(21.0); s2.page_height = Cm(29.7)
    s2.top_margin = Cm(2.0); s2.bottom_margin = Cm(2.0)
    s2.left_margin = Cm(3.0); s2.right_margin = Cm(2.0)
    s2.different_first_page_header_footer = False
    remove_page_border_from_section(s2)
    configure_header_footer(s2, num_fmt="decimal", start_at=1)

    set_chapter(1)
    # ================= CHƯƠNG 1. CƠ SỞ LÝ THUYẾT (ĐÚNG 100% ĐỀ CƯƠNG ẢNH!) =================
    add_h1(doc, "CHƯƠNG 1. CƠ SỞ LÝ THUYẾT", "ch1")

    add_h2(doc, "1.1. Giới thiệu về phân tích và thiết kế hệ thống thông tin", "sec_1_1")

    add_h3(doc, "1.1.1. Khái niệm hệ thống thông tin", "sec_1_1_1")
    add_para(doc, "Theo Giáo trình Phân tích và Thiết kế Hệ thống Thông tin của Trường Đại học Công nghệ Thông tin (ĐHQG TP.HCM) và Học viện Công nghệ Bưu chính Viễn thông (PTIT) [7, 8], Hệ thống thông tin (Information System – IS) là một tập hợp có tổ chức gồm các thành phần liên kết chặt chẽ nhằm thu thập, xử lý, lưu trữ, phân tích và phân phối thông tin phục vụ cho hoạt động tác nghiệp, điều phối, kiểm soát và ra quyết định trong một tổ chức hoặc doanh nghiệp. Khác với một phần mềm đơn lẻ chỉ giải quyết một tác vụ cục bộ, hệ thống thông tin doanh nghiệp tích hợp dữ liệu xuyên suốt nhiều phòng ban, bảo đảm mọi chủ thể (khách hàng, nhân viên, ban lãnh đạo) đều khai thác chung một nguồn dữ liệu nhất quán.", citations=[7, 8])
    add_para(doc, "Trong lĩnh vực kinh doanh và dịch vụ ô tô hiện đại, hệ thống thông tin không chỉ dừng lại ở việc lưu trữ hồ sơ xe mà còn mở rộng thành nền tảng kết nối trưng bày trực tuyến (Showroom, cấu hình xe, tính giá lăn bánh), quản trị đại lý (DMS – Dealer Management System), quản trị quan hệ khách hàng (CRM), điều hành xưởng dịch vụ 5S và tầng hỗ trợ ra quyết định bằng Trí tuệ nhân tạo.")

    add_h3(doc, "1.1.2. Các thành phần của hệ thống thông tin", "sec_1_1_2")
    add_para(doc, "Theo giáo trình hệ thống thông tin quản lý chuẩn mực tại các trường đại học CNTT Việt Nam [7, 8], một hệ thống thông tin hoàn chỉnh bao gồm năm thành phần cốt lõi phối hợp đồng bộ với nhau (minh họa tại Hình 1.1):", citations=[7, 8])
    add_para(doc, "Bao gồm máy chủ ứng dụng, máy chủ cơ sở dữ liệu, hạ tầng mạng LAN/Internet, các thiết bị đầu cuối (máy tính Showroom, máy tính bảng cố vấn, điện thoại thông minh của khách hàng) và thiết bị ngoại vi như máy quét mã QR Check-in, máy in hợp đồng A4.", "Thành phần 1 — Phần cứng (Hardware): ", bullet=True)
    add_para(doc, "Gồm phần mềm hệ thống (Hệ điều hành, Hệ quản trị CSDL quan hệ) và phần mềm ứng dụng nghiệp vụ quản lý Showroom ô tô điện và xăng (cổng quản trị nội bộ DMS/ERP, giao diện trưng bày – đặt xe trực tuyến, phân hệ Auto-Ưu tiên và AI hỗ trợ).", "Thành phần 2 — Phần mềm (Software): ", bullet=True)
    add_para(doc, "Là tài sản cốt lõi của hệ thống, bao gồm dữ liệu thô được chuẩn hóa trong các bảng quan hệ (thông số xe, số khung VIN, hồ sơ khách hàng, hợp đồng, lịch bảo dưỡng, lịch sử hội thoại AI) và các tri thức tổng hợp thông qua Views, Stored Procedures và chỉ số KPI.", "Thành phần 3 — Dữ liệu (Data): ", bullet=True)
    add_para(doc, "Tập hợp các quy tắc nghiệp vụ, chính sách vận hành, chuẩn mực bảo mật, quy trình phê duyệt và cam kết thời gian phản hồi SLA quy định cách thức con người và phần mềm phối hợp xử lý giao dịch.", "Thành phần 4 — Quy trình & Chính sách (Procedures & Business Rules): ", bullet=True)
    add_para(doc, "Gồm đội ngũ phát triển/vận hành (phân tích viên, lập trình viên, quản trị hệ thống) và người dùng cuối được phân cấp vai trò rõ ràng (khách hàng vãng lai, thành viên VIP, chuyên viên tư vấn, kỹ sư xưởng 5S, tài chính – nhân sự, giám đốc showroom và Super Admin).", "Thành phần 5 — Con người (People): ", bullet=True)

    add_h3(doc, "1.1.3. Vai trò của phân tích và thiết kế hệ thống thông tin", "sec_1_1_3")
    add_para(doc, "Phân tích và thiết kế hệ thống thông tin giữ vai trò cầu nối mang tính quyết định giữa bài toán nghiệp vụ thực tế của doanh nghiệp với giải pháp phần mềm [7, 8]. Việc thực hiện phân tích thiết kế bài bản trước khi lập trình mang lại bốn giá trị then chốt: (1) Hiểu đúng và đủ yêu cầu nghiệp vụ, loại bỏ sự mơ hồ giữa các phòng ban; (2) Giảm thiểu rủi ro sai lệch kiến trúc hoặc dư thừa dữ liệu — vốn là nguyên nhân gây tốn kém gấp nhiều lần nếu phải sửa chữa ở giai đoạn vận hành; (3) Chuẩn hóa giao tiếp bằng các sơ đồ trực quan (BFD, DFD, ERD, UML) giúp cả lãnh đạo doanh nghiệp lẫn kỹ sư dễ dàng kiểm chứng; (4) Đảm bảo khả năng mở rộng, bảo trì và tích hợp lâu dài khi doanh nghiệp tăng quy mô chi nhánh.", citations=[7, 8])

    add_h3(doc, "1.1.4. Quy trình phân tích và thiết kế hệ thống thông tin", "sec_1_1_4")
    add_para(doc, "Theo vòng đời phát triển hệ thống (SDLC) trình bày trong Giáo trình Phân tích và Thiết kế Hệ thống Thông tin của Học viện Công nghệ Bưu chính Viễn thông (PTIT) [8], quy trình phát triển một hệ thống thông tin chuẩn mực diễn ra qua bảy giai đoạn tuần tự có phản hồi lặp (Hình 1.1):", citations=[8])
    add_para(doc, "Xác định bài toán, mục tiêu chiến lược, đối tượng phục vụ và tính khả thi về kỹ thuật – kinh tế – vận hành.", "Giai đoạn 1 — Xác định vấn đề, cơ hội và mục tiêu: ", bullet=True)
    add_para(doc, "Khảo sát thực địa, thu thập biểu mẫu nghiệp vụ (báo giá, hợp đồng, phiếu xưởng, bảng lương), phỏng vấn các phòng ban để nắm bắt luồng xử lý hiện tại.", "Giai đoạn 2 — Xác định yêu cầu thông tin: ", bullet=True)
    add_para(doc, "Mô hình hóa chức năng và dữ liệu bằng các công cụ có cấu trúc (BFD, DFD, ERD) và hướng đối tượng (Use Case, Activity, Sequence, Class) nhằm phát hiện điểm nghẽn và chuẩn hóa quy trình.", "Giai đoạn 3 — Phân tích nhu cầu hệ thống: ", bullet=True)
    add_para(doc, "Chuyển đổi mô hình quan niệm sang thiết kế chi tiết cơ sở dữ liệu vật lý chuẩn 3NF, thiết kế giao diện người dùng (UI/UX), kiến trúc phân tầng và cơ chế kiểm soát phân quyền RBAC.", "Giai đoạn 4 — Thiết kế hệ thống đề xuất: ", bullet=True)
    add_para(doc, "Hiện thực hóa phần mềm theo bản đặc tả thiết kế đã duyệt, thiết kế giao diện mẫu và hoàn thiện tài liệu hướng dẫn sử dụng.", "Giai đoạn 5 — Phát triển và lập tài liệu phần mềm: ", bullet=True)
    add_para(doc, "Kiểm thử chức năng, kiểm thử ràng buộc toàn vẹn dữ liệu và kiểm thử phân quyền bảo mật trước khi bàn giao.", "Giai đoạn 6 — Kiểm thử và bảo trì hệ thống: ", bullet=True)
    add_para(doc, "Đưa hệ thống vào vận hành chính thức, đào tạo nhân sự theo từng vai trò và đánh giá hiệu quả cải tiến nghiệp vụ.", "Giai đoạn 7 — Triển khai và đánh giá hệ thống: ", bullet=True)
    add_figure(doc, "fig_ch1_sdlc.png",
               "Hình 1.1: Mô hình 5 Thành phần Hệ thống Thông tin và Quy trình 7 Giai đoạn SDLC",
               "Tổng hợp theo Giáo trình PTTKHTTT — PTIT & UIT", "fig_ch1_sdlc", width_inches=6.3, cite_ref=8)

    # 1.2 Hướng cấu trúc
    add_h2(doc, "1.2. Phân tích và thiết kế hệ thống theo hướng cấu trúc", "sec_1_2")
    add_para(doc, "Phương pháp phân tích và thiết kế hướng cấu trúc tiếp cận hệ thống theo tư duy phân rã từ trên xuống (Top-Down Decomposition), tách biệt rõ hai góc nhìn bổ trợ nhau là góc nhìn xử lý chức năng (thông qua BFD và DFD) và góc nhìn cấu trúc dữ liệu (thông qua ERD) [7, 8]. Phương pháp này đặc biệt hiệu quả khi phân tích các quy trình nghiệp vụ doanh nghiệp nhiều phòng ban và thiết kế cơ sở dữ liệu quan hệ quy mô lớn.", citations=[7, 8])

    add_h3(doc, "1.2.1. Sơ đồ phân cấp chức năng (Business Function Diagram – BFD)", "sec_1_2_1")
    add_para(doc, "Sơ đồ phân cấp chức năng (BFD) là biểu đồ dạng cây phân cấp biểu diễn toàn bộ các chức năng nghiệp vụ của hệ thống từ mức tổng quát (gốc) xuống các khối chức năng lớn (mức 1) và các chức năng tác nghiệp chi tiết (mức 2, mức 3). BFD trả lời câu hỏi \"Hệ thống cần làm những gì?\" mà chưa đi sâu vào trình tự thời gian hay cách lưu trữ dữ liệu. BFD là cơ sở trực tiếp để xác định phạm vi hệ thống, phân chia các tiến trình trong sơ đồ luồng dữ liệu DFD và tổ chức cấu trúc thanh điều hướng (menu và thanh bên) cho phần mềm (ví dụ minh họa tại Hình 1.2).", citations=[8])
    add_figure(doc, "fig_ch1_ex_bfd.png",
               "Hình 1.2: Ví dụ minh họa Sơ đồ Phân cấp Chức năng (BFD) chuẩn 3 mức",
               "Tổng hợp minh họa theo Giáo trình PTTKHTTT — PTIT", "fig_ch1_bfd", width_inches=6.0, cite_ref=8)

    add_h3(doc, "1.2.2. Sơ đồ luồng dữ liệu (Data Flow Diagram – DFD)", "sec_1_2_2")
    add_para(doc, "Sơ đồ luồng dữ liệu (DFD) mô tả sự di chuyển và biến đổi của dữ liệu qua các tiến trình xử lý trong hệ thống, từ nguồn phát sinh đến nơi lưu trữ và đích nhận thông tin [8]. DFD sử dụng bốn ký hiệu chuẩn mực: (1) Tác nhân ngoài (External Entity) biểu diễn cá nhân, phòng ban hoặc hệ thống ngoài tương tác với hệ thống; (2) Tiến trình (Process) biểu diễn hoạt động biến đổi dữ liệu đầu vào thành đầu ra; (3) Luồng dữ liệu (Data Flow) biểu diễn gói thông tin di chuyển có hướng; (4) Kho dữ liệu (Data Store) biểu diễn nơi lưu trữ dữ liệu lâu dài (minh họa tại Hình 1.3).", citations=[8])
    add_para(doc, "DFD được xây dựng theo nhiều mức phân rã bảo đảm nguyên tắc cân bằng luồng dữ liệu (Balancing): Mức ngữ cảnh (Context Diagram) chỉ gồm một tiến trình duy nhất số 0 biểu diễn toàn hệ thống và các tác nhân ngoài; Mức 0 (DFD Level 0) phân rã tiến trình 0 thành các tiến trình chính (1.0, 2.0, 3.0...) kết nối tới các kho dữ liệu (D1, D2...); Mức 1 (DFD Level 1) tiếp tục phân rã các tiến trình phức tạp thành các tiến trình con (2.1, 2.2, 3.1...) để làm rõ logic nghiệp vụ bên trong.")
    add_figure(doc, "fig_ch1_ex_dfd.png",
               "Hình 1.3: Ví dụ minh họa Sơ đồ Luồng dữ liệu (DFD) chuẩn Gane–Sarson",
               "Tổng hợp minh họa theo Giáo trình PTTKHTTT — PTIT", "fig_ch1_dfd", width_inches=6.0, cite_ref=8)

    add_h3(doc, "1.2.3. Sơ đồ thực thể – liên kết (Entity Relationship Diagram – ERD)", "sec_1_2_3")
    add_para(doc, "Theo học liệu Cơ sở Dữ liệu của Trường Đại học Công nghệ (ĐHQG Hà Nội) và Trường CNTT&TT (ĐH Bách Khoa Hà Nội) [9, 10], mô hình thực thể – liên kết (ER/ERD) là công cụ chuẩn mực để mô hình hóa dữ liệu ở mức quan niệm, độc lập với hệ quản trị cơ sở dữ liệu cụ thể (ví dụ minh họa tại Hình 1.4). Ba khái niệm nền tảng của ERD gồm: (1) Kiểu thực thể (Entity Type) đại diện cho một lớp đối tượng nghiệp vụ cần lưu trữ thông tin (như Khách hàng, Mẫu xe, Số khung VIN, Đơn đặt hàng); (2) Thuộc tính (Attribute) mô tả đặc trưng của thực thể, trong đó thuộc tính khóa (Primary Key – PK) định danh duy nhất mỗi thể hiện; (3) Mối liên kết (Relationship) biểu diễn sự gắn kết ngữ nghĩa giữa các thực thể kèm bản số (Cardinality): Một – Một (1:1), Một – Nhiều (1:N) và Nhiều – Nhiều (N:N).", citations=[9, 10])
    add_figure(doc, "fig_ch1_ex_erd.png",
               "Hình 1.4: Ví dụ minh họa Sơ đồ Thực thể – Liên kết (ERD) và Phân rã Quan hệ N–N",
               "Tổng hợp minh họa theo Bài giảng Cơ sở Dữ liệu — ĐH Bách Khoa Hà Nội", "fig_ch1_erd", width_inches=6.0, cite_ref=10)

    # 1.3 Hướng đối tượng
    add_h2(doc, "1.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_1_3")
    add_para(doc, "Phương pháp phân tích và thiết kế hướng đối tượng (OOAD) sử dụng Ngôn ngữ mô hình hóa thống nhất UML, nhìn nhận hệ thống như tập hợp các đối tượng đóng gói cả dữ liệu (thuộc tính) lẫn hành vi (phương thức) và tương tác thông qua thông điệp [8, 14]. Cách tiếp cận này giúp thu hẹp khoảng cách giữa bản thiết kế nghiệp vụ và kiến trúc phần mềm hướng đối tượng hiện đại.", citations=[8, 14])
    add_para(doc, "Hướng đối tượng dựa trên bốn đặc trưng cốt lõi: (1) Đóng gói (Encapsulation) bảo vệ dữ liệu bên trong đối tượng và chỉ cho phép truy cập thông qua phương thức hợp lệ (ví dụ giá vốn nhập xe CostPrice trong kho VIN chỉ mở cho quản lý, tổng giá lăn bánh chỉ tính qua phương thức chuẩn hóa); (2) Kế thừa (Inheritance) cho phép lớp con tái sử dụng thuộc tính và hành vi từ lớp cha (ví dụ Khách hàng thành viên VIP kế thừa toàn bộ quyền tra cứu của Khách vãng lai); (3) Đa hình (Polymorphism) cho phép cùng một phương thức hoạt động linh hoạt theo ngữ cảnh (ví dụ phương thức tính lệ phí trước bạ tự động áp 0% cho xe điện EV và 10%–12% cho xe xăng/Hybrid); (4) Trừu tượng hóa (Abstraction) chỉ giữ lại những đặc điểm nghiệp vụ thiết yếu của đối tượng trong bài toán Showroom.", citations=[8, 14])

    add_h3(doc, "1.3.1. Biểu đồ ca sử dụng (Use Case Diagram)", "sec_1_3_1")
    add_para(doc, "Biểu đồ ca sử dụng (Use Case Diagram) thuộc nhóm biểu đồ hành vi, mô tả các yêu cầu chức năng của hệ thống dưới góc nhìn người dùng bên ngoài [14]. Thành phần chính gồm: Tác nhân (Actor), Ca sử dụng (Use Case), Đường biên hệ thống (System Boundary) gồm các quan hệ chuẩn UML như Kết hợp (Association), Bắt buộc <<include>> (ví dụ đặt cọc VIN bắt buộc xác thực đăng nhập), Mở rộng <<extend>> (ví dụ áp mã khuyến mãi hoặc in Phiếu báo giá A4) và Kế thừa vai trò (Generalization) như minh họa tại Hình 1.5. Đi kèm biểu đồ là bảng Đặc tả Ca sử dụng làm rõ Tiền điều kiện, Hậu điều kiện, Luồng chính và Luồng ngoại lệ.", citations=[14])
    add_figure(doc, "fig_ch1_ex_usecase.png",
               "Hình 1.5: Ví dụ minh họa Biểu đồ Ca sử dụng (OMG UML Use Case Diagram)",
               "Tổng hợp minh họa theo Giáo trình PTTKHTTT PTIT & Tài liệu UML", "fig_ch1_uc", width_inches=6.0, cite_ref=14)

    add_h3(doc, "1.3.2. Biểu đồ hoạt động (Activity Diagram)", "sec_1_3_2")
    add_para(doc, "Biểu đồ hoạt động (Activity Diagram) mô hình hóa luồng điều khiển và luồng công việc (Workflow) của một quy trình nghiệp vụ từ trạng thái bắt đầu đến trạng thái kết thúc [14]. Khi kết hợp với các làn phân trách nhiệm (Swimlanes), biểu đồ hoạt động chỉ rõ từng bước công việc do tác nhân nào thực hiện (Khách hàng, Hệ thống xử lý Auto-Priority hay Nhân viên Showroom), các nút rẽ nhánh điều kiện (Decision) và vòng lặp phản hồi như minh họa tại Hình 1.6.", citations=[14])
    add_figure(doc, "fig_ch1_ex_activity.png",
               "Hình 1.6: Ví dụ minh họa Biểu đồ Hoạt động (UML Activity Diagram — Swimlanes)",
               "Tổng hợp minh họa theo Tài liệu UML Tiếng Việt", "fig_ch1_act", width_inches=6.0, cite_ref=14)

    add_h3(doc, "1.3.3. Biểu đồ tuần tự (Sequence Diagram)", "sec_1_3_3")
    add_para(doc, "Biểu đồ tuần tự (Sequence Diagram) thể hiện trình tự tương tác theo trục thời gian từ trên xuống dưới giữa các đối tượng và thành phần trong một kịch bản cụ thể [14]. Các đường đời (Lifeline) đặt theo hàng ngang, còn các thông điệp gọi đồng bộ, thông điệp phản hồi và khung rẽ nhánh điều kiện (alt) được sắp xếp theo đúng trình tự thời gian thực thi (minh họa tại Hình 1.7).", citations=[14])
    add_figure(doc, "fig_ch1_ex_sequence.png",
               "Hình 1.7: Ví dụ minh họa Biểu đồ Tuần tự (UML Sequence Diagram)",
               "Tổng hợp minh họa theo Tài liệu UML Tiếng Việt", "fig_ch1_seq", width_inches=6.0, cite_ref=14)

    add_h3(doc, "1.3.4. Biểu đồ lớp (Class Diagram)", "sec_1_3_4")
    add_para(doc, "Biểu đồ lớp (Class Diagram) là biểu đồ cấu trúc tĩnh quan trọng nhất trong UML [8, 14], biểu diễn các lớp gồm tên lớp, thuộc tính kèm phạm vi truy cập (- private, + public), phương thức nghiệp vụ và năm loại mối quan hệ gồm: Kết hợp (Association), Tập hợp (Aggregation), Hợp thành (Composition), Kế thừa và quan hệ Phụ thuộc như minh họa tại Hình 1.8. So sánh tổng hợp giữa phương pháp hướng cấu trúc và hướng đối tượng được trình bày tại Bảng 1.2.", citations=[8, 14])
    add_figure(doc, "fig_ch1_ex_class.png",
               "Hình 1.8: Ví dụ minh họa Biểu đồ Lớp (OMG UML Class Diagram)",
               "Tổng hợp minh họa theo Giáo trình PTTKHTTT PTIT & Tài liệu UML", "fig_ch1_cls", width_inches=6.0, cite_ref=14)

    add_table(doc, ["Tiêu chí so sánh", "Hướng cấu trúc (Structured)", "Hướng đối tượng (OOAD / UML)", "Ứng dụng kết hợp trong báo cáo"], [
        ["Trọng tâm mô hình", "Tách riêng Tiến trình (DFD) & Dữ liệu (ERD)", "Đóng gói Dữ liệu + Hành vi trong Đối tượng", "Dùng song song cả 2 để đạt độ phủ 100%"],
        ["Công cụ sơ đồ chính", "BFD, DFD (Ngữ cảnh/0/1), ERD", "Use Case, Activity, Sequence, Class", "Trình bày đầy đủ tại Mục 2.2 và Mục 2.3"],
        ["Điểm mạnh nổi bật", "Rất rõ luồng dữ liệu & thiết kế CSDL 3NF", "Mô tả trực quan tương tác & cấu trúc lớp", "CSDL 28 bảng từ ERD; luồng xử lý từ UML"],
        ["Tính mở rộng", "Khó tái sử dụng khi thêm module phức tạp", "Dễ kế thừa, tách lớp nghiệp vụ (Auto-Priority, AI)", "Tích hợp rõ AI hỗ trợ & RBAC 2 cấp"],
    ], "Bảng 1.2: So sánh phương pháp Phân tích Hướng cấu trúc và Hướng đối tượng", "tbl_cmp_method", [1.3, 1.65, 1.65, 1.7])
