product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def show_labels():
    print("\n--- DANH SÁCH TEM NHÃN ---")
    for product in product_list:
        try:
            data = product.split("-")
            info = {
                "code": f"{data[0]:<10}",
                "name": f"{data[1]:<20}",
                "price": f"{int(data[2]):,}",
                "rating": float(data[3])
            }
            template = (
                "Mã: {code} | "
                "Tên: {name} | "
                "Giá: {price} VND | "
                "Rating: {rating}*"
            )
            print(template.format_map(info))
        except IndexError:
            print(f"Bỏ qua sản phẩm [{data[0]}] do sai cấu trúc dữ liệu")
        except ValueError:
            print(f"Bỏ qua sản phẩm [{data[0]}] do dữ liệu không hợp lệ")


def product_key(product):
    try:
        data = product.split("-")
        rating = float(data[3])
        if not data[2].isdigit():
            return (9999, 999999999)
        price = int(data[2])
        return (-rating, price)
    except (IndexError, ValueError):
        return (9999, 999999999)


def smart_sort():
    product_list.sort(key=product_key)
    print("\n--- SẮP XẾP SẢN PHẨM ---")
    for i, product in enumerate(product_list, start=1):
        print(f"{i}. {product}")


def calculate_total():
    total = 0
    for product in product_list:
        try:
            data = product.split("-")
            if len(data) < 4:
                raise IndexError
            if not data[2].isdigit():
                raise ValueError
            total += int(data[2])
        except IndexError:
            print(f"Bỏ qua sản phẩm [{data[0]}] do sai cấu trúc dữ liệu")
        except ValueError:
            print(f"Bỏ qua sản phẩm [{data[0]}] do dữ liệu giá không hợp lệ")
    return total


def show_total():
    print("\n--- TỔNG GIÁ TRỊ KHO ---")
    print(f"Tổng giá trị các mặt hàng hiện tại là: {calculate_total():,} VND.")


while True:
    print("\n============= E-COMMERCE ANALYTICS =============")
    print("1. Hiển thị tem nhãn sản phẩm")
    print("2. Sắp xếp sản phẩm thông minh")
    print("3. Tính tổng giá trị kho hàng")
    print("4. Đóng hệ thống")
    print("================================================")

    choice = input("Chọn chức năng (1-4): ")

    if choice == "1":
        show_labels()

    elif choice == "2":
        smart_sort()

    elif choice == "3":
        show_total()

    elif choice == "4":
        print("Đóng hệ thống thành công!")
        break

    else:
        print("Lựa chọn không hợp lệ!")