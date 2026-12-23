"""Bảng giá khuyến mãi cuối tuần của Co.opmart: xếp giá tăng dần bằng Merge sort tự viết trên list mới."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp (tên sản phẩm, giá khuyến mãi đồng) theo thứ tự ngành hàng gửi lên."""
    return [("Sữa tươi 1L", 32000), ("Gạo ST25 5kg", 165000), ("Nước mắm 500ml", 39000),
            ("Dầu ăn 1L", 52000), ("Mì gói thùng", 105000), ("Bánh quy", 39000)]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 5000000; sai thì ValueError."""
    text = text.strip()
    # Chỉ nhận chữ số ASCII nên loại được số âm, số thập phân, chữ và chuỗi rỗng
    if not (text.isascii() and text.isdigit()) or not 1000 <= int(text) <= 5000000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 5000000")
    return int(text)


def find_index(items, name):
    """Vị trí sản phẩm có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().casefold()
    for index, (item_name, _) in enumerate(items):
        if item_name.casefold() == target:
            return index
    return -1


def add_item(items, name, price_text):
    """Thêm sản phẩm vào cuối; trả tên đã bỏ khoảng trắng."""
    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")
    if find_index(items, name) != -1:
        raise ValueError("Sản phẩm đã có: " + name)
    price = check_price(price_text)  # kiểm tra xong hết mới sửa bảng
    items.append((name, price))
    return name


def update_price(items, name, price_text):
    """Đổi giá sản phẩm đã có; trả (tên, giá cũ, giá mới)."""
    index = find_index(items, name)
    if index == -1:
        raise ValueError("Không có sản phẩm " + name.strip())
    new_price = check_price(price_text)
    item_name, old_price = items[index]
    items[index] = (item_name, new_price)  # tuple không sửa được nên thay cả cặp
    return item_name, old_price, new_price


def comes_first(x, y):
    """True nếu x đứng trước hoặc ngang y: giá nhỏ hơn, cùng giá thì tên nhỏ hơn hoặc bằng."""
    # So sánh cặp (giá, tên): giá trước, bằng giá mới xét tên
    return (x[1], x[0]) <= (y[1], y[0])


def merge_sort_items(items):
    """List MỚI xếp giá tăng dần, cùng giá theo tên; Merge sort tự viết (cắt tại len // 2); không sửa items."""
    # B1: cơ sở, list rỗng hoặc một phần tử; trả bản sao
    if len(items) <= 1:
        return list(items)
    # B2: chia đôi
    mid = len(items) // 2
    # B3, B4: đệ quy xếp hai nửa
    left = merge_sort_items(items[:mid])
    right = merge_sort_items(items[mid:])
    # B5: trộn hai nửa đã xếp
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if comes_first(left[i], right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def cheapest(items, k_text):
    """k sản phẩm rẻ nhất (k từ 1 đến số sản phẩm), theo thứ tự tăng dần."""
    text = k_text.strip()
    if not (text.isascii() and text.isdigit()) or not 1 <= int(text) <= len(items):
        raise ValueError("Số sản phẩm phải từ 1 đến %d" % len(items))
    return merge_sort_items(items)[:int(text)]