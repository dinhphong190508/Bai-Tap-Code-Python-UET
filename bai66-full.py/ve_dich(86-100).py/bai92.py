#Viết chương trình có 2 hàm có tham số: cộng a và b; chia a cho b. Trong chương trình
#chính sử dụng chương trình con để tính a+b+c va a/b+c và a/(b+c)
#sử dụng hàm lồng nhau

def cong_hai_so(a,b):
    return a+b

def chia_hai_so(a,b):
    if b==0:
        exit()
    else:
        thuong=a/b
    return thuong

def tinh(a,b,c):
    tong_3_so=cong_hai_so(cong_hai_so(a,b),c)
    kq_2=chia_hai_so(a,b)+c
    kq_3=chia_hai_so(a,cong_hai_so(b,c))
    return f"{tong_3_so} {kq_2:.2f} {kq_3:.3f}"

a,b,c=map(int,input().split())
print(tinh(a,b,c))




        
