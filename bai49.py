#Viết chương trình nhập vào 1 mảng số nguyên có n phần tử. Tìm phần tử lớn nhất đầu tiên trong mảng và vị trí của phần tử lớn nhất đó
n=int(input())
k=list(map(int,input().split()))
lon_nhat=k[0]
for ind,i in enumerate(k):
    if i>=lon_nhat:
        lon_nhat=i
        j=ind
print(lon_nhat,j)
