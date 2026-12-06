#nhập số n từ bàn phím để tìm số tổ hợp
#nhập từ bán phím n k , nghĩa là tổ hợp chập k của n
#in ra màn hình tổng của tổ hợp vừa nhập
#gợi ý dùng giai thừa

def giai_thua(n):
    tich=1
    for i in range(1,n+1):
        tich=tich*i
    return tich

m=int(input())
ds=[]
if m<=0:
    exit()
for i in range(m):
    n,k=map(int,input().split())
    if n<0 or k<0 or k>n:
        exit()
    else:
        to_hop_ckn=giai_thua(n)//((giai_thua(n-k))*giai_thua(k))
        ds.append(to_hop_ckn)
print(sum(ds))
