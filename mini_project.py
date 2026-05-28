
# PHẦN I: KHỞI TẠO HỆ THỐNG
laptop_quantity = 0
phone_quantity = 0
tablet_quantity = 0

LOW_STOCK_THRESHOLD = 10

# PHẦN II: VÒNG LẶP MENU CHÍNH

while True:
    print("--- MENU ---")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    print("-----------")

    menu_choice = int(input("Nhập lựa chọn (1-5): "))

    match menu_choice:

    # CHỨC NĂNG 1: Xem báo cáo tồn kho
        case 1:
            print("\n--- BÁO CÁO TỒN KHO ---")

            laptop_chart = ""
            for i in range(laptop_quantity):
                laptop_chart = laptop_chart + "*"
            print(f"  Laptop        ({laptop_quantity:>3}): {laptop_chart}")

            phone_chart = ""
            for i in range(phone_quantity):
                phone_chart = phone_chart + "*"
            print(f"  Điện thoại    ({phone_quantity:>3}): {phone_chart}")

            tablet_chart = ""
            for i in range(tablet_quantity):
                tablet_chart = tablet_chart + "*"
            print(f"  Máy tính bảng ({tablet_quantity:>3}): {tablet_chart}")

        # CHỨC NĂNG 2: Nhập kho

        case 2:
            print("\n--- NHẬP KHO ---")
            print("Chọn mặt hàng:")
            print("1. Laptop")
            print("2. Điện thoại (Phone)")
            print("3. Máy tính bảng (Tablet)")

            product_choice = int(input("Nhập lựa chọn (1-3): "))

            # Phần IV: Vòng lặp while lồng kiểm tra số âm
            while True:
                import_quantity = int(input("Nhập số lượng cần thêm: "))
                if import_quantity < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                else:
                    break

            match product_choice:
                case 1:
                    laptop_quantity = laptop_quantity + import_quantity
                    print(f"Đã nhập {import_quantity} Laptop. Tồn kho hiện tại: {laptop_quantity}")
                case 2:
                    phone_quantity = phone_quantity + import_quantity
                    print(f"Đã nhập {import_quantity} Điện thoại. Tồn kho hiện tại: {phone_quantity}")
                case 3:
                    tablet_quantity = tablet_quantity + import_quantity
                    print(f"Đã nhập {import_quantity} Máy tính bảng. Tồn kho hiện tại: {tablet_quantity}")
                case _:
                    print("Lựa chọn mặt hàng không hợp lệ!")

        # CHỨC NĂNG 3: Xuất kho

        case 3:
            print("\n--- XUẤT KHO ---")
            print("Chọn mặt hàng:")
            print("1. Laptop")
            print("2. Điện thoại (Phone)")
            print("3. Máy tính bảng (Tablet)")

            product_choice = int(input("Nhập lựa chọn (1-3): "))

            # Phần IV: Vòng lặp while lồng kiểm tra số âm
            while True:
                export_quantity = int(input("  Nhập số lượng cần xuất: "))
                if export_quantity < 0:
                    print("Số lượng không hợp lệ, vui lòng nhập lại!")
                else:
                    break

            match product_choice:
                case 1:
                    if export_quantity > laptop_quantity:
                        print(f"Không đủ hàng! Tồn kho Laptop chỉ còn {laptop_quantity}.")
                    else:
                        laptop_quantity = laptop_quantity - export_quantity
                        print(f"Đã xuất {export_quantity} Laptop. Tồn kho còn lại: {laptop_quantity}")

                case 2:
                    if export_quantity > phone_quantity:
                        print(f"Không đủ hàng! Tồn kho Điện thoại chỉ còn {phone_quantity}.")
                    else:
                        phone_quantity = phone_quantity - export_quantity
                        print(f"Đã xuất {export_quantity} Điện thoại. Tồn kho còn lại: {phone_quantity}")

                case 3:
                    if export_quantity > tablet_quantity:
                        print(f"Không đủ hàng! Tồn kho Tablet chỉ còn {tablet_quantity}.")
                    else:
                        tablet_quantity = tablet_quantity - export_quantity
                        print(f"Đã xuất {export_quantity} Máy tính bảng. Tồn kho còn lại: {tablet_quantity}")

                case _:
                    print("Lựa chọn mặt hàng không hợp lệ!")

        # CHỨC NĂNG 4: Cảnh báo tồn kho thấp
        
        case 4:
            print("\n--- CẢNH BÁO TỒN KHO THẤP (Ngưỡng < 10) ---")

            has_warning = False

            if laptop_quantity < LOW_STOCK_THRESHOLD:
                print(f"  [CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop_quantity} sản phẩm)")
                has_warning = True

            if phone_quantity < LOW_STOCK_THRESHOLD:
                print(f"  [CẢNH BÁO] Mặt hàng Điện thoại sắp hết (Chỉ còn {phone_quantity} sản phẩm)")
                has_warning = True

            if tablet_quantity < LOW_STOCK_THRESHOLD:
                print(f"  [CẢNH BÁO] Mặt hàng Máy tính bảng sắp hết (Chỉ còn {tablet_quantity} sản phẩm)")
                has_warning = True

            if has_warning == False:
                print("  ✓ Tất cả mặt hàng đều đủ hàng tồn kho.")

        # CHỨC NĂNG 5: Thoát
        case 5:
            print("\nCảm ơn bạn đã sử dụng hệ thống. Tạm biệt!\n")
            break

        # Lựa chọn không hợp lệ
        case _:
            print("Lựa chọn không hợp lệ! Vui lòng nhập số từ 1 đến 5.")