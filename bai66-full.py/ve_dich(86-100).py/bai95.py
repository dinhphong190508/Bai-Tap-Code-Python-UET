#Viết chương trình con tính tổng các phần tử trong 1 mảng, áp dụng tính trung bình cộng các số trong mảng
def tong_mang(ds):
    tong=0
    for i in ds:
        tong+=i
    return tong

def tbc_mang(ds):
    tbc=tong_mang(ds)/len(ds)
    return f"{tbc:.1f}"

ds=list(map(int,input().split()))
print(tbc_mang(ds))