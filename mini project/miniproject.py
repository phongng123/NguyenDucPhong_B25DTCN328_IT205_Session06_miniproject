laptop = 0
phone = 0
tablet = 0

# hàm nhập số lượng hợp lệ
def nhap_so_luong(): # def dùng để định nghĩa hàm
    while True: # vòng lặp vô hạn đến khi gặp break
        so_luong = int(input('Nhập số lượng: '))

        if so_luong < 0:
            print("Số lượng không hợp lệ, vui lòng nhập lại!")
            continue # quay lại nhập

        return so_luong # trả về kết quả

while True:
    print("\n* * * * * * * Menu * * * * * * *")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo tồn kho thấp")
    print("5. Thoát")
    print("* * * * * * * * * * * * * * * * *")

    choice = input("\nChọn chức năng: ")

    if choice == "1":

        print("\n===== BÁO CÁO TỒN KHO =====")

        print(f"Laptop: {laptop}")
        print(f"Phone: {phone}")
        print(f"Tablet: {tablet}")

        print("\n===== BIỂU ĐỒ TỒN KHO =====")

        laptop_stars = ""
        for i in range(laptop):
            laptop_stars += "*"

        phone_stars = ""
        for i in range(phone):
            phone_stars += "*"

        tablet_stars = ""
        for i in range(tablet):
            tablet_stars += "*"

        print(f"Laptop ({laptop}): {laptop_stars}")
        print(f"Phone ({phone}): {phone_stars}")
        print(f"Tablet ({tablet}): {tablet_stars}")


    elif choice == "2":

        print("\n--- NHẬP KHO ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn sản phẩm: ")

        so_luong = nhap_so_luong()

        if product == "1":
            laptop += so_luong
            print("Nhập Laptop thành công!")

        elif product == "2":
            phone += so_luong
            print("Nhập Phone thành công!")

        elif product == "3":
            tablet += so_luong
            print("Nhập Tablet thành công!")

        else:
            print("Sản phẩm không hợp lệ!")

    elif choice == "3":

        print("\n--- XUẤT KHO ---")
        print("1. Laptop")
        print("2. Phone")
        print("3. Tablet")

        product = input("Chọn sản phẩm: ")

        so_luong = nhap_so_luong()

        if product == "1":

            if so_luong > laptop:
                print("Không đủ hàng!")
            else:
                laptop -= so_luong
                print("Xuất Laptop thành công!")

        elif product == "2":

            if so_luong > phone:
                print("Không đủ hàng!")
            else:
                phone -= so_luong
                print("Xuất Phone thành công!")

        elif product == "3":

            if so_luong > tablet:
                print("Không đủ hàng!")
            else:
                tablet -= so_luong
                print("Xuất Tablet thành công!")

        else:
            print("Sản phẩm không hợp lệ!")

    elif choice == "4":

        print("\n===== CẢNH BÁO TỒN KHO =====")

        if laptop < 10:
            print(f"[CẢNH BÁO] Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")

        if phone < 10:
            print(f"[CẢNH BÁO] Phone sắp hết (Chỉ còn {phone} sản phẩm)")

        if tablet < 10:
            print(f"[CẢNH BÁO] Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")

    elif choice == "5":

        print("Đã thoát chương trình!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại!")