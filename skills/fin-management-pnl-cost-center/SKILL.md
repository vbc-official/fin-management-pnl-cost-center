---
name: fin-management-pnl-cost-center
description: >-
  Kích hoạt khi: Ban giám đốc xem Báo cáo tài chính kế toán thấy có lãi chung nhưng không biết chi nhánh nào, dòng sản phẩm nào đang lãi hay lỗ. Chuyển đổi báo cáo tài chính thuế truyền thống thành hệ thống Báo cáo Kết quả kinh doanh quản trị (Management P&L) phân tách theo từng trung tâm lợi nhuận (Profit Center) và trung tâm chi phí (Cost Center) phục vụ điều hành. Đầu ra: Danh mục mã Trung tâm chi phí và Trung tâm lợi nhuận (Cost Center Chart).
---

# Thiết kế Báo cáo Lãi/Lỗ quản trị (Management P&L) theo trung tâm chi phí

> **Nhóm chuyên môn:** Tài chính Doanh nghiệp, Dòng tiền & Gọi vốn | **Repository:** `vbc-official/fin-management-pnl-cost-center`

## 1. Khi nào kích hoạt
- Ban giám đốc xem Báo cáo tài chính kế toán thấy có lãi chung nhưng không biết chi nhánh nào, dòng sản phẩm nào đang lãi hay lỗ.
- Cần phân bổ chi phí chung (Back-office, thuê trụ sở, IT, ban giám đốc) hợp lý về từng đơn vị kinh doanh mà không gây tranh cãi nội bộ.
- Muốn đo lường hiệu quả vận hành thực chất (EBITDA, Biên đóng góp) tách biệt khỏi các bút toán kế toán thuế hoặc khấu hao.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Thông tư 200/2014/TT-BTC và Thông tư 133/2016/TT-BTC làm nguồn dữ liệu sổ cái gốc (GL Mapping).
- Nguyên tắc Kế toán quản trị trách nhiệm (Responsibility Accounting): phân tách Cost Center, Revenue Center và Profit Center.
- Chuẩn mực phân bổ chi phí theo động lực chi phí (Activity-Based Costing - ABC) hoặc tỷ lệ hợp lý, minh bạch.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bảng cân đối phát sinh & Sổ cái** | Dữ liệu chi tiết các tài khoản doanh thu (511, 515, 711) và chi phí (632, 641, 642, 635, 811). |
| **Sơ đồ tổ chức & Đơn vị kinh doanh** | Danh sách các chi nhánh, cửa hàng, dòng sản phẩm hoặc phòng ban cần theo dõi P&L riêng. |
| **Tiêu thức phân bổ chi phí chung** | Diện tích m2, số lượng nhân sự (Headcount), số đơn hàng, doanh thu hoặc giờ máy chạy. |
| **Yêu cầu chỉ tiêu điều hành** | Các tầng lợi nhuận Ban Giám đốc cần xem: Lợi nhuận gộp, Biên đóng góp, EBITDA bộ phận, EBT. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Thiết kế sơ đồ Trung tâm chi phí và Trung tâm lợi nhuận
  - Phân loại rõ các đơn vị tạo doanh thu trực tiếp (Profit Centers: Cửa hàng, Kênh bán, BU) và các bộ phận hỗ trợ (Cost Centers: HR, Kế toán, IT, Pháp chế).
  - Đặt mã định danh (Cost Center Code) thống nhất để hạch toán ngay từ khâu đề nghị thanh toán và hóa đơn đầu vào.

### Bước 2: Cấu trúc lại mẫu Management P&L đa tầng
  - Sắp xếp các dòng chi phí theo bản chất kinh tế và khả năng kiểm soát thay vì gộp chung vào TK 641/642.
  - Thiết kế các tầng lợi nhuận rõ ràng: Doanh thu thuần -> Lợi nhuận gộp -> Chi phí trực tiếp bộ phận -> Biên đóng góp bộ phận (Segment Contribution) -> Chi phí chung phân bổ -> EBITDA -> Lợi nhuận trước thuế.

### Bước 3: Xây dựng quy tắc phân bổ chi phí gián tiếp (Overhead Allocation)
  - Tách rạch ròi Chi phí trực tiếp (Direct Costs) gắn thẳng vào từng BU và Chi phí dùng chung (Shared Overhead).
  - Chọn tiêu thức phân bổ sát thực tế nhất cho từng khoản mục (ví dụ: tiền thuê văn phòng theo m2/Headcount, chi phí IT theo số tài khoản, chi phí kho vận theo số đơn/m3).

### Bước 4: Thiết lập bảng ánh xạ (GL-to-Management Mapping) và đối chiếu
  - Xây dựng bảng ánh xạ tự động từ tài khoản kế toán (VAS) sang mã dòng trên Management P&L.
  - Thực hiện bước đối chiếu (Reconciliation) hàng tháng để đảm bảo Tổng lợi nhuận trên Management P&L khớp 100% với Báo cáo tài chính kế toán.

### Bước 5: Triển khai báo cáo hàng tháng và đánh giá hiệu suất bộ phận
  - Đánh giá trưởng bộ phận kinh doanh dựa trên Biên đóng góp bộ phận (trước khi phân bổ chi phí trụ sở) để đảm bảo công bằng.
  - Đánh giá trưởng Cost Center dựa trên mức tuân thủ ngân sách chi phí và SLA dịch vụ nội bộ.

## 5. Công thức & Quy tắc kiểm soát
- Biên đóng góp bộ phận (Segment Contribution) = Doanh thu thuần bộ phận - Giá vốn bộ phận - Chi phí vận hành trực tiếp kiểm soát được bởi bộ phận.
- EBITDA = Lợi nhuận hoạt động (EBIT) + Khấu hao TSCĐ & Phân bổ CCDC.
- Nguyên tắc kiểm soát: Không đánh giá KPI của trưởng chi nhánh dựa trên phần chi phí trụ sở chính mà họ không có quyền quyết định.

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Phân bổ toàn bộ chi phí trụ sở theo tỷ lệ doanh thu một cách máy móc, khiến đơn vị bán tốt bị gánh chi phí nặng và mất động lực.
- [!] Thay đổi tiêu thức phân bổ liên tục qua các tháng làm đứt gãy dữ liệu so sánh xu hướng theo thời gian.
- [!] Số liệu Management P&L không đối chiếu khớp với sổ kế toán tổng hợp, dẫn đến hai bản báo cáo lệch nhau khi họp Hội đồng quản trị.

### Checklist đầu ra bắt buộc
- [ ] Danh mục mã Trung tâm chi phí và Trung tâm lợi nhuận (Cost Center Chart).
- [ ] Mẫu Báo cáo Management P&L đa tầng (theo từng BU/Kênh và hợp nhất toàn công ty).
- [ ] Tài liệu Quy tắc ánh xạ tài khoản (GL Mapping) và Chính sách phân bổ chi phí chung.
- [ ] Bảng đối chiếu khớp số liệu Management P&L với Sổ cái kế toán hằng tháng.
