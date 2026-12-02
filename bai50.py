#Viết chương trình nhập vào 1 mảng số nguyên có n phần tử. Sắp xếp mảng theo thứ tự tăng dần
n=int(input())
k=list(map(int,input().split()))
for i in range(0,len(k)-1):
    for j in range(i+1,len(k)):
        if k[i]>k[j]:
            tam=k[i]
            k[i]=k[j]
            k[j]=tam
print(k)