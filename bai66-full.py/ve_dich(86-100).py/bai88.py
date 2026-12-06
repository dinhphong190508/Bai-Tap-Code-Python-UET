#Viết chương trình con tìm UCLN của 2 số nguyên a, b; Sau đó sử dụng chương trình
#con này để rút gọn phân số có tử và mẫu là nhũng số nguyên

def UCLN(a,b):
    while b !=0:
        a,b = b , a%b
    return a

a,b=map(int,input().split())
#nếu có dấu âm thì để dấu âm ở tử số
if b<0:
    a,b=-a,-b
u=UCLN(a,b)
print(f"{a//u}/{b//u}")