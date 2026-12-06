"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def add_order(orders, code, amount_text:int):
    """Thêm đơn mới trạng thái "MOI" vào cuối. Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    try:
        if not code.startswith('PC'):
            print('Hãy nhập đúng định dạng mã')
            return
        if len(code[2:])!=4 or not code[2:].isdigit():
            print('Hãy nhập đúng số')
            return
        if amount_text < 0:
            print('Số tiền không được âm')
            return
        else:
            new_order=[
                code,'MOI',amount_text
            ]

            orders.append(new_order)
            print('Thêm thành công')

            return new_order
    
    except ValueError:
        print('Sai kiểu dữ liệu')
  


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    flag=False
    count =0
    if not orders:
        print('Không có đơn nào')
    for i in range(0,len(orders)):
        if code == orders[i][0] and orders[i][1] == 'MOI':
            orders[i][1] = 'HUY'
            flag = True
            count +=1

    print(f'Đã hủy {count} đơn')       
            
    
    if not flag:
        print('Không tìm thấy')


def compact(orders):
    """Dồn các đơn MOI lên đầu, giữ nguyên thứ tự giữa chúng; HUY về cuối.
    Tại chỗ, một lượt. Trả về (số đơn MOI, số lần gán)."""
    
    write = 0
    assign_count = 0
    moi_count = 0

    # Dồn đơn MOI lên trước
    for i in range(0, len(orders)):
        if orders[i][1] == "MOI":
            if write != i:
                orders[write] = orders[i]
                assign_count += 1

            write += 1
            moi_count += 1

    # Dồn đơn HUY về sau
    for i in range(0, len(orders)):
        if orders[i][1] == "HUY":
            if write != i:
                orders[write] = orders[i]
                assign_count += 1

            write += 1

    return (moi_count, assign_count)


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ)."""
    count = 0
    write = 0

    for i in range(0, len(orders)):
        if orders[i][1] != "HUY":
            orders[write] = orders[i]
            write += 1
        else:
            count += 1

    del orders[write:]

    return count


def merge_duplicates(orders):
    """Gộp các đơn trùng liền nhau, giữ đơn đầu tiên."""
    if not orders:
        return 0

    count = 0
    write = 1

    for i in range(1, len(orders)):
        if orders[i][0] != orders[write - 1][0]:
            orders[write] = orders[i]
            write += 1
        else:
            count += 1

    del orders[write:]

    return count


def reverse_in_place(orders):
    """Đảo thứ tự danh sách tại chỗ."""
    left = 0
    right = len(orders) - 1

    while left < right:
        temp = orders[left]
        orders[left] = orders[right]
        orders[right] = temp

        left += 1
        right -= 1