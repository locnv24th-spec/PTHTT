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
    add_page_border_to_section, configure_header_footer, add_word_toc_field,
    add_h1, add_h2, add_h3, add_para, add_table, add_internal_link, add_bookmark,
    add_toc_entry
)

# 15 Verified Academic & Technical References with 2-way link targets!
REFERENCES = [
    (1, "Chính phủ nước CHXHCN Việt Nam (2025). Nghị định số 51/2025/NĐ-CP ngày 01/03/2025 sửa đổi, bổ sung Nghị định 10/2022/NĐ-CP gia hạn mức thu lệ phí trước bạ lần đầu 0% đối với ô tô điện chạy pin đến hết 28/02/2027.", "https://vanban.chinhphu.vn/?pageid=27160&docid=212872", "sec_2_1_1", "Mục 2.1.1 & 2.5.4"),
    (2, "International Energy Agency — IEA (2025). Global EV Outlook 2025: Expanding sales in diverse markets (Doanh số xe điện toàn cầu vượt 17 triệu xe, chiếm >20% thị phần ô tô mới).", "https://www.iea.org/reports/global-ev-outlook-2025", "sec_lmd", "Lời mở đầu & 2.1.1"),
    (3, "Kendall, K. E., & Kendall, J. E. (2019). Systems Analysis and Design (10th Edition). Pearson Education — Quy trình SDLC, phương pháp phân tích hướng cấu trúc BFD, DFD và từ điển dữ liệu.", "https://www.pearson.com/en-us/subject-catalog/p/systems-analysis-and-design/P200000003284", "sec_1_1_4", "Mục 1.1.4 & 1.2.2"),
    (4, "Chen, P. P. (1976). The Entity-Relationship Model — Toward a Unified View of Data. ACM Transactions on Database Systems, 1(1), 9–36.", "https://dl.acm.org/doi/10.1145/320434.320440", "sec_1_2_3", "Mục 1.2.3 & 2.2.3"),
    (5, "Object Management Group — OMG (2017). Unified Modeling Language (UML) Specification Version 2.5.1 (Use Case, Activity, Sequence, Class Diagrams).", "https://www.omg.org/spec/UML/2.5.1/", "sec_1_3_1", "Mục 1.3 & 2.3"),
    (6, "Elmasri, R., & Navathe, S. B. (2016). Fundamentals of Database Systems (7th Edition). Pearson — Quy tắc chuyển đổi ER sang mô hình quan hệ và chuẩn hóa 1NF, 2NF, 3NF.", "https://www.pearson.com/en-us/subject-catalog/p/fundamentals-of-database-systems/P200000003546", "sec_2_4_2", "Mục 2.4.1 & 2.4.2"),
    (7, "Microsoft Learn (2025). SQL Server Database Normalization Description & Relational Integrity Constraints (PK, FK, CHECK, UNIQUE).", "https://learn.microsoft.com/en-us/office/troubleshoot/access/database-normalization-description", "sec_2_4_5", "Mục 2.4.5"),
    (8, "Microsoft Learn (2025). Overview of ASP.NET Core SignalR — Kiến trúc truyền thông thời gian thực WebSocket giữa Server và đa nền tảng Client.", "https://learn.microsoft.com/en-us/aspnet/core/signalr/introduction", "sec_2_3_3", "Mục 2.3.3 & 2.5.11"),
    (9, "Microsoft Learn (2025). Entity Framework Core — Handling Concurrency Conflicts (RowVersion / Timestamp) chống xung đột ghi đồng thời.", "https://learn.microsoft.com/en-us/ef/core/saving/concurrency", "sec_2_4_5", "Mục 2.1.8 & 2.4.5"),
    (10, "IETF — Jones, M., Bradley, J., & Sakimura, N. (2015). RFC 7519: JSON Web Token (JWT) Standard for Stateless API Authentication.", "https://datatracker.ietf.org/doc/html/rfc7519", "sec_2_5_1", "Mục 2.1.7 & 2.5.1"),
    (11, "NIST (2024). Role-Based Access Control (RBAC) Standard — Mô hình kiểm soát truy cập theo vai trò tách biệt quyền Xem (View) và Sửa (Edit).", "https://csrc.nist.gov/projects/role-based-access-control", "sec_2_5_11", "Mục 2.1.8 & 2.5.11"),
    (12, "React Team / Meta (2025). React Official Documentation — Component-Based UI Architecture, State & Concurrent Rendering.", "https://react.dev/", "sec_2_5_2", "Mục 2.5.2"),
    (13, "Google web.dev (2025). Progressive Web Apps (PWA) Architecture — Web App Manifest, Service Worker & Mobile Installation.", "https://web.dev/explore/progressive-web-apps", "sec_2_5_11", "Mục 2.5.11"),
    (14, "Google AI for Developers (2025). Gemini API Documentation — Generating Content with Live Retrieval-Augmented Context (RAG).", "https://ai.google.dev/gemini-api/docs", "sec_2_5_6", "Mục 2.5.6 & 2.5.8"),
    (15, "Cloudflare Developers (2025). Cloudflare Tunnel (cloudflared) — Secure Outbound-Only Public HTTPS Publishing.", "https://developers.cloudflare.com/cloudflare-one/connections/connect-networks/", "sec_kl", "Kết luận & Triển khai"),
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
    ("2.1.1. Giới thiệu doanh nghiệp và hệ sinh thái AutoVerse Vietnam", "sec_2_1_1", 2),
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
    ("2.4.3. Sơ đồ cơ sở dữ liệu vật lý & Kiến trúc triển khai", "sec_2_4_3", 2),
    ("2.4.4. Đặc tả cấu trúc chi tiết toàn bộ 28 bảng dữ liệu (Data Dictionary)", "sec_2_4_4", 2),
    ("2.4.5. Các ràng buộc toàn vẹn dữ liệu, Views & Stored Procedure", "sec_2_4_5", 2),
    ("2.5. Thiết kế giao diện màn hình (11 Nhóm Giao diện v3.0)", "sec_2_5", 1),
    ("2.5.1. Giao diện đăng nhập, đăng ký AutoVerse ID & Xác thực Nhân sự", "sec_2_5_1", 2),
    ("2.5.2. Giao diện trang chủ Showroom Hạng Sang (AutoVerse Atelier)", "sec_2_5_2", 2),
    ("2.5.3. Giao diện quản lý danh mục 8 dòng xe & Sắp xếp Auto-Priority", "sec_2_5_3", 2),
    ("2.5.4. Giao diện cấu hình Bespoke theo Tỉnh/Thành & Phiếu Báo giá A4", "sec_2_5_4", 2),
    ("2.5.5. Giao diện so sánh 3 xe, phân tích TCO 5 năm & lịch trả góp", "sec_2_5_5", 2),
    ("2.5.6. Giao diện đặt lịch lái thử riêng tư (QR Pass) & Trợ lý AI Concierge", "sec_2_5_6", 2),
    ("2.5.7. Giao diện Trung tâm Điều hành Executive BI & Báo cáo thống kê", "sec_2_5_7", 2),
    ("2.5.8. Giao diện Điều phối Auto-Ưu tiên SLA & AI Quản trị 1 Chạm", "sec_2_5_8", 2),
    ("2.5.9. Giao diện quản lý kho VIN, CRM, Hợp đồng A4 & Xưởng 5S / Sạc 350kW", "sec_2_5_9", 2),
    ("2.5.10. Giao diện quản lý tài khoản nhân sự, 6 vai trò & bảng lương hoa hồng", "sec_2_5_10", 2),
    ("2.5.11. Giao diện ma trận phân quyền RBAC 18×6, Audit Logs & Mobile App PWA", "sec_2_5_11", 2),
    ("KẾT LUẬN VÀ HƯỚNG PHÁT TRIỂN", "sec_kl", 0),
    ("TÀI LIỆU THAM KHẢO (15 NGUỒN CHÍNH THỐNG)", "sec_refs", 0),
]

FIGURES_LIST = [
    ("Hình 2.1: Sơ đồ Phân cấp Chức năng (BFD) & Cơ cấu Phòng ban AutoVerse Enterprise", "fig_bfd"),
    ("Hình 2.2: Sơ đồ Luồng dữ liệu Mức Ngữ cảnh (DFD Context Diagram)", "fig_dfd_ctx"),
    ("Hình 2.3: Sơ đồ Luồng dữ liệu Mức 0 (DFD Level 0 — 5 Tiến trình & 5 Kho dữ liệu)", "fig_dfd_l0"),
    ("Hình 2.4: Sơ đồ Luồng dữ liệu Mức 1 (DFD Level 1 — Phân rã Bán hàng/VIN & Auto-Priority)", "fig_dfd_l1"),
    ("Hình 2.5: Sơ đồ Cấu trúc Thực thể – Liên kết (ERD) Toàn bộ 28 Bảng AutoVerseDB (3NF)", "fig_erd28"),
    ("Hình 2.6: Biểu đồ Ca sử dụng Tổng quát (Use Case Diagram)", "fig_uc_gen"),
    ("Hình 2.7: Biểu đồ Ca sử dụng Chi tiết 3 Phân hệ (<<include>> & <<extend>>)", "fig_uc_det"),
    ("Hình 2.8: Biểu đồ Hoạt động (Activity Diagram) — Đặt cọc VIN, Auto-Priority & Hợp đồng A4", "fig_act"),
    ("Hình 2.9: Cơ chế Logic Auto-Ưu tiên (0–100đ), SLA, AI Quản trị & RBAC 2 Cấp", "fig_auto_logic"),
    ("Hình 2.10: Biểu đồ Tuần tự (Sequence Diagram) — Đặt cọc Khóa VIN & Đồng bộ Realtime", "fig_seq"),
    ("Hình 2.11: Biểu đồ Lớp Chi tiết (UML Class Diagram) — Kiến trúc AutoVerse.Api (.NET 8)", "fig_class"),
    ("Hình 2.12: Kiến trúc 3 Tầng Web Atelier – Mobile PWA – Online Server & Bản đồ File Code", "fig_arch"),
    ("Hình 2.13: Giao diện Trang chủ Showroom Hạng Sang AutoVerse Bespoke Atelier (v3.0)", "fig_ui_hero"),
    ("Hình 2.14: Giao diện Bộ sưu tập 8 Dòng xe Điện/Hybrid/Xăng & Sắp xếp Auto-Priority", "fig_ui_col"),
    ("Hình 2.15: Giao diện Cấu hình Bespoke theo Tỉnh/Thành & Phiếu Báo Giá Lăn Bánh A4", "fig_ui_cfg"),
    ("Hình 2.16: Giao diện Phân tích Tổng Chi phí Sở hữu 5 Năm (TCO) Xe Điện vs Xe Xăng", "fig_ui_tco"),
    ("Hình 2.17: Giao diện Đặt lịch Lái thử Riêng tư (Auto-Priority SLA) & Trợ lý AI Concierge", "fig_ui_ai"),
    ("Hình 2.18: Giao diện Trung tâm Điều hành Doanh nghiệp — Executive BI Command", "fig_ui_bi"),
    ("Hình 2.19: Giao diện Điều phối Auto-Ưu tiên SLA, Chỉ thị AI Quản trị 1 Chạm & Copilot", "fig_ui_ops"),
    ("Hình 2.20: Giao diện Quản lý Tài khoản Nhân sự, 6 Vai trò & Giám sát Tải SLA", "fig_ui_staff"),
    ("Hình 2.21: Giao diện Ma trận Phân quyền Động RBAC 2 Cấp (18×6: Xem/Sửa) & Kiểm toán", "fig_ui_rbac"),
    ("Hình 2.22: Giao diện Ứng dụng Di động AutoVerse Mobile PWA đồng bộ Realtime (SYNC)", "fig_ui_mob"),
]

TABLES_LIST = [
    ("Bảng 1.1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_abbr"),
    ("Bảng 1.2: So sánh phương pháp Phân tích Hướng cấu trúc và Hướng đối tượng", "tbl_cmp_method"),
    ("Bảng 2.1: Cơ cấu tổ chức 5 Phòng ban và 6 Chức danh vận hành tại AutoVerse Vietnam", "tbl_org"),
    ("Bảng 2.2: Danh mục 6 Biểu mẫu nghiệp vụ chuẩn sử dụng trong hệ thống", "tbl_forms"),
    ("Bảng 2.3: Tổng hợp Yêu cầu Chức năng theo 5 Khối nghiệp vụ", "tbl_fr"),
    ("Bảng 2.4: Tổng hợp Yêu cầu Phi chức năng (Hiệu năng, Bảo mật, Đồng bộ, Khả dụng)", "tbl_nfr"),
    ("Bảng 2.5: Đặc tả 6 Luật Tự động Chấm điểm & Phân bổ SLA (AutomationRules)", "tbl_rules"),
    ("Bảng 2.6: Danh mục 4 Chỉ thị AI Quản trị Thực thi Tự động 1 Chạm (AiManagementInsights)", "tbl_ai_ops"),
    ("Bảng 2.7: Ma trận Phân quyền 6 Vai trò Nhân sự & Admin (Tách biệt Quyền Xem & Sửa)", "tbl_rbac6"),
    ("Bảng 2.8: Tổng hợp 28 Thực thể dữ liệu và phân nhóm nghiệp vụ trong AutoVerseDB", "tbl_ent28"),
    ("Bảng 2.9: Danh mục các Mối liên kết (Relationships) trọng tâm giữa các thực thể", "tbl_rels"),
    ("Bảng 2.10: Danh mục 8 Tác nhân (Actors) tương tác với hệ thống AutoVerse", "tbl_actors"),
    ("Bảng 2.11: Đặc tả Chi tiết 6 Ca sử dụng (Use Cases) Trọng tâm của Hệ thống", "tbl_uc_spec"),
    ("Bảng 2.12: Đặc tả Lớp thực thể & Lớp dịch vụ cốt lõi trong Biểu đồ Lớp", "tbl_classes"),
    ("Bảng 2.13 – Bảng 2.40: Đặc tả cấu trúc chi tiết từng bảng (28 Bảng Data Dictionary)", "sec_2_4_4"),
    ("Bảng 2.41: Bảng Đối chiếu 23 Chức năng Hệ thống ↔ File Mã nguồn (Code Map)", "tbl_codemap"),
    ("Bảng 2.42: Kết quả Kiểm thử Tích hợp, Bảo mật RBAC 2 Cấp & Online HTTPS (12 Kịch bản)", "tbl_qa"),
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
        {"sec_2_4_4", "sec_2_4_5"},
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


def build_front_matter_and_chapter1(doc, step: int = 12):
    # --- SECTION 1: FORMAL ACADEMIC COVER PAGE (STRICTLY MATCHING BaoCaoPTTK_Mau_V2.pdf) ---
    s0 = doc.sections[0]
    s0.top_margin = Cm(2.0); s0.bottom_margin = Cm(2.0)
    s0.left_margin = Cm(3.0); s0.right_margin = Cm(2.0)
    s0.different_first_page_header_footer = True
    add_page_border_to_section(s0)

    p1 = doc.add_paragraph()
    p1.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p1.paragraph_format.space_before = Pt(12)
    p1.paragraph_format.line_spacing = 1.4
    r = p1.add_run("ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH\nTRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN\nKHOA HỆ THỐNG THÔNG TIN\n")
    r.bold = True; r.font.name = "Times New Roman"; r.font.size = Pt(14)
    r.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    r_orn = p1.add_run("————— ❖ —————")
    r_orn.font.name = "Times New Roman"; r_orn.font.size = Pt(13); r_orn.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p2 = doc.add_paragraph()
    p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p2.paragraph_format.space_before = Pt(54)
    p2.paragraph_format.line_spacing = 1.4
    ra = p2.add_run("BÁO CÁO ĐỒ ÁN CUỐI KÌ\n")
    ra.bold = True; ra.font.name = "Times New Roman"; ra.font.size = Pt(18); ra.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
    rb = p2.add_run("MÔN PHÂN TÍCH THIẾT KẾ HỆ THỐNG THÔNG TIN\n\n")
    rb.bold = True; rb.font.name = "Times New Roman"; rb.font.size = Pt(14); rb.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p_dt = doc.add_paragraph()
    p_dt.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p_dt.paragraph_format.left_indent = Cm(0.5)
    p_dt.paragraph_format.space_before = Pt(6)
    p_dt.paragraph_format.space_after = Pt(6)
    rc = p_dt.add_run("Đề tài:")
    rc.bold = True; rc.font.name = "Times New Roman"; rc.font.size = Pt(14); rc.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(4)
    p_title.paragraph_format.space_after = Pt(28)
    p_title.paragraph_format.line_spacing = 1.35
    rd = p_title.add_run(
        "PHÂN TÍCH, THIẾT KẾ VÀ XÂY DỰNG HỆ SINH THÁI SHOWROOM Ô TÔ\n"
        "XE ĐIỆN (EV) – HYBRID – XE XĂNG HẠNG SANG, TÍCH HỢP AI QUẢN TRỊ,\n"
        "CƠ CHẾ AUTO-ƯU TIÊN SLA, MOBILE APP PWA & HỆ THỐNG DMS/ERP\n"
        "(AUTOVERSE ATELIER & AUTONOMOUS DMS)"
    )
    rd.bold = True; rd.font.name = "Times New Roman"; rd.font.size = Pt(15); rd.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    tbl = doc.add_table(rows=5, cols=2)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    # Remove all visible borders on cover info table for clean university look
    tbl._tbl.tblPr.append(parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        '<w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
        '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
        '</w:tblBorders>'
    ))
    cover_info = [
        ("Giảng viên hướng dẫn :", "ThS. Ngô Văn Linh"),
        ("Lớp :", "24TH"),
        ("Sinh viên thực hiện :", "Nguyễn Võ Phước Lộc"),
        ("Mã số sinh viên (MSSV) :", "2452010004"),
        ("Kho mã nguồn GitHub :", "https://github.com/locnv24th-spec/autoverse-enterprise"),
    ]
    for i, (k, v) in enumerate(cover_info):
        tbl.rows[i].cells[0].text = k
        tbl.rows[i].cells[1].text = v
        tbl.rows[i].cells[0].width = Inches(2.4)
        tbl.rows[i].cells[1].width = Inches(3.9)
        for ci in range(2):
            for pr in tbl.rows[i].cells[ci].paragraphs:
                pr.paragraph_format.space_before = Pt(6)
                pr.paragraph_format.space_after = Pt(6)
                for rn in pr.runs:
                    rn.font.name = "Times New Roman"; rn.font.size = Pt(13)
                    rn.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
                    if ci == 0: rn.bold = True

    p_bot = doc.add_paragraph()
    p_bot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_bot.paragraph_format.space_before = Pt(72)
    rbot = p_bot.add_run("TP. Hồ Chí Minh, tháng 12 năm 2026")
    rbot.bold = True; rbot.italic = True; rbot.font.name = "Times New Roman"; rbot.font.size = Pt(13)
    rbot.font.color.rgb = RGBColor(0x00, 0x00, 0x00)

    # --- SECTION 2: MAIN DOCUMENT (STANDARD ACADEMIC MARGINS, NO PAGE BORDER, RUNNING HEADER/FOOTER) ---
    s1 = doc.add_section(WD_SECTION.NEW_PAGE)
    s1.top_margin = Cm(2.0); s1.bottom_margin = Cm(2.0)
    s1.left_margin = Cm(3.0); s1.right_margin = Cm(2.0)
    s1.different_first_page_header_footer = False
    s1.header.is_linked_to_previous = False
    s1.footer.is_linked_to_previous = False
    configure_header_footer(s1)

    # LỜI CẢM ƠN
    add_h1(doc, "LỜI CẢM ƠN", "sec_camon")
    add_para(doc, "Đầu tiên, em xin gửi lời cảm ơn chân thành đến tập thể quý Thầy Cô Trường Đại học Công nghệ Thông tin – Đại học Quốc gia TP. Hồ Chí Minh và quý Thầy Cô Khoa Hệ thống Thông tin đã tận tâm giảng dạy, trang bị những kiến thức nền tảng vững chắc về Phân tích Thiết kế Hệ thống Thông tin, Cơ sở dữ liệu quan hệ chuẩn hóa và Kỹ thuật phát triển phần mềm hiện đại.")
    add_para(doc, "Đặc biệt, em xin bày tỏ lòng biết ơn sâu sắc nhất tới Thầy ThS. Ngô Văn Linh – Giảng viên hướng dẫn môn Phân tích Thiết kế Hệ thống Thông tin (Lớp 24TH). Thầy đã trực tiếp hướng dẫn chi tiết về phương pháp tiếp cận bài toán, cấu trúc chuẩn mực của một bản đặc tả phân tích thiết kế hướng cấu trúc (BFD, DFD, ERD) kết hợp hướng đối tượng (UML Use Case, Activity, Sequence, Class), cũng như những yêu cầu thực tiễn để hệ thống triển khai khớp chặt chẽ với bản thiết kế.")
    add_para(doc, "Trong suốt quá trình thực hiện đề tài \"Hệ sinh thái Showroom Ô tô Xe Điện – Hybrid – Xe Xăng Hạng Sang, Tích hợp AI Quản trị, Cơ chế Auto-Ưu tiên SLA, Mobile App PWA & Hệ thống DMS/ERP (AutoVerse Atelier & Autonomous DMS)\", em đã nỗ lực vận dụng tối đa kiến thức đã học kết hợp tìm hiểu các chuẩn công nghệ doanh nghiệp mới nhất. Tuy nhiên do thời gian và kinh nghiệm thực tế còn hạn chế, báo cáo khó tránh khỏi những thiếu sót. Em rất mong nhận được những nhận xét, góp ý quý báu từ Thầy để hoàn thiện hơn nữa kiến thức và hành trang nghề nghiệp của mình.")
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

    # DANH MỤC BẢNG BIỂU & TỪ VIẾT TẮT
    add_h1(doc, "DANH MỤC BẢNG BIỂU", "sec_lot")
    for cap, bm in TABLES_LIST:
        if _allowed_in_step(bm, step):
            add_toc_entry(doc, cap, bm, level=1)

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
        ["JWT / PWA / 3NF", "JSON Web Token / Progressive Web App / Third Normal Form", "Token xác thực API / Ứng dụng web di động / Chuẩn hóa CSDL bậc 3"],
    ], "Bảng 1.1: Danh mục Các từ viết tắt chuyên ngành sử dụng trong báo cáo", "tbl_abbr", [1.2, 2.2, 2.9])

    doc.add_page_break()

    # ================= LỜI MỞ ĐẦU (ĐÚNG 5 MỤC THEO ẢNH GIẢNG VIÊN!) =================
    add_h1(doc, "LỜI MỞ ĐẦU", "sec_lmd")
    add_para(doc, "Ngành công nghiệp ô tô thế giới đang bước vào giai đoạn tái cấu trúc toàn diện chưa từng có khi động cơ đốt trong (ICE) từng bước chuyển dịch sang xe lai điện (Hybrid PHEV) và xe thuần điện (EV). Theo báo cáo Global EV Outlook 2025 của Cơ quan Năng lượng Quốc tế (IEA), doanh số ô tô điện toàn cầu đã vượt mốc 17 triệu chiếc và chiếm trên 20% tổng lượng xe mới bán ra. Tại Việt Nam, Nghị định số 51/2025/NĐ-CP ban hành ngày 01/03/2025 của Chính phủ tiếp tục gia hạn chính sách miễn 100% lệ phí trước bạ lần đầu cho ô tô điện chạy pin đến hết ngày 28/02/2027. Trong bối cảnh đó, các tập đoàn phân phối ô tô hiện đại buộc phải bán và bảo dưỡng song song cả ba loại hình xe (Xăng – Hybrid – Điện) trên cùng một hệ thống số hóa đồng bộ. Tuy nhiên, phần lớn đại lý hiện nay vẫn vận hành phân mảnh giữa trang web giới thiệu tĩnh, bảng tính Excel quản lý kho số khung VIN và quy trình chăm sóc khách hàng thủ công không có cơ chế ưu tiên tự động. Chính vì vậy, đề tài \"Phân tích, thiết kế và xây dựng hệ sinh thái Showroom Ô tô Xe Điện – Hybrid – Xe Xăng Hạng Sang, tích hợp AI Quản trị, Cơ chế Auto-Ưu tiên SLA, Mobile App PWA & Hệ thống DMS/ERP (AutoVerse Atelier & Autonomous DMS)\" được lựa chọn để giải quyết triệt để bài toán thực tiễn này.", "1. Lý do chọn đề tài: ", citations=[1, 2])
    add_para(doc, "Đề tài hướng tới ba mục tiêu trọng tâm: (i) Vận dụng chuẩn xác phương pháp luận Phân tích Thiết kế Hệ thống Thông tin kết hợp song song hai hướng tiếp cận — Hướng cấu trúc (BFD, DFD mức ngữ cảnh/0/1, ERD) và Hướng đối tượng (UML Use Case, Activity, Sequence, Class); (ii) Thiết kế và chuẩn hóa cơ sở dữ liệu quy mô doanh nghiệp gồm 28 bảng đạt chuẩn 3NF trên Microsoft SQL Server bảo đảm toàn vẹn dữ liệu tuyệt đối và chống xung đột đặt cọc trùng số khung VIN; (iii) Xây dựng hoàn chỉnh hệ sinh thái phần mềm chạy thực tế gồm Web Showroom hạng sang, Cổng điều hành DMS/ERP 10 phân hệ có Cơ chế Auto-Ưu tiên SLA, Trợ lý AI Concierge & AI Quản trị thực thi 1 chạm, Ma trận phân quyền RBAC 2 cấp (18×6) và Ứng dụng di động PWA đồng bộ thời gian thực qua SignalR.", "2. Mục tiêu đề tài: ")
    add_para(doc, "Đối tượng nghiên cứu là toàn bộ quy trình nghiệp vụ kinh doanh, trưng bày, định giá, đặt cọc khóa VIN, lái thử QR, thu cũ đổi mới (Trade-In), bảo dưỡng xưởng dịch vụ 5S, quản lý trạm sạc EV 350kW, điều phối ưu tiên tự động SLA, chấm công tính hoa hồng và quản trị phân quyền nhân sự tại doanh nghiệp phân phối ô tô đa chi nhánh. Phạm vi nghiên cứu bao phủ 3 Showroom Flagship 5S (TP. Hồ Chí Minh, Hà Nội, Thủ Đức), 5 phòng ban, 6 chức danh nhân sự, 8 dòng xe Flagship (EV, Hybrid, Petrol) và 28 thực thể dữ liệu cốt lõi.", "3. Đối tượng và phạm vi nghiên cứu: ")
    add_para(doc, "Đề tài sử dụng kết hợp các phương pháp: (a) Khảo sát và tham khảo quy trình bán lẻ ô tô số hóa của các hãng xe hàng đầu (Porsche Finder, Mercedes-Benz Online Store, Tesla Design Studio, VinFast Smart Retail); (b) Phân tích và mô hình hóa chuẩn hóa theo hướng cấu trúc (Kendall & Kendall) và hướng đối tượng UML 2.5.1 (OMG); (c) Thiết kế cơ sở dữ liệu quan hệ chuẩn 3NF (Elmasri & Navathe); (d) Lập trình thực nghiệm, kiểm thử tích hợp toàn luồng (End-to-End QA), kiểm thử bảo mật phân quyền và triển khai trực tuyến qua HTTPS.", "4. Phương pháp thực hiện: ", citations=[3, 5, 6])
    add_para(doc, "Báo cáo được tổ chức chặt chẽ theo đúng khung chuẩn học thuật gồm: Lời mở đầu; Chương 1 – Cơ sở lý thuyết (trình bày hệ thống lý thuyết về HTTT, phương pháp hướng cấu trúc và hướng đối tượng); Chương 2 – Nội dung thực hiện (gồm 5 phần lớn: 2.1 Mô tả bài toán, 2.2 Phân tích thiết kế hướng cấu trúc, 2.3 Phân tích thiết kế hướng đối tượng, 2.4 Thiết kế cơ sở dữ liệu 28 bảng 3NF và 2.5 Thiết kế 11 nhóm giao diện màn hình thực tế v3.0); Kết luận – Hướng phát triển và Tài liệu tham khảo có liên kết trích dẫn hai chiều.", "5. Bố cục báo cáo: ")

    doc.add_page_break()

    # ================= CHƯƠNG 1. CƠ SỞ LÝ THUYẾT (ĐÚNG 100% ĐỀ CƯƠNG ẢNH!) =================
    add_h1(doc, "CHƯƠNG 1. CƠ SỞ LÝ THUYẾT", "ch1")

    add_h2(doc, "1.1. Giới thiệu về phân tích và thiết kế hệ thống thông tin", "sec_1_1")

    add_h3(doc, "1.1.1. Khái niệm hệ thống thông tin", "sec_1_1_1")
    add_para(doc, "Hệ thống thông tin (Information System – IS) là một tập hợp có tổ chức gồm các thành phần liên kết chặt chẽ với nhau nhằm thu thập, xử lý, lưu trữ, phân tích và phân phối thông tin phục vụ cho hoạt động tác nghiệp, điều phối, kiểm soát và ra quyết định trong một tổ chức hoặc doanh nghiệp. Khác với một phần mềm đơn lẻ chỉ giải quyết một tác vụ cục bộ, hệ thống thông tin doanh nghiệp tích hợp dữ liệu xuyên suốt nhiều phòng ban, bảo đảm mọi chủ thể (khách hàng, nhân viên, ban lãnh đạo) đều khai thác chung một nguồn dữ liệu nhất quán (Single Source of Truth).", citations=[3])
    add_para(doc, "Trong lĩnh vực kinh doanh và dịch vụ ô tô hiện đại, hệ thống thông tin không chỉ dừng lại ở việc lưu trữ hồ sơ xe mà còn mở rộng thành hệ sinh thái kết nối thương mại điện tử (Showroom trực tuyến, cấu hình xe, tính giá lăn bánh), quản trị đại lý (DMS – Dealer Management System), quản trị quan hệ khách hàng (CRM), điều hành xưởng dịch vụ 5S và tầng phân tích hỗ trợ ra quyết định bằng Trí tuệ nhân tạo (AI Decision Support).")

    add_h3(doc, "1.1.2. Các thành phần của hệ thống thông tin", "sec_1_1_2")
    add_para(doc, "Theo lý thuyết hệ thống thông tin quản lý chuẩn mực, một hệ thống thông tin hoàn chỉnh bao gồm năm thành phần cốt lõi phối hợp đồng bộ với nhau:", citations=[3])
    add_para(doc, "Bao gồm máy chủ ứng dụng, máy chủ cơ sở dữ liệu, hạ tầng mạng LAN/Internet, các thiết bị đầu cuối (máy tính Showroom, máy tính bảng cố vấn, điện thoại thông minh của khách hàng) và thiết bị ngoại vi như máy quét mã QR Check-in, máy in hợp đồng A4.", "Thành phần 1 — Phần cứng (Hardware): ", bullet=True)
    add_para(doc, "Gồm phần mềm hệ thống (Hệ điều hành, Hệ quản trị CSDL Microsoft SQL Server, môi trường thực thi .NET 8 / Node.js) và phần mềm ứng dụng nghiệp vụ (Web Showroom, Cổng DMS/ERP, Mobile App PWA, bộ máy Auto-Priority & AI Copilot).", "Thành phần 2 — Phần mềm (Software): ", bullet=True)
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
    add_para(doc, "Lập trình các tầng hệ thống (SQL Server, Backend API, Web Frontend, Mobile PWA), viết tài liệu kỹ thuật và bản đồ ánh xạ mã nguồn (Code Map).", "Giai đoạn 5 — Phát triển và lập tài liệu phần mềm: ", bullet=True)
    add_para(doc, "Thực hiện kiểm thử đơn vị, kiểm thử tích hợp đa nền tảng, kiểm thử khóa tranh chấp dữ liệu và kiểm thử bảo mật phân quyền trước khi nghiệm thu.", "Giai đoạn 6 — Kiểm thử và bảo trì hệ thống: ", bullet=True)
    add_para(doc, "Đưa hệ thống vào vận hành thực tế (triển khai máy chủ, mở kết nối HTTPS công khai), đào tạo người dùng theo từng vai trò và đánh giá hiệu quả cải tiến.", "Giai đoạn 7 — Triển khai và đánh giá hệ thống: ", bullet=True)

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

    # 1.3 Hướng đối tượng
    add_h2(doc, "1.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_1_3")
    add_para(doc, "Phương pháp phân tích và thiết kế hướng đối tượng (OOAD – Object-Oriented Analysis and Design) dựa trên chuẩn Ngôn ngữ mô hình hóa thống nhất UML 2.5.1 của tổ chức OMG, nhìn nhận hệ thống như tập hợp các đối tượng đóng gói cả dữ liệu (thuộc tính) lẫn hành vi (phương thức) và tương tác thông qua thông điệp. OOAD giúp thu hẹp tối đa khoảng cách giữa bản thiết kế và mã nguồn thực thi bằng các ngôn ngữ hiện đại như C# (.NET 8) và TypeScript.", citations=[5])

    add_h3(doc, "1.3.1. Biểu đồ ca sử dụng (Use Case Diagram)", "sec_1_3_1")
    add_para(doc, "Biểu đồ ca sử dụng (Use Case Diagram) mô tả các yêu cầu chức năng của hệ thống dưới góc nhìn người dùng bên ngoài. Thành phần chính gồm: Tác nhân (Actor), Ca sử dụng (Use Case), Đường biên hệ thống (System Boundary) và các quan hệ chuẩn UML gồm Association (kết hợp), <<include>> (bắt buộc gọi dùng chung, ví dụ đặt cọc VIN bắt buộc xác thực đăng nhập AutoVerse ID), <<extend>> (mở rộng tùy chọn, ví dụ áp mã khuyến mãi hoặc in Phiếu báo giá A4) và Generalization (kế thừa vai trò). Đi kèm biểu đồ là bảng Đặc tả Ca sử dụng (Use Case Specification) làm rõ Tiền điều kiện, Hậu điều kiện, Luồng chính và Luồng ngoại lệ.", citations=[5])

    add_h3(doc, "1.3.2. Biểu đồ hoạt động (Activity Diagram)", "sec_1_3_2")
    add_para(doc, "Biểu đồ hoạt động (Activity Diagram) mô hình hóa luồng điều khiển và luồng công việc (Workflow) của một quy trình nghiệp vụ từ điểm bắt đầu đến điểm kết thúc. Khi kết hợp với các làn phân trách nhiệm (Swimlanes), biểu đồ hoạt động chỉ rõ từng bước công việc do tác nhân nào thực hiện (Khách hàng, Máy chủ Auto-Priority hay Nhân viên ERP), các điểm rẽ nhánh điều kiện (Decision Node) như kiểm tra trạng thái số khung VIN còn trống hay đã bị khóa, và các luồng xử lý song song (Fork/Join) như đồng bộ SignalR sang nhiều thiết bị.", citations=[5])

    add_h3(doc, "1.3.3. Biểu đồ tuần tự (Sequence Diagram)", "sec_1_3_3")
    add_para(doc, "Biểu đồ tuần tự (Sequence Diagram) thể hiện trình tự tương tác theo trục thời gian giữa các đối tượng/thành phần trong một kịch bản cụ thể. Các trục sống (Lifeline) đặt theo hàng ngang, còn các thông điệp gọi hàm đồng bộ (Synchronous Call), phản hồi (Return Message) và thông điệp bất đồng bộ (Asynchronous Broadcast như SignalR WebSocket) được sắp xếp từ trên xuống dưới. Biểu đồ tuần tự là bản thiết kế trực tiếp cho các API Controller và Service ở tầng Backend.", citations=[5])

    add_h3(doc, "1.3.4. Biểu đồ lớp (Class Diagram)", "sec_1_3_4")
    add_para(doc, "Biểu đồ lớp (Class Diagram) là biểu đồ cấu trúc tĩnh quan trọng nhất trong UML, biểu diễn các lớp (Class) cùng phạm vi truy cập thuộc tính (- private, + public), danh sách phương thức nghiệp vụ và các mối quan hệ giữa chúng gồm: Liên kết (Association), Tập hợp (Aggregation), Hợp thành (Composition), Kế thừa (Inheritance) và Phụ thuộc (Dependency). Trong đồ án AutoVerse, biểu đồ lớp ánh xạ trực tiếp sang 28 lớp Entity (Models/Entities.cs), các lớp dịch vụ nghiệp vụ (AutonomousOpsService, AiAdvisorService, AuthService) và tầng truy xuất dữ liệu (AutoVerseDbContext).", citations=[5])

    add_table(doc, ["Tiêu chí so sánh", "Hướng cấu trúc (Structured)", "Hướng đối tượng (OOAD / UML)", "Ứng dụng kết hợp trong AutoVerse"], [
        ["Trọng tâm mô hình", "Tách riêng Tiến trình (DFD) & Dữ liệu (ERD)", "Đóng gói Dữ liệu + Hành vi trong Đối tượng", "Dùng song song cả 2 để đạt độ phủ 100%"],
        ["Công cụ sơ đồ chính", "BFD, DFD (Ngữ cảnh/0/1), ERD", "Use Case, Activity, Sequence, Class", "Trình bày đầy đủ tại Mục 2.2 và Mục 2.3"],
        ["Điểm mạnh nổi bật", "Rất rõ luồng dữ liệu & thiết kế CSDL 3NF", "Ánh xạ thẳng sang code C# / TypeScript", "CSDL 28 bảng từ ERD; API/Service từ UML"],
        ["Tính mở rộng", "Khó tái sử dụng khi thêm module phức tạp", "Dễ kế thừa, tách service (Auto-Priority, AI)", "Tích hợp mượt AI Copilot & RBAC 2 cấp"],
    ], "Bảng 1.2: So sánh phương pháp Phân tích Hướng cấu trúc và Hướng đối tượng", "tbl_cmp_method", [1.3, 1.65, 1.65, 1.7])
