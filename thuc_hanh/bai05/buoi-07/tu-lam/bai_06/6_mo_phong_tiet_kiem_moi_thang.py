muc_tieu = int(input("Nhap so tien muc tieu "))
gui_moi_thang = int(input("Nhap so tien gui co dinh moi thang "))
so_thang = 0
da_gui = 0
while da_gui < muc_tieu:
    da_gui += gui_moi_thang
    so_thang += 1
print(so_thang)
print(da_gui)