import random
import sys
import timeit


def make_prices():
    """Trả về danh sách giá đóng cửa mẫu 10 phiên của mã FPT."""
    return [98000, 97500, 96200, 95400, 96800, 99100, 100500, 102800, 101900, 103500]


def format_vnd(amount):
    """Định dạng số nguyên thành chuỗi tiền tệ Việt Nam (ví dụ: 102.800đ)."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_price(prices, raw_value):
    """
    Kiểm tra và thêm giá phiên mới vào danh sách prices.
    Giá hợp lệ là số nguyên trong đoạn [1.000, 10.000.000].
    Trả về (True, số_phiên_mới) nếu hợp lệ, hoặc (False, thông_báo_lỗi) nếu sai.
    """
    try:
        # Không chấp nhận số thực dạng chuỗi như '1000.5' hoặc khoảng trắng rỗng
        if isinstance(raw_value, bool):
            raise ValueError
        price = int(str(raw_value).strip())
    except (ValueError, TypeError):
        return False, "Giá không hợp lệ. Vui lòng nhập số nguyên từ 1.000 đến 10.000.000."

    if price < 1000 or price > 10_000_000:
        return False, "Giá ngoài khoảng cho phép (1.000 - 10.000.000đ)."

    prices.append(price)
    return True, len(prices)


def get_recent_prices(prices, raw_k):
    """
    Lấy k phiên gần nhất và tính giá trung bình (làm tròn xuống).
    Trả về (True, (danh_sách_k_phiên, giá_trung_bình)) hoặc (False, thông_báo_lỗi).
    """
    try:
        if isinstance(raw_k, bool):
            raise ValueError
        k = int(str(raw_k).strip())
    except (ValueError, TypeError):
        return False, "Số phiên không hợp lệ. Vui lòng nhập số nguyên dương."

    if k <= 0:
        return False, "Số phiên phải là số nguyên dương."

    if not prices:
        return False, "Danh sách giá đang trống."

    # Bẫy 3: Nếu k lớn hơn số phiên hiện có thì lấy tất cả
    actual_k = min(k, len(prices))
    recent = prices[-actual_k:]
    avg_price = sum(recent) // actual_k
    return True, (recent, avg_price)


def best_trade(prices):
    """
    Tìm thời điểm mua 1 lần và bán ở 1 phiên sau đó để lãi nhiều nhất.
    Độ phức tạp: Thời gian O(n), bộ nhớ phụ O(1).
    Trả về tuple (phiên_mua, phiên_bán, tiền_lãi) với chỉ số tính từ 1,
    hoặc None nếu không có cách mua bán nào có lãi.
    """
    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_idx = 0
    best_buy_idx = -1
    best_sell_idx = -1
    max_profit = 0

    for sell_idx in range(1, len(prices)):
        current_price = prices[sell_idx]
        profit = current_price - min_price

        # Dùng dấu > nghiêm ngặt để ưu tiên phiên bán sớm nhất khi cùng mức lãi
        if profit > max_profit:
            max_profit = profit
            best_buy_idx = min_idx
            best_sell_idx = sell_idx

        # Dùng dấu < nghiêm ngặt để ưu tiên phiên mua sớm nhất khi cùng mức đáy
        if current_price < min_price:
            min_price = current_price
            min_idx = sell_idx

    if max_profit <= 0:
        return None

    return (best_buy_idx + 1, best_sell_idx + 1, max_profit)


def benchmark(sizes=(50000, 100000, 200000), loops=5):
    """
    Đo thời gian thực thi best_trade (ms) và dung lượng list giá (byte)
    ứng với các kích thước dữ liệu trong sizes.
    Trả về danh sách các dict chứa kết quả đo từng mốc.
    """
    rng = random.Random(42)
    results = []
    prev_time_ms = None

    for n in sizes:
        sample_prices = [rng.randint(10000, 200000) for _ in range(n)]
        mem_bytes = sys.getsizeof(sample_prices)

        total_sec = timeit.timeit(lambda: best_trade(sample_prices), number=loops)
        avg_ms = (total_sec / loops) * 1000

        ratio = (avg_ms / prev_time_ms) if prev_time_ms and prev_time_ms > 0 else None
        prev_time_ms = avg_ms

        results.append({
            "n": n,
            "time_ms": avg_ms,
            "ratio": ratio,
            "mem_bytes": mem_bytes,
        })

    return results