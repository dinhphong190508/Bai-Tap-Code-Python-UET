'''Viết chương trình kiểm tra 1 số nguyên n có phải là số chính phương hay không? Số
chính phương là số tự nhiên bằng bình phương của tự nhiên. Vd n=9 là số chính
phương vì 9=3**2; n=5 không là số chính phương vì không có số tự nhiên nào bình
phương lên bằng 5'''
n=int(input())
import math
if n<1:
    exit()
for i in range(1,int(math.sqrt(n)+1)): #trong range phải là số nguyên
    if (i)**2==n:
        print("Yes")
        break
else:
    print("No")