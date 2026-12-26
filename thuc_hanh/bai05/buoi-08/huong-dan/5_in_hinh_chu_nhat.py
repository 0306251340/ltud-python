try:
    hang = int(input("Nhap so hang"))
    cot = int(input("Nhap so cot"))
    for i in range(hang):
        for j in range(cot):
            print("*", end="")
    print()
except ValueError:
    print("Du lieu khong hop le")