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
    IMG_DIR, BACKUP_IMG_DIR
)
from sec_ch2_4_db28 import ALL_28_TABLES

# 15 Formal Academic References (strict Vietnamese university bibliography format:
# (id, group, author_year, italic_title, publisher, url, back_bm, back_label))
REFERENCES = [
    (1, "vi", "Chính phủ nước CHXHCN Việt Nam (2025).",
     "Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 sửa đổi, bổ sung một số điều của Nghị định số 10/2022/NĐ-CP quy định về lệ phí trước bạ đối với ô tô điện chạy pin.",
     "Cổng Thông tin Điện tử Chính phủ.",
     "https://vanban.chinhphu.vn/?pageid=27160&docid=212872", "sec_2_1_1", "Mục 2.1.1 & 2.5.4"),
    (2, "en", "International Energy Agency — IEA (2025).",
     "Global EV Outlook 2025: Expanding sales in diverse markets.",
     "OECD / IEA Publishing, Paris.",
     "https://www.iea.org/reports/global-ev-outlook-2025", "sec_lmd", "Lời mở đầu & 2.1.1"),
    (3, "en", "Kendall, K. E., & Kendall, J. E. (2019).",
     "Systems Analysis and Design (10th Edition).",
     "Pearson Education, New York.",
     "https://www.pearson.com/en-us/subject-catalog/p/systems-analysis-and-design/P200000003284", "sec_1_1_4", "Mục 1.1.4 & 1.2.2"),
    (4, "en", "Chen, P. P. (1976).",
     "The Entity-Relationship Model — Toward a Unified View of Data.",
     "ACM Transactions on Database Systems (TODS), 1(1), 9–36.",
     "https://dl.acm.org/doi/10.1145/320434.320440", "sec_1_2_3", "Mục 1.2.3 & 2.2.3"),
    (5, "en", "Object Management Group — OMG (2017).",
     "OMG Unified Modeling Language (OMG UML), Version 2.5.1.",
     "Object Management Group Specification.",
     "https://www.omg.org/spec/UML/2.5.1/", "sec_1_3_1", "Mục 1.3 & 2.3"),
    (6, "en", "Elmasri, R., & Navathe, S. B. (2016).",
     "Fundamentals of Database Systems (7th Edition).",
     "Pearson Education, Boston.",
     "https://www.pearson.com/en-us/subject-catalog/p/fundamentals-of-database-systems/P200000003546", "sec_2_4_2", "Mục 2.4.1 & 2.4.2"),
    (7, "en", "Microsoft Learn (2025).",
     "Database Normalization Description and Relational Integrity Constraints.",
     "Microsoft Technical Documentation.",
     "https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description", "sec_2_4_5", "Mục 2.4.2 & 2.4.5"),
    (8, "en", "Dennis, A., Wixom, B. H., & Tegarden, D. (2020).",
     "Systems Analysis and Design: An Object-Oriented Approach with UML (6th Edition).",
     "John Wiley & Sons, Hoboken.",
     "https://www.wiley.com/en-us/Systems+Analysis+and+Design%3A+An+Object+Oriented+Approach+with+UML%2C+6th+Edition-p-9781119561217", "sec_2_3_3", "Mục 2.3.3 & 2.3.4"),
    (9, "en", "Silberschatz, A., Korth, H. F., & Sudarshan, S. (2020).",
     "Database System Concepts (7th Edition).",
     "McGraw-Hill Education, New York.",
     "https://www.db-book.com/", "sec_2_4_5", "Mục 2.1.7 & 2.4.5"),
    (10, "en", "Sommerville, I. (2016).",
     "Software Engineering (10th Edition).",
     "Pearson Education, Harlow.",
     "https://iansommerville.com/software-engineering-book/", "sec_2_1_6", "Mục 2.1.6 & 2.1.7"),
    (11, "en", "National Institute of Standards and Technology — NIST (2024).",
     "Role-Based Access Control (RBAC) Standard and Reference Model.",
     "U.S. Department of Commerce, Computer Security Resource Center.",
     "https://csrc.nist.gov/projects/role-based-access-control", "sec_2_5_11", "Mục 2.1.8 & 2.5.11"),
    (12, "en", "Nielsen, J. (2024).",
     "10 Usability Heuristics for User Interface Design.",
     "Nielsen Norman Group.",
     "https://www.nngroup.com/articles/ten-usability-heuristics/", "sec_2_5_2", "Mục 2.5 & 2.5.2"),
    (13, "en", "World Wide Web Consortium — W3C (2024).",
     "Web Content Accessibility Guidelines (WCAG) & HTML UI Design Standards.",
     "W3C Recommendation.",
     "https://www.w3.org/WAI/standards-guidelines/wcag/", "sec_2_5_11", "Mục 2.5.11"),
    (14, "en", "Russell, S., & Norvig, P. (2021).",
     "Artificial Intelligence: A Modern Approach (4th Edition).",
     "Pearson Education, Hoboken.",
     "https://aima.cs.berkeley.edu/", "sec_2_5_6", "Mục 2.5.6 & 2.5.8"),
    (15, "en", "International Organization for Standardization — ISO (2023).",
     "ISO/IEC 25010:2023 Systems and Software Quality Requirements and Evaluation (SQuaRE).",
     "ISO/IEC JTC 1/SC 7 Standard, Geneva.",
     "https://iso25000.com/index.php/en/iso-25000-standards/iso-25010", "sec_kl", "Mục 2.1.7 & Kết luận"),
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
    ("2.2.2. Sơ đồ luồng dữ liệu (DFD: Ngữ cảnh, Mức 0, Mức 1)", "sec_2_2_2", 2),
    ("2.2.3. Sơ đồ thực thể – liên kết (ERD Toàn bộ 28 Thực thể)", "sec_2_2_3", 2),
    ("2.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_2_3", 1),
    ("2.3.1. Biểu đồ ca sử dụng (Use Case Tổng quát, Chi tiết & Đặc tả)", "sec_2_3_1", 2),
    ("2.3.2. Biểu đồ hoạt động (Activity Diagram)", "sec_2_3_2", 2),
    ("2.3.3. Biểu đồ tuần tự (Sequence Diagram)", "sec_2_3_3", 2),
    ("2.3.4. Biểu đồ lớp (Class Diagram)", "sec_2_3_4", 2),
    ("2.4. Thiết kế cơ sở dữ liệu (28 Bảng chuẩn 3NF)", "sec_2_4", 1),
    ("2.4.1. Chuyển đổi mô hình thực thể – liên kết sang mô hình quan hệ", "sec_2_4_1", 2),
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
    ("TÀI LIỆU THAM KHẢO (15 NGUỒN CHÍNH THỐNG)", "sec_refs", 0),
]

FIGURES_LIST = [
    ("Hình 1: Mô hình 5 Thành phần Hệ thống Thông tin và Quy trình 7 Giai đoạn SDLC", "fig_ch1_sdlc"),
    ("Hình 2: Tổng quan Ký hiệu Chuẩn Phương pháp Phân tích Hướng cấu trúc (BFD – DFD – ERD)", "fig_ch1_struct"),
    ("Hình 3: Tổng quan 4 Biểu đồ Trọng tâm Phương pháp Hướng đối tượng (OMG UML 2.5.1)", "fig_ch1_uml"),
    ("Hình 4: Sơ đồ Phân cấp Chức năng (BFD) và Cơ cấu Phòng ban Showroom", "fig_bfd"),
    ("Hình 5: Sơ đồ Luồng dữ liệu Mức Ngữ cảnh (DFD Context Diagram)", "fig_dfd_ctx"),
    ("Hình 6: Sơ đồ Luồng dữ liệu Mức 0 (DFD Level 0 — 5 Tiến trình và 5 Kho dữ liệu)", "fig_dfd_l0"),
    ("Hình 7: Sơ đồ Luồng dữ liệu Mức 1 (DFD Level 1 — Phân rã Bán hàng/VIN và Auto-Priority)", "fig_dfd_l1"),
    ("Hình 8: Sơ đồ Thực thể – Liên kết (ERD) Toàn bộ 28 Bảng Cơ sở dữ liệu (Chuẩn 3NF)", "fig_erd28"),
    ("Hình 9: Biểu đồ Ca sử dụng Tổng quát (Use Case Diagram — 8 Tác nhân và 8 Cụm UC)", "fig_uc_gen"),
    ("Hình 10: Biểu đồ Ca sử dụng Chi tiết 3 Phân hệ (<<include>> và <<extend>>)", "fig_uc_det"),
    ("Hình 11: Biểu đồ Hoạt động (Activity Diagram) — Đặt cọc VIN, Auto-Priority và Hợp đồng A4", "fig_act"),
    ("Hình 12: Cơ chế Nghiệp vụ Auto-Ưu tiên (0–100đ), SLA, AI Hỗ trợ Quản trị và RBAC 2 Cấp", "fig_auto_logic"),
    ("Hình 13: Biểu đồ Tuần tự (Sequence Diagram) — Đặt cọc Khóa số khung VIN", "fig_seq"),
    ("Hình 14: Biểu đồ Lớp Chi tiết (UML Class Diagram) của Hệ thống Quản lý Showroom", "fig_class"),
    ("Hình 15: Mô hình Kiến trúc Thiết kế 3 Tầng Logic của Hệ thống Quản lý Showroom", "fig_arch"),
    ("Hình 16: Giao diện mẫu HTML — Trang chủ Showroom Ô tô Điện và Xăng", "fig_ui_hero"),
    ("Hình 17: Giao diện mẫu HTML — Danh mục 8 Dòng xe Điện/Hybrid/Xăng và Sắp xếp Ưu tiên", "fig_ui_col"),
    ("Hình 18: Giao diện mẫu HTML — Cấu hình Xe theo Tỉnh/Thành và Phiếu Báo giá Lăn bánh A4", "fig_ui_cfg"),
    ("Hình 19: Giao diện mẫu HTML — Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO) Xe Điện và Xe Xăng", "fig_ui_tco"),
    ("Hình 20: Giao diện mẫu HTML — Đặt lịch Lái thử QR Pass và Trợ lý AI Tư vấn", "fig_ui_ai"),
    ("Hình 21: Giao diện thiết kế — Trung tâm Điều hành Thống kê (Executive BI)", "fig_ui_bi"),
    ("Hình 22: Giao diện thiết kế — Điều phối Auto-Ưu tiên SLA và AI Hỗ trợ Quản trị", "fig_ui_ops"),
    ("Hình 23: Giao diện thiết kế — Quản lý Tài khoản Nhân sự, 6 Vai trò và Giám sát SLA", "fig_ui_staff"),
    ("Hình 24: Giao diện thiết kế — Ma trận Phân quyền RBAC 2 Cấp (18×6) và Nhật ký Kiểm toán", "fig_ui_rbac"),
    ("Hình 25: Giao diện mẫu HTML Di động — Tra cứu Xe, Ví QR Pass và Trạm sạc EV", "fig_ui_mob"),
]

TABLES_LIST = [
    ("Bảng 1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_abbr"),
    ("Bảng 2: So sánh phương pháp Phân tích Hướng cấu trúc và Hướng đối tượng", "tbl_cmp_method"),
    ("Bảng 3: Cơ cấu tổ chức 5 Phòng ban và 6 Chức danh vận hành tại Showroom", "tbl_org"),
    ("Bảng 4: Danh mục 6 Biểu mẫu nghiệp vụ chuẩn sử dụng trong hệ thống", "tbl_forms"),
    ("Bảng 5: Tổng hợp Yêu cầu Chức năng theo 5 Khối nghiệp vụ", "tbl_fr"),
    ("Bảng 6: Tổng hợp Yêu cầu Phi chức năng của hệ thống", "tbl_nfr"),
    ("Bảng 7: Đặc tả 6 Luật Nghiệp vụ Auto-Ưu tiên và Phân bổ SLA", "tbl_rules"),
    ("Bảng 8: Danh mục 4 Chỉ thị Nghiệp vụ AI Hỗ trợ Quản trị", "tbl_ai_ops"),
    ("Bảng 9: Ma trận Phân quyền 6 Vai trò Nhân sự và Admin (Tách biệt Quyền Xem và Sửa)", "tbl_rbac6"),
    ("Bảng 10: Tổng hợp 28 Thực thể dữ liệu và phân nhóm nghiệp vụ", "tbl_ent28"),
    ("Bảng 11: Danh mục các Mối liên kết (Relationships) trọng tâm giữa các thực thể", "tbl_rels"),
    ("Bảng 12: Danh mục 8 Tác nhân (Actors) tương tác với hệ thống", "tbl_actors"),
    ("Bảng 13: Đặc tả Chi tiết 6 Ca sử dụng (Use Cases) Trọng tâm", "tbl_uc_spec"),
    ("Bảng 14: Đặc tả các Lớp thực thể và Lớp xử lý nghiệp vụ cốt lõi", "tbl_classes"),
] + [
    (f"Bảng {14 + idx}: Đặc tả cấu trúc bảng {tbl_name} — {desc}", f"tbl_dd_{idx:02d}")
    for idx, (tbl_name, desc, _cols) in enumerate(ALL_28_TABLES, start=1)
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
         "fig_ch1_sdlc", "fig_ch1_struct", "fig_ch1_uml",
         "tbl_abbr", "tbl_cmp_method"},
        # Step 2: 2.1.1 - 2.1.4
        {"ch2", "sec_2_1", "sec_2_1_1", "sec_2_1_2", "sec_2_1_3", "sec_2_1_4", "tbl_org", "tbl_forms"},
        # Step 3: 2.1.5 - 2.1.8
        {"sec_2_1_5", "sec_2_1_6", "sec_2_1_7", "sec_2_1_8", "tbl_fr", "tbl_nfr", "tbl_rules", "tbl_ai_ops", "tbl_rbac6"},
        # Step 4: 2.2.1 - 2.2.2 (BFD + DFD)
        {"sec_2_2", "sec_2_2_1", "sec_2_2_2", "fig_bfd", "fig_dfd_ctx", "fig_dfd_l0", "fig_dfd_l1"},
        # Step 5: 2.2.3 (ERD 28 bang)
        {"sec_2_2_3", "fig_erd28", "tbl_ent28", "tbl_rels"},
        # Step 6: 2.3.1 (Use Case)
        {"sec_2_3", "sec_2_3_1", "fig_uc_gen", "fig_uc_det", "tbl_actors", "tbl_uc_spec"},
        # Step 7: 2.3.2 - 2.3.4 (Activity, Sequence, Class)
        {"sec_2_3_2", "sec_2_3_3", "sec_2_3_4", "fig_act", "fig_auto_logic", "fig_seq", "fig_class", "tbl_classes"},
        # Step 8: 2.4.1 - 2.4.3 (ER->Relational, 3NF, Physical)
        {"sec_2_4", "sec_2_4_1", "sec_2_4_2", "sec_2_4_3", "fig_arch"},
        # Step 9: 2.4.4 - 2.4.5 (28 Tables Data Dictionary & Constraints)
        {"sec_2_4_4", "sec_2_4_5"} | {f"tbl_dd_{i:02d}" for i in range(1, 29)},
        # Step 10: 2.5.1 - 2.5.6 (Customer UI)
        {"sec_2_5", "sec_2_5_1", "sec_2_5_2", "sec_2_5_3", "sec_2_5_4", "sec_2_5_5", "sec_2_5_6",
         "fig_ui_hero", "fig_ui_col", "fig_ui_cfg", "fig_ui_tco", "fig_ui_ai"},
        # Step 11: 2.5.7 - 2.5.11 (Admin/ERP UI + Mobile PWA + CodeMap + QA)
        {"sec_2_5_7", "sec_2_5_8", "sec_2_5_9", "sec_2_5_10", "sec_2_5_11",
         "fig_ui_bi", "fig_ui_ops", "fig_ui_staff", "fig_ui_rbac", "fig_ui_mob", "tbl_codemap", "tbl_qa"},
    ]
    allowed = set()
    for i in range(min(step, len(buckets))):
        allowed |= buckets[i]
    return bm in allowed


def _render_dla_cover_content(doc, is_inner_cover: bool = False):
    """Render official DLA cover page (Page 1 framed, Page 2 inner cover / bìa lót unframed)."""
    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(8)
    p1.paragraph_format.space_after = Pt(18)
    p1.paragraph_format.line_spacing = 1.45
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
        p_logo.paragraph_format.space_before = Pt(6)
        p_logo.paragraph_format.space_after = Pt(28)
        p_logo.add_run().add_picture(str(logo_path), width=Inches(1.35))

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(8)
    p2.paragraph_format.space_after = Pt(16)
    p2.paragraph_format.line_spacing = 1.45
    ra = p2.add_run("BÁO CÁO ĐỒ ÁN MÔN HỌC\n")
    ra.bold = True; ra.font.name = "Times New Roman"; ra.font.size = Pt(15.5); ra.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    rb = p2.add_run("Phân Tích Thiết Kế Hệ Thống Thông Tin\n")
    rb.bold = True; rb.font.name = "Times New Roman"; rb.font.size = Pt(14); rb.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(30)
    p_title.paragraph_format.line_spacing = 1.4
    rc = p_title.add_run("ĐỀ TÀI:\n")
    rc.bold = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(13.5); rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    rd = p_title.add_run(
        "PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG\n"
        "QUẢN LÝ SHOWROOM Ô TÔ ĐIỆN VÀ XĂNG"
    )
    rd.bold = True; rd.font.name = "Times New Roman"; rd.font.size = Pt(15); rd.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    info_lines = [
        (Cm(1.4), "Giảng viên hướng dẫn: ThS. Ngô Văn Linh"),
        (Cm(1.4), "Sinh viên thực hiện:"),
        (Cm(2.6), "Nguyễn Võ Phước Lộc - 2452010004"),
        (Cm(1.4), "Lớp: 24TH"),
    ]
    if is_inner_cover:
        info_lines.append((Cm(1.4), "Hệ đào tạo: Đại học chính quy — Chuyên ngành Công nghệ Thông tin"))

    for ind, text in info_lines:
        pi = doc.add_paragraph()
        pi.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pi.paragraph_format.left_indent = ind
        pi.paragraph_format.space_before = Pt(4)
        pi.paragraph_format.space_after = Pt(6)
        pi.paragraph_format.line_spacing = 1.35
        ri = pi.add_run(text)
        ri.bold = True; ri.font.name = "Times New Roman"; ri.font.size = Pt(13); ri.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p_bot = doc.add_paragraph()
    p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bot.paragraph_format.space_before = Pt(58 if is_inner_cover else 68)
    rbot = p_bot.add_run("TÂY NINH, 2026")
    rbot.bold = True; rbot.font.name = "Times New Roman"; rbot.font.size = Pt(13)
    rbot.font.color.rgb = RGBColor(0x00, 0x00, 0x00)


def build_front_matter_and_chapter1(doc, step: int = 12):
    # --- SECTION 1: COVER PAGE (FRAMED) + INNER COVER PAGE / BÌA LÓT (UNFRAMED), NO PAGE NUMBERS ---
    s0 = doc.sections[0]
    s0.top_margin = Cm(2.0); s0.bottom_margin = Cm(2.0)
    s0.left_margin = Cm(3.0); s0.right_margin = Cm(2.0)
    s0.different_first_page_header_footer = False
    clear_header_footer(s0)
    add_page_border_to_section(s0)  # w:display="firstPage" -> frame ONLY on Page 1 (Bìa chính)!

    # Trang 1: Bìa chính
    _render_dla_cover_content(doc, is_inner_cover=False)

    # Trang 2: Trang bìa lót (Inner Cover Page — no border, no page number)
    doc.add_page_break()
    _render_dla_cover_content(doc, is_inner_cover=True)

    # --- SECTION 2: FRONT MATTER (LỜI CẢM ƠN -> LỜI MỞ ĐẦU): ROMAN NUMERALS (i, ii, iii...) ---
    s1 = doc.add_section(WD_SECTION.NEW_PAGE)
    s1.top_margin = Cm(2.0); s1.bottom_margin = Cm(2.0)
    s1.left_margin = Cm(3.0); s1.right_margin = Cm(2.0)
    s1.different_first_page_header_footer = False
    remove_page_border_from_section(s1)
    configure_header_footer(s1, num_fmt="lowerRoman", start_at=1)

    # LỜI CẢM ƠN
    add_h1(doc, "LỜI CẢM ƠN", "sec_camon")
    add_para(doc, "Đầu tiên, em xin gửi lời cảm ơn chân thành đến tập thể quý Thầy Cô Trường Đại học Kinh tế Công nghiệp Long An (DLA) và quý Thầy Cô Khoa Công nghệ đã tận tâm giảng dạy, trang bị những kiến thức nền tảng vững chắc về Phân tích Thiết kế Hệ thống Thông tin, Cơ sở dữ liệu quan hệ chuẩn hóa và Kỹ thuật phát triển phần mềm hiện đại.")
    add_para(doc, "Đặc biệt, em xin bày tỏ lòng biết ơn sâu sắc nhất tới Thầy ThS. Ngô Văn Linh – Giảng viên hướng dẫn môn Phân tích Thiết kế Hệ thống Thông tin (Lớp 24TH). Thầy đã trực tiếp hướng dẫn chi tiết về phương pháp tiếp cận bài toán, cấu trúc chuẩn mực của một bản đặc tả phân tích thiết kế hướng cấu trúc (BFD, DFD, ERD) kết hợp hướng đối tượng (UML Use Case, Activity, Sequence, Class), cũng như những yêu cầu thực tiễn để hệ thống triển khai khớp chặt chẽ với bản thiết kế.")
    add_para(doc, "Trong suốt quá trình thực hiện đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\", em đã nỗ lực vận dụng tối đa kiến thức đã học kết hợp tìm hiểu quy trình quản trị đại lý ô tô hiện đại. Tuy nhiên do thời gian và kinh nghiệm thực tế còn hạn chế, báo cáo khó tránh khỏi những thiếu sót. Em rất mong nhận được những nhận xét, góp ý quý báu từ Thầy để hoàn thiện hơn nữa kiến thức và hành trang nghề nghiệp của mình.")
    ps = doc.add_paragraph("\nXin chân thành cảm ơn Thầy!\nSinh viên thực hiện\nNguyễn Võ Phước Lộc – 2452010004")
    ps.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    for r in ps.runs: r.bold = True; r.font.name = "Times New Roman"; r.font.size = Pt(12.5)

    doc.add_page_break()

    # NHẬN XÉT CỦA GIẢNG VIÊN
    add_h1(doc, "NHẬN XÉT CỦA GIẢNG VIÊN", "sec_nhanxet")
    for _ in range(18):
        pd = doc.add_paragraph(".................................................................................................................................................................")
        pd.paragraph_format.space_after = Pt(7)
    pg = doc.add_paragraph("\nĐiểm đánh giá: ...................... / 10                    Chữ ký Giảng viên hướng dẫn: ....................................")
    pg.runs[0].bold = True; pg.runs[0].font.name = "Times New Roman"; pg.runs[0].font.size = Pt(12.5)

    doc.add_page_break()

    # MỤC LỤC
    add_h1(doc, "MỤC LỤC", "sec_toc")
    add_word_toc_field(doc)
    for title, bm, lvl in TOC_ITEMS:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, title, bm, level=lvl)

    doc.add_page_break()

    # DANH MỤC HÌNH ẢNH
    add_h1(doc, "DANH MỤC HÌNH ẢNH", "sec_lof")
    for cap, bm in FIGURES_LIST:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, cap, bm, level=1)

    doc.add_page_break()

    # DANH MỤC BẢNG BIỂU (RIÊNG TRANG!)
    add_h1(doc, "DANH MỤC BẢNG BIỂU", "sec_lot")
    for cap, bm in TABLES_LIST:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, cap, bm, level=1)

    doc.add_page_break()

    # DANH MỤC TỪ VIẾT TẮT (RIÊNG TRANG!)
    add_h1(doc, "DANH MỤC TỪ VIẾT TẮT", "sec_abbr")
    add_table(doc, ["Viết tắt", "Tiếng Anh đầy đủ", "Giải nghĩa trong đồ án AutoVerse"], [
        ["HTTT / PTTK", "Information System / System Analysis & Design", "Hệ thống thông tin / Phân tích thiết kế hệ thống thông tin"],
        ["BFD / DFD / ERD", "Business Function / Data Flow / Entity-Relationship Diagram", "Sơ đồ phân cấp chức năng / Luồng dữ liệu / Thực thể – liên kết"],
        ["UML", "Unified Modeling Language", "Ngôn ngữ mô hình hóa thống nhất hướng đối tượng (OMG 2.5.1)"],
        ["EV / PHEV / ICE", "Electric / Plug-in Hybrid / Internal Combustion Engine", "Xe thuần điện / Xe xăng lai điện sạc ngoài / Xe động cơ xăng"],
        ["VIN", "Vehicle Identification Number", "Số khung định danh duy nhất cho từng xe vật lý trong kho"],
        ["DMS / ERP", "Dealer Management System / Enterprise Resource Planning", "Hệ thống quản trị đại lý ô tô và nguồn lực doanh nghiệp"],
        ["TCO", "Total Cost of Ownership", "Tổng chi phí sở hữu xe 5 năm (mua xe, thuế, điện/xăng, bảo dưỡng)"],
        ["SLA", "Service Level Agreement", "Cam kết thời gian phản hồi tối đa theo tầng ưu tiên (P1: 15 phút)"],
        ["RBAC", "Role-Based Access Control", "Kiểm soát truy cập theo vai trò (tách biệt CanView và CanEdit)"],
        ["RAG", "Retrieval-Augmented Generation", "Kỹ thuật AI truy xuất dữ liệu sống SQL Server trước khi phản hồi"],
        ["SoH / FIFO", "State of Health / First-In First-Out", "Sức khỏe pin cao áp EV (%) / Quy tắc ưu tiên xuất kho nhập trước"],
        ["HTML / UI", "HyperText Markup Language / User Interface", "Giao diện Web & di động mẫu dựng bằng HTML để minh họa thiết kế màn hình"],
        ["3NF", "Third Normal Form", "Dạng chuẩn bậc 3 trong thiết kế cơ sở dữ liệu quan hệ"],
    ], "Bảng 1.1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_abbr", [1.2, 2.2, 2.9])

    doc.add_page_break()

    # ================= LỜI MỞ ĐẦU (ĐÚNG 5 MỤC THEO ẢNH GIẢNG VIÊN!) =================
    add_h1(doc, "LỜI MỞ ĐẦU", "sec_lmd")
    add_para(doc, "Ngành công nghiệp ô tô thế giới đang bước vào giai đoạn chuyển dịch mạnh mẽ khi động cơ đốt trong (ICE) từng bước song hành cùng xe lai điện (Hybrid PHEV) và xe thuần điện (EV). Theo báo cáo Global EV Outlook 2025 của Cơ quan Năng lượng Quốc tế (IEA), doanh số ô tô điện toàn cầu đã vượt mốc 17 triệu chiếc và chiếm trên 20% tổng lượng xe mới bán ra. Tại Việt Nam, Nghị định số 51/2025/NĐ-CP ban hành ngày 01/03/2025 của Chính phủ tiếp tục gia hạn chính sách miễn 100% lệ phí trước bạ lần đầu cho ô tô điện chạy pin đến hết ngày 28/02/2027. Trong bối cảnh đó, các Showroom ô tô hiện đại phải kinh doanh và bảo dưỡng song song cả xe điện lẫn xe xăng trên cùng một hệ thống quản lý thống nhất. Tuy nhiên, nhiều đại lý hiện vẫn vận hành rời rạc bằng bảng tính Excel quản lý kho số khung VIN, quy trình chăm sóc khách hàng thủ công không có cơ chế ưu tiên tự động và thiếu kiểm soát phân quyền. Chính vì vậy, đề tài \"Phân tích và thiết kế hệ thống quản lý Showroom ô tô điện và xăng\" được lựa chọn để giải quyết bài toán nghiệp vụ thực tiễn này.", "1. Lý do chọn đề tài: ", citations=[1, 2])
    add_para(doc, "Đề tài hướng tới ba mục tiêu trọng tâm của học phần Phân tích và Thiết kế Hệ thống Thông tin: (i) Khảo sát, đặc tả đầy đủ các yêu cầu nghiệp vụ cốt lõi của một Showroom ô tô điện và xăng (trưng bày, cấu hình xe, tính chi phí sở hữu 5 năm TCO, đặt cọc khóa số khung VIN, lái thử QR, bảo dưỡng xưởng 5S/trạm sạc, cơ chế Auto-Ưu tiên SLA, AI hỗ trợ tư vấn/quản trị và phân quyền 2 cấp); (ii) Mô hình hóa bài bản theo cả hai phương pháp Hướng cấu trúc (BFD, DFD mức ngữ cảnh/0/1, ERD 28 thực thể) và Hướng đối tượng (UML Use Case, Activity, Sequence, Class); (iii) Thiết kế cơ sở dữ liệu quan hệ 28 bảng đạt chuẩn 3NF kèm thiết kế trực quan 11 nhóm giao diện màn hình (sử dụng bản mẫu giao diện HTML minh họa cho Web khách hàng, giao diện di động khách hàng và cổng quản trị Showroom).", "2. Mục tiêu đề tài: ")
    add_para(doc, "Đối tượng nghiên cứu là toàn bộ quy trình nghiệp vụ kinh doanh, trưng bày, định giá lăn bánh, đặt cọc khóa VIN, lái thử QR, thu cũ đổi mới (Trade-In), bảo dưỡng xưởng dịch vụ 5S, quản lý trạm sạc EV, điều phối ưu tiên tự động SLA, chấm công tính hoa hồng và quản trị phân quyền nhân sự tại Showroom ô tô điện và xăng. Phạm vi nghiên cứu bao phủ mô hình 3 chi nhánh 5S, 5 phòng ban, 6 chức danh nhân sự, 8 dòng xe (EV, Hybrid, Xăng) và 28 thực thể dữ liệu cốt lõi.", "3. Đối tượng và phạm vi nghiên cứu: ")
    add_para(doc, "Đề tài sử dụng kết hợp các phương pháp: (a) Khảo sát và tổng hợp quy trình bán lẻ – hậu mãi ô tô điện và xăng hiện đại; (b) Phân tích và mô hình hóa chuẩn hóa theo hướng cấu trúc (Kendall & Kendall) và hướng đối tượng UML 2.5.1 (OMG); (c) Thiết kế và chuẩn hóa cơ sở dữ liệu quan hệ bậc 3 (Elmasri & Navathe); (d) Thiết kế bản mẫu giao diện HTML minh họa trực quan (mockup) cho các màn hình Web khách hàng, giao diện di động khách hàng và giao diện quản trị nội bộ theo nguyên tắc UI/UX của Nielsen.", "4. Phương pháp thực hiện: ", citations=[3, 5, 6, 12])
    add_para(doc, "Báo cáo được tổ chức chặt chẽ theo đúng khung chuẩn học thuật gồm: Lời mở đầu; Chương 1 – Cơ sở lý thuyết (trình bày hệ thống lý thuyết về HTTT, phương pháp hướng cấu trúc và hướng đối tượng); Chương 2 – Nội dung thực hiện (gồm 5 phần lớn: 2.1 Mô tả bài toán và các yêu cầu nghiệp vụ, 2.2 Phân tích thiết kế hướng cấu trúc, 2.3 Phân tích thiết kế hướng đối tượng, 2.4 Thiết kế cơ sở dữ liệu 28 bảng 3NF và 2.5 Thiết kế 11 nhóm giao diện màn hình minh họa HTML); Kết luận – Hướng phát triển và Tài liệu tham khảo có liên kết trích dẫn hai chiều.", "5. Bố cục báo cáo: ")

    # --- SECTION 3: CHƯƠNG 1 TRỞ ĐI — ĐÁNH SỐ TRANG BÌNH THƯỜNG (1, 2, 3...) BẮT ĐẦU TỪ TRANG 1 ---
    s2 = doc.add_section(WD_SECTION.NEW_PAGE)
    s2.top_margin = Cm(2.0); s2.bottom_margin = Cm(2.0)
    s2.left_margin = Cm(3.0); s2.right_margin = Cm(2.0)
    s2.different_first_page_header_footer = False
    remove_page_border_from_section(s2)
    configure_header_footer(s2, num_fmt="decimal", start_at=1)

    # ================= CHƯƠNG 1. CƠ SỞ LÝ THUYẾT (ĐÚNG 100% ĐỀ CƯƠNG ẢNH!) =================
    add_h1(doc, "CHƯƠNG 1. CƠ SỞ LÝ THUYẾT", "ch1")

    add_h2(doc, "1.1. Giới thiệu về phân tích và thiết kế hệ thống thông tin", "sec_1_1")

    add_h3(doc, "1.1.1. Khái niệm hệ thống thông tin", "sec_1_1_1")
    add_para(doc, "Hệ thống thông tin (Information System – IS) là một tập hợp có tổ chức gồm các thành phần liên kết chặt chẽ với nhau nhằm thu thập, xử lý, lưu trữ, phân tích và phân phối thông tin phục vụ cho hoạt động tác nghiệp, điều phối, kiểm soát và ra quyết định trong một tổ chức hoặc doanh nghiệp. Khác với một phần mềm đơn lẻ chỉ giải quyết một tác vụ cục bộ, hệ thống thông tin doanh nghiệp tích hợp dữ liệu xuyên suốt nhiều phòng ban, bảo đảm mọi chủ thể (khách hàng, nhân viên, ban lãnh đạo) đều khai thác chung một nguồn dữ liệu nhất quán (Single Source of Truth).", citations=[3])
    add_para(doc, "Trong lĩnh vực kinh doanh và dịch vụ ô tô hiện đại, hệ thống thông tin không chỉ dừng lại ở việc lưu trữ hồ sơ xe mà còn mở rộng thành hệ sinh thái kết nối thương mại điện tử (Showroom trực tuyến, cấu hình xe, tính giá lăn bánh), quản trị đại lý (DMS – Dealer Management System), quản trị quan hệ khách hàng (CRM), điều hành xưởng dịch vụ 5S và tầng phân tích hỗ trợ ra quyết định bằng Trí tuệ nhân tạo (AI Decision Support).")

    add_h3(doc, "1.1.2. Các thành phần của hệ thống thông tin", "sec_1_1_2")
    add_para(doc, "Theo lý thuyết hệ thống thông tin quản lý chuẩn mực, một hệ thống thông tin hoàn chỉnh bao gồm năm thành phần cốt lõi phối hợp đồng bộ với nhau:", citations=[3])
    add_para(doc, "Bao gồm máy chủ ứng dụng, máy chủ cơ sở dữ liệu, hạ tầng mạng LAN/Internet, các thiết bị đầu cuối (máy tính Showroom, máy tính bảng cố vấn, điện thoại thông minh của khách hàng) và thiết bị ngoại vi như máy quét mã QR Check-in, máy in hợp đồng A4.", "Thành phần 1 — Phần cứng (Hardware): ", bullet=True)
    add_para(doc, "Gồm phần mềm hệ thống (Hệ điều hành, Hệ quản trị CSDL quan hệ) và phần mềm ứng dụng nghiệp vụ quản lý Showroom ô tô điện và xăng (cổng quản trị nội bộ DMS/ERP, giao diện trưng bày – đặt xe trực tuyến, phân hệ Auto-Ưu tiên và AI hỗ trợ).", "Thành phần 2 — Phần mềm (Software): ", bullet=True)
    add_para(doc, "Là tài sản cốt lõi của hệ thống, bao gồm dữ liệu thô được chuẩn hóa trong các bảng quan hệ (thông số xe, số khung VIN, hồ sơ khách hàng, hợp đồng, lịch bảo dưỡng, lịch sử hội thoại AI) và các tri thức tổng hợp thông qua Views, Stored Procedures và chỉ số KPI.", "Thành phần 3 — Dữ liệu (Data): ", bullet=True)
    add_para(doc, "Tập hợp các quy tắc nghiệp vụ, chính sách vận hành, chuẩn mực bảo mật, quy trình phê duyệt và cam kết thời gian phản hồi SLA quy định cách thức con người và phần mềm phối hợp xử lý giao dịch.", "Thành phần 4 — Quy trình & Chính sách (Procedures & Business Rules): ", bullet=True)
    add_para(doc, "Gồm đội ngũ phát triển/vận hành (phân tích viên, lập trình viên, quản trị hệ thống) và người dùng cuối được phân cấp vai trò rõ ràng (khách hàng vãng lai, thành viên VIP, chuyên viên tư vấn, kỹ sư xưởng 5S, tài chính – nhân sự, giám đốc showroom và Super Admin).", "Thành phần 5 — Con người (People): ", bullet=True)

    add_h3(doc, "1.1.3. Vai trò của phân tích và thiết kế hệ thống thông tin", "sec_1_1_3")
    add_para(doc, "Phân tích và thiết kế hệ thống thông tin (Systems Analysis and Design – SAD) giữ vai trò cầu nối mang tính quyết định giữa bài toán nghiệp vụ thực tế của doanh nghiệp với giải pháp kỹ thuật phần mềm. Việc thực hiện phân tích thiết kế bài bản trước khi lập trình mang lại bốn giá trị then chốt: (1) Hiểu đúng và đủ yêu cầu nghiệp vụ, loại bỏ sự mơ hồ giữa các phòng ban; (2) Giảm thiểu rủi ro sai lệch kiến trúc hoặc dư thừa dữ liệu — vốn là nguyên nhân gây tốn kém gấp nhiều lần nếu phải sửa chữa ở giai đoạn vận hành; (3) Chuẩn hóa giao tiếp bằng các sơ đồ trực quan (BFD, DFD, ERD, UML) giúp cả lãnh đạo doanh nghiệp lẫn kỹ sư phần mềm dễ dàng kiểm chứng; (4) Đảm bảo khả năng mở rộng, bảo trì và tích hợp lâu dài khi doanh nghiệp tăng quy mô chi nhánh hoặc bổ sung công nghệ AI mới.", citations=[3])

    add_h3(doc, "1.1.4. Quy trình phân tích và thiết kế hệ thống thông tin", "sec_1_1_4")
    add_para(doc, "Theo vòng đời phát triển hệ thống (SDLC – Systems Development Life Cycle) của Kendall & Kendall, quy trình phân tích và thiết kế hệ thống thông tin diễn ra qua bảy giai đoạn tuần tự có phản hồi lặp:", citations=[3])
    add_para(doc, "Xác định bài toán, mục tiêu chiến lược, đối tượng phục vụ và tính khả thi về kỹ thuật – kinh tế – vận hành.", "Giai đoạn 1 — Xác định vấn đề, cơ hội và mục tiêu: ", bullet=True)
    add_para(doc, "Khảo sát thực địa, thu thập biểu mẫu nghiệp vụ (báo giá, hợp đồng, phiếu xưởng, bảng lương), phỏng vấn các phòng ban để nắm bắt luồng xử lý hiện tại.", "Giai đoạn 2 — Xác định yêu cầu thông tin: ", bullet=True)
    add_para(doc, "Mô hình hóa chức năng và dữ liệu bằng các công cụ có cấu trúc (BFD, DFD, ERD) và hướng đối tượng (Use Case, Activity, Sequence, Class) nhằm phát hiện điểm nghẽn và chuẩn hóa quy trình.", "Giai đoạn 3 — Phân tích nhu cầu hệ thống: ", bullet=True)
    add_para(doc, "Chuyển đổi mô hình quan niệm sang thiết kế chi tiết cơ sở dữ liệu vật lý chuẩn 3NF, thiết kế giao diện người dùng (UI/UX), kiến trúc API và cơ chế kiểm soát phân quyền RBAC.", "Giai đoạn 4 — Thiết kế hệ thống đề xuất: ", bullet=True)
    add_para(doc, "Hiện thực hóa phần mềm theo bản đặc tả thiết kế đã duyệt, thiết kế giao diện mẫu và hoàn thiện tài liệu hướng dẫn sử dụng.", "Giai đoạn 5 — Phát triển và lập tài liệu phần mềm: ", bullet=True)
    add_para(doc, "Kiểm thử chức năng, kiểm thử ràng buộc toàn vẹn dữ liệu và kiểm thử phân quyền bảo mật trước khi bàn giao.", "Giai đoạn 6 — Kiểm thử và bảo trì hệ thống: ", bullet=True)
    add_para(doc, "Đưa hệ thống vào vận hành chính thức, đào tạo nhân sự theo từng vai trò và đánh giá hiệu quả cải tiến nghiệp vụ.", "Giai đoạn 7 — Triển khai và đánh giá hệ thống: ", bullet=True)
    add_figure(doc, "fig_ch1_sdlc.png",
               "Hình 1: Mô hình 5 Thành phần Hệ thống Thông tin và Quy trình 7 Giai đoạn SDLC",
               "Tổng hợp theo phương pháp luận Kendall & Kendall", "fig_ch1_sdlc", width_inches=6.3, cite_ref=3)

    # 1.2 Hướng cấu trúc
    add_h2(doc, "1.2. Phân tích và thiết kế hệ thống theo hướng cấu trúc", "sec_1_2")
    add_para(doc, "Phương pháp phân tích và thiết kế hướng cấu trúc (Structured Systems Analysis and Design) tiếp cận hệ thống theo tư duy phân rã từ trên xuống (Top-Down Decomposition), tách biệt rõ hai góc nhìn bổ trợ nhau là góc nhìn xử lý chức năng (thông qua BFD và DFD) và góc nhìn cấu trúc dữ liệu (thông qua ERD). Phương pháp này đặc biệt hiệu quả khi phân tích các quy trình nghiệp vụ doanh nghiệp nhiều phòng ban và thiết kế cơ sở dữ liệu quan hệ quy mô lớn.", citations=[3])

    add_h3(doc, "1.2.1. Sơ đồ phân cấp chức năng (Business Function Diagram – BFD)", "sec_1_2_1")
    add_para(doc, "Sơ đồ phân cấp chức năng (BFD) là biểu đồ dạng cây phân cấp biểu diễn toàn bộ các chức năng nghiệp vụ của hệ thống từ mức tổng quát (gốc) xuống các khối chức năng lớn (mức 1) và các chức năng tác nghiệp chi tiết (mức 2, mức 3). BFD trả lời câu hỏi \"Hệ thống cần làm những gì?\" mà chưa đi sâu vào trình tự thời gian hay cách lưu trữ dữ liệu. BFD là cơ sở trực tiếp để xác định phạm vi hệ thống, phân chia các tiến trình trong sơ đồ luồng dữ liệu DFD và tổ chức cấu trúc thanh điều hướng (menu/sidebar) cho phần mềm.")

    add_h3(doc, "1.2.2. Sơ đồ luồng dữ liệu (Data Flow Diagram – DFD)", "sec_1_2_2")
    add_para(doc, "Sơ đồ luồng dữ liệu (DFD) mô tả sự di chuyển và biến đổi của dữ liệu qua các tiến trình xử lý trong hệ thống, từ nguồn phát sinh đến nơi lưu trữ và đích nhận thông tin. DFD sử dụng bốn ký hiệu chuẩn mực: (1) Tác nhân ngoài (External Entity) biểu diễn cá nhân, phòng ban hoặc hệ thống ngoài tương tác với hệ thống; (2) Tiến trình (Process) biểu diễn hoạt động biến đổi dữ liệu đầu vào thành đầu ra; (3) Luồng dữ liệu (Data Flow) biểu diễn gói thông tin di chuyển có hướng; (4) Kho dữ liệu (Data Store) biểu diễn nơi lưu trữ dữ liệu lâu dài.", citations=[3])
    add_para(doc, "DFD được xây dựng theo nhiều mức phân rã bảo đảm nguyên tắc cân bằng luồng dữ liệu (Balancing): Mức ngữ cảnh (Context Diagram) chỉ gồm một tiến trình duy nhất số 0 biểu diễn toàn hệ thống và các tác nhân ngoài; Mức 0 (DFD Level 0) phân rã tiến trình 0 thành các tiến trình chính (1.0, 2.0, 3.0...) kết nối tới các kho dữ liệu (D1, D2...); Mức 1 (DFD Level 1) tiếp tục phân rã các tiến trình phức tạp thành các tiến trình con (2.1, 2.2, 3.1...) để làm rõ logic nghiệp vụ bên trong.")

    add_h3(doc, "1.2.3. Sơ đồ thực thể – liên kết (Entity Relationship Diagram – ERD)", "sec_1_2_3")
    add_para(doc, "Mô hình thực thể – liên kết (ER/ERD) do Peter Chen đề xuất năm 1976 là công cụ chuẩn mực toàn cầu để mô hình hóa dữ liệu ở mức quan niệm, độc lập với hệ quản trị cơ sở dữ liệu cụ thể. Ba khái niệm nền tảng của ERD gồm: (1) Kiểu thực thể (Entity Type) đại diện cho một lớp đối tượng nghiệp vụ cần lưu trữ thông tin (như Khách hàng, Mẫu xe, Số khung VIN, Đơn đặt hàng); (2) Thuộc tính (Attribute) mô tả đặc trưng của thực thể, trong đó thuộc tính khóa (Primary Key – PK) định danh duy nhất mỗi thể hiện; (3) Mối liên kết (Relationship) biểu diễn sự gắn kết ngữ nghĩa giữa các thực thể kèm bản số (Cardinality) theo ký hiệu chân chim (Crow's Foot): Một – Một (1:1), Một – Nhiều (1:N) và Nhiều – Nhiều (N:N).", citations=[4, 6])
    add_figure(doc, "fig_ch1_structured_notations.png",
               "Hình 2: Tổng quan Ký hiệu Chuẩn Phương pháp Phân tích Hướng cấu trúc (BFD – DFD – ERD)",
               "Tổng hợp theo chuẩn Kendall & Kendall và Peter Chen", "fig_ch1_struct", width_inches=6.3, cite_ref=4)

    # 1.3 Hướng đối tượng
    add_h2(doc, "1.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_1_3")
    add_para(doc, "Phương pháp phân tích và thiết kế hướng đối tượng (OOAD – Object-Oriented Analysis and Design) dựa trên chuẩn Ngôn ngữ mô hình hóa thống nhất UML 2.5.1 của tổ chức OMG, nhìn nhận hệ thống như tập hợp các đối tượng đóng gói cả dữ liệu (thuộc tính) lẫn hành vi (phương thức) và tương tác thông qua thông điệp. OOAD giúp thu hẹp khoảng cách giữa bản thiết kế nghiệp vụ và kiến trúc phần mềm hướng đối tượng hiện đại.", citations=[5])

    add_h3(doc, "1.3.1. Biểu đồ ca sử dụng (Use Case Diagram)", "sec_1_3_1")
    add_para(doc, "Biểu đồ ca sử dụng (Use Case Diagram) mô tả các yêu cầu chức năng của hệ thống dưới góc nhìn người dùng bên ngoài. Thành phần chính gồm: Tác nhân (Actor), Ca sử dụng (Use Case), Đường biên hệ thống (System Boundary) và các quan hệ chuẩn UML gồm Association (kết hợp), <<include>> (bắt buộc gọi dùng chung, ví dụ đặt cọc VIN bắt buộc xác thực đăng nhập), <<extend>> (mở rộng tùy chọn, ví dụ áp mã khuyến mãi hoặc in Phiếu báo giá A4) và Generalization (kế thừa vai trò). Đi kèm biểu đồ là bảng Đặc tả Ca sử dụng (Use Case Specification) làm rõ Tiền điều kiện, Hậu điều kiện, Luồng chính và Luồng ngoại lệ.", citations=[5])

    add_h3(doc, "1.3.2. Biểu đồ hoạt động (Activity Diagram)", "sec_1_3_2")
    add_para(doc, "Biểu đồ hoạt động (Activity Diagram) mô hình hóa luồng điều khiển và luồng công việc (Workflow) của một quy trình nghiệp vụ từ điểm bắt đầu đến điểm kết thúc. Khi kết hợp với các làn phân trách nhiệm (Swimlanes), biểu đồ hoạt động chỉ rõ từng bước công việc do tác nhân nào thực hiện (Khách hàng, Hệ thống xử lý Auto-Priority hay Nhân viên Showroom), các điểm rẽ nhánh điều kiện (Decision Node) như kiểm tra trạng thái số khung VIN còn trống hay đã bị khóa, và các luồng xử lý song song (Fork/Join) khi cập nhật tồn kho và phân công nhân sự.", citations=[5])

    add_h3(doc, "1.3.3. Biểu đồ tuần tự (Sequence Diagram)", "sec_1_3_3")
    add_para(doc, "Biểu đồ tuần tự (Sequence Diagram) thể hiện trình tự tương tác theo trục thời gian giữa các đối tượng/thành phần trong một kịch bản cụ thể. Các trục sống (Lifeline) đặt theo hàng ngang, còn các thông điệp gọi xử lý đồng bộ (Synchronous Call), phản hồi (Return Message) và thông điệp thông báo bất đồng bộ (Asynchronous Notification) được sắp xếp từ trên xuống dưới.", citations=[5])

    add_h3(doc, "1.3.4. Biểu đồ lớp (Class Diagram)", "sec_1_3_4")
    add_para(doc, "Biểu đồ lớp (Class Diagram) là biểu đồ cấu trúc tĩnh quan trọng nhất trong UML, biểu diễn các lớp (Class) cùng phạm vi truy cập thuộc tính (- private, + public), danh sách phương thức nghiệp vụ và các mối quan hệ giữa chúng gồm: Liên kết (Association), Tập hợp (Aggregation), Hợp thành (Composition), Kế thừa (Inheritance) và Phụ thuộc (Dependency). Trong đồ án này, biểu đồ lớp mô hình hóa 28 lớp Thực thể dữ liệu, các lớp dịch vụ nghiệp vụ (Auto-Ưu tiên SLA, AI hỗ trợ, Phân quyền RBAC) và tầng truy xuất cơ sở dữ liệu.", citations=[5])
    add_figure(doc, "fig_ch1_uml_overview.png",
               "Hình 3: Tổng quan 4 Biểu đồ Trọng tâm Phương pháp Hướng đối tượng (OMG UML 2.5.1)",
               "Tổng hợp theo đặc tả chuẩn OMG UML 2.5.1", "fig_ch1_uml", width_inches=6.3, cite_ref=5)

    add_table(doc, ["Tiêu chí so sánh", "Hướng cấu trúc (Structured)", "Hướng đối tượng (OOAD / UML)", "Ứng dụng kết hợp trong đồ án"], [
        ["Trọng tâm mô hình", "Tách riêng Tiến trình (DFD) & Dữ liệu (ERD)", "Đóng gói Dữ liệu + Hành vi trong Đối tượng", "Dùng song song cả 2 để đạt độ phủ 100%"],
        ["Công cụ sơ đồ chính", "BFD, DFD (Ngữ cảnh/0/1), ERD", "Use Case, Activity, Sequence, Class", "Trình bày đầy đủ tại Mục 2.2 và Mục 2.3"],
        ["Điểm mạnh nổi bật", "Rất rõ luồng dữ liệu & thiết kế CSDL 3NF", "Mô tả trực quan tương tác & cấu trúc lớp", "CSDL 28 bảng từ ERD; luồng xử lý từ UML"],
        ["Tính mở rộng", "Khó tái sử dụng khi thêm module phức tạp", "Dễ kế thừa, tách lớp nghiệp vụ (Auto-Priority, AI)", "Tích hợp rõ AI hỗ trợ & RBAC 2 cấp"],
    ], "Bảng 1.2: So sánh phương pháp Phân tích Hướng cấu trúc và Hướng đối tượng", "tbl_cmp_method", [1.3, 1.65, 1.65, 1.7])
