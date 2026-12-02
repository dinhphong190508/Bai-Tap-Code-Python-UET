#Viết chương trình nhập vào 1 số nguyên dương n. In ra số lượng số chia hết
#cho 3 trong các số từ 1 đến n
n=int(input())
dem=0
for i in range(1,n+1):
    if i%3==0:
        dem+=1
print(dem)