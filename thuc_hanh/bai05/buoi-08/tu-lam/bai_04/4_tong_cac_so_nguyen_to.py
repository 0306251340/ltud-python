import math
def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True

try:
    n = int(input("Nhap so nguyen n (tu 0 den 1000): "))
except ValueError:
    print("Vui long nhap so nguyen.")
else:
    if n < 0 or n > 1000:
        print("n phai nam trong khoang 0 den 1000.")
    else:
        dem = 0
        tong = 0
        for so in range(2, n + 1):
            if la_so_nguyen_to(so):
                dem += 1
                tong += so

print(dem)
print(tong)