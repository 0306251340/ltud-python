so_gio = int(input("Nhập số giờ: "))

if so_gio <= 0:
    print("Sô giờ không hợp lệ!!!")
elif so_gio <= 2:
    tien = 5000
    print(tien)
else:
    tien = 5000 + (so_gio - 2) * 2000
    print(tien)