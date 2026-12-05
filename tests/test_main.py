from contextlib import redirect_stderr, redirect_stdout  # Cô lập output của ứng dụng khỏi test runner.
from io import StringIO  # Bộ đệm Unicode cho output tiếng Việt trong kiểm thử.
import tempfile  # Tạo thư mục tạm cho kiểm thử tệp.
import unittest  # Tạo và chạy các bài kiểm thử tự động.
from pathlib import Path  # Thao tác đường dẫn tệp theo cách đa nền tảng.
from unittest.mock import patch  # Tạo và chạy các bài kiểm thử tự động.

import main as application  # Nạp điểm khởi chạy để kiểm thử tích hợp.
from csv_storage import CsvStorage  # Nạp bộ lưu trữ CSV của ứng dụng.
from department import Department  # Nạp lớp phòng ban dùng trong mô-đun này.
from employee import FullTimeEmployee  # Nạp lớp nhân viên dùng trong mô-đun này.


class MainIntegrationTests(unittest.TestCase):  # Kiểm thử tích hợp điểm khởi chạy ứng dụng.
    def test_int03_application_wires_autosave_and_restores_data_on_restart(self):  # Kiểm tra tự lưu và khôi phục dữ liệu khi chạy lại.
        with tempfile.TemporaryDirectory() as directory:  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            root = Path(directory)  # Lấy thư mục tạm dùng cho kiểm thử.
            storage = CsvStorage(root / "data.csv", root / "report.csv")  # Lưu đối tượng đọc ghi CSV.
            menu_instances = []  # Ghi nhận các menu được tạo trong kiểm thử.

            def run_once(menu):  # Định nghĩa hàm run_once để thực hiện chức năng.
                menu_instances.append(menu)  # Thêm dữ liệu vào danh sách.
                if len(menu_instances) == 1:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
                    menu._department_manager.add_department(  # Thêm phòng ban trong lượt chạy đầu tiên.
                        Department("D01", "Kế toán")  # Tạo phòng ban kế toán mẫu.
                    )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
                    menu._employee_manager.add_employee(  # Thêm nhân viên trong lượt chạy đầu tiên.
                        FullTimeEmployee("E01", "An", "D01", 1000)  # Tạo nhân viên mẫu để kiểm tra khôi phục dữ liệu.
                    )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

            with redirect_stdout(StringIO()), redirect_stderr(StringIO()):  # Giữ output tiếng Việt khỏi test runner.
                with patch.object(application, "CsvStorage", return_value=storage):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
                    with patch.object(application.Menu, "run", run_once):  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
                        application.main()  # Giả lập thành phần bên ngoài để kiểm thử.
                        application.main()  # Giả lập thành phần bên ngoài để kiểm thử.

            restored_departments = (  # Lưu kết quả vào restored_departments để dùng tiếp.
                menu_instances[1]._department_manager.get_all_departments()  # Lấy danh sách phòng ban sau khi khởi động lại.
            )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
            restored_employees = menu_instances[1]._employee_manager.get_all_employees()  # Lưu kết quả vào restored_employees để dùng tiếp.
            self.assertEqual(restored_departments[0].department_id, "D01")  # So sánh kết quả thực tế với kết quả mong đợi.
            self.assertEqual(restored_employees[0].employee_id, "E01")  # So sánh kết quả thực tế với kết quả mong đợi.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
    unittest.main()  # Chạy toàn bộ bài kiểm thử trong tệp này.
