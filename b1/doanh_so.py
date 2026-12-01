
STAFF_MAU = [
    ["NV01", "Nguyễn Hải", 120],
    ["NV02", "Trần Mai", 95],
    ["NV03", "Lê Phong", 150],
    ["NV04", "Phạm Quỳnh", 95],
    ["NV05", "Đỗ Khoa", 60],
]


def make_staff():
    """Trả về bản sao độc lập của danh sách 5 nhân viên mẫu."""
    return [nv[:] for nv in STAFF_MAU]


def parse_positive_int(raw_text):
    """
    Chuyển chuỗi nhập vào thành số nguyên dương (> 0).
    Trả về số nguyên nếu hợp lệ, ngược lại trả về None.
    """
    text = str(raw_text).strip()
    if not text:
        return None
    try:
        value = int(text)
        return value if value > 0 else None
    except ValueError:
        return None


def get_ranked_staff(staff_list):
    """
    Trả về danh sách nhân viên mới được xếp hạng doanh số giảm dần.
    Giữ nguyên danh sách gốc; nếu bằng doanh số thì giữ nguyên thứ tự gốc.
    """
    return sorted(staff_list, key=lambda nv: nv[2], reverse=True)


def find_staff_index(staff_list, ma_nv):
    """Tìm vị trí (index) của nhân viên theo mã. Không thấy trả về -1."""
    ma_chuan = ma_nv.strip().upper()
    for idx, nv in enumerate(staff_list):
        if nv[0].upper() == ma_chuan:
            return idx
    return -1


def add_sales(staff_list, ma_nv, amount):
    """
    Cộng doanh số cho nhân viên có mã ma_nv.
    Trả về tuple (thành_công: bool, thông_báo: str).
    """
    idx = find_staff_index(staff_list, ma_nv)
    if idx == -1:
        return False, f"Không có nhân viên {ma_nv.strip()}."

    so_tien = parse_positive_int(amount)
    if so_tien is None:
        return False, "Doanh số phải là số nguyên dương."

    staff_list[idx][2] += so_tien
    nv = staff_list[idx]
    return True, f"Đã cập nhật: {nv[0]} | {nv[1]} | {nv[2]} triệu"


def remove_staff(staff_list, ma_nv):
    """
    Xóa nhân viên nghỉ việc khỏi danh sách theo mã ma_nv.
    Trả về tuple (thành_công: bool, thông_báo: str).
    """
    idx = find_staff_index(staff_list, ma_nv)
    if idx == -1:
        return False, f"Không có nhân viên {ma_nv.strip()}."

    removed = staff_list.pop(idx)
    return True, f"Đã xóa nhân viên {removed[0]} | {removed[1]}."


def best_and_worst(staff_list):
    """
    Tìm đồng thời nhân viên doanh số cao nhất và thấp nhất trong 1 vòng lặp.
    Không sắp xếp, không dùng max()/min(). Bằng nhau lấy người đứng trước.
    Trả về (best_nv, worst_nv) hoặc (None, None) nếu danh sách rỗng.
    """
    if not staff_list:
        return None, None

    best_nv = staff_list[0]
    worst_nv = staff_list[0]

    for nv in staff_list[1:]:
        if nv[2] > best_nv[2]:
            best_nv = nv
        if nv[2] < worst_nv[2]:
            worst_nv = nv

    return best_nv, worst_nv


def count_kpi(staff_list, kpi_threshold):
    """
    Đếm số nhân viên có doanh số >= kpi_threshold.
    Trả về số nguyên hoặc None nếu ngưỡng KPI không hợp lệ.
    """
    nguong = parse_positive_int(kpi_threshold)
    if nguong is None:
        return None

    count = 0
    for nv in staff_list:
        if nv[2] >= nguong:
            count += 1
    return count


def average_sales(staff_list):
    """
    Tính doanh số trung bình. Trả về float hoặc None nếu danh sách rỗng.
    """
    if not staff_list:
        return None

    tong_doanh_so = sum(nv[2] for nv in staff_list)
    return tong_doanh_so / len(staff_list)