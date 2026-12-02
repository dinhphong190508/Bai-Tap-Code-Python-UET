#Nhập vào 1 mảng số nguyên a có n phần tử. Tìm số âm lớn nhất trong mảng
a=list(map(int,input().split()))
ds=[]
for i in a:
    if i>=0:
        continue
    elif i<0:
        ds.append(i)
lon_nhat=ds[0]
for j in ds:
    if j>lon_nhat:
        lon_nhat=j
if len(ds)==0:
    print("-")
else:
    print(lon_nhat)
