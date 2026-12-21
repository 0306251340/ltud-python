def tinh_luong(so_gio, don_gia, he_so_tang_ca=1.5):
    gio_thuong = min(so_gio, 8)
    gio_tang_ca = max(0.0, so_gio - 8)
    tien_thuong = gio_thuong * don_gia
    def tinh_tien_tang_ca(gio_tang_ca):
        return gio_tang_ca * don_gia * he_so_tang_ca
    tien_tang_ca = tinh_tien_tang_ca(gio_tang_ca)
    tong_tien = tien_thuong + tien_tang_ca
    return tien_thuong, tien_tang_ca, tong_tien
so_gio = float(input("Nhap so gio lam "))
don_gia = float(input("Don gia moi gio "))
tien_thuong, tien_tang_ca, tong_tien = tinh_luong(so_gio, don_gia)
print(f"Tien gio thuong la {tien_thuong:.0f}")
print(f"Tien gio tang ca la {tien_tang_ca:.0f}")
print(f"Tong so tien la {tong_tien:.0f}")