a,b,c=map(int,input().split())
if a>b and a>c:
    print(a)
elif b>c and b>a:
    print(b)
elif c>b and c>a : 
    print(c)
elif a==b==c:
    print("=")