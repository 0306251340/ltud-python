def gia_sau_giam(gia, phan_tram):
    if gia < 0 or not (0 <= phan_tram <= 100):
        return None
    return gia * (1 - phan_tram / 100)

gia = float(input("Nhap don gia: "))
phan_tram = float(input("Nhap phan tram duoc giam gia: "))
ket_qua = gia_sau_giam(gia, phan_tram)

if ket_qua is None:
    print("Không hợp lệ")
else:
    print(f"{ket_qua:.0f}")
