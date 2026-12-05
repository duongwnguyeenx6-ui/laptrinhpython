"""Đọc/ghi tự động dữ liệu CSV và xuất báo cáo quỹ lương.

Phụ trách: Nguyễn Tùng Dương (tích hợp lưu trữ).
"""

import csv  # Đọc và ghi dữ liệu theo định dạng CSV.
from pathlib import Path  # Thao tác đường dẫn tệp theo cách đa nền tảng.
from typing import Any, Iterable, List, Tuple  # Khai báo kiểu dữ liệu cho biến và hàm.

from department import Department, DepartmentManager  # Nạp lớp phòng ban dùng trong mô-đun này.
from employee import Employee, FullTimeEmployee, PartTimeEmployee  # Nạp lớp nhân viên dùng trong mô-đun này.
from employee_manager import EmployeeManager  # Nạp lớp quản lý nhân viên.


class CsvStorage:  # Quản lý đọc, ghi dữ liệu và xuất báo cáo CSV.
    """Lưu dữ liệu phòng ban và nhân viên vào một tệp CSV duy nhất."""

    HEADERS = (  # Lưu kết quả vào HEADERS để dùng tiếp.
        "record_type",  # Tên cột phân biệt dòng phòng ban và dòng nhân viên.
        "department_id",  # Tên cột lưu mã phòng ban.
        "department_name",  # Tên cột lưu tên phòng ban.
        "employee_id",  # Tên cột lưu mã nhân viên.
        "employee_type",  # Tên cột lưu loại nhân viên trong báo cáo.
        "full_name",  # Tên cột lưu họ tên nhân viên.
        "birth_year",  # Tên cột lưu năm sinh.
        "base_salary",  # Tên cột lưu lương cơ bản.
        "allowance",  # Tên cột lưu phụ cấp.
        "hours_worked",  # Tên cột lưu số giờ làm.
        "hourly_rate",  # Tên cột lưu đơn giá theo giờ.
    )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
    REPORT_HEADERS = (  # Lưu kết quả vào REPORT_HEADERS để dùng tiếp.
        "employee_id",  # Tên cột lưu mã nhân viên.
        "full_name",  # Tên cột lưu họ tên nhân viên.
        "birth_year",  # Tên cột lưu năm sinh.
        "department_id",  # Tên cột lưu mã phòng ban.
        "department_name",  # Tên cột lưu tên phòng ban.
        "employee_type",  # Tên cột lưu loại nhân viên trong báo cáo.
        "base_salary",  # Tên cột lưu lương cơ bản.
        "allowance",  # Tên cột lưu phụ cấp.
        "hours_worked",  # Tên cột lưu số giờ làm.
        "hourly_rate",  # Tên cột lưu đơn giá theo giờ.
        "salary",  # Tên cột lưu tổng lương đã tính.
    )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    def __init__(  # Khởi tạo dữ liệu và kiểm tra đầu vào của đối tượng.
        self,  # Đối tượng CsvStorage hiện tại.
        data_file: Path | str | None = None,  # Lưu kết quả vào data_file để dùng tiếp.
        report_file: Path | str | None = None,  # Lưu kết quả vào report_file để dùng tiếp.
    ) -> None:  # Kết thúc khai báo hàm không trả về dữ liệu.
        project_dir = Path(__file__).resolve().parent  # Lưu thư mục gốc của mô-đun.
        self.data_file = Path(data_file) if data_file else (  # Lưu kết quả vào data_file để dùng tiếp.
            project_dir / "data" / "employee_management.csv"  # Dùng tệp dữ liệu mặc định trong thư mục data.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        self.report_file = Path(report_file) if report_file else (  # Lưu kết quả vào report_file để dùng tiếp.
            project_dir / "exports" / "payroll_report.csv"  # Dùng tệp báo cáo mặc định trong thư mục exports.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    def load(self) -> Tuple[List[Department], List[Employee]]:  # Đọc và kiểm tra phòng ban cùng nhân viên trong CSV.
        """Đọc và xác thực toàn bộ dữ liệu; file chưa tồn tại được coi là mới."""
        if not self.data_file.exists():  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            return [], []  # Trả kết quả của thao tác hiện tại.

        departments: List[Department] = []  # Lưu danh sách phòng ban dùng cho thao tác.
        employees: List[Employee] = []  # Lưu danh sách nhân viên dùng cho thao tác.
        department_manager = DepartmentManager()  # Lưu bộ quản lý phòng ban liên quan.
        employee_manager = EmployeeManager(department_manager)  # Lưu đối tượng quản lý nhân viên.
        department_manager.set_employee_manager(employee_manager)  # Dùng bộ quản lý để xác minh dữ liệu CSV nhất quán.

        with self.data_file.open("r", encoding="utf-8-sig", newline="") as source:  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
            reader = csv.DictReader(source)  # Đọc từng dòng dữ liệu CSV.
            if tuple(reader.fieldnames or ()) != self.HEADERS:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
                raise ValueError(  # Báo lỗi để từ chối dữ liệu không hợp lệ.
                    f"Tệp {self.data_file} có tiêu đề CSV không đúng định dạng."  # Báo lỗi nếu tiêu đề CSV không khớp cấu trúc yêu cầu.
                )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
            records = list(enumerate(reader, start=2))  # Lưu các dòng CSV kèm số thứ tự.

        for line_number, row in records:  # Lặp qua từng phần tử cần xử lý.
            if None in row:  # Kiểm tra phần tử có nằm trong tập dữ liệu không.
                raise ValueError(f"Dữ liệu CSV dòng {line_number} có thừa cột.")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
            if row["record_type"] != "department":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
                continue  # Chuyển sang phần tử kế tiếp của vòng lặp.
            try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
                department = Department(row["department_id"], row["department_name"])  # Lưu phòng ban đang được kiểm tra.
                department_manager.add_department(department)  # Kiểm tra mã duy nhất rồi nạp phòng ban.
                departments.append(department)  # Thêm dữ liệu vào danh sách.
            except (KeyError, TypeError, ValueError) as error:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
                raise ValueError(  # Báo lỗi để từ chối dữ liệu không hợp lệ.
                    f"Dữ liệu CSV dòng {line_number} không hợp lệ: {error}"  # Báo số dòng CSV gây lỗi để dễ sửa dữ liệu.
                ) from error  # Giữ nguyên lỗi gốc để tiện tìm nguyên nhân.

        for line_number, row in records:  # Lặp qua từng phần tử cần xử lý.
            if row["record_type"] == "department":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
                continue  # Chuyển sang phần tử kế tiếp của vòng lặp.
            try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
                record_type = row["record_type"]  # Xác định loại bản ghi CSV.
                if record_type not in ("full_time", "part_time"):  # Kiểm tra phần tử có nằm trong tập dữ liệu không.
                    raise ValueError(f"loại bản ghi không hợp lệ: {record_type!r}")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
                employee = self._employee_from_row(row, record_type)  # Lưu nhân viên đang được kiểm tra.
                employee_manager.add_employee(employee)  # Kiểm tra mã và phòng ban rồi nạp nhân viên.
                employees.append(employee)  # Thêm dữ liệu vào danh sách.
            except (KeyError, TypeError, ValueError) as error:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
                raise ValueError(  # Báo lỗi để từ chối dữ liệu không hợp lệ.
                    f"Dữ liệu CSV dòng {line_number} không hợp lệ: {error}"  # Báo số dòng CSV gây lỗi để dễ sửa dữ liệu.
                ) from error  # Giữ nguyên lỗi gốc để tiện tìm nguyên nhân.
        return departments, employees  # Trả kết quả của thao tác hiện tại.

    def save(  # Lưu toàn bộ phòng ban và nhân viên vào CSV.
        self,  # Đối tượng CsvStorage hiện tại.
        departments: Iterable[Department],  # Nhận danh sách phòng ban cần ghi hoặc xuất.
        employees: Iterable[Employee],  # Nhận danh sách nhân viên cần ghi hoặc xuất.
    ) -> None:  # Kết thúc khai báo hàm không trả về dữ liệu.
        """Ghi dữ liệu hiện tại atomically để tránh tệp dở dang nếu ghi lỗi."""
        rows = [self._department_row(department) for department in departments]  # Lưu các dòng dữ liệu cần ghi hoặc hiển thị.
        rows.extend(self._employee_row(employee) for employee in employees)  # Thêm dữ liệu vào danh sách.
        self._write_csv(self.data_file, self.HEADERS, rows)  # Gọi phương thức _write_csv để thực hiện thao tác.

    def export_payroll_report(  # Xuất bảng lương ra tệp CSV.
        self,  # Đối tượng CsvStorage hiện tại.
        departments: Iterable[Department],  # Nhận danh sách phòng ban cần ghi hoặc xuất.
        employees: Iterable[Employee],  # Nhận danh sách nhân viên cần ghi hoặc xuất.
    ) -> Path:  # Kết thúc khai báo hàm trả đường dẫn tệp.
        """Xuất bảng lương CSV tại report_file và trả về đường dẫn tệp."""
        department_names = {  # Tạo bảng tra tên phòng ban theo mã.
            department.department_id: department.department_name  # Lập ánh xạ mã phòng ban sang tên phòng ban.
            for department in departments  # Lặp qua từng phần tử cần xử lý.
        }  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        rows = []  # Lưu các dòng dữ liệu cần ghi hoặc hiển thị.
        for employee in employees:  # Lặp qua từng phần tử cần xử lý.
            if isinstance(employee, FullTimeEmployee):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
                kind = "Toàn thời gian"  # Lưu loại nhân viên đang xử lý.
                allowance = employee.allowance  # Lưu mức phụ cấp của nhân viên toàn thời gian.
                hours_worked = ""  # Lưu tổng số giờ làm.
                hourly_rate = ""  # Lưu đơn giá làm việc theo giờ.
            elif isinstance(employee, PartTimeEmployee):  # Kiểm tra điều kiện kế tiếp nếu nhánh trước sai.
                kind = "Bán thời gian"  # Lưu loại nhân viên đang xử lý.
                allowance = ""  # Lưu mức phụ cấp của nhân viên toàn thời gian.
                hours_worked = employee.hours_worked  # Lưu tổng số giờ làm.
                hourly_rate = employee.hourly_rate  # Lưu đơn giá làm việc theo giờ.
            else:  # Xử lý trường hợp các điều kiện trước đều sai.
                raise TypeError(f"Loại nhân viên không hỗ trợ: {type(employee).__name__}")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
            rows.append(  # Thêm dữ liệu vào danh sách.
                {  # Bắt đầu tạo danh sách hoặc từ điển dữ liệu.
                    "employee_id": employee.employee_id,  # Lưu mã nhân viên.
                    "full_name": employee.full_name,  # Lưu họ tên nhân viên.
                    "birth_year": employee.birth_year or "",  # Lưu năm sinh nhân viên.
                    "department_id": employee.department_id,  # Lưu mã phòng ban.
                    "department_name": department_names.get(employee.department_id, ""),  # Ghi tên phòng ban.
                    "employee_type": kind,  # Ghi loại nhân viên.
                    "base_salary": employee.base_salary,  # Lưu lương cơ bản.
                    "allowance": allowance,  # Lưu phụ cấp.
                    "hours_worked": hours_worked,  # Lưu số giờ làm.
                    "hourly_rate": hourly_rate,  # Lưu đơn giá theo giờ.
                    "salary": employee.calculate_salary(),  # Ghi mức lương đã tính.
                }  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
            )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        self._write_csv(self.report_file, self.REPORT_HEADERS, rows)  # Gọi phương thức _write_csv để thực hiện thao tác.
        return self.report_file  # Trả kết quả của thao tác hiện tại.

    def __str__(self) -> str:  # Trả về cách hiển thị dễ đọc của đối tượng.
        return f"CsvStorage({self.data_file})"  # Trả kết quả của thao tác hiện tại.

    @staticmethod  # Đánh dấu phương thức không cần đối tượng self.
    def _employee_from_row(row: dict[str, Any], record_type: str) -> Employee:  # Tạo đúng loại nhân viên từ một dòng CSV.
        employee_id = row["employee_id"]  # Lưu mã nhân viên cần xử lý.
        full_name = row["full_name"]  # Lưu họ tên nhân viên.
        department_id = row["department_id"]  # Lưu mã phòng ban của nhân viên hiện tại.
        birth_year = int(row["birth_year"]) if row["birth_year"] else None  # Lưu năm sinh đã đọc từ CSV.
        if record_type == "full_time":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            return FullTimeEmployee(  # Trả kết quả của thao tác hiện tại.
                employee_id=employee_id,  # Lưu mã nhân viên cần xử lý.
                full_name=full_name,  # Lưu họ tên nhân viên.
                birth_year=birth_year,  # Lưu năm sinh đã đọc từ CSV.
                department_id=department_id,  # Lưu mã phòng ban của nhân viên hiện tại.
                base_salary=float(row["base_salary"]),  # Lưu kết quả vào base_salary để dùng tiếp.
                allowance=float(row["allowance"]),  # Lưu mức phụ cấp của nhân viên toàn thời gian.
            )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        return PartTimeEmployee(  # Trả kết quả của thao tác hiện tại.
            employee_id=employee_id,  # Lưu mã nhân viên cần xử lý.
            full_name=full_name,  # Lưu họ tên nhân viên.
            birth_year=birth_year,  # Lưu năm sinh đã đọc từ CSV.
            department_id=department_id,  # Lưu mã phòng ban của nhân viên hiện tại.
            base_salary=float(row["base_salary"]),  # Lưu kết quả vào base_salary để dùng tiếp.
            hours_worked=float(row["hours_worked"]),  # Lưu tổng số giờ làm.
            hourly_rate=float(row["hourly_rate"]),  # Lưu đơn giá làm việc theo giờ.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    @classmethod  # Cho phép phương thức nhận lớp làm tham số đầu tiên.
    def _department_row(cls, department: Department) -> dict[str, Any]:  # Chuyển phòng ban thành một dòng CSV.
        if not isinstance(department, Department):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
            raise TypeError("Danh sách phòng ban chứa phần tử không hợp lệ")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        return {  # Trả kết quả của thao tác hiện tại.
            "record_type": "department",  # Ghi loại bản ghi để phân biệt dữ liệu.
            "department_id": department.department_id,  # Lưu mã phòng ban.
            "department_name": department.department_name,  # Ghi tên phòng ban.
            "employee_id": "",  # Lưu mã nhân viên.
            "employee_type": "",  # Ghi loại nhân viên.
            "full_name": "",  # Lưu họ tên nhân viên.
            "birth_year": "",  # Lưu năm sinh nhân viên.
            "base_salary": "",  # Lưu lương cơ bản.
            "allowance": "",  # Lưu phụ cấp.
            "hours_worked": "",  # Lưu số giờ làm.
            "hourly_rate": "",  # Lưu đơn giá theo giờ.
        }  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    @classmethod  # Cho phép phương thức nhận lớp làm tham số đầu tiên.
    def _employee_row(cls, employee: Employee) -> dict[str, Any]:  # Chuyển nhân viên thành một dòng CSV.
        if isinstance(employee, FullTimeEmployee):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
            record_type = "full_time"  # Xác định loại bản ghi CSV.
            allowance = employee.allowance  # Lưu mức phụ cấp của nhân viên toàn thời gian.
            hours_worked = ""  # Lưu tổng số giờ làm.
            hourly_rate = ""  # Lưu đơn giá làm việc theo giờ.
        elif isinstance(employee, PartTimeEmployee):  # Kiểm tra điều kiện kế tiếp nếu nhánh trước sai.
            record_type = "part_time"  # Xác định loại bản ghi CSV.
            allowance = ""  # Lưu mức phụ cấp của nhân viên toàn thời gian.
            hours_worked = employee.hours_worked  # Lưu tổng số giờ làm.
            hourly_rate = employee.hourly_rate  # Lưu đơn giá làm việc theo giờ.
        else:  # Xử lý trường hợp các điều kiện trước đều sai.
            raise TypeError(f"Loại nhân viên không hỗ trợ: {type(employee).__name__}")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        return {  # Trả kết quả của thao tác hiện tại.
            "record_type": record_type,  # Ghi loại bản ghi để phân biệt dữ liệu.
            "department_id": employee.department_id,  # Lưu mã phòng ban.
            "department_name": "",  # Ghi tên phòng ban.
            "employee_id": employee.employee_id,  # Lưu mã nhân viên.
            "employee_type": record_type,  # Ghi loại nhân viên.
            "full_name": employee.full_name,  # Lưu họ tên nhân viên.
            "birth_year": employee.birth_year or "",  # Lưu năm sinh nhân viên.
            "base_salary": employee.base_salary,  # Lưu lương cơ bản.
            "allowance": allowance,  # Lưu phụ cấp.
            "hours_worked": hours_worked,  # Lưu số giờ làm.
            "hourly_rate": hourly_rate,  # Lưu đơn giá theo giờ.
        }  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    @staticmethod  # Đánh dấu phương thức không cần đối tượng self.
    def _write_csv(path: Path, headers: Iterable[str], rows: Iterable[dict[str, Any]]) -> None:  # Ghi CSV qua tệp tạm để tránh dữ liệu dở dang.
        path.parent.mkdir(parents=True, exist_ok=True)  # Lưu kết quả vào mkdir(parents để dùng tiếp.
        temporary_path = path.with_name(f"{path.name}.tmp")  # Lưu đường dẫn tệp tạm trước khi thay thế.
        try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
            with temporary_path.open("w", encoding="utf-8-sig", newline="") as target:  # Mở phạm vi dùng tài nguyên hoặc giả lập kiểm thử.
                writer = csv.DictWriter(target, fieldnames=headers)  # Ghi tiêu đề và các dòng vào CSV.
                writer.writeheader()  # Ghi dòng tiêu đề vào tệp CSV.
                writer.writerows(rows)  # Ghi một dòng dữ liệu vào tệp CSV.
            temporary_path.replace(path)  # Thực hiện thao tác trên đối tượng dữ liệu.
        except (OSError, csv.Error) as error:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
            if temporary_path.exists():  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
                temporary_path.unlink()  # Thực hiện thao tác trên đối tượng dữ liệu.
            raise OSError(f"Không thể ghi tệp CSV {path}: {error}") from error  # Báo lỗi để từ chối dữ liệu không hợp lệ.
