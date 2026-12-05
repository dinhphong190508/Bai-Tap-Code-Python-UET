#Viết chương trình nhập vào 1 xâu. Xoá các khoảng trắng thừa ở giữa câu
#xoá tất cả dấu cách ở giữa
'''n=input()
i=0
while n[i] == " ":
    i+=1
j=len(n)-1
while n[j] ==" ":
    j-=1
kq=""
for m in range(i,j+1):
    if n[m] != " ":
        kq+=n[m]
print(n[:i] + kq + n[j+1:])'''


#chỉ xoá dấu cách thừa
n=input()
kq=""
for i in range(len(n)):
    if n[i] != " ":
        kq+=n[i]
    else:
        if kq != "" and kq[-1] !=" ":
            kq+=n[i]
print(kq)

