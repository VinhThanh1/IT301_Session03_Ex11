"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""

DIGITS = "0123456789"


def digits_value(digits):
    """Giá trị số nguyên của chuỗi chữ số; chuỗi rỗng hoặc sai trả về None."""
    # Trường hợp cơ sở: chuỗi rỗng không biểu diễn số hợp lệ.
    if digits == "":
        return None

    # Tìm giá trị chữ số cuối trong chuỗi DIGITS.
    last_digit_value = DIGITS.find(digits[-1])
    if last_digit_value == -1:
        return None

    # Trường hợp cơ sở: một chữ số có giá trị chính là vị trí của nó.
    if len(digits) == 1:
        return last_digit_value

    # Phần ghép: bỏ chữ số cuối, đọc tiền tố rồi nhân 10 và cộng chữ số cuối.
    prefix_value = digits_value(digits[:-1])
    if prefix_value is None:
        return None

    return prefix_value * 10 + last_digit_value


def parse_amount(text):
    """Đổi chuỗi tiền có thể có dấu chấm và hậu tố đ thành số nguyên."""
    # Bước 1: bỏ khoảng trắng ở hai đầu.
    cleaned_text = text.strip()

    # Bước 2: bỏ hậu tố đ và khoảng trắng ngay trước hậu tố.
    if cleaned_text.endswith("đ"):
        cleaned_text = cleaned_text[:-1].strip()

    if cleaned_text == "":
        return None

    # Bước 3: kiểm tra cấu trúc nhóm phân cách bằng dấu chấm.
    groups = cleaned_text.split(".")
    if len(groups) > 1:
        if len(groups[0]) < 1 or len(groups[0]) > 3:
            return None
        for group in groups[1:]:
            if len(group) != 3:
                return None

    # Kiểm tra mọi ký tự đều là chữ số.
    for group in groups:
        if group == "":
            return None
        for character in group:
            if DIGITS.find(character) == -1:
                return None

    # Bước 4: ghép nhóm rồi đọc bằng hàm đệ quy.
    return digits_value("".join(groups))


def total_amounts(texts):
    """Trả về (tổng số tiền hợp lệ, số dòng không hợp lệ) bằng đệ quy."""
    def total_from_index(index):
        # Trường hợp cơ sở: đã xử lý hết danh sách.
        if index == len(texts):
            return 0, 0

        # Xử lý dòng hiện tại và đệ quy sang dòng tiếp theo.
        amount = parse_amount(texts[index])
        remaining_total, remaining_invalid = total_from_index(index + 1)

        # Phần ghép: cộng tiền hợp lệ hoặc tăng số dòng lỗi.
        if amount is None:
            return remaining_total, remaining_invalid + 1
        return amount + remaining_total, remaining_invalid

    return total_from_index(0)


if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
