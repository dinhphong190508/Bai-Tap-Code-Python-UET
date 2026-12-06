#Viết chương trình con kiểm tra 1 số nguyên n có phải là số nguyên tố hay không? Áp dụng đếm xem trong mảng có bao nhiêu số nguyên tố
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

def dem_so_ngto(ds):
    dem=0
    for i in ds:
        if (la_so_nguyen_to(i)):
            dem+=1
    return dem

ds=list(map(int,input().split()))
print(dem_so_ngto(ds))

        