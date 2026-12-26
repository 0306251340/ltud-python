try:
    m = int(input("Nhap so nguyen m (muc tieu): "))
    n = int(input("Nhap so nguyen duong n (n > 0): "))
except ValueError:
    print("Vui long nhap so nguyen.")
else:
    if n <= 0:
        print("n phai lon hon 0.")
    else:
        hop_le = True
        try:
            x = int(input("Nhap so nguyen thu 1: "))
        except ValueError:
            print("Vui long nhap so nguyen.")
            hop_le = False
        else:
            so_gan_nhat = x
            khoang_cach_nho_nhat = abs(x - m)

            for i in range(1, n):
                try:
                    x = int(input(f"Nhap so nguyen thu {i + 1}: "))
                except ValueError:
                    print("Vui long nhap so nguyen.")
                    hop_le = False
                    break
                khoang_cach = abs(x - m)
                if khoang_cach < khoang_cach_nho_nhat:
                    khoang_cach_nho_nhat = khoang_cach
                    so_gan_nhat = x
if hop_le:
    print(so_gan_nhat)
    print(khoang_cach_nho_nhat)