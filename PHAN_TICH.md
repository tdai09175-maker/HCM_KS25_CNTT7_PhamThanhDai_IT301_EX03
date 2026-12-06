# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Bỏ đơn hủy (`drop_cancelled`) | Danh sách đơn `list[list]` gồm mã đơn, trạng thái, số tiền | In số đơn hủy đã bỏ và số đơn còn lại | Danh sách rỗng không có đơn để bỏ |
| Gộp đơn trùng (`merge_duplicates`) | Danh sách đơn `list[list]` | Giữ lại đơn đầu của nhóm trùng, trả về số đơn đã gộp | Danh sách rỗng hoặc không có đơn trùng |
| Đảo danh sách (`reverse_in_place`) | Danh sách đơn `list[list]` | Đảo thứ tự đơn trong chính danh sách | Danh sách rỗng không có gì để đảo |
| Dồn đơn (`compact`) | Danh sách đơn `list[list]` | Dồn đơn trạng thái "MOI" lên đầu, "HUY" xuống cuối | Không có |

## 2. Luồng chương trình

1. Chương trình tạo danh sách đơn ban đầu bằng `make_orders()`.
2. Người dùng chọn chức năng trong menu.
3. Nếu chọn dọn danh sách:
   - Chọn 1: duyệt danh sách, bỏ các đơn có trạng thái "HUY" bằng cách dồn phần tử hợp lệ lên đầu rồi cắt phần dư.
   - Chọn 2: duyệt các nhóm đơn liền nhau có cùng mã, giữ lại đơn đầu tiên.
   - Chọn 3: dùng hai chỉ số trái và phải để đổi vị trí phần tử cho đến khi gặp nhau.
4. Các thao tác đều sửa trực tiếp danh sách ban đầu, không tạo danh sách mới.
5. In kết quả sau khi dọn.

## 3. Chạy tay compact

Danh sách ban đầu:

| Chỉ số đọc | Chỉ số ghi | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| 0 | 0 | PC1001, PC1002, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 0 |
| 1 | 1 | PC1001, PC1003, PC1003, PC1004, PC1005, PC1005, PC1005, PC1006 | 1 |
| 2 | 2 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006 | 1 |
| 3 | 3 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006 | 1 |
| 4 | 4 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006 | 1 |
| 5 | 5 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006 | 1 |
| 6 | 6 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006 | 1 |
| 7 | 7 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006 | 1 |
| 8 | 7 | PC1001, PC1003, PC1003, PC1005, PC1005, PC1005, PC1006 | 1 |

Kết quả: các đơn "MOI" được đưa lên đầu, giữ nguyên thứ tự ban đầu.

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| remove trong vòng lặp | Mỗi lần xóa phải dịch các phần tử phía sau sang trái, nếu xóa nhiều phần tử có thể dịch nhiều lần | O(n²) |
| Dồn tại chỗ | Mỗi phần tử chỉ được duyệt và gán tối đa một lần | O(n) |
