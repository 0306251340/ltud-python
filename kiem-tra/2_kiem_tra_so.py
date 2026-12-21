import math
def la_so_chinh_phuong(n):
    if n==math.sqrt(n):
        print(True)
    else:
        print(False)
def la_so_nguyen_to(n: int):
    if n<2 and n>100:
        print(False)
    elif n%2==0:
        print(True)
    elif n%3==0:
       print(True)
    elif n%5==0:
       print(True)
    elif n%7==0:
        print(True)
    else: 
        print(False)
    
n=int(input("Nhap mot so nguyen "))
la_scp=la_so_chinh_phuong(n)
la_snt=la_so_nguyen_to(n)
      