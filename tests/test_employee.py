import unittest  # Nhập thư viện kiểm thử có sẵn trong Python.

from employee import Employee, FullTimeEmployee, PartTimeEmployee  # Nhập ba lớp cần kiểm tra.


class EmployeeTests(unittest.TestCase):  # Gom các ca kiểm thử liên quan đến nhân viên.
    def test_employee_base_class_cannot_be_instantiated(self) -> None:  # Kiểm tra lớp cha là lớp trừu tượng.
        with self.assertRaises(TypeError):  # Ca này chỉ đạt nếu Python phát sinh lỗi TypeError.
            Employee("E01", "An", "D01")  # Thử tạo trực tiếp lớp cha, việc này không được phép.

    def test_full_time_salary_includes_allowance(self) -> None:  # Kiểm tra công thức lương nhân viên toàn thời gian.
        employee = FullTimeEmployee("E01", "An", "D01", 12000000, 500000)  # Tạo nhân viên có lương và phụ cấp.

        self.assertEqual(employee.calculate_salary(), 12500000)  # Xác nhận tổng lương là 12.000.000 + 500.000.

    def test_part_time_salary_uses_hourly_rate_and_hours_worked(self) -> None:  # Kiểm tra công thức lương bán thời gian.
        employee = PartTimeEmployee("E02", "Binh", "D01", 50000, 12.5)  # Tạo nhân viên làm 12,5 giờ, 50.000 đồng/giờ.

        self.assertEqual(employee.calculate_salary(), 625000)  # Xác nhận kết quả là 50.000 nhân 12,5.

    def test_employee_text_fields_are_trimmed_and_required(self) -> None:  # Kiểm tra các trường chữ được làm sạch và bắt buộc.
        employee = FullTimeEmployee(" E01 ", " An ", " D01 ", 10000000)  # Tạo nhân viên với khoảng trắng thừa.

        self.assertEqual(employee.employee_id, "E01")  # Kiểm tra mã nhân viên đã bỏ khoảng trắng.
        self.assertEqual(employee.name, "An")  # Kiểm tra họ tên đã bỏ khoảng trắng.
        self.assertEqual(employee.department_id, "D01")  # Kiểm tra mã phòng ban đã bỏ khoảng trắng.
        with self.assertRaises(ValueError):  # Ca này đạt nếu tên rỗng làm phát sinh ValueError.
            FullTimeEmployee("E02", " ", "D01", 10000000)  # Thử tạo nhân viên với tên chỉ chứa khoảng trắng.

    def test_salary_inputs_must_be_non_negative_numbers(self) -> None:  # Kiểm tra kiểu và giá trị của dữ liệu lương.
        with self.assertRaises(ValueError):  # Ca này đạt nếu số âm làm phát sinh ValueError.
            FullTimeEmployee("E01", "An", "D01", -1)  # Thử truyền mức lương tháng âm.
        with self.assertRaises(TypeError):  # Ca này đạt nếu dữ liệu sai kiểu làm phát sinh TypeError.
            PartTimeEmployee("E02", "Binh", "D01", "50000", 8)  # Thử truyền đơn giá dưới dạng chữ thay vì số.

    def test_updating_employee_attributes_keeps_validation(self) -> None:  # Kiểm tra dữ liệu vẫn được xác thực khi cập nhật.
        employee = FullTimeEmployee("E01", "An", "D01", 10000000)  # Tạo nhân viên với dữ liệu ban đầu hợp lệ.
        employee.name = "  An Nguyen  "  # Cập nhật tên có khoảng trắng thừa để thử property setter.
        self.assertEqual(employee.name, "An Nguyen")  # Xác nhận tên được làm sạch sau khi cập nhật.

        with self.assertRaises(ValueError):  # Ca này đạt nếu setter từ chối lương tháng âm.
            employee.monthly_salary = -1  # Thử cập nhật lương thành số âm.
        self.assertEqual(employee.monthly_salary, 10000000)  # Xác nhận lương cũ vẫn được giữ sau khi cập nhật lỗi.


if __name__ == "__main__":  # Chỉ chạy bộ kiểm thử khi gọi trực tiếp file này.
    unittest.main()  # Tìm và chạy tất cả các hàm kiểm thử trong lớp ở trên.
