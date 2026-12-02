#Viết chương trình nhập vào 1 mảng số nguyên có n phần tử. Tính tổng các phần tử có giá trị chẵn (nếu không có số chẵn nào trong mảng thì dòng 1 in -).
n=int(input())
k=list(map(int,input().split()))
dem=0
tong=0
for i in k:
    if i%2==0:
        tong+=i
        dem+=1
if dem==0:
    print("-")
else:
    print(tong)