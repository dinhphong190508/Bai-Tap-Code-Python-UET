#Viết chương trình nhập vào 2 số nguyên m và n (m<n). Tính trung bình cộng các số
#nguyên tố từ m đến n. Nếu không có số nào thì in dấu -
m,n=map(int,input().split())
dem=0
ds_so_nguyento=[]
trungbinh=0
for i in range(m,n+1):
    if i <2 :
        continue

    for x in range(2,i):
        if i%x==0:
            break
    else:
        dem+=1
        ds_so_nguyento.append(i)
if dem==0:
    print("-")
else:
    trungbinh=sum(ds_so_nguyento)/len(ds_so_nguyento)
    print(f"{trungbinh:.2f}")