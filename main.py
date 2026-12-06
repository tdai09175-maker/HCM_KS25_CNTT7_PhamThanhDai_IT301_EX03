"""Chương trình menu dòng lệnh đơn thuốc online Pharmacity. Chạy: python main.py"""
from don_thuoc import make_orders, money, add_order, cancel_order, drop_cancelled, merge_duplicates, reverse_in_place


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====")
    print("1. Xem danh sách đơn")
    print("2. Nhận đơn")
    print("3. Hủy đơn")
    print("4. Dọn danh sách")
    print("5. Thoát")


def show_orders(orders):
    """Chức năng 1: "<i>. <mã> | <trạng thái> | <tiền>" từng đơn, rồi "Tổng: <n> đơn"; rỗng in "Chưa có đơn nào."."""
    print('Danh sách đơn:')
    if not orders:
        print("Chưa có đơn nào.")
    else:
        for i in range(0,len(orders)):
            print(f'{i+1}.{orders[i][0]}.{orders[i][1]}.{money(orders[i][2])}')

def add_bill(orders):
    code_order = input('Bạn hãy nhập mã đơn muốn thêm:').strip().upper()
    money = int(input('Bạn hãy nhập số tiền:'))

    new_bill = add_order(orders,code_order,money)

    return new_bill

def cancel_bill(orders):
    code_cancel = input('Hãy nhập đơn hàng cần hủy:').strip().upper()
    delete = cancel_order(orders,code_cancel)

    return delete



def clean_menu(orders):
    """Chức năng 4, menu phụ."""
    choice = input(
        '1 bỏ đơn hủy, 2 gộp đơn trùng liền nhau, 3 đảo thứ tự (mới nhất lên đầu): '
    ).strip()

    if choice == '1':
        k = drop_cancelled(orders)
        print(f"Đã bỏ {k} đơn hủy. Còn {len(orders)} đơn.")

    elif choice == '2':
        k = merge_duplicates(orders)
        print(f"Đã gộp {k} đơn trùng. Còn {len(orders)} đơn.")

    elif choice == '3':
        reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")

    else:
        print("Lựa chọn không hợp lệ.")

orders = make_orders()
def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    
    while True:
        show_menu()
        choice =  input('Bạn hãy nhập sự lựa chọn:')
        
        match choice:
            case '1':
                show_orders(orders)
            case '2':
                add_bill(orders)
            case '3':
                cancel_bill(orders)
            case '4':
                clean_menu(orders)

            case '5':
                print("Đã thoát chương trình.")
                break
            case _:
                print('Vui lòng nhập đúng')


if __name__ == "__main__":
    main()
