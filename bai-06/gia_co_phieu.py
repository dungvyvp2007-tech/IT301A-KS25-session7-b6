import sys
import timeit

MIN_PRICE = 1_000
MAX_PRICE = 10_000_000


def make_prices() -> list[int]:
    """Tra ve danh sach gia dong cua mau 10 phien cua FPT."""
    return [
        98000,
        99500,
        97000,
        96000,
        101000,
        100500,
        102000,
        101500,
        103000,
        104100,
    ]


def validate_price(price: int) -> bool:
    """Kiem tra gia dong cua co la so nguyen hop le trong khoang cho phep."""
    return isinstance(price, int) and not isinstance(price, bool) and MIN_PRICE <= price <= MAX_PRICE


def add_price(prices: list[int], price: int) -> int:
    """Them gia phien moi vao danh sach va tra ve so thu tu phien moi (1-based)."""
    if not validate_price(price):
        raise ValueError("Giá đóng cửa phải là số nguyên từ 1.000đ đến 10.000.000đ.")
    prices.append(price)
    return len(prices)


def recent_prices(prices: list[int], k: int) -> list[int]:
    """Lay k phien gan nhat; neu k lon hon so phien hien co thi lay tat ca."""
    if not isinstance(k, int) or isinstance(k, bool) or k <= 0:
        raise ValueError("Số phiên k phải là số nguyên dương.")
    if not prices:
        return []
    count = min(k, len(prices))
    return prices[-count:]


def average_price(prices: list[int], k: int) -> int | None:
    """Tinh gia trung binh lam tron xuong cua k phien gan nhat."""
    subset = recent_prices(prices, k)
    if not subset:
        return None
    return sum(subset) // len(subset)


def best_trade(prices: list[int]) -> tuple[int, int, int] | None:
    """
    Tim thoi diem mua/ban lai cao nhat trong 1 luot duyet, bo nho phu O(1).
    Neu hoa lai, uu tien phien ban som nhat, sau do phien mua som nhat.
    Tra ve (buy_session, sell_session, profit) theo chi so 1-based hoac None.
    """
    if len(prices) < 2:
        return None

    min_price = prices[0]
    min_idx = 0
    best_profit = 0
    best_buy_idx = 0
    best_sell_idx = 0

    for idx in range(1, len(prices)):
        current_price = prices[idx]
        profit = current_price - min_price
        if profit > best_profit:
            best_profit = profit
            best_buy_idx = min_idx
            best_sell_idx = idx

        if current_price < min_price:
            min_price = current_price
            min_idx = idx

    if best_profit <= 0:
        return None

    return (best_buy_idx + 1, best_sell_idx + 1, best_profit)


def format_vnd(amount: int) -> str:
    """Dinh dang so tien theo kieu Viet Nam (dau cham phan cach nghin + đ)."""
    return f"{amount:,}".replace(",", ".") + "đ"


def format_best_trade(result: tuple[int, int, int] | None) -> str:
    """Dinh dang ket qua best_trade theo dung mau thong bao cua de."""
    if result is None:
        return "Không có cách mua bán nào có lãi."
    buy_session, sell_session, profit = result
    return f"Mua phiên {buy_session}, bán phiên {sell_session}: lãi {format_vnd(profit)} mỗi cổ phiếu."


def benchmark(sizes: tuple[int, ...] = (50_000, 100_000, 200_000), repeat: int = 7) -> list[dict[str, float | int | None]]:
    """Do thoi gian best_trade bang timeit va sys.getsizeof cua list gia."""
    results: list[dict[str, float | int | None]] = []
    prev_ms: float | None = None

    for n in sizes:
        sample = [90_000 + ((i * 37) % 15_000) - 5_000 for i in range(n)]
        timer = timeit.Timer(lambda s=sample: best_trade(s))
        best_sec = min(timer.repeat(repeat=repeat, number=1))
        elapsed_ms = round(best_sec * 1000.0, 2)
        ratio = round(elapsed_ms / prev_ms, 1) if (prev_ms is not None and prev_ms > 0) else None
        prev_ms = elapsed_ms

        results.append(
            {
                "n": n,
                "best_trade_ms": elapsed_ms,
                "ratio": ratio,
                "sizeof_bytes": sys.getsizeof(sample),
            }
        )

    return results
