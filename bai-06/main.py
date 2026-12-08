from gia_co_phieu import (
    add_price,
    benchmark,
    best_trade,
    format_vnd,
    get_recent_prices,
    make_prices,
)


def print_menu():
    """In menu chính của chương trình."""
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def handle_add_price(prices):
    """Xử lý giao diện chức năng 1: Thêm giá phiên mới."""
    raw_price = input("Giá đóng cửa (đồng): ")
    ok, result = add_price(prices, raw_price)
    if ok:
        print(f"Đã thêm phiên {result}.")
    else:
        print(result)


def handle_recent_prices(prices):
    """Xử lý giao diện chức năng 2: Xem k phiên gần nhất."""
    raw_k = input("Số phiên: ")
    ok, result = get_recent_prices(prices, raw_k)
    if ok:
        recent, avg_price = result
        formatted_list = ", ".join(format_vnd(p) for p in recent)
        print(formatted_list)
        print(f"Trung bình {len(recent)} phiên: {format_vnd(avg_price)}")
    else:
        print(result)


def handle_best_trade(prices):
    """Xử lý giao diện chức năng 3: Thời điểm mua bán tốt nhất."""
    trade = best_trade(prices)
    if trade is None:
        print("Không có cách mua bán nào có lãi.")
    else:
        buy_day, sell_day, profit = trade
        print(f"Mua phiên {buy_day}, bán phiên {sell_day}: lãi {format_vnd(profit)} mỗi cổ phiếu.")


def handle_benchmark():
    """Xử lý giao diện chức năng 4: Đo hiệu năng."""
    stats = benchmark()
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    for item in stats:
        time_str = f"{item['time_ms']:.2f}"
        if item["ratio"] is not None:
            time_str += f" (x{item['ratio']:.1f})"
        print(f"{item['n']} | {time_str} | {item['mem_bytes']}")


def main():
    """Vòng lặp điều khiển chính của ứng dụng SSI Price Lab CLI."""
    prices = make_prices()

    while True:
        print_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            handle_add_price(prices)
        elif choice == "2":
            handle_recent_prices(prices)
        elif choice == "3":
            handle_best_trade(prices)
        elif choice == "4":
            handle_benchmark()
        elif choice == "5":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 5.")

        print()


if __name__ == "__main__":
    main()