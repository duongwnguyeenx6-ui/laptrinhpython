import unittest  # Tạo và chạy các bài kiểm thử tự động.

from department import Department, DepartmentManager  # Nạp lớp phòng ban dùng trong mô-đun này.
from employee import FullTimeEmployee, PartTimeEmployee  # Nạp lớp nhân viên dùng trong mô-đun này.
from employee_manager import EmployeeManager  # Nạp lớp quản lý nhân viên.


class EmployeeManagerTests(unittest.TestCase):  # Nhóm các bài kiểm thử quản lý nhân viên.
    def setUp(self):  # Tạo dữ liệu ban đầu dùng trong bài kiểm thử.
        self.departments = DepartmentManager()  # Lưu danh sách phòng ban dùng cho thao tác.
        self.departments.add_department(Department("D01", "Kế toán"))  # Gọi phương thức add_department để thực hiện thao tác.
        self.departments.add_department(Department("D02", "Nhân sự"))  # Gọi phương thức add_department để thực hiện thao tác.
        self.manager = EmployeeManager(self.departments)  # Lưu bộ quản lý được dùng trong kiểm thử.

    def test_ql01_add_find_list_and_reject_duplicate(self):  # Kiểm tra thêm, tìm, liệt kê và từ chối mã nhân viên trùng.
        employee = FullTimeEmployee("E01", "An", "D01", 1000)  # Lưu nhân viên đang được kiểm tra.
        self.manager.add_employee(employee)  # Gọi phương thức add_employee để thực hiện thao tác.

        self.assertIs(self.manager.find_employee("E01"), employee)  # Xác nhận đúng chính đối tượng mong đợi.
        self.assertEqual(self.manager.get_all_employees(), [employee])  # So sánh kết quả thực tế với kết quả mong đợi.
        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.manager.add_employee(FullTimeEmployee("E01", "Binh", "D01", 1200))  # Gọi phương thức add_employee để thực hiện thao tác.

    def test_ql02_add_rejects_unknown_department(self):  # Kiểm tra thêm nhân viên vào phòng ban không tồn tại bị từ chối.
        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.manager.add_employee(FullTimeEmployee("E01", "An", "D99", 1000))  # Gọi phương thức add_employee để thực hiện thao tác.
        self.assertEqual(self.manager.get_all_employees(), [])  # So sánh kết quả thực tế với kết quả mong đợi.

    def test_ql03_update_validates_and_rolls_back_all_fields(self):  # Kiểm tra cập nhật sai bị từ chối và dữ liệu được hoàn tác.
        employee = FullTimeEmployee("E01", "An", "D01", 1000, 100)  # Lưu nhân viên đang được kiểm tra.
        self.manager.add_employee(employee)  # Gọi phương thức add_employee để thực hiện thao tác.

        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.manager.update_employee(  # Gọi phương thức update_employee để thực hiện thao tác.
                "E01", full_name="An Nguyen", allowance=-1  # Lưu kết quả vào "E01", full_name để dùng tiếp.
            )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        self.assertEqual(employee.full_name, "An")  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertEqual(employee.allowance, 100)  # So sánh kết quả thực tế với kết quả mong đợi.

        self.manager.update_employee("E01", department_id="D02")  # Lưu kết quả vào update_employee("E01", department_id để dùng tiếp.
        self.assertEqual(employee.department_id, "D02")  # So sánh kết quả thực tế với kết quả mong đợi.
        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.manager.update_employee("E01", department_id="D99")  # Lưu kết quả vào update_employee("E01", department_id để dùng tiếp.
        self.assertEqual(employee.department_id, "D02")  # So sánh kết quả thực tế với kết quả mong đợi.

    def test_ql04_update_type_specific_fields(self):  # Kiểm tra cập nhật đúng trường theo loại nhân viên.
        employee = PartTimeEmployee("E02", "Chi", "D01", 20, 10)  # Lưu nhân viên đang được kiểm tra.
        self.manager.add_employee(employee)  # Gọi phương thức add_employee để thực hiện thao tác.

        self.manager.update_employee("E02", hours_worked=12)  # Lưu kết quả vào update_employee("E02", hours_worked để dùng tiếp.
        self.assertEqual(employee.calculate_salary(), 240)  # So sánh kết quả thực tế với kết quả mong đợi.
        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.manager.update_employee("E02", allowance=10)  # Lưu kết quả vào update_employee("E02", allowance để dùng tiếp.

    def test_ql05_delete_and_missing_employee(self):  # Kiểm tra xóa nhân viên và xử lý mã không tồn tại.
        self.manager.add_employee(FullTimeEmployee("E01", "An", "D01", 1000))  # Gọi phương thức add_employee để thực hiện thao tác.
        self.manager.delete_employee("E01")  # Gọi phương thức delete_employee để thực hiện thao tác.
        self.assertIsNone(self.manager.find_employee("E01"))  # Xác nhận kết quả không tồn tại.
        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.manager.delete_employee("E99")  # Gọi phương thức delete_employee để thực hiện thao tác.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
    unittest.main()  # Chạy toàn bộ bài kiểm thử trong tệp này.
