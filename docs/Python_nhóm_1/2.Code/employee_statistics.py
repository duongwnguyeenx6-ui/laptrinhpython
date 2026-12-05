"""Tìm kiếm, sắp xếp và thống kê nhân viên.

Phụ trách: Nguyễn Viết Quốc Tuấn.
"""

from decimal import Decimal  # Hỗ trợ tính toán tiền với kiểu Decimal.
import math  # Kiểm tra số có hữu hạn hay không.
from numbers import Real  # Kiểm tra các kiểu số được chấp nhận.
from typing import Any, Dict, Iterable, List, Optional  # Khai báo kiểu dữ liệu cho biến và hàm.


def _employees(items: Iterable[Any]) -> List[Any]:  # Chuẩn hóa dữ liệu đầu vào thành danh sách nhân viên.
    if items is None:  # Kiểm tra giá trị có bị thiếu hay không.
        raise TypeError("Danh sách nhân viên không được là None")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
        return list(items)  # Trả kết quả của thao tác hiện tại.
    except TypeError as error:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
        raise TypeError("employees phải là một iterable") from error  # Báo lỗi để từ chối dữ liệu không hợp lệ.


def _read(employee: Any, names: tuple[str, ...], label: str) -> Any:  # Đọc trường dữ liệu từ đối tượng hoặc từ điển.
    for name in names:  # Lặp qua từng phần tử cần xử lý.
        if isinstance(employee, dict) and name in employee:  # Kiểm tra kiểu dữ liệu trước khi xử lý.
            return employee[name]  # Trả kết quả của thao tác hiện tại.
        if hasattr(employee, name):  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            return getattr(employee, name)  # Trả kết quả của thao tác hiện tại.
    raise AttributeError(f"Không tìm thấy {label}: cần một trong {', '.join(names)}")  # Báo lỗi để từ chối dữ liệu không hợp lệ.


def _salary(employee: Any) -> int | float | Decimal:  # Lấy và xác thực mức lương của nhân viên.
    try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
        value = _read(employee, ("salary",), "mức lương")  # Lưu giá trị sau khi được kiểm tra.
    except AttributeError:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
        value = _read(employee, ("calculate_salary", "get_salary"), "mức lương")  # Lưu giá trị sau khi được kiểm tra.
    if callable(value):  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
        value = value()  # Lưu giá trị sau khi được kiểm tra.
    if isinstance(value, bool) or not isinstance(value, (Real, Decimal)):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
        raise TypeError("Mức lương phải là int, float hoặc Decimal")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    if not math.isfinite(float(value)):  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
        raise ValueError("Mức lương phải là số hữu hạn")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    return value  # Trả kết quả của thao tác hiện tại.


def find_by_id(employees: Iterable[Any], employee_id: Any) -> Optional[Any]:  # Tìm nhân viên theo mã chính xác.
    """Tìm theo mã nhân viên; không có kết quả thì trả về None."""
    for employee in _employees(employees):  # Lặp qua từng phần tử cần xử lý.
        if _read(employee, ("employee_id", "id"), "mã nhân viên") == employee_id:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            return employee  # Trả kết quả của thao tác hiện tại.
    return None  # Báo không tìm thấy kết quả phù hợp.


def find_by_name(employees: Iterable[Any], name: str) -> List[Any]:  # Tìm nhân viên theo một phần họ tên.
    """Tìm chuỗi con trong họ tên, không phân biệt chữ hoa/chữ thường."""
    if not isinstance(name, str):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
        raise TypeError("Từ khóa tên phải là chuỗi")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    keyword = name.strip().casefold()  # Lưu từ khóa sau khi chuẩn hóa.
    if not keyword:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
        raise ValueError("Từ khóa tên không được để trống")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    result = []  # Lưu kết quả để kiểm tra hoặc trả về.
    for employee in _employees(employees):  # Lặp qua từng phần tử cần xử lý.
        employee_name = _read(employee, ("name", "full_name"), "họ tên")  # Lưu họ tên đã đọc để tìm kiếm.
        if not isinstance(employee_name, str):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
            raise TypeError("Họ tên nhân viên phải là chuỗi")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        if keyword in employee_name.casefold():  # Kiểm tra phần tử có nằm trong tập dữ liệu không.
            result.append(employee)  # Thêm dữ liệu vào danh sách.
    return result  # Trả kết quả của thao tác hiện tại.


def find_by_department(employees: Iterable[Any], department_id: Any) -> List[Any]:  # Lọc nhân viên theo mã phòng ban.
    """Lọc nhân viên theo mã phòng ban."""
    return [  # Trả kết quả của thao tác hiện tại.
        employee  # Giữ nhân viên nếu mã phòng ban khớp.
        for employee in _employees(employees)  # Lặp qua từng phần tử cần xử lý.
        if _read(employee, ("department_id", "departmentId", "dept_id"),  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
                 "mã phòng ban") == department_id  # Chỉ giữ nhân viên thuộc đúng phòng ban.
    ]  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.


def sort_by_salary_desc(employees: Iterable[Any]) -> List[Any]:  # Sắp xếp nhân viên theo lương giảm dần.
    """Sắp xếp lương giảm dần, không thay đổi iterable ban đầu."""
    return sorted(_employees(employees), key=_salary, reverse=True)  # Trả kết quả của thao tác hiện tại.


def sort_by_name(employees: Iterable[Any], descending: bool = False) -> List[Any]:  # Sắp xếp nhân viên theo tên.
    """Sắp xếp theo tên; mặc định A-Z và có thể chọn Z-A."""
    items = _employees(employees)  # Lưu kết quả vào items để dùng tiếp.
    return sorted(  # Trả kết quả của thao tác hiện tại.
        items,  # Truyền danh sách bản sao vào hàm sắp xếp.
        key=lambda employee: _read(employee, ("name", "full_name"), "họ tên").casefold(),  # Lưu kết quả vào key để dùng tiếp.
        reverse=descending,  # Lưu kết quả vào reverse để dùng tiếp.
    )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.


def calculate_total_salary(employees: Iterable[Any]) -> int | float | Decimal:  # Tính tổng lương của danh sách nhân viên.
    """Tính tổng quỹ lương; danh sách rỗng trả về 0."""
    salaries = [_salary(employee) for employee in _employees(employees)]  # Lưu danh sách lương để tính tổng.
    if any(isinstance(value, Decimal) for value in salaries):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
        salaries = [  # Lưu danh sách lương để tính tổng.
            value if isinstance(value, Decimal) else Decimal(str(value))  # Chuyển các lương về Decimal để cộng chính xác.
            for value in salaries  # Lặp qua từng phần tử cần xử lý.
        ]  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
    return sum(salaries, 0)  # Trả kết quả của thao tác hiện tại.


def count_by_department(employees: Iterable[Any]) -> Dict[Any, int]:  # Đếm số nhân viên của từng phòng ban.
    """Đếm nhân viên theo phòng ban."""
    counts: Dict[Any, int] = {}  # Đếm số nhân viên theo từng phòng ban.
    for employee in _employees(employees):  # Lặp qua từng phần tử cần xử lý.
        department_id = _read(  # Lưu mã phòng ban của nhân viên hiện tại.
            employee, ("department_id", "departmentId", "dept_id"), "mã phòng ban"  # Đọc mã phòng ban từ các tên trường được hỗ trợ.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        counts[department_id] = counts.get(department_id, 0) + 1  # Lưu kết quả vào counts[department_id] để dùng tiếp.
    return counts  # Trả kết quả của thao tác hiện tại.


def find_highest_paid(employees: Iterable[Any]) -> List[Any]:  # Tìm mọi nhân viên đồng hạng lương cao nhất.
    """Trả về tất cả nhân viên đồng hạng có mức lương cao nhất."""
    with_salaries = [(employee, _salary(employee)) for employee in _employees(employees)]  # Ghép mỗi nhân viên với mức lương.
    if not with_salaries:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
        return []  # Trả về danh sách rỗng khi chưa có dữ liệu.
    highest = max(salary for _, salary in with_salaries)  # Lưu mức lương cao nhất tìm được.
    return [employee for employee, salary in with_salaries if salary == highest]  # Trả kết quả của thao tác hiện tại.


class EmployeeStatistics:  # Cung cấp tìm kiếm, sắp xếp và thống kê.
    """Giao diện thống kê được menu sử dụng."""

    def __init__(self, employee_manager: Any) -> None:  # Khởi tạo dữ liệu và kiểm tra đầu vào của đối tượng.
        self._employee_manager = employee_manager  # Lưu giá trị nội bộ _employee_manager.

    def _all(self) -> List[Any]:  # Lấy danh sách nhân viên từ bộ quản lý.
        return self._employee_manager.get_all_employees()  # Trả kết quả của thao tác hiện tại.

    def search_by_name(self, keyword: str) -> List[Any]:  # Tìm nhân viên theo họ tên gần đúng.
        return find_by_name(self._all(), keyword)  # Trả kết quả của thao tác hiện tại.

    def search_by_department(self, department_id: str) -> List[Any]:  # Tìm nhân viên theo phòng ban.
        return find_by_department(self._all(), department_id)  # Trả kết quả của thao tác hiện tại.

    def sort_employees(self, criteria: str, descending: bool = False) -> List[Any]:  # Sắp xếp nhân viên theo tiêu chí được chọn.
        if criteria == "salary":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            return sorted(self._all(), key=_salary, reverse=descending)  # Trả kết quả của thao tác hiện tại.
        if criteria == "name":  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            return sort_by_name(self._all(), descending=descending)  # Trả kết quả của thao tác hiện tại.
        raise ValueError("Tiêu chí sắp xếp phải là 'salary' hoặc 'name'")  # Báo lỗi để từ chối dữ liệu không hợp lệ.

    def total_salary(self) -> int | float | Decimal:  # Tính tổng quỹ lương hiện tại.
        return calculate_total_salary(self._all())  # Trả kết quả của thao tác hiện tại.

    def count_by_department(self) -> Dict[Any, int]:  # Đếm số nhân viên của từng phòng ban.
        return count_by_department(self._all())  # Trả kết quả của thao tác hiện tại.

    def highest_paid(self) -> List[Any]:  # Trả về nhân viên có lương cao nhất.
        return find_highest_paid(self._all())  # Trả kết quả của thao tác hiện tại.

    def __str__(self) -> str:  # Trả về cách hiển thị dễ đọc của đối tượng.
        return f"EmployeeStatistics({len(self._all())} nhân viên)"  # Trả kết quả của thao tác hiện tại.
