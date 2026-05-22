password = "123456"
count = 0

while count != 3:
    in_password = ""
    in_password = input("Vui lòng nhập mật khẩu:")
    if in_password == password:
        print("Đăng nhập thành công")
        break
    else:
        print("Mật khẩu sai,vui lòng nhập lại")
        count += 1 
    if count == 3:
        print("Tài khoản đã bị khoá")
        break
    