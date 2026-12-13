thanh_vien = input()
da_tra_phi = input()
quan_tri = input()
if (
    thanh_vien in ("True", "False")
    and da_tra_phi in ("True", "False")
    and quan_tri in ("True", "False")
):
    la_thanh_vien = thanh_vien == "True"
    da_tra_phi = da_tra_phi == "True"
    la_quan_tri = quan_tri == "True"

    if (la_thanh_vien and da_tra_phi) or la_quan_tri:
        print("Truy cập được phép")
    else:
        print("Không được phép truy cập")
else:
    print("Dữ liệu không hợp lệ")