# Hệ thống quản lý nhân viên

Ứng dụng console Python quản lý phòng ban và nhân viên toàn thời gian/bán thời
gian; hỗ trợ CRUD, tìm kiếm, sắp xếp và thống kê lương.

## Cấu trúc và phân công

| Tệp | Phụ trách | Nội dung |
|---|---|---|
| [employee.py](employee.py), [main.py](main.py) | Nguyễn Tùng Dương | Mô hình OOP và khởi chạy/tích hợp |
| [department.py](department.py) | Nguyễn Minh Dũng | Phòng ban và ràng buộc xóa |
| [employee_manager.py](employee_manager.py) | Hoàng Duy Khánh | CRUD nhân viên và kiểm tra mã/phòng ban |
| [employee_statistics.py](employee_statistics.py) | Nguyễn Viết Quốc Tuấn | Tìm kiếm, sắp xếp và thống kê |
| [menu.py](menu.py), `tests/`, README | Trần Việt Quang | Menu console, kiểm thử và hướng dẫn |
| [csv_storage.py](csv_storage.py) | Nguyễn Tùng Dương | Tự lưu/đọc dữ liệu và xuất báo cáo CSV |

Sơ đồ lớp, lưu đồ menu và bảng kiểm thử:
[UML](docs/class_diagram.mmd), [lưu đồ](docs/main_menu_flowchart.mmd),
[kiểm thử](docs/test_cases.md).

Đề bài cũng yêu cầu ảnh thao tác thực tế và báo cáo/slide nộp bài. Các ảnh cần
được nhóm chụp từ lần chạy demo thật; sơ đồ Mermaid trong `docs/` có thể render
thành ảnh để đưa vào báo cáo.

## Chạy chương trình

Yêu cầu Python 3.10 trở lên; dự án chỉ dùng thư viện chuẩn.

```powershell
python main.py
```

Thêm phòng ban trước khi thêm nhân viên. Ở lúc nhập liệu, gõ `/q` để hủy
thao tác đang thực hiện.

Mỗi lần thêm, sửa hoặc xóa thành công, dữ liệu được tự lưu tại
`data/employee_management.csv` cạnh mã nguồn và sẽ được nạp lại lần chạy sau.
Trong menu **Thống kê và báo cáo**, chọn mục 5 để xuất bảng lương tới
`exports/payroll_report.csv`.

## Chạy kiểm thử

```powershell
python -m unittest discover -s tests -v
```

## Quy ước

- Mã nhân viên và mã phòng ban là duy nhất.
- Không thể thêm/chuyển nhân viên sang phòng ban chưa tồn tại.
- Không thể xóa phòng ban khi còn nhân viên trực thuộc.
- Lương toàn thời gian = lương cơ bản + phụ cấp.
- Lương bán thời gian = đơn giá theo giờ × số giờ làm.
- Các thao tác cập nhật dữ liệu đều kiểm tra lại giá trị trước khi lưu.
