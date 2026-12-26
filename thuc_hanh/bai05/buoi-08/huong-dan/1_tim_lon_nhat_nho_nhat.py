try:
    n = int(input("Nhap so lan: "))
    x = int(input("Nhap x: "))
except ValueError:
    print("Vui long nhap du lieu hop le")
else:
    lon_nhat = nho_nhat = x
    for i in range(n - 1):
        try:
            x = int(input("Nhap x: "))
        except ValueError:
            print("Vui long nhap du lieu hop le")
        else:
            if x > lon_nhat:
                lon_nhat = x
            if x < nho_nhat:
                nho_nhat = x
print(lon_nhat)
print(nho_nhat)