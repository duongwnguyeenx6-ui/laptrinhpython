from contextlib import redirect_stdout  # Chuyển hướng đầu ra trong kiểm thử menu.
from io import StringIO  # Tạo vùng nhớ giả làm luồng nhập xuất.
import unittest  # Tạo và chạy các bài kiểm thử tự động.
from unittest.mock import patch  # Tạo và chạy các bài kiểm thử tự động.

from department import Department, DepartmentManager  # Nạp lớp phòng ban dùng trong mô-đun này.
from employee_manager import EmployeeManager  # Nạp lớp quản lý nhân viên.
from menu import Menu  # Nạp giao diện menu console.


class MenuIntegrationTests(unittest.TestCase):  # Kiểm thử tích hợp giao diện menu.
    def setUp(self):  # Tạo dữ liệu ban đầu dùng trong bài kiểm thử.
        self.departments = DepartmentManager()  # Lưu danh sách phòng ban dùng cho thao tác.
        self.departments.add_department(Department("D01", "Kế toán"))  # Gọi phương thức add_department để thực hiện thao tác.
        self.employees = EmployeeManager(self.departments)  # Lưu danh sách nhân viên dùng cho thao tác.
        self.departments.set_employee_manager(self.employees)  # Thiết lập liên kết hoặc callback cho đối tượng.
        self.menu = Menu(self.employees, self.departments)  # Lưu kết quả vào menu để dùng tiếp.
        self.menu.pause_after_action = False  # Lưu kết quả vào pause_after_action để dùng tiếp.

    def test_int01_add_employee_through_menu_uses_business_layers(self):  # Kiểm tra menu thêm nhân viên qua các lớp nghiệp vụ.
        with redirect_stdout(StringIO()):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            with patch(  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
                "builtins.input",  # Thay thao tác nhập bàn phím bằng dữ liệu kiểm thử.
                side_effect=["D01", "E01", "Nguyen An", "1998", "10000000", "500000"],  # Lưu kết quả vào side_effect để dùng tiếp.
            ):  # Kết thúc cấu hình dữ liệu nhập giả lập.
                self.menu._add_employee("full")  # Gọi phương thức _add_employee để thực hiện thao tác.

        employee = self.employees.find_employee("E01")  # Lưu nhân viên đang được kiểm tra.
        self.assertIsNotNone(employee)  # Kiểm tra kết quả của ca kiểm thử.
        self.assertEqual(employee.calculate_salary(), 10500000)  # So sánh kết quả thực tế với kết quả mong đợi.

    def test_int02_main_menu_can_exit_cleanly(self):  # Kiểm tra lựa chọn thoát kết thúc menu an toàn.
        with redirect_stdout(StringIO()):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            with patch("builtins.input", return_value="0"):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
                self.menu.run()  # Gọi phương thức run để thực hiện thao tác.
        self.assertEqual(self.employees.get_all_employees(), [])  # So sánh kết quả thực tế với kết quả mong đợi.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
    unittest.main()  # Chạy toàn bộ bài kiểm thử trong tệp này.
