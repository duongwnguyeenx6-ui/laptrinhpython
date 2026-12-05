"""Các thao tác CRUD và kiểm tra ràng buộc cho nhân viên.

Phụ trách: Hoàng Duy Khánh.
"""

from typing import Any, Callable, Dict, List, Optional  # Khai báo kiểu dữ liệu cho biến và hàm.

from employee import Employee  # Nạp lớp nhân viên dùng trong mô-đun này.


class EmployeeManager:  # Quản lý danh sách và cập nhật nhân viên.
    """Quản lý nhân viên, mã duy nhất và liên kết phòng ban hợp lệ."""

    _UPDATE_FIELDS = {  # Lưu giá trị nội bộ _UPDATE_FIELDS.
        "name": "name",  # Gán dữ liệu cho trường name.
        "full_name": "full_name",  # Lưu họ tên nhân viên.
        "birth_year": "birth_year",  # Lưu năm sinh nhân viên.
        "department_id": "department_id",  # Lưu mã phòng ban.
        "monthly_salary": "monthly_salary",  # Gán dữ liệu cho trường monthly_salary.
        "base_salary": "base_salary",  # Lưu lương cơ bản.
        "allowance": "allowance",  # Lưu phụ cấp.
        "hours_worked": "hours_worked",  # Lưu số giờ làm.
        "hourly_rate": "hourly_rate",  # Lưu đơn giá theo giờ.
    }  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    def __init__(self, department_manager: Optional[object] = None) -> None:  # Khởi tạo dữ liệu và kiểm tra đầu vào của đối tượng.
        self._employees: List[Employee] = []  # Lưu giá trị nội bộ _employees.
        self._department_manager = department_manager  # Lưu giá trị nội bộ _department_manager.
        self._on_change: Optional[Callable[[], None]] = None  # Lưu giá trị nội bộ _on_change.

    def set_department_manager(self, department_manager: object) -> None:  # Liên kết bộ quản lý phòng ban với nhân viên.
        self._department_manager = department_manager  # Lưu giá trị nội bộ _department_manager.

    def set_change_callback(self, callback: Callable[[], None]) -> None:  # Đăng ký hàm được gọi sau khi dữ liệu thay đổi.
        self._on_change = callback  # Lưu giá trị nội bộ _on_change.

    def add_employee(self, employee: Employee) -> None:  # Thêm nhân viên sau khi kiểm tra mã và phòng ban.
        if not isinstance(employee, Employee):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
            raise TypeError("employee phải là một đối tượng Employee")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        if self.find_employee(employee.employee_id) is not None:  # Kiểm tra giá trị có bị thiếu hay không.
            raise ValueError(f"Mã nhân viên '{employee.employee_id}' đã tồn tại")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        self._validate_department(employee.department_id)  # Gọi phương thức _validate_department để thực hiện thao tác.
        self._employees.append(employee)  # Cập nhật danh sách dữ liệu.
        try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
            self._save_change()  # Gọi phương thức _save_change để thực hiện thao tác.
        except OSError:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
            self._employees.remove(employee)  # Cập nhật danh sách dữ liệu.
            raise  # Ném lại lỗi sau khi khôi phục trạng thái nhân viên.

    def update_employee(self, employee_id: str, **fields: Any) -> Employee:  # Kiểm tra rồi cập nhật các trường nhân viên.
        employee = self._require_employee(employee_id)  # Lưu nhân viên đang được kiểm tra.
        unknown = set(fields) - self._UPDATE_FIELDS.keys()  # Lưu các trường không được phép cập nhật.
        if unknown:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            raise ValueError(f"Không hỗ trợ cập nhật trường: {', '.join(sorted(unknown))}")  # Báo lỗi để từ chối dữ liệu không hợp lệ.

        updates: Dict[str, Any] = {}  # Lưu các giá trị đã xác thực cần cập nhật.
        for field, value in fields.items():  # Lặp qua từng phần tử cần xử lý.
            attribute = self._UPDATE_FIELDS[field]  # Lưu tên thuộc tính cần cập nhật.
            if field in ("name", "full_name"):  # Kiểm tra phần tử có nằm trong tập dữ liệu không.
                attribute = "name"  # Lưu tên thuộc tính cần cập nhật.
            elif field in ("monthly_salary", "base_salary"):  # Kiểm tra điều kiện kế tiếp nếu nhánh trước sai.
                attribute = "monthly_salary" if hasattr(employee, "monthly_salary") else "base_salary"  # Lưu tên thuộc tính cần cập nhật.
            if hasattr(employee, attribute):  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
                updates[attribute] = value  # Lưu kết quả vào updates[attribute] để dùng tiếp.
            else:  # Xử lý trường hợp các điều kiện trước đều sai.
                raise ValueError(  # Báo lỗi để từ chối dữ liệu không hợp lệ.
                    f"Trường '{field}' không áp dụng cho {type(employee).__name__}"  # Báo trường cập nhật không phù hợp với loại nhân viên.
                )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

        if "department_id" in updates:  # Kiểm tra phần tử có nằm trong tập dữ liệu không.
            self._validate_department(updates["department_id"])  # Gọi phương thức _validate_department để thực hiện thao tác.

        original = {field: getattr(employee, field) for field in updates}  # Lưu giá trị cũ để khôi phục nếu cập nhật lỗi.
        try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
            for field, value in updates.items():  # Lặp qua từng phần tử cần xử lý.
                setattr(employee, field, value)  # Gán từng giá trị mới qua property để được kiểm tra.
            self._save_change()  # Gọi phương thức _save_change để thực hiện thao tác.
        except (TypeError, ValueError, OSError):  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
            for field, value in original.items():  # Lặp qua từng phần tử cần xử lý.
                setattr(employee, field, value)  # Gán từng giá trị mới qua property để được kiểm tra.
            raise  # Ném lại lỗi sau khi khôi phục trạng thái nhân viên.
        return employee  # Trả kết quả của thao tác hiện tại.

    def delete_employee(self, employee_id: str) -> None:  # Xóa nhân viên theo mã định danh.
        employee = self._require_employee(employee_id)  # Lưu nhân viên đang được kiểm tra.
        index = self._employees.index(employee)  # Lưu vị trí phần tử trong danh sách.
        self._employees.pop(index)  # Cập nhật danh sách dữ liệu.
        try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
            self._save_change()  # Gọi phương thức _save_change để thực hiện thao tác.
        except OSError:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
            self._employees.insert(index, employee)  # Cập nhật danh sách dữ liệu.
            raise  # Ném lại lỗi sau khi khôi phục trạng thái nhân viên.

    def find_employee(self, employee_id: str) -> Optional[Employee]:  # Tìm nhân viên theo mã định danh.
        return next(  # Trả kết quả của thao tác hiện tại.
            (employee for employee in self._employees  # Tìm nhân viên có mã khớp với yêu cầu.
             if employee.employee_id == employee_id),  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            None,  # Trả về None nếu không tìm thấy nhân viên.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    def get_all_employees(self) -> List[Employee]:  # Trả về danh sách nhân viên hiện có.
        return list(self._employees)  # Trả kết quả của thao tác hiện tại.

    def __str__(self) -> str:  # Trả về cách hiển thị dễ đọc của đối tượng.
        return f"EmployeeManager({len(self._employees)} nhân viên)"  # Trả kết quả của thao tác hiện tại.

    def _require_employee(self, employee_id: str) -> Employee:  # Tìm nhân viên bắt buộc hoặc báo lỗi nếu thiếu.
        employee = self.find_employee(employee_id)  # Lưu nhân viên đang được kiểm tra.
        if employee is None:  # Kiểm tra giá trị có bị thiếu hay không.
            raise ValueError(f"Không tìm thấy nhân viên '{employee_id}'")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        return employee  # Trả kết quả của thao tác hiện tại.

    def _validate_department(self, department_id: str) -> None:  # Đảm bảo mã phòng ban tồn tại.
        if self._department_manager is None:  # Kiểm tra giá trị có bị thiếu hay không.
            return  # Trả kết quả của thao tác hiện tại.
        if self._department_manager.find_department(department_id) is None:  # Kiểm tra giá trị có bị thiếu hay không.
            raise ValueError(f"Không tìm thấy phòng ban '{department_id}'")  # Báo lỗi để từ chối dữ liệu không hợp lệ.

    def _save_change(self) -> None:  # Gọi hàm lưu sau khi dữ liệu được cập nhật.
        if self._on_change is not None:  # Kiểm tra giá trị có bị thiếu hay không.
            self._on_change()  # Gọi phương thức _on_change để thực hiện thao tác.
