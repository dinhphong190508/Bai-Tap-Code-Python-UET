#Viết chương trình nhập vào 1 xâu, kiểm tra xem xâu đó có đối xứng hay không?
#Vd:madam, tenet, 1234321; tim mit nhưng 12334321 là không đối xứng
"""n=input()
dem=len(n)
x=0
y=dem-1
for i in range(dem//2): #chỉ cần duyệt đến lặp đến phần tử giữa
    if n[x] != n[y]:
        print("No")
        break
    x+=1
    y-=1
else:
    print("Yes")"""

n=input()
if n==n[::-1]:
    print("Yes")
else:
    print("No")
