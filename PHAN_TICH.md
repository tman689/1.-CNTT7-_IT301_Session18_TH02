# Phân tích và thiết kế: bảng giá khuyến mãi Co.opmart

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng giá | Không | Danh sách giá tăng dần, cùng giá theo tên; bảng gốc giữ nguyên | Không có |
| 2. Thêm sản phẩm | tên (str), giá (str, đổi sang int) | `Đã thêm <tên>` | `Lỗi: Tên sản phẩm không được để trống`; `Lỗi: Sản phẩm đã có: <tên>`; `Lỗi: Giá phải là số nguyên từ 1000 đến 5000000` |
| 3. Đổi giá | tên (str), giá mới (str) | `Đã đổi giá <tên>: <cũ> -> <mới>` | `Lỗi: Không có sản phẩm <tên>`; lỗi giá như trên |
| 4. k sản phẩm rẻ nhất | k (str, đổi sang int) | k dòng đầu của bảng đã xếp | `Lỗi: Số sản phẩm phải từ 1 đến <n>` |
| 5. Thoát | Không | `Đang có <n> sản phẩm. Tạm biệt!` | Không có |

Chọn menu ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`

Các bẫy:
- Cùng giá: so sánh cặp (giá, tên), nên Bánh quy đứng trước Nước mắm 500ml.
- Giá sai (999, 5000001, 12.5, -2000, abc, rỗng): báo lỗi, bảng không đổi.
- Một sản phẩm hoặc bảng rỗng: trả list mới.
- Không sửa bảng gốc: hàm xếp chỉ đọc `items` và tạo list mới.
- 50.000 sản phẩm: dùng Merge sort, không dùng `sort()`, `sorted()`.

## 2. Luồng chương trình

```
items = make_items()
lặp:
    in menu, đọc lựa chọn
    thử:
        1: hiện merge_sort_items(items)
        2: đọc tên, giá -> add_item
        3: đọc tên, giá mới -> update_price
        4: đọc k -> cheapest
        5: in số sản phẩm, thoát vòng lặp
        khác: báo lựa chọn không hợp lệ
    nếu có ValueError: in "Lỗi: <thông báo>"
```

## 3. Merge sort

### Giải thuật
- B1 (cơ sở): nếu `len(items) <= 1`, trả `list(items)`.
- B2 (chia): `mid = len(items) // 2`.
- B3: `left = merge_sort_items(items[:mid])`.
- B4: `right = merge_sort_items(items[mid:])`.
- B5 (trộn): so phần tử đầu của hai nửa bằng `comes_first`, lấy phần tử đứng trước; hết một nửa thì nối phần còn lại.

### Lưu đồ

```mermaid
flowchart TD
    A([merge_sort_items]) --> B{len <= 1?}
    B -- Đúng --> C[/Trả bản sao/]
    B -- Sai --> D[mid = len // 2]
    D --> E[left = đệ quy nửa trái]
    E --> F[right = đệ quy nửa phải]
    F --> G{Cả hai nửa còn phần tử?}
    G -- Đúng --> H{comes_first?}
    H -- Đúng --> I[Lấy từ left]
    H -- Sai --> J[Lấy từ right]
    I --> G
    J --> G
    G -- Sai --> K[Nối phần còn lại]
    K --> L[/Trả result/]
```

### Cây chia và trộn trên 6 sản phẩm

Ký hiệu: S = Sữa tươi 32000, G = Gạo 165000, N = Nước mắm 39000, D = Dầu ăn 52000, M = Mì gói 105000, B = Bánh quy 39000.

```
Chia:                [S G N D M B]
                    /             \
              [S G N]             [D M B]
              /     \             /     \
            [S]    [G N]        [D]    [M B]
                   /   \               /   \
                 [G]   [N]           [M]   [B]

Trộn:
[G]   + [N]   -> [N G]          (1 lần so sánh)
[S]   + [N G] -> [S N G]        (1 lần)
[M]   + [B]   -> [B M]          (1 lần)
[D]   + [B M] -> [B D M]        (2 lần)
[S N G] + [B D M] -> [S B N D M G]  (5 lần)
```

Tổng cộng 10 lần so sánh (Selection sort cần 15 lần).

## 4. Ba câu hỏi kiểm tra đệ quy

1. **Có trường hợp cơ sở không?** Có: `len(items) <= 1` trả ngay, không gọi đệ quy.
2. **Mỗi lần gọi có tiến về cơ sở không?** Có: khi `len >= 2`, cả hai nửa đều ngắn hơn list ban đầu.
3. **Nếu các lời gọi con đúng thì kết quả có đúng không?** Có: `left` và `right` đã xếp, bước trộn luôn lấy phần tử đứng trước trong hai phần tử đầu, nên `result` đã xếp và đủ phần tử.

**Nếu cơ sở viết `len(items) == 1`:** list rỗng không khớp cơ sở. Khi đó `mid = 0`, hai nửa vẫn rỗng, hàm tự gọi mãi và Python báo `RecursionError`.

## 5. Big-O và so sánh với Selection sort

| | Merge sort | Selection sort |
|---|---|---|
| Thời gian | O(n log n) | O(n²) |
| Bộ nhớ phụ | O(n), ngăn xếp đệ quy O(log n) | O(1) nếu xếp tại chỗ |

Merge sort có khoảng log₂n tầng, mỗi tầng trộn tổng cộng n phần tử. Với n = 50.000 là khoảng 16 tầng, tức chừng 800.000 bước, nên xong trong 3 giây.

Selection sort cần n(n−1)/2 = 1.249.975.000 lần so sánh, gấp hơn 1.500 lần, nên Python không kịp trong 3 giây.