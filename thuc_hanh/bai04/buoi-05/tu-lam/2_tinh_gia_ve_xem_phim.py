def tinh_gia_ve(tuoi, gia_goc=80000):
    if tuoi < 12:
        return gia_goc * 0.5
    elif tuoi >= 60:
        return gia_goc * 0.7
    else:
        return gia_goc
tuoi = int(input("Nhập tuổi của bạn: "))
gia_moi = int(input("Nhập giá mới: "))
ve_mac_dinh = tinh_gia_ve(tuoi)
ve_gia_moi = tinh_gia_ve(gia_goc=gia_moi, tuoi=tuoi)
print(f"{ve_mac_dinh:.0f}")
print(f"{ve_gia_moi:.0f}")