#Nhập vào 1 mảng số nguyên a. Tìm số nguyên tố lớn nhất trong mảng
a=list(map(int,input().split()))
ds_nguyento=[]
for i in a:
    if i <2:continue
    for j in range(2,i):
        if i%j==0:
            break
    else:
        ds_nguyento.append(i)
if len(ds_nguyento)==0:
    print("-")
else:
    lon_nhat=ds_nguyento[0]
    for m in ds_nguyento:
        if m > lon_nhat:
            lon_nhat=m
    print(lon_nhat)


