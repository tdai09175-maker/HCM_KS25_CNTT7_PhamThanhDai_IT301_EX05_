"""Xếp sản phẩm theo giá ở Điện Máy Xanh bằng ba thuật toán, đếm phép so sánh và đo thời gian."""
import random
import re
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Có sẵn. Dữ liệu mẫu: list [mã, tên, giá (nghìn đồng)] theo thứ tự nhập."""
    return [["DMX104", "Nồi cơm điện", 1290], ["DMX101", "Quạt đứng", 690], ["DMX107", "Máy xay sinh tố", 890],
            ["DMX102", "Bàn ủi hơi nước", 690], ["DMX110", "Lò vi sóng", 2190]]


def add_product(products, code, name, price_text):
    """Thêm sản phẩm; mã DMX + 3 chữ số, không trùng; giá nguyên từ 10 đến 100000; trả mã."""
    code = code.strip().upper()
    if re.fullmatch(r"DMX\d{3}", code) is None:
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")

    if any(product[0].upper() == code for product in products):
        raise ValueError(f"Mã đã có: {code}")

    name = name.strip()
    if not name:
        raise ValueError("Tên sản phẩm không được để trống")

    if isinstance(price_text, bool) or not isinstance(price_text, (str, int)):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    price_text = str(price_text).strip()
    if re.fullmatch(r"[+-]?\d+", price_text) is None:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    price = int(price_text)
    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([code, name, price])
    return code


def sort_products(products, algorithm):
    """(list MỚI xếp giá tăng dần, số phép so sánh hai sản phẩm) theo thuật toán đã chọn; không sửa products."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    rows = [row[:] for row in products]

    def key(row):
        return row[2], row[0].upper()

    comparisons = 0

    if algorithm == "selection":
        for index in range(len(rows) - 1):
            minimum = index
            for candidate in range(index + 1, len(rows)):
                comparisons += 1
                if key(rows[candidate]) < key(rows[minimum]):
                    minimum = candidate
            if minimum != index:
                rows[index], rows[minimum] = rows[minimum], rows[index]

    elif algorithm == "bubble":
        for end in range(len(rows) - 1, 0, -1):
            swapped = False
            for index in range(end):
                comparisons += 1
                if key(rows[index]) > key(rows[index + 1]):
                    rows[index], rows[index + 1] = rows[index + 1], rows[index]
                    swapped = True
            if not swapped:
                break

    else:
        for index in range(1, len(rows)):
            current = rows[index]
            current_key = key(current)
            position = index - 1
            while position >= 0:
                comparisons += 1
                if current_key < key(rows[position]):
                    rows[position + 1] = rows[position]
                    position -= 1
                else:
                    break
            rows[position + 1] = current

    return rows, comparisons


def bench(sizes):
    """Mỗi n trong sizes một dòng (n, ms selection, ms bubble, ms insertion): xếp n sản phẩm ngẫu nhiên (hạt giống 5), mỗi cách 1 lần."""
    rows = []
    for size in sizes:
        rng = random.Random(5)
        products = [
            [f"DMX{k:03d}", f"Sản phẩm {k}", rng.randint(10, 100000)]
            for k in range(size)
        ]
        timings = []
        for algorithm in ALGORITHMS:
            elapsed = timeit.timeit(lambda: sort_products(products, algorithm), number=1)
            timings.append(elapsed * 1000)
        rows.append((size, *timings))
    return rows
