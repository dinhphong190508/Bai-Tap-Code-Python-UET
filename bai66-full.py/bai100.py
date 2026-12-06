#Viết 2 chương trình con tìm Max, Min và vị trí của Max, Min trong mảng. Áp dụng: Nhập
#vào 1 mảng có 1 phần tử là các số nguyên, tìm số nguyên lớn nhất, nhỏ nhất và vị trí
#của các số đó trong mảng
def so_max(ds):
    lon_nhat=ds[0]
    for i in ds:
        if i >= lon_nhat:
            lon_nhat=i
    return lon_nhat

def so_min(ds):
    nho_nhat=ds[0]
    for j in ds:
        if j<=nho_nhat:
            nho_nhat=j
    return nho_nhat

def in_min_max(ds):
    for x,y in enumerate(ds):
        if y==so_max(ds):
            index1,gia_tri_max=x,y
        if y==so_min(ds):
            index2,gia_tri_min=x,y
    return f"{gia_tri_max} {index1} \n{gia_tri_min} {index2}"
    #hàm không có lệnh return sẽ in cả None

ds=list(map(int,input().split()))
print(in_min_max(ds))

