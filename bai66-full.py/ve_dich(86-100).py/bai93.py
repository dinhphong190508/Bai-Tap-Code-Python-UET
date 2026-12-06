#Viết chương trình cho biết giá trị nhỏ nhất trong 3 số nhập từ bàn phím, trong đó có sử dụng hàm tìm số nhỏ nhất trong 2 số.
def so_nho_hon(a,b):
    if a>=b:
        return b
    else:
        return a

def so_nho_nhat(a,b,c):
    if so_nho_hon(a,b) >=c:
        return c
    else:
        return so_nho_hon(a,b)

a,b,c=map(int,input().split())
print(so_nho_nhat(a,b,c))