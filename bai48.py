n=int(input())
k=list(map(int,input().split()))
tong_5=0
ds=[]
for i in k:
    if i %5==0:
        tong_5+=i
        ds.append(i)
if len(ds)==0:
    print("-")
else:
    for m in ds :
        print(m,end=" ")
print()
print(tong_5)

