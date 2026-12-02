#Viết chương trình nhập vào 1 mảng số nguyên có n phần tử. Đếm xem trong dãy số có bao nhiêu số dương, bao nhiêu số âm? In ra dãy các số dương, dãy các số âm.
n=int(input())
k=list(map(int,input().split()))
dem_duong=0
dem_am=0
ds_duong=[]
ds_am=[]
for i in k:
    if i>0:
        dem_duong+=1
        ds_duong.append(i)
    if i<0:
        dem_am+=1
        ds_am.append(i)
print(dem_duong,dem_am)
if len(ds_duong)==0:
    print("-")
else:
    for x in ds_duong:
        print(x,end=" ")
print()
if len(ds_am)==0:
    print("-")
else:
    for y in ds_am:
        print(y,end=" ")


