"""Điểm khởi chạy ứng dụng quản lý nhân viên.

Phụ trách: Nguyễn Tùng Dương.
"""

from department import DepartmentManager  # Nạp lớp phòng ban dùng trong mô-đun này.
from employee_manager import EmployeeManager  # Nạp lớp quản lý nhân viên.
from csv_storage import CsvStorage  # Nạp bộ lưu trữ CSV của ứng dụng.
from menu import Menu  # Nạp giao diện menu console.


def main() -> None:  # Nạp dữ liệu, kết nối tự lưu và chạy menu.
    """Khôi phục dữ liệu, kết nối tự lưu và khởi động menu console."""
    storage = CsvStorage()  # Lưu đối tượng đọc ghi CSV.
    try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
        departments, employees = storage.load()  # Lưu kết quả vào departments, employees để dùng tiếp.
    except (OSError, ValueError) as error:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
        raise SystemExit(f"Không thể đọc dữ liệu từ {storage.data_file}: {error}") from error  # Báo lỗi để từ chối dữ liệu không hợp lệ.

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

    department_manager.set_change_callback(save_changes)  # Tự lưu dữ liệu mỗi khi phòng ban thay đổi.
    employee_manager.set_change_callback(save_changes)  # Tự lưu dữ liệu mỗi khi nhân viên thay đổi.
    Menu(employee_manager, department_manager, storage=storage).run()  # Lưu kết quả vào Menu(employee_manager, department_manager, storage để dùng tiếp.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
    main()  # Chạy ứng dụng khi tệp được mở trực tiếp.
