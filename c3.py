total_product = 0
container = 0
quantity = ""
num_coutainer = 1
while quantity != 0:
    quantity = int(input(f"Nhập số lượng sản phẩm cho thùng hàng {num_coutainer}:"))

    if quantity < 0:
        print("Số lượng không hợp lệ, bỏ qua thùng này")
        num_coutainer += 1
        continue
    elif quantity == 0:
        print("Kết thúc chương trình")
        break
    else:
        total_product += quantity
        container += 1
        num_coutainer += 1

print(f"Tổng số thùng hàng hợp lệ đã đếm là: {container}")
print(f"Tổng số sản phẩm thu được là:{total_product}")