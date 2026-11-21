"""Điểm khởi chạy ứng dụng quản lý nhân viên.

Phụ trách: Nguyễn Tùng Dương.
"""

import sys  # Truy cập console để cấu hình encoding tiếng Việt trên Windows.

from department import DepartmentManager  # Nạp lớp phòng ban dùng trong mô-đun này.
from employee_manager import EmployeeManager  # Nạp lớp quản lý nhân viên.
from csv_storage import CsvStorage  # Nạp bộ lưu trữ CSV của ứng dụng.
from menu import Menu  # Nạp giao diện menu console.


def _setup_console_encoding() -> None:  # Chuẩn bị console UTF-8 trước khi in tiếng Việt.
    for stream in (sys.stdout, sys.stderr):  # Cấu hình cả output thường và output lỗi.
        try:  # Một số stream kiểm thử không hỗ trợ reconfigure.
            stream.reconfigure(encoding="utf-8")  # Đảm bảo dấu tiếng Việt hiển thị đúng.
        except (AttributeError, ValueError):  # Chỉ bỏ qua trường hợp stream không hỗ trợ cấu hình.
            pass  # Tiếp tục vì không thể đổi encoding cho stream này.


def main() -> None:  # Nạp dữ liệu, kết nối tự lưu và chạy menu.
    """Khôi phục dữ liệu, kết nối tự lưu và khởi động menu console."""
    _setup_console_encoding()  # Cấu hình UTF-8 trước các thông báo khởi động.
    storage = CsvStorage()  # Lưu đối tượng đọc ghi CSV.
    data_file_exists = storage.data_file.exists()  # Ghi nhận ứng dụng có tệp dữ liệu cũ hay chưa.
    try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
        departments, employees = storage.load()  # Lưu kết quả vào departments, employees để dùng tiếp.
    except (OSError, ValueError) as error:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
        raise SystemExit(f"Không thể đọc dữ liệu từ {storage.data_file}: {error}") from error  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    print(f"Tệp dữ liệu đang dùng: {storage.data_file}")  # Hiển thị vị trí lưu thực tế để tránh nhầm thư mục.
    if data_file_exists:  # Kiểm tra đã có dữ liệu cũ hay chưa.
        print(f"Đã nạp {len(departments)} phòng ban và {len(employees)} nhân viên.")  # Hiển thị số bản ghi được khôi phục.
    else:  # Xử lý lần chạy đầu hoặc tệp chưa được tạo.
        print("Chưa có tệp dữ liệu cũ; dữ liệu mới sẽ được tự lưu sau khi thay đổi.")  # Cảnh báo khi chương trình bắt đầu với dữ liệu trống.

    department_manager = DepartmentManager()  # Lưu bộ quản lý phòng ban liên quan.
    employee_manager = EmployeeManager(department_manager)  # Lưu đối tượng quản lý nhân viên.
    department_manager.set_employee_manager(employee_manager)  # Liên kết hai bộ quản lý để kiểm tra phòng ban khi thêm nhân viên.
    for department in departments:  # Lặp qua từng phần tử cần xử lý.
        department_manager.add_department(department)  # Nạp từng phòng ban đã đọc từ tệp CSV.
    for employee in employees:  # Lặp qua từng phần tử cần xử lý.
        employee_manager.add_employee(employee)  # Nạp từng nhân viên đã đọc từ tệp CSV.

    def save_changes() -> None:  # Định nghĩa hàm save_changes để thực hiện chức năng.
        storage.save(  # Ghi trạng thái hiện tại của hai bộ quản lý vào CSV.
            department_manager.get_all_departments(),  # Lấy danh sách phòng ban để lưu.
            employee_manager.get_all_employees(),  # Lấy danh sách nhân viên để lưu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        print(f"[Đã lưu dữ liệu] {storage.data_file}")  # Xác nhận lưu thành công và chỉ rõ tệp đích.

    department_manager.set_change_callback(save_changes)  # Tự lưu dữ liệu mỗi khi phòng ban thay đổi.
    employee_manager.set_change_callback(save_changes)  # Tự lưu dữ liệu mỗi khi nhân viên thay đổi.
    Menu(employee_manager, department_manager, storage=storage).run()  # Lưu kết quả vào Menu(employee_manager, department_manager, storage để dùng tiếp.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
    main()  # Chạy ứng dụng khi tệp được mở trực tiếp.
