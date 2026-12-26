import math

def la_so_nguyen_to(n):
    if n < 2:
        return False
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
    return True
try:
    n = int(input("Nhap so nguyen n khong vuot qua 1000000: "))
except ValueError:
    print("Vui long nhap lai")
else:
    if n>1000000:
        print("Vui long nhap lai n")
    else:
        print(la_so_nguyen_to(n))