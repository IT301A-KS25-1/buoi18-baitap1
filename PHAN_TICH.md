# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem bảng giá | Không cần nhập thêm | Danh sách mặt hàng được sắp xếp theo giá tăng dần, nếu cùng giá thì xếp theo tên | Không làm thay đổi danh sách gốc |
| Thêm mặt hàng | Tên (`str`), giá (`str`) | `Đã thêm <tên>` | `Lỗi: Tên mặt hàng không được để trống`; `Lỗi: Mặt hàng đã có: <tên>`; `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| Đổi giá | Tên (`str`), giá mới (`str`) | `Đã đổi giá <tên>: <giá cũ> -> <giá mới>` | `Lỗi: Không có mặt hàng <tên>`; `Lỗi: Giá phải là số nguyên từ 1000 đến 500000` |
| Xem k món rẻ nhất | Số lượng k (`str`) | In k mặt hàng có giá thấp nhất theo thứ tự tăng dần | `Lỗi: Số mặt hàng phải từ 1 đến <n>` |
| Thoát | Lựa chọn `5` (`str`) | `Đang có <n> mặt hàng. Tạm biệt!` | Không có |
| Nhập menu | Lựa chọn (`str`) | Thực hiện chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

### Các trường hợp dữ liệu cần kiểm tra

- Tên mặt hàng được bỏ khoảng trắng hai đầu bằng `strip()`.
- Tên không phân biệt chữ hoa và chữ thường bằng `casefold()`.
- Không cho phép tên rỗng hoặc tên trùng.
- Giá phải là số nguyên từ 1.000 đến 500.000 đồng/kg.
- Giá không hợp lệ không được làm thay đổi dữ liệu.
- Số lượng k phải từ 1 đến tổng số mặt hàng.
- Khi có nhiều mặt hàng cùng giá, sắp xếp tiếp theo tên.

## 2. Luồng chương trình

### 2.1. Luồng chương trình chính

1. Gọi `make_items()` để tạo danh sách mặt hàng ban đầu.
2. Hiển thị menu gồm 5 chức năng.
3. Nhập lựa chọn của người dùng.
4. Kiểm tra lựa chọn:
   - Chọn 1: Gọi `sort_by_price()` để sắp xếp và hiển thị bảng giá.
   - Chọn 2: Nhập tên và giá, gọi `add_item()` để thêm mặt hàng.
   - Chọn 3: Nhập tên và giá mới, gọi `update_price()` để đổi giá.
   - Chọn 4: Nhập số lượng k, gọi `cheapest()` để lấy k món rẻ nhất.
   - Chọn 5: In số mặt hàng hiện có và kết thúc chương trình.
   - Lựa chọn khác: In thông báo lựa chọn không hợp lệ.
5. Nếu xảy ra `ValueError`, bắt lỗi bằng `try-except` và in thông báo bắt đầu bằng `Lỗi:`.
6. Nếu chưa chọn 5, quay lại menu chính.

### 2.2. Luồng xử lý các hàm nghiệp vụ

**Hàm check_price():**
1. Nhận giá dưới dạng chuỗi.
2. Chuyển chuỗi thành số nguyên.
3. Kiểm tra giá có nằm trong khoảng 1.000 đến 500.000 không.
4. Nếu hợp lệ, trả về giá kiểu `int`.
5. Nếu không hợp lệ, phát sinh `ValueError`.

**Hàm find_index():**
1. Chuẩn hóa tên cần tìm bằng `strip()` và `casefold()`.
2. Duyệt từng mặt hàng trong danh sách.
3. So sánh tên đã chuẩn hóa.
4. Nếu tìm thấy, trả về vị trí.
5. Nếu không tìm thấy, trả về `-1`.

**Hàm add_item():**
1. Xóa khoảng trắng hai đầu tên.
2. Kiểm tra tên có rỗng không.
3. Kiểm tra giá bằng `check_price()`.
4. Kiểm tra mặt hàng đã tồn tại bằng `find_index()`.
5. Nếu hợp lệ, thêm `[tên, giá]` vào cuối danh sách.
6. Trả về tên đã chuẩn hóa.

**Hàm update_price():**
1. Tìm vị trí mặt hàng bằng `find_index()`.
2. Nếu không tìm thấy, phát sinh lỗi.
3. Kiểm tra giá mới bằng `check_price()`.
4. Lưu giá cũ.
5. Cập nhật giá mới vào danh sách.
6. Trả về bộ ba `(tên, giá cũ, giá mới)`.

**Hàm sort_by_price():**
1. Sao chép danh sách và từng cặp mặt hàng.
2. Sử dụng Selection sort để tìm mặt hàng nhỏ nhất trong phần chưa sắp xếp.
3. So sánh theo giá trước, nếu bằng giá thì so sánh theo tên.
4. Đổi chỗ phần tử nhỏ nhất với phần tử đầu tiên của phần chưa sắp xếp.
5. Trả về danh sách mới đã sắp xếp.

**Hàm cheapest():**
1. Nhận số lượng k.
2. Chuyển k thành số nguyên.
3. Kiểm tra k từ 1 đến số lượng mặt hàng.
4. Gọi `sort_by_price()` để sắp xếp.
5. Trả về k phần tử đầu tiên.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### 3.1. Ý tưởng giải thuật

Selection sort là thuật toán sắp xếp bằng cách tìm phần tử nhỏ nhất trong phần chưa được sắp xếp, sau đó đổi chỗ nó với phần tử đầu tiên của phần đó.

Trong bài này, thứ tự so sánh là:
- Ưu tiên giá từ thấp đến cao.
- Nếu hai mặt hàng có cùng giá, so sánh tên theo thứ tự alphabet.

### 3.2. Các bước thực hiện

**Bước 1:** Tạo bản sao mới của danh sách, sao chép từng cặp `[tên, giá]` để không ảnh hưởng dữ liệu gốc.

**Bước 2:** Bắt đầu từ vị trí đầu tiên của danh sách.

**Bước 3:** Tìm mặt hàng có giá nhỏ nhất trong phần chưa sắp xếp.

**Bước 4:** Nếu giá bằng nhau, chọn tên đứng trước theo alphabet.

**Bước 5:** Đổi chỗ mặt hàng nhỏ nhất với phần tử ở vị trí hiện tại.

**Bước 6:** Tiếp tục cho đến khi danh sách được sắp xếp hoàn toàn.

### 3.3. Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép từng cặp mặt hàng]
    B --> C[i = 0]
    C --> D{ i < n - 1? }
    D -- Không --> H[Trả về danh sách đã sắp xếp]
    D -- Có --> E[Tìm phần tử nhỏ nhất từ i + 1 đến n - 1]
    E --> F[So sánh giá, nếu bằng thì so sánh tên]
    F --> G[Đổi chỗ phần tử nhỏ nhất với vị trí i]
    G --> I[Tăng i lên 1]
    I --> D
    H --> K([Kết thúc])
```

### 3.4. Chạy tay trên 5 mặt hàng mẫu

Danh sách ban đầu theo thứ tự nhập:

| Vị trí | Tên mặt hàng | Giá |
|---|---|---:|
| 0 | Cải ngọt | 18.000 |
| 1 | Cà chua | 25.000 |
| 2 | Hành lá | 8.000 |
| 3 | Khoai tây | 32.000 |
| 4 | Cà rốt | 22.000 |

**Ban đầu:**

Cải ngọt (18.000), Cà chua (25.000), Hành lá (8.000), Khoai tây (32.000), Cà rốt (22.000).

| Lượt | Phần tử nhỏ nhất tìm được | Thao tác | Danh sách sau lượt |
|---|---|---|---|
| B1 | Hành lá (8.000) | Đổi Hành lá với Cải ngọt | Hành lá (8.000), Cà chua (25.000), Cải ngọt (18.000), Khoai tây (32.000), Cà rốt (22.000) |
| B2 | Cải ngọt (18.000) | Đổi Cải ngọt với Cà chua | Hành lá (8.000), Cải ngọt (18.000), Cà chua (25.000), Khoai tây (32.000), Cà rốt (22.000) |
| B3 | Cà rốt (22.000) | Đổi Cà rốt với Cà chua | Hành lá (8.000), Cải ngọt (18.000), Cà rốt (22.000), Khoai tây (32.000), Cà chua (25.000) |
| B4 | Cà chua (25.000) | Đổi Cà chua với Khoai tây | Hành lá (8.000), Cải ngọt (18.000), Cà rốt (22.000), Cà chua (25.000), Khoai tây (32.000) |

**Kết quả cuối cùng:**

| Thứ tự | Tên mặt hàng | Giá |
|---|---|---:|
| 1 | Hành lá | 8.000 |
| 2 | Cải ngọt | 18.000 |
| 3 | Cà rốt | 22.000 |
| 4 | Cà chua | 25.000 |
| 5 | Khoai tây | 32.000 |

Danh sách gốc vẫn giữ nguyên thứ tự nhập ban đầu.

## 4. Số phép so sánh

Với n mặt hàng, Selection sort thực hiện số phép so sánh:

\[
(n-1)+(n-2)+...+2+1
\]

Công thức tổng quát:

\[
C(n)=\frac{n(n-1)}{2}
\]

Ví dụ:

| Số mặt hàng (n) | Số phép so sánh |
|---:|---:|
| 5 | 10 |
| 10 | 45 |
| 100 | 4.950 |
| 1.000 | 499.500 |
| 2.000 | 1.999.000 |

Độ phức tạp thời gian:

\[
O(n^2)
\]

Độ phức tạp bộ nhớ phụ:

\[
O(n)
\]

**Tại sao Selection sort vẫn tốn như nhau khi danh sách gần được sắp xếp?**

Vì Selection sort luôn phải duyệt toàn bộ phần chưa sắp xếp để tìm phần tử nhỏ nhất, không phụ thuộc vào thứ tự ban đầu của danh sách.

Do đó, kể cả khi danh sách đã gần được sắp xếp, số phép so sánh vẫn là:

\[
\frac{n(n-1)}{2}
\]

Với 2.000 mặt hàng, thuật toán cần 1.999.000 phép so sánh.

## 5. Chép từng cặp

Khi sắp xếp, cần tạo bản sao cả danh sách bên ngoài và từng cặp `[tên, giá]`.

Ví dụ:

```python
result = [item[:] for item in items]
```

Nếu chỉ chép danh sách bên ngoài:

```python
result = items[:]
```

thì hai danh sách vẫn cùng tham chiếu đến các cặp con.

Ví dụ:

```python
items = [["Cà chua", 25000], ["Hành lá", 8000]]

result = items[:]

result[0][1] = 7000

print(items)
```

Kết quả:

```text
[['Cà chua', 7000], ['Hành lá', 8000]]
```

Mặc dù chỉ thay đổi `result`, danh sách `items` cũng bị thay đổi vì hai danh sách dùng chung các cặp con.

Nếu sao chép từng cặp:

```python
result = [item[:] for item in items]
```

thì mỗi cặp trong `result` là một list riêng.

Khi thay đổi giá trong `result`, dữ liệu trong `items` không bị ảnh hưởng.

