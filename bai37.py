#Hai số nguyên dương m và n trên cùng 1 dòng theo thứ tự là tử và mẫu của 1 phân số,
#cách nhau bởi dấu cách.
#Phân số đã rút gọn theo thứ tự tử và mẫu cách nhau bởi dấu /
t,m=map(int,input().split())
t0=t
m0=m
'''if m==0:
    exit()
if m>t:
    while t!=0:
        m,t=t,m%t
    print(f"{t0//m}/{m0//m}")
if t>m:
    while m!=0:
        t,m=m,t%m
    print(f"{t0//t}/{m0//t}")'''
while m!=0:
    t,m=m,t%m
print(f"{t0//t}/{m0//t}")
