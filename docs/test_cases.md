# Bảng kiểm thử chức năng

## 1. Cách chạy

Chạy toàn bộ kiểm thử từ thư mục gốc dự án:

```powershell
python -m unittest discover -s tests -v
```

Lần chạy gần nhất: **26 kiểm thử, đạt**. Kết quả terminal kết thúc bằng `Ran 26 tests` và `OK`.

> Các mã NV01, PB01, QL01, TK01, CSV01 và INT01 là mã tham chiếu trong báo cáo. Tên hàm unittest thực tế được ghi trong cột tương ứng.

## 2. Bảng tổng hợp kết quả kiểm thử

| STT | Bộ chức năng | Nội dung kiểm thử | Số test | Kết quả |
|---:|---|---|---:|---|
| 1 | Mô hình nhân viên | Kiểu dữ liệu, validation và công thức tính lương | 8 | Đạt |
| 2 | Quản lý phòng ban | Thêm, tìm, sửa, xóa và ràng buộc phòng ban | 3 | Đạt |
| 3 | Quản lý nhân viên | CRUD, kiểm tra phòng ban và rollback khi cập nhật lỗi | 5 | Đạt |
| 4 | Tìm kiếm và thống kê | Tìm kiếm, sắp xếp, tổng lương và thống kê phòng ban | 3 | Đạt |
| 5 | Lưu trữ CSV | Đọc, ghi, tự lưu, nạp lại và xuất báo cáo | 4 | Đạt |
| 6 | Menu và tích hợp | Thêm nhân viên qua menu, thoát và khôi phục dữ liệu | 3 | Đạt |
| **Tổng** |  |  | **26** | **Đạt** |

## 3. Chi tiết các trường hợp kiểm thử

### 3.1. Bộ kiểm thử mô hình nhân viên

| Mã kiểm thử | Nội dung kiểm thử | Hàm unittest | Kết quả mong đợi |
|---|---|---|---|
| NV01 | Không cho khởi tạo trực tiếp lớp Employee trừu tượng | `test_nv01_employee_base_class_cannot_be_instantiated` | Phát sinh TypeError |
| NV02 | Tính lương nhân viên toàn thời gian | `test_nv02_full_time_salary_includes_allowance` | Lương bằng lương cơ bản cộng phụ cấp |
| NV03 | Tính lương nhân viên bán thời gian | `test_nv03_part_time_salary_uses_hourly_rate_and_hours_worked` | Lương bằng đơn giá nhân số giờ làm |
| NV04 | Kiểm tra và làm sạch các trường chữ | `test_nv04_employee_text_fields_are_trimmed_and_required` | Bỏ khoảng trắng đầu/cuối; từ chối chuỗi rỗng |
| NV05 | Kiểm tra dữ liệu lương, phụ cấp, giờ làm và đơn giá | `test_nv05_salary_inputs_must_be_non_negative_numbers` | Từ chối số âm và sai kiểu |
| NV06 | Kiểm tra validation khi cập nhật thuộc tính | `test_nv06_updating_employee_attributes_keeps_validation` | Dữ liệu sai bị từ chối, giá trị cũ được giữ |
| NV07 | Khởi tạo nhân viên toàn thời gian bằng các trường menu sử dụng | `test_nv07_menu_constructor_fields_are_supported` | Nhận đúng thông tin và tính lương chính xác |
| NV08 | Khởi tạo nhân viên bán thời gian bằng các trường menu sử dụng | `test_nv08_part_time_constructor_fields_are_supported` | Nhận đúng thông tin và tính lương chính xác |

### 3.2. Bộ kiểm thử quản lý phòng ban

| Mã kiểm thử | Nội dung kiểm thử | Hàm unittest | Kết quả mong đợi |
|---|---|---|---|
| PB01 | Thêm, tìm và cập nhật phòng ban | `test_pb01_add_update_and_find_department` | Tìm thấy đúng phòng ban và tên mới được cập nhật |
| PB02 | Từ chối mã phòng ban trùng và tên không hợp lệ | `test_pb02_duplicate_and_invalid_department_are_rejected` | Dữ liệu không hợp lệ bị từ chối |
| PB03 | Kiểm tra ràng buộc xóa phòng ban đang có nhân viên | `test_pb03_cannot_delete_department_with_employees` | Không xóa khi còn nhân viên; xóa được khi đã rỗng |

### 3.3. Bộ kiểm thử quản lý nhân viên

| Mã kiểm thử | Nội dung kiểm thử | Hàm unittest | Kết quả mong đợi |
|---|---|---|---|
| QL01 | Thêm, tìm, lấy danh sách và từ chối mã nhân viên trùng | `test_ql01_add_find_list_and_reject_duplicate` | Thêm/tìm đúng; mã trùng bị từ chối |
| QL02 | Thêm nhân viên vào phòng ban không tồn tại | `test_ql02_add_rejects_unknown_department` | Từ chối thêm và danh sách không đổi |
| QL03 | Cập nhật nhiều trường có một trường sai | `test_ql03_update_validates_and_rolls_back_all_fields` | Báo lỗi và hoàn tác các thay đổi |
| QL04 | Cập nhật trường riêng theo loại nhân viên | `test_ql04_update_type_specific_fields` | Chấp nhận trường phù hợp; từ chối trường không áp dụng |
| QL05 | Xóa nhân viên và xử lý mã không tồn tại | `test_ql05_delete_and_missing_employee` | Xóa đúng nhân viên; báo lỗi nếu không tìm thấy |

### 3.4. Bộ kiểm thử tìm kiếm và thống kê

| Mã kiểm thử | Nội dung kiểm thử | Hàm unittest | Kết quả mong đợi |
|---|---|---|---|
| TK01 | Tìm nhân viên theo tên, phòng ban và mã | `test_tk01_search_by_name_department_and_id` | Trả về đúng nhân viên phù hợp |
| TK02 | Sắp xếp theo lương và tên theo hai chiều | `test_tk02_sort_by_salary_and_name_in_both_directions` | Thứ tự đúng; tiêu chí không hỗ trợ bị từ chối |
| TK03 | Tính tổng lương, đếm theo phòng ban và tìm lương cao nhất | `test_tk03_salary_and_department_report` | Số liệu đúng, trả về nhân viên đồng hạng |

### 3.5. Bộ kiểm thử lưu trữ và báo cáo CSV

| Mã kiểm thử | Nội dung kiểm thử | Hàm unittest | Kết quả mong đợi |
|---|---|---|---|
| CSV01 | Đọc dữ liệu khi tệp CSV chưa tồn tại | `test_csv01_missing_data_file_starts_with_empty_records` | Trả về danh sách phòng ban và nhân viên rỗng |
| CSV02 | Lưu rồi đọc lại phòng ban và hai loại nhân viên | `test_csv02_round_trip_preserves_departments_and_employee_types` | Giữ đúng loại nhân viên, thuộc tính và mức lương |
| CSV03 | Tự động lưu các thay đổi từ manager và nạp lại | `test_csv03_manager_changes_autosave_and_reload` | Thêm/sửa/xóa được lưu và đọc lại đúng |
| CSV04 | Xuất báo cáo lương có tên phòng ban | `test_csv04_export_report_contains_salary_and_department_name` | Báo cáo có tên phòng ban và lương chính xác |

### 3.6. Bộ kiểm thử menu và tích hợp

| Mã kiểm thử | Nội dung kiểm thử | Hàm unittest | Kết quả mong đợi |
|---|---|---|---|
| INT01 | Thêm nhân viên toàn thời gian qua menu | `test_int01_add_employee_through_menu_uses_business_layers` | Nhân viên được thêm qua manager và tính lương đúng |
| INT02 | Thoát menu chính | `test_int02_main_menu_can_exit_cleanly` | Menu kết thúc an toàn |
| INT03 | Khởi động lại ứng dụng và khôi phục dữ liệu | `test_int03_application_wires_autosave_and_restores_data_on_restart` | Phòng ban và nhân viên được nạp lại |

## 4. Ảnh minh chứng

Chèn ảnh chụp terminal sau khi chạy lệnh kiểm thử. Ảnh cần hiển thị dòng tổng kết `Ran 26 tests` và `OK`.
