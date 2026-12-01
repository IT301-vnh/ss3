"""
Chương trình giao diện dòng lệnh (CLI) - TGDĐ Sales Board CLI.
"""

from doanh_so import (
    add_sales,
    average_sales,
    best_and_worst,
    count_kpi,
    get_ranked_staff,
    make_staff,
    parse_positive_int,
    remove_staff,
)


def print_main_menu():
    """In menu chính của chương trình."""
    print("===== TGDĐ QUẬN 7 - DOANH SỐ THÁNG =====")
    print("1. Xem bảng doanh số")
    print("2. Cập nhật nhân viên")
    print("3. Cao nhất và thấp nhất")
    print("4. Thống kê")
    print("5. Thoát")


def format_staff_line(nv):
    """Định dạng chuỗi hiển thị một nhân viên."""
    return f"{nv[0]} | {nv[1]} | {nv[2]} triệu"


def handle_view_board(staff_list):
    """Xử lý Chức năng 1: Xem bảng doanh số."""
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Theo thứ tự trong bảng  2. Xếp hạng doanh số")
    sub_choice = input("Chọn cách xem: ").strip()

    if sub_choice == "1":
        display_list = staff_list
    elif sub_choice == "2":
        display_list = get_ranked_staff(staff_list)
    else:
        print("Lựa chọn không hợp lệ.")
        return

    for idx, nv in enumerate(display_list, start=1):
        print(f"{idx}. {format_staff_line(nv)}")


def handle_update_staff(staff_list):
    """Xử lý Chức năng 2: Cập nhật nhân viên."""
    print("1. Cộng doanh số đơn mới  2. Xóa nhân viên nghỉ việc")
    sub_choice = input("Chọn thao tác: ").strip()

    if sub_choice == "1":
        ma_nv = input("Nhập mã nhân viên: ")
        so_tien = input("Nhập doanh số cộng thêm (triệu): ")
        _, message = add_sales(staff_list, ma_nv, so_tien)
        print(message)
    elif sub_choice == "2":
        ma_nv = input("Nhập mã nhân viên cần xóa: ")
        _, message = remove_staff(staff_list, ma_nv)
        print(message)
    else:
        print("Lựa chọn không hợp lệ.")


def handle_best_and_worst(staff_list):
    """Xử lý Chức năng 3: Cao nhất và thấp nhất."""
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    best_nv, worst_nv = best_and_worst(staff_list)
    print(f"Cao nhất: {format_staff_line(best_nv)}")
    print(f"Thấp nhất: {format_staff_line(worst_nv)}")


def handle_statistics(staff_list):
    """Xử lý Chức năng 4: Thống kê."""
    if not staff_list:
        print("Chưa có nhân viên nào.")
        return

    print("1. Số nhân viên đạt KPI  2. Doanh số trung bình")
    sub_choice = input("Chọn thống kê: ").strip()

    if sub_choice == "1":
        raw_kpi = input("Ngưỡng KPI (triệu): ")
        nguong = parse_positive_int(raw_kpi)
        if nguong is None:
            print("Ngưỡng KPI phải là số nguyên dương.")
            return
        so_dat = count_kpi(staff_list, nguong)
        print(f"Đạt KPI {nguong} triệu: {so_dat}/{len(staff_list)} nhân viên.")
    elif sub_choice == "2":
        avg = average_sales(staff_list)
        avg_str = f"{avg:.1f}".replace(".", ",")
        print(f"Doanh số trung bình: {avg_str} triệu.")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp điều khiển chính của ứng dụng."""
    staff_list = make_staff()

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view_board(staff_list)
        elif choice == "2":
            handle_update_staff(staff_list)
        elif choice == "3":
            handle_best_and_worst(staff_list)
        elif choice == "4":
            handle_statistics(staff_list)
        elif choice == "5":
            print("Đã chốt bảng doanh số. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()