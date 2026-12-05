import unittest  # Tạo và chạy các bài kiểm thử tự động.

from department import Department, DepartmentManager  # Nạp lớp phòng ban dùng trong mô-đun này.


class DepartmentManagerTests(unittest.TestCase):  # Nhóm các bài kiểm thử quản lý phòng ban.
    def setUp(self):  # Tạo dữ liệu ban đầu dùng trong bài kiểm thử.
        self.manager = DepartmentManager()  # Lưu bộ quản lý được dùng trong kiểm thử.

    def test_pb01_add_update_and_find_department(self):  # Kiểm tra thêm, tìm và đổi tên phòng ban.
        department = Department(" D01 ", " Kế toán ")  # Lưu phòng ban đang được kiểm tra.
        self.manager.add_department(department)  # Gọi phương thức add_department để thực hiện thao tác.

        self.assertIs(self.manager.find_department("D01"), department)  # Xác nhận đúng chính đối tượng mong đợi.
        self.assertEqual(department.department_name, "Kế toán")  # So sánh kết quả thực tế với kết quả mong đợi.
        self.manager.update_department("D01", department_name="Tài chính")  # Lưu kết quả vào update_department("D01", department_name để dùng tiếp.
        self.assertEqual(department.department_name, "Tài chính")  # So sánh kết quả thực tế với kết quả mong đợi.

    def test_pb02_duplicate_and_invalid_department_are_rejected(self):  # Kiểm tra mã trùng và dữ liệu phòng ban sai bị từ chối.
        self.manager.add_department(Department("D01", "Kế toán"))  # Gọi phương thức add_department để thực hiện thao tác.
        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.manager.add_department(Department("D01", "Nhân sự"))  # Gọi phương thức add_department để thực hiện thao tác.
        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            Department("D02", " ")  # Thử tạo phòng ban có tên rỗng để kiểm tra xác thực.

    def test_pb03_cannot_delete_department_with_employees(self):  # Kiểm tra không xóa phòng ban đang có nhân viên.
        from employee import FullTimeEmployee  # Nạp lớp nhân viên dùng trong mô-đun này.
        from employee_manager import EmployeeManager  # Nạp lớp quản lý nhân viên.

        employees = EmployeeManager(self.manager)  # Lưu danh sách nhân viên dùng cho thao tác.
        self.manager.set_employee_manager(employees)  # Thiết lập liên kết hoặc callback cho đối tượng.
        self.manager.add_department(Department("D01", "Kế toán"))  # Gọi phương thức add_department để thực hiện thao tác.
        employees.add_employee(FullTimeEmployee("E01", "An", "D01", 1000))  # Thêm nhân viên mẫu và kích hoạt tự lưu.

        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.manager.delete_department("D01")  # Gọi phương thức delete_department để thực hiện thao tác.

        employees.delete_employee("E01")  # Xóa nhân viên và lưu danh sách mới.
        self.manager.delete_department("D01")  # Gọi phương thức delete_department để thực hiện thao tác.
        self.assertIsNone(self.manager.find_department("D01"))  # Xác nhận kết quả không tồn tại.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
    unittest.main()  # Chạy toàn bộ bài kiểm thử trong tệp này.
