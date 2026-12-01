def _validate_percent(percent):
    """Kiểm tra phần trăm giảm giá hợp lệ."""
    if not isinstance(percent, int) or not 1 <= percent <= 90:
        raise ValueError("Phần trăm giảm phải từ 1 đến 90.")


def discounted_price(price, percent):
    """Tính giá sau giảm, làm tròn xuống nghìn đồng và áp dụng giá sàn."""
    _validate_percent(percent)

    # Dùng số nguyên: lấy phần nguyên của giá sau giảm theo đơn vị nghìn.
    discounted_thousands = price * (100 - percent) // 100000
    result = discounted_thousands * 1000

    # Giá sàn là 1.000 đồng.
    if result < 1000:
        result = 1000

    return result


def apply_discount_in_place(prices, percent):
    """Giảm giá trực tiếp trên list, không tạo list mới; trả về None."""
    # Kiểm tra trước vòng lặp để list không bị sửa dở nếu percent sai.
    _validate_percent(percent)

    # Gán theo chỉ số để sửa list hiện có, không tạo list kết quả.
    for index in range(len(prices)):
        prices[index] = discounted_price(prices[index], percent)

    return None


def discounted_copy(prices, percent):
    """Trả về list giá mới, giữ nguyên list giá gốc."""
    _validate_percent(percent)

    result = []
    # Tạo một phần tử kết quả cho mỗi sản phẩm: O(n) bộ nhớ phụ.
    for price in prices:
        result.append(discounted_price(price, percent))

    return result


def total_after_discount(prices, percent):
    """Tính tổng giá sau giảm mà không tạo list mới."""
    _validate_percent(percent)

    total = 0
    # Chỉ giữ tổng hiện tại; bộ nhớ phụ O(1).
    for price in prices:
        total += discounted_price(price, percent)

    return total


if __name__ == "__main__":
    prices = [259000, 99000, 1490000, 1500]

    print(f"Giá 259.000đ giảm 15%: {discounted_price(259000, 15)}")

    preview = discounted_copy(prices, 15)
    print(f"Xem trước: {preview} | giá gốc: {prices}")

    print(f"Tổng nếu mua mỗi món một cái: {total_after_discount(prices, 15)}")

    applied_prices = prices.copy()
    result = apply_discount_in_place(applied_prices, 15)
    print(f"Áp dụng tại chỗ trả về: {result}")
    print(f"Giá sau khi áp dụng: {applied_prices}")

    empty_prices = []
    apply_discount_in_place(empty_prices, 15)
    print(f"Gian hàng trống: {empty_prices} {total_after_discount(empty_prices, 15)}")

    try:
        discounted_price(259000, 95)
    except ValueError as error:
        print(f"Giảm 95%: {error}")
