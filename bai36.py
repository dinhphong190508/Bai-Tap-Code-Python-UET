#Tìm UCLN của 2 số nguyên dương a, b
a,b=map(int,input().split())
while a!=b:
    if a>b:
        a=a-b
    elif b>a:
        b=b-a
print(a)