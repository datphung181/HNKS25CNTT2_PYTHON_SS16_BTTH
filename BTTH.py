blood_inventory = [
    "BL001-Nguyen Van A-O+-250-31/12/2026",
    "BL002-Tran Thi B-A--350-15/11/2026",
    "BL003-Le Van C-AB+-250-20/10/2026"
]


def display_inventory(inventory):
    print("\n--- DANH SÁCH KHO MÁU ---")

    if not inventory:
        print("Kho máu hiện chưa có túi máu nào.")
        return

    total_volume = 0

    print(f"{'Mã Túi':<8} | {'Người Hiến':<20} | {'Nhóm Máu':<10} | {'Thể Tích':<10} | {'Ngày Hết Hạn'}")
    print("-" * 75)

    for bag in inventory:
        data = bag.rsplit("-", 4)

        bag_id = data[0]
        donor = data[1]
        blood_type = data[2]
        volume = int(data[3])
        expiry = data[4]

        total_volume += volume

        print(
            f"{bag_id:<8} | "
            f"{donor:<20} | "
            f"{blood_type:<10} | "
            f"{str(volume) + ' ml':<10} | "
            f"{expiry}"
        )

    print("-" * 75)
    print(f"Tổng thể tích máu trong kho: {total_volume} ml.")


def add_blood_bag(inventory):
    print("\n--- NHẬP TÚI MÁU MỚI ---")

    bag_id = input("Nhập mã túi máu mới: ").strip().upper()

    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for bag in inventory:
        if bag.startswith(bag_id + "-"):
            print(f"\nLỗi: Mã túi máu {bag_id} đã tồn tại! Vui lòng nhập mã khác.")
            return

    donor = input("Nhập tên người hiến: ").strip().title()

    if not donor:
        print("\nLỗi: Tên người hiến không được để trống!")
        return

    blood_type = input("Nhập nhóm máu: ").strip().upper()

    volume = input("Nhập thể tích (ml): ").strip()

    if not volume.isdigit() or int(volume) <= 0:
        print("\nLỗi: Thể tích phải là số nguyên lớn hơn 0!")
        return

    expiry = input("Nhập ngày hết hạn (DD/MM/YYYY): ").strip()

    record = "-".join([
        bag_id,
        donor,
        blood_type,
        volume,
        expiry
    ])

    inventory.append(record)

    print(f"\nThành công: Đã nhập túi máu {bag_id} vào kho!")
    print("\nSau khi chuẩn hóa, dữ liệu được lưu vào list là:")
    print(record)


def update_expiry(inventory):
    print("\n--- GIA HẠN / SỬA NGÀY HẾT HẠN ---")

    bag_id = input("Nhập mã túi máu cần cập nhật: ").strip().upper()

    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for index, bag in enumerate(inventory):
        data = bag.rsplit("-", 4)

        if data[0] == bag_id:
            new_expiry = input("Nhập ngày hết hạn mới: ").strip()

            data[4] = new_expiry

            inventory[index] = "-".join(data)

            print(f"\nThành công: Đã cập nhật ngày hết hạn cho túi máu {bag_id}!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


def remove_blood_bag(inventory):
    print("\n--- XUẤT / HỦY TÚI MÁU ---")

    bag_id = input("Nhập mã túi máu cần xuất/hủy: ").strip().upper()

    if not bag_id:
        print("\nLỗi: Mã túi máu không được để trống!")
        return

    for index, bag in enumerate(inventory):
        data = bag.rsplit("-", 4)

        if data[0] == bag_id:
            inventory.pop(index)

            print(f"\nThành công: Đã xuất túi máu {bag_id} khỏi kho!")
            return

    print(f"\nLỗi: Không tìm thấy túi máu {bag_id} trong kho!")


while True:
    print("""
=== HỆ THỐNG QUẢN LÝ KHO MÁU RIKKEI ===
1. Xem danh sách túi máu trong kho
2. Nhập túi máu mới
3. Gia hạn / Sửa ngày hết hạn
4. Xuất / Hủy túi máu
5. Thoát chương trình
========================================
""")

    choice = input("Chọn chức năng (1-5): ").strip()

    match choice:

        case "1":
            display_inventory(blood_inventory)

        case "2":
            add_blood_bag(blood_inventory)

        case "3":
            update_expiry(blood_inventory)

        case "4":
            remove_blood_bag(blood_inventory)

        case "5":
            print("Cảm ơn bác sĩ đã sử dụng hệ thống. Hẹn gặp lại!")
            break

        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-5!")