#Nhập vào 1 mảng số nguyên a có n phần tử. Đếm số lần xuất hiện của từng số trong mảng
'''n=int(input())
ds=[]
dic={}
for i in range(n):
    a=int(input())
    ds.append(a)
for m in ds:
    if m in dic:
        dic[m]+=1
    else:
        dic[m]=1
for a ,b in dic.items():
    print(f"{a} {b}")

'''



n=int(input())
ds=[]
for x in range(n):
    a=int(input())
    ds.append(a)
for i in range(n):
    dem=0
    for j in range(n):
        if ds[i]==ds[j]:
            dem+=1

    kt=True
    for j in range(i):
        if ds[j]==ds[i]:
            kt=False
            break
    if kt==True:
        print(ds[i],dem)