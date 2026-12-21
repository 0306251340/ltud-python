def tinh_gia(gia, phan_tram):
    def tinh_tien_giam():
        return gia * phan_tram / 100
    return gia - tinh_tien_giam()
gia = float(input("Nhap gia tien "))
phan_tram = float(input("Nhap phan tram giam gia "))
print(f"{tinh_gia(gia, phan_tram):.0f}")