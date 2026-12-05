#Nhập vào 1 mảng số nguyên a có n phần tử. Tính trung bình cộng các số chính phương trong mảng
"""
a=list(map(int,input().split()))
d=0
ds=[]
while d < (int((max(a)**0.5)+1)):
    for i in a:
        if d**2==i:
            ds.append(i)
    d+=1
tbc=0
if len(ds)!=0:
    tbc=sum(ds)/len(ds)
print(tbc)"""

import math
a=list(map(int,input().split()))
ds=[]
for i in a:
    if i>=0 and math.isqrt(i)**2==i:
        ds.append(i)
if len(ds) !=0:
    tbc=sum(ds)/len(ds)
    print(tbc)