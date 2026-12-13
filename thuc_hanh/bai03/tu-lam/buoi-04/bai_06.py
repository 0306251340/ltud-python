try:
    a = float(input("Nhap canh thu nhat: "))
    b = float(input("Nhap canh thu hai: "))
    c = float(input("Nhap canh thu ba: "))
except ValueError:
    print("Cần nhập số")
else:
    if a > 0 and b > 0 and c > 0 and (a + b > c) and (a + c > b) and (b + c > a):
        la_vuong = (
            abs(a**2 + b**2 - c**2) < 0.0001
            or abs(a**2 + c**2 - b**2) < 0.0001
            or abs(b**2 + c**2 - a**2) < 0.0001
        )
        la_can = (a == b) or (b == c) or (a == c)

        if a == b == c:
            print("Đều")
        elif la_vuong and la_can:
            print("Vuông cân")
        elif la_vuong:
            print("Vuông")
        elif la_can:
            print("Cân")
        else:
            print("Thường")
    else:
        print("Không hợp lệ")