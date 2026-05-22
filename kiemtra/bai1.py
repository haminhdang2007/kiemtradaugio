Don_gia = int(input("Nhap don gia san pham: "))
So_luong = int(input("Nhap so luong san pham:"))

tong_tien = Don_gia * So_luong

if tong_tien >= 1000000:
    thanh_toan = tong_tien * 0.9
else:
    thanh_toan = 0
thanh_toan = tong_tien

print("Tong tien khach phai tra:", khach_phai_tra, "VND")