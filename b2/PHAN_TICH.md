# PHÂN TÍCH VÀ THIẾT KẾ HỆ THỐNG: VIETTEL TOWER ACCESS LOG CLI

## 1. Phân tích Input / Output & Xử lý Bẫy dữ liệu (Edge Cases)

Cấu trúc dữ liệu trung tâm: Danh sách `logs`, mỗi phần tử là một list con `[ma_the (str), phut_tu_0h (int)]` (ví dụ: `["VT1024", 485]` tương ứng `08:05`), luôn được duy trì theo thứ tự thời gian tăng dần (không giảm).

### Chức năng 1: Xem các lượt quẹt gần nhất
* **Input:** Chuỗi `k` nhập từ bàn phím (số lượt cần xem).
* **Output (Trường hợp thường):** In `k` lượt mới nhất theo thứ tự ngược từ cuối danh sách lên, định dạng `<i>. <HH:MM> | <mã thẻ>`.
* **Xử lý Bẫy:**
  * **Bẫy 3 (`k` sai định dạng):** `k` không phải số nguyên dương (`<= 0`, chữ, rỗng) -> In `Lỗi: Số lượt phải là số nguyên dương.` và quay lại menu chính.
  * **Bẫy 3 (`k > len(logs)`):** Lấy `min(k, len(logs))` để in toàn bộ các lượt hiện có mà không gây lỗi `IndexError`.

### Chức năng 2: Ghi lượt quẹt mới
* **Input:** `ma_the` (chuỗi), `gio_str` (chuỗi dạng `HH:MM`).
* **Output (Trường hợp thường):** Chuẩn hóa mã thẻ thành chữ in hoa (`VTxxxx`), quy đổi giờ sang số phút từ `00:00` (`hh * 60 + mm`), nối vào cuối `logs` và in xác nhận.
* **Xử lý Bẫy:**
  * **Bẫy 3 (Mã thẻ sai):** Không đúng 6 ký tự bắt đầu bằng `VT` (không phân biệt hoa/thường khi nhập) theo sau bởi đúng 4 chữ số (`0-9`) -> In `Lỗi: Mã thẻ phải gồm VT và 4 chữ số.`.
  * **Bẫy 1 (Giờ sai):** Không đúng 5 ký tự dạng `HH:MM` (ví dụ `7:05`, `08-30`), hoặc `HH` không thuộc `[00..23]`, `MM` không thuộc `[00..59]` (ví dụ `24:00`, `08:60`) -> In `Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59.`.
  * **Bẫy 2 (Giờ lùi):** So sánh phút mới với `logs[-1][1]` (nếu `logs` không rỗng). Nếu `phut_moi < logs[-1][1]` -> In `Lỗi: Giờ quẹt không được sớm hơn lượt trước (<HH:MM>).`. Nếu `phut_moi == logs[-1][1]` vẫn hợp lệ.

### Chức năng 3: Tra cứu
* **Input:** Lựa chọn menu phụ (`"1"` hoặc `"2"`). Nếu chọn `"1"`, nhập thêm `ma_the`.
* **Output (Trường hợp thường):**
  * Chọn `1`: Chuẩn hóa `ma_the` in hoa, đếm số lần xuất hiện và in `Thẻ <MÃ THẺ> quẹt <số lượt> lượt.`.
  * Chọn `2`: Dùng mảng đếm cố định 24 phần tử (tương ứng khung giờ `00` đến `23`), duyệt qua `logs` lấy `gio = phut // 60`, tăng biến đếm tại `gio`. Tìm chỉ số có giá trị lớn nhất bằng phép so sánh lớn hơn hẳn (`>`) để ưu tiên khung giờ sớm hơn khi bằng nhau. In `Giờ đông nhất: <HH>:00-<HH>:59 với <số lượt> lượt.`.
* **Xử lý Bẫy:**
  * **Bẫy 3 (Mã thẻ sai ở mục 1):** Kiểm tra định dạng `VT + 4 chữ số`, sai in `Lỗi: Mã thẻ phải gồm VT và 4 chữ số.`.
  * **Bẫy 5 (Menu phụ sai):** Nhập khác `"1"`, `"2"` -> In `Lựa chọn không hợp lệ.`.

### Chức năng 4: Đo hiệu năng (Benchmark)
* **Input:** Không cần nhập tham số.
* **Output:** Gọi `make_big_logs(n)` với `n = 20.000, 40.000, 80.000`, dùng `timeit.timeit(..., number=1)` đo thời gian thực thi (tính bằng ms) của hai hàm tra cứu (đếm lượt một thẻ và tìm giờ đông nhất), tính tỉ lệ tăng so với mốc `n` liền trước và in bảng kết quả.

### Chức năng 5: Thoát
* **Input:** Chọn `"5"` ở menu chính.
* **Output:** In `Đã lưu nhật ký. Tạm biệt!` và thoát vòng lặp chương trình.

---

## 2. Luồng chương trình chính (Mã giả)

```text
KHỞI TẠO logs = make_logs()

LẶP VÔ HẠN:
    HIỂN THỊ menu chính (1..5)
    NHẬP choice
    
    NẾU choice == "1":
        NHẬP raw_k
        KIỂM TRA raw_k là số nguyên dương -> NẾU sai IN thông báo lỗi
        NGƯỢC LẠI LẤY tối đa k phần tử cuối cùng theo chiều ngược lại và IN ra màn hình
        
    NẾU choice == "2":
        NHẬP ma_the, gio_str
        KIỂM TRA định dạng ma_the -> NẾU sai IN lỗi mã thẻ
        KIỂM TRA định dạng gio_str -> NẾU sai IN lỗi giờ
        KIỂM TRA giờ không sớm hơn logs[-1] -> NẾU sai IN lỗi giờ lùi
        THÊM [ma_the_chuan, phut] vào cuối logs
        
    NẾU choice == "3":
        NHẬP sub_choice (1: Đếm thẻ, 2: Giờ đông nhất)
        NẾU sub_choice == "1":
            NHẬP ma_the -> KIỂM TRA hợp lệ -> ĐẾM và IN kết quả
        NẾU sub_choice == "2":
            TÌM khung giờ đông nhất (bộ nhớ O(1)) và IN kết quả
        NGƯỢC LẠI:
            IN "Lựa chọn không hợp lệ."
            
    NẾU choice == "4":
        CHẠY benchmark với n = 20000, 40000, 80000 bằng timeit
        IN bảng thời gian (ms) và hệ số tăng trưởng
        
    NẾU choice == "5":
        IN "Đã lưu nhật ký. Tạm biệt!"
        THOÁT VÒNG LẶP
        
    NGƯỢC LẠI:
        IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."