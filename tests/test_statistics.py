import unittest  # Tạo và chạy các bài kiểm thử tự động.

from department import Department, DepartmentManager  # Nạp lớp phòng ban dùng trong mô-đun này.
from employee import FullTimeEmployee, PartTimeEmployee  # Nạp lớp nhân viên dùng trong mô-đun này.
from employee_manager import EmployeeManager  # Nạp lớp quản lý nhân viên.
from employee_statistics import EmployeeStatistics  # Nạp thành phần employee_statistics cần dùng.


class EmployeeStatisticsTests(unittest.TestCase):  # Nhóm các bài kiểm thử chức năng thống kê.
    def setUp(self):  # Tạo dữ liệu ban đầu dùng trong bài kiểm thử.
        departments = DepartmentManager()  # Lưu danh sách phòng ban dùng cho thao tác.
        departments.add_department(Department("D01", "Kế toán"))  # Thêm phòng ban mẫu và kích hoạt tự lưu.
        departments.add_department(Department("D02", "Nhân sự"))  # Tạo phòng ban nhân sự để kiểm tra thống kê.
        manager = EmployeeManager(departments)  # Lưu bộ quản lý được dùng trong kiểm thử.
        manager.add_employee(FullTimeEmployee("E01", "Nguyen An", "D01", 1000))  # Tạo nhân viên toàn thời gian thứ nhất.
        manager.add_employee(FullTimeEmployee("E02", "Le Binh", "D01", 1000))  # Tạo nhân viên đồng hạng lương cao nhất.
        manager.add_employee(PartTimeEmployee("E03", "Tran Chi", "D02", 50, 10))  # Tạo nhân viên bán thời gian cho phòng nhân sự.
        self.manager = manager  # Lưu bộ quản lý được dùng trong kiểm thử.
        self.statistics = EmployeeStatistics(manager)  # Lưu kết quả vào statistics để dùng tiếp.

    def test_tk01_search_by_name_department_and_id(self):  # Kiểm tra tìm nhân viên theo tên, phòng ban và mã.
        self.assertEqual(  # So sánh kết quả thực tế với kết quả mong đợi.
            [employee.employee_id for employee in self.statistics.search_by_name("NGUYEN")],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
            ["E01"],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        self.assertEqual(  # So sánh kết quả thực tế với kết quả mong đợi.
            [employee.employee_id  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
             for employee in self.statistics.search_by_department("D01")],  # Lặp qua từng phần tử cần xử lý.
            ["E01", "E02"],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        from employee_statistics import find_by_id  # Nạp thành phần employee_statistics cần dùng.
        self.assertEqual(find_by_id(self.manager.get_all_employees(), "E02").name, "Le Binh")  # So sánh kết quả thực tế với kết quả mong đợi.

    def test_tk02_sort_by_salary_and_name_in_both_directions(self):  # Kiểm tra sắp xếp lương và tên theo cả hai chiều.
        self.assertEqual(  # So sánh kết quả thực tế với kết quả mong đợi.
            [employee.employee_id  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
             for employee in self.statistics.sort_employees("salary", descending=True)],  # Lặp qua từng phần tử cần xử lý.
            ["E01", "E02", "E03"],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        self.assertEqual(  # So sánh kết quả thực tế với kết quả mong đợi.
            [employee.employee_id  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
             for employee in self.statistics.sort_employees("salary")],  # Lặp qua từng phần tử cần xử lý.
            ["E03", "E01", "E02"],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        self.assertEqual(  # So sánh kết quả thực tế với kết quả mong đợi.
            [employee.name  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
             for employee in self.statistics.sort_employees("name", descending=True)],  # Lặp qua từng phần tử cần xử lý.
            ["Tran Chi", "Nguyen An", "Le Binh"],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        self.assertEqual(  # So sánh kết quả thực tế với kết quả mong đợi.
            [employee.name for employee in self.statistics.sort_employees("name")],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
            ["Le Binh", "Nguyen An", "Tran Chi"],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        with self.assertRaises(ValueError):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            self.statistics.sort_employees("age")  # Gọi phương thức sort_employees để thực hiện thao tác.

    def test_tk03_salary_and_department_report(self):  # Kiểm tra tổng lương, số lượng phòng ban và lương cao nhất.
        self.assertEqual(self.statistics.total_salary(), 2500)  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertEqual(self.statistics.count_by_department(), {"D01": 2, "D02": 1})  # So sánh kết quả thực tế với kết quả mong đợi.
        self.assertEqual(  # So sánh kết quả thực tế với kết quả mong đợi.
            [employee.employee_id for employee in self.statistics.highest_paid()],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
            ["E01", "E02"],  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
    unittest.main()  # Chạy toàn bộ bài kiểm thử trong tệp này.
