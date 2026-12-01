import timeit

LOGS_MAU = [
    ["VT1024", 470],  # 07:50
    ["VT2048", 482],  # 08:02
    ["VT1024", 485],  # 08:05
    ["VT3001", 510],  # 08:30
    ["VT1024", 720],  # 12:00
    ["VT3001", 725],  # 12:05
    ["VT2048", 795],  # 13:15
    ["VT4096", 810],  # 13:30
]


def make_logs():
    """Trả về bản sao độc lập của 8 lượt quẹt mẫu từ 07:50 đến 13:30."""
    return [item[:] for item in LOGS_MAU]


def make_big_logs(n):
    """Tạo nhật ký giả lập gồm n lượt quẹt xếp tăng dần theo thời gian."""
    cards = ["VT1024", "VT2048", "VT3001", "VT4096", "VT5000"]
    total_cards = len(cards)
    logs = []
    for i in range(n):
        card = cards[i % total_cards]
        # Phân bổ phút trong khoảng từ 06:00 (360) đến 22:59 (1379)
        minute = 360 + (i * 1019) // max(1, n)
        logs.append([card, minute])
    return logs


def format_time(minutes):
    """Chuyển đổi số phút tính từ 00:00 sang chuỗi định dạng HH:MM."""
    hours = minutes // 60
    mins = minutes % 60
    return f"{hours:02d}:{mins:02d}"


def parse_positive_int(raw_text):
    """
    Chuyển chuỗi nhập vào thành số nguyên dương (> 0).
    Trả về int nếu hợp lệ, ngược lại trả về None.
    """
    text = str(raw_text).strip()
    if not text:
        return None
    try:
        value = int(text)
        return value if value > 0 else None
    except ValueError:
        return None


def is_valid_card(card_id):
    """Kiểm tra mã thẻ có đúng định dạng VT + 4 chữ số hay không."""
    code = str(card_id).strip().upper()
    if len(code) != 6:
        return False
    return code.startswith("VT") and code[2:].isdigit()


def parse_time_to_minutes(time_str):
    """
    Kiểm tra chuỗi giờ dạng HH:MM (từ 00:00 đến 23:59) và đổi ra phút.
    Trả về int nếu hợp lệ, ngược lại trả về None.
    """
    text = str(time_str).strip()
    if len(text) != 5 or text[2] != ":":
        return None

    hh_str, mm_str = text[:2], text[3:]
    if not (hh_str.isdigit() and mm_str.isdigit()):
        return None

    hours = int(hh_str)
    mins = int(mm_str)
    if 0 <= hours <= 23 and 0 <= mins <= 59:
        return hours * 60 + mins
    return None


def get_recent_logs(logs, k):
    """
    Lấy tối đa k lượt quẹt gần nhất (mới nhất đứng trước).
    Trả về danh sách các lượt quẹt; trả về None nếu k không phải số nguyên dương.
    """
    limit = parse_positive_int(k)
    if limit is None:
        return None

    if not logs:
        return []

    total = len(logs)
    count = min(limit, total)
    # Duyệt ngược từ cuối danh sách đúng count phần tử -> O(min(n, k))
    return [logs[total - 1 - i] for i in range(count)]


def add_log(logs, card_id, time_str):
    """
    Thêm lượt quẹt mới vào cuối nhật ký sau khi kiểm tra toàn bộ ràng buộc.
    Trả về tuple (thành_công: bool, thông_báo: str).
    """
    if not is_valid_card(card_id):
        return False, "Lỗi: Mã thẻ phải gồm VT và 4 chữ số."

    minutes = parse_time_to_minutes(time_str)
    if minutes is None:
        return False, "Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59."

    if logs and minutes < logs[-1][1]:
        last_time = format_time(logs[-1][1])
        return False, f"Lỗi: Giờ quẹt không được sớm hơn lượt trước ({last_time})."

    clean_card = str(card_id).strip().upper()
    logs.append([clean_card, minutes])
    return True, f"Đã ghi nhận: {format_time(minutes)} | {clean_card}"


def count_card_swipes(logs, card_id):
    """
    Đếm số lượt quẹt của một thẻ trong nhật ký.
    Trả về int hoặc None nếu mã thẻ không hợp lệ.
    """
    if not is_valid_card(card_id):
        return None

    target = str(card_id).strip().upper()
    count = 0
    for entry in logs:
        if entry[0] == target:
            count += 1
    return count


def busiest_hour(logs):
    """
    Tìm khung giờ đông nhất (ví dụ (8, 3) cho 08:00-08:59 với 3 lượt).
    Bằng nhau lấy giờ sớm hơn. Bộ nhớ phụ O(1) cố định 24 khung giờ.
    Trả về (None, 0) nếu nhật ký rỗng.
    """
    if not logs:
        return None, 0

    hour_counts = [0] * 24
    for entry in logs:
        hour = entry[1] // 60
        hour_counts[hour] += 1

    best_hour = 0
    max_count = hour_counts[0]
    for h in range(1, 24):
        # Dùng dấu '>' nghiêm ngặt để giữ khung giờ sớm hơn khi bằng nhau
        if hour_counts[h] > max_count:
            max_count = hour_counts[h]
            best_hour = h

    return best_hour, max_count


def benchmark():
    """
    Đo thời gian một lần gọi của count_card_swipes và busiest_hour
    với n = 20.000, 40.000, 80.000 bằng timeit.
    Trả về danh sách tuple: (n, t_count_ms, ratio_count, t_hour_ms, ratio_hour).
    """
    sizes = [20000, 40000, 80000]
    results = []
    prev_t_count = None
    prev_t_hour = None

    for n in sizes:
        big_logs = make_big_logs(n)

        t_count_sec = timeit.timeit(
            lambda: count_card_swipes(big_logs, "VT1024"), number=1
        )
        t_hour_sec = timeit.timeit(
            lambda: busiest_hour(big_logs), number=1
        )

        t_count_ms = t_count_sec * 1000.0
        t_hour_ms = t_hour_sec * 1000.0

        ratio_count = (t_count_ms / prev_t_count) if prev_t_count else None
        ratio_hour = (t_hour_ms / prev_t_hour) if prev_t_hour else None

        results.append((n, t_count_ms, ratio_count, t_hour_ms, ratio_hour))

        prev_t_count = t_count_ms
        prev_t_hour = t_hour_ms

    return results