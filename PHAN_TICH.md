# Phân tích và thiết kế: đọc số tiền MoMo bằng đệ quy

## 1. Input / Output

| Hàm | Input | Output |
|---|---|---|
| `digits_value(digits)` | Chuỗi (`str`) | Số nguyên nếu toàn bộ ký tự là chữ số; `None` nếu rỗng hoặc có ký tự lạ. Ví dụ `"2024"` → `2024`, `"007"` → `7`. |
| `parse_amount(text)` | Chuỗi người dùng nhập (`str`) | Số nguyên nếu đúng định dạng; ngược lại `None`. |
| `total_amounts(texts)` | Danh sách chuỗi (`list[str]`) | Bộ `(tổng tiền hợp lệ, số dòng không hợp lệ)`. |

### Các trường hợp biên

| Bẫy | Input | Kết quả mong đợi |
|---|---|---|
| Khoảng trắng và chữ `đ` | `" 20.000 đ "` | `20000` |
| Chỉ có chữ `đ` | `"đ"` | `None` |
| Nhóm chữ số sai | `"1.23.456"` | `None` |
| Nhóm đầu dài hơn 3 chữ số | `"1234.567"` | `None` |
| Dấu chấm đầu/cuối hoặc lặp | `".500"`, `"1.000."`, `"1..000"` | `None` |
| Ký tự lạ | `"12a"`, `"-5.000"`, `"5,000"` | `None` |
| Chuỗi rỗng và số 0 | `""` → `None`; `"0"` → `0` | Như mô tả |
| Danh sách có dòng sai | `["120.000đ", "85.500", "abc", "1.000.000đ"]` | `(1205500, 1)` |
| Danh sách rỗng | `[]` | `(0, 0)` |

## 2. Thiết kế đệ quy

### 2.1. Hàm `digits_value`

- **Trường hợp cơ sở:** chuỗi rỗng trả về `None`; chuỗi chỉ có một chữ số trả về vị trí chữ số đó trong `DIGITS`
- **Phần ghép:** gọi đệ quy với chuỗi bỏ chữ số cuối. Nếu kết quả tiền tố là `None` thì trả `None`; nếu hợp lệ, kết quả bằng `prefix_value * 10 + last_digit_value`
- **Tiến về cơ sở:** mỗi lần gọi bỏ đi đúng một ký tự cuối, nên chuỗi ngắn dần đến một ký tự hoặc chuỗi rỗng

Chạy tay `digits_value("305")`:

| Lời gọi | Xử lý | Kết quả khi quay lên |
|---|---|---|
| `digits_value("305")` | Gọi `"30"`, chữ số cuối là 5 | `30 * 10 + 5 = 305` |
| `digits_value("30")` | Gọi `"3"`, chữ số cuối là 0 | `3 * 10 + 0 = 30` |
| `digits_value("3")` | Trường hợp cơ sở, vị trí của `"3"` trong `DIGITS` là 3 | `3` |

Thứ tự trả về khi quay lên: `3` → `30` → `305`

**Truyền `None` khi gặp ký tự lạ:** với `digits_value("12a3")`, lời gọi `"12a3"` cần kết quả của `"12a"`. Ở tầng `"12a"`, ký tự cuối `"a"` không có trong `DIGITS`, nên tầng này trả `None`. Tầng `"12a3"` nhận `prefix_value is None` và cũng trả `None`, không thực hiện phép nhân/cộng. Như vậy lỗi được truyền ngược lên toàn bộ các tầng gọi

### 2.2. Hàm `total_amounts`

- **Trường hợp cơ sở:** khi chỉ số bằng độ dài danh sách, không còn dòng nào nên trả `(0, 0)`
- **Phần ghép:** phân tích dòng hiện tại bằng `parse_amount`, sau đó đệ quy xử lý dòng kế tiếp. Nếu dòng hợp lệ thì cộng tiền vào tổng; nếu sai thì tăng số dòng lỗi lên 1
- **Tiến về cơ sở:** mỗi lần gọi tăng chỉ số thêm 1, số dòng còn lại giảm dần cho đến 0

Hàm xử lý danh sách bằng đệ quy, không dùng vòng lặp, `sum()` hoặc `int()`

## 3. Thứ tự kiểm tra trong `parse_amount`

1. **Bỏ khoảng trắng hai đầu** bằng `strip()` để nhận được chuỗi chuẩn, ví dụ `" 20.000 đ "`
2. **Bỏ hậu tố `đ`** nếu có, sau đó bỏ khoảng trắng trước hậu tố. Bước này thực hiện sau khi chuẩn hóa khoảng trắng để nhận diện đúng ký tự cuối
3. **Kiểm tra cấu trúc nhóm dấu chấm:** nếu có dấu chấm thì nhóm đầu dài 1–3 chữ số, các nhóm sau đúng 3 chữ số. Bước này phát hiện `"1.23.456"`, `".500"`, `"1.000."`
4. **Kiểm tra ký tự:** từng ký tự phải nằm trong `DIGITS`, nhờ đó từ chối chữ cái, dấu âm và dấu phẩy
5. **Ghép các nhóm rồi gọi `digits_value`:** chỉ bỏ dấu chấm sau khi đã xác nhận cấu trúc hợp lệ, sau đó chuyển chuỗi chữ số thành số nguyên bằng đệ quy

Phải loại bỏ hậu tố và dấu phân cách trước khi gọi `digits_value`, vì hàm này chỉ chấp nhận chuỗi gồm chữ số. Đồng thời phải kiểm tra cấu trúc nhóm trước khi ghép để không vô tình chấp nhận cách viết sai như `"1.23.456"`

## 4. So sánh cách chia bài toán

- **Bỏ chữ số cuối:** tách `prefix` và `last_digit`, sau đó tính `prefix_value * 10 + last_digit_value`. Đây là cách được chọn vì công thức đơn giản, không cần thông tin bổ sung
- **Bỏ chữ số đầu:** tách `first_digit` và `suffix`. Muốn ghép thành số đầy đủ phải biết số chữ số của `suffix` để tính `first_digit_value * 10^length(suffix) + suffix_value`. Vì vậy cách này cần thêm độ dài phần đuôi (hoặc lũy thừa 10 tương ứng)

## 5. Bộ dữ liệu thử

| Input | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---:|---:|
| `digits_value("305")` | `305` | `305` |
| `digits_value("007")` | `7` | `7` |
| `digits_value("12a3")` | `None` | `None` |
| `parse_amount("1.234.567đ")` | `1234567` | `1234567` |
| `parse_amount(" 20.000 đ ")` | `20000` | `20000` |
| `parse_amount("1.23.456")` | `None` | `None` |
| `parse_amount("1234.567")` | `None` | `None` |
| `parse_amount("-5.000")` | `None` | `None` |
| `parse_amount("0")` | `0` | `0` |
| `total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"])` | `(1205500, 1)` | `(1205500, 1)` |
| `total_amounts([])` | `(0, 0)` | `(0, 0)` |

## 6. Độ phức tạp

Gọi `d` là số chữ số của một chuỗi và `n` là số dòng

- **`digits_value`:** có `d` tầng đệ quy. Do `digits[:-1]` tạo chuỗi con ở mỗi tầng, tổng số ký tự được sao chép là `d + (d-1) + ... + 1`; vì vậy thời gian thực tế là **O(d²)** và độ sâu ngăn xếp là **O(d)**
- **`parse_amount`:** kiểm tra và ghép nhóm mất **O(d)**; gọi `digits_value` mất **O(d²)**. Tổng thời gian là **O(d²)**
- **`total_amounts`:** dùng chỉ số để xử lý mỗi dòng đúng một lần, không cắt danh sách. Mỗi dòng có tối đa `d` chữ số và cần **O(d²)** để phân tích; tổng thời gian là **O(n × d²)**, độ sâu ngăn xếp là **O(n)**
