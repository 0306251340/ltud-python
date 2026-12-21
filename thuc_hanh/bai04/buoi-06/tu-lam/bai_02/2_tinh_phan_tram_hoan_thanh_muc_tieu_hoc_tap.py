ty_le_phan_tram = lambda da_hoc, muc_tieu: min(da_hoc / muc_tieu * 100, 100)
da_hoc = int(input("Nhap so phut da hoc "))
muc_tieu = int(input("So phut muc tieu "))
print(f"{ty_le_phan_tram(da_hoc, muc_tieu):.2f}%")