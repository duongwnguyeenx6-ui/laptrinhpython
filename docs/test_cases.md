# Bảng kiểm thử chức năng

Chạy tự động bằng `python -m unittest discover -s tests -v`. Suite hiện có 26
kiểm thử; các trường hợp tiêu biểu dưới đây tương ứng với kiểm thử thực tế.

| ID | Trường hợp | Kết quả mong đợi | Kết quả |
|---|---|---|---|
| TC01 | Thêm nhân viên toàn thời gian hợp lệ | Nhân viên được lưu và tính lương đúng | Đạt |
| TC02 | Thêm nhân viên có mã trùng | Từ chối, không thêm bản ghi thứ hai | Đạt |
| TC03 | Thêm nhân viên với phòng ban không tồn tại | Từ chối và danh sách không đổi | Đạt |
| TC04 | Cập nhật thông tin nhân viên hợp lệ | Giá trị mới được lưu | Đạt |
| TC05 | Cập nhật lương âm cùng tên mới | Báo lỗi và hoàn tác toàn bộ thay đổi | Đạt |
| TC06 | Xóa nhân viên | Nhân viên không còn trong danh sách | Đạt |
| TC07 | Xóa phòng ban đang có nhân viên | Từ chối xóa phòng ban | Đạt |
| TC08 | Tìm nhân viên theo tên và phòng ban | Trả về đúng các nhân viên phù hợp | Đạt |
| TC09 | Sắp xếp lương/tên hai chiều | Thứ tự đúng, dữ liệu gốc không bị đổi | Đạt |
| TC10 | Thống kê quỹ lương và phòng ban | Tổng, số lượng, nhân viên lương cao nhất đúng | Đạt |
| TC11 | Khởi động khi chưa có CSV | Bắt đầu với danh sách rỗng | Đạt |
| TC12 | Lưu rồi nạp lại hai loại nhân viên | Giữ đúng loại, thuộc tính và lương | Đạt |
| TC13 | CRUD với callback lưu tự động | Mỗi thay đổi được lưu và khôi phục được | Đạt |
| TC14 | Xuất báo cáo quỹ lương | CSV có tên phòng ban và lương đúng | Đạt |
| TC15 | Chọn thoát ở menu chính | Chương trình kết thúc an toàn | Đạt |
