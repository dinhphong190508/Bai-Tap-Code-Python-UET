#Viết chương trình thay thế tất cả các từ x trong một chuỗi s thành từ y.Vd: s= ‘anh co
#biet la em rat ghet anh lam khong?’; x= ‘anh’; y= ‘em’ -->s= ‘em co biet la em rat ghet
#em lam khong?’
n=input()
a=input()
b=input()
kq=[]
for tu in n.split():
    if tu == a:
        kq.append(b)
    else:
        kq.append(tu)
print(kq)
print(" ".join(kq))   #ghép các phần tử trong kết quả lại ,cách nhau bởi dấu cách