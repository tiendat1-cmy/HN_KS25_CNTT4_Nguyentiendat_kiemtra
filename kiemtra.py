#  câu 1 khởi dộng 
don_gia = float(input("Nhập vào đơn giá: "))
so_luong = int(input("Nhập số lượng mua: "))
    
tong_tien = don_gia * so_luong
if tong_tien >= 1000000 :
    tong_tien = tong_tien *0.1
else :
    print("Không giảm giá !")

print(f"Số tiền cuối cùng khách phải thanh toán là: {tong_tien}")



# câu 2 vận dụng hệ thống bảo mật
mat_khau = "123456"
so_lan = 3 
while True :
    password = input("Vui lòng nhập mật khẩu: ")
    if password == mat_khau :
        print("Đăng nhập thành công !")
        break
    else :
        so_lan -= 1
        print("Mật khẩu sai,vui lòng nhập lại !")
    if so_lan == 0 : 
        print("Tài khoản đã bị khóa !")

#  câu 3 nâng cao 
tong_so_luong = 0 
so_thung_hang = 0 
while True:
    so_luong = int(input("Nhập số lượng của từng thùng:  "))
    if so_luong == 0 :
        print("Đã kiểm đếm xong kết thúc chương trình !")
        break
    if so_luong < 0 :
        print("Số lượng không hợp lệ , bỏ qua thùng này !")
        continue
    tong_so_luong += so_luong
    so_thung_hang += 1 
print(f"Tổng số thùng hàng hợp lệ đã đếm : {so_thung_hang}")
print(f"Tổng số lượng sản phẩm thu được: {tong_so_luong}")