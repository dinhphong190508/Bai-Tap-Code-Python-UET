tbhk1,tbhk2=map(float,input().split())

tbcn=(tbhk1+tbhk2*2)/3
if (tbhk1<0 or tbhk1>10) or( tbhk2<0 or tbhk2 >10):
    exit()
if tbcn>=8:
    print("Gioi")
elif tbcn>=6.5:
    print("Kha")
elif tbcn>=5.0:
    print("trung binh")
elif tbcn>=3.5:
    print("Yeu")
else:
    print("Kem")