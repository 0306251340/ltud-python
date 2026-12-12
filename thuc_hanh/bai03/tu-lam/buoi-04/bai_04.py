try:
    diem=float(input("Nhap diem: "))
except ValueError:
    print("Can nhap so")
else:
    if diem<0 or diem >100:
        print("Diem khong hop le")
    elif diem>=90:
        print("Xuat sac")
    elif diem>=80:
        print("Gioi")
    elif diem>=70:
        print("Kha")
    elif diem>=50:
        print("Trung binh")
    else:
        print("Yeu")