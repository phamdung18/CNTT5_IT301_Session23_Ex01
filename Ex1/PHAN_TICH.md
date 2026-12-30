# Phân tích lỗi và thiết kế — Doanh thu theo khoảng ngày

## 1. Mảng cộng dồn của dữ liệu mẫu

Với doanh thu 10 ngày:

```text
revenue = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63]
```

Mảng cộng dồn có thêm phần tử 0 ở đầu:

```text
prefix = [0, 42, 80, 131, 191, 266, 346, 393, 432, 487, 550]
          0   1   2    3    4    5    6    7    8    9    10
```

`prefix[k]` là tổng doanh thu của `k` ngày đầu. Chẳng hạn `prefix[3] = 131`
là tổng ngày 1 đến ngày 3.

Trong mã cũ, với khoảng ngày 3 đến 5, phép tính là:

```python
prefix[5] - prefix[3] = 266 - 131 = 135
```

Phép trừ này thực chất là `revenue[3:5]`, tức chỉ cộng ngày 4 và ngày 5
(`60 + 75`), đã bỏ mất ngày 3.

## 2. Quy đổi ngày đếm từ 1 sang lát cắt Python

Ngày 3 đến hết ngày 5 tương ứng với:

```python
revenue[2:5]
```

Vì vậy:

```text
lo = first_day - 1
hi = last_day
```

Theo công thức tổng prefix cho `a[lo:hi]`:

```text
period_total(prefix, first_day, last_day)
    = prefix[hi] - prefix[lo]
    = prefix[last_day] - prefix[first_day - 1]
```

Đây vẫn chỉ là một phép trừ, đúng yêu cầu.

## 3. Vì sao khoảng một ngày ra 0?

Mã cũ dùng `prefix[last_day] - prefix[first_day]`. Khi hai ngày bằng nhau,
hai chỉ số cũng bằng nhau nên kết quả luôn là 0. Sau khi sửa, ví dụ ngày 1 đến
ngày 1 dùng:

```python
prefix[1] - prefix[0] = 42 - 0 = 42
```

Tương tự ngày 7 đến ngày 7 là `prefix[7] - prefix[6] = 393 - 346 = 47`.

## 4. An toàn chỉ số

Với `1 <= first_day <= last_day <= n`:

- `first_day - 1` nằm trong `[0, n - 1]`, nên luôn là chỉ số hợp lệ của
  `prefix`;
- `last_day` nằm trong `[1, n]`, nên cũng luôn là chỉ số hợp lệ của `prefix`;
- `prefix` dài `n + 1`, có chỉ số từ 0 đến n.

Đặc biệt, khi `first_day = 1`, công thức dùng `prefix[0]`, chính là phần tử
đệm được tạo ra để biểu diễn tổng của 0 ngày. Vì thế không có truy cập chỉ số
âm hay vượt quá cuối mảng.

## 5. Vấn đề hiệu năng

Dòng gây chậm là dòng dựng lại prefix trong vòng lặp của `answer_all`:

```python
prefix = build_prefix(revenue)
```

Với `n = 20.000` ngày và `q = 20.000` câu hỏi, mã cũ dựng lại toàn bộ mảng
20.000 lần, thực hiện xấp xỉ `n * q = 400.000.000` phép cộng. Mỗi câu hỏi
còn một phép trừ nhưng không đáng kể so với số phép cộng này.

Mã mới đưa dòng đó ra trước vòng lặp: chỉ dựng một lần, khoảng `n = 20.000`
phép cộng, sau đó mỗi câu hỏi dùng một phép trừ và một lần định dạng. Vì vậy
tổng chi phí giảm từ hàng trăm triệu phép cộng xuống khoảng 20.000 phép cộng
và 20.000 phép trừ.

Nếu doanh thu của một ngày bị sửa sau khi đã dựng `prefix`, các giá trị trong
`prefix` trở nên cũ và câu trả lời có thể sai. Khi dữ liệu thay đổi, phải dựng
lại prefix (hoặc dùng cấu trúc dữ liệu cập nhật khác).

Độ phức tạp:

| Cách làm | Dựng prefix | Mỗi câu hỏi | Tổng cho n ngày, q câu hỏi |
|---|---:|---:|---:|
| Mã cũ | `O(n)` mỗi câu | `O(1)` | `O(nq)` |
| Mã mới | `O(n)` một lần | `O(1)` | `O(n + q)` |

## 6. Bộ dữ liệu kiểm thử

Với dữ liệu mẫu, năm trường hợp cần kiểm tra là:

| Trường hợp | Câu hỏi | Cộng tay | Kết quả chạy thật |
|---|---|---:|---:|
| Một ngày đầu | ngày 1 đến 1 | 42 | 42 |
| Một ngày cuối | ngày 10 đến 10 | 63 | 63 |
| Cả kỳ | ngày 1 đến 10 | 550 | 550 |
| Hai ngày liền nhau | ngày 4 đến 5 | 60 + 75 = 135 | 135 |
| Không có câu hỏi | `[]` | không có dòng | `[]` |

Kịch bản chạy thử chính thức cho kết quả:

```text
Ngày 1 đến 10: 550 triệu đồng
Ngày 3 đến 5: 186 triệu đồng
Ngày 7 đến 7: 47 triệu đồng
Ngày 1 đến 1: 42 triệu đồng
Ngày 10 đến 10: 63 triệu đồng
```

## 7. Luồng xử lý sau khi sửa

1. `build_prefix(revenue)` tạo một mảng cộng dồn duy nhất.
2. Duyệt từng `(first_day, last_day)` trong `queries`.
3. Đổi ngày đếm từ 1 sang hai chỉ số `first_day - 1` và `last_day`.
4. Tính `prefix[last_day] - prefix[first_day - 1]` và tạo dòng kết quả.
5. Trả về list dòng; nếu `queries` rỗng thì trả về list rỗng.
