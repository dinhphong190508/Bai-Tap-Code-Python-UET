#Nhập vào 1 mảng số nguyên a. In ra các số nguyên tố trong mảng và tổng của chúng
k=list(map(int,input().split()))
tong=0
ds=[]
for i in k:
    if i<2:continue
    for j in range(2,i):
        if i%j==0:
            break
    else:
        ds.append(i)
        tong+=i
if len(ds)==0:
    print("-")
else:
    for m in ds:
        print(m,end=" ")
print()
print(tong)
