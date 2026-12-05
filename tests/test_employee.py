import unittest  # Nhập thư viện kiểm thử có sẵn trong Python.

from employee import Employee, FullTimeEmployee, PartTimeEmployee  # Nhập ba lớp cần kiểm tra.


class EmployeeTests(unittest.TestCase):  # Gom các ca kiểm thử liên quan đến nhân viên.
    def test_nv01_employee_base_class_cannot_be_instantiated(self) -> None:  # Kiểm tra lớp cha là lớp trừu tượng.
        with self.assertRaises(TypeError):  # Ca này chỉ đạt nếu Python phát sinh lỗi TypeError.
            Employee("E01", "An", "D01")  # Thử tạo trực tiếp lớp cha, việc này không được phép.

    def test_nv02_full_time_salary_includes_allowance(self) -> None:  # Kiểm tra công thức lương nhân viên toàn thời gian.
        employee = FullTimeEmployee("E01", "An", "D01", 12000000, 500000)  # Tạo nhân viên có lương và phụ cấp.

        self.assertEqual(employee.calculate_salary(), 12500000)  # Xác nhận tổng lương là 12.000.000 + 500.000.

    def test_nv03_part_time_salary_uses_hourly_rate_and_hours_worked(self) -> None:  # Kiểm tra công thức lương bán thời gian.
        employee = PartTimeEmployee("E02", "Binh", "D01", 50000, 12.5)  # Tạo nhân viên làm 12,5 giờ, 50.000 đồng/giờ.

        self.assertEqual(employee.calculate_salary(), 625000)  # Xác nhận kết quả là 50.000 nhân 12,5.

    def test_nv04_employee_text_fields_are_trimmed_and_required(self) -> None:  # Kiểm tra các trường chữ được làm sạch và bắt buộc.
        employee = FullTimeEmployee(" E01 ", " An ", " D01 ", 10000000)  # Tạo nhân viên với khoảng trắng thừa.

        self.assertEqual(employee.employee_id, "E01")  # Kiểm tra mã nhân viên đã bỏ khoảng trắng.
        self.assertEqual(employee.name, "An")  # Kiểm tra họ tên đã bỏ khoảng trắng.
        self.assertEqual(employee.department_id, "D01")  # Kiểm tra mã phòng ban đã bỏ khoảng trắng.
        with self.assertRaises(ValueError):  # Ca này đạt nếu tên rỗng làm phát sinh ValueError.
            FullTimeEmployee("E02", " ", "D01", 10000000)  # Thử tạo nhân viên với tên chỉ chứa khoảng trắng.

    def test_nv05_salary_inputs_must_be_non_negative_numbers(self) -> None:  # Kiểm tra kiểu và giá trị của dữ liệu lương.
        with self.assertRaises(ValueError):  # Ca này đạt nếu số âm làm phát sinh ValueError.
            FullTimeEmployee("E01", "An", "D01", -1)  # Thử truyền mức lương tháng âm.
        with self.assertRaises(TypeError):  # Ca này đạt nếu dữ liệu sai kiểu làm phát sinh TypeError.
            PartTimeEmployee("E02", "Binh", "D01", "50000", 8)  # Thử truyền đơn giá dưới dạng chữ thay vì số.

    def test_nv06_updating_employee_attributes_keeps_validation(self) -> None:  # Kiểm tra dữ liệu vẫn được xác thực khi cập nhật.
        employee = FullTimeEmployee("E01", "An", "D01", 10000000)  # Tạo nhân viên với dữ liệu ban đầu hợp lệ.
        employee.name = "  An Nguyen  "  # Cập nhật tên có khoảng trắng thừa để thử property setter.
        self.assertEqual(employee.name, "An Nguyen")  # Xác nhận tên được làm sạch sau khi cập nhật.

        with self.assertRaises(ValueError):  # Ca này đạt nếu setter từ chối lương tháng âm.
            employee.monthly_salary = -1  # Thử cập nhật lương thành số âm.
        self.assertEqual(employee.monthly_salary, 10000000)  # Xác nhận lương cũ vẫn được giữ sau khi cập nhật lỗi.

    def test_nv07_menu_constructor_fields_are_supported(self) -> None:  # Kiểm tra constructor hỗ trợ các trường mà menu truyền vào.
        employee = FullTimeEmployee(  # Lưu nhân viên đang được kiểm tra.
            employee_id="E03",  # Lưu mã nhân viên cần xử lý.
            full_name="Chi",  # Lưu họ tên nhân viên.
            birth_year=1998,  # Lưu năm sinh đã đọc từ CSV.
            department_id="D01",  # Lưu mã phòng ban của nhân viên hiện tại.
            base_salary=9000000,  # Lưu kết quả vào base_salary để dùng tiếp.
            allowance=250000,  # Lưu mức phụ cấp của nhân viên toàn thời gian.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

        self.assertEqual(employee.name, "Chi")  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertEqual(employee.full_name, "Chi")  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertEqual(employee.monthly_salary, 9000000)  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertEqual(employee.calculate_salary(), 9250000)  # So sánh kết quả thực tế với kết quả mong đợi.

    def test_nv08_part_time_constructor_fields_are_supported(self) -> None:  # Kiểm tra constructor nhân viên bán thời gian theo giao diện menu.
        employee = PartTimeEmployee(  # Lưu nhân viên đang được kiểm tra.
            employee_id="E04",  # Lưu mã nhân viên cần xử lý.
            full_name="Dung",  # Lưu họ tên nhân viên.
            birth_year=2000,  # Lưu năm sinh đã đọc từ CSV.
            department_id="D01",  # Lưu mã phòng ban của nhân viên hiện tại.
            base_salary=0,  # Lưu kết quả vào base_salary để dùng tiếp.
            hours_worked=10,  # Lưu tổng số giờ làm.
            hourly_rate=40000,  # Lưu đơn giá làm việc theo giờ.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

        self.assertEqual(employee.calculate_salary(), 400000)  # So sánh kết quả thực tế với kết quả mong đợi.


if __name__ == "__main__":  # Chỉ chạy bộ kiểm thử khi gọi trực tiếp file này.
    unittest.main()  # Tìm và chạy tất cả các hàm kiểm thử trong lớp ở trên.
