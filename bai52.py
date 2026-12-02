#Nhập vào 1 mảng số nguyên a. Tính trung bình các số nguyên tố trong mảng
a=list(map(int,input().split()))
tb=0
tong=0
dem=0
for i in a:
    if i<2:continue
    for j in range(2,i):
        if i%j==0:
            break
    else:
        tong+=i
        dem+=1
if dem==0:
    print("-")
else:
    tb=tong/dem
    print(f"{tb:.2f}")
    