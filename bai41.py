#Viết chương trình nhập vào 1 mảng số nguyên có n phần tử. Tính tổng các phần tử của mảng đó.
n=int(input())
k=list(map(int,input().split()))
if len(k)!=n:
    exit()
tong=0
for i in k:
    tong+=i
print(tong)
