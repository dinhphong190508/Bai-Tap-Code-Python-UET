#Viết chương trình nhập vào 2 số nguyên m và n (m<n). Đếm xem trong các số nguyên
#từ m đến n, có bao nhiêu số nguyên tố
m,n=map(int,input().split())
#flag=True để flag ngoài vòng lặp thì khi gặp một số nguyên tố , flag đổi thành False,khi đó các số tiếp theo không đếm được
dem=0
for i in range(m,n+1):
    flag=True
    if i<2: #phải có trường hợp i <2
        flag=False
    for x in range(2,i):
        if i%x==0:
            flag=False
            break
    if flag==True:
        dem+=1
print(dem)
'''
m,n=map(int,input().split())
dem=0

for i in range(m,n+1):
    if i<2:
        continue #bỏ qua lần lặp hiện tại và đến lần tiếp theo

    for x in range(2,i):
        if i%x==0:
            break
    else:
        dem+=1

print(dem)'''
