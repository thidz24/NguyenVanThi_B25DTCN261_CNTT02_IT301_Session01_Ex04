# Phân tích và thiết kế: giảm giá hàng loạt

## 1\. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về / báo lỗi trong các bẫy |
| :---- | :---- | :---- | :---- |
| `discounted_price(price, percent)` | số nguyên  | số nguyên giá sau giảm, làm tròn xuống bội số 1.000 và không thấp hơn 1.000 đồng  | `ValueError` |
| `apply_discount_in_place(prices, percent)` | số nguyên  | `None`; list đầu vào được sửa trực tiếp  | `None` ,`ValueError`  |
| `discounted_copy(prices, percent)` | số nguyên  | list mới chứa giá đã giảm theo đúng thứ tự | `[]` ,`ValueError`  |
| `total_after_discount(prices, percent)` | số nguyên  | ột số nguyên là tổng giá sau giảm  | `0` ,`ValueError`  |

## 2\. Công thức làm tròn xuống đến nghìn đồng

Để làm tròn xuống đến nghìn đồng, dùng:  
(price \* (100 \- percent) // 100000\) \* 1000 

| Giá gốc | Giảm 15% | Sau làm tròn |
| :---- | :---- | :---- |
| 259.000 | `259000 * 85 // 100000`  | 220000 |
| 99.000 | `99000 * 85 // 100000`  | 84000 |
| 1.500 | `1500 * 85 // 100000`  | 1000 |

## 3\. Hình các list trong bộ nhớ sau mỗi hàm

## 4\. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
| :---- | :---- | :---- |
| `discounted_price` | O(1) | O(1) |
| `apply_discount_in_place` | O(n) | O(1) |
| `discounted_copy` | O(n) | O(n) |
| `total_after_discount` | O(n) | O(1) |

Vì sao màn hình "Áp dụng" không dùng discounted\_copy rồi gán đè:

## 5\. Số lần kiểm tra percent; list có bị giảm giá dở dang không