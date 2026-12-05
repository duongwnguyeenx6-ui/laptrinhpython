"""Mô hình và quản lý phòng ban.

Phụ trách: Nguyễn Minh Dũng.
"""

from typing import Callable, List, Optional  # Khai báo kiểu dữ liệu cho biến và hàm.


def _require_text(value: str, label: str) -> str:  # Kiểm tra và làm sạch chuỗi bắt buộc.
    if not isinstance(value, str):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
        raise TypeError(f"{label} phải là chuỗi")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    value = value.strip()  # Lưu giá trị sau khi được kiểm tra.
    if not value:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
        raise ValueError(f"{label} không được để trống")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
    return value  # Trả kết quả của thao tác hiện tại.


class Department:  # Khai báo dữ liệu của một phòng ban.
    """Thông tin một phòng ban."""

    def __init__(self, department_id: str, department_name: str) -> None:  # Khởi tạo dữ liệu và kiểm tra đầu vào của đối tượng.
        self.department_id = department_id  # Lưu mã phòng ban của nhân viên hiện tại.
        self.department_name = department_name  # Lưu kết quả vào department_name để dùng tiếp.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def department_id(self) -> str:  # Định nghĩa hàm department_id để thực hiện chức năng.
        return self._department_id  # Trả kết quả của thao tác hiện tại.

    @department_id.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def department_id(self, value: str) -> None:  # Định nghĩa hàm department_id để thực hiện chức năng.
        self._department_id = _require_text(value, "Mã phòng ban")  # Lưu giá trị nội bộ _department_id.

    @property  # Cho phép đọc hàm kế tiếp như một thuộc tính.
    def department_name(self) -> str:  # Định nghĩa hàm department_name để thực hiện chức năng.
        return self._department_name  # Trả kết quả của thao tác hiện tại.

    @department_name.setter  # Đăng ký kiểm tra dữ liệu khi gán thuộc tính.
    def department_name(self, value: str) -> None:  # Định nghĩa hàm department_name để thực hiện chức năng.
        self._department_name = _require_text(value, "Tên phòng ban")  # Lưu giá trị nội bộ _department_name.

    def __repr__(self) -> str:  # Trả về biểu diễn đối tượng phù hợp khi gỡ lỗi.
        return (  # Trả kết quả của thao tác hiện tại.
            f"Department(department_id={self.department_id!r}, "  # Lưu kết quả vào f"Department(department_id để dùng tiếp.
            f"department_name={self.department_name!r})"  # Lưu kết quả vào f"department_name để dùng tiếp.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    def __str__(self) -> str:  # Trả về cách hiển thị dễ đọc của đối tượng.
        return f"{self.department_id} | {self.department_name}"  # Trả kết quả của thao tác hiện tại.


class DepartmentManager:  # Quản lý danh sách và ràng buộc phòng ban.
    """Quản lý danh sách phòng ban và ràng buộc nhân viên."""

    def __init__(self, employee_manager: Optional[object] = None) -> None:  # Khởi tạo dữ liệu và kiểm tra đầu vào của đối tượng.
        self._departments: List[Department] = []  # Lưu giá trị nội bộ _departments.
        self._employee_manager = employee_manager  # Lưu giá trị nội bộ _employee_manager.
        self._on_change: Optional[Callable[[], None]] = None  # Lưu giá trị nội bộ _on_change.

    def set_employee_manager(self, employee_manager: object) -> None:  # Liên kết bộ quản lý nhân viên với phòng ban.
        self._employee_manager = employee_manager  # Lưu giá trị nội bộ _employee_manager.

    def set_change_callback(self, callback: Callable[[], None]) -> None:  # Đăng ký hàm được gọi sau khi dữ liệu thay đổi.
        self._on_change = callback  # Lưu giá trị nội bộ _on_change.

    def add_department(self, department: Department) -> None:  # Thêm phòng ban mới sau khi kiểm tra mã duy nhất.
        if not isinstance(department, Department):  # Kiểm tra kiểu dữ liệu trước khi xử lý.
            raise TypeError("department phải là đối tượng Department")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        if self.find_department(department.department_id) is not None:  # Kiểm tra giá trị có bị thiếu hay không.
            raise ValueError(f"Mã phòng ban '{department.department_id}' đã tồn tại")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        self._departments.append(department)  # Cập nhật danh sách dữ liệu.
        try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
            self._save_change()  # Gọi phương thức _save_change để thực hiện thao tác.
        except OSError:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
            self._departments.remove(department)  # Cập nhật danh sách dữ liệu.
            raise  # Ném lại lỗi sau khi khôi phục trạng thái phòng ban.

    def update_department(self, department_id: str, **fields: str) -> Department:  # Cập nhật thông tin phòng ban đã chọn.
        department = self._require_department(department_id)  # Lưu phòng ban đang được kiểm tra.
        unknown = set(fields) - {"department_name"}  # Lưu các trường không được phép cập nhật.
        if unknown:  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            raise ValueError(f"Không hỗ trợ cập nhật trường: {', '.join(sorted(unknown))}")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        if "department_name" in fields:  # Kiểm tra phần tử có nằm trong tập dữ liệu không.
            original_name = department.department_name  # Lưu kết quả vào original_name để dùng tiếp.
            try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
                department.department_name = fields["department_name"]  # Lưu kết quả vào department_name để dùng tiếp.
                self._save_change()  # Gọi phương thức _save_change để thực hiện thao tác.
            except (TypeError, ValueError, OSError):  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
                department.department_name = original_name  # Lưu kết quả vào department_name để dùng tiếp.
                raise  # Ném lại lỗi sau khi khôi phục trạng thái phòng ban.
        return department  # Trả kết quả của thao tác hiện tại.

    def delete_department(self, department_id: str) -> None:  # Xóa phòng ban khi không còn nhân viên trực thuộc.
        department = self._require_department(department_id)  # Lưu phòng ban đang được kiểm tra.
        if self._employee_manager is not None:  # Kiểm tra giá trị có bị thiếu hay không.
            employees = self._employee_manager.get_all_employees()  # Lưu danh sách nhân viên dùng cho thao tác.
            if any(employee.department_id == department_id for employee in employees):  # Kiểm tra phần tử có nằm trong tập dữ liệu không.
                raise ValueError(  # Báo lỗi để từ chối dữ liệu không hợp lệ.
                    f"Không thể xóa phòng ban '{department_id}' khi vẫn còn nhân viên"  # Báo rõ phòng ban đang có nhân viên nên không thể xóa.
                )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.
        index = self._departments.index(department)  # Lưu vị trí phần tử trong danh sách.
        self._departments.pop(index)  # Cập nhật danh sách dữ liệu.
        try:  # Bắt đầu vùng xử lý có thể phát sinh lỗi.
            self._save_change()  # Gọi phương thức _save_change để thực hiện thao tác.
        except OSError:  # Bắt lỗi để hoàn tác hoặc báo nguyên nhân.
            self._departments.insert(index, department)  # Cập nhật danh sách dữ liệu.
            raise  # Ném lại lỗi sau khi khôi phục trạng thái phòng ban.

    def find_department(self, department_id: str) -> Optional[Department]:  # Tìm phòng ban theo mã định danh.
        return next(  # Trả kết quả của thao tác hiện tại.
            (department for department in self._departments  # Tìm phòng ban có mã khớp với yêu cầu.
             if department.department_id == department_id),  # Kiểm tra điều kiện trước khi chọn nhánh xử lý.
            None,  # Trả về None nếu không tìm thấy phòng ban.
        )  # Hoàn tất danh sách hoặc lời gọi nhiều dòng.

    def get_all_departments(self) -> List[Department]:  # Trả về danh sách phòng ban hiện có.
        return list(self._departments)  # Trả kết quả của thao tác hiện tại.

    def __str__(self) -> str:  # Trả về cách hiển thị dễ đọc của đối tượng.
        return f"DepartmentManager({len(self._departments)} phòng ban)"  # Trả kết quả của thao tác hiện tại.

    def _require_department(self, department_id: str) -> Department:  # Tìm phòng ban bắt buộc hoặc báo lỗi nếu thiếu.
        department = self.find_department(department_id)  # Lưu phòng ban đang được kiểm tra.
        if department is None:  # Kiểm tra giá trị có bị thiếu hay không.
            raise ValueError(f"Không tìm thấy phòng ban '{department_id}'")  # Báo lỗi để từ chối dữ liệu không hợp lệ.
        return department  # Trả kết quả của thao tác hiện tại.

    def _save_change(self) -> None:  # Gọi hàm lưu sau khi dữ liệu được cập nhật.
        if self._on_change is not None:  # Kiểm tra giá trị có bị thiếu hay không.
            self._on_change()  # Gọi phương thức _on_change để thực hiện thao tác.
