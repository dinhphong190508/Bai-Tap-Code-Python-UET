#phân tích một số ra thừa số nguyên tố
'''n=int(input())
d=2
dic={}
while d**2 <= n:
    while n%d==0:
        if d in dic:
            dic[d] +=1
        elif d not in dic:
            dic[d]=1
        n=n//d
    d+=1
if n>1:
    dic[n]=1
for x,y in dic.items():
    print (f"{x}^{y}",end=" ")'''

#Viết chương trình nhập vào 1 xâu. Đếm xem trong xâu đó có bao nhiêu từ
n=input()
kq=""
for i in range(len(n)):
    if n[i] != " ":
        kq+=n[i]
    else:
        if kq!="" and kq[-1] != " ":
            kq+=n[i]
dem=0
kq=kq.strip()
if kq != "":
    for y in range(len(kq)):
        if kq[y] == " ":
            dem+=1
    print(dem+1)
else:
    print(0)

