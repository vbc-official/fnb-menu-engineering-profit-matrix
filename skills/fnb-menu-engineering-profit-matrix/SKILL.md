---
name: fnb-menu-engineering-profit-matrix
description: >-
  Kích hoạt khi: Nhà hàng hoạt động được từ 1 đến 3 tháng, có dữ liệu bán hàng POS nhưng lợi nhuận chưa đạt kỳ vọng dù doanh thu cao. Phân tích dữ liệu bán hàng và lợi nhuận gộp từng món ăn theo mô hình ma trận Menu Engineering (Kasavana & Smith) để phân loại 4 nhóm món (Stars, Plowhorses, Puzzles, Dogs) và tái thiết kế thực đơn nhằm tăng lợi nhuận ròng nhà hàng. Đầu ra: Bảng tính phân tích Menu Engineering đầy đủ 4 góc phần tư cho từng nhóm thực đơn.
---

# Tối ưu thực đơn theo ma trận Menu Engineering (Ngôi sao - Ngựa thồ - Chó mực)

> **Nhóm chuyên môn:** F&B, Nhà hàng, Khách sạn & Du lịch | **Repository:** `vbc-official/fnb-menu-engineering-profit-matrix`

## 1. Khi nào kích hoạt
- Nhà hàng hoạt động được từ 1 đến 3 tháng, có dữ liệu bán hàng POS nhưng lợi nhuận chưa đạt kỳ vọng dù doanh thu cao.
- Chuẩn bị tái cấu trúc thực đơn (Menu Revamp) theo mùa hoặc loại bỏ các món bán chậm gây tồn kho nguyên liệu.
- Muốn điều hướng khách hàng gọi các món có biên lợi nhuận bằng tiền cao hơn thông qua bố cục thiết kế menu và kỹ thuật upsell.

## 2. Căn cứ pháp lý & Chuẩn nghiệp vụ
- Mô hình Menu Engineering kinh điển của Michael L. Kasavana và Donald J. Smith (Đại học Bang Michigan).
- Nguyên lý tâm lý học thị giác trong thiết kế thực đơn (Golden Triangle, Eye Magnet, Anchor Pricing).
- Phân tích danh mục sản phẩm dựa trên Contribution Margin (Lãi gộp bằng tiền) thay vì chỉ nhìn Food Cost %.

## 3. Dữ liệu đầu vào cần thu thập
| Thông tin cần có | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Dữ liệu bán hàng theo món (PMIX)** | Số lượng bán ra của từng món trong cùng 1 nhóm thực đơn (ví dụ nhóm Món chính, Khai vị, Đồ uống) trong kỳ 30-90 ngày. |
| **Giá bán & giá vốn từng món** | Giá bán chưa VAT và giá vốn chuẩn (Recipe Cost) của từng món để tính Contribution Margin. |
| **Sơ đồ thiết kế menu hiện tại** | Hình ảnh hoặc file PDF thực đơn hiện tại để đánh giá vị trí đặt món, hình ảnh và mô tả. |
| **Mục tiêu kinh doanh** | Mục tiêu tăng giá trị đơn hàng trung bình (AOV) hay tinh gọn bếp để giảm chi phí tồn kho và nhân sự. |

## 4. Quy trình thực hiện từng bước
### Bước 1: Phân nhóm thực đơn và tổng hợp dữ liệu Product Mix (PMIX)
  - Chia thực đơn thành các nhóm có cùng vai trò cạnh tranh (Khai vị, Món chính, Lẩu/Nướng, Tráng miệng, Đồ uống) vì không thể so sánh trực tiếp độ phổ biến của nước suối với món bít tết.
  - Xuất báo cáo số lượng bán (Units Sold), Giá bán chưa VAT và Giá vốn chuẩn cho từng món trong kỳ phân tích.

### Bước 2: Tính ngưỡng chuẩn độ phổ biến (Popularity) và lãi gộp bình quân (Weighted CM)
  - Tính Lãi gộp đơn vị (Item CM = Giá bán - Giá vốn) và Tổng lãi gộp của từng món (Total CM = Item CM x Số lượng bán).
  - Xác định 2 đường ranh giới của ma trận: Ngưỡng Lãi gộp bình quân (Average CM = Tổng CM toàn nhóm / Tổng số lượng bán) và Ngưỡng Độ phổ biến chuẩn (70% x 100% / Số món trong nhóm).

### Bước 3: Phân loại từng món vào 4 ô ma trận Menu Engineering
  - Gắn nhãn cho từng món: Stars (Bán chạy + Lãi cao), Plowhorses (Bán chạy + Lãi thấp), Puzzles (Bán chậm + Lãi cao), Dogs (Bán chậm + Lãi thấp).
  - Kiểm tra chéo các món thuộc nhóm Plowhorses xem có đang kéo tỷ lệ Food Cost chung của quán lên cao quá mức không.

### Bước 4: Đề xuất chiến lược hành động cho từng nhóm món
  - Stars: Giữ nguyên công thức và chất lượng, đặt ở vị trí 'Điểm vàng' (Golden Triangle) trên menu và đào tạo nhân viên ưu tiên giới thiệu.
  - Plowhorses: Tăng nhẹ giá bán nếu khách ít nhạy cảm giá, hoặc điều chỉnh nhẹ định lượng/topping đi kèm để tăng lãi gộp mà vẫn giữ độ hút khách.
  - Puzzles: Đổi tên món hấp dẫn hơn, viết mô tả gợi vị giác, thêm ảnh chụp đẹp, đưa vào combo hoặc giảm nhẹ giá để kích cầu.
  - Dogs: Mạnh dạn cắt bỏ khỏi menu để giảm tồn kho và áp lực bếp, trừ khi là món bắt buộc phải có cho trẻ em hoặc khách ăn kiêng.

### Bước 5: Tái thiết kế bố cục thực đơn và theo dõi sau 30 ngày
  - Sắp xếp lại vị trí các món trên menu mới: đóng khung nổi bật 1-2 món Stars mỗi trang, bỏ ký hiệu tiền tệ rườm rà, tránh xếp cột giá thẳng hàng để khách không chọn món rẻ nhất.
  - Đo lường lại Product Mix sau 30 ngày áp dụng menu mới để đánh giá mức tăng của Lãi gộp bình quân trên mỗi khách hàng.

## 5. Công thức & Quy tắc kiểm soát
- Lãi gộp đơn vị (CM) = Giá bán chưa VAT - Giá vốn nguyên liệu (Recipe Cost).
- Ngưỡng Lãi gộp chuẩn = Tổng Lãi gộp của cả nhóm / Tổng số lượng món bán ra của cả nhóm.
- Ngưỡng Độ phổ biến chuẩn (Menu Mix Threshold %) = (100% / Số lượng món trong nhóm) x 70%.
- Quy tắc phân loại: Cao hơn hoặc bằng ngưỡng là High, thấp hơn ngưỡng là Low; kết hợp 2 trục để xếp vào Stars (High-High), Plowhorses (High Pop - Low CM), Puzzles (Low Pop - High CM), Dogs (Low-Low).

## 6. Lỗi thường gặp & Checklist nghiệm thu
### Lỗi thực tế cần tránh
- [!] Gộp chung đồ uống, món ăn nhẹ và món chính vào cùng một bảng ma trận khiến các món giá rẻ có số lượng bán cao làm lệch hoàn toàn ngưỡng trung bình.
- [!] Chỉ nhìn vào Food Cost % mà bỏ qua Contribution Margin bằng tiền (ví dụ: món bò bít tết Food Cost 40% lãi 150.000đ mang lại tiền mặt tốt hơn món khoai tây chiên Food Cost 15% lãi 25.000đ).
- [!] Cắt bỏ toàn bộ món Dogs một cách máy móc mà không xem xét vai trò món mồi hoặc món đi kèm thiết yếu cho nhóm khách gia đình.

### Checklist đầu ra bắt buộc
- [ ] Bảng tính phân tích Menu Engineering đầy đủ 4 góc phần tư cho từng nhóm thực đơn.
- [ ] Danh sách khuyến nghị hành động cụ thể cho từng món (Giữ nguyên / Tăng giá / Giảm định lượng / Đổi tên / Loại bỏ).
- [ ] Sơ đồ wireframe gợi ý bố cục vị trí các món trên thực đơn mới dựa trên tâm lý thị giác.
- [ ] Kế hoạch truyền thông nội bộ (Briefing) giúp nhân viên phục vụ nắm rõ các món Stars và Puzzles cần đẩy bán.
