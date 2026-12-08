import subprocess
import sys
import time

from gia_co_phieu import (
    add_price,
    average_price,
    benchmark,
    best_trade,
    format_best_trade,
    make_prices,
    recent_prices,
)


def test_1_sample_and_add_price() -> None:
    """Muc 1: Kiem tra du lieu mau va them gia phien moi."""
    prices = make_prices()
    assert len(prices) == 10
    session_no = add_price(prices, 101000)
    assert session_no == 11
    assert prices[-1] == 101000


def test_2_recent_and_average() -> None:
    """Muc 2: Kiem tra xem k phien gan nhat va trung binh lam tron xuong."""
    custom = [102800, 101900, 103500]
    assert recent_prices(custom, 3) == [102800, 101900, 103500]
    assert average_price(custom, 3) == 102733


def test_3_trap_1_decreasing_no_profit() -> None:
    """Muc 3 (Bay 1): Gia giam dan -> khong co cach mua ban nao co lai."""
    falling = [105000, 103000, 101000, 99000, 95000]
    assert best_trade(falling) is None
    assert format_best_trade(best_trade(falling)) == "Không có cách mua bán nào có lãi."


def test_4_trap_2_tie_breaking() -> None:
    """Muc 3 (Bay 2): Cung lai -> uu tien ban som nhat, roi mua som nhat."""
    tie_prices = [5000, 3000, 3000, 6000, 6000]
    assert best_trade(tie_prices) == (2, 4, 3000)
    assert format_best_trade(best_trade(tie_prices)) == "Mua phiên 2, bán phiên 4: lãi 3.000đ mỗi cổ phiếu."


def test_5_trap_3_few_sessions_and_large_k() -> None:
    """Muc 3 (Bay 3): Mang rong/1 phien -> khong lai; k > len(prices) -> lay tat ca."""
    assert best_trade([]) is None
    assert best_trade([100000]) is None
    assert recent_prices([10000, 20000], 10) == [10000, 20000]
    assert average_price([10000, 20000], 10) == 15000


def test_6_trap_4_large_dataset_under_1s() -> None:
    """Muc 3 (Bay 4): 500.000 phien chay best_trade duoi 1 giay."""
    big_prices = [90_000 + ((i * 29) % 20_000) - 7_000 for i in range(500_000)]
    start = time.perf_counter()
    res = best_trade(big_prices)
    elapsed = time.perf_counter() - start
    assert res is not None
    assert elapsed < 1.0


def test_7_run_main_cli_with_invalid_and_valid_inputs() -> None:
    """Muc 7: Chay main.py voi chuoi lua chon gom ca du lieu sai va kiem tra thong bao."""
    simulated_inputs = "\n".join(
        [
            "9",          # menu sai
            "1",          # them gia sai (khong phai so nguyen)
            "abc",
            "1",          # them gia sai (ngoai khoang)
            "500",
            "1",          # them gia hop le
            "101000",
            "2",          # k sai
            "0",
            "2",          # k lon hon so phien (hien co 11 phien)
            "20",
            "3",          # mua ban tot nhat
            "4",          # do hieu nang
            "5",          # thoat
        ]
    ) + "\n"

    proc = subprocess.run(
        [sys.executable, "main.py"],
        input=simulated_inputs,
        text=True,
        capture_output=True,
        check=True,
        timeout=30,
    )
    out = proc.stdout
    assert "===== SSI IBOARD - THEO DÕI GIÁ FPT =====" in out
    assert "Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5." in out
    assert "Giá đóng cửa phải là số nguyên." in out
    assert "Giá đóng cửa phải nằm trong khoảng 1.000đ đến 10.000.000đ." in out
    assert "Đã thêm phiên 11." in out
    assert "Số phiên phải là số nguyên dương." in out
    assert "Trung bình 11 phiên:" in out
    assert "Mua phiên 4, bán phiên 10: lãi 8.100đ mỗi cổ phiếu." in out
    assert "n | best_trade (ms) | getsizeof list giá (byte)" in out
    assert "Tạm biệt." in out


def main() -> None:
    tests = [
        test_1_sample_and_add_price,
        test_2_recent_and_average,
        test_3_trap_1_decreasing_no_profit,
        test_4_trap_2_tie_breaking,
        test_5_trap_3_few_sessions_and_large_k,
        test_6_trap_4_large_dataset_under_1s,
        test_7_run_main_cli_with_invalid_and_valid_inputs,
    ]
    for idx, fn in enumerate(tests, start=1):
        fn()
        print(f"[PASS] Muc {idx}: {fn.__doc__}")

    # In tham khao bang benchmark truc tiep tu ham benchmark()
    bench_rows = benchmark()
    assert len(bench_rows) == 3
    print("Tat ca 7 muc kiem tra deu dat.")


if __name__ == "__main__":
    main()
