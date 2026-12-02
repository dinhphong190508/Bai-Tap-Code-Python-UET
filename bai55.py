#Nhập vào 1 mảng số nguyên a có n phần tử. Tìm số nguyên lớn nhì trong mảng
a=list(map(int,input().split()))
ds=[]
lon_nhat=a[0]
for j in a:
    if j>lon_nhat:
        lon_nhat=j
for x in a:
    if x!=lon_nhat:
        ds+=[x]
if len(ds)==0:
    print("-")
else:
    so_lon_nhi=ds[0]
    for m in ds:
        if m > so_lon_nhi:
            so_lon_nhi=m
    print(so_lon_nhi)
