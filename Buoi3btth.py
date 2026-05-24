"""
 Input / Output

Input:
- Lựa chọn menu
- Mã đơn hàng mới
- Mã đơn hàng cần xóa

Kiểu dữ liệu:
- str

Output:
- Danh sách đơn hàng
- Thông báo thêm đơn thành công
- Thông báo xóa đơn thành công
- Thông báo lỗi nếu không tìm thấy đơn hàng
- Thông báo lỗi nếu nhập sai menu



 Giải pháp

- Dùng list để lưu danh sách đơn hàng.
- Dùng while True để hiển thị menu liên tục.
- Dùng if/elif/else để xử lý chức năng.
- Dùng:
    + strip() để xóa khoảng trắng
    + upper() để chuyển thành chữ hoa
    + append() để thêm đơn hàng
    + remove() để xóa đơn hàng
- Kiểm tra:
    + Danh sách rỗng
    + Đơn hàng có tồn tại hay không
    + Menu nhập hợp lệ hay không

"""
order_list = ["GE001", "GE002", "GE003"]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Thêm đơn hàng mới")
    print("3. Xóa đơn hàng theo mã")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn: ")

    if choice == "1":

        if len(order_list) == 0:
            print("Danh sách đơn hàng hiện đang trống.")

        else:
            print("Danh sách đơn hàng hiện tại:")

            for index in range(len(order_list)):
                print(f"{index + 1}. {order_list[index]}")

    elif choice == "2":
        new_order = input("Nhập mã đơn hàng mới: ").strip().upper()
        order_list.append(new_order)
        print("Thêm đơn hàng thành công!")

    elif choice == "3":
        delete_order = input("Nhập mã đơn hàng cần xóa: ").strip().upper()

        if delete_order in order_list:
            order_list.remove(delete_order)
            print("Xóa đơn hàng thành công!")

        else:
            print("Không tìm thấy mã đơn hàng cần xóa!")
            
    elif choice == "4":
        print("Thoát chương trình.")
        break
    
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")