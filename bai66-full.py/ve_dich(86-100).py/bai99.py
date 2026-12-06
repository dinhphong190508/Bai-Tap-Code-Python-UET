#Viết một chương trình con kiểm tra 1 số nguyên n có phải là số chính phương hay không? Áp dụng tính trung bình cộng các số chínhphương trong mảng
def la_so_chinh_phuong(n):
    if n<0:
        return False
    for i in range(n+1):  #lỗi nhỏ ở đây , nếu dùng n thì khi =0 thì xảy ra lỗi nên phải dùng n+1
        if i**2==n:
            return True
            break
    return False

def dem_so_chinh_phuong(ds):
    dem=0
    for j in ds:
        if la_so_chinh_phuong(j):
            dem+=1
    return dem

def tong_so_chinh_phuong(ds):
    tong=0
    for x in ds:
        if la_so_chinh_phuong(x):
            tong+=x
    return tong

def tbc_so_chinh_phuong(ds):
    if dem_so_chinh_phuong(ds)==0:
        return "-1"
    else:
        tbc=tong_so_chinh_phuong(ds)/dem_so_chinh_phuong(ds)
    return f"{tbc:.1f}"


ds=list(map(int,input().split()))
print(tbc_so_chinh_phuong(ds))
