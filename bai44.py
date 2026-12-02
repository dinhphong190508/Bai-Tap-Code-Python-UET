#Viết chương trình nhập vào 1 mảng số nguyên có n phần tử. Tính tổng các phần tử ở vị trí chẵn
n=int(input())
k=list(map(int,input().split()))
tong_chan=0
for index,j in enumerate(k):
    if index%2==0:
        tong_chan+=j
print(tong_chan)