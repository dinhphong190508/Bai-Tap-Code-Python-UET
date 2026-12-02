#Viết chương trình nhập vào 1 mảng số nguyên có n phần tử. Đếm xem trong mảng có bao nhiêu số dương
n=int(input())
k=list(map(int,input().split()))
dem_chan=0
for j in k:
    if j%2==0:
        dem_chan+=1
print(dem_chan)