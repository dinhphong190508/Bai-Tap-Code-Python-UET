#Viết chương trình nhập vào 1 số nguyên dương n. Cho biết n có phải là số nguyên tố
#hay không? Số nguyên tố là số chỉ chia hết cho 1 và chính nó (chỉ có 2 ước)
n=int(input())
flag=True
if n<2:
    flag=False
for i in range(2,n):
    if n%i==0:
        flag = False
        break
if flag==True:
    print("Yes")
else:
    print("No")