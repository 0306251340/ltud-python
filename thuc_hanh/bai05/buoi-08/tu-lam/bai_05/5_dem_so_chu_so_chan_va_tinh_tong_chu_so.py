def thong_ke_chu_so(n):
    if n == 0:
        return 1, 0
    so_chu_so_chan = 0
    tong_chu_so = 0
    while n > 0:
        chu_so = n % 10
        if chu_so % 2 == 0:
            so_chu_so_chan += 1
        tong_chu_so += chu_so
        n //= 10
    return so_chu_so_chan, tong_chu_so
try:
    n = int(input("Nhap so nguyen khong am n: "))
except ValueError:
    print("Vui long nhap so nguyen.")
else:
    if n < 0:
        print("n phai la so nguyen khong am.")
    else:
        so_chan, tong = thong_ke_chu_so(n)

print(so_chan)
print(tong)