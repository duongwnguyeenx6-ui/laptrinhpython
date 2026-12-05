# -*- coding: utf-8 -*-
"""
menu.py - Giao diện console cho Hệ thống Quản lý nhân viên (Python OOP).

Người phụ trách: Trần Việt Quang (Thành viên 5 - Menu, kiểm thử, tài liệu)

Vai trò của tệp
---------------
Menu chỉ lo phần GIAO DIỆN: hiển thị menu, đọc và kiểm tra định dạng dữ liệu
nhập, gọi đúng đối tượng nghiệp vụ, in kết quả/lỗi dễ hiểu và thoát an toàn.
Mọi quy tắc nghiệp vụ (trùng mã, tính lương, ràng buộc...) nằm ở các lớp
Employee / Department / EmployeeManager / EmployeeStatistics. Menu không tự
tính toán nghiệp vụ, chỉ định dạng lại để hiển thị.

Cách dùng (trong main.py)
-------------------------
    from employee_manager import EmployeeManager
    from department import DepartmentManager
    from menu import Menu

    employee_manager = EmployeeManager()
    department_manager = DepartmentManager()
    Menu(employee_manager, department_manager).run()

Nếu nhóm đã tạo sẵn đối tượng thống kê, truyền thêm tham số thứ 3:
    Menu(employee_manager, department_manager, statistics=my_statistics)
Nếu không truyền, Menu tự tạo EmployeeStatistics(employee_manager).

=====================  HỢP ĐỒNG GIAO DIỆN (cần cả nhóm thống nhất)  =========
Menu giả định các lớp khác cung cấp đúng các thành phần dưới đây. Nếu nhóm
chốt tên khác, chỉ cần sửa hằng số ở khối "TÊN PHƯƠNG THỨC" bên dưới.

Thực thể (employee.py, department.py) - dùng thuộc tính/property:
    Employee            : employee_id, full_name, birth_year, department_id,
                          base_salary, calculate_salary()
    FullTimeEmployee    : + allowance
    PartTimeEmployee    : + hours_worked, hourly_rate
    Department          : department_id, department_name
  Hàm khởi tạo nhận THAM SỐ TỪ KHÓA trùng tên thuộc tính ở trên.
  Dữ liệu sai phải ném ValueError kèm thông báo tiếng Việt dễ hiểu.

EmployeeManager:
    add_employee(employee)               # trùng mã -> ValueError
    update_employee(employee_id, **fields)
    delete_employee(employee_id)
    find_employee(employee_id)           # trả về đối tượng hoặc None
    get_all_employees()                  # trả về list

DepartmentManager:
    add_department(department)           # trùng mã -> ValueError
    update_department(department_id, department_name=...)
    delete_department(department_id)     # còn nhân viên -> ValueError
    find_department(department_id)       # trả về đối tượng hoặc None
    get_all_departments()                # trả về list

EmployeeStatistics (employee_statistics.py):
    search_by_name(keyword)              # tìm gần đúng -> list
    search_by_department(department_id)  # -> list
    sort_employees(criteria, descending=False)
                                         # criteria: "salary" | "name" -> list mới
    total_salary()                       # -> số
    count_by_department()                # -> dict {department_id: số nhân viên}
    highest_paid()                       # -> list (có thể nhiều người đồng hạng)
==============================================================================
"""

from __future__ import annotations  # Cho phép dùng cách khai báo kiểu dữ liệu hiện đại.

import math  # Dùng phép toán và kiểm tra số.
import re  # Kiểm tra chuỗi bằng biểu thức chính quy.
import sys  # Truy cập luồng vào và ra.
import unicodedata  # Chuẩn hóa ký tự tiếng Việt.
from datetime import date  # Lấy ngày hiện tại để kiểm tra tuổi nhân viên.
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple  # Nạp các kiểu dữ liệu dùng để chú thích biến và hàm.

# ----------------------------------------------------------------------------
# TÊN PHƯƠNG THỨC mà Menu gọi (sửa tại đây nếu nhóm thống nhất tên khác)
# ----------------------------------------------------------------------------
EM_ADD = "add_employee"  # Lưu tên phương thức thêm nhân viên trong EmployeeManager.
EM_UPDATE = "update_employee"  # Lưu tên phương thức cập nhật nhân viên.
EM_DELETE = "delete_employee"  # Lưu tên phương thức xóa nhân viên.
EM_FIND = "find_employee"  # Lưu tên phương thức tìm nhân viên.
EM_GET_ALL = "get_all_employees"  # Lưu tên phương thức lấy danh sách nhân viên.

DM_ADD = "add_department"  # Lưu tên phương thức thêm phòng ban trong DepartmentManager.
DM_UPDATE = "update_department"  # Lưu tên phương thức sửa phòng ban.
DM_DELETE = "delete_department"  # Lưu tên phương thức xóa phòng ban.
DM_FIND = "find_department"  # Lưu tên phương thức tìm phòng ban.
DM_GET_ALL = "get_all_departments"  # Lưu tên phương thức lấy danh sách phòng ban.

ST_BY_NAME = "search_by_name"  # Lưu tên hàm tìm nhân viên theo họ tên.
ST_BY_DEPT = "search_by_department"  # Lưu tên hàm tìm nhân viên theo phòng ban.
ST_SORT = "sort_employees"  # Lưu tên hàm sắp xếp nhân viên.
ST_TOTAL = "total_salary"  # Lưu tên hàm tính tổng quỹ lương.
ST_COUNT = "count_by_department"  # Lưu tên hàm đếm nhân viên theo phòng ban.
ST_TOP = "highest_paid"  # Lưu tên hàm tìm nhân viên lương cao nhất.

# ----------------------------------------------------------------------------
# HẰNG SỐ CẤU HÌNH GIAO DIỆN / KIỂM TRA ĐỊNH DẠNG
# ----------------------------------------------------------------------------
CANCEL_TOKEN = "/q"  # Quy định /q là lệnh hủy nhập liệu.
MIN_BIRTH_YEAR = 1900  # Quy định năm sinh nhỏ nhất được nhập.
MIN_WORKING_AGE = 15  # Quy định tuổi lao động tối thiểu.
PART_TIME_BASE_SALARY = 0  # Đặt lương cơ bản bằng 0 cho nhân viên bán thời gian.

LINE = "=" * 60  # Tạo đường kẻ chính để phân tách các màn hình.
THIN = "-" * 60  # Tạo đường kẻ phụ trong giao diện.


# ============================================================================
# NGOẠI LỆ RIÊNG CỦA TẦNG GIAO DIỆN
# ============================================================================
class OperationCancelled(Exception):  # Khai báo lớp OperationCancelled.
    """Người dùng gõ CANCEL_TOKEN để hủy thao tác đang nhập dở."""


class IntegrationError(Exception):  # Khai báo lớp IntegrationError.
    """Thiếu lớp/phương thức mà Menu cần (các tệp khác chưa tích hợp xong)."""


# ============================================================================
# HÀM TIỆN ÍCH NHẬP LIỆU (có kiểm tra, sai thì nhập lại)
# ============================================================================
def _ask(prompt: str) -> str:  # Đọc dữ liệu nhập và nhận biết lệnh hủy.
    """Đọc một dòng, bỏ khoảng trắng hai đầu; CANCEL_TOKEN -> hủy thao tác."""
    raw = input(prompt).strip()  # Giữ dòng nhập để kiểm tra.
    if raw.lower() == CANCEL_TOKEN:  # Kiểm tra điều kiện trước khi chọn nhánh.
        raise OperationCancelled()  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
    return raw  # Trả kết quả của bước xử lý hiện tại.


def read_text(prompt: str, *, allow_blank: bool = False) -> str:  # Đọc và kiểm tra chuỗi nhập.
    """Đọc chuỗi, gộp khoảng trắng thừa; bắt buộc không rỗng nếu không cho phép."""
    while True:  # Lặp lại khi điều kiện còn đúng.
        value = " ".join(_ask(prompt).split())  # Lưu giá trị sau khi kiểm tra.
        if value or allow_blank:  # Kiểm tra điều kiện trước khi chọn nhánh.
            return value  # Trả kết quả của bước xử lý hiện tại.
        print("  ! Không được để trống. Vui lòng nhập lại.")  # Hiển thị thông tin hoặc kết quả cho người dùng.


def read_id(prompt: str, *, allow_blank: bool = False) -> str:  # Đọc mã và từ chối khoảng trắng.
    """Đọc mã định danh: không rỗng, không chứa khoảng trắng."""
    while True:  # Lặp lại khi điều kiện còn đúng.
        value = _ask(prompt)  # Lưu giá trị sau khi kiểm tra.
        if not value:  # Kiểm tra điều kiện trước khi chọn nhánh.
            if allow_blank:  # Kiểm tra điều kiện trước khi chọn nhánh.
                return ""  # Trả kết quả của bước xử lý hiện tại.
            print("  ! Mã không được để trống. Vui lòng nhập lại.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        elif any(ch.isspace() for ch in value):  # Kiểm tra điều kiện tiếp theo nếu nhánh trước sai.
            print("  ! Mã không được chứa khoảng trắng. Vui lòng nhập lại.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        else:  # Xử lý trường hợp các điều kiện trước đều sai.
            return value  # Trả kết quả của bước xử lý hiện tại.


def read_person_name(prompt: str, *, allow_blank: bool = False) -> str:  # Đọc họ tên và từ chối chữ số.
    """Đọc họ tên: không rỗng và không chứa chữ số."""
    while True:  # Lặp lại khi điều kiện còn đúng.
        value = read_text(prompt, allow_blank=allow_blank)  # Lưu giá trị sau khi kiểm tra.
        if not value:  # Kiểm tra điều kiện trước khi chọn nhánh.
            return value  # Trả kết quả của bước xử lý hiện tại.
        if any(ch.isdigit() for ch in value):  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("  ! Họ tên không được chứa chữ số. Vui lòng nhập lại.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
        return value  # Trả kết quả của bước xử lý hiện tại.


def parse_number(text: str) -> float:  # Chuyển chuỗi nhập thành số.
    """
    Chuyển chuỗi thành số. Hiểu cả cách gõ kiểu Việt Nam:
        '12000000', '12.000.000', '12,000,000' -> 12000000
        '12.5', '12,5'                         -> 12.5
    Ném ValueError nếu không phải số hữu hạn.
    """
    s = text.replace(" ", "")  # Lưu số sau khi chuẩn hóa dấu phân cách.
    if re.fullmatch(r"\d{1,3}([.,]\d{3})+", s):  # Kiểm tra điều kiện trước khi chọn nhánh.
        s = re.sub(r"[.,]", "", s)  # Lưu số sau khi chuẩn hóa dấu phân cách.
    else:  # Xử lý trường hợp các điều kiện trước đều sai.
        s = s.replace(",", ".")  # Lưu số sau khi chuẩn hóa dấu phân cách.
    value = float(s)  # Lưu giá trị sau khi kiểm tra.
    if not math.isfinite(value):  # Kiểm tra điều kiện trước khi chọn nhánh.
        raise ValueError("không phải số hữu hạn")  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
    return value  # Trả kết quả của bước xử lý hiện tại.


def format_number(value: float) -> str:  # Định dạng số theo cách viết tiền Việt Nam.
    """Định dạng số có dấu chấm ngăn cách hàng nghìn (12.000.000)."""
    if float(value).is_integer():  # Kiểm tra điều kiện trước khi chọn nhánh.
        return f"{int(value):,}".replace(",", ".")  # Trả kết quả của bước xử lý hiện tại.
    return f"{value:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")  # Trả kết quả của bước xử lý hiện tại.


def read_number(prompt: str, *, label: str, minimum: float = 0.0,  # Đọc số trong giới hạn cho phép.
                maximum: Optional[float] = None,  # Giới hạn trên tùy chọn của số được nhập.
                allow_blank: bool = False) -> Optional[float]:  # Cho phép Enter để bỏ qua trường số khi cần.
    """Đọc số thực trong khoảng [minimum, maximum]; Enter trả về None nếu cho phép."""
    while True:  # Lặp lại khi điều kiện còn đúng.
        raw = _ask(prompt)  # Giữ dòng nhập để kiểm tra.
        if not raw:  # Kiểm tra điều kiện trước khi chọn nhánh.
            if allow_blank:  # Kiểm tra điều kiện trước khi chọn nhánh.
                return None  # Trả kết quả của bước xử lý hiện tại.
            print("  ! Không được để trống. Vui lòng nhập lại.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            value = parse_number(raw)  # Lưu giá trị sau khi kiểm tra.
        except ValueError:  # Bắt loại lỗi này để xử lý phù hợp.
            print("  ! Vui lòng nhập một số hợp lệ (ví dụ: 12000000 hoặc 12.000.000).")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
        if value < minimum:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print(f"  ! {label} phải từ {format_number(minimum)} trở lên.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
        if maximum is not None and value > maximum:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print(f"  ! {label} không được vượt quá {format_number(maximum)}.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
        return int(value) if value.is_integer() else value  # Trả kết quả của bước xử lý hiện tại.


def read_int(prompt: str, *, label: str, minimum: int, maximum: int,  # Đọc số nguyên trong giới hạn cho phép.
             allow_blank: bool = False) -> Optional[int]:  # Cho phép Enter để bỏ qua trường số nguyên khi cần.
    """Đọc số nguyên trong khoảng [minimum, maximum]."""
    while True:  # Lặp lại khi điều kiện còn đúng.
        raw = _ask(prompt)  # Giữ dòng nhập để kiểm tra.
        if not raw:  # Kiểm tra điều kiện trước khi chọn nhánh.
            if allow_blank:  # Kiểm tra điều kiện trước khi chọn nhánh.
                return None  # Trả kết quả của bước xử lý hiện tại.
            print("  ! Không được để trống. Vui lòng nhập lại.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
        if not re.fullmatch(r"-?\d+", raw):  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("  ! Vui lòng nhập một số nguyên (ví dụ: 1995).")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
        value = int(raw)  # Lưu giá trị sau khi kiểm tra.
        if not minimum <= value <= maximum:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print(f"  ! {label} phải nằm trong khoảng {minimum} - {maximum}.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
        return value  # Trả kết quả của bước xử lý hiện tại.


def confirm(prompt: str) -> bool:  # Yêu cầu người dùng xác nhận Có hoặc Không.
    """Hỏi xác nhận Có/Không; nhập sai thì hỏi lại."""
    while True:  # Lặp lại khi điều kiện còn đúng.
        answer = _ask(f"{prompt} (c = có / k = không): ").lower()  # Lưu câu trả lời xác nhận.
        if answer in ("c", "co", "có", "y", "yes"):  # Kiểm tra điều kiện trước khi chọn nhánh.
            return True  # Trả kết quả của bước xử lý hiện tại.
        if answer in ("k", "khong", "không", "n", "no"):  # Kiểm tra điều kiện trước khi chọn nhánh.
            return False  # Trả kết quả của bước xử lý hiện tại.
        print("  ! Vui lòng nhập 'c' (có) hoặc 'k' (không).")  # Hiển thị thông tin hoặc kết quả cho người dùng.


# ============================================================================
# HÀM TIỆN ÍCH ĐỊNH DẠNG BẢNG
# ============================================================================
def _fit(text: Any, width: int, align: str = "<") -> str:  # Cắt hoặc căn nội dung theo độ rộng cột.
    """Cắt/đệm chuỗi cho vừa cột (chuẩn hóa NFC để tiếng Việt không lệch cột)."""
    text = unicodedata.normalize("NFC", str(text))  # Chuẩn hóa chuỗi để tiếng Việt hiển thị đúng.
    if len(text) > width:  # Kiểm tra điều kiện trước khi chọn nhánh.
        text = text[: width - 1] + "…"  # Rút gọn nội dung dài và thêm dấu ba chấm.
    return f"{text:{align}{width}}"  # Trả kết quả của bước xử lý hiện tại.


def _print_table(headers: Sequence[str], widths: Sequence[int],  # In bảng có tiêu đề và các dòng dữ liệu.
                 aligns: Sequence[str], rows: Sequence[Sequence[Any]]) -> None:  # Nhận kiểu căn lề và các dòng cần in.
    """In bảng văn bản: tiêu đề, đường kẻ, các dòng dữ liệu."""
    header_line = " | ".join(_fit(h, w, "^") for h, w in zip(headers, widths))  # Tạo dòng tiêu đề theo độ rộng cột.
    rule = "-+-".join("-" * w for w in widths)  # Tạo đường kẻ ngăn cách cột.
    print(header_line)  # Hiển thị thông tin hoặc kết quả cho người dùng.
    print(rule)  # Hiển thị thông tin hoặc kết quả cho người dùng.
    for row in rows:  # Duyệt lần lượt các phần tử cần xử lý.
        print(" | ".join(_fit(c, w, a) for c, w, a in zip(row, widths, aligns)))  # Hiển thị thông tin hoặc kết quả cho người dùng.


def _setup_console_encoding() -> None:  # Cấu hình UTF-8 để in tiếng Việt.
    """Ép stdout dùng UTF-8 để hiển thị tiếng Việt đúng trên Windows."""
    for stream in (sys.stdout, sys.stderr):  # Duyệt lần lượt các phần tử cần xử lý.
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            stream.reconfigure(encoding="utf-8")  # Đặt mã hóa UTF-8 cho luồng xuất để hiện đúng tiếng Việt.
        except (AttributeError, ValueError):  # Bắt loại lỗi này để xử lý phù hợp.
            pass  # Không cần xử lý thêm tại đây.


# ============================================================================
# LỚP MENU
# ============================================================================
MenuItem = Tuple[str, str, Callable[[], None]]  # Định nghĩa cấu trúc một mục menu: phím, nhãn và hàm xử lý.


class Menu:  # Khai báo lớp Menu.
    """
    Giao diện console của chương trình.

    Tham số:
        employee_manager   : đối tượng quản lý nhân viên.
        department_manager : đối tượng quản lý phòng ban.
        statistics         : (tùy chọn) đối tượng tìm kiếm/sắp xếp/thống kê.
                             Bỏ trống -> tự tạo EmployeeStatistics(employee_manager).

    Thuộc tính cấu hình:
        pause_after_action : True -> dừng chờ Enter sau mỗi chức năng để kịp đọc.
    """

    pause_after_action: bool = True  # Bật chế độ chờ Enter để người dùng đọc kết quả.

    def __init__(self, employee_manager: Any, department_manager: Any,  # Định nghĩa hàm __init__ để thực hiện chức năng tương ứng.
                 statistics: Any = None, storage: Any = None) -> None:  # Nhận bộ thống kê và bộ lưu trữ tùy chọn.
        self._employee_manager = employee_manager  # Lưu đối tượng quản lý nhân viên để menu gọi nghiệp vụ.
        self._department_manager = department_manager  # Lưu đối tượng quản lý phòng ban để menu gọi nghiệp vụ.
        self._statistics = self._resolve_statistics(employee_manager, statistics)  # Lưu đối tượng tìm kiếm và thống kê nhân viên.
        self._storage = storage  # Lưu bộ đọc/ghi CSV để xuất báo cáo.

    def __str__(self) -> str:  # Định nghĩa hàm __str__ để thực hiện chức năng tương ứng.
        return "Menu quản lý nhân viên"  # Trả kết quả của bước xử lý hiện tại.

    # ------------------------------------------------------------------
    # VÒNG LẶP CHÍNH
    # ------------------------------------------------------------------
    def run(self) -> None:  # Chạy menu chính đến khi người dùng thoát.
        """Chạy chương trình: hiển thị menu chính cho tới khi người dùng thoát."""
        _setup_console_encoding()  # Bật UTF-8 trước khi in nội dung tiếng Việt.
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            self._run_menu("HỆ THỐNG QUẢN LÝ NHÂN VIÊN", self._main_items(),  # Gọi hàm hỗ trợ để hoàn tất thao tác.
                           exit_label="Thoát chương trình")  # Đặt nhãn cho lựa chọn thoát menu hiện tại.
        except (KeyboardInterrupt, EOFError):  # Bắt loại lỗi này để xử lý phù hợp.
            print("\n\n  ! Đã nhận tín hiệu ngắt (Ctrl+C / Ctrl+Z).")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        print(f"\n{LINE}\n  Cảm ơn bạn đã sử dụng chương trình. Tạm biệt!\n{LINE}")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    def _run_menu(self, title: str, items: List[MenuItem], *,  # Hiển thị menu và điều phối lựa chọn.
                  exit_label: str) -> None:  # Nhận nhãn hiển thị cho lựa chọn quay lại hoặc thoát.
        """Hiển thị một menu, đọc lựa chọn và gọi hàm tương ứng; '0' để thoát/quay lại."""
        handlers = {item[0]: item[2] for item in items}  # Ánh xạ phím menu tới hàm xử lý.
        while True:  # Lặp lại khi điều kiện còn đúng.
            print(f"\n{LINE}\n  {title}\n{LINE}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            for key, label, _ in items:  # Duyệt lần lượt các phần tử cần xử lý.
                print(f"  {key}. {label}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            print(f"  0. {exit_label}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            print(THIN)  # Hiển thị thông tin hoặc kết quả cho người dùng.
            choice = self._read_choice(len(items))  # Lưu lựa chọn menu.
            if choice == "0":  # Kiểm tra điều kiện trước khi chọn nhánh.
                return  # Trả kết quả của bước xử lý hiện tại.
            self._execute(handlers[choice])  # Gọi hàm hỗ trợ để hoàn tất thao tác.

    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _read_choice(max_option: int) -> str:  # Đọc và kiểm tra lựa chọn menu.
        """Đọc lựa chọn menu; sai thì báo lỗi và nhập lại."""
        valid = {str(i) for i in range(0, max_option + 1)}  # Tạo tập lựa chọn menu hợp lệ.
        while True:  # Lặp lại khi điều kiện còn đúng.
            raw = input("Chọn chức năng: ").strip()  # Giữ dòng nhập để kiểm tra.
            if raw in valid:  # Kiểm tra điều kiện trước khi chọn nhánh.
                return raw  # Trả kết quả của bước xử lý hiện tại.
            if not raw:  # Kiểm tra điều kiện trước khi chọn nhánh.
                print(f"  ! Bạn chưa nhập gì. Vui lòng nhập số từ 0 đến {max_option}.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            else:  # Xử lý trường hợp các điều kiện trước đều sai.
                print(f"  ! Lựa chọn '{raw}' không hợp lệ. "  # Hiển thị thông tin hoặc kết quả cho người dùng.
                      f"Vui lòng nhập số từ 0 đến {max_option}.")  # Hoàn tất thông báo hướng dẫn nhập lại lựa chọn.

    def _execute(self, handler: Callable[[], None]) -> None:  # Chạy chức năng và xử lý các lỗi dự kiến.
        """Chạy một chức năng; bắt mọi lỗi để menu không bị sập."""
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            handler()  # Gọi hàm xử lý của mục menu đã chọn.
        except OperationCancelled:  # Bắt loại lỗi này để xử lý phù hợp.
            print("\n  -> Đã hủy thao tác, quay lại menu.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        except IntegrationError as exc:  # Bắt loại lỗi này để xử lý phù hợp.
            print(f"\n  [CHƯA TÍCH HỢP] {exc}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        except ValueError as exc:  # Bắt loại lỗi này để xử lý phù hợp.
            print(f"\n  [LỖI] {exc}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        except KeyError as exc:  # Bắt loại lỗi này để xử lý phù hợp.
            print(f"\n  [LỖI] {exc.args[0] if exc.args else exc}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        except OSError as exc:  # Bắt loại lỗi này để xử lý phù hợp.
            print(f"\n  [LỖI LƯU DỮ LIỆU] {exc}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        if self.pause_after_action:  # Kiểm tra điều kiện trước khi chọn nhánh.
            input("\nNhấn Enter để tiếp tục...")  # Nhận dữ liệu từ bàn phím.

    # ------------------------------------------------------------------
    # CẤU TRÚC MENU
    # ------------------------------------------------------------------
    def _main_items(self) -> List[MenuItem]:  # Khai báo các lựa chọn menu chính.
        return [  # Trả kết quả của bước xử lý hiện tại.
            ("1", "Quản lý nhân viên", lambda: self._run_menu(  # Tạo mục menu: Quản lý nhân viên.
                "QUẢN LÝ NHÂN VIÊN", self._employee_items(), exit_label="Quay lại")),  # Tạo nhánh menu quản lý nhân viên.
            ("2", "Quản lý phòng ban", lambda: self._run_menu(  # Tạo mục menu: Quản lý phòng ban.
                "QUẢN LÝ PHÒNG BAN", self._department_items(), exit_label="Quay lại")),  # Tạo nhánh menu quản lý phòng ban.
            ("3", "Tìm kiếm nhân viên", lambda: self._run_menu(  # Tạo mục menu: Tìm kiếm nhân viên.
                "TÌM KIẾM NHÂN VIÊN", self._search_items(), exit_label="Quay lại")),  # Tạo nhánh menu tìm kiếm nhân viên.
            ("4", "Sắp xếp nhân viên", lambda: self._run_menu(  # Tạo mục menu: Sắp xếp nhân viên.
                "SẮP XẾP NHÂN VIÊN", self._sort_items(), exit_label="Quay lại")),  # Tạo nhánh menu sắp xếp nhân viên.
            ("5", "Thống kê và báo cáo", lambda: self._run_menu(  # Tạo mục menu: Thống kê và báo cáo.
                "THỐNG KÊ VÀ BÁO CÁO", self._statistics_items(), exit_label="Quay lại")),  # Tạo nhánh menu thống kê và báo cáo.
        ]  # Kết thúc danh sách hoặc lời gọi vừa khai báo.

    def _employee_items(self) -> List[MenuItem]:  # Khai báo lựa chọn quản lý nhân viên.
        return [  # Trả kết quả của bước xử lý hiện tại.
            ("1", "Thêm nhân viên toàn thời gian", lambda: self._add_employee("full")),  # Tạo mục menu: Thêm nhân viên toàn thời gian.
            ("2", "Thêm nhân viên bán thời gian", lambda: self._add_employee("part")),  # Tạo mục menu: Thêm nhân viên bán thời gian.
            ("3", "Cập nhật thông tin / mức lương nhân viên", self._update_employee),  # Tạo mục menu: Cập nhật thông tin / mức lương nhân viên.
            ("4", "Chuyển phòng ban cho nhân viên", self._transfer_employee),  # Tạo mục menu: Chuyển phòng ban cho nhân viên.
            ("5", "Xóa nhân viên", self._delete_employee),  # Tạo mục menu: Xóa nhân viên.
            ("6", "Hiển thị danh sách nhân viên", self._show_employees),  # Tạo mục menu: Hiển thị danh sách nhân viên.
        ]  # Kết thúc danh sách hoặc lời gọi vừa khai báo.

    def _department_items(self) -> List[MenuItem]:  # Khai báo lựa chọn quản lý phòng ban.
        return [  # Trả kết quả của bước xử lý hiện tại.
            ("1", "Thêm phòng ban", self._add_department),  # Tạo mục menu: Thêm phòng ban.
            ("2", "Sửa thông tin phòng ban", self._update_department),  # Tạo mục menu: Sửa thông tin phòng ban.
            ("3", "Xóa phòng ban", self._delete_department),  # Tạo mục menu: Xóa phòng ban.
            ("4", "Hiển thị danh sách phòng ban", self._show_departments),  # Tạo mục menu: Hiển thị danh sách phòng ban.
        ]  # Kết thúc danh sách hoặc lời gọi vừa khai báo.

    def _search_items(self) -> List[MenuItem]:  # Khai báo lựa chọn tìm kiếm.
        return [  # Trả kết quả của bước xử lý hiện tại.
            ("1", "Tìm theo mã nhân viên (chính xác)", self._search_by_id),  # Tạo mục menu: Tìm theo mã nhân viên (chính xác).
            ("2", "Tìm theo họ tên (gần đúng)", self._search_by_name),  # Tạo mục menu: Tìm theo họ tên (gần đúng).
            ("3", "Tìm theo phòng ban", self._search_by_department),  # Tạo mục menu: Tìm theo phòng ban.
        ]  # Kết thúc danh sách hoặc lời gọi vừa khai báo.

    def _sort_items(self) -> List[MenuItem]:  # Khai báo lựa chọn sắp xếp.
        return [  # Trả kết quả của bước xử lý hiện tại.
            ("1", "Theo lương giảm dần", lambda: self._sort("salary", True)),  # Tạo mục menu: Theo lương giảm dần.
            ("2", "Theo lương tăng dần", lambda: self._sort("salary", False)),  # Tạo mục menu: Theo lương tăng dần.
            ("3", "Theo tên tăng dần (A -> Z)", lambda: self._sort("name", False)),  # Tạo mục menu: Theo tên tăng dần (A -> Z).
            ("4", "Theo tên giảm dần (Z -> A)", lambda: self._sort("name", True)),  # Tạo mục menu: Theo tên giảm dần (Z -> A).
        ]  # Kết thúc danh sách hoặc lời gọi vừa khai báo.

    def _statistics_items(self) -> List[MenuItem]:  # Khai báo lựa chọn thống kê.
        return [  # Trả kết quả của bước xử lý hiện tại.
            ("1", "Tổng quỹ lương", self._show_total_salary),  # Tạo mục menu: Tổng quỹ lương.
            ("2", "Số nhân viên theo từng phòng ban", self._show_count_by_department),  # Tạo mục menu: Số nhân viên theo từng phòng ban.
            ("3", "Nhân viên có lương cao nhất", self._show_highest_paid),  # Tạo mục menu: Nhân viên có lương cao nhất.
            ("4", "Báo cáo tổng hợp (cả 3 mục trên)", self._show_full_report),  # Tạo mục menu: Báo cáo tổng hợp (cả 3 mục trên).
            ("5", "Xuất báo cáo lương ra CSV", self._export_payroll_report),  # Tạo mục menu: Xuất báo cáo lương ra CSV.
        ]  # Kết thúc danh sách hoặc lời gọi vừa khai báo.

    # ==================================================================
    # QUẢN LÝ NHÂN VIÊN
    # ==================================================================
    def _add_employee(self, kind: str) -> None:  # Nhập dữ liệu và thêm nhân viên.
        """Thêm nhân viên toàn thời gian ('full') hoặc bán thời gian ('part')."""
        label = "TOÀN THỜI GIAN" if kind == "full" else "BÁN THỜI GIAN"  # Chọn nhãn theo loại nhân viên đang được thêm.
        self._title(f"THÊM NHÂN VIÊN {label}")  # Hiển thị tiêu đề chức năng.
        print(f"(Gõ {CANCEL_TOKEN} bất kỳ lúc nào để hủy)\n")  # Hiển thị thông tin hoặc kết quả cho người dùng.

        # Phải có phòng ban trước khi thêm nhân viên (kiểm tra mã phòng ban hợp lệ)
        department_id = self._pick_department("Mã phòng ban: ")  # Lưu mã phòng ban.

        while True:  # Lặp lại khi điều kiện còn đúng.
            employee_id = read_id("Mã nhân viên: ")  # Lưu mã nhân viên.
            if self._find_employee(employee_id) is None:  # Kiểm tra điều kiện trước khi chọn nhánh.
                break  # Kết thúc vòng lặp khi đã đủ điều kiện.
            print(f"  ! Mã '{employee_id}' đã tồn tại. Vui lòng nhập mã khác.")  # Hiển thị thông tin hoặc kết quả cho người dùng.

        data: Dict[str, Any] = {  # Tập hợp dữ liệu tạo nhân viên.
            "employee_id": employee_id,  # Lưu mã nhân viên.
            "full_name": read_person_name("Họ và tên: "),  # Đọc và lưu họ tên nhân viên.
            "birth_year": read_int(  # Đọc năm sinh trong giới hạn cho phép.
                f"Năm sinh ({MIN_BIRTH_YEAR}-{date.today().year - MIN_WORKING_AGE}): ",  # Hiển thị khoảng năm sinh hợp lệ.
                label="Năm sinh", minimum=MIN_BIRTH_YEAR,  # Lưu nhãn hiển thị.
                maximum=date.today().year - MIN_WORKING_AGE),  # Giới hạn năm sinh để đảm bảo đủ tuổi lao động.
            "department_id": department_id,  # Lưu mã phòng ban của nhân viên.
        }  # Kết thúc từ điển dữ liệu nhân viên.
        if kind == "full":  # Kiểm tra điều kiện trước khi chọn nhánh.
            data["base_salary"] = read_number("Lương cơ bản (VND): ", label="Lương cơ bản")  # Đọc lương cơ bản của nhân viên toàn thời gian.
            data["allowance"] = read_number("Phụ cấp (VND): ", label="Phụ cấp")  # Đọc phụ cấp của nhân viên toàn thời gian.
        else:  # Xử lý trường hợp các điều kiện trước đều sai.
            data["hours_worked"] = read_number("Số giờ làm: ", label="Số giờ làm")  # Đọc số giờ làm của nhân viên bán thời gian.
            data["hourly_rate"] = read_number("Đơn giá mỗi giờ (VND): ", label="Đơn giá")  # Đọc đơn giá theo giờ của nhân viên bán thời gian.

        employee = self._build_employee(kind, data)  # Lưu nhân viên đang thao tác.
        self._call(self._employee_manager, EM_ADD, employee)  # Gọi thao tác nghiệp vụ tương ứng.
        print(f"\n  [OK] Đã thêm nhân viên '{employee_id}' thành công.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        self._print_employee_table([employee])  # Hiển thị thông tin nhân viên.

    def _update_employee(self) -> None:  # Nhập và cập nhật nhân viên.
        """Cập nhật thông tin nhân viên: Enter để giữ nguyên giá trị hiện tại."""
        self._title("CẬP NHẬT THÔNG TIN NHÂN VIÊN")  # Hiển thị tiêu đề chức năng.
        employee = self._read_existing_employee("Mã nhân viên cần cập nhật: ")  # Lưu nhân viên đang thao tác.
        employee_id = employee.employee_id  # Lưu mã nhân viên.
        print("\nThông tin hiện tại:")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        self._print_employee_table([employee])  # Hiển thị thông tin nhân viên.
        print(f"\nNhập giá trị mới (Enter = giữ nguyên, {CANCEL_TOKEN} = hủy):")  # Hiển thị thông tin hoặc kết quả cho người dùng.

        changes: Dict[str, Any] = {}  # Tập hợp các trường có thay đổi.

        name = read_person_name(f"  Họ tên [{employee.full_name}]: ", allow_blank=True)  # Lưu tên cần xử lý.
        if name and name != employee.full_name:  # Kiểm tra điều kiện trước khi chọn nhánh.
            changes["full_name"] = name  # Ghi nhận họ tên mới để cập nhật.

        year = read_int(  # Lưu năm sinh mới.
            f"  Năm sinh [{employee.birth_year}]: ", label="Năm sinh",  # Nhắc lại năm sinh hiện tại khi hỏi giá trị mới.
            minimum=MIN_BIRTH_YEAR, maximum=date.today().year - MIN_WORKING_AGE,  # Giới hạn năm sinh mới trong khoảng hợp lệ.
            allow_blank=True)  # Cho phép Enter để giữ nguyên giá trị hiện tại.
        if year is not None and year != employee.birth_year:  # Kiểm tra điều kiện trước khi chọn nhánh.
            changes["birth_year"] = year  # Ghi nhận năm sinh mới để cập nhật.

        dept_id = self._pick_department(  # Lưu mã phòng ban được chọn.
            f"  Mã phòng ban [{employee.department_id}]: ", allow_blank=True)  # Hiển thị phòng ban hiện tại trước khi đổi.
        if dept_id and dept_id != employee.department_id:  # Kiểm tra điều kiện trước khi chọn nhánh.
            changes["department_id"] = dept_id  # Ghi nhận phòng ban mới để cập nhật.

        kind = self._kind_of(employee)  # Lưu loại nhân viên đang xử lý.
        if kind == "full":  # Kiểm tra điều kiện trước khi chọn nhánh.
            self._ask_change(changes, "base_salary", employee.base_salary,  # Đọc giá trị mới cho trường tương ứng.
                             "Lương cơ bản", "VND", money=True)  # Hiển thị đơn vị tiền cho lương cơ bản.
            self._ask_change(changes, "allowance", employee.allowance,  # Đọc giá trị mới cho trường tương ứng.
                             "Phụ cấp", "VND", money=True)  # Hiển thị đơn vị tiền cho phụ cấp.
        elif kind == "part":  # Kiểm tra điều kiện tiếp theo nếu nhánh trước sai.
            self._ask_change(changes, "hours_worked", employee.hours_worked,  # Đọc giá trị mới cho trường tương ứng.
                             "Số giờ làm", "giờ")  # Hiển thị đơn vị giờ cho số giờ làm.
            self._ask_change(changes, "hourly_rate", employee.hourly_rate,  # Đọc giá trị mới cho trường tương ứng.
                             "Đơn giá mỗi giờ", "VND", money=True)  # Hiển thị đơn vị tiền cho đơn giá giờ.

        if not changes:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("\n  (Không có thay đổi nào được nhập, dữ liệu giữ nguyên.)")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.

        self._call(self._employee_manager, EM_UPDATE, employee_id, **changes)  # Gọi thao tác nghiệp vụ tương ứng.
        print(f"\n  [OK] Đã cập nhật nhân viên '{employee_id}' "  # Hiển thị thông tin hoặc kết quả cho người dùng.
              f"({len(changes)} trường: {', '.join(changes)}).")  # Bổ sung số trường đã sửa vào thông báo kết quả.
        updated = self._find_employee(employee_id)  # Tìm lại nhân viên sau khi cập nhật.
        if updated is not None:  # Kiểm tra điều kiện trước khi chọn nhánh.
            self._print_employee_table([updated])  # Hiển thị thông tin nhân viên.

    def _transfer_employee(self) -> None:  # Chuyển nhân viên sang phòng ban khác.
        """Chuyển nhân viên sang phòng ban khác."""
        self._title("CHUYỂN PHÒNG BAN")  # Hiển thị tiêu đề chức năng.
        employee = self._read_existing_employee("Mã nhân viên cần chuyển: ")  # Lưu nhân viên đang thao tác.
        names = self._department_names()  # Tạo bảng tra tên phòng ban.
        current = employee.department_id  # Lưu mã phòng ban hiện tại.
        print(f"\nNhân viên: {employee.full_name} - "  # Hiển thị thông tin hoặc kết quả cho người dùng.
              f"phòng ban hiện tại: {self._dept_label(current, names)}")  # Ghép tên phòng ban hiện tại vào dòng thông tin.

        while True:  # Lặp lại khi điều kiện còn đúng.
            new_id = self._pick_department("Mã phòng ban mới: ")  # Lưu mã phòng ban mới.
            if new_id == current:  # Kiểm tra điều kiện trước khi chọn nhánh.
                print("  ! Nhân viên đã thuộc phòng ban này. Hãy chọn phòng ban khác.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
                continue  # Bỏ qua lượt này và chuyển sang lượt tiếp theo.
            break  # Kết thúc vòng lặp khi đã đủ điều kiện.

        self._call(self._employee_manager, EM_UPDATE, employee.employee_id,  # Gọi thao tác nghiệp vụ tương ứng.
                   department_id=new_id)  # Lưu mã phòng ban.
        names = self._department_names()  # Tạo bảng tra tên phòng ban.
        print(f"\n  [OK] Đã chuyển '{employee.full_name}' từ "  # Hiển thị thông tin hoặc kết quả cho người dùng.
              f"{self._dept_label(current, names)} sang {self._dept_label(new_id, names)}.")  # Thông báo phòng ban cũ và phòng ban mới.

    def _delete_employee(self) -> None:  # Xác nhận trước khi xóa nhân viên.
        """Xóa nhân viên sau khi hiển thị thông tin và xác nhận."""
        self._title("XÓA NHÂN VIÊN")  # Hiển thị tiêu đề chức năng.
        employee = self._read_existing_employee("Mã nhân viên cần xóa: ")  # Lưu nhân viên đang thao tác.
        self._print_employee_table([employee])  # Hiển thị thông tin nhân viên.
        # Nhân viên không có dữ liệu phụ thuộc trong phạm vi đề tài nên chỉ cần xác nhận.
        if not confirm(f"\nBạn chắc chắn muốn xóa nhân viên '{employee.employee_id}'?"):  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("\n  -> Đã hủy, không xóa nhân viên nào.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        self._call(self._employee_manager, EM_DELETE, employee.employee_id)  # Gọi thao tác nghiệp vụ tương ứng.
        print(f"\n  [OK] Đã xóa nhân viên '{employee.employee_id}'.")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    def _show_employees(self) -> None:  # Hiển thị danh sách nhân viên.
        self._title("DANH SÁCH NHÂN VIÊN")  # Hiển thị tiêu đề chức năng.
        self._print_employee_table(self._all_employees())  # Hiển thị thông tin nhân viên.

    # ==================================================================
    # QUẢN LÝ PHÒNG BAN
    # ==================================================================
    def _add_department(self) -> None:  # Nhập và thêm phòng ban.
        self._title("THÊM PHÒNG BAN")  # Hiển thị tiêu đề chức năng.
        print(f"(Gõ {CANCEL_TOKEN} bất kỳ lúc nào để hủy)\n")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        while True:  # Lặp lại khi điều kiện còn đúng.
            department_id = read_id("Mã phòng ban: ")  # Lưu mã phòng ban.
            if self._find_department(department_id) is None:  # Kiểm tra điều kiện trước khi chọn nhánh.
                break  # Kết thúc vòng lặp khi đã đủ điều kiện.
            print(f"  ! Mã '{department_id}' đã tồn tại. Vui lòng nhập mã khác.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        name = read_text("Tên phòng ban: ")  # Lưu tên cần xử lý.
        department = self._build_department(department_id, name)  # Lưu phòng ban đang thao tác.
        self._call(self._department_manager, DM_ADD, department)  # Gọi thao tác nghiệp vụ tương ứng.
        print(f"\n  [OK] Đã thêm phòng ban '{department_id}' - {name}.")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    def _update_department(self) -> None:  # Đổi tên phòng ban đã chọn.
        self._title("SỬA THÔNG TIN PHÒNG BAN")  # Hiển thị tiêu đề chức năng.
        department = self._read_existing_department("Mã phòng ban cần sửa: ")  # Lưu phòng ban đang thao tác.
        old_name = department.department_name  # Giữ tên cũ để so sánh.
        print(f"\nTên hiện tại: {old_name}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        new_name = read_text("Tên mới (Enter = giữ nguyên): ", allow_blank=True)  # Lưu tên phòng ban mới.
        if not new_name or new_name == old_name:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("\n  (Không có thay đổi nào, dữ liệu giữ nguyên.)")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        self._call(self._department_manager, DM_UPDATE, department.department_id,  # Gọi thao tác nghiệp vụ tương ứng.
                   department_name=new_name)  # Gửi tên phòng ban mới đến lớp quản lý.
        print(f"\n  [OK] Đã đổi tên phòng ban '{department.department_id}': "  # Hiển thị thông tin hoặc kết quả cho người dùng.
              f"'{old_name}' -> '{new_name}'.")  # Hiển thị tên cũ và tên mới sau khi đổi.

    def _delete_department(self) -> None:  # Chỉ xóa phòng ban khi không còn nhân viên.
        """Xóa phòng ban; KHÔNG cho xóa khi còn nhân viên thuộc phòng ban đó."""
        self._title("XÓA PHÒNG BAN")  # Hiển thị tiêu đề chức năng.
        department = self._read_existing_department("Mã phòng ban cần xóa: ")  # Lưu phòng ban đang thao tác.
        members = self._employees_in(department.department_id)  # Lưu nhân viên thuộc phòng ban.
        if members:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print(f"\n  [KHÔNG THỂ XÓA] Phòng ban '{department.department_name}' "  # Hiển thị thông tin hoặc kết quả cho người dùng.
                  f"({department.department_id}) vẫn còn {len(members)} nhân viên:")  # Nêu mã phòng ban và số nhân viên đang trực thuộc.
            self._print_employee_table(members)  # Hiển thị thông tin nhân viên.
            print("  -> Hãy chuyển hoặc xóa các nhân viên này trước khi xóa phòng ban.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        if not confirm(f"\nBạn chắc chắn muốn xóa phòng ban "  # Kiểm tra điều kiện trước khi chọn nhánh.
                       f"'{department.department_name}' ({department.department_id})?"):  # Hiển thị phòng ban cần xác nhận xóa.
            print("\n  -> Đã hủy, không xóa phòng ban nào.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        self._call(self._department_manager, DM_DELETE, department.department_id)  # Gọi thao tác nghiệp vụ tương ứng.
        print(f"\n  [OK] Đã xóa phòng ban '{department.department_id}'.")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    def _show_departments(self) -> None:  # Hiển thị danh sách phòng ban.
        self._title("DANH SÁCH PHÒNG BAN")  # Hiển thị tiêu đề chức năng.
        self._print_department_table()  # Hiển thị thông tin phòng ban.

    # ==================================================================
    # TÌM KIẾM
    # ==================================================================
    def _search_by_id(self) -> None:  # Tìm nhân viên theo mã chính xác.
        self._title("TÌM THEO MÃ NHÂN VIÊN")  # Hiển thị tiêu đề chức năng.
        employee_id = read_id("Nhập mã nhân viên: ")  # Lưu mã nhân viên.
        employee = self._find_employee(employee_id)  # Lưu nhân viên đang thao tác.
        if employee is None:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print(f"\n  Không tìm thấy nhân viên có mã '{employee_id}'.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        self._print_employee_table([employee])  # Hiển thị thông tin nhân viên.

    def _search_by_name(self) -> None:  # Tìm nhân viên theo tên gần đúng.
        self._title("TÌM THEO HỌ TÊN")  # Hiển thị tiêu đề chức năng.
        keyword = read_text("Nhập họ tên (hoặc một phần họ tên): ")  # Lưu từ khóa đã chuẩn hóa.
        result = self._as_list(self._call(self._statistics, ST_BY_NAME, keyword))  # Lưu kết quả trả về.
        if not result:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print(f"\n  Không tìm thấy nhân viên nào có tên chứa '{keyword}'.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        print(f"\n  Tìm thấy {len(result)} nhân viên:")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        self._print_employee_table(result)  # Hiển thị thông tin nhân viên.

    def _search_by_department(self) -> None:  # Lọc nhân viên theo phòng ban.
        self._title("TÌM THEO PHÒNG BAN")  # Hiển thị tiêu đề chức năng.
        department_id = self._pick_department("Nhập mã phòng ban: ")  # Lưu mã phòng ban.
        result = self._as_list(self._call(self._statistics, ST_BY_DEPT, department_id))  # Lưu kết quả trả về.
        if not result:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print(f"\n  Phòng ban '{department_id}' hiện chưa có nhân viên nào.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        print(f"\n  Phòng ban '{department_id}' có {len(result)} nhân viên:")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        self._print_employee_table(result)  # Hiển thị thông tin nhân viên.

    # ==================================================================
    # SẮP XẾP
    # ==================================================================
    def _sort(self, criteria: str, descending: bool) -> None:  # Sắp xếp theo tiêu chí đã chọn.
        field = "LƯƠNG" if criteria == "salary" else "TÊN"  # Chọn tên tiêu chí hiển thị khi sắp xếp.
        order = "GIẢM DẦN" if descending else "TĂNG DẦN"  # Chọn nhãn thứ tự tăng hoặc giảm.
        self._title(f"DANH SÁCH NHÂN VIÊN - SẮP XẾP THEO {field} {order}")  # Hiển thị tiêu đề chức năng.
        result = self._as_list(  # Lưu kết quả trả về.
            self._call(self._statistics, ST_SORT, criteria, descending=descending))  # Yêu cầu bộ thống kê sắp xếp danh sách.
        self._print_employee_table(result)  # Hiển thị thông tin nhân viên.

    # ==================================================================
    # THỐNG KÊ VÀ BÁO CÁO
    # ==================================================================
    def _show_total_salary(self) -> None:  # Hiển thị tổng quỹ lương.
        self._title("TỔNG QUỸ LƯƠNG")  # Hiển thị tiêu đề chức năng.
        total = self._call(self._statistics, ST_TOTAL)  # Lưu tổng quỹ lương.
        count = len(self._all_employees())  # Lưu số lượng nhân viên.
        print(f"  Số nhân viên     : {count}")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        print(f"  Tổng quỹ lương   : {format_number(total)} VND")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    def _show_count_by_department(self) -> None:  # Hiển thị số nhân viên theo phòng ban.
        self._title("SỐ NHÂN VIÊN THEO PHÒNG BAN")  # Hiển thị tiêu đề chức năng.
        counts: Dict[Any, int] = dict(self._call(self._statistics, ST_COUNT))  # Lưu số nhân viên của từng phòng ban.
        names = self._department_names()  # Tạo bảng tra tên phòng ban.
        ids = list(names) + [d for d in counts if d not in names]  # Lưu các mã phòng ban cần hiển thị.
        if not ids:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("  (Chưa có phòng ban nào để thống kê)")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        rows = [(d, names.get(d, "(không rõ)"), counts.get(d, 0)) for d in ids]  # Chuẩn bị các dòng dữ liệu hiển thị.
        _print_table(("Mã PB", "Tên phòng ban", "Số NV"), (8, 28, 6),  # Gọi hàm hỗ trợ để hoàn tất thao tác.
                     ("<", "<", ">"), rows)  # Căn lề từng cột rồi in các dòng thống kê.
        print(f"\n  Tổng cộng: {sum(counts.values())} nhân viên.")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    def _show_highest_paid(self) -> None:  # Hiển thị nhân viên lương cao nhất.
        self._title("NHÂN VIÊN CÓ LƯƠNG CAO NHẤT")  # Hiển thị tiêu đề chức năng.
        top = self._as_list(self._call(self._statistics, ST_TOP))  # Lưu danh sách nhân viên lương cao nhất.
        if not top:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("  (Danh sách nhân viên đang trống)")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        if len(top) > 1:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print(f"  Có {len(top)} nhân viên đồng hạng lương cao nhất:\n")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        self._print_employee_table(top)  # Hiển thị thông tin nhân viên.

    def _show_full_report(self) -> None:  # Hiển thị các thống kê tổng hợp.
        self._show_total_salary()  # Gọi hàm hỗ trợ để hoàn tất thao tác.
        self._show_count_by_department()  # Gọi hàm hỗ trợ để hoàn tất thao tác.
        self._show_highest_paid()  # Gọi hàm hỗ trợ để hoàn tất thao tác.

    def _export_payroll_report(self) -> None:  # Xuất bảng lương ra CSV.
        self._title("XUẤT BÁO CÁO LƯƠNG")  # Hiển thị tiêu đề chức năng.
        if self._storage is None:  # Kiểm tra điều kiện trước khi chọn nhánh.
            raise IntegrationError("Chưa cấu hình bộ lưu CSV cho chức năng xuất báo cáo.")  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
        path = self._storage.export_payroll_report(  # Lưu đường dẫn tệp báo cáo.
            self._all_departments(), self._all_employees()  # Gọi hàm hỗ trợ để hoàn tất thao tác.
        )  # Kết thúc lời gọi hàm nhiều dòng.
        print(f"  [OK] Đã xuất báo cáo lương: {path}")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    # ==================================================================
    # HÀM HỖ TRỢ: GỌI ĐỐI TƯỢNG NGHIỆP VỤ
    # ==================================================================
    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _call(target: Any, method_name: str, *args: Any, **kwargs: Any) -> Any:  # Gọi nghiệp vụ và kiểm tra kết quả.
        """Gọi target.method_name(...); thiếu phương thức -> IntegrationError rõ ràng."""
        method = getattr(target, method_name, None)  # Lấy phương thức cần gọi.
        if not callable(method):  # Kiểm tra điều kiện trước khi chọn nhánh.
            raise IntegrationError(  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
                f"Thiếu phương thức {type(target).__name__}.{method_name}(). "  # Tạo thông báo cho biết phương thức tích hợp còn thiếu.
                "Hãy kiểm tra lại hợp đồng giao diện ở đầu tệp menu.py.")  # Hướng dẫn kiểm tra tên phương thức giữa các mô-đun.
        result = method(*args, **kwargs)  # Lưu kết quả trả về.
        if result is False:  # Kiểm tra điều kiện trước khi chọn nhánh.
            raise ValueError(f"Thao tác {method_name} không thực hiện được.")  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
        return result  # Trả kết quả của bước xử lý hiện tại.

    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _resolve_statistics(employee_manager: Any, statistics: Any) -> Any:  # Chọn đối tượng thống kê cần dùng.
        """Xác định đối tượng thống kê: tham số > EmployeeStatistics > employee_manager."""
        if statistics is not None:  # Kiểm tra điều kiện trước khi chọn nhánh.
            return statistics  # Trả kết quả của bước xử lý hiện tại.
        from employee_statistics import EmployeeStatistics  # Nạp lớp thống kê để menu sử dụng.
        return EmployeeStatistics(employee_manager)  # Trả kết quả của bước xử lý hiện tại.

    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _build_employee(kind: str, data: Dict[str, Any]) -> Any:  # Tạo đối tượng đúng loại nhân viên.
        """
        Tạo thực thể nhân viên. Nếu constructor của employee.py khác dự kiến,
        chỉ cần chỉnh hàm này.
        """
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            from employee import FullTimeEmployee, PartTimeEmployee  # Nạp hai loại nhân viên để tạo đúng đối tượng.
        except ImportError as exc:  # Bắt loại lỗi này để xử lý phù hợp.
            raise IntegrationError(f"Không nạp được employee.py ({exc}).") from exc  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
        if kind == "full":  # Kiểm tra điều kiện trước khi chọn nhánh.
            return FullTimeEmployee(**data)  # Trả kết quả của bước xử lý hiện tại.
        return PartTimeEmployee(base_salary=PART_TIME_BASE_SALARY, **data)  # Trả kết quả của bước xử lý hiện tại.

    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _build_department(department_id: str, name: str) -> Any:  # Tạo đối tượng phòng ban.
        """Tạo thực thể phòng ban (chỉnh tại đây nếu constructor khác)."""
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            from department import Department  # Nạp lớp Department để tạo phòng ban.
        except ImportError as exc:  # Bắt loại lỗi này để xử lý phù hợp.
            raise IntegrationError(f"Không nạp được department.py ({exc}).") from exc  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
        return Department(department_id=department_id, department_name=name)  # Trả kết quả của bước xử lý hiện tại.

    # ---- truy vấn dữ liệu -------------------------------------------
    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _as_list(result: Any) -> List[Any]:  # Chuẩn hóa kết quả thành danh sách.
        """Chuẩn hóa kết quả (list / dict / None) thành list."""
        if result is None:  # Kiểm tra điều kiện trước khi chọn nhánh.
            return []  # Trả kết quả của bước xử lý hiện tại.
        if isinstance(result, dict):  # Kiểm tra điều kiện trước khi chọn nhánh.
            return list(result.values())  # Trả kết quả của bước xử lý hiện tại.
        return list(result)  # Trả kết quả của bước xử lý hiện tại.

    def _all_employees(self) -> List[Any]:  # Lấy danh sách toàn bộ nhân viên.
        return self._as_list(self._call(self._employee_manager, EM_GET_ALL))  # Trả kết quả của bước xử lý hiện tại.

    def _all_departments(self) -> List[Any]:  # Lấy danh sách toàn bộ phòng ban.
        return self._as_list(self._call(self._department_manager, DM_GET_ALL))  # Trả kết quả của bước xử lý hiện tại.

    def _employees_in(self, department_id: str) -> List[Any]:  # Lọc nhân viên theo mã phòng ban.
        return [e for e in self._all_employees() if e.department_id == department_id]  # Trả kết quả của bước xử lý hiện tại.

    def _find_employee(self, employee_id: str) -> Optional[Any]:  # Tìm nhân viên theo mã.
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            return self._call(self._employee_manager, EM_FIND, employee_id)  # Trả kết quả của bước xử lý hiện tại.
        except (KeyError, ValueError):  # Bắt loại lỗi này để xử lý phù hợp.
            return None  # Trả kết quả của bước xử lý hiện tại.

    def _find_department(self, department_id: str) -> Optional[Any]:  # Tìm phòng ban theo mã.
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            return self._call(self._department_manager, DM_FIND, department_id)  # Trả kết quả của bước xử lý hiện tại.
        except (KeyError, ValueError):  # Bắt loại lỗi này để xử lý phù hợp.
            return None  # Trả kết quả của bước xử lý hiện tại.

    def _read_existing_employee(self, prompt: str) -> Any:  # Đọc mã và lấy nhân viên tồn tại.
        employee_id = read_id(prompt)  # Lưu mã nhân viên.
        employee = self._find_employee(employee_id)  # Lưu nhân viên đang thao tác.
        if employee is None:  # Kiểm tra điều kiện trước khi chọn nhánh.
            raise ValueError(f"Không tìm thấy nhân viên có mã '{employee_id}'.")  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
        return employee  # Trả kết quả của bước xử lý hiện tại.

    def _read_existing_department(self, prompt: str) -> Any:  # Đọc mã và lấy phòng ban tồn tại.
        department_id = read_id(prompt)  # Lưu mã phòng ban.
        department = self._find_department(department_id)  # Lưu phòng ban đang thao tác.
        if department is None:  # Kiểm tra điều kiện trước khi chọn nhánh.
            raise ValueError(f"Không tìm thấy phòng ban có mã '{department_id}'.")  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
        return department  # Trả kết quả của bước xử lý hiện tại.

    def _pick_department(self, prompt: str, *, allow_blank: bool = False) -> str:  # Yêu cầu chọn phòng ban hợp lệ.
        """Hiện danh sách phòng ban rồi bắt nhập mã tồn tại (sai thì nhập lại)."""
        if not self._all_departments():  # Kiểm tra điều kiện trước khi chọn nhánh.
            raise ValueError("Chưa có phòng ban nào trong hệ thống. "  # Báo lỗi khi dữ liệu hoặc thao tác không hợp lệ.
                             "Hãy thêm phòng ban trước (Menu -> Quản lý phòng ban).")  # Hướng dẫn thêm phòng ban trước khi tạo nhân viên.
        self._print_department_table(with_counts=False)  # Hiển thị danh sách mã phòng ban để chọn.
        print()  # Hiển thị thông tin hoặc kết quả cho người dùng.
        while True:  # Lặp lại khi điều kiện còn đúng.
            department_id = read_id(prompt, allow_blank=allow_blank)  # Lưu mã phòng ban.
            if not department_id and allow_blank:  # Kiểm tra điều kiện trước khi chọn nhánh.
                return ""  # Trả kết quả của bước xử lý hiện tại.
            if self._find_department(department_id) is not None:  # Kiểm tra điều kiện trước khi chọn nhánh.
                return department_id  # Trả kết quả của bước xử lý hiện tại.
            print(f"  ! Không có phòng ban nào mã '{department_id}'. "  # Hiển thị thông tin hoặc kết quả cho người dùng.
                  "Vui lòng chọn một mã trong danh sách.")  # Nhắc chọn mã có trong danh sách phòng ban.

    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _ask_change(changes: Dict[str, Any], field: str, current: Any,  # Đọc giá trị mới hoặc giữ giá trị hiện tại.
                    label: str, unit: str, *, money: bool = False) -> None:  # Lưu nhãn hiển thị.
        """Hỏi giá trị mới của một trường số; Enter = giữ nguyên."""
        shown = format_number(current) if money else current  # Chuẩn bị giá trị để hiển thị.
        value = read_number(f"  {label} [{shown} {unit}]: ", label=label,  # Lưu giá trị sau khi kiểm tra.
                            allow_blank=True)  # Cho phép Enter để giữ nguyên giá trị hiện tại.
        if value is not None and value != current:  # Kiểm tra điều kiện trước khi chọn nhánh.
            changes[field] = value  # Lưu giá trị mới nếu khác giá trị hiện tại.

    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _kind_of(employee: Any) -> Optional[str]:  # Xác định loại nhân viên qua thuộc tính.
        """Phân loại bằng thuộc tính (duck typing): 'full', 'part' hoặc None."""
        if hasattr(employee, "hourly_rate"):  # Kiểm tra điều kiện trước khi chọn nhánh.
            return "part"  # Trả kết quả của bước xử lý hiện tại.
        if hasattr(employee, "allowance"):  # Kiểm tra điều kiện trước khi chọn nhánh.
            return "full"  # Trả kết quả của bước xử lý hiện tại.
        return None  # Trả kết quả của bước xử lý hiện tại.

    # ---- hiển thị ---------------------------------------------------
    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _title(text: str) -> None:  # In tiêu đề màn hình hiện tại.
        print(f"\n{THIN}\n  {text}\n{THIN}")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    def _department_names(self) -> Dict[Any, str]:  # Lập bảng tra tên phòng ban.
        """Bảng tra {mã phòng ban: tên}; nếu chưa tích hợp thì trả về rỗng."""
        try:  # Bắt đầu phần có thể phát sinh lỗi.
            return {d.department_id: d.department_name for d in self._all_departments()}  # Trả kết quả của bước xử lý hiện tại.
        except IntegrationError:  # Bắt loại lỗi này để xử lý phù hợp.
            return {}  # Trả kết quả của bước xử lý hiện tại.

    @staticmethod  # Đánh dấu hàm không cần đối tượng self.
    def _dept_label(department_id: Any, names: Dict[Any, str]) -> str:  # Tạo nhãn hiển thị cho phòng ban.
        name = names.get(department_id)  # Lưu tên cần xử lý.
        return f"{name} ({department_id})" if name else str(department_id)  # Trả kết quả của bước xử lý hiện tại.

    def _print_employee_table(self, employees: Sequence[Any]) -> None:  # In nhân viên theo dạng bảng.
        """In danh sách nhân viên dạng cột; xử lý danh sách rỗng."""
        if not employees:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("  (Danh sách trống - chưa có nhân viên nào)")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        names = self._department_names()  # Tạo bảng tra tên phòng ban.
        rows = []  # Chuẩn bị các dòng dữ liệu hiển thị.
        for e in employees:  # Duyệt lần lượt các phần tử cần xử lý.
            kind = self._kind_of(e)  # Lưu loại nhân viên đang xử lý.
            kind_label = {"full": "Toàn thời gian",  # Chọn nhãn loại nhân viên.
                          "part": "Bán thời gian"}.get(kind, type(e).__name__)  # Đặt nhãn hiển thị cho nhân viên bán thời gian.
            rows.append((e.employee_id, e.full_name, e.birth_year,  # Thêm dữ liệu vào danh sách kết quả.
                         names.get(e.department_id, e.department_id),  # Lấy tên phòng ban tương ứng với mã nhân viên.
                         kind_label, format_number(e.calculate_salary())))  # Thêm loại nhân viên và lương đã tính vào dòng bảng.
        _print_table(  # Gọi hàm hỗ trợ để hoàn tất thao tác.
            ("Mã NV", "Họ và tên", "Năm sinh", "Phòng ban", "Loại", "Lương (VND)"),  # Đặt tiêu đề các cột thông tin nhân viên.
            (7, 22, 8, 16, 14, 14),  # Đặt độ rộng cho từng cột thông tin nhân viên.
            ("<", "<", "^", "<", "<", ">"), rows)  # Căn lề các cột rồi in bảng nhân viên.
        print(f"\n  Tổng: {len(rows)} nhân viên.")  # Hiển thị thông tin hoặc kết quả cho người dùng.

    def _print_department_table(self, *, with_counts: bool = True) -> None:  # In phòng ban và số nhân viên.
        """In danh sách phòng ban (kèm số nhân viên nếu with_counts)."""
        departments = self._all_departments()  # Lấy danh sách phòng ban để hiển thị.
        if not departments:  # Kiểm tra điều kiện trước khi chọn nhánh.
            print("  (Danh sách trống - chưa có phòng ban nào)")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            return  # Trả kết quả của bước xử lý hiện tại.
        if with_counts:  # Kiểm tra điều kiện trước khi chọn nhánh.
            employees = self._all_employees()  # Lấy nhân viên để đếm theo từng phòng ban.
            rows = [(d.department_id, d.department_name,  # Chuẩn bị các dòng dữ liệu hiển thị.
                     sum(1 for e in employees if e.department_id == d.department_id))  # Đếm số nhân viên thuộc phòng ban hiện tại.
                    for d in departments]  # Duyệt lần lượt các phần tử cần xử lý.
            _print_table(("Mã PB", "Tên phòng ban", "Số NV"), (8, 28, 6),  # Gọi hàm hỗ trợ để hoàn tất thao tác.
                         ("<", "<", ">"), rows)  # Căn lề từng cột rồi in các dòng thống kê.
            print(f"\n  Tổng: {len(rows)} phòng ban.")  # Hiển thị thông tin hoặc kết quả cho người dùng.
        else:  # Xử lý trường hợp các điều kiện trước đều sai.
            rows = [(d.department_id, d.department_name) for d in departments]  # Chuẩn bị các dòng dữ liệu hiển thị.
            print("Danh sách phòng ban hiện có:")  # Hiển thị thông tin hoặc kết quả cho người dùng.
            _print_table(("Mã PB", "Tên phòng ban"), (8, 28), ("<", "<"), rows)  # Gọi hàm hỗ trợ để hoàn tất thao tác.


if __name__ == "__main__":  # Kiểm tra điều kiện trước khi chọn nhánh.
    print("Tệp menu.py không chạy độc lập. Hãy chạy: python main.py")  # Hiển thị thông tin hoặc kết quả cho người dùng.
