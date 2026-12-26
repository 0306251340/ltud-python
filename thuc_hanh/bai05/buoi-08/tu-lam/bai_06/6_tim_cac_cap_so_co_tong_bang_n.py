try:
    n = int(input("Nhap so nguyen n (tu 0 den 20): "))
except ValueError:
    print("Vui long nhap so nguyen.")
else:
    if n < 0 or n > 20:
        print("n phai nam trong khoang 0 den 20.")
    else:
        co_cap = False
        for a in range(1, n + 1):
            for b in range(1, n + 1):
                if a < b and a + b == n:
                    print(f"{a} {b}")
                    co_cap = True
        if not co_cap:
            print("Khong co")