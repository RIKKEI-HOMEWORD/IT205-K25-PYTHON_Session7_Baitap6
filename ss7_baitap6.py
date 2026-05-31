# Input:
# - Chuỗi dữ liệu raw_batch (str)
# - Lựa chọn menu từ người dùng
# - 2 số cuối serial cần tra cứu (str)

# Output:
# - Hiển thị dữ liệu gốc
# - Báo cáo kiểm kê đã giải mã
# - Kết quả tra cứu sản phẩm
# - Thông báo lỗi khi nhập sai

# Giải pháp:
# - Tách dữ liệu bằng dấu ;
# - Chuẩn hóa mã sản phẩm bằng strip() và upper()
# - Tách mã bằng dấu -
# - Chuyển năm 23 -> 2023
# - Kiểm tra serial:
#     + Chỉ chứa số -> Pass
#     + Chứa chữ -> Lỗi Serial - Reject
# - Dùng while tạo menu
# - Dùng try-except xử lý nhập sai menu
# - Khi tra cứu dùng strip() để xóa khoảng trắng

# Thuật toán:
# 1. Hiển thị menu.
# 2. Nhận lựa chọn.
# 3. Nếu chọn 1 -> hiển thị dữ liệu gốc.
# 4. Nếu chọn 2 -> giải mã và in báo cáo.
# 5. Nếu chọn 3 -> nhập đuôi serial và tìm kiếm.
# 6. Nếu chọn 4 -> thoát chương trình.
# 7. Nếu nhập sai -> báo lỗi và quay lại menu.


raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 "


def decode_products():
    products = []

    product_list = raw_batch.split(";")

    for product in product_list:
        product = product.strip().upper()

        data = product.split("-")

        product_code = data[0]
        country = data[1]
        year = "20" + data[2]
        serial = data[3]

        if serial.isdigit():
            status = "Pass"
            valid = True
        else:
            status = "Lỗi Serial - Reject"
            valid = False

        products.append(
            {
                "product_code": product_code,
                "country": country,
                "year": year,
                "serial": serial,
                "status": status,
                "valid": valid,
            }
        )

    return products


while True:
    print("\n===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====")
    print("1. Hiển thị chuỗi mã vạch gốc")
    print("2. Giải mã, làm sạch và in báo cáo kiểm kê")
    print("3. Tra cứu nhanh theo đuôi Serial")
    print("4. Thoát chương trình")

    try:
        choice = int(input("Nhập lựa chọn của bạn (1-4): "))

        if choice == 1:
            print("\nDỮ LIỆU GỐC:")
            print(raw_batch)

        elif choice == 2:
            products = decode_products()

            valid_count = 0

            print("\n===== BÁO CÁO KIỂM KÊ =====")
            print(
                f"{'MÃ SP':<10}"
                f"{'XUẤT XỨ':<10}"
                f"{'NĂM SX':<10}"
                f"{'SERIAL':<10}"
                f"{'TRẠNG THÁI':<25}"
            )

            for product in products:
                print(
                    f"{product['product_code']:<10}"
                    f"{product['country']:<10}"
                    f"{product['year']:<10}"
                    f"{product['serial']:<10}"
                    f"{product['status']:<25}"
                )

                if product["valid"]:
                    valid_count += 1

            print(
                f"\nĐã giải mã thành công {valid_count} sản phẩm hợp lệ / Tổng số {len(products)} sản phẩm."
            )

        elif choice == 3:
            search_serial = input(
                "Nhập 2 số cuối của Serial cần tìm: "
            ).strip()

            products = decode_products()

            found = False

            for product in products:
                if product["serial"][-2:] == search_serial:
                    print("\nTHÔNG TIN SẢN PHẨM")
                    print(f"Mã SP: {product['product_code']}")
                    print(f"Xuất xứ: {product['country']}")
                    print(f"Năm SX: {product['year']}")
                    print(f"Serial: {product['serial']}")
                    print(f"Trạng thái: {product['status']}")
                    found = True

            if not found:
                print("Không tìm thấy sản phẩm phù hợp")

        elif choice == 4:
            print("Đóng ca kiểm kho. Chào tạm biệt!")
            break

        else:
            print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")

    except ValueError:
        print("Chức năng không tồn tại, vui lòng nhập số từ 1-4!")