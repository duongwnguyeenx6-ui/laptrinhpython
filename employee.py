"""Mô hình nhân viên và các loại nhân viên.

Phụ trách: Nguyễn Tùng Dương.
"""

from abc import ABC, abstractmethod  # Dùng lớp cơ sở trừu tượng và phương thức bắt buộc.
from datetime import date  # Lấy ngày hiện tại để kiểm tra năm sinh.
import math  # Kiểm tra số có hữu hạn hay không.
from typing import Optional  # Khai báo kiểu dữ liệu cho biến và hàm.


def _require_text(value: str, field_name: str) -> str:  # Kiểm tra và làm sạch chuỗi bắt buộc.
    if not isinstance(value, str):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
        raise TypeError(f"{field_name} phải là chuỗi")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    value = value.strip()  # Lưu giá trị sau khi được kiểm tra.
    if not value:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
        raise ValueError(f"{field_name} không được để trống")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    return value  # Trả kết quả của thao tác hiện tại.


def _require_non_negative_number(value: float, field_name: str) -> float:  # Kiểm tra số hữu hạn và không âm.
    if isinstance(value, bool) or not isinstance(value, (int, float)):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
        raise TypeError(f"{field_name} phải là số")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    number = float(value)  # Lưu giá trị số đã xác thực.
    if not math.isfinite(number) or number < 0:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
        raise ValueError(f"{field_name} phải là số hữu hạn không âm")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    return number  # Trả kết quả của thao tác hiện tại.


class Employee(ABC):  # Khai báo lớp cơ sở trừu tượng cho nhân viên.
    """Lớp cơ sở trừu tượng chứa dữ liệu chung của nhân viên."""

    def __init__(  # Khởi tạo dữ liệu và kiểm tra đầu vào của đối tượng.
        self,  # Đối tượng nhân viên đang được khởi tạo.
        employee_id: str,  # Nhận mã định danh nhân viên.
        name: Optional[str] = None,  # Lưu tên hoặc từ khóa đang xử lý.
        department_id: Optional[str] = None,  # Lưu mã phòng ban của nhân viên hiện tại.
        *,  # Bắt đầu nhóm tham số chỉ truyền bằng tên.
        full_name: Optional[str] = None,  # Lưu họ tên nhân viên.
        birth_year: Optional[int] = None,  # Lưu năm sinh đã đọc từ CSV.
    ) -> None:  # Kết thúc khai báo hàm khởi tạo.
        self.employee_id = employee_id  # Lưu mã nhân viên cần xử lý.
        self.name = full_name if full_name is not None else name  # Lưu tên hoặc từ khóa đang xử lý.
        self.department_id = department_id  # Lưu mã phòng ban của nhân viên hiện tại.
        self.birth_year = birth_year  # Lưu năm sinh đã đọc từ CSV.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def employee_id(self) -> str:  # Định nghĩa hàm employee_id để thực hiện chức năng.
        return self._employee_id  # Trả kết quả của thao tác hiện tại.

    @employee_id.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def employee_id(self, value: str) -> None:  # Định nghĩa hàm employee_id để thực hiện chức năng.
        self._employee_id = _require_text(value, "Mã nhân viên")  # Lưu giá trị nội bộ _employee_id.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def name(self) -> str:  # Định nghĩa hàm name để thực hiện chức năng.
        return self._name  # Trả kết quả của thao tác hiện tại.

    @name.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def name(self, value: str) -> None:  # Định nghĩa hàm name để thực hiện chức năng.
        self._name = _require_text(value, "Họ tên")  # Lưu giá trị nội bộ _name.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def full_name(self) -> str:  # Định nghĩa hàm full_name để thực hiện chức năng.
        return self.name  # Trả kết quả của thao tác hiện tại.

    @full_name.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def full_name(self, value: str) -> None:  # Định nghĩa hàm full_name để thực hiện chức năng.
        self.name = value  # Lưu tên hoặc từ khóa đang xử lý.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def department_id(self) -> str:  # Định nghĩa hàm department_id để thực hiện chức năng.
        return self._department_id  # Trả kết quả của thao tác hiện tại.

    @department_id.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def department_id(self, value: str) -> None:  # Định nghĩa hàm department_id để thực hiện chức năng.
        self._department_id = _require_text(value, "Mã phòng ban")  # Lưu giá trị nội bộ _department_id.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def birth_year(self) -> Optional[int]:  # Định nghĩa hàm birth_year để thực hiện chức năng.
        return self._birth_year  # Trả kết quả của thao tác hiện tại.

    @birth_year.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def birth_year(self, value: Optional[int]) -> None:  # Định nghĩa hàm birth_year để thực hiện chức năng.
        if value is None:  # Kiểm tra giá trị có bị thiếu hay không.
            self._birth_year = None  # Lưu giá trị nội bộ _birth_year.
            return  # Trả kết quả của thao tác hiện tại.
        if isinstance(value, bool) or not isinstance(value, int):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
            raise TypeError("Năm sinh phải là số nguyên")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        if not 1900 <= value <= date.today().year - 15:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            raise ValueError("Năm sinh không hợp lệ hoặc nhân viên chưa đủ 15 tuổi")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        self._birth_year = value  # Lưu giá trị nội bộ _birth_year.

    @abstractmethod  # Bắt buộc lớp con tự cài đặt phương thức này.
    def calculate_salary(self) -> float:  # Tính lương theo công thức của loại nhân viên.
        """Tính lương theo loại nhân viên."""
        raise NotImplementedError  # Báo lỗi để từ chối dữ liệu không hợp lệ.

    def display_info(self) -> str:  # Tạo chuỗi thông tin nhân viên để hiển thị.
        """Trả về thông tin nhân viên để hiển thị hoặc ghi báo cáo."""
        return (  # Trả kết quả của thao tác hiện tại.
            f"{self.employee_id} | {self.full_name} | {self.birth_year or 'N/A'} | "  # Ghép mã, tên, năm sinh và mã phòng ban vào thông tin hiển thị.
            f"{self.department_id} | {self.calculate_salary():g} VND"  # Bổ sung phòng ban và mức lương vào thông tin hiển thị.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    def __str__(self) -> str:  # Trả về cách hiển thị dễ đọc của đối tượng.
        return self.display_info()  # Trả kết quả của thao tác hiện tại.


class FullTimeEmployee(Employee):  # Khai báo nhân viên toàn thời gian.
    """Nhân viên toàn thời gian: lương tháng cộng phụ cấp."""

    def __init__(  # Khởi tạo dữ liệu và kiểm tra đầu vào của đối tượng.
        self,  # Đối tượng nhân viên đang được khởi tạo.
        employee_id: str,  # Nhận mã định danh nhân viên.
        name: Optional[str] = None,  # Lưu tên hoặc từ khóa đang xử lý.
        department_id: Optional[str] = None,  # Lưu mã phòng ban của nhân viên hiện tại.
        monthly_salary: Optional[float] = None,  # Lưu kết quả vào monthly_salary để dùng tiếp.
        allowance: float = 0,  # Lưu mức phụ cấp của nhân viên toàn thời gian.
        *,  # Bắt đầu nhóm tham số chỉ truyền bằng tên.
        full_name: Optional[str] = None,  # Lưu họ tên nhân viên.
        birth_year: Optional[int] = None,  # Lưu năm sinh đã đọc từ CSV.
        base_salary: Optional[float] = None,  # Lưu kết quả vào base_salary để dùng tiếp.
    ) -> None:  # Kết thúc khai báo hàm khởi tạo.
        super().__init__(  # Khởi tạo phần dữ liệu dùng chung của lớp cha.
            employee_id,  # Truyền mã nhân viên cho lớp cha.
            name,  # Truyền họ tên cho lớp cha.
            department_id,  # Truyền mã phòng ban cho lớp cha.
            full_name=full_name,  # Lưu họ tên nhân viên.
            birth_year=birth_year,  # Lưu năm sinh đã đọc từ CSV.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        salary = base_salary if base_salary is not None else monthly_salary  # Lưu mức lương cần kiểm tra.
        if salary is None:  # Kiểm tra giá trị có bị thiếu hay không.
            raise TypeError("Cần cung cấp lương cơ bản")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        self.monthly_salary = salary  # Lưu kết quả vào monthly_salary để dùng tiếp.
        self.allowance = allowance  # Lưu mức phụ cấp của nhân viên toàn thời gian.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def monthly_salary(self) -> float:  # Định nghĩa hàm monthly_salary để thực hiện chức năng.
        return self._monthly_salary  # Trả kết quả của thao tác hiện tại.

    @monthly_salary.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def monthly_salary(self, value: float) -> None:  # Định nghĩa hàm monthly_salary để thực hiện chức năng.
        self._monthly_salary = _require_non_negative_number(value, "Lương tháng")  # Lưu giá trị nội bộ _monthly_salary.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def base_salary(self) -> float:  # Định nghĩa hàm base_salary để thực hiện chức năng.
        return self.monthly_salary  # Trả kết quả của thao tác hiện tại.

    @base_salary.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def base_salary(self, value: float) -> None:  # Định nghĩa hàm base_salary để thực hiện chức năng.
        self.monthly_salary = value  # Lưu kết quả vào monthly_salary để dùng tiếp.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def allowance(self) -> float:  # Định nghĩa hàm allowance để thực hiện chức năng.
        return self._allowance  # Trả kết quả của thao tác hiện tại.

    @allowance.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def allowance(self, value: float) -> None:  # Định nghĩa hàm allowance để thực hiện chức năng.
        self._allowance = _require_non_negative_number(value, "Phụ cấp")  # Lưu giá trị nội bộ _allowance.

    def calculate_salary(self) -> float:  # Tính lương theo công thức của loại nhân viên.
        return round(self.monthly_salary + self.allowance, 2)  # Trả kết quả của thao tác hiện tại.


class PartTimeEmployee(Employee):  # Khai báo nhân viên bán thời gian.
    """Nhân viên bán thời gian: đơn giá theo giờ nhân số giờ làm."""

    def __init__(  # Khởi tạo dữ liệu và kiểm tra đầu vào của đối tượng.
        self,  # Đối tượng nhân viên đang được khởi tạo.
        employee_id: str,  # Nhận mã định danh nhân viên.
        name: Optional[str] = None,  # Lưu tên hoặc từ khóa đang xử lý.
        department_id: Optional[str] = None,  # Lưu mã phòng ban của nhân viên hiện tại.
        hourly_rate: Optional[float] = None,  # Lưu đơn giá làm việc theo giờ.
        hours_worked: Optional[float] = None,  # Lưu tổng số giờ làm.
        *,  # Bắt đầu nhóm tham số chỉ truyền bằng tên.
        full_name: Optional[str] = None,  # Lưu họ tên nhân viên.
        birth_year: Optional[int] = None,  # Lưu năm sinh đã đọc từ CSV.
        base_salary: float = 0,  # Lưu kết quả vào base_salary để dùng tiếp.
    ) -> None:  # Kết thúc khai báo hàm khởi tạo.
        super().__init__(  # Khởi tạo phần dữ liệu dùng chung của lớp cha.
            employee_id,  # Truyền mã nhân viên cho lớp cha.
            name,  # Truyền họ tên cho lớp cha.
            department_id,  # Truyền mã phòng ban cho lớp cha.
            full_name=full_name,  # Lưu họ tên nhân viên.
            birth_year=birth_year,  # Lưu năm sinh đã đọc từ CSV.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        if hourly_rate is None or hours_worked is None:  # Kiểm tra giá trị có bị thiếu hay không.
            raise TypeError("Cần cung cấp đơn giá theo giờ và số giờ làm")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        self.hourly_rate = hourly_rate  # Lưu đơn giá làm việc theo giờ.
        self.hours_worked = hours_worked  # Lưu tổng số giờ làm.
        self.base_salary = base_salary  # Lưu kết quả vào base_salary để dùng tiếp.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def hourly_rate(self) -> float:  # Định nghĩa hàm hourly_rate để thực hiện chức năng.
        return self._hourly_rate  # Trả kết quả của thao tác hiện tại.

    @hourly_rate.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def hourly_rate(self, value: float) -> None:  # Định nghĩa hàm hourly_rate để thực hiện chức năng.
        self._hourly_rate = _require_non_negative_number(value, "Đơn giá theo giờ")  # Lưu giá trị nội bộ _hourly_rate.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def hours_worked(self) -> float:  # Định nghĩa hàm hours_worked để thực hiện chức năng.
        return self._hours_worked  # Trả kết quả của thao tác hiện tại.

    @hours_worked.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def hours_worked(self, value: float) -> None:  # Định nghĩa hàm hours_worked để thực hiện chức năng.
        self._hours_worked = _require_non_negative_number(value, "Số giờ làm")  # Lưu giá trị nội bộ _hours_worked.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def base_salary(self) -> float:  # Định nghĩa hàm base_salary để thực hiện chức năng.
        return self._base_salary  # Trả kết quả của thao tác hiện tại.

    @base_salary.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def base_salary(self, value: float) -> None:  # Định nghĩa hàm base_salary để thực hiện chức năng.
        self._base_salary = _require_non_negative_number(value, "Lương cơ bản")  # Lưu giá trị nội bộ _base_salary.

    def calculate_salary(self) -> float:  # Tính lương theo công thức của loại nhân viên.
        return round(self.hourly_rate * self.hours_worked, 2)  # Trả kết quả của thao tác hiện tại.
