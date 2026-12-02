#Viết chương trình nhập vào số nguyên dương k, in ra k số nguyên tố đầu tiên
"""for i in range(2,100):
    for j in range(2,i):
        if i%j==0:
            break
    else:                                SAI
        dem+=1
        ds_so_nguyento.append(i)
for m in range(k):
    print(ds_so_nguyento[m],end=" ")"""
k=int(input())
dem=0
ds_so_nguyento=[]
i=2
while dem<k:
    for j in range(2,i):
        if i%j==0:
            break
    else: #chỉ chạy khi không gặp break
        dem+=1
        ds_so_nguyento.append(i)
    i+=1
for m in range(k):
    print(ds_so_nguyento[m],end=" ")