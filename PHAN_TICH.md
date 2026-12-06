# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output của từng chức năng

### Xem danh sách đơn
- **Input:** danh sách `orders`.
- **Output hợp lệ:** mỗi dòng theo dạng `"<i>. <mã> | <trạng thái> | <tiền>"`, sau đó `Tổng: <n> đơn`.
- **Danh sách rỗng:** `Chưa có đơn nào.`.

### Nhận đơn
- **Input:** mã đơn dạng chuỗi và số tiền dạng chuỗi/số.
- **Mã hợp lệ:** mã bắt đầu bằng `PC` và có đúng 4 chữ số, ví dụ `PC1007`.
- **Số tiền hợp lệ:** số nguyên dương.
- **Output:** thêm `[mã, "MOI", số tiền]` vào cuối; in `Thêm thành công`.
- **Mã sai:** `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`.
- **Số tiền sai:** `Lỗi: Số tiền phải là số nguyên dương`.

### Hủy đơn
- **Input:** mã đơn.
- **Output:** đổi mọi đơn đang `"MOI"` có mã trùng sang `"HUY"`; in `Đã hủy <k> đơn.`.
- **Không có đơn đang chờ:** ném `ValueError("Không có đơn <MÃ> đang chờ")`, CLI in `Lỗi: ...`.

### Bỏ đơn hủy
- **Input:** danh sách đơn.
- **Output:** xóa mọi phần tử `"HUY"` tại chỗ, giữ thứ tự phần tử còn lại; trả về số đơn đã bỏ.
- **Danh sách rỗng hoặc không có đơn hủy:** trả về `0`, danh sách không đổi.

### Gộp đơn trùng liền nhau
- **Input:** danh sách đơn.
- **Output:** giữ đơn đầu mỗi nhóm có cùng mã liền nhau, trả về số đơn đã gộp.
- **Ví dụ:** `A, A, B, B, A` không gộp nhóm `A` đầu với nhóm `A` cuối.
- **Danh sách rỗng:** trả về `0`.

### Đảo thứ tự
- **Input:** danh sách đơn.
- **Output:** đổi chỗ hai đầu danh sách tới khi gặp nhau, sửa trực tiếp và không tạo bản sao đảo.
- **Danh sách rỗng hoặc một đơn:** không thay đổi danh sách.

### Compact - dồn đơn MOI
- **Input:** danh sách đơn.
- **Output:** dồn đơn `"MOI"` lên đầu, giữ thứ tự tương đối của các đơn `"MOI"`, dồn `"HUY"` xuống cuối.
- **Trả về:** `(số đơn MOI, số lần gán)`.
- **Danh sách rỗng:** `(0, 0)`.

## 2. Luồng chương trình và mã giả

```text
BAT_DAU
  orders <- bản sao dữ liệu SAMPLE
  LAP_LAI:
    in menu chính
    choice <- nhập lựa chọn
    neu choice == 1:
      hien_thi_danh_sach(orders)
    neu choice == 2:
      nhận mã và số tiền
      thử add_order(orders, mã, số tiền)
      bắt ValueError và in "Lỗi: <thông báo>"
    neu choice == 3:
      nhận mã
      thử cancel_order(orders, mã)
      bắt ValueError và in "Lỗi: <thông báo>"
    neu choice == 4:
      input thao tác 1/2/3
    neu choice == 5:
      in thong bao thoat và kết thúc
    neu khac:
      in lựa chọn chính không hợp lệ
  LAP_DEN_KHI_CHON_5
KET_THUC
```

## 3. Chạy tay compact trên 9 đơn mẫu

Danh sách đọc ban đầu:

```text
index: 0      1      2      3      4      5      6      7      8
code:  PC1001 PC1002 PC1003 PC1003 PC1004 PC1005 PC1005 PC1005 PC1006
state: MOI    HUY    MOI    MOI    HUY    MOI    MOI    MOI    MOI
```

Thuật toán dùng `read` duyệt từ trái sang phải và `write` là vị trí ghi đơn MOI kế tiếp.

| read | write trước đọc | Trạng thái | write sau khi duyệt | Danh sách mã sau bước | Gán |
|---:|---:|---|---:|---|---:|
| 0 | 0 | PC1001 MOI | 1 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 | 1 | PC1002 HUY | 1 | không đổi | 0 |
| 2 | 1 | PC1003 MOI | 2 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 1 |
| 3 | 2 | PC1003 MOI | 3 | PC1001, PC1003, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 4 | 3 | PC1004 HUY | 3 | không đổi | 0 |
| 5 | 3 | PC1005 MOI | 4 | PC1001, PC1003, PC1003, PC1005, PC1004, PC1005, PC1005, PC1005, PC1006 | 1 |
| 6 | 4 | PC1005 MOI | 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1004, PC1005, PC1005, PC1006 | 1 |
| 7 | 5 | PC1005 MOI | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1004, PC1005, PC1006 | 1 |
| 8 | 6 | PC1006 MOI | 7 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006, PC1005, PC1004 | 1 |

Kết quả cuối:

```text
PC1001(MOI), PC1003(MOI), PC1003(MOI), PC1005(MOI),
PC1005(MOI), PC1005(MOI), PC1006(MOI), PC1005(HUY), PC1004(HUY)
```

Trên bảng chạy tay mẫu thực tế, hai phần HUY được đổi chỗ trong quá trình hoán đổi. Kết quả đúng yêu cầu là hai đơn HUY ở cuối; thứ tự giữa đơn HUY không bắt buộc. Số đơn MOI là `7`, số lần gán qua hoán đổi là `5`.

## 4. So sánh remove trong vòng lặp và dồn tại chỗ

Giả sử danh sách có `n` phần tử và có `k` phần tử hủy.

| Cách thực hiện | Đặc điểm | Big-O |
|---|---|---|
| Gọi `remove()` khi gặp đơn Hủy trong vòng lặp | Mỗi lần xóa dịch tất cả phần tử phía sau sang trái | Trung bình O(nk), trường hợp xấu O(n²) |
| Dồn bằng một chỉ số ghi `write` và xóa phần đuôi bằng `del orders[write:]` | Duyệt một lần, gán phần tử hợp lệ vào trước; cắt phần dư một lần | O(n) |

Hàm `drop_cancelled()` duyệt toàn danh sách một lần. Chỉ số `write` luôn chỉ vị trí thích hợp tiếp theo.
Mỗi phần tử hủy được đếm; phần tử còn lại được ghi sang trái hoặc giữ nguyên. Câu lệnh
`del orders[write:]` chỉ thay đổi độ dài danh sách một lần và loại phần dư phía sau;
do đó không tạo n lần dịch như `remove()` trong vòng lặp.

## 5. Độ phức tạp các hàm

| Hàm | Thời gian | Bộ nhớ ngoài |
|---|---|---|
| `make_orders()` | O(n) | O(n) |
| `add_order()` | O(1) thêm cuối bằng `append()` | O(1) |
| `cancel_order()` | O(n) | O(1) |
| `compact()` | O(n) | O(1) |
| `drop_cancelled()` | O(n) | O(1) |
| `merge_duplicates()` | O(n) | O(1) |
| `reverse_in_place()` | O(n) | O(1) |
