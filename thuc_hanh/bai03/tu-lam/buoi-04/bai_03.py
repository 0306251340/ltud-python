try:
    nam=int(input("Nhap nam "))
except ValueError:
    print("Can nhap so nguyen ")
else:
    if nam<1:
        print("Nam khong hop le")
    elif(nam%400==0) or (nam%4==0 and nam%100!=0):
        print("Nam nhuan")
    else:
        print("Khong nhuan")