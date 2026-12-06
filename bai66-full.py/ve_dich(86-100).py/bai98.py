#Viết chương trình con kiểm tra 1 số nguyên n có phải là số nguyên tố hay không? Áp dụng tính trung bình cộng các số nguyên tố trong mảng
def la_so_nguyen_to(n):
    if n<=1:
        return False
    else:
        for i in range(2,n):
            if n%i==0:
                return False
                break
        else:
            return True

def tong_so_ngto(ds):
    tong=0
    for i in ds:
        if la_so_nguyen_to(i):
            tong+=i
    return tong

def dem_so_ngto(ds):
    dem=0
    for i in ds:
        if la_so_nguyen_to(i):
            dem+=1
    return dem

def tbc_so_ngto(ds):
    if dem_so_ngto(ds)==0:
        return "-1"
    else:
        tbc=tong_so_ngto(ds)/dem_so_ngto(ds)
    return f"{tbc:.2f}"

ds=list(map(int,input().split()))
print(tbc_so_ngto(ds))
