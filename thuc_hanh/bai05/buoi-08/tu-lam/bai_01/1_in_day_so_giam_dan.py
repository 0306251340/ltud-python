try:
    n=int(input("Nhap so nguyen duong n: "))
except ValueError:
    print("Vui long nhap so nguyen")
for i in range(n,0,-1):
    print(i)