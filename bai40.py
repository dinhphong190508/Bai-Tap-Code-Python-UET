#Viết chương trình nhập vào số nguyên dương k, in ra k số chính phương đầu tiên
# 
'''k=int(input())
dem=0
ds_sochinhphuong=[]
c=0
while dem<k:
    t=c**2
    ds_sochinhphuong.append(t)
    dem+=1
    c+=1
for m in ds_sochinhphuong:
    print(m,end=" ") '''
k=int(input())
for i in range(k):
    print((i**2),end=" ")
