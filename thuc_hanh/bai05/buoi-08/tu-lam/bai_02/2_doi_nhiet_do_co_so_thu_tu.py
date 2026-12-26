try:
    n = int(input("Nhap so nguyen n (tu 1 den 20): "))
except ValueError:
    print("Vui long nhap so nguyen.")
else:
    if n < 1 or n > 20:
        print("n phai nam trong khoang 1 den 20.")
    else:
        cac_do_c = range(0, n * 5, 5)
        cac_do_f = map(lambda c: c * 9 / 5 + 32, cac_do_c)

        for stt, f in enumerate(cac_do_f, start=1):
            print(f"{stt} {f:.1f}")