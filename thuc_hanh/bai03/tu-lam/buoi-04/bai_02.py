try: 
    tuoi=int(input("Nhap tuoi: "))
except ValueError:
    print("Can nhap so nguyen")
else:
    if tuoi<0:
        print("Tuoi khong hop le")
    elif tuoi>=18:
        print("Truong thanh")
    else:
        print("Chua truong thanh")