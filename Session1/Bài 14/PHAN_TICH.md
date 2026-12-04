# Phân tích và thiết kế: bảng xếp hạng sản phẩm bán chạy

## 1. Input / Output

| Hàm | Đầu vào | Trả về khi hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| `top_k_v1(sales, k)` | List dict có `code`, `sold`; số nguyên `k` | List tuple `(code, sold)` theo thứ tự bán giảm dần | `[]` nếu `k <= 0` hoặc list rỗng; trả tất cả nếu `k > len(sales)` |
| `top_k_v2(sales, k)` | Như trên | Như trên | Như trên |
| `top_message(sales, k)` | Như trên | Chuỗi thông báo top sản phẩm | Thông báo riêng nếu `k <= 0` hoặc list rỗng |

Khi số lượng bán bằng nhau, sản phẩm đứng trước trong `sales` được xếp trước. Các hàm không thay đổi list đầu vào.

## 2. Giải pháp 1: sắp xếp toàn bộ

**Ý tưởng:** Dùng `sorted` sắp xếp bản sao theo `sold` giảm dần, rồi lấy `k` phần tử đầu. Sắp xếp của Python ổn định nên các sản phẩm bằng số lượng bán giữ thứ tự ban đầu.

**Minh họa với `k = 3`:**  
`SP01(95), SP02(40), SP03(120), SP04(7), SP05(95), SP06(60)`  
Sau khi xếp: `SP03(120), SP01(95), SP05(95), SP06(60), SP02(40), SP04(7)`  
Kết quả: `SP03, SP01, SP05`.

**Mã giả:**

```text
Nếu k <= 0 hoặc sales rỗng: trả []
Sắp xếp sales theo sold giảm dần (ổn định)
Trả về (code, sold) của k phần tử đầu
```

Thời gian `O(n log n)`, bộ nhớ phụ `O(n)`.

## 3. Giải pháp 2: bubble sort ổn định

**Ý tưởng:** Sao chép list, dùng bubble sort đưa sản phẩm bán nhiều hơn lên trước; chỉ đổi chỗ khi số lượng bên trái nhỏ hơn bên phải. Vì không đổi chỗ khi bằng nhau nên thứ tự ban đầu được giữ.

**Minh họa với `k = 3`:** Sau lượt 1: `SP01, SP03, SP02, SP05, SP06, SP04`; sau lượt 2: `SP03, SP01, SP05, SP06, SP02, SP04`; lượt 3 không cần đổi chỗ. Top 3 là `SP03, SP01, SP05`.

**Mã giả:**

```text
Sao chép sales
Lặp qua các lượt bubble sort:
  So sánh từng cặp liền kề
  Đổi chỗ nếu sold bên trái nhỏ hơn sold bên phải
  Dừng sớm nếu một lượt không có đổi chỗ
Trả về (code, sold) của k phần tử đầu
```

Thời gian xấu nhất `O(n^2)` (tốt nhất `O(n)` khi đã có thứ tự), bộ nhớ phụ `O(n)` do cần bản sao.

## 4. Đo thời gian bằng `timeit`

Chưa có số đo thực tế trong phiên này; không điền số liệu giả. Giải pháp 2 là bubble sort `O(n^2)`, nên chạy ở `n = 200.000` có thể rất lâu. Đo trên máy nộp bài và ghi thời gian trung bình cho mỗi lần gọi:

| n | k | Giải pháp 1 (giây) | Giải pháp 2 (giây) |
|---:|---:|---:|---:|
| 200.000 | 3 | Chưa đo | Chưa đo |
| 200.000 | 100 | Chưa đo | Chưa đo |
| 200.000 | 2.000 | Chưa đo | Chưa đo |

Phiên bản Python và máy đo: ghi theo môi trường thực tế khi chạy benchmark.

## 5. So sánh

| Tiêu chí | Giải pháp 1: `sorted` | Giải pháp 2: bubble sort |
|---|---|---|
| Thời gian (xấu nhất) | `O(n log n)` | `O(n^2)` |
| Bộ nhớ phụ | `O(n)` | `O(n)` |
| Kết quả đo | Chưa đo; cần chạy `timeit` | Chưa đo; cần chạy `timeit` |
| Dễ đọc, bảo trì | Ngắn, dùng hàm sắp xếp chuẩn | Nhiều vòng lặp, dễ sai hơn |
| Phù hợp | Tốt hơn với danh sách lớn | Chỉ phù hợp để minh họa thuật toán |

Chọn giải pháp 1 cho `top_message`: danh sách có thể tới 200.000 sản phẩm, nên `O(n log n)` phù hợp hơn bubble sort `O(n^2)`. Trong `ban_chay.py`, `top_message` hiện gọi `top_k_v2`; cần đổi sang `top_k_v1` để khớp lựa chọn này. Cần chạy benchmark trên máy thực tế để bổ sung số đo so sánh.

## 6. Chạy tay với `k = 3`

Giải pháp 1 ghi trạng thái danh sách đã xếp sau khi xét từng sản phẩm (mô phỏng việc chèn vào phần đã xếp):

| Sản phẩm được xét | Phần đã xếp |
|---|---|
| `SP01 (95)` | `SP01(95)` |
| `SP02 (40)` | `SP01(95), SP02(40)` |
| `SP03 (120)` | `SP03(120), SP01(95), SP02(40)` |
| `SP04 (7)` | `SP03(120), SP01(95), SP02(40), SP04(7)` |
| `SP05 (95)` | `SP03(120), SP01(95), SP05(95), SP02(40), SP04(7)` |
| `SP06 (60)` | `SP03(120), SP01(95), SP05(95), SP06(60), SP02(40), SP04(7)` |

Giải pháp 2 ghi trạng thái sau mỗi cặp được so sánh trong bubble sort:

| Lượt | Cặp được so sánh | Trạng thái sau so sánh |
|---|---|---|
| 1 | `SP01, SP02` | `SP01, SP02, SP03, SP04, SP05, SP06` |
| 1 | `SP02, SP03` | `SP01, SP03, SP02, SP04, SP05, SP06` |
| 1 | `SP02, SP04` | `SP01, SP03, SP02, SP04, SP05, SP06` |
| 1 | `SP04, SP05` | `SP01, SP03, SP02, SP05, SP04, SP06` |
| 1 | `SP04, SP06` | `SP01, SP03, SP02, SP05, SP06, SP04` |
| 2 | `SP01, SP03` | `SP03, SP01, SP02, SP05, SP06, SP04` |
| 2 | `SP01, SP02` | `SP03, SP01, SP02, SP05, SP06, SP04` |
| 2 | `SP02, SP05` | `SP03, SP01, SP05, SP02, SP06, SP04` |
| 2 | `SP02, SP06` | `SP03, SP01, SP05, SP06, SP02, SP04` |
| 3 | `SP03, SP01` | `SP03, SP01, SP05, SP06, SP02, SP04` |
| 3 | `SP01, SP05` (bằng nhau) | `SP03, SP01, SP05, SP06, SP02, SP04` |
| 3 | `SP05, SP06` | `SP03, SP01, SP05, SP06, SP02, SP04` |
| 3 | `SP06, SP02` | `SP03, SP01, SP05, SP06, SP02, SP04` |

Hai giải pháp đều cho top 3: `SP03(120), SP01(95), SP05(95)`.
