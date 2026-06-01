cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]
while True:
    choice = input('''
===========================================
=======SHOPEE CART MANAGEMENT SYSTEM=======
===========================================
1. Xem chi tiết giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dân số lượng
3. Cập nhật số lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chương trình
===========================================
Mời bạn chọn chức năng (1-5): ''')
    match choice:
        case "1":
            if(len(cart_items) == 0):
                print("Chua co san pham trong gio hang!!!")
                continue

            print("------- CHI TIET GIO HANG -------")
            count_numbers = 0
            count_price = 0
            print(f"{'STT':<5} | {'Ma sp':<8} | {'Ten san pham':<30} | {'SL':<4} | {'Don gia':<20} | {'Thanh tien':<25}")
            print("-"*100)
            for i,value in enumerate(cart_items,start=1):
                print(f"{i:<5} | {value['id']:<8} | {value['name']:<30} | {value['number']:<4} | {value['price']:<20} | {value['price'] * value['number']:<25} ")
                count_numbers += value['number']
                count_price += value['price']
            print("-"*100)
            print(f"=> Tong so luong san pham trong gio la: {count_numbers}")
            print(f"=> TONG TIEN THANH TOAN {count_price:,}")

        case "2":
            found = False
            id_in = input("Moi nguoi dung nhap ma san pham: ").strip().upper()

            for i, value in enumerate(cart_items):
                if value["id"] == id_in:
                    print("San pham da co trong gio hang(moi nhap so luong va don gia): ")
                    number = int(input("Nhap so luong: "))
                    price = int(input("Nhap don gia: "))
                    value['number']+=number
                    value['price']+=price
                    found = True
                    break
            if not found:
                name = input("Nhap ten san pham: ").strip().title()
                number = int(input("Nhap so luong: "))
                price = int(input("Nhap don gia: "))

                new_cart = {
                    "id": id_in,
                    "name": name, 
                    "number": number, 
                    "price": price
                    }
                
                cart_items.append(new_cart)
                print("Them san pham thanh cong!!!")
        case "3":
            found = False
            id_update = input("Nhap ma san pham can cap nhat: ").strip().upper()
            for key,cart in enumerate(cart_items):
                if cart['id'] == id_update:
                    number_update = int(input("Nhap so luong moi can cap nhat: "))
                    cart['number'] = number_update
                    found = True
                    print("Da cap nhat so luong thanh cong!!!")
                    break

        
            if not found:
                print("Khong tim thay ma san pham")      

        case "4":
            found = False
            id_delete = input("Nhap ma san pham can xoa: ").strip().upper()

            for i,cart in enumerate(cart_items):
                if cart['id'] == id_delete:
                    cart_items.remove(cart)
                    found = True
                    print("Da xoa san pham thanh cong!!!")

            if not found:
                print("Khong tim thay ma san pham can xoa")
        case "5":
            print("Thoat chuong trinh!!!")
            break
        case _:
            print("Vui long nhap tu (1-5)!!!")
            




