# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Khởi tạo phòng** (`make_hall(rows, cols)`) | `rows: int` (1–26), `cols: int` (1–30) | Trả về list 2 chiều gồm `rows` list độc lập, mỗi list có `cols` ô `"."` | `rows`/`cols` không phải `int` (hoặc là `bool`, `float`, `str`) hoặc ngoài phạm vi (`0`, `27`, `31`): `ValueError("Kích thước phòng không hợp lệ")` |
| **1. Xem sơ đồ ghế** | Chọn menu `"1"` (`str`) | In sơ đồ phòng từ `render(hall)` (các hàng `A..E`, dòng `MÀN HÌNH`) và dòng `Còn trống <a>/<n> ghế` | Không có dữ liệu nhập thêm; luôn phản ánh đúng trạng thái từng hàng độc lập (**Bẫy 1**) |
| **2. Đặt ghế** | Chọn menu `"2"`, nhập tên ghế (`str`, ví dụ `"a5"`, `" C5 "`, không phân biệt hoa/thường, bỏ khoảng trắng đầu cuối) | Cập nhật ô thành `"X"` và in `Đã đặt ghế <GHẾ>.` (ví dụ `Đã đặt ghế A5.`) | **Bẫy 2 — Sai định dạng** (`"5B"`, `"C"`, `"CC5"`, `"C-1"`, `""`): `Lỗi: Ghế không hợp lệ`<br>**Bẫy 2 — Ngoài phòng** (`"F1"`, `"A11"`, `"A0"`): `Lỗi: Ghế ngoài phòng chiếu`<br>**Bẫy 3 — Đặt trùng**: `Lỗi: Ghế <GHẾ> đã có người đặt` |
| **3. Hủy ghế** | Chọn menu `"3"`, nhập tên ghế (`str`, ví dụ `"c6"`, `"C6"`) | Cập nhật ô thành `"."` và in `Đã hủy ghế <GHẾ>.` (ví dụ `Đã hủy ghế C6.`) | **Bẫy 2 — Sai định dạng**: `Lỗi: Ghế không hợp lệ`<br>**Bẫy 2 — Ngoài phòng**: `Lỗi: Ghế ngoài phòng chiếu`<br>**Bẫy 3 — Hủy ghế trống**: `Lỗi: Ghế <GHẾ> chưa được đặt` |
| **4. Tìm ghế ngồi cùng nhau** | Chọn menu `"4"`, nhập số người `k` (`str` chuyển sang `int`, từ `1` đến `10`) | Tìm khối `k` ghế `"."` liền nhau đầu tiên (từ hàng `A` trở xuống, trái sang phải). Nếu có: `Gợi ý: <ghế đầu> đến <ghế cuối>` (ví dụ `Gợi ý: A5 đến A7`, `Gợi ý: B1 đến B10`, `Gợi ý: A7 đến A10`) | **Bẫy 4 — Không đủ ghế liền nhau** (kể cả khi khối nằm sát biên hoặc hết chỗ): `Không còn đủ ghế liền nhau.`<br>**Bẫy 5 — Nhập sai `k`** (`0`, `11`, `-1`, `"abc"`, `"3.5"`, `""`): `Lỗi: Số người phải là số nguyên từ 1 đến 10` |
| **5. Thoát** | Chọn menu `"5"` (`str`) | In `Chúc quý khách xem phim vui vẻ!` và kết thúc vòng lặp | Không có |
| **Chọn menu ngoài 1–5** | Chuỗi bất kỳ khác `"1"`..`"5"` (ví dụ `"x"`, `"0"`, `"6"`, `""`) | Quay lại hiển thị menu chính, chương trình không dừng | **Bẫy 5**: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

---

## 2. Luồng chương trình

### Luồng chính trong `main.py`

```text
BẮT ĐẦU
  1. Khởi tạo hall = make_sample_hall()  # 5 hàng x 10 ghế, đặt sẵn A3, A4, C5, C6, C7, E1
  2. LẶP VÔ HẠN:
     a. Gọi show_menu() in tiêu đề và 5 lựa chọn
     b. Đọc choice = input("Chọn chức năng (1-5): ").strip()
     c. NẾU choice == "1":
          In render(hall)
          free_seats, total_seats = free_count(hall)
          In "Còn trống {free_seats}/{total_seats} ghế"
     d. NGƯỢC LẠI NẾU choice == "2":
          Đọc seat_input = input("Ghế (ví dụ C5): ")
          THỬ:
            seat_name = book(hall, seat_input)
            In "Đã đặt ghế {seat_name}."
          BẮT ValueError as error:
            In "Lỗi: {error}"
     e. NGƯỢC LẠI NẾU choice == "3":
          Đọc seat_input = input("Ghế (ví dụ C5): ")
          THỬ:
            seat_name = cancel(hall, seat_input)
            In "Đã hủy ghế {seat_name}."
          BẮT ValueError as error:
            In "Lỗi: {error}"
     f. NGƯỢC LẠI NẾU choice == "4":
          Đọc raw_group_size = input("Số người: ").strip()
          Kiểm tra raw_group_size là số nguyên trong đoạn [1, 10]
          NẾU sai:
            In "Lỗi: Số người phải là số nguyên từ 1 đến 10"
          NGƯỢC LẠI:
            block = find_block(hall, group_size)
            NẾU block là None:
              In "Không còn đủ ghế liền nhau."
            NGƯỢC LẠI:
              In "Gợi ý: {block[0]} đến {block[1]}"
     g. NGƯỢC LẠI NẾU choice == "5":
          In "Chúc quý khách xem phim vui vẻ!"
          THOÁT VÒNG LẶP
     h. NGƯỢC LẠI:
          In "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
KẾT THÚC
```

### Luồng xử lý các hàm nghiệp vụ chính trong `ghe_cgv.py`

1. **`parse_seat(hall, text)`**:
   - Chuẩn hóa `clean_text = text.strip().upper()`.
   - Kiểm tra `len(clean_text) >= 2`, ký tự đầu là chữ cái ASCII `'A'..'Z'`, phần còn lại chỉ gồm chữ số ASCII `'0'..'9'`. Nếu sai -> `ValueError("Ghế không hợp lệ")`.
   - Tính `row_index`, `col_index`. Nếu ngoài phạm vi `[0, R-1]` hoặc `[0, C-1]` -> `ValueError("Ghế ngoài phòng chiếu")`.
   - Trả về `(row_index, col_index)`.
2. **`book(hall, text)` / `cancel(hall, text)`**:
   - Gọi `parse_seat(hall, text)` để lấy chỉ số hợp lệ và tạo tên chuẩn `<Chữ hàng><Số ghế>`.
   - Kiểm tra trạng thái hiện tại (`"X"` với `book`, `"."` với `cancel`); nếu sai trạng thái -> ném `ValueError` tương ứng.
   - Cập nhật ô `hall[row_index][col_index]` và trả về tên ghế chuẩn.
3. **`find_block(hall, k)`** (duyệt một lượt mỗi hàng):
   - Duyệt từng hàng `row_index` từ `0` đến `R - 1`:
     - Đặt biến đếm `consecutive_free = 0`.
     - Duyệt từng ghế `col_index` từ `0` đến `C - 1`:
       - Nếu ghế là `"."`: tăng `consecutive_free += 1`. Khi `consecutive_free == k`, lập tức trả về ghế đầu `(col_index - k + 1)` và ghế cuối `(col_index)` quy đổi sang tên ghế (1-based).
       - Nếu ghế là `"X"`: đặt lại `consecutive_free = 0`.
   - Duyệt hết mọi hàng không thấy -> trả về `None`.

---

## 3. Sơ đồ tham chiếu; kiểm chứng bằng is

### Cách sai: `hall_bad = [["."] * 3] * 2`

Toán tử `* 2` trên list ngoài **không sao chép** list con mà chỉ nhân bản **tham chiếu** tới cùng một đối tượng list hàng trong bộ nhớ:

```text
hall_bad (list ngoài)
  ├── [0] ───────┐
  │              ▼
  └── [1] ──► [".", ".", "."]   (CÙNG MỘT đối tượng list hàng trong bộ nhớ)
```

Hệ quả: khi gán `hall_bad[0][1] = "X"`, cả `hall_bad[0]` lẫn `hall_bad[1]` đều trở thành `[".", "X", "."]`.

### Cách đúng (dùng trong `make_hall`): `hall_good = [["." for _ in range(3)] for _ in range(2)]`

List comprehension tạo một đối tượng list mới độc lập ở mỗi vòng lặp hàng:

```text
hall_good (list ngoài)
  ├── [0] ──► [".", ".", "."]   (đối tượng list hàng A riêng biệt)
  └── [1] ──► [".", ".", "."]   (đối tượng list hàng B riêng biệt)
```

Hệ quả: khi gán `hall_good[0][1] = "X"`, chỉ hàng A đổi thành `[".", "X", "."]`, hàng B vẫn giữ nguyên `[".", ".", "."]`.

### Kiểm chứng bằng toán tử `is` trong Python

```python
hall_bad = [["."] * 3] * 2
print(hall_bad[0] is hall_bad[1])    # True  (hai hàng trỏ tới cùng một list)
hall_bad[0][1] = "X"
print(hall_bad)                      # [['.', 'X', '.'], ['.', 'X', '.']]

hall_good = [["." for _ in range(3)] for _ in range(2)]
print(hall_good[0] is hall_good[1])  # False (mỗi hàng là một list riêng biệt)
hall_good[0][1] = "X"
print(hall_good)                     # [['.', 'X', '.'], ['.', '.', '.']]
```

---

## 4. Công thức chỉ số và Big-O

### Công thức đổi tên ghế sang chỉ số 0-based

Với tên ghế chuẩn hóa `text = raw.strip().upper()` gồm chữ cái hàng `row_char = text[0]` và số ghế `col_num = int(text[1:])`:

- **Chỉ số hàng**: `row_index = ord(row_char) - ord("A")` (với `ord("A") = 65`)
- **Chỉ số cột (ghế)**: `col_index = int(col_part) - 1`
- **Đổi ngược sang tên ghế**: `f"{chr(65 + row_index)}{col_index + 1}"`

**Ví dụ với `"C5"`**:
- `row_char = "C"` -> `row_index = ord("C") - ord("A") = 67 - 65 = 2` (hàng thứ 3, chỉ số 2).
- `col_part = "5"` -> `col_index = int("5") - 1 = 4` (ghế thứ 5, chỉ số 4).
- Kết quả: `parse_seat(hall, "C5") == (2, 4)` -> truy cập trực tiếp `hall[2][4]`.

### Đánh giá độ phức tạp thời gian (Big-O)

Ký hiệu `R` là số hàng (`len(hall)`), `C` là số ghế mỗi hàng (`len(hall[0])`).

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Tạo phòng (`make_hall`) | `O(R * C)` | Phải cấp phát `R` list hàng và điền `C` ô `"."` cho mỗi hàng, tổng cộng `R * C` phần tử. |
| Đổi tên ghế (`parse_seat`) | `O(1)` | Chỉ xử lý chuỗi tên ghế có độ dài cố định (2–3 ký tự) và so sánh với `R`, `C`. |
| Đặt ghế (`book`) / Hủy ghế (`cancel`) | `O(1)` | Đổi tên ghế mất `O(1)`, sau đó truy cập và gán trực tiếp phần tử `hall[row_index][col_index]` theo chỉ số mảng mất `O(1)`. |
| Đếm ghế trống (`free_count`) | `O(R * C)` | Phải duyệt qua tất cả `R` hàng, mỗi hàng `C` ghế để đếm số ô có giá trị `"."`. |
| Tìm khối `k` ghế liền nhau (`find_block`) | `O(R * C)` | Mỗi hàng chỉ duyệt **đúng một lượt** từ trái sang phải, dùng biến đếm `consecutive_free` tăng khi gặp `"."` và đặt về `0` khi gặp `"X"`. Trong trường hợp xấu nhất (không tìm thấy hoặc khối ở cuối phòng), kiểm tra tối đa `R * C` ô; tránh được cách kiểm tra lồng nhau tốn `O(R * C * k)`. |
