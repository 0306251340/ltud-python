try:
    tuoi_nhap = int(input("Nhập tuổi cua bạn "))
except ValueError:
    print("Cần nhập số nguyên")
else:
    if tuoi_nhap < 0:
        print("Tuổi không hợp lệ")
    else:
        print(f"Chào bạn, bạn {tuoi_nhap} tuổi!")