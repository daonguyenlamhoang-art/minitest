product_db = [
    {
        "product_id": "P01",
        "product_name": "Coca Cola",
        "price": 15000,
        "quantity": 15
    },
    {
        "product_id": "P02",
        "product_name": "Pepsi",
        "price":12000,
        "quantity": 20
    },
{
        "product_id": "P03",
        "product_name": "Sprite",
        "price": 20000,
        "quantity": 18
    }
]
def display_products(products):
    if len(product_db) == 0:
        print( "chưa có sản phẩm nào")
        return
    else:
        print("STT" | "ID" | "TÊN SẢN PHẨM" | "GIÁ" | "SỐ LƯỢNG")
        print("------------------------------------------------")

        for index,value in enumerate (products, start = 1):
            print(f"{index} | {value["product_id"]} | {value["product_name"]} | {value["price"]} | {value["quantity"]} ")

def add_product(products):
    while True:
        ma_new = input("Mời Nhập ID: ").strip().upper()
        if ma_new == product_db("product_id"):
            print("Mã Đã Có")
            continue
        break
    while True:
        name_new = input("Mời Người Dùng Nhập Tên: ")
        break
    while True:
        price_new = input("Mời Người Dùng Nhập Số Tiền: ").isdigit()
        if price_new < 0:
            print("Số tiền phải lớn hơn 0")
            continue
        break
    while True:
        quantity_new = input("Mời Người Dùng Nhập Số Lượng: ").isdigit()
        if quantity_new < 0:
            print("Số lượng phải lớn hơn 0")
            continue
        break

    products.append({
        "ID": ma_new,
        "Name": name_new,
        "Price": price_new,
        "Quantity": quantity_new
    })
    print("da them thanh cong")


    




    

def main():
    while True:
        choice = int(input('''
    ===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====

    1. Hiển thị danh sách sản phẩm
    2. Thêm sản phẩm
    3. Cập nhật sản phẩm
    4. Thoát

    ==============================
    Chọn chức năng:
    '''))
        match choice:
            case 1:
                display_products(product_db)
            case 2:
                add_product(product_db)
            case 4:
                print("Tạm Biệt")
                break
main()