tien_hang = int(input("Nhập tiền hàng(>0): "))

if tien_hang >0 :
    if tien_hang < 200000:
        tong_tien = tien_hang + 15000
        print("chiu phí vận chuyển: 15.000đ")
        print("Tổng tiền phải trả:", tong_tien)  
    else:
        print("Mien phí vận chuyển!!!")
        print("Tổng tiền phải trả:", tien_hang)
else:
    print("Tiền hàng không hợp lệ!!!!!")