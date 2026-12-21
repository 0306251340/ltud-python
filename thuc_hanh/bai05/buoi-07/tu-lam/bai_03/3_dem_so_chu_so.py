n = int(input("Nhap so nguyen "))
if n == 0:
    dem = 1
else:
    dem = 0
    while n > 0:
        dem += 1
        n //= 10
print(dem)