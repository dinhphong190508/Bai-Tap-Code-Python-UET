n=int(input())
if n<0 or n>1000000 or n%1000!=0:
    exit()
to5=n//5000
du1=n-to5*5000
to2=du1//2000
du2=du1-to2*2000
to1=du2//1000
print(to5,to2,to1)