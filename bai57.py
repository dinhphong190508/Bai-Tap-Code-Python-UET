#Nhập vào 1 mảng số nguyên a. Đếm xem trong mảng có bao nhiêu số nguyên khác nhau
'''n=int(input())
ds=[]
dic={}
dem=0
for i in range(n):
    a=int(input())
    ds.append(a)
for m in ds:
    if m in dic:
        dic[m]+=1
    else:
        dic[m]=1
for t in dic.values():
    if t!=0:
        dem+=1
print(dem)
'''




#dùng set ngắn hơn
'''
n=int(input())
ds=[]
for i in range(n):
    a=int(input())
    ds.append(a)
print(len(set(ds)))
'''


n=int(input())
ds=[]
for i in range(n):
    a=int(input())
    ds.append(a)
dem=0
for a in range(n):
    kt=True
    for b in range(a):  #kiểm tra các số đằng khác ds[a]
        if ds[a]==ds[b]:
            kt=False
            break
    if kt==True:
        dem+=1
print(dem)
    
