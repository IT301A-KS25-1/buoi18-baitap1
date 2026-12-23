"""Bảng giá rau củ trong ngày của Bách Hóa Xanh: xem tăng dần theo giá, thêm, đổi giá, món rẻ nhất."""


def make_items():
    """Có sẵn. Dữ liệu mẫu: list các cặp [tên mặt hàng, giá (đồng/kg)] theo thứ tự nhập."""
    return [["Cải ngọt", 18000], ["Cà chua", 25000], ["Hành lá", 8000], ["Khoai tây", 32000], ["Cà rốt", 22000]]


def check_price(text):
    """Giá là số nguyên từ 1000 đến 500000; sai thì ValueError."""
    try:
        price = int(str(text).strip())
    except (ValueError, TypeError):
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    if price < 1000 or price > 500000:
        raise ValueError("Giá phải là số nguyên từ 1000 đến 500000")

    return price


def find_index(items, name):
    """Vị trí mặt hàng có tên name (không phân biệt hoa thường, bỏ khoảng trắng hai đầu); không có thì -1."""
    target = name.strip().casefold()

    for index, item in enumerate(items):
        if item[0].strip().casefold() == target:
            return index

    return -1

def add_item(items, name, price_text):
    """Thêm mặt hàng mới vào cuối; trả tên đã bỏ khoảng trắng."""
    clean_name = name.strip()

    if not clean_name:
        raise ValueError("Tên mặt hàng không được để trống")

    price = check_price(price_text)

    if find_index(items, clean_name) != -1:
        raise ValueError(f"Mặt hàng đã có: {clean_name}")

    items.append([clean_name, price])

    return clean_name


def update_price(items, name, price_text):
    """Đổi giá mặt hàng đã có; trả (tên, giá cũ, giá mới)."""
    index = find_index(items, name)

    if index == -1:
        raise ValueError(f"Không có mặt hàng {name.strip()}")

    new_price = check_price(price_text)

    old_price = items[index][1]
    item_name = items[index][0]

    items[index][1] = new_price

    return item_name, old_price, new_price


def sort_by_price(items):
    """List MỚI các cặp xếp giá tăng dần, cùng giá thì theo tên; Selection sort, không sửa items."""
    result = [item[:] for item in items]
    n = len(result)

    for i in range(n - 1):
        min_index = i

        for j in range(i + 1, n):
            current_key = (
                result[j][1],
                result[j][0].casefold()
            )

            min_key = (
                result[min_index][1],
                result[min_index][0].casefold()
            )

            if current_key < min_key:
                min_index = j

        if min_index != i:
            result[i], result[min_index] = (
                result[min_index],
                result[i]
            )

    return result


def cheapest(items, k_text):
    """k mặt hàng rẻ nhất (k từ 1 đến số mặt hàng), theo thứ tự tăng dần."""
    n = len(items)

    try:
        k = int(str(k_text).strip())
    except (ValueError, TypeError):
        raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")

    if k < 1 or k > n:
        raise ValueError(f"Số mặt hàng phải từ 1 đến {n}")

    return sort_by_price(items)[:k]