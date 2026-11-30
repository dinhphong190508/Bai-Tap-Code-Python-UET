n=input()
dem=len(n)
if dem!=5:
    exit()

tong_chu_so=0
for i in n:
    tong_chu_so+=int(i)
mod=tong_chu_so%10
print(mod)
if mod==9:
    print("may man")
else:
    print("Khong may man")

