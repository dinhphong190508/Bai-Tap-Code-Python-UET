#Viết chương trình con tính tổng các phần tử chẵn trong 1 mảng, áp dụng tính trung bình cộng các số chẵn trong mảng
def tong_mang(ds):
    tong=0
    dem=0
    for i in ds:
        if i%2==0:
            tong+=i
            dem+=1
    return tong,dem
def chia(a,b):
    return a/b


def tbc_chan(ds):
    tong,dem=tong_mang(ds)
    if dem != 0:
        tbc=chia(tong,dem)
        return f"{tbc:.2f}"
    return 0

n=int(input())
ds=list(map(int,input().split()))
print(tbc_chan(ds))
