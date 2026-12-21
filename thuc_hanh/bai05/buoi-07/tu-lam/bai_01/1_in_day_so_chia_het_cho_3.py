n = int(input("Nhap so nguyen "))
co_so = False
for i in range(1, n + 1):
    if i % 3 == 0:
        if co_so:
            print(" ", end="")
        print(i, end="")
        co_so = True
if co_so:
    print()
else:
    print("Khong co")