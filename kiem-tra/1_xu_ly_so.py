try:
    n=int(input("Nhập số nguyên dương có 3 chữ số: "))
    if(n<100 or n>999):
        print("Du lieu khong hop le")
    else:
        hang_tram=n//100
        hang_chuc=n//10%10
        don_vi=n%10
        tong=hang_tram+hang_chuc+don_vi
        so_dao=don_vi*100+hang_chuc*10+don_vi
        Amstrong=hang_tram**3+hang_chuc**3+don_vi**3
        print(tong)
        print(so_dao)
        if(so_dao==n):
            print(True)
        else:
            print(False)
        if(Amstrong==n):
            print(True)
        else:
            print(False)
except ValueError:
    print("Du lieu khong hop le")
