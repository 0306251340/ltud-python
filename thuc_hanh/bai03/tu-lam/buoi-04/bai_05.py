try:
    a = float(input("Nhap do dai thu nhat: "))
    b = float(input("Nhap do dai thu hai: "))
    c = float(input("Nhap do dai thu ba: "))
except ValueError:
    print("Cần nhập số")
else:
    if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
        print("Hợp lệ")
    else:
        print("Không hợp lệ")