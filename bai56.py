#Nhập vào 1 mảng số nguyên a. Tìm số nguyên nhỏ thứ 3 trong mảng
#bài không giới hạn 14 số nhập vào
#nếu không có số nhỏ thứ ba thì in -
ds=[]
a1=int(input())
a2=int(input())
a3=int(input())
a4=int(input())
a5=int(input())
a6=int(input())
a7=int(input())
a8=int(input())
a9=int(input())
a10=int(input())
a11=int(input())
a12=int(input())
a13=int(input())
a14=int(input())
ds.extend([a1,a2,a3,a4,a5,a6,a7,a8,a9,a10,a11,a12,a13,a14])
nho_nhat=a1
for i in ds:
    if i<nho_nhat:
        nho_nhat=i
while nho_nhat in ds:
    ds.remove(nho_nhat)
if len(ds)==0:
    print("-")
else:
    nho_nhi=ds[0]
    for j in ds:
        if j<nho_nhi:
            nho_nhi=j
    while nho_nhi in ds:
        ds.remove(nho_nhi)
    if len(ds)==0:
        print("-")
    else:
        nho_ba=ds[0]
        for k in ds:
            if k<nho_ba:
                nho_ba=k
        print(nho_ba)





