#Viết chương trình nhập vào 1 số nguyên dương n. Đếm xem n có bao nhiêu ước
n=int(input())
dem_uoc=0
for i in range(1,n+1):
    if n%i==0:
        dem_uoc+=1
print(dem_uoc)