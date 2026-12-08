gio = int (input("Nhập giờ: "))
so_sach = int (input("Nhập số sách: "))

if (gio >= 8 and gio <= 16) and so_sach >= 1:
    print("Mở quầy!!!")
else:
    print("Chưa mở quầy!!!")