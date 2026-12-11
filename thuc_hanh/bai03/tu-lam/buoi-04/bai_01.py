try:
    so_luong = int(input("Nhap vao mot so nguyen: "))
except ValueError:
    print("Cần nhập số nguyên")
else:
    if so_luong %2==0:
        print("Chan")
    else:
        print("Le")