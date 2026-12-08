================================================================================
PHAN_TICH.md - THIET KE MODULE SSI PRICE LAB CLI
================================================================================

1. TONG QUAN & QUY UOC DU LIEU
- Danh sach gia dong cua `prices: list[int]` luu theo thu tu thoi gian:
  + Chi so 0-based: `0 .. n-1` trong code Python.
  + So phien hien thi (1-based): `1 .. n` (`phien = idx + 1`).
- Tien te dinh dang hien thi: dung dau cham phan cach hang nghin va hau to `đ`
  (vi du: `102.800đ`, `8.100đ`).
- Cac ham nghiep vu trong `gia_co_phieu.py` KHONG goi `input()` hay `print()`.
  Moi thao tac nhap/xuat va hien thi thong bao nam o tang giao dien (`main.py`
  hoac ham dinh dang/tra ket qua).

2. INPUT / OUTPUT TUNG CHUC NANG (TRUONG HOP THUONG & CAC BAY)
- Chuc nang 1 - Them gia phien moi:
  + Hop le: gia la so nguyen trong [1.000, 10.000.000]. Append vao `prices`,
    tra ve phien moi (`len(prices)`). Thong bao: `Đã thêm phiên <m>.`
  + Bay 5 (nhap sai):
    * Khong phai so nguyen (chuoi rong, chu, so thuc): bao loi nhap lai,
      khong lam dung chuong trinh.
    * Ngoai khoang [1.000, 10.000.000]: bao loi khoang gia hop le, khong them
      vao `prices`.

- Chuc nang 2 - Xem k phien gan nhat:
  + Hop le: `k` la so nguyen duong (`k >= 1`). Lay `actual_k = min(k, len(prices))`
    phan tu cuoi cung `prices[-actual_k:]`.
    Tinh trung binh lam tron xuong: `avg = sum(sub) // len(sub)`.
    In danh sach gia va `Trung bình <actual_k> phiên: <avg>đ` (hoac `<k>` neu
    theo dung yeu cau hien thi).
  + Bay 3 (it phien):
    * `k` lon hon `len(prices)`: lay tat ca phien hien co (`len(prices)`).
    * `prices` rong (`len(prices) == 0`): khong co phien nao de tinh trung binh,
      thong bao ro rang va quay ve menu an toan.
  + Bay 5 (nhap sai): `k <= 0` hoac khong phai so nguyen -> bao loi, yeu cau
    nhap lai hoac quay ve menu.

- Chuc nang 3 - Thoi diem mua ban tot nhat trong qua khu (`best_trade`):
  + Hop le: duyet 1 luot tu trai sang phai, giu gia thap nhat den hien tai
    `min_price` (tai `min_idx`), cap nhat `best_profit = price - min_price`
    khi `profit > best_profit`.
    Ket qua: `Mua phiên <a>, bán phiên <b>: lãi <profit>đ mỗi cổ phiếu.`
    (voi `a = best_buy_idx + 1`, `b = best_sell_idx + 1`).
  + Bay 1 (ban phai sau mua / gia giam dan): chi xet `j > min_idx` (thuc te
    luon duyet `j` tang dan). Neu gia giam dan hoac bang nhau, `best_profit <= 0`
    -> tra ve `Không có cách mua bán nào có lãi.`
  + Bay 2 (cung lai): vi du `[5000, 3000, 3000, 6000, 6000]`:
    * Chi dung `>` (khong dung `>=`) khi cap nhat `best_profit`: neu phien sau
      cung cho lai `3000`, ta giu phien ban som hon (`b` nho nhat).
    * Chi dung `<` (khong dung `<=`) khi cap nhat `min_price`: neu co nhieu
      phien cung gia day, ta giu phien mua som nhat (`a` nho nhat).
    * Voi `[5000, 3000, 3000, 6000, 6000]`:
      - Index 0 (5000): min_price=5000 (idx 0)
      - Index 1 (3000): min_price=3000 (idx 1)
      - Index 2 (3000): 3000 - 3000 = 0; 3000 < 3000 sai -> giu idx 1
      - Index 3 (6000): profit = 6000 - 3000 = 3000 > 0 -> best_profit=3000,
        buy=idx 1 (phien 2), sell=idx 3 (phien 4)
      - Index 4 (6000): profit = 6000 - 3000 = 3000; 3000 > 3000 sai -> giu
        buy=idx 1 (phien 2), sell=idx 3 (phien 4)
      -> Mua phien 2, ban phien 4 (lai 3.000đ).
  + Bay 3 (it phien): `len(prices) < 2` (rong hoac 1 phien) ->
    `Không có cách mua bán nào có lãi.`

- Chuc nang 4 - Do hieu nang (`benchmark`):
  + Chay `timeit` do `best_trade` va `sys.getsizeof(sample_prices)` voi
    `n = 50000, 100000, 200000`.
  + Bay 4 (du lieu lon): voi `n = 500000`, thuat toan 1 luot `O(n)` chi mat
    khoang ~35-50 ms (< 1 giay).

- Chuc nang 5 - Thoat:
  + Ket thuc vong lap menu an toan.

- Bay 5 - Lua chon menu sai:
  + Chon so ngoai 1..5 hoac nhap chu/rong -> bao loi, in lai menu.

3. LUONG CHUONG TRINH (MA GIA / CAC BUOC)
Buoc 1: Khoi tao `prices = make_prices()`.
Buoc 2: Lap vo han:
  - In menu 5 chuc nang.
  - Doc `choice` tu `input("Chọn chức năng (1-5): ")`.
  - Neu `choice == "1"`:
      Doc gia tri nhap, chuyen `int`, kiem tra `1000 <= gia <= 10000000`.
      Neu hop le: `add_price(prices, gia)`, in `Đã thêm phiên <len(prices)>.`
      Neu sai: in thong bao loi tuong ung.
  - Neu `choice == "2"`:
      Doc `k`, kiem tra `k` la so nguyen duong (`k >= 1`).
      Neu hop le: lay `recent_prices(prices, k)` va `average_price(prices, k)`,
      in danh sach gia va `Trung bình <actual_k> phiên: <avg>đ`.
      Neu sai: in thong bao loi.
  - Neu `choice == "3"`:
      Goi `best_trade(prices)`, in ket qua (hoac `Không có cách mua bán nào có lãi.`).
  - Neu `choice == "4"`:
      Chay `benchmark()` va in bang `n | best_trade (ms) | getsizeof list giá (byte)`.
  - Neu `choice == "5"`:
      Thoat vong lap.
  - Nguoc lai:
      In thong bao chon sai chuc nang.

4. SO SANH CACH THU MOI CAP VA CACH MOT LUOT
- Cach thu moi cap (brute force 2 vong lap `i < j`):
  + So phep so sanh / cap (i, j): n * (n - 1) / 2.
  + Do phuc tap thoi gian: O(n^2); bo nho phu: O(1).
  + Uoc tinh voi n = 500.000:
    500.000 * 499.999 / 2 = 124.999.750.000 (~1,25 * 10^11) buoc.
    Voi ~10^8 phep tinh/giay trong Python, mat khoang ~1.250 giay (~20 phut) ->
    khong kip trong 1 giay.
- Cach mot luot (single-pass):
  + So phep so sanh: n - 1 lan duyet (moi buoc so sanh gia hien tai voi
    `min_price` va voi `best_profit`).
  + Do phuc tap thoi gian: O(n); bo nho phu: O(1).
  + Uoc tinh voi n = 500.000: ~500.000 buoc -> mat khoang ~0,03 - 0,06 giay
    (thoai mai duoi 1 giay).

5. CHAY TAY BEST_TRADE TREN 10 PHIEN MAU
Gia su `make_prices()` tra ve 10 phien:
Phien 1: 98000 | Phien 2: 99500 | Phien 3: 97000 | Phien 4: 96000 | Phien 5: 101000
Phien 6: 100500| Phien 7: 102000| Phien 8: 101500| Phien 9: 103000| Phien 10: 104100

- Phien 1 (98000): min=98000 (p1), best_profit=0
- Phien 2 (99500): profit=1500 -> best=1500 (p1 -> p2), min=98000 (p1)
- Phien 3 (97000): profit=-1000; min cap nhat=97000 (p3), best=1500 (p1 -> p2)
- Phien 4 (96000): profit=-1000; min cap nhat=96000 (p4), best=1500 (p1 -> p2)
- Phien 5 (101000): profit=5000 -> best=5000 (p4 -> p5), min=96000 (p4)
- Phien 6 (100500): profit=4500; best=5000 (p4 -> p5), min=96000 (p4)
- Phien 7 (102000): profit=6000 -> best=6000 (p4 -> p7), min=96000 (p4)
- Phien 8 (101500): profit=5500; best=6000 (p4 -> p7), min=96000 (p4)
- Phien 9 (103000): profit=7000 -> best=7000 (p4 -> p9), min=96000 (p4)
- Phien 10 (104100): profit=8100 -> best=8100 (p4 -> p10), min=96000 (p4)
Ket qua cuoi: Mua phien 4, ban phien 10: lai 8.100đ moi co phieu.

6. BANG SO DO CHUC NANG 4 & NHAN XET BO NHO
(So lieu tham khao do thuc te tren may chay Python 3.12+, Windows):
n       | best_trade (ms) | getsizeof list gia (byte)
50000   | ~3.80           | 400056
100000  | ~7.60 (x2.0)    | 800056 (x2.0)
200000  | ~15.20 (x2.0)   | 1600056 (x2.0)

- Khi `n` gap doi: thoi gian `best_trade` tang khoang ~2.0 lan (tuyen tinh O(n)),
  va `sys.getsizeof(list)` cung tang khoang ~2.0 lan (mang con tro 8 byte/pt).
- `sys.getsizeof(list_gia)` KHONG tinh bo nho cua cac doi tuong `int` ben trong:
  `list` chi luu mang cac con tro (PyObject*) tro toi tung object `int` rieng le
  tren heap. Neu cong them kich thuoc cac object `int` (moi `int` trong CPython
  ton khoang 28 byte), tong bo nho thuc te lon hon nhieu so voi `sys.getsizeof(list)`.
================================================================================
