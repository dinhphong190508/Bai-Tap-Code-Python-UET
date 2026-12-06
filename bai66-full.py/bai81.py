#Viết chương trình nhập vào 1 xâu s. Tìm vị trí cuối mà ký tự x xuất hiện
s=input()
x=input()
ds=[]
for i in range(len(s)):
    if s[i:i+len(x)]==x:
        ds.append(i)
if len(ds)>0:
    print(ds[-1])
else:
    print(-1)
