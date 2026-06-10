def show_inventory(inventory_list):
    """Hiển thị toàn bộ danh sách hàng hóa trong kho dưới dạng bảng căn lề."""
    if len(inventory_list) == 0:
        print("Kho hàng hiện đang trống!")
        return

    print("--- DANH SÁCH HÀNG TỒN KHO ---")
    print(f"{'ID':<10} | {'Tên hàng hóa':<20} | {'Số lượng tồn'}")
    for item in inventory_list:
        print(f"{item['id']:<10} | {item['name']:<20} | {item['quantity']}")

def add_item(inventory_list):
    """Thêm một mặt hàng mới vào kho, bao gồm vòng lặp kiểm tra tính hợp lệ của dữ liệu."""
    print("--- NHẬP HÀNG HÓA MỚI ---")
    
    while True:
        item_id = input("Nhập mã hàng hóa (ID): ").strip().upper()
        if len(item_id) > 0:
            break
        print("Mã hàng hóa không được để trống! Nhập lại:")

    while True:
        name = input("Nhập tên hàng hóa: ").strip().title()
        if len(name) > 0:
            break
        print("Tên hàng hóa không được để trống! Nhập lại:")

    while True:
        qty_input = input("Nhập số lượng tồn kho: ").strip()
        if qty_input.isdigit() and int(qty_input) > 0:
            quantity = int(qty_input)
            break
        print("Số lượng phải lớn hơn 0! Nhập lại:")

    inventory_list.append({'id': item_id, 'name': name, 'quantity': quantity})
    print("Thêm hàng hóa vào kho thành công!")

def update_quantity(inventory_list):
    """Cập nhật số lượng cho mặt hàng đã tồn tại dựa trên mã ID."""
    print("--- CẬP NHẬT SỐ LƯỢNG TỒN KHO ---")
    item_id = input("Nhập mã hàng hóa cần sửa: ").strip().upper()

    found_item = None
    for item in inventory_list:
        if item['id'].upper() == item_id:
            found_item = item
            break

    if not found_item:
        print(f"Không tìm thấy hàng hóa có mã {item_id}!")
        return

    print(f"Tìm thấy hàng hóa: {found_item['name']} (Số lượng hiện tại: {found_item['quantity']})")
    
    while True:
        qty_input = input("Nhập số lượng mới: ").strip()
        if qty_input.isdigit() and int(qty_input) > 0:
            found_item['quantity'] = int(qty_input)
            print("Cập nhật số lượng thành công!")
            break
        print("Số lượng phải lớn hơn 0! Nhập lại:")

def main():
    """Hàm điều khiển trung tâm, sử dụng match-case thay thế cho if-elif để rẽ nhánh menu."""
    inventory = [
        {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
        {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
    ]

    while True:
        print("\nQUẢN LÝ KHO HÀNG - GROCERY STORE")
        print("1. Xem danh sách hàng tồn kho")
        print("2. Nhập thêm hàng hóa mới")
        print("3. Cập nhật số lượng tồn kho theo ID")
        print("4. Thoát chương trình")
        print("===================================")
        
        choice = input("Mời bạn chọn chức năng (1-4): ").strip()

        match choice:
            case "1":
                show_inventory(inventory)
            case "2":
                add_item(inventory)
            case "3":
                update_quantity(inventory)
            case "4":
                print("Cảm ơn bạn đã sử dụng phần mềm! [Chương trình kết thúc]")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng thử lại!")

if __name__ == "__main__":
    main()