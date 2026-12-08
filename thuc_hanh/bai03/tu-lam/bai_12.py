diem = float(input("Nhập điểm: "))
vang = int(input("Nhập số buổi vắng: "))

if (diem < 0 or diem > 10) or vang < 0:
    print("Dữu liệu không hợp lệ!!!")
elif diem >= 9 and vang == 0:
    print("Học bổng A!!!!")
elif diem >= 8 and vang <= 1:
    print("Học bổng B!!!!")
else:
    print("Chưa đạt!!!!")