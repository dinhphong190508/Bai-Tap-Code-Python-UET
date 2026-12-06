#Áp dụng tính: F(x) = a1.x^n1+ a2.x^n2+ a3.x^n3… +ak.x^nk.
#Dòng 1 là 2 số nguyên k và x cách nhau một dấu cách; k dòng tiếp theo, mỗi dòng gồm 2 số theo thứ tự là ak và nk
#Giá trị của F(x)

"""k,x=map(int,input().split())
ds=[]
for i in range(k):
    ak,nk=map(int,input().split())
    so_hang=ak*(x**nk)
    ds.append(so_hang)
print(int(sum(ds)))"""

#dùng hàm
def tinh_fx(k,x):
    tong=0
    for i in range(k):
        ak,nk=map(int,input().split())
        tong+= ak*(x**nk)
    return tong

k,x=map(int,input().split())
print(tinh_fx(k,x))
