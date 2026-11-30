import math
a,b,c=map(int,input().split())
p=(a+b+c)/2
dientich=math.sqrt(p*(p-a)*(p-b)*(p-c))
r=(a*b*c)/(4*dientich)
print(f"{r:.3f}")