# input: lựa chọn menu 1-5 kiểu str, Tên shop, tên sản phẩm, mô tả, danh mục, từ khóa đều là kiểu str
# ouput: bảng thống kê, tên shop đã chuẩn hóa, thông báo hợp lệ, không hợp lệ, mô tả sau thay thế, số lần xuất hiện, thông báo thoát


# Đề xuất giải pháp
# Các phương thức xử lý chuỗi sử dụng
# strip() để xóa khoảng trắng đầu cuối
# title() để viết hoa chữ cái đầu
# lower() để chuyển chữ thường
# upper() để chuyển chữ hoa
# split() để tách chuỗi
# replace()	để thay thế chuỗi
# count() để đếm số lần xuất hiện
# startswith() để kiểm tra bắt đầu bằng ký tự
# isalnum()	để kiểm tra ký tự chữ/số

# luồng, các bước kèm code lun
# Khởi tạo các biến ban đầu để có thể hiện thông báo rỗng nếu chưa có dữ liệu
shop_name = ""
description = ""
discount_codes = []

# while True để lập đến khi nào nhập đúng lựa chọn 1-5
while True:
    print('''
\n+==========================================================+
|         HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPPEE       |
+==========================================================+
|  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê        |
|  2. Chuẩn hóa tên shop                                   |
|  3. Kiểm tra mã giảm giá hợp lệ                          |
|  4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm    |
|  5. Thoát chương trình                                   |
+==========================================================+''')
    choice = input("Mời bạn chọn chức năng (1-5): ").strip()

    match choice:
        case "1":
            while True:   # dùng để lặp đến khi nào nhập đúng tên shop
                shop_name = input("Nhập tên shop: ").strip()

                if shop_name == "":   # ktra rỗng, rỗng thì in thông báo
                    print("Tên shop không được bỏ trống")
                else:
                    break

            product_name = input("Nhập tên sản phẩm: ").strip().title()

            while True:
                description = input("Nhập mô tả sản phẩm: ").strip()

                if description == "":
                    print("Mô tả sản phẩm không được rỗng")
                else:
                    break

            category = input("Nhập danh mục sản phẩm: ").strip().lower()

            keyword_list = input("Nhập danh sách từ khóa (cách nhau bởi dấu phẩy): ").strip()

            keywords = []
            for keyword in keyword_list.split(","):
                keywords.append(keyword.strip())

            upper_desc = description.upper()
            lower_desc = description.lower()

            # Hiển thị báo cáo
            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print(f"Tên shop: {shop_name}")
            print(f"Tên sản phẩm: {product_name}")
            print(f"Mô tả sản phẩm: {description}")
            print(f"Độ dài mô tả: {len(description)} ký tự")
            print(f"Danh mục sản phẩm: {category}")
            print(f"Danh sách từ khóa: {keyword_list}")
            print(f"Số lượng từ khóa tìm kiếm: {len(keywords)}")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ thường: {lower_desc}")
            print(f"Mô tả sản phẩm được chuyển toàn bộ sang chữ hoa: {upper_desc}")

        case "2":
            if shop_name == "":    # nếu chọn case 2 trc case 1 thì in thống báo chưa có dữ liệu
                print("Chưa có dữ liệu tên shop")
                continue

            standardized_shop = shop_name.strip().lower()       # tạo biến lưu tên đã chuẩn hóa
            standardized_shop = standardized_shop.replace(" ", "-")  # thay các khoảng trắng bằng -

            if not standardized_shop.startswith("shop-"):   # nếu tên shop ko có chữ shop- ban đầu thì tự động thêm
                standardized_shop = "shop-" + standardized_shop

            print(f"\nTên shop ban đầu: {shop_name}")
            print(f"Tên shop sau chuẩn hóa: {standardized_shop}")

        case "3":
            while True:
                discount_code = input("Nhập mã giảm giá: ").strip()

                # Kiểm tra rỗng và dùng continue để nhập lại
                if discount_code == "":
                    print("Mã giảm giá không được rỗng")
                    continue

                # Kiểm tra khoảng trắng
                if " " in discount_code:
                    print("Mã giảm giá không được chứa khoảng trắng")
                    continue

                # Kiểm tra độ dài
                if len(discount_code) < 6 or len(discount_code) > 12:
                    print("Mã giảm giá phải từ 6 đến 12 ký tự")
                    continue

                # Kiểm tra viết hoa
                if not discount_code.isupper():   # ktra xem chuỗi có viết hoa ko
                    print("Mã giảm giá phải viết hoa toàn bộ")
                    continue

                # Kiểm tra bắt đầu bằng SALE
                if not discount_code.startswith("SALE"):
                    print("Mã giảm giá phải bắt đầu bằng SALE")
                    continue

                # Kiểm tra ký tự hợp lệ
                if not discount_code.isalnum():   # isalnum() là hàm ktra kiểm tra chuỗi có chỉ gồm: chữ cái (a-z, A-Z) và chữ số (0-9) hay không
                    print("Mã giảm giá chỉ được chứa chữ cái và số")
                    continue

                print("Mã giảm giá hợp lệ")

                discount_codes.append(discount_code)   # hợp lệ thì thêm vào list

                print(f"Danh sách mã giảm giá hiện tại: {discount_codes}")
                break

        case "4":
            if description == "":   # nếu chọn case 4 trc case 1 thì in thống báo chưa có dữ liệu
                print("Chưa có mô tả sản phẩm")
                continue

            keyword = input("Nhập từ khóa cần tìm: ").strip()
            replace_keyword = input("Nhập từ khóa thay thế: ").strip()

            count = description.count(keyword)   # tạo biến đếm số lần key xuất hiện

            if count > 0:     # nếu > 0 nghĩa là tìm đc key thì sẽ thay thế
                description = description.replace(keyword, replace_keyword)

                print(f"Số lần xuất hiện của từ khóa: {count}")    # in số lần xuất hiện
                print(f"Mô tả sau khi thay thế: {description}")   # in ra lại mô tả

            else:   # nếu < 0 nghĩa là ko tìm đc thì in thông báo
                print("Không tìm thấy từ khóa trong mô tả")

        case "5":  # thoát và break để dừng vòng lặp
            print("Thoát chương trình")
            break
        case _:   # xử lý khi nhập lựa chon ngoài 1-5
            print("Lựa chọn ko hợp lệ, vui lòng nhập lại")