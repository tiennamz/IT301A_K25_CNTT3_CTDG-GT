# Phân tích và thiết kế: ước lượng thời gian chạy báo cáo đêm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `normalize(complexity)` | Chuỗi độ phức tạp | Dạng chuẩn trong `SUPPORTED` | `None` nếu không hỗ trợ |
| `estimate_steps(complexity, n)` | Độ phức tạp, `n` | Số bước (ít nhất 1) | `None` nếu không hỗ trợ hoặc `n <= 0` |
| `growth_ratio(complexity, n1, n2)` | Độ phức tạp, hai giá trị `n` | Tỉ lệ bước `n2 / n1`, làm tròn 1 chữ số | `None` nếu một ước lượng không hợp lệ |
| `fits_window(complexity, n, steps_per_second, seconds)` | Độ phức tạp, dữ liệu, tốc độ, thời gian | Thông báo kịp hoặc không kịp | Thông báo lỗi nếu không hỗ trợ hoặc `n <= 0` |

## 2. Các bước chuẩn hóa

| Cách viết | Sau `strip().capitalize()` | Sau thay ký hiệu/khoảng trắng | Kết quả |
|---|---|---|---|
| `" o(log N) "` | `"O(log n)"` | `"O(log n)"` | `"O(log n)"` |
| `"O( n log n )"` | `"O( n log n )"` | `"O(n log n)"` | `"O(n log n)"` |
| `"O(n²)"` | `"O(n²)"` | `"O(n^2)"` | `"O(n^2)"` |

## 3. Mã giả của `estimate_steps`; vì sao dùng `halvings`

```text
Chuẩn hóa complexity; nếu không hợp lệ hoặc n <= 0 thì trả None
Tính steps theo lớp:
  O(1): 1
  O(log n): halvings(n)
  O(n): n
  O(n log n): n * halvings(n)
  O(n^2): n * n
Trả max(1, steps)
```

Dùng `halvings` để đếm đúng số lần chia đôi theo đề, không cần tự tính log.

## 4. `growth_ratio` của O(n) và O(log n)

Khi `n` tăng từ 1.000 lên 10.000, `O(n)` tăng `10.0` lần; `O(log n)` tăng khoảng `1.4` lần (9 lần chia đôi thành 13 lần).

## 5. Độ phức tạp

| Hàm | Thời gian | Lý do |
|---|---|---|
| `halvings` | O(log n) | Mỗi vòng lặp chia đôi `n` |
| `estimate_steps` | O(log n) | Trường hợp lâu nhất gọi `halvings`; các công thức khác tính trực tiếp |

Ước lượng `O(n^2)` chạy tức thì vì hàm chỉ tính `n * n`, không thực hiện n² bước của báo cáo.
