import math
a,b,c=map(int,input().split())
if a+b>c and a+c>b and b+c>a:
    cv=a+b+c
    p=cv/2
    dientich=math.sqrt(p*(p-a)*(p-b)*(p-c))
    print("Day la 3 canh cua tam giac")
    print(cv,dientich)
else:
    print("Day khong phai la 3 canh cua tam giac")
