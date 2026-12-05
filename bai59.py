#Nhập vào 1 mảng số nguyên a có n phần tử. Tìm số nguyên xuất hiện nhiều lần nhất
#trong mảng (nếu có nhiều số cùng xuất hiện nhiều nhất thì lấy số đầu tiên xuất hiện
#nhiều nhất)
n=int(input())
ds=[]
for i in range(n):
    a=int(input())
    ds.append(a)
dic={}
for b in ds:
    if b in dic:
        dic[b]+=1
    elif b not in dic:
        dic[b]=1
lon_nhat=max(dic.values())
for a ,b in dic.items():
    if b==lon_nhat:
        print(a)
        break
    
        
        