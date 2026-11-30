n=float(input())

if n==1:
    gia=12000
elif n>=2 and n<=30:
    gia=12000+(n-1)*10000
elif n>30:
    gia=12000+29*10000+(n-30)*9000
print(int(gia))