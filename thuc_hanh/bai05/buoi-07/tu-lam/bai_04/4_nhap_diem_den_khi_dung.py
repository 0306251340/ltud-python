dem = 0
tong = 0.0
while True:
    diem = float(input("Nhap diem den khi dung "))
    if diem == -1:
        break
    if diem < 0 or diem > 10:
        continue
    dem += 1
    tong += diem
print(dem)
if dem == 0:
    print("Khong co")
else:
    print(f"{tong / dem:.2f}")