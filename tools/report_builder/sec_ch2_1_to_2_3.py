"""
Chapter 2 — Sections 2.1 (Mo ta bai toan), 2.2 (Huong cau truc: BFD, DFD, ERD),
and 2.3 (Huong doi tuong: Use Case, Activity, Sequence, Class Diagram).
100% aligned with ThS. Ngo Van Linh's official syllabus screenshots.
"""
from docx_helpers import add_h1, add_h2, add_h3, add_h4, add_para, add_table, add_figure, set_chapter


def build_ch2_1(doc, part: str = "full"):
    set_chapter(2)
    add_h1(doc, "CHƯƠNG 2. NỘI DUNG THỰC HIỆN", "ch2", page_break_before=True)

    add_h2(doc, "2.1. Mô tả bài toán", "sec_2_1")

    add_h3(doc, "2.1.1. Giới thiệu bài toán quản lý Showroom ô tô điện và xăng", "sec_2_1_1")
    add_para(doc, "Hệ thống quản lý Showroom ô tô điện và xăng được phân tích và thiết kế dựa trên mô hình nghiệp vụ của chuỗi Showroom AutoVerse Vietnam với 3 chi nhánh 5S (TP. Hồ Chí Minh, Hà Nội và TP. Thủ Đức). Trước tốc độ tăng trưởng vượt bậc của thị trường ô tô Việt Nam — lập kỷ lục hơn 604.000 xe năm 2025 với tỷ trọng xe điện hóa (EV và Hybrid) đạt khoảng 30% doanh số toàn ngành [12, 13] — Showroom kinh doanh và bảo dưỡng đồng thời 8 dòng xe thuộc 3 nhóm truyền động: Xe thuần điện (EV), Xe xăng lai điện (Plug-in Hybrid PHEV) và Xe động cơ xăng (ICE).", citations=[12, 13])
    add_para(doc, "Nhằm áp dụng chính xác chính sách miễn 100% lệ phí trước bạ lần đầu cho ô tô điện chạy pin đến hết 28/02/2027 theo Nghị định 51/2025/NĐ-CP [1], mức thu trước bạ 10%–12% đối với xe xăng theo Nghị định 10/2022/NĐ-CP [2] và mức lệ phí cấp biển số Khu vực I (20 triệu đồng tại Hà Nội, TP.HCM) theo Thông tư 60/2023/TT-BTC [3], bài toán yêu cầu thiết kế một hệ thống thông tin quản lý Showroom thống nhất trên cùng một cơ sở dữ liệu 28 bảng chuẩn 3NF, bao quát trọn vẹn các nghiệp vụ trưng bày, tính TCO 5 năm, đặt cọc khóa VIN, lái thử QR Pass, xưởng 5S/trạm sạc EV, Auto-Ưu tiên SLA, AI hỗ trợ và phân quyền RBAC 2 cấp.", citations=[1, 2, 3])

    add_h3(doc, "2.1.2. Khảo sát hiện trạng hệ thống & Cơ cấu phòng ban", "sec_2_1_2")
    add_para(doc, "Qua khảo sát thực trạng hoạt động tại 3 chi nhánh Flagship, bộ máy vận hành của doanh nghiệp được tổ chức thành 5 phòng ban chuyên trách với 6 nhóm chức danh sử dụng hệ thống thông tin hàng ngày, trình bày chi tiết tại Bảng 2.1.")
    add_table(doc, ["STT", "Phòng ban (Departments)", "Chức danh (Roles)", "Nhiệm vụ nghiệp vụ trọng tâm"], [
        ["1", "Ban Giám đốc & Điều hành (DEPT-EXEC)", "CEO / Super Admin (ADMIN)\nGiám đốc Showroom (DIRECTOR)", "Hoạch định chiến lược doanh thu EV/ICE, phê duyệt chỉ thị tự động AI Quản trị, cấp phát tài khoản nhân sự và cấu hình ma trận phân quyền RBAC 18×6."],
        ["2", "Khối Kinh doanh & Showroom (DEPT-SALE)", "Chuyên viên Tư vấn (SALES)", "Tiếp nhận hồ sơ CRM theo thứ tự Auto-Priority SLA, đón tiếp lái thử QR Pass, tư vấn cấu hình xe & trả góp, lập hợp đồng mua bán A4 và thẩm định Trade-In."],
        ["3", "Xưởng Dịch vụ & Kỹ thuật EV (DEPT-SERV)", "Kỹ sư Xưởng 5S (SERVICE_ENG)", "Thực hiện bảo dưỡng định kỳ 5S, chẩn đoán sức khỏe Pin cao áp EV (SoH %), quản lý xuất nhập kho phụ tùng và vận hành mạng lưới trụ sạc 350kW."],
        ["4", "Tài chính, Ngân hàng & Nhân sự (DEPT-FIN)", "Kế toán, Tài chính & HR (FINANCE_HR)", "Kiểm soát dòng tiền đặt cọc, giải ngân vay ngân hàng, xuất báo cáo CSV/A4, quản lý chấm công nhân sự và tính lương cứng cộng hoa hồng bán xe."],
        ["5", "Marketing, AI & Trải nghiệm KH (DEPT-MKT)", "Quản trị CRM & Khuyến mãi (MARKETING)", "Thiết kế mã ưu đãi (EVGREEN50, HYBRIDVIP3, AUTOVERSE20), phân tích nhật ký hội thoại AI Concierge và chăm sóc hạng thẻ khách hàng VIP."],
    ], "Bảng 2.1: Cơ cấu tổ chức 5 Phòng ban và 6 Chức danh vận hành tại Showroom", "tbl_org", [0.45, 1.55, 1.55, 2.75])

    add_h3(doc, "2.1.3. Mô tả các quy trình nghiệp vụ cốt lõi", "sec_2_1_3")
    add_para(doc, "Hoạt động vận hành của Showroom Ô tô Điện và Xăng được liên kết khép kín theo sáu quy trình nghiệp vụ cốt lõi trên cùng một nền tảng cơ sở dữ liệu tập trung 28 bảng chuẩn 3NF như trực quan hóa tại Hình 2.1.")
    add_figure(doc, "fig_2_1_biz_process_overview.png",
               "Hình 2.1: Sơ đồ Quy trình Nghiệp vụ Tổng quát của Showroom Ô tô Điện và Xăng",
               "Tác giả tổng hợp quy trình vận hành Showroom 5S ô tô điện và xăng", "fig_biz_proc", width_inches=6.15)
    add_para(doc, "Khách hàng truy cập giao diện Web Showroom hoặc giao diện di động để khám phá 8 mẫu xe, tìm kiếm/lọc theo hệ truyền động (EV, Hybrid, Xăng), sắp xếp theo chế độ Đề xuất Tự động Thông minh (Auto-Priority), so sánh 3 mẫu xe song song, tính tổng chi phí sở hữu 5 năm (TCO) và mô phỏng bảng lịch trả góp 36–84 tháng. Tại màn hình cấu hình xe, khách chọn màu sơn, nội thất, gói trang bị, chọn khu vực đăng ký biển số (TP.HCM và Hà Nội 20 triệu, các tỉnh 2 triệu) và xuất ngay Phiếu Báo Giá Lăn Bánh A4.", "Quy trình 1 — Trưng bày, Cấu hình Xe & Báo giá Lăn bánh: ", bullet=True)
    add_para(doc, "Khách vãng lai hoặc thành viên VIP chọn xe và Showroom để đặt lịch lái thử riêng tư. Hệ thống tự động tạo hồ sơ khách hàng/Lead, chạy thuật toán Auto-Priority chấm điểm 0–100, chọn Chuyên viên Sales có tải công việc thấp nhất (Auto-Dispatch), sinh mã QR Pass duy nhất hiển thị trên giao diện di động khách hàng và lễ tân Showroom để quét Check-in.", "Quy trình 2 — Đặt lịch Lái thử Riêng tư (QR Pass) & Auto-Dispatch: ", bullet=True)
    add_para(doc, "Khách hàng đăng nhập tài khoản thành viên chọn số khung VIN sẵn kho (được hệ thống xếp ưu tiên theo FIFO & Pin SoH 100%), áp mã ưu đãi và xác nhận đặt cọc 5%. Hệ thống lập tức khóa số VIN (Status = 'Reserved' kết hợp cơ chế kiểm soát đồng thời chống đặt trùng), cộng +2.500 điểm thưởng nâng hạng VIP và đẩy tác vụ P1_CRITICAL (SLA 15 phút) vào hàng đợi PriorityWorkQueue để bộ phận Kinh doanh tiếp nhận ngay.", "Quy trình 3 — Đặt cọc Khóa số khung VIN & Lập Hợp đồng A4: ", bullet=True)
    add_para(doc, "Khách hàng nhập thông tin xe cũ (Hãng, Dòng xe, Năm SX, ODO, Tình trạng) trong My AutoVerse Garage. Hệ thống tính giá thu cũ đề xuất tự động, đẩy vào hàng đợi thẩm định của bộ phận Kinh doanh để phê duyệt/từ chối và đối trừ trực tiếp vào hợp đồng lên đời xe mới.", "Quy trình 4 — Định giá & Phê duyệt Thu cũ Đổi mới (Trade-In): ", bullet=True)
    add_para(doc, "Khách đặt lịch bảo dưỡng từ giao diện Web hoặc giao diện di động; kỹ sư xưởng 5S tiếp nhận, đo chỉ số sức khỏe pin EV (SoH %), xuất phụ tùng trừ kho tự động. Khi tồn kho phụ tùng chạm ngưỡng an toàn (StockQuantity <= LowStockThreshold), hệ thống tự động tạo cảnh báo và đề xuất chỉ thị AI nhập bổ sung +15 đơn vị chỉ với 1 cú nhấp.", "Quy trình 5 — Bảo dưỡng Xưởng 5S, Chẩn đoán Pin EV & Điều phối Trạm sạc 350kW: ", bullet=True)
    add_para(doc, "Cuối kỳ hoặc theo thời gian thực, hệ thống tổng hợp doanh số từng nhân viên từ các đơn hàng hợp lệ qua View vw_EmployeePayrollCommission, tự động nhân với tỷ lệ hoa hồng theo chức danh (Sales 1.2%, Giám đốc Showroom 0.5%, Kỹ sư 0.3%) cộng lương cơ bản và ghi nhận chấm công ca làm việc.", "Quy trình 6 — Chấm công, Tính Lương Hoa hồng & Quản trị Phân quyền RBAC: ", bullet=True)

    add_h3(doc, "2.1.4. Các biểu mẫu sử dụng trong hệ thống", "sec_2_1_4")
    add_para(doc, "Hệ thống số hóa toàn bộ 6 loại chứng từ – biểu mẫu nghiệp vụ cốt lõi của doanh nghiệp ô tô, bảo đảm giá trị thông điệp dữ liệu theo Luật Giao dịch điện tử số 20/2023/QH15 [4] và hỗ trợ in ấn trực tiếp khổ A4 (Bảng 2.2). Cụ thể: (1) Phiếu Báo giá Lăn bánh (BM01) tự động áp dụng mức trước bạ 0% cho xe điện [1] và 10%–12% cho xe xăng/Hybrid [2] theo tỉnh thành; (2) Hợp đồng Đặt cọc & Mua bán Xe (BM02) khóa cứng số khung VIN vật lý và tách rõ khoản đặt cọc 5%; (3) Thẻ QR Lái thử (BM03) rút ngắn thời gian check-in tại quầy lễ tân xuống dưới 5 giây; (4) Hồ sơ Thu cũ Đổi mới (BM04) ghi nhận tình trạng ODO và định giá minh bạch; (5) Phiếu Lệnh Xưởng 5S (BM05) lưu vết song song lịch sử bảo dưỡng động cơ xăng và chỉ số sức khỏe Pin cao áp EV (SoH %); (6) Báo cáo Doanh thu & Bảng Lương Hoa hồng (BM06) tổng hợp tự động theo kỳ để giảm sai sót tính toán thủ công của phòng Tài chính – Nhân sự.", citations=[1, 2, 4])
    add_table(doc, ["STT", "Tên biểu mẫu / Chứng từ", "Kênh phát sinh", "Các trường thông tin cốt lõi", "Đầu ra"], [
        ["BM01", "Phiếu Báo giá Lăn bánh Chính thức", "Web Showroom (Khách/VIP)", "Mẫu xe, số VIN đề xuất FIFO, tùy chọn Bespoke, khu vực biển số, thuế trước bạ 0%/10%/12%, ước tính góp hàng tháng", "Mẫu in A4 / Lưu PDF"],
        ["BM02", "Hợp đồng Đặt cọc & Mua bán Xe Ô tô", "Cổng DMS/ERP (Tab Orders)", "Số HĐ (ORD-xxxx), Bên bán/Bên mua, số khung VIN, màu sơn, giảm giá, tổng lăn bánh, tiền cọc 5%, chữ ký 2 bên", "Mẫu in A4 pháp lý"],
        ["BM03", "Thẻ QR Lái thử VIP (QR Digital Pass)", "Web / Giao diện Di động", "Mã lịch hẹn (TD-xxxx), Mã QR duy nhất (AV-TD-xxxx), Mẫu xe, Showroom 5S, Thời gian, Cố vấn phụ trách", "Mã QR hiển thị & quét"],
        ["BM04", "Hồ sơ Thẩm định Thu cũ Đổi mới", "Garage VIP / CRM ERP", "Mã hồ sơ (TI-xxxx), Hãng/Dòng xe cũ, Năm SX, ODO (km), Tình trạng, Giá thu cũ đề xuất AI, Trạng thái duyệt", "Bản ghi SQL & đối trừ"],
        ["BM05", "Phiếu Lệnh Sửa chữa & Chẩn đoán Pin 5S", "Giao diện di động / Xưởng 5S", "Mã lệnh (SV-xxxx), Biển số/VIN, Loại dịch vụ, Chỉ số Pin SoH (%), Danh sách phụ tùng xuất kho, Tổng chi phí", "Phiếu xưởng & lịch sử"],
        ["BM06", "Báo cáo Doanh thu & Bảng Lương Hoa hồng", "Executive BI / HR ERP", "Doanh thu EV/Hybrid/Petrol, Biên lợi nhuận gộp, Số xe bán/nhân viên, Tỷ lệ hoa hồng %, Tổng thực lĩnh", "Tệp CSV Excel & In A4"],
    ], "Bảng 2.2: Danh mục 6 Biểu mẫu nghiệp vụ chuẩn sử dụng trong hệ thống", "tbl_forms", [0.55, 1.5, 1.15, 2.25, 0.85])

    if part == "a":
        return

    add_h3(doc, "2.1.5. Đánh giá hiện trạng và đề xuất giải pháp", "sec_2_1_5")
    add_para(doc, "Qua khảo sát thực tế quy trình quản lý Showroom truyền thống, các bất cập trọng yếu và giải pháp cải tiến tương ứng được đối chiếu trực quan tại Bảng 2.3.")
    add_table(doc, ["Hạn chế của hiện trạng truyền thống", "Giải pháp thiết kế đề xuất trong hệ thống"], [
        ["Quản lý kho số khung VIN bằng Excel rời rạc, dễ xảy ra đặt cọc trùng cùng 1 xe giữa nhiều nhân viên", "Tập trung hóa kho VIN trong bảng VehicleInventory gắn khóa lạc quan RowVersion trên VehicleOrders chống đặt trùng tuyệt đối"],
        ["Tính giá lăn bánh và so sánh xe điện/xe xăng thủ công, dễ nhầm thuế trước bạ 0% (EV) và 10%–12% (ICE)", "Tự động phân nhánh theo cột FuelType & tỉnh/thành theo NĐ 51/2025, NĐ 10/2022, TT 60/2023 và tích hợp bộ tính TCO 5 năm"],
        ["Khách VIP và đơn đặt cọc không được sắp xếp thứ tự xử lý, dễ bỏ sót khách hàng tiềm năng giá trị cao", "Xây dựng bộ máy Auto-Priority (0–100đ), 6 luật SLA (P1: 15 phút) và tự động cân bằng tải nhân sự Auto-Dispatch"],
        ["Quản lý Xưởng 5S, sức khỏe Pin EV (SoH %) và tồn kho phụ tùng tách rời, dễ hụt vật tư khi bảo dưỡng", "Số hóa lệnh xưởng 5S lưu vết Pin SoH %, chốt giá vật tư UnitPriceSnapshot và tự cảnh báo nhập kho AI-OPS-02 khi chạm ngưỡng"],
        ["Không phân tách quyền Xem và Sửa, nhân viên Sales dễ nhìn thấy Giá vốn nhập xe và không có vết kiểm toán", "Áp dụng Ma trận RBAC 2 cấp (18 phân hệ × 6 vai trò), tự ẩn cột CostPrice với Sales và ghi bất biến mọi thao tác vào SystemAuditLogs"],
        ["Ban Giám đốc thiếu số liệu doanh thu/biên lợi nhuận tức thời giữa nhóm xe điện, Hybrid và xe xăng", "Thiết kế tầng Executive BI khai thác trực tiếp View vw_SalesByFuelType kết hợp 4 Chỉ thị AI Quản trị hỗ trợ ra quyết định"],
    ], "Bảng 2.3: Đối chiếu Hạn chế Hiện trạng và Giải pháp Đề xuất", "tbl_gap_sol", [2.85, 3.35], compact=True)
    add_para(doc, "Giải pháp tổng thể đề xuất là thiết kế Hệ thống Quản lý Showroom Ô tô Điện và Xăng hợp nhất trên 1 cơ sở dữ liệu tập trung gồm 28 bảng chuẩn 3NF, tích hợp đầy đủ các yêu cầu nghiệp vụ hiện đại: bộ máy tự động chấm điểm ưu tiên Auto-Priority (0–100đ) theo SLA, trợ lý AI hỗ trợ tư vấn khách hàng & gợi ý quyết định quản trị, ma trận phân quyền RBAC 2 cấp (18×6) tách biệt quyền Xem và Sửa kèm nhật ký kiểm toán SystemAuditLogs, và thiết kế trực quan các màn hình giao diện (Web khách hàng, giao diện di động khách hàng dạng mẫu HTML và cổng quản trị Showroom).")

    add_h3(doc, "2.1.6. Xác định yêu cầu chức năng", "sec_2_1_6")
    add_table(doc, ["Mã nhóm", "Khối chức năng", "Danh sách chức năng chi tiết phải đáp ứng"], [
        ["FR-01", "Showroom & Thương mại (Khách hàng)", "Hiển thị 8 dòng xe EV/Hybrid/Petrol; tìm kiếm, lọc sẵn VIN, lưu yêu thích, sắp xếp Auto-Priority; cấu hình màu/nội thất/gói Tech; tính lăn bánh TP.HCM/Hà Nội/Tỉnh; in Báo giá A4; so sánh 3 xe; biểu đồ TCO 5 năm & lịch trả góp."],
        ["FR-02", "Giao dịch Trực tuyến & Hậu mãi Khách hàng", "Đăng ký/đăng nhập tài khoản khách hàng; đặt lịch lái thử riêng tư cấp QR Pass (hỗ trợ cả khách vãng lai); đặt cọc khóa số VIN chống trùng; định giá Thu cũ Trade-In; đặt lịch bảo dưỡng 5S & tra cứu trạm sạc nhanh EV."],
        ["FR-03", "Tự động hóa Auto-Priority & AI Hỗ trợ", "Trợ lý AI tư vấn xe theo ngân sách dựa trên dữ liệu trực tiếp từ CSDL; tự động chấm điểm ưu tiên 0–100đ & phân tầng SLA (P1..P4); tự động phân công nhân sự (Auto-Dispatch); AI hỗ trợ quản trị sinh chỉ thị đề xuất chờ lãnh đạo phê duyệt."],
        ["FR-04", "Điều hành Doanh nghiệp DMS/ERP", "Executive BI Dashboard & xuất CSV; quản lý kho số khung VIN; phễu CRM xếp hạng ưu tiên & quét QR Check-in; phê duyệt Trade-In; quản lý hợp đồng & in HĐ A4; xưởng 5S đo Pin SoH %, nhập kho phụ tùng & điều khiển trụ sạc."],
        ["FR-05", "Nhân sự, Tài khoản & Phân quyền RBAC", "Chấm công vào/ra ca, bảng lương cộng hoa hồng tự động; cấp mới/đổi vai trò/khóa tài khoản nhân sự & Admin; ma trận RBAC 2 cấp 18×6 (Xem/Sửa); cấu hình tham số động; sao lưu JSON 28 bảng & xem SystemAuditLogs."],
    ], "Bảng 2.4: Tổng hợp Yêu cầu Chức năng theo 5 Khối nghiệp vụ", "tbl_fr", [0.75, 1.55, 4.0])

    add_h3(doc, "2.1.7. Xác định yêu cầu phi chức năng", "sec_2_1_7")
    add_table(doc, ["Tiêu chí", "Yêu cầu định lượng & Tiêu chuẩn thiết kế"], [
        ["Hiệu năng & Phản hồi", "Thời gian phản hồi tra cứu danh mục xe, tính giá lăn bánh và lọc kho số khung VIN nhanh chóng (< 1 giây), đáp ứng đặc tính hiệu năng của tiêu chuẩn chất lượng phần mềm ISO/IEC 25010 [17]."],
        ["Bảo mật & Dữ liệu cá nhân", "Tuân thủ nguyên tắc bảo đảm an toàn thông tin của Luật Giao dịch điện tử 20/2023/QH15 [4] và Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân [5]; phân quyền theo vai trò RBAC [15] tách rõ Quyền Xem (CanView) và Quyền Sửa (CanEdit), ẩn giá vốn nhập xe với Sales và ghi vết toàn bộ thao tác vào SystemAuditLogs."],
        ["Toàn vẹn & Chống trùng", "Áp dụng ràng buộc toàn vẹn quan hệ [10] và cơ chế khóa đồng thời sao cho không bao giờ xảy ra tình trạng 2 đơn đặt cọc cùng giữ chung 1 số khung VIN."],
        ["Khả dụng & Giao diện", "Thiết kế giao diện trực quan theo 10 quy tắc vàng UI/UX [16], hiển thị rõ ràng trên cả màn hình máy tính Showroom lẫn thiết bị di động (minh họa qua bộ giao diện mẫu HTML ở Chương 2.5), đạt chuẩn chất lượng ISO/IEC 25010 [17]."],
    ], "Bảng 2.5: Tổng hợp Yêu cầu Phi chức năng của hệ thống", "tbl_nfr", [1.5, 4.8])

    add_h3(doc, "2.1.8. Xác định các quy tắc nghiệp vụ (Business Rules, Auto-Priority & RBAC)", "sec_2_1_8")
    add_para(doc, "Hệ thống thực thi nghiêm ngặt tám quy tắc nghiệp vụ cốt lõi (QT1 – QT8) gắn chặt với quy định pháp luật hiện hành của Việt Nam, đi kèm chi tiết 6 luật tự động (Bảng 2.6), 4 chỉ thị AI quản trị (Bảng 2.7) và ma trận phân quyền 6 vai trò (Bảng 2.8):", citations=[1, 2, 3, 6, 15])
    add_para(doc, "Ô tô điện chạy pin hưởng 0% lệ phí trước bạ lần đầu đến hết 28/02/2027 (Nghị định 51/2025/NĐ-CP [1]); xe Hybrid và xe xăng áp 10% tại TP.HCM/các tỉnh hoặc 12% tại Hà Nội (Nghị định 10/2022/NĐ-CP [2]); lệ phí cấp biển số Khu vực I (Hà Nội và TP.HCM) là 20 triệu đồng (Thông tư 60/2023/TT-BTC [3]).", "QT1 — Quy tắc Thuế trước bạ và Biển số: ", bullet=True, citations=[1, 2, 3])
    add_para(doc, "Mỗi chiếc xe vật lý định danh duy nhất bằng số khung VinNumber; tiền đặt cọc giữ xe cố định 5% tổng giá lăn bánh; không cho phép hai đơn hàng giữ trùng 1 số VIN (kiểm soát bằng RowVersion) và ưu tiên xuất xe nhập sớm nhất (FIFO) có Pin SoH 100%.", "QT2 — Quy tắc Khóa số khung VIN và FIFO: ", bullet=True)
    add_para(doc, "Khách hàng phân 3 hạng thẻ Silver (<5.000 điểm), Gold (5.000–14.999 điểm) và Platinum (≥15.000 điểm); mỗi đơn đặt cọc thành công tự cộng +2.500 điểm và gọi thủ tục sp_UpgradeCustomerVipTier.", "QT3 — Quy tắc Tích điểm và Nâng hạng VIP: ", bullet=True)
    add_para(doc, "Lịch hẹn lái thử phải lớn hơn thời điểm hiện tại, yêu cầu SĐT hợp lệ 10 chữ số, tự sinh mã QR Pass duy nhất và hỗ trợ cả khách vãng lai (CustomerId cho phép NULL trên SalesLeads).", "QT4 — Quy tắc Đặt lịch Lái thử QR và Tiếp nhận Lead: ", bullet=True)
    add_para(doc, "Mọi cơ hội bán hàng, đơn cọc và lệnh xưởng đều được chấm điểm Auto-Priority (0–100đ) phân tầng P1 (15 phút), P2 (45 phút), P3 (120 phút), P4 và tự gán cho nhân sự ít tải nhất; tác vụ quá hạn SLA tự chuyển Escalated (chi tiết tại Bảng 2.6).", "QT5 — Quy tắc Auto-Priority và Cam kết SLA: ", bullet=True)
    add_para(doc, "Đơn giá phụ tùng xuất cho lệnh xưởng 5S được lưu cố định tại cột UnitPriceSnapshot để không bị sai lệch khi đổi bảng giá; số lượng xuất không vượt quá StockQuantity và tự sinh cảnh báo nhập kho AI-OPS-02 khi chạm ngưỡng tối thiểu.", "QT6 — Quy tắc Xưởng dịch vụ 5S và Phụ tùng: ", bullet=True)
    add_para(doc, "AI hỗ trợ tư vấn và AI quản trị (4 chỉ thị tại Bảng 2.7, phù hợp Quyết định 127/QĐ-TTg [6]) truy xuất dữ liệu trực tiếp từ 28 bảng CSDL; mọi chỉ thị thay đổi dữ liệu bắt buộc có lãnh đạo quyền CanEdit phê duyệt trước khi thực thi.", "QT7 — Quy tắc An toàn AI Hỗ trợ Quản trị: ", bullet=True, citations=[6])
    add_para(doc, "Mỗi nhân sự thuộc đúng 1 chức danh trong 6 vai trò (Bảng 2.8) tuân thủ ma trận RBAC 18×6 [15]; tự ẩn cột Giá vốn (CostPrice) đối với vai trò Sales; cấm khóa tài khoản ADMIN cuối cùng đang hoạt động và ghi vết mọi thao tác quan trọng vào SystemAuditLogs.", "QT8 — Quy tắc Phân quyền RBAC 2 cấp và Kiểm toán: ", bullet=True, citations=[15])

    add_table(doc, ["Mã Luật", "Tên Quy tắc Tự động", "Điều kiện Kích hoạt", "Điểm cộng", "SLA", "Vai trò nhận"], [
        ["RULE-VIP-PLATINUM", "Ưu tiên Tuyệt đối Khách Platinum & Đơn > 2.5 Tỷ", "VipTier == Platinum OR Budget >= 2.5B", "+30đ", "15p", "DIRECTOR"],
        ["RULE-VIN-DEPOSIT", "Khóa VIN & Đẩy P1 khi Khách Đặt cọc Online", "Order.Status == Deposited", "+28đ", "15p", "SALES"],
        ["RULE-FIFO-VIN", "Đề xuất Số khung VIN Nhập kho Sớm nhất (FIFO)", "Inventory IN (Display, InStock)", "+20đ", "60p", "SALES"],
        ["RULE-QR-TESTDRIVE", "Điều phối Xe Lái thử & Sales trước 2 giờ", "TestDrive.ScheduledAt <= +120p", "+24đ", "20p", "SALES"],
        ["RULE-EV-BATTERY", "Ưu tiên Kỹ sư Pin khi SoH < 95% / Sạc bảo trì", "BatterySoH < 95 OR Charger=Maint", "+26đ", "30p", "SERVICE_ENG"],
        ["RULE-AUTO-RESTOCK", "Cảnh báo & Nhập kho Tự động khi Phụ tùng thấp", "StockQuantity <= LowStockThreshold", "+22đ", "45p", "SERVICE_ENG"],
    ], "Bảng 2.6: Đặc tả 6 Luật Nghiệp vụ Auto-Ưu tiên và Phân bổ SLA", "tbl_rules", [1.15, 1.8, 1.55, 0.55, 0.45, 0.8], compact=True)

    add_table(doc, ["Mã Chỉ thị", "Lĩnh vực", "ActionType", "Hành động Tự động khi Lãnh đạo bấm 1 Chạm", "Tác động ước tính"], [
        ["AI-OPS-01", "CRM_SLA", "AUTO_DISPATCH_VIP", "Đẩy hồ sơ VIP P1 lên đỉnh hàng đợi SLA 15p & gán Giám đốc Showroom", "~6.01 Tỷ VNĐ"],
        ["AI-OPS-02", "AfterSales", "AUTO_RESTOCK_PARTS", "Tự động nhập bổ sung +15 đơn vị cho mọi phụ tùng thiếu & đóng cảnh báo", "~320 Triệu VNĐ"],
        ["AI-OPS-03", "Inventory", "PROMOTE_AGING_VIN", "Gắn nhãn ưu tiên Flagship biên lợi nhuận cao & phát hành mã EXECUTIVEVIP80", "~950 Triệu VNĐ"],
        ["AI-OPS-04", "StaffKPI", "REBALANCE_WORKLOAD", "Chia đều toàn bộ tác vụ SLA đang mở cho đội ngũ Sales/Director", "~450 Triệu VNĐ"],
    ], "Bảng 2.7: Danh mục 4 Chỉ thị Nghiệp vụ AI Hỗ trợ Quản trị", "tbl_ai_ops", [0.8, 0.85, 1.35, 2.35, 0.95], compact=True)

    add_table(doc, ["Chức danh (RoleCode)", "Phân hệ Xem", "Phân hệ Sửa", "Phạm vi Chỉnh sửa (CanEdit)", "Phạm vi Chỉ xem (Read-Only)"], [
        ["CEO / Super Admin (ADMIN)", "18 / 18", "18 / 18", "Toàn bộ 18 phân hệ, quản lý Tài khoản Nhân sự, chỉnh RBAC & AI Key", "Không giới hạn"],
        ["Giám đốc Showroom (DIRECTOR)", "18 / 18", "16 / 18", "BI, Kho VIN, CRM, Hợp đồng, Phê duyệt Thực thi AI Ops", "Tài khoản Nhân sự, Ma trận RBAC"],
        ["Chuyên viên Sales (SALES)", "11 / 18", "5 / 18", "CRM, Lái thử QR, Hợp đồng, Thu cũ, Khách hàng VIP", "Kho VIN (ẩn Giá vốn), BI, Auto-Queue, Khuyến mãi"],
        ["Kỹ sư Xưởng 5S (SERVICE_ENG)", "6 / 18", "3 / 18", "Lệnh Xưởng 5S & Pin SoH, Kho Phụ tùng, Trạm Sạc 350kW", "Kho VIN (ẩn Giá vốn), BI, Auto-Queue"],
        ["Tài chính & HR (FINANCE_HR)", "7 / 18", "3 / 18", "Hợp đồng, Bảng lương Hoa hồng & Chấm công, Báo cáo CSV", "BI, Auto-Queue, Tài khoản Nhân sự, Khách VIP"],
        ["Marketing & AI (MARKETING)", "7 / 18", "3 / 18", "Khuyến mãi/Voucher, Nhật ký AI Copilot, Phễu CRM", "BI, Auto-Queue, Danh mục Xe, Khách VIP"],
    ], "Bảng 2.8: Ma trận Phân quyền 6 Vai trò Nhân sự và Admin (Tách biệt Quyền Xem và Sửa)", "tbl_rbac6", [1.4, 0.7, 0.7, 1.95, 1.55], compact=True)


def build_ch2_2(doc, part: str = "full"):
    add_h2(doc, "2.2. Phân tích và thiết kế hệ thống theo hướng cấu trúc", "sec_2_2", page_break_before=True)

    add_h3(doc, "2.2.1. Sơ đồ phân cấp chức năng (BFD)", "sec_2_2_1")
    add_para(doc, "Từ yêu cầu chức năng tại Mục 2.1.6, toàn bộ Hệ thống Quản lý Showroom Ô tô Điện và Xăng được phân rã thành 5 khối chức năng lớn (Showroom & Sản phẩm, Kinh doanh & CRM SLA, Hậu mãi 5S & Sạc EV, AI & Auto-Ưu tiên, Quản trị HR & RBAC) với 25 chức năng lá cụ thể như trình bày tại Hình 2.2.", citations=[7, 8])
    add_figure(doc, "fig_01_org_and_bfd.png",
               "Hình 2.2: Sơ đồ Phân cấp Chức năng (BFD) và Cơ cấu Phòng ban Showroom",
               "Tác giả thiết kế theo Giáo trình PTTKHTTT — PTIT", "fig_bfd", width_inches=6.15, cite_ref=8)

    add_h3(doc, "2.2.2. Sơ đồ luồng dữ liệu (DFD)", "sec_2_2_2")

    add_h4(doc, "2.2.2.1. Sơ đồ luồng dữ liệu mức ngữ cảnh (Context Diagram)", "sec_2_2_2_1")
    add_para(doc, "Sơ đồ mức ngữ cảnh (Hình 2.3) xác định ranh giới duy nhất của Hệ thống Quản lý Showroom Ô tô Điện và Xăng (Tiến trình 0) và toàn bộ các dòng thông tin trao đổi hai chiều với 4 nhóm tác nhân ngoài: Khách hàng, Chuyên viên Sales & Marketing, Ban Giám đốc (CEO/Giám đốc Showroom) và Kỹ sư Xưởng 5S & Tài chính – Nhân sự.")
    add_figure(doc, "fig_dfd_context.png",
               "Hình 2.3: Sơ đồ Luồng dữ liệu Mức Ngữ cảnh (DFD Context Diagram)",
               "Tác giả thiết kế cho Hệ thống Quản lý Showroom Ô tô Điện và Xăng", "fig_dfd_ctx", width_inches=6.15, cite_ref=8)

    add_h4(doc, "2.2.2.2. Sơ đồ luồng dữ liệu mức 0 (DFD Level 0)", "sec_2_2_2_2")
    add_para(doc, "Phân rã Tiến trình 0 thành 5 tiến trình nghiệp vụ cốt lõi (1.0 đến 5.0) tương ứng 1-1 với 5 nhánh của sơ đồ BFD, trao đổi dữ liệu hai chiều với 5 kho dữ liệu (D1 đến D5 đại diện cho 28 bảng CSDL) bảo đảm cân bằng luồng dữ liệu so với mức ngữ cảnh (Hình 2.4).")
    add_figure(doc, "fig_dfd_level0.png",
               "Hình 2.4: Sơ đồ Luồng dữ liệu Mức 0 (DFD Level 0 — 5 Tiến trình và 5 Kho dữ liệu)",
               "Tác giả phân rã cân bằng luồng dữ liệu từ Hình 2.3", "fig_dfd_l0", width_inches=6.15, cite_ref=8)

    add_h4(doc, "2.2.2.3. Sơ đồ luồng dữ liệu mức 1 (DFD Level 1 — Phân rã đầy đủ 5/5 Tiến trình)", "sec_2_2_2_3")
    add_para(doc, "Nhằm đảm bảo độ phủ toàn diện và kiểm chứng cân bằng luồng dữ liệu cho mọi nhánh nghiệp vụ, cả năm tiến trình của DFD Mức 0 đều được phân rã chi tiết ở Mức 1 qua bốn sơ đồ tương ứng: Tiến trình 1.0 (Danh mục Xe, Cấu hình Bespoke và Kho số khung VIN tại Hình 2.5), Tiến trình 2.0 và 3.0 (Bán hàng/Khóa VIN và Auto-Priority/AI Quản trị tại Hình 2.6), Tiến trình 4.0 (Xưởng Dịch vụ 5S, Phụ tùng Pin EV và Trạm Sạc 350kW tại Hình 2.7), và Tiến trình 5.0 (Nhân sự, Chấm công/Hoa hồng, Phân quyền RBAC 18×6 và Audit Logs tại Hình 2.8).")
    add_figure(doc, "fig_dfd_l1_p1.png",
               "Hình 2.5: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 1.0 (Danh mục Xe và Kho VIN)",
               "Tác giả phân rã từ Tiến trình 1.0 của DFD Mức 0", "fig_dfd_l1_p1", width_inches=6.15, cite_ref=8)
    add_figure(doc, "fig_dfd_level1.png",
               "Hình 2.6: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 2.0 và 3.0 (Bán hàng/VIN và Auto-Priority)",
               "Tác giả phân rã từ Tiến trình 2.0 và 3.0 của DFD Mức 0", "fig_dfd_l1", width_inches=6.15, cite_ref=8)
    add_figure(doc, "fig_dfd_l1_p4.png",
               "Hình 2.7: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 4.0 (Xưởng Dịch vụ 5S và Trạm Sạc EV)",
               "Tác giả phân rã từ Tiến trình 4.0 của DFD Mức 0", "fig_dfd_l1_p4", width_inches=6.15, cite_ref=8)
    add_figure(doc, "fig_dfd_l1_p5.png",
               "Hình 2.8: Sơ đồ Luồng dữ liệu Mức 1 — Phân rã Tiến trình 5.0 (Nhân sự, Lương và RBAC 18×6)",
               "Tác giả phân rã từ Tiến trình 5.0 của DFD Mức 0", "fig_dfd_l1_p5", width_inches=6.15, cite_ref=8)

    if part == "a":
        return

    add_h3(doc, "2.2.3. Sơ đồ thực thể – liên kết (ERD Toàn bộ 28 Thực thể)", "sec_2_2_3")

    add_h4(doc, "2.2.3.1. Xác định các thực thể và thuộc tính", "sec_2_2_3_1")
    add_para(doc, "Dựa trên 6 biểu mẫu nghiệp vụ và các luồng dữ liệu tại DFD Mức 0/1, hệ thống xác định đầy đủ 28 kiểu thực thể được tổ chức thành 5 phân hệ rõ ràng theo chuẩn thiết kế CSDL (Bảng 2.9).", citations=[9, 10])
    add_table(doc, ["Phân hệ", "Số bảng", "Danh sách thực thể & Thuộc tính khóa định danh (PK)"], [
        ["1. Tổ chức, Nhân sự, RBAC & Kiểm toán", "8 bảng", "Showrooms (ShowroomId), Departments (DepartmentId), Roles (RoleId), Features (FeatureId), RolePermissions (RoleId, FeatureId), Employees (EmployeeId), Attendances (AttendanceId), SystemAuditLogs (AuditId)"],
        ["2. Danh mục Xe, Cấu hình & Kho VIN", "5 bảng", "Brands (BrandId), VehicleCategories (CategoryId), VehicleModels (ModelId), VehicleTrimsAndColors (TrimOptionId), VehicleInventory (InventoryId / VinNumber)"],
        ["3. Khách hàng, CRM, QR, Thu cũ & Hợp đồng", "6 bảng", "Customers (CustomerId), SalesLeads (LeadId), TestDriveBookings (BookingId), TradeInRequests (TradeInId), Promotions (PromotionId), VehicleOrders (OrderId)"],
        ["4. Xưởng 5S, Phụ tùng & Trạm Sạc 350kW", "4 bảng", "ChargingStations (StationId), PartsInventory (PartId), ServiceAppointments (ServiceId), ServiceOrderParts (ServiceId, PartId)"],
        ["5. Auto-Ưu tiên, AI Hỗ trợ & Tham số", "5 bảng", "AutomationRules (RuleId), PriorityWorkQueue (WorkItemId), AiManagementInsights (InsightId), AiConversations (ConversationId), SystemSettings (SettingKey)"],
    ], "Bảng 2.9: Tổng hợp 28 Thực thể dữ liệu và phân nhóm nghiệp vụ", "tbl_ent28", [1.55, 0.75, 4.0], compact=True)

    add_h4(doc, "2.2.3.2. Xác định các mối liên kết giữa các thực thể", "sec_2_2_3_2")
    add_table(doc, ["Thực thể nguồn (1)", "Mối liên kết", "Thực thể đích (N)", "Bản số", "Ý nghĩa ràng buộc nghiệp vụ"], [
        ["Showrooms / Depts / Roles", "Trực thuộc / Giữ chức", "Employees", "1 — N", "Mỗi nhân sự thuộc 1 Showroom, 1 Phòng ban và 1 Vai trò xác định"],
        ["Roles ↔ Features", "Phân quyền 2 cấp", "RolePermissions", "N — N", "Phân rã N-N thành bảng kết hợp lưu CanView & CanEdit (18×6)"],
        ["Brands / VehicleCategories", "Phân loại dòng xe", "VehicleModels", "1 — N", "Mỗi mẫu xe thuộc 1 Thương hiệu và 1 Phân khúc cụ thể"],
        ["VehicleModels", "Có tùy chọn / Có VIN", "TrimsAndColors / Inventory", "1 — N", "1 mẫu xe có nhiều màu sơn/nội thất và nhiều xe vật lý theo số VIN"],
        ["Customers", "Tạo giao dịch", "Leads / TestDrives / TradeIns / Orders", "1 — N", "1 khách hàng có thể đặt nhiều lịch lái thử, thu cũ và hợp đồng mua xe"],
        ["VehicleInventory (VIN)", "Gắn vào hợp đồng", "VehicleOrders", "1 — N", "Mỗi hợp đồng gắn đúng 1 số khung VIN; khóa RowVersion chống đặt trùng"],
        ["Employees", "Phụ trách / Tự gán", "Leads / Orders / PriorityWorkQueue", "1 — N", "Theo dõi tải SLA, doanh số và tính hoa hồng bán xe tự động"],
        ["ServiceAppointments ↔ Parts", "Xuất vật tư 5S", "ServiceOrderParts", "N — N", "1 lệnh xưởng dùng nhiều phụ tùng, lưu giá tại thời điểm xuất kho"],
    ], "Bảng 2.10: Danh mục các Mối liên kết (Relationships) trọng tâm giữa các thực thể", "tbl_rels", [1.35, 1.05, 1.35, 0.55, 2.0], compact=True)

    add_h4(doc, "2.2.3.3. Xây dựng sơ đồ thực thể – liên kết (ERD Mức Quan niệm — 28 Thực thể)", "sec_2_2_3_3")
    add_para(doc, "Hình 2.9 trình bày Sơ đồ Thực thể – Liên kết ở mức quan niệm (Conceptual ERD) bao quát toàn bộ 28 kiểu thực thể được phân nhóm đồng bộ theo 5 phân hệ tại Bảng 2.9, chỉ rõ khóa định danh, các thuộc tính nghiệp vụ cốt lõi, hai thực thể kết hợp phân rã quan hệ N–N (RolePermissions và ServiceOrderParts) cùng bản số liên kết (1–N). Sau bước chuyển đổi sang mô hình quan hệ và chứng minh chuẩn hóa 3NF tại Mục 2.4.1–2.4.2, sơ đồ này được cụ thể hóa thành Lược đồ Cơ sở dữ liệu Vật lý đầy đủ kiểu dữ liệu SQL và chuẩn Crow's Foot tại Mục 2.4.3 (Hình 2.20, trình bày khổ ngang A4) và lưu đồng bộ trong file gốc Draw.io tại docs/diagrams/01_ERD_Full_Web_Management_28_Tables.drawio.", citations=[9, 10])
    add_figure(doc, "fig_erd_conceptual_28.png",
               "Hình 2.9: Sơ đồ Thực thể – Liên kết (ERD Mức Quan niệm) Toàn bộ 28 Thực thể Hệ thống",
               "Tác giả thiết kế mức quan niệm theo Học liệu Cơ sở Dữ liệu ĐH Bách Khoa Hà Nội", "fig_erd28_concept", width_inches=5.85, cite_ref=10, page_break_before=True)


def build_ch2_3(doc, part: str = "full"):
    add_h2(doc, "2.3. Phân tích và thiết kế hệ thống theo hướng đối tượng", "sec_2_3", page_break_before=True)

    add_h3(doc, "2.3.1. Biểu đồ ca sử dụng (Use Case Diagram)", "sec_2_3_1")

    add_h4(doc, "2.3.1.1. Xác định các tác nhân (Actors)", "sec_2_3_1_1")
    add_table(doc, ["STT", "Tác nhân (Actor)", "Loại", "Vai trò & Phạm vi tương tác chính"], [
        ["1", "Khách hàng Vãng lai", "Chính", "Xem 8 dòng xe, tìm kiếm/lọc, so sánh 3 xe, tính TCO 5 năm, in Báo giá A4, đặt lịch lái thử QR không cần đăng nhập, hỏi đáp AI tư vấn."],
        ["2", "Khách hàng Thành viên VIP", "Chính", "Kế thừa Khách vãng lai + đặt cọc khóa số VIN, quản lý hồ sơ xe cá nhân, gửi yêu cầu Trade-In, đặt lịch bảo dưỡng 5S và tra cứu trạm sạc EV."],
        ["3", "Chuyên viên Tư vấn (Sales)", "Chính", "Xử lý Hàng đợi SLA, cập nhật CRM, quét QR Check-in, duyệt Trade-In, lập & in Hợp đồng A4; xem Kho VIN ở chế độ Chỉ xem (ẩn giá vốn)."],
        ["4", "Kỹ sư Xưởng 5S & Pin EV", "Chính", "Cập nhật lệnh bảo dưỡng 5S, ghi nhận chỉ số Pin SoH %, nhập bổ sung kho phụ tùng và điều phối trạng thái trạm sạc nhanh EV 350kW."],
        ["5", "Tài chính & Nhân sự", "Chính", "Theo dõi công nợ/giải ngân trả góp, xuất báo cáo doanh thu, chấm công vào/ra ca và tổng hợp bảng lương cộng hoa hồng bán xe."],
        ["6", "Marketing & AI", "Chính", "Phát hành/tắt bật mã khuyến mãi, phân tích nhật ký câu hỏi AI tư vấn theo nhóm nhu cầu và theo dõi tỷ lệ chuyển đổi khách hàng."],
        ["7", "Giám đốc Showroom", "Chính", "Điều hành 16/18 phân hệ kinh doanh/kho/xưởng, phê duyệt và kích hoạt các chỉ thị AI hỗ trợ quản trị (AI Executive Directives)."],
        ["8", "CEO / Super Admin & Bộ máy Auto-Priority", "Chính / Hệ thống", "Toàn quyền 18/18 phân hệ (Xem & Sửa), quản lý tài khoản nhân sự, chỉnh Ma trận RBAC 18×6, giám sát Audit Logs; Bộ máy tự động chấm điểm SLA."],
    ], "Bảng 2.11: Danh mục 8 Tác nhân (Actors) tương tác với hệ thống", "tbl_actors", [0.4, 1.45, 0.75, 3.7], compact=True)

    add_h4(doc, "2.3.1.2. Xác định các ca sử dụng", "sec_2_3_1_2")
    add_para(doc, "Từ yêu cầu chức năng tại Mục 2.1.6 và danh sách 8 tác nhân tại Bảng 2.11, hệ thống xác định 8 cụm ca sử dụng tổng quát (UC01 → UC08) và phân rã thành 12 ca sử dụng trọng tâm thuộc 3 phân hệ, tổng hợp chi tiết tại Bảng 2.12.", citations=[8, 14])
    add_table(doc, ["Mã UC", "Tên Ca sử dụng (Phân hệ A)", "Tác nhân", "Mã UC", "Tên Ca sử dụng (Phân hệ B & C)", "Tác nhân"], [
        ["UC-A1", "Tra cứu 8 xe & TCO 5 năm", "Khách/VIP", "UC-B1", "Chạy Auto-Priority & Auto-Dispatch", "BGĐ / Máy"],
        ["UC-A2", "So sánh 3 xe & Trả góp", "Khách/VIP", "UC-B2", "Phê duyệt & Thực thi Chỉ thị AI", "CEO / GĐ"],
        ["UC-A3", "Cấu hình xe & Báo giá A4", "Khách/VIP", "UC-C1", "Quản lý Kho VIN (ẩn Giá vốn)", "GĐ / Sales"],
        ["UC-A4", "Đặt cọc khóa số khung VIN", "Khách VIP", "UC-C2", "Quản lý Hợp đồng & Hoa hồng", "Sales / HR"],
        ["UC-A5", "Đặt lịch lái thử QR Pass", "Khách/VIP", "UC-C3", "Xưởng 5S, Pin SoH & Sạc 350kW", "Kỹ sư 5S"],
        ["UC-A6", "Thu cũ Trade-In & Xưởng 5S", "Khách VIP", "UC-C4", "Quản trị Nhân sự & RBAC 18×6", "Super Admin"],
    ], "Bảng 2.12: Danh mục 12 Ca sử dụng trọng tâm của Hệ thống Quản lý Showroom", "tbl_uc_list", [0.58, 1.65, 0.85, 0.58, 1.70, 0.84], compact=True)

    add_h4(doc, "2.3.1.3. Biểu đồ Use Case tổng quát", "sec_2_3_1_3")
    add_para(doc, "Biểu đồ Use Case tổng quát (Hình 2.10) trình bày trực quan ranh giới Hệ thống Quản lý Showroom Ô tô Điện và Xăng cùng sự tương tác giữa 8 tác nhân (biểu tượng hình người) với 8 cụm ca sử dụng tổng quát (biểu tượng hình bầu dục) theo đúng chuẩn OMG UML [8, 14].", citations=[8, 14])
    add_figure(doc, "fig_02_usecase_and_dfd.png",
               "Hình 2.10: Biểu đồ Ca sử dụng Tổng quát (Use Case Diagram — 8 Tác nhân và 8 Cụm UC)",
               "Tác giả thiết kế theo Giáo trình PTIT & Tài liệu UML Viblo Việt Nam", "fig_uc_gen", width_inches=6.15, cite_ref=14)

    add_h4(doc, "2.3.1.4. Biểu đồ Use Case chi tiết", "sec_2_3_1_4")
    add_para(doc, "Hình 2.11 phân rã chi tiết 3 phân hệ lớn (A: Showroom & Khách hàng, B: Auto-Priority & AI Hỗ trợ Quản trị, C: DMS, Xưởng 5S & RBAC 18×6), chỉ rõ các quan hệ bắt buộc <<include>> và mở rộng tùy chọn <<extend>>.")
    add_figure(doc, "fig_uc_detail.png",
               "Hình 2.11: Biểu đồ Ca sử dụng Chi tiết 3 Phân hệ (<<include>> và <<extend>>)",
               "Tác giả phân rã chi tiết từ Biểu đồ Use Case Tổng quát", "fig_uc_det", width_inches=6.15, cite_ref=14)

    add_h4(doc, "2.3.1.5. Đặc tả chi tiết 12 ca sử dụng trọng tâm", "sec_2_3_1_5")
    add_para(doc, "Nhằm đặc tả đầy đủ luồng nghiệp vụ cho cả 3 phân hệ và đảm bảo mỗi bảng hiển thị trọn vẹn trên một trang giấy, 12 ca sử dụng cốt lõi được chia thành hai bảng tương ứng: Bảng 2.13 đặc tả 6 ca sử dụng Khối Khách hàng và Bán hàng (UC-A1 – UC-A6) và Bảng 2.14 đặc tả 6 ca sử dụng Khối Vận hành, AI Quản trị và Phân quyền (UC-B1 – UC-C4).")
    add_table(doc, ["Mã UC", "Tên Ca sử dụng & Tác nhân", "Tiền điều kiện", "Luồng sự kiện chính & Ngoại lệ", "Hậu điều kiện"], [
        ["UC-A1", "Tra cứu 8 Dòng xe & Tính TCO 5 năm\n(Khách vãng lai / VIP)", "Danh mục 8 dòng xe EV/Hybrid/Xăng đã sẵn sàng.", "1. Khách chọn bộ lọc nhiên liệu (EV/Hybrid/Xăng) hoặc bật sắp xếp Auto-Priority.\n2. Nhập quãng đường di chuyển/năm để so sánh TCO 5 năm.\n3. Hệ thống tính tổng chi phí mua xe, trước bạ 0%/10%, nhiên liệu & bảo dưỡng.", "Hiển thị danh sách xe phù hợp kèm biểu đồ TCO 5 năm trực quan."],
        ["UC-A2", "So sánh 3 Xe & Mô phỏng Trả góp\n(Khách vãng lai / VIP)", "Chọn ít nhất 2 và tối đa 3 mẫu xe để so sánh.", "1. Khách chọn 3 mẫu xe đặt cạnh nhau trên 10 tiêu chí kỹ thuật.\n2. Chọn tỷ lệ trả trước (20%–50%) và kỳ hạn vay (36–84 tháng).\n3. Hệ thống xuất bảng gốc/lãi hàng tháng theo lãi suất tham chiếu.", "Khách nắm rõ chênh lệch thông số và số tiền trả góp hàng tháng."],
        ["UC-A3", "Cấu hình Xe & Xuất Báo giá A4\n(Khách vãng lai / VIP)", "Đã chọn 1 mẫu xe cần cấu hình chi tiết.", "1. Chọn màu sơn ngoại thất, nội thất, gói trang bị và tỉnh/thành đăng ký.\n2. Chọn số khung VIN đề xuất theo FIFO & Pin SoH 100%.\n3. Hệ thống tính lệ phí trước bạ (0% EV / 10–12% xăng) + biển số và xuất Báo giá A4.", "Hiển thị mẫu Phiếu Báo Giá Lăn Bánh A4 chính xác theo khu vực."],
        ["UC-A4", "Đặt cọc Khóa số khung VIN\n(Khách hàng thành viên VIP)", "Khách đã đăng nhập; số VIN đang ở trạng thái sẵn kho.", "1. Chọn số VIN sẵn kho, chọn Trả thẳng/Trả góp, nhập mã ưu đãi.\n2. Xác nhận đặt cọc 5% tổng giá lăn bánh.\n3. Hệ thống khóa số VIN (Reserved), cộng +2.500 điểm VIP & đẩy tác vụ P1.\n*Ngoại lệ: VIN vừa bị đặt trùng -> thông báo và gợi ý VIN kế tiếp.", "Lưu đơn đặt cọc ORD-xxxx, khóa VIN và tạo tác vụ SLA 15 phút."],
        ["UC-A5", "Đặt lịch Lái thử QR Pass\n(Khách vãng lai / VIP)", "Đã chọn được mẫu xe và chi nhánh Showroom 5S.", "1. Nhập Họ tên, SĐT, thời gian mong muốn.\n2. Hệ thống tự chấm điểm Auto-Priority (0–100đ) & chọn Sales ít việc nhất.\n3. Sinh mã QR Pass duy nhất cho lịch hẹn.", "Khách nhận mã QR Pass + tên cố vấn; hệ thống quản trị nhận tác vụ SLA."],
        ["UC-A6", "Thu cũ Trade-In & Đặt lịch Xưởng 5S\n(Khách hàng thành viên VIP)", "Khách đã đăng nhập tài khoản thành viên.", "1. Nhập thông tin xe cũ (Hãng, Năm SX, ODO, Tình trạng) để nhận giá thu cũ đề xuất.\n2. Hoặc chọn biển số/VIN và hạng mục bảo dưỡng 5S/kiểm tra pin EV.\n3. Hệ thống tạo hồ sơ đẩy về bộ phận Kinh doanh hoặc Xưởng 5S.", "Lưu hồ sơ TradeInRequests / ServiceAppointments chờ thẩm định."],
    ], "Bảng 2.13: Đặc tả Chi tiết 6 Ca sử dụng Khối Khách hàng và Bán hàng (UC-A1 – UC-A6)", "tbl_uc_spec_1", [0.52, 1.25, 0.98, 2.45, 1.00], compact=True, page_break_before=True, ultra_compact=True)
    add_table(doc, ["Mã UC", "Tên Ca sử dụng & Tác nhân", "Tiền điều kiện", "Luồng sự kiện chính & Ngoại lệ", "Hậu điều kiện"], [
        ["UC-B1", "Chạy Auto-Ưu tiên SLA & Auto-Dispatch\n(CEO / Giám đốc / Bộ máy)", "Tồn tại các đơn hàng/lịch hẹn/lệnh xưởng đang mở.", "1. Quét toàn bộ giao dịch đang chờ qua 6 luật AutomationRules.\n2. Tính điểm 0–100, nâng tầng SLA (P1..P4) cho đơn sắp quá hạn.\n3. Cân bằng tải phân bổ công việc cho nhân sự đang ít việc nhất.", "Hàng đợi PriorityWorkQueue được sắp xếp chuẩn xác và ghi Audit Log."],
        ["UC-B2", "Phê duyệt & Thực thi Chỉ thị AI\n(CEO / Giám đốc Showroom)", "Hệ thống AI đã sinh đề xuất trong AiManagementInsights.", "1. Lãnh đạo xem 4 thẻ chỉ thị AI (khách VIP P1, vật tư thiếu, tồn kho, tải Sales).\n2. Bấm phê duyệt thực thi chỉ thị phù hợp.\n3. Hệ thống tự động cập nhật tồn kho vật tư/phân công SLA và ghi Audit Log.", "Đóng cảnh báo chỉ thị AI và lưu vết trách nhiệm người phê duyệt."],
        ["UC-C1", "Quản lý Kho số khung VIN\n(Giám đốc / Admin; Sales chỉ xem)", "Đăng nhập vai trò có quyền CanView/CanEdit trên Kho VIN.", "1. Xem danh sách 16 số khung VIN kèm trạng thái và chỉ số Pin SoH %.\n2. Admin/Giám đốc được thêm/sửa trạng thái VIN và xem giá vốn.\n*Ngoại lệ: Vai trò Sales truy cập -> chỉ được xem, ẩn hoàn toàn cột Giá vốn.", "Dữ liệu tồn kho VIN được cập nhật chính xác và bảo mật giá vốn."],
        ["UC-C2", "Quản lý Hợp đồng & In Hợp đồng A4\n(Sales / Giám đốc / Tài chính)", "Đăng nhập có quyền Chỉnh sửa (CanEdit) trên Hợp đồng.", "1. Chọn đơn đặt cọc -> cập nhật trạng thái bàn giao (Delivered).\n2. Tự động đổi trạng thái số khung VIN sang Sold & ghi nhận hoa hồng Sales.\n3. Xuất mẫu Hợp đồng Mua bán Xe khổ A4 có đủ điều khoản pháp lý.", "Cập nhật trạng thái hợp đồng và đồng bộ sang bảng lương hoa hồng."],
        ["UC-C3", "Điều hành Xưởng 5S, Pin EV & Trạm sạc\n(Kỹ sư Xưởng 5S)", "Đăng nhập vai trò SERVICE_ENG (CanEdit Xưởng/Sạc).", "1. Tiếp nhận lệnh bảo dưỡng, cập nhật chỉ số Pin SoH % và xuất phụ tùng.\n2. Khi phụ tùng chạm ngưỡng thấp -> tự động sinh cảnh báo nhập kho.\n3. Cập nhật trạng thái trụ sạc nhanh EV (Sẵn sàng / Đang sạc / Bảo trì).", "Hoàn tất lệnh bảo dưỡng, trừ kho phụ tùng và cập nhật tình trạng trụ sạc."],
        ["UC-C4", "Quản trị Tài khoản Nhân sự & RBAC 18×6\n(CEO / Super Admin)", "Đăng nhập vai trò Quản trị tối cao (ADMIN).", "1. Tạo mới/đổi chức danh/khóa tài khoản nhân sự và xem bảng lương hoa hồng.\n2. Cấu hình ô Ma trận RBAC 18×6 theo 3 mức: Không quyền / Chỉ xem / Xem+Sửa.\n*Ngoại lệ: Vai trò khác truy cập -> hệ thống từ chối và ghi cảnh báo.", "Lưu bảng Employees, RolePermissions và ghi vết SystemAuditLogs."],
    ], "Bảng 2.14: Đặc tả Chi tiết 6 Ca sử dụng Khối Vận hành, AI Quản trị và Phân quyền (UC-B1 – UC-C4)", "tbl_uc_spec_2", [0.52, 1.25, 0.98, 2.45, 1.00], compact=True, page_break_before=True, ultra_compact=True)

    if part == "a":
        return

    add_h3(doc, "2.3.2. Biểu đồ hoạt động (Activity Diagram) & Cơ chế Auto-Priority", "sec_2_3_2")
    add_para(doc, "Ba biểu đồ hoạt động theo làn trách nhiệm (Swimlanes) dưới đây mô tả trọn vẹn ba luồng nghiệp vụ trọng tâm của Showroom: (1) Đặt cọc khóa số khung VIN, kiểm tra RowVersion và xuất Hợp đồng A4 (Hình 2.12); (2) Đặt lịch lái thử QR Pass, chấm điểm Auto-Priority SLA và quét Check-in tại Showroom (Hình 2.13); (3) Tiếp nhận Xưởng 5S, chẩn đoán Pin SoH %, xuất phụ tùng và sinh cảnh báo AI-OPS-02 (Hình 2.14). Ngoài ra, Hình 2.15 tổng hợp sâu hơn công thức điểm Auto-Priority (0–100đ), 4 chỉ thị AI Quản trị và phân quyền RBAC 2 cấp.")
    add_figure(doc, "fig_activity_ops.png",
               "Hình 2.12: Biểu đồ Hoạt động 1 — Đặt cọc Khóa số VIN, Auto-Priority và Hợp đồng A4",
               "Tác giả thiết kế theo Tài liệu UML Tiếng Việt", "fig_act", width_inches=6.15, cite_ref=14)
    add_figure(doc, "fig_act_testdrive_sla.png",
               "Hình 2.13: Biểu đồ Hoạt động 2 — Đặt lịch Lái thử QR Pass, Auto-Priority và Check-in",
               "Tác giả thiết kế theo Tài liệu UML Tiếng Việt", "fig_act_td", width_inches=6.15, cite_ref=14)
    add_figure(doc, "fig_act_workshop_5s.png",
               "Hình 2.14: Biểu đồ Hoạt động 3 — Tiếp nhận Xưởng 5S, Đo Pin SoH % và Xuất Phụ tùng",
               "Tác giả thiết kế theo Tài liệu UML Tiếng Việt", "fig_act_5s", width_inches=6.15, cite_ref=14)
    add_figure(doc, "fig_04_autopriority_ai_rbac_flow.png",
               "Hình 2.15: Cơ chế Nghiệp vụ Auto-Ưu tiên (0–100đ), SLA, AI Hỗ trợ Quản trị và RBAC 2 Cấp",
               "Khớp 100% với Trang 2 của file Draw.io 01_ERD_Full_Web_Management_28_Tables.drawio", "fig_auto_logic", width_inches=6.15, cite_ref=15)

    add_h3(doc, "2.3.3. Biểu đồ tuần tự (Sequence Diagram)", "sec_2_3_3")
    add_para(doc, "Ba biểu đồ tuần tự theo mô hình 3 lớp (Tác nhân → Giao diện → Bộ điều khiển → Cơ sở dữ liệu 28 bảng) đặc tả chi tiết trình tự thông điệp theo trục thời gian cho ba kịch bản nghiệp vụ lõi: Đặt cọc khóa số khung VIN (Hình 2.16), Đặt lịch lái thử QR Pass và phân bổ Auto-Dispatch (Hình 2.17), và Tiếp nhận Xưởng 5S xuất phụ tùng kèm cảnh báo tồn kho (Hình 2.18) [8, 14].", citations=[8, 14])
    add_figure(doc, "fig_06_sequence_vin_sync.png",
               "Hình 2.16: Biểu đồ Tuần tự 1 — Đặt cọc Khóa số khung VIN",
               "Tác giả thiết kế theo Giáo trình PTTKHTTT PTIT & Tài liệu UML", "fig_seq", width_inches=6.15, cite_ref=14)
    add_figure(doc, "fig_seq_testdrive_qr.png",
               "Hình 2.17: Biểu đồ Tuần tự 2 — Đặt lịch Lái thử QR Pass và Phân bổ Auto-Dispatch",
               "Tác giả thiết kế theo Giáo trình PTTKHTTT PTIT & Tài liệu UML", "fig_seq_td", width_inches=6.15, cite_ref=14)
    add_figure(doc, "fig_seq_workshop_parts.png",
               "Hình 2.18: Biểu đồ Tuần tự 3 — Xưởng 5S, Xuất Phụ tùng và Cảnh báo Tồn kho",
               "Tác giả thiết kế theo Giáo trình PTTKHTTT PTIT & Tài liệu UML", "fig_seq_5s", width_inches=6.15, cite_ref=14)

    add_h3(doc, "2.3.4. Biểu đồ lớp (Class Diagram)", "sec_2_3_4")
    add_h4(doc, "2.3.4.1. Xác định các lớp", "sec_2_3_4_1")
    add_para(doc, "Dựa trên danh sách 28 thực thể tại Mục 2.2.3 và 12 ca sử dụng trọng tâm tại Mục 2.3.1, mô hình hướng đối tượng của hệ thống được tổ chức thành ba nhóm lớp tách biệt theo nguyên tắc kiến trúc phân tầng và chuẩn hóa 3NF [8, 14]: (1) Nhóm Lớp Thực thể (Entity Classes) đại diện cho dữ liệu nghiệp vụ cốt lõi, trong đó tách riêng lớp Role và Permission độc lập với lớp Employee để khử phụ thuộc bắc cầu về lương cơ bản và tỷ lệ hoa hồng (cùng các lớp VehicleModel, VehicleInventory, VehicleOrder, Customer và ServiceAppointment); (2) Nhóm Lớp Dịch vụ Nghiệp vụ gồm AutonomousOpsService (xử lý Auto-Priority SLA và RBAC) và AiAdvisorService (xử lý AI tư vấn và quản trị); (3) Nhóm Lớp Truy xuất Dữ liệu là ShowroomDataContext quản lý trọn bộ 28 tập thực thể, giao dịch ACID, 2 Views và 1 Stored Procedure.", citations=[8, 14])

    add_h4(doc, "2.3.4.2. Xác định thuộc tính và phương thức của các lớp", "sec_2_3_4_2")
    add_para(doc, "Bảng 2.15 đặc tả chi tiết nhóm thuộc tính riêng tư (- private) và các phương thức xử lý công khai (+ public) của các lớp cốt lõi trong hệ thống.")
    add_table(doc, ["Tên Lớp (Class)", "Nhóm lớp", "Thuộc tính trọng tâm (- private)", "Phương thức nghiệp vụ chính (+ public)"], [
        ["VehicleModel", "Lớp Thực thể", "ModelId, ModelCode, Name, FuelType, BasePrice, BatteryKwh, RangeKm", "GetAvailableVins(), CalcTco5Years(km), GetFifoPreferredVin()"],
        ["VehicleInventory", "Lớp Thực thể", "InventoryId, VinNumber (UQ), CostPrice, SellingPrice, BatterySoHPercent, Status, ArrivedDate", "ReserveVin(), MarkSold(), IsLowBatterySoH()"],
        ["VehicleOrder & Customer", "Lớp Thực thể", "OrderCode, TotalOnRoadPrice, DepositAmount, RowVersion, CustomerCode, VipTier, LoyaltyPoints", "CalcOnRoadPrice(), CalcMonthlyLoan(), ValidateConcurrency(), UpgradeVipTier()"],
        ["Role & Permission", "Lớp Thực thể 3NF", "RoleId, Code, BaseMonthlySalary, CommissionRatePercent, Permissions (CanView/CanEdit)", "CanView(featureCode), CanEdit(featureCode)"],
        ["Employee", "Lớp Thực thể 3NF", "EmployeeId, EmployeeCode, Email, ShowroomId, DepartmentId, RoleId (FK), IsActive", "CalcMonthlyPayroll(), CheckInOut(), GetActiveSlaLoad()"],
        ["AutonomousOpsService", "Lớp Dịch vụ", "db (ShowroomDataContext), Rules (AutomationRules), Queue (PriorityWorkQueue)", "ComputePriorityScore(), SelectLeastLoadedStaff(), ExecuteAiDirective(), VerifyPermission()"],
        ["AiAdvisorService", "Lớp Dịch vụ AI", "db (ShowroomDataContext), Settings (SystemSettings), Chats (AiConversations)", "AdviseCustomer(), GenerateOpsInsights(), LogConversation()"],
        ["ServiceAppointment & DataContext", "Thực thể / Dữ liệu", "ServiceId, PlateOrVin, BatteryHealthSoH, Parts; 28 tập thực thể chuẩn 3NF", "AddPartSnapshot(), Complete5SOrder(), SaveChangesTransaction(), ExecUpgradeCustomerVipTier()"],
    ], "Bảng 2.15: Đặc tả các Lớp thực thể và Lớp xử lý nghiệp vụ cốt lõi", "tbl_classes", [1.35, 0.92, 1.98, 1.95], compact=True)

    add_h4(doc, "2.3.4.3. Xác định mối quan hệ giữa các lớp", "sec_2_3_4_3")
    add_para(doc, "Các lớp cốt lõi liên kết với nhau theo ba loại quan hệ chuẩn OMG UML (Kết hợp, Hợp thành và Phụ thuộc) [14], được tổng hợp đầy đủ kèm bội số tại Bảng 2.16.", citations=[14])
    add_table(doc, ["Lớp nguồn", "Loại quan hệ", "Lớp đích", "Bội số", "Ý nghĩa nghiệp vụ"], [
        ["Brand / Category", "Kết hợp", "VehicleModel", "1 — 0..*", "Một thương hiệu / phân khúc có nhiều mẫu xe"],
        ["VehicleModel", "Hợp thành", "VehicleTrimsAndColors", "1 — 1..*", "Mỗi mẫu xe sở hữu bộ màu sơn, nội thất Bespoke"],
        ["VehicleModel", "Kết hợp", "VehicleInventory", "1 — 0..*", "Một mẫu xe có nhiều chiếc vật lý theo số khung VIN"],
        ["VehicleInventory", "Kết hợp", "VehicleOrder", "1 — 0..1", "Mỗi số khung VIN gắn tối đa một hợp đồng chống đặt trùng"],
        ["Customer", "Kết hợp", "VehicleOrder / TestDrive / Service", "1 — 0..*", "Một khách hàng tạo nhiều giao dịch mua, lái thử, bảo dưỡng"],
        ["Role", "Hợp thành", "RolePermissions", "1 — 1..*", "Mỗi chức danh nắm giữ tập quyền Xem/Sửa trên 18 phân hệ"],
        ["Role", "Kết hợp", "Employee", "1 — 0..*", "Một chức danh gán cho nhiều nhân sự (tách chuẩn 3NF)"],
        ["Employee", "Kết hợp", "VehicleOrder / PriorityWorkQueue", "1 — 0..*", "Một nhân sự phụ trách nhiều đơn hàng và tác vụ SLA"],
        ["ServiceAppointment", "Hợp thành", "ServiceOrderParts", "1 — 0..*", "Một lệnh xưởng 5S chứa nhiều dòng phụ tùng xuất kho"],
        ["AutonomousOps / AiAdvisor", "Phụ thuộc", "ShowroomDataContext", "—", "Các lớp dịch vụ phụ thuộc tầng dữ liệu thực thi ACID"],
    ], "Bảng 2.16: Tổng hợp các Mối quan hệ và Bội số giữa các Lớp trong Biểu đồ Lớp", "tbl_class_rels", [1.38, 0.78, 1.45, 0.65, 1.94], compact=True)

    add_h4(doc, "2.3.4.4. Xây dựng biểu đồ lớp (Class Diagram)", "sec_2_3_4_4")
    add_para(doc, "Hình 2.19 tổng hợp toàn bộ cấu trúc tĩnh của các lớp, thuộc tính, phương thức và mối quan hệ có gắn bản số (1, 0..1, 0..*) của Hệ thống Quản lý Showroom Ô tô Điện và Xăng.")
    add_figure(doc, "fig_class_diagram.png",
               "Hình 2.19: Biểu đồ Lớp Chi tiết (UML Class Diagram) của Hệ thống Quản lý Showroom",
               "Tác giả thiết kế theo Giáo trình PTTKHTTT PTIT & Tài liệu UML", "fig_class", width_inches=6.15, cite_ref=14)
