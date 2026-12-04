
so_quyen_vo = int(input("Nhap so quyen vo: "))
suc_chua = int(input("Nhap suc chua moi thung: "))
so_thung_day = so_quyen_vo // suc_chua
so_vo_le = so_quyen_vo % suc_chua
can_them_thung = so_vo_le > 0
print("So thung day:", so_thung_day)
print("So vo le:", so_vo_le)
print("Can them thung:", can_them_thung)