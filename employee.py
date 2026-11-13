from abc import ABC, abstractmethod  # ABC tạo lớp trừu tượng; abstractmethod đánh dấu hàm lớp con phải viết.
import math  # math.isfinite giúp kiểm tra số có hữu hạn hay không.


def _require_text(value: str, field_name: str) -> str:  # Hàm kiểm tra một dữ liệu chữ bắt buộc.
    if not isinstance(value, str):  # Kiểm tra dữ liệu truyền vào có đúng kiểu chuỗi không.
        raise TypeError(f"{field_name} phải là chuỗi")  # Báo lỗi nếu người dùng truyền kiểu khác.

    value = value.strip()  # Bỏ khoảng trắng thừa ở đầu và cuối chuỗi.
    if not value:  # Kiểm tra chuỗi có rỗng sau khi đã bỏ khoảng trắng không.
        raise ValueError(f"{field_name} không được để trống")  # Báo lỗi nếu chuỗi rỗng.
    return value  # Trả về chuỗi hợp lệ để lưu vào nhân viên.


def _require_non_negative_number(value: float, field_name: str) -> float:  # Hàm kiểm tra dữ liệu số không âm.
    if isinstance(value, bool) or not isinstance(value, (int, float)):  # Loại bool và các giá trị không phải số.
        raise TypeError(f"{field_name} phải là số")  # Báo lỗi nếu dữ liệu không phải số.

    number = float(value)  # Đổi số nguyên thành số thực để xử lý thống nhất.
    if not math.isfinite(number) or number < 0:  # Từ chối NaN, vô cực và số âm.
        raise ValueError(f"{field_name} phải là số hữu hạn không âm")  # Báo lỗi nếu số không hợp lệ.
    return number  # Trả về số đã được kiểm tra.


class Employee(ABC):  # Lớp cha trừu tượng, lưu những thông tin chung của mọi nhân viên.
    def __init__(self, employee_id: str, name: str, department_id: str) -> None:  # Hàm tạo một nhân viên.
        self.employee_id = employee_id  # Lưu mã qua property để mã được kiểm tra.
        self.name = name  # Lưu tên qua property để tên được kiểm tra.
        self.department_id = department_id  # Lưu mã phòng ban qua property để kiểm tra.

    @property  # Cho phép đọc mã như thuộc tính public: employee.employee_id.
    def employee_id(self) -> str:  # Hàm getter lấy mã nhân viên từ nơi lưu nội bộ.
        return self._employee_id  # Trả về mã đã được lưu.

    @employee_id.setter  # Cho phép cập nhật mã bằng employee.employee_id = gia_tri.
    def employee_id(self, value: str) -> None:  # Hàm setter kiểm tra mã mới trước khi lưu.
        self._employee_id = _require_text(value, "Mã nhân viên")  # Lưu mã sau khi xác nhận mã là chuỗi không rỗng.

    @property  # Cho phép đọc tên qua thuộc tính public employee.name.
    def name(self) -> str:  # Hàm getter lấy tên từ nơi lưu nội bộ.
        return self._name  # Trả về tên đã được lưu.

    @name.setter  # Cho phép cập nhật tên qua employee.name = gia_tri.
    def name(self, value: str) -> None:  # Hàm setter kiểm tra tên mới trước khi lưu.
        self._name = _require_text(value, "Họ tên")  # Lưu tên sau khi bỏ khoảng trắng và xác nhận không rỗng.

    @property  # Cho phép đọc mã phòng ban qua thuộc tính public.
    def department_id(self) -> str:  # Hàm getter lấy mã phòng ban từ nơi lưu nội bộ.
        return self._department_id  # Trả về mã phòng ban đã lưu.

    @department_id.setter  # Cho phép cập nhật mã phòng ban qua thuộc tính public.
    def department_id(self, value: str) -> None:  # Hàm setter kiểm tra mã phòng ban mới.
        self._department_id = _require_text(value, "Mã phòng ban")  # Chỉ lưu mã phòng ban là chuỗi không rỗng.

    @abstractmethod  # Bắt buộc các lớp con tự cài đặt cách tính lương.
    def calculate_salary(self) -> float:  # Khai báo giao diện chung của hàm tính lương.
        raise NotImplementedError  # Báo rằng lớp cha không tự tính lương.


class FullTimeEmployee(Employee):  # Lớp nhân viên toàn thời gian kế thừa từ Employee.
    def __init__(  # Hàm tạo nhân viên toàn thời gian.
        self,  # self đại diện cho đối tượng nhân viên đang được tạo.
        employee_id: str,  # Mã định danh nhân viên.
        name: str,  # Họ tên nhân viên.
        department_id: str,  # Mã phòng ban nhân viên thuộc về.
        monthly_salary: float,  # Lương cơ bản theo tháng.
        allowance: float = 0,  # Phụ cấp, mặc định bằng 0 nếu không truyền vào.
    ) -> None:  # Hàm khởi tạo không trả về giá trị.
        super().__init__(employee_id, name, department_id)  # Gọi lớp cha để khởi tạo dữ liệu chung.
        self.monthly_salary = monthly_salary  # Lưu lương tháng qua setter để kiểm tra số liệu.
        self.allowance = allowance  # Lưu phụ cấp qua setter để kiểm tra số liệu.

    @property  # Cho phép đọc lương tháng như employee.monthly_salary.
    def monthly_salary(self) -> float:  # Hàm getter lấy lương tháng.
        return self._monthly_salary  # Trả về lương tháng được lưu nội bộ.

    @monthly_salary.setter  # Cho phép cập nhật lương tháng qua thuộc tính public.
    def monthly_salary(self, value: float) -> None:  # Hàm setter kiểm tra lương mới.
        self._monthly_salary = _require_non_negative_number(value, "Lương tháng")  # Chỉ lưu lương là số không âm.

    @property  # Cho phép đọc phụ cấp như employee.allowance.
    def allowance(self) -> float:  # Hàm getter lấy phụ cấp.
        return self._allowance  # Trả về phụ cấp được lưu nội bộ.

    @allowance.setter  # Cho phép cập nhật phụ cấp qua thuộc tính public.
    def allowance(self, value: float) -> None:  # Hàm setter kiểm tra phụ cấp mới.
        self._allowance = _require_non_negative_number(value, "Phụ cấp")  # Chỉ lưu phụ cấp là số không âm.

    def calculate_salary(self) -> float:  # Ghi đè hàm lớp cha để tính lương toàn thời gian.
        return round(self.monthly_salary + self.allowance, 2)  # Công thức ví dụ: lương tháng cộng phụ cấp.


class PartTimeEmployee(Employee):  # Lớp nhân viên bán thời gian cũng kế thừa từ Employee.
    def __init__(  # Hàm tạo nhân viên bán thời gian.
        self,  # self đại diện cho đối tượng nhân viên đang được tạo.
        employee_id: str,  # Mã định danh nhân viên.
        name: str,  # Họ tên nhân viên.
        department_id: str,  # Mã phòng ban nhân viên thuộc về.
        hourly_rate: float,  # Số tiền nhân viên nhận được cho mỗi giờ làm.
        hours_worked: float,  # Tổng số giờ nhân viên đã làm.
    ) -> None:  # Hàm khởi tạo không trả về giá trị.
        super().__init__(employee_id, name, department_id)  # Dùng lại phần khởi tạo dữ liệu chung của lớp cha.
        self.hourly_rate = hourly_rate  # Lưu đơn giá giờ qua setter để kiểm tra.
        self.hours_worked = hours_worked  # Lưu số giờ làm qua setter để kiểm tra.

    @property  # Cho phép đọc đơn giá giờ như employee.hourly_rate.
    def hourly_rate(self) -> float:  # Hàm getter lấy đơn giá giờ.
        return self._hourly_rate  # Trả về đơn giá giờ được lưu nội bộ.

    @hourly_rate.setter  # Cho phép cập nhật đơn giá giờ qua thuộc tính public.
    def hourly_rate(self, value: float) -> None:  # Hàm setter kiểm tra đơn giá mới.
        self._hourly_rate = _require_non_negative_number(value, "Đơn giá theo giờ")  # Chỉ lưu đơn giá là số không âm.

    @property  # Cho phép đọc số giờ làm như employee.hours_worked.
    def hours_worked(self) -> float:  # Hàm getter lấy tổng số giờ đã làm.
        return self._hours_worked  # Trả về số giờ làm được lưu nội bộ.

    @hours_worked.setter  # Cho phép cập nhật số giờ làm qua thuộc tính public.
    def hours_worked(self, value: float) -> None:  # Hàm setter kiểm tra số giờ mới.
        self._hours_worked = _require_non_negative_number(value, "Số giờ làm")  # Chỉ lưu số giờ là số không âm.

    def calculate_salary(self) -> float:  # Ghi đè hàm lớp cha để tính lương bán thời gian.
        return round(self.hourly_rate * self.hours_worked, 2)  # Công thức ví dụ: đơn giá giờ nhân số giờ làm.
