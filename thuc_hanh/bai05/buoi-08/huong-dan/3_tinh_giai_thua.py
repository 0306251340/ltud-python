def giai_thua(n):
    tich = 1
    for i in range(1, n + 1):
        tich *= i
    return tich
try:
    n = int(input("Nhap n nguyen khong am: "))
except ValueError:
    print("Vui long nhap so nguyen")
else:
    if n<0:
        print("Vui long nhap so nguyen khong am")
    else:
        print(giai_thua(n))