======================================================================
PHÂN TÍCH VÀ THIẾT KẾ - SSI PRICE LAB CLI
======================================================================

1. PHÂN TÍCH INPUT / OUTPUT VÀ XỬ LÝ EDGE CASES (BẪY DỮ LIỆU)
----------------------------------------------------------------------

* Menu chính:
  - Input: Chuỗi nhập từ người dùng (kỳ vọng "1" đến "5").
  - Output thường: Điều hướng tới chức năng tương ứng và in lại menu sau khi xong.
  - Bẫy 5 (Nhập sai menu): Nhập chữ, ký tự đặc biệt, số ngoài [1..5] hoặc bỏ trống -> In thông báo lỗi menu không hợp lệ, không dừng chương trình, quay lại hỏi chọn chức năng.

* Chức năng 1: Thêm giá phiên mới
  - Input: Chuỗi nhập giá đóng cửa (số nguyên trong đoạn [1.000, 10.000.000]).
  - Output thường: Thêm giá vào cuối danh sách `prices`, in "Đã thêm phiên <n>." (với n là độ dài mới của danh sách).
  - Bẫy 5 (Nhập sai giá): Không phải số nguyên (chuỗi chữ, số thực, rỗng) hoặc giá < 1.000 hoặc giá > 10.000.000 -> In thông báo lỗi nhập giá, giữ nguyên danh sách, quay về menu chính.

* Chức năng 2: Xem k phiên gần nhất
  - Input: Chuỗi nhập số phiên k (số nguyên dương > 0).
  - Output thường:
    + Dòng 1: Giá k phiên gần nhất theo thứ tự thời gian, định dạng dấu chấm hàng nghìn + "đ", cách nhau bởi ", " (ví dụ: 102.800đ, 101.900đ, 103.500đ).
    + Dòng 2: "Trung bình <k_thực_tế> phiên: <trung_bình>đ" (làm tròn xuống bằng phép chia nguyên //).
  - Bẫy 3 (k > số phiên hiện có): Lấy toàn bộ số phiên hiện có (k_thực_tế = len(prices)). Nếu danh sách rỗng thì báo chưa có dữ liệu.
  - Bẫy 5 (Nhập sai k): k <= 0, số thực, chữ hoặc rỗng -> In thông báo lỗi nhập k, quay về menu chính.

* Chức năng 3: Thời điểm mua bán tốt nhất trong quá khứ (best_trade)
  - Input: Danh sách giá `prices` (1-indexed khi hiển thị cho người dùng).
  - Output thường: "Mua phiên <a>, bán phiên <b>: lãi <tiền>đ mỗi cổ phiếu."
  - Bẫy 1 (Bán phải sau mua / Giá giảm dần): Chỉ xét bán ở phiên j > i. Nếu mọi cặp đều có lãi <= 0 -> In "Không có cách mua bán nào có lãi."
  - Bẫy 2 (Nhiều cặp cùng lãi tối đa): Ưu tiên phiên bán (b) sớm nhất, sau đó ưu tiên phiên mua (a) sớm nhất.
    + Giải thích logic: Khi duyệt từ trái sang phải (tăng dần chỉ số bán j):
      * Chỉ cập nhật mức lãi tối đa khi `profit > max_profit` (dấu > nghiêm ngặt) -> đảm bảo giữ lại phiên bán `b` đầu tiên đạt mức lãi đó.
      * Chỉ cập nhật vị trí mua thấp nhất khi `price < min_price` (dấu < nghiêm ngặt) -> đảm bảo giữ lại phiên mua `a` đầu tiên đạt mức đáy đó.
  - Bẫy 3 (Ít phiên): Danh sách rỗng hoặc chỉ có 1 phiên -> In "Không có cách mua bán nào có lãi."

* Chức năng 4: Đo hiệu năng (benchmark)
  - Input: Các kích thước dữ liệu n = 50.000, 100.000, 200.000.
  - Output: Bảng gồm số phiên n, thời gian chạy best_trade (ms) kèm hệ số tăng khi n gấp đôi, và dung lượng bộ nhớ của list qua sys.getsizeof (byte).

* Chức năng 5: Thoát
  - Input: Chọn "5".
  - Output: Kết thúc vòng lặp chương trình.

----------------------------------------------------------------------
2. LUỒNG CHƯƠNG TRÌNH (MÃ GIẢ)
----------------------------------------------------------------------

MÃ GIẢ HÀM best_trade(prices):
  Nếu độ dài prices < 2:
      Trả về None
  
  min_price = prices[0]
  min_idx = 0               # Chỉ số mua thấp nhất tạm thời (0-indexed)
  best_buy = -1
  best_sell = -1
  max_profit = 0

  Lặp j từ 1 đến len(prices) - 1:
      current_price = prices[j]
      profit = current_price - min_price
      
      # Dấu > nghiêm ngặt để ưu tiên phiên bán sớm nhất
      Nếu profit > max_profit:
          max_profit = profit
          best_buy = min_idx
          best_sell = j
      
      # Dấu < nghiêm ngặt để ưu tiên phiên mua sớm nhất
      Nếu current_price < min_price:
          min_price = current_price
          min_idx = j

  Nếu max_profit <= 0:
      Trả về None
  Trả về (best_buy + 1, best_sell + 1, max_profit)

MÃ GIẢ CHƯƠNG TRÌNH CHÍNH (main):
  Khởi tạo prices = make_prices()
  Lặp vô hạn:
      In menu 5 lựa chọn
      Đọc lựa chọn từ bàn phím
      Nếu chọn "1": Gọi luồng nhập giá -> kiểm tra hợp lệ -> thêm vào prices
      Nếu chọn "2": Gọi luồng nhập k -> kiểm tra hợp lệ -> lấy k phiên cuối -> in giá & trung bình
      Nếu chọn "3": Gọi best_trade(prices) -> in kết quả tương ứng
      Nếu chọn "4": Gọi benchmark() -> in bảng thống kê
      Nếu chọn "5": Thoát vòng lặp
      Ngược lại: In thông báo lựa chọn không hợp lệ

----------------------------------------------------------------------
3. SO SÁNH THUẬT TOÁN: VÉT CẠN (MỌI CẶP) VS MỘT LƯỢT DUYỆT
----------------------------------------------------------------------

* Số phép so sánh theo kích thước n:
  - Cách 1 (Thử mọi cặp i < j):
    Tổng số cặp kiểm tra là n*(n - 1) / 2.
    Mỗi cặp cần 1 phép so sánh lợi nhuận -> ~ n^2 / 2 phép so sánh.
  - Cách 2 (Một lượt duyệt):
    Duyệt qua n - 1 phần tử (từ chỉ số 1 đến n - 1).
    Mỗi bước thực hiện 2 phép so sánh (profit > max_profit và price < min_price) -> 2*(n - 1) phép so sánh.

* Độ phức tạp Big-O:
  - Thử mọi cặp: Thời gian O(n^2), Bộ nhớ phụ O(1).
  - Một lượt duyệt: Thời gian O(n), Bộ nhớ phụ O(1).

* Ước tính thời gian chạy với n = 500.000 phiên:
  - Dựa trên mốc đo thực tế của một lượt duyệt: n = 200.000 mất ~15 ms.
  - Với thuật toán O(n), khi n = 500.000 (gấp 2.5 lần 200.000):
    Thời gian ước tính = 15 ms * 2.5 = ~37.5 ms (0.0375 giây) -> Đạt yêu cầu < 1 giây.
  - Với thuật toán O(n^2), số cặp với n = 500.000 là 1.25 * 10^11 cặp:
    Trong Python thuần (~10^7 phép lặp/giây), thời gian chạy sẽ mất khoảng 12.500 giây (~3.5 giờ) -> Không thể hoàn thành trong thời gian thực.

----------------------------------------------------------------------
4. CHẠY TAY best_trade TRÊN DỮ LIỆU MẪU 10 PHIÊN
----------------------------------------------------------------------
Từ màn hình mẫu đề bài:
- 3 phiên cuối (phiên 8, 9, 10) là: 102.800, 101.900, 103.500.
- Kết quả best_trade: Mua phiên 4, bán phiên 10: lãi 8.100đ -> Giá phiên 4 = 103.500 - 8.100 = 95.400đ.

Giả sử dãy 10 phiên mẫu của FPT là:
[98000, 97500, 96200, 95400, 96800, 99100, 100500, 102800, 101900, 103500]

Bảng theo dõi trạng thái qua từng phiên:
Phiên | Giá     | Đáy thấp nhất (Phiên) | Lãi hiện tại | Lãi tốt nhất (Mua -> Bán)
------|---------|-----------------------|--------------|--------------------------
  1   | 98.000  | 98.000 (Phiên 1)      | -            | 0 (Chưa có)
  2   | 97.500  | 97.500 (Phiên 2)      | -500         | 0 (Chưa có)
  3   | 96.200  | 96.200 (Phiên 3)      | -1.300       | 0 (Chưa có)
  4   | 95.400  | 95.400 (Phiên 4)      | -800         | 0 (Chưa có)
  5   | 96.800  | 95.400 (Phiên 4)      | 1.400        | 1.400 (Phiên 4 -> Phiên 5)
  6   | 99.100  | 95.400 (Phiên 4)      | 3.700        | 3.700 (Phiên 4 -> Phiên 6)
  7   | 100.500 | 95.400 (Phiên 4)      | 5.100        | 5.100 (Phiên 4 -> Phiên 7)
  8   | 102.800 | 95.400 (Phiên 4)      | 7.400        | 7.400 (Phiên 4 -> Phiên 8)
  9   | 101.900 | 95.400 (Phiên 4)      | 6.500        | 7.400 (Phiên 4 -> Phiên 8)
 10   | 103.500 | 95.400 (Phiên 4)      | 8.100        | 8.100 (Phiên 4 -> Phiên 10)

Kết quả cuối cùng: Mua phiên 4, bán phiên 10: lãi 8.100đ mỗi cổ phiếu.

----------------------------------------------------------------------
5. PHÂN TÍCH BẢNG ĐO HIỆU NĂNG (CHỨC NĂNG 4)
----------------------------------------------------------------------

Bảng tham chiếu (Python 3.10):
n      | best_trade (ms) | getsizeof list giá (byte)
-------|-----------------|--------------------------
50000  | 3.74            | 444376
100000 | 7.56 (x2.0)     | 800984
200000 | 14.96 (x2.0)    | 1624056

* Nhận xét mức tăng khi n gấp đôi:
  - Thời gian chạy `best_trade`:
    + Từ 50.000 lên 100.000: 7.56 / 3.74 = 2.02 lần (~x2.0).
    + Từ 100.000 lên 200.000: 14.96 / 7.56 = 1.98 lần (~x2.0).
    -> Thời gian tăng tuyến tính đúng theo lý thuyết O(n).
  - Bộ nhớ `sys.getsizeof(prices)`:
    + Từ 50.000 lên 100.000: 800.984 / 444.376 = 1.80 lần.
    + Từ 100.000 lên 200.000: 1.624.056 / 800.984 = 2.03 lần.
    -> Mức tăng trung bình xấp xỉ 2 lần (do cơ chế cấp phát dư thừa - over-allocation mảng con trỏ của list trong CPython nên tỷ lệ dao động nhẹ quanh 1.8 - 2.0).

* Giải thích về `sys.getsizeof(list)`:
  - `sys.getsizeof` của một `list` trong Python KHÔNG tính bộ nhớ của các đối tượng số nguyên (`int`) nằm bên trong nó.
  - Nó chỉ tính phần header quản lý của đối tượng `list` (56 bytes trên hệ thống 64-bit) cộng với kích thước mảng chứa các con trỏ tham chiếu (8 bytes cho mỗi phần tử trên hệ thống 64-bit).
  - Ví dụ: Với n = 100.000 phần tử, riêng mảng con trỏ chiếm 100.000 * 8 = 800.000 bytes (+ 56 bytes header + vùng nhớ cấp phát dư = 800.984 bytes). Mỗi đối tượng `int` thực tế (khoảng 28 bytes/số) nằm ở vùng nhớ riêng trên Heap và không được cộng vào con số này.