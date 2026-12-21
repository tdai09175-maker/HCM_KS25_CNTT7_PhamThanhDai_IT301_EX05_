# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sản phẩm theo giá | Chọn menu `1`, rồi chọn thuật toán `1`/`2`/`3` | In từng sản phẩm theo dạng `Mã | Tên | Giá nghìn`, sau đó `Số phép so sánh: <k>` | Chọn thuật toán ngoài 1-3: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.` |
| 2. Thêm sản phẩm | Chọn menu `2`; mã, tên, giá (chuỗi nhập từ bàn phím) | `Đã thêm <mã>`; danh sách gốc được bổ sung một dòng mới | Xem bảng lỗi ở mục 1.4 |
| 3. Đo thời gian | Chọn menu `3`; không nhập dữ liệu khác | In bảng `n | selection (ms) | bubble (ms) | insertion (ms)` cho n = 500, 1000, 2000 | Không có lỗi dữ liệu; nếu hệ thống không đo được thì chương trình phải báo lỗi thay vì bỏ qua |
| 4. Thoát | Chọn menu `4` | In `Tạm biệt!` và kết thúc vòng lặp | Chọn menu ngoài 1-4: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

### 1.1 Dữ liệu và thứ tự

- Mỗi sản phẩm là list `[mã, tên, giá]`; `make_products()` tạo 5 sản phẩm mẫu.
- Khóa xếp là `(giá, mã)`; giá tăng dần, cùng giá thì mã tăng dần.
- Mã hợp lệ là `DMX` theo sau đúng 3 chữ số, không phân biệt hoa thường. Khi thêm, mã được chuẩn hóa thành chữ hoa.
- Tên được bỏ khoảng trắng hai đầu; tên rỗng sau khi bỏ khoảng trắng là lỗi.
- Giá là số nguyên trong `[10, 100000]`. Chuỗi thập phân hoặc chữ không được chấp nhận.

### 1.2 Input / Output của hàm nghiệp vụ

- `add_product(products, code, name, price_text)` trả về mã đã chuẩn hóa và thay đổi `products` khi hợp lệ. Khi lỗi, ném `ValueError` với đúng thông báo và không thay đổi danh sách.
- `sort_products(products, algorithm)` trả `(rows, comparisons)`: `rows` là bản chép đã xếp, `comparisons` là số lần so hai sản phẩm. Hàm không sửa `products` và không dùng `sort()`/`sorted()`.
- `bench(sizes)` trả list tuple `(n, ms_selection, ms_bubble, ms_insertion)`. Dữ liệu được dựng trước khi đo; mỗi thuật toán nhận cùng dữ liệu đầu vào nhưng xếp trên bản chép.

### 1.3 Các bẫy dữ liệu

| Bẫy | Cách xử lý | Kết quả mong đợi |
|---|---|---|
| Cùng giá | Khóa xếp thêm mã làm khóa phụ | `DMX101` trước `DMX102` |
| Mã sai dạng | Kiểm tra regex `DMX\d{3}` sau khi bỏ khoảng trắng và đổi hoa | `Mã phải có dạng DMX và 3 chữ số` |
| Mã trùng | So mã đã chuẩn hóa với các mã hiện có | `Mã đã có: <mã>` |
| Tên rỗng | `strip()` rồi kiểm tra độ dài | `Tên sản phẩm không được để trống` |
| Giá sai | Chỉ nhận chuỗi số nguyên hoặc int; kiểm tra khoảng 10-100000 | `Giá phải là số nguyên từ 10 đến 100000` |
| Dữ liệu hợp lệ nhưng danh sách gốc | `sort_products()` tạo list mới từng dòng | Mảng gốc không đổi |
| Dữ liệu đã xếp/ngược | Cờ dừng sớm của bubble và công thức đếm | Đã xếp: 4950/99/99; ngược: 4950/4950/4950 |

### 1.4 Thông báo lỗi

- `Mã phải có dạng DMX và 3 chữ số`
- `Mã đã có: <mã>`
- `Tên sản phẩm không được để trống`
- `Giá phải là số nguyên từ 10 đến 100000`
- Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.`
- Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`
- Trong CLI, mọi `ValueError` của thao tác thêm được in dưới dạng `Lỗi: <thông báo>`.

## 2. Luồng chương trình (cả menu phụ)

### 2.1 Mã giả chương trình chính

```text
products = make_products()
lặp vô hạn:
    in menu chính
    đọc choice
    nếu choice == "1":
        in menu phụ
        đọc algorithm_choice
        nếu không thuộc 1-3:
            in thông báo menu phụ
            quay lại menu chính
        rows, comparisons = sort_products(products, thuật_toán_tương_ứng)
        in rows và comparisons
    nếu choice == "2":
        đọc code, name, price_text
        thử add_product(products, ...)
        nếu hợp lệ: in "Đã thêm <mã>"
        nếu lỗi: in "Lỗi: <thông báo>"
    nếu choice == "3":
        bench([500, 1000, 2000]); in bảng
    nếu choice == "4":
        in "Tạm biệt!"; dừng
    nếu khác:
        in thông báo menu chính
```

### 2.2 Luồng `add_product`

1. Bỏ khoảng trắng và chuẩn hóa mã thành chữ hoa.
2. Kiểm tra dạng mã.
3. Kiểm tra mã trùng.
4. Bỏ khoảng trắng tên; kiểm tra tên rỗng.
5. Kiểm tra giá là số nguyên và nằm trong khoảng.
6. Thêm `[mã, tên, giá]` vào danh sách; trả mã.

Lỗi ở bước nào cũng dừng hàm bằng `ValueError`; không có bước nào sửa danh sách trước khi mọi kiểm tra hoàn tất.

### 2.3 Luồng `sort_products`

1. Kiểm tra tên thuật toán.
2. Sao chép từng dòng để không sửa dữ liệu gốc.
3. Chọn thuật toán:
   - Selection: duyệt từng vị trí; tìm phần tử nhỏ nhất bên phải và đổi chỗ.
   - Bubble: duyệt từ cuối về đầu; đổi chỗ cặp nghịch và dừng sớm khi một lượt không đổi.
   - Insertion: chèn từng phần tử vào đoạn đã xếp bằng dịch phần tử sang phải.
4. Tăng `comparisons` mỗi lần so hai sản phẩm, kể cả lần so làm vòng lặp dừng.
5. Trả bản chép đã xếp và số phép so sánh.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

Danh sách đầu vào:

```text
DMX104 | 1290
DMX101 | 690
DMX107 | 890
DMX102 | 690
DMX110 | 2190
```

Kết quả chung:

```text
DMX101 | 690
DMX102 | 690
DMX107 | 890
DMX104 | 1290
DMX110 | 2190
```

### 3.1 Selection sort

- Vị trí 0: so `DMX104` với 4 phần tử bên phải; tìm `DMX101`, đổi chỗ: 4 phép so.
- Vị trí 1: so `DMX104` với 3 phần tử bên phải; tìm `DMX102`, đổi chỗ: 3 phép so.
- Vị trí 2: sau khi đổi chỗ ở vị trí 1, phần tử ở vị trí 2 là `DMX107`; so với `DMX104` và `DMX110`: 2 phép so.
- Vị trí 3: so `DMX104` với `DMX110`: 1 phép so.
- Tổng: `4 + 3 + 2 + 1 = 10`.

### 3.2 Bubble sort

- Lượt 1: 4 phép so, có đổi chỗ.
- Lượt 2: 3 phép so, có đổi chỗ.
- Lượt 3: 2 phép so, không đổi chỗ nên cờ dừng sớm được bật.
- Không thực hiện lượt 4.
- Tổng: `4 + 3 + 2 = 9`.

### 3.3 Insertion sort

- Chèn `DMX101`: 1 phép so.
- Chèn `DMX107`: so với `DMX104` rồi với `DMX101`, tổng 2 phép so.
- Chèn `DMX102`: so với `DMX107`, `DMX104`, `DMX101`, tổng 3 phép so.
- Chèn `DMX110`: 1 phép so.
- Tổng: `1 + 2 + 3 + 1 = 7`.

## 4. Bảng số đo trên máy của bạn

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---|---|---|---|
| 500 | 31.3 | 38.0 | 10.5 |
| 1000 | 128.9 | 153.6 | 49.5 |
| 2000 | 494.2 | 644.8 | 185.5 |

Phiên bản Python, máy đo: Python 3.14.5 (AMD64), Windows 64-bit.

### 4.1 Tăng thời gian khi n gấp đôi

| Thuật toán | 500 -> 1000 (lần) | 1000 -> 2000 (lần) |
|---|---:|---:|
| selection | 4.11 | 3.83 |
| bubble | 4.05 | 4.20 |
| insertion | 4.72 | 3.75 |

Các tỷ lệ quanh 4, phù hợp độ phức tạp `O(n²)` của ba thuật toán. Với dữ liệu ngẫu nhiên, insertion có thể thay đổi nhiều hơn do số lần dịch; kết quả đo chỉ là một lần chạy nên có dao động.

## 5. Nhận xét

- Selection luôn thực hiện khoảng `n(n-1)/2` phép so, không phụ thuộc dữ liệu.
- Bubble có cờ dừng sớm nên dữ liệu đã xếp chỉ cần `n-1` phép so; dữ liệu ngược cần `n(n-1)/2`.
- Insertion trên dữ liệu đã xếp chỉ cần `n-1`; trên dữ liệu ngược cần `n(n-1)/2`.
- Số phép so sánh là thước đo tốt hơn thời gian để so thuật toán vì nó không phụ thuộc tốc độ CPU, phiên bản Python, hệ điều hành, tải máy hoặc độ chính xác của đồng hồ. Nó trực tiếp phản ánh công việc logic của thuật toán và cho phép tái hiện kết quả.
- Thời gian vẫn có giá trị thực tiễn vì nó đo chi phí toàn bộ trên máy hiện tại, nhưng không nên dùng một lần đo để kết luận về hiệu năng tuyệt đối.
