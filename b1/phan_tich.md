# PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG: TGDĐ SALES BOARD CLI

## 1. Phân tích Input / Output & Xử lý Bẫy dữ liệu (Edge Cases)

Cấu trúc dữ liệu trung tâm: Danh sách `staff_list`, mỗi phần tử là một list con `[ma_nv (str), ho_ten (str), doanh_so (int)]`.

### Chức năng 1: Xem bảng doanh số
* **Input:** Lựa chọn menu phụ (`"1"` hoặc `"2"`).
* **Output (Trường hợp thường):**
  * Chọn `1`: In danh sách nhân viên theo đúng thứ tự lưu trong `staff_list`. Định dạng: `<STT>. <Mã> | <Họ tên> | <Doanh số> triệu`.
  * Chọn `2`: In danh sách nhân viên sắp xếp giảm dần theo doanh số. Nếu bằng nhau, người đứng trước trong bảng gốc được xếp trước.
* **Xử lý Bẫy:**
  * **Bẫy 3 (Bảng rỗng):** Nếu `staff_list` rỗng (bất kể chọn `1` hay `2`), in `Chưa có nhân viên nào.`.
  * **Bẫy 4 (Menu sai):** Nhập khác `"1"`, `"2"` -> In `Lựa chọn không hợp lệ.`.
  * **Bẫy 1 (Doanh số bằng nhau):** Nhờ tính chất *Timsort* ổn định (stable sort) của Python, khi sắp xếp giảm dần theo `-x[2]`, các nhân viên bằng điểm giữ nguyên thứ tự tương đối ban đầu.

### Chức năng 2: Cập nhật nhân viên
* **Input:**
  * Menu phụ (`"1"` hoặc `"2"`).
  * Nếu chọn `1` (Cộng doanh số): `ma_nv` (chuỗi), `so_tien` (chuỗi chuyển sang số nguyên).
  * Nếu chọn `2` (Xóa nhân viên): `ma_nv` (chuỗi).
* **Output (Trường hợp thường):**
  * Chọn `1`: Cộng `so_tien` vào doanh số hiện tại của nhân viên có mã tương ứng, in thông báo cập nhật thành công.
  * Chọn `2`: Xóa list con của nhân viên có mã tương ứng khỏi `staff_list`, in thông báo đã xóa.
* **Xử lý Bẫy:**
  * **Bẫy 2 (Mã không tồn tại):** Tìm kiếm tuyến tính không thấy `ma_nv` -> In `Không có nhân viên <MÃ>.` (ví dụ: `Không có nhân viên NV99.`), giữ nguyên bảng.
  * **Bẫy 2 (Số sai):** Doanh số nhập vào không phải số nguyên hoặc `<= 0` -> In thông báo lỗi số nguyên dương, giữ nguyên bảng.
  * **Bẫy 4 (Menu sai):** Nhập menu phụ khác `"1"`, `"2"` -> In `Lựa chọn không hợp lệ.`.

### Chức năng 3: Cao nhất và thấp nhất
* **Input:** Không cần nhập thêm tham số (lấy trực tiếp `staff_list`).
* **Output (Trường hợp thường):**
  * In 2 dòng:
    `Cao nhất: <Mã> | <Họ tên> | <Doanh số> triệu`
    `Thấp nhất: <Mã> | <Họ tên> | <Doanh số> triệu`
* **Xử lý Bẫy:**
  * **Bẫy 1 (Doanh số bằng nhau):** Chỉ cập nhật `best` khi `nv[2] > best[2]` (dấu `>`) và chỉ cập nhật `worst` khi `nv[2] < worst[2]` (dấu `<`). Do không dùng `>=` hay `<=`, người đầu tiên đạt mức cao nhất/thấp nhất sẽ luôn được giữ lại.
  * **Bẫy 3 (Bảng rỗng):** In `Chưa có nhân viên nào.`.

### Chức năng 4: Thống kê
* **Input:**
  * Menu phụ (`"1"` hoặc `"2"`).
  * Nếu chọn `1`: `nguong_kpi` (số nguyên dương).
* **Output (Trường hợp thường):**
  * Chọn `1`: In `Đạt KPI <ngưỡng> triệu: <số người đạt>/<tổng số người> nhân viên.`.
  * Chọn `2`: Tính trung bình cộng doanh số, định dạng 1 chữ số thập phân và thay dấu `.` bằng dấu `,` (ví dụ: `104,0 triệu`).
* **Xử lý Bẫy:**
  * **Bẫy 3 (Bảng rỗng):** Kiểm tra `len(staff_list) == 0` ngay đầu chức năng -> In `Chưa có nhân viên nào.`, tránh lỗi `ZeroDivisionError`.
  * **Bẫy 2 (Ngưỡng KPI sai):** Nhập không phải số nguyên dương (`<= 0` hoặc chữ) -> In thông báo lỗi số nguyên dương.
  * **Bẫy 4 (Menu sai):** Nhập menu phụ khác `"1"`, `"2"` -> In `Lựa chọn không hợp lệ.`.

### Chức năng 5: Thoát
* **Input:** Chọn `"5"` ở menu chính.
* **Output:** In `Đã chốt bảng doanh số. Tạm biệt!` và kết thúc vòng lặp chương trình.

---

## 2. Luồng chương trình chính (Mã giả)

```text
KHỞI TẠO staff_list = make_staff()

LẶP VÔ HẠN:
    HIỂN THỊ menu chính (1..5)
    NHẬP choice
    
    NẾU choice == "1":
        NẾU staff_list rỗng -> IN "Chưa có nhân viên nào."
        NGƯỢC LẠI:
            NHẬP sub_choice (1: Theo bảng, 2: Xếp hạng)
            XỬ LÝ hiển thị hoặc báo lỗi menu phụ
            
    NẾU choice == "2":
        NHẬP sub_choice (1: Cộng doanh số, 2: Xóa nhân viên)
        KIỂM TRA tính hợp lệ của mã NV và số tiền -> CẬP NHẬT hoặc báo lỗi
        
    NẾU choice == "3":
        NẾU staff_list rỗng -> IN "Chưa có nhân viên nào."
        NGƯỢC LẠI:
            GỌI best, worst = best_and_worst(staff_list)
            IN thông tin Cao nhất và Thấp nhất
            
    NẾU choice == "4":
        NẾU staff_list rỗng -> IN "Chưa có nhân viên nào."
        NGƯỢC LẠI:
            NHẬP sub_choice (1: Đạt KPI, 2: Trung bình)
            TÍNH TOÁN và IN kết quả hoặc báo lỗi
            
    NẾU choice == "5":
        IN "Đã chốt bảng doanh số. Tạm biệt!"
        THOÁT VÒNG LẶP
        
    NGƯỢC LẠI:
        IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."