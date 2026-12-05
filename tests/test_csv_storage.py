import csv  # Đọc và ghi dữ liệu theo định dạng CSV.
import tempfile  # Tạo thư mục tạm cho kiểm thử tệp.
import unittest  # Tạo và chạy các bài kiểm thử tự động.
from pathlib import Path  # Thao tác đường dẫn tệp theo cách đa nền tảng.

from csv_storage import CsvStorage  # Nạp bộ lưu trữ CSV của ứng dụng.
from department import Department, DepartmentManager  # Nạp lớp phòng ban dùng trong mô-đun này.
from employee import FullTimeEmployee, PartTimeEmployee  # Nạp lớp nhân viên dùng trong mô-đun này.
from employee_manager import EmployeeManager  # Nạp lớp quản lý nhân viên.


class CsvStorageTests(unittest.TestCase):  # Nhóm các bài kiểm thử đọc và ghi CSV.
    def setUp(self):  # Tạo dữ liệu ban đầu dùng trong bài kiểm thử.
        self.temporary_directory = tempfile.TemporaryDirectory()  # Tạo vùng tạm để kiểm thử tệp.
        root = Path(self.temporary_directory.name)  # Lấy thư mục tạm dùng cho kiểm thử.
        self.data_file = root / "data.csv"  # Lưu kết quả vào data_file để dùng tiếp.
        self.report_file = root / "report.csv"  # Lưu kết quả vào report_file để dùng tiếp.
        self.storage = CsvStorage(self.data_file, self.report_file)  # Lưu đối tượng đọc ghi CSV.

    def tearDown(self):  # Dọn thư mục tạm sau khi kiểm thử.
        self.temporary_directory.cleanup()  # Gọi phương thức cleanup để thực hiện thao tác.

    def test_csv01_missing_data_file_starts_with_empty_records(self):  # Kiểm tra thiếu CSV thì khởi tạo danh sách rỗng.
        self.assertEqual(self.storage.load(), ([], []))  # So sánh kết quả thực tế với kết quả mong đợi.

    def test_csv02_round_trip_preserves_departments_and_employee_types(self):  # Kiểm tra lưu rồi đọc lại giữ nguyên phòng ban và loại nhân viên.
        departments = [Department("D01", "Kế toán")]  # Lưu danh sách phòng ban dùng cho thao tác.
        employees = [  # Lưu danh sách nhân viên dùng cho thao tác.
            FullTimeEmployee(  # Tạo nhân viên toàn thời gian mẫu.
                "E01", full_name="Nguyen An", birth_year=1998,  # Lưu kết quả vào "E01", full_name để dùng tiếp.
                department_id="D01", base_salary=10000000, allowance=500000,  # Lưu mã phòng ban của nhân viên hiện tại.
            ),  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
            PartTimeEmployee(  # Tạo nhân viên bán thời gian mẫu.
                "E02", full_name="Tran Binh", birth_year=2000,  # Lưu kết quả vào "E02", full_name để dùng tiếp.
                department_id="D01", base_salary=0, hours_worked=12.5,  # Lưu mã phòng ban của nhân viên hiện tại.
                hourly_rate=40000,  # Lưu đơn giá làm việc theo giờ.
            ),  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        ]  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        self.storage.save(departments, employees)  # Gọi phương thức save để thực hiện thao tác.

        loaded_departments, loaded_employees = self.storage.load()  # Lưu kết quả vào loaded_departments, loaded_employees để dùng tiếp.
        self.assertEqual([item.department_name for item in loaded_departments], ["Kế toán"])  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertIsInstance(loaded_employees[0], FullTimeEmployee)  # Xác nhận đối tượng thuộc đúng lớp.
        self.assertIsInstance(loaded_employees[1], PartTimeEmployee)  # Xác nhận đối tượng thuộc đúng lớp.
        self.assertEqual(  # So sánh kết quả thực tế với kết quả mong đợi.
            [employee.calculate_salary() for employee in loaded_employees],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
            [10500000, 500000],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    def test_csv03_manager_changes_autosave_and_reload(self):  # Kiểm tra thay đổi được tự lưu và nạp lại chính xác.
        departments = DepartmentManager()  # Lưu danh sách phòng ban dùng cho thao tác.
        employees = EmployeeManager(departments)  # Lưu danh sách nhân viên dùng cho thao tác.
        departments.set_employee_manager(employees)  # Liên kết hai bộ quản lý để kiểm tra ràng buộc.

        def persist():  # Định nghĩa hàm persist để thực hiện chức năng.
            self.storage.save(  # Gọi phương thức save để thực hiện thao tác.
                departments.get_all_departments(), employees.get_all_employees()  # Gửi danh sách phòng ban và nhân viên vào bộ lưu CSV.
            )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

        departments.set_change_callback(persist)  # Tự lưu dữ liệu sau khi phòng ban thay đổi.
        employees.set_change_callback(persist)  # Tự lưu dữ liệu sau khi nhân viên thay đổi.
        departments.add_department(Department("D01", "Kế toán"))  # Thêm phòng ban mẫu và kích hoạt tự lưu.
        employees.add_employee(FullTimeEmployee("E01", "An", "D01", 1000))  # Thêm nhân viên mẫu và kích hoạt tự lưu.
        employees.update_employee("E01", base_salary=1200)  # Lưu kết quả vào update_employee("E01", base_salary để dùng tiếp.

        loaded_departments, loaded_employees = self.storage.load()  # Lưu kết quả vào loaded_departments, loaded_employees để dùng tiếp.
        self.assertEqual(loaded_departments[0].department_id, "D01")  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertEqual(loaded_employees[0].base_salary, 1200)  # So sánh kết quả thực tế với kết quả mong đợi.

        employees.delete_employee("E01")  # Xóa nhân viên và lưu danh sách mới.
        departments.delete_department("D01")  # Xóa phòng ban sau khi không còn nhân viên.
        self.assertEqual(self.storage.load(), ([], []))  # So sánh kết quả thực tế với kết quả mong đợi.

    def test_csv04_export_report_contains_salary_and_department_name(self):  # Kiểm tra báo cáo CSV có tên phòng ban và mức lương.
        departments = [Department("D01", "Kế toán")]  # Lưu danh sách phòng ban dùng cho thao tác.
        employees = [FullTimeEmployee("E01", "An", "D01", 1000, 100)]  # Lưu danh sách nhân viên dùng cho thao tác.

        result_path = self.storage.export_payroll_report(departments, employees)  # Lưu kết quả vào result_path để dùng tiếp.

        with result_path.open(encoding="utf-8-sig", newline="") as source:  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            rows = list(csv.DictReader(source))  # Lưu các dòng dữ liệu cần ghi hoặc hiển thị.
        self.assertEqual(rows[0]["department_name"], "Kế toán")  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertEqual(rows[0]["salary"], "1100.0")  # So sánh kết quả thực tế với kết quả mong đợi.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
    unittest.main()  # Chạy toàn bộ bài kiểm thử trong tệp này.
