from quet_the import (
    add_log,
    benchmark,
    busiest_hour,
    count_card_swipes,
    format_time,
    get_recent_logs,
    make_logs,
)


def print_main_menu():
    """In menu chính của chương trình."""
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def handle_view_recent(logs):
    """Xử lý Chức năng 1: Xem các lượt quẹt gần nhất."""
    raw_k = input("Số lượt cần xem: ")
    recent = get_recent_logs(logs, raw_k)

    if recent is None:
        print("Lỗi: Số lượt phải là số nguyên dương.")
        return

    if not recent:
        print("Chưa có lượt quẹt nào.")
        return

    for idx, entry in enumerate(recent, start=1):
        print(f"{idx}. {format_time(entry[1])} | {entry[0]}")


def handle_add_log(logs):
    """Xử lý Chức năng 2: Ghi lượt quẹt mới."""
    card_id = input("Mã thẻ: ")
    time_str = input("Giờ quẹt (HH:MM): ")
    _, message = add_log(logs, card_id, time_str)
    print(message)


def handle_lookup(logs):
    """Xử lý Chức năng 3: Tra cứu."""
    print("1. Số lượt của một thẻ  2. Giờ đông nhất")
    sub_choice = input("Chọn tra cứu: ").strip()

    if sub_choice == "1":
        card_id = input("Mã thẻ: ")
        count = count_card_swipes(logs, card_id)
        if count is None:
            print("Lỗi: Mã thẻ phải gồm VT và 4 chữ số.")
            return
        clean_card = card_id.strip().upper()
        print(f"Thẻ {clean_card} quẹt {count} lượt.")
    elif sub_choice == "2":
        hour, count = busiest_hour(logs)
        if hour is None:
            print("Chưa có lượt quẹt nào.")
            return
        print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {count} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def handle_benchmark():
    """Xử lý Chức năng 4: Đo hiệu năng."""
    results = benchmark()
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    for n, t_count, r_count, t_hour, r_hour in results:
        if r_count is None:
            print(f"{n} | {t_count:.2f} | {t_hour:.2f}")
        else:
            print(
                f"{n} | {t_count:.2f} (x{r_count:.1f}) | "
                f"{t_hour:.2f} (x{r_hour:.1f})"
            )


def main():
    """Vòng lặp điều khiển chính của ứng dụng."""
    logs = make_logs()

    while True:
        print_main_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_view_recent(logs)
        elif choice == "2":
            handle_add_log(logs)
        elif choice == "3":
            handle_lookup(logs)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()