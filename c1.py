price = int(input("Nhập đơn giá của sản phẩm:"))
quantity = int(input("Nhập số lượng sản phẩm mua:"))
# Tổng tiền
total = price * quantity

if total >= 1000000:
    total = total * 0.9

print(f"Số tiền cần phải thanh toán là: {total}")