a = int(input("Nhap so nguyen thu nhat "))
b = int(input("Nhap so nguyen thu hai "))
boi = a if a > b else b
while boi % a != 0 or boi % b != 0:
    boi += 1
print(boi)