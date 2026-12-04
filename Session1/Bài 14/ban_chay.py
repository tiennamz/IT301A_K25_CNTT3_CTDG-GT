"""Bảng xếp hạng sản phẩm bán chạy của gian hàng Shopee."""


def top_k_v1(sales: list, k):
    """Giải pháp thứ nhất của bạn. Trả về list k bộ (mã, số lượng bán) bán chạy nhất (xem đề, mục 2.1)."""
    if not sales:
        return []
    
    sort_sales = sorted(sales, key=lambda x: (-x["sold"]), reverse=False)
    
    tuple_sales = []
    for i in range(len(sort_sales)):
        tuple_sales.append((sort_sales[i]["code"], sort_sales[i]["sold"]))

    if k <= 0:
        return []
    
    elif k > len(sort_sales):
        return tuple_sales
    
    return tuple_sales[:k]



def top_k_v2(sales: list, k):
    """Giải pháp thứ hai của bạn, khác cách làm với giải pháp thứ nhất. Trả về như mục 2.1."""
    sort_sales = sales.copy()
    if not sort_sales:
        return []

    n = len(sort_sales)
    for i in range(n - 1):
        swapped = False
        for j in range(n - 1 - i):

            curr, nxt = sort_sales[j], sort_sales[j + 1]
            if (curr["sold"] < nxt["sold"]):
                sort_sales[j], sort_sales[j + 1] = sort_sales[j + 1], sort_sales[j]
                swapped = True
        if not swapped:
            break

    tuple_sales = []
    for i in range(len(sort_sales)):
        tuple_sales.append((sort_sales[i]["code"], sort_sales[i]["sold"]))

    if k <= 0:
        return []
    
    elif k > len(sort_sales):
        return tuple_sales
    
    return tuple_sales[:k]


def top_message(sales, k):
    """Trả về thông báo bảng xếp hạng, dùng giải pháp bạn chọn (xem đề, mục 2.2)."""
    if k <= 0:
        return "Số sản phẩm cần xếp hạng phải lớn hơn 0."

    if not sales:
        return "Gian hàng chưa bán được sản phẩm nào."

    ranked = top_k_v2(sales, k)
    products = ", ".join(f"{code} ({sold})" for code, sold in ranked)
    return f"Top {len(ranked)} bán chạy: {products}"





    


if __name__ == "__main__":
    sales = [
        {"code": "SP01", "sold": 95},
        {"code": "SP02", "sold": 40},
        {"code": "SP03", "sold": 120},
        {"code": "SP04", "sold": 7},
        {"code": "SP05", "sold": 95},
        {"code": "SP06", "sold": 60},
    ]
    print("Top 3 (cách 1):", top_k_v1(sales, 3))
    print("Top 3 (cách 2):", top_k_v2(sales, 3))
    print(top_message(sales, 3))
    print(top_message(sales, 10))
    print(top_message(sales, 0))
    print(top_message([], 3))
    print("Thứ tự gốc giữ nguyên:", [s["code"] for s in sales])
