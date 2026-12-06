#Viết chương trình nhập vào 1 xâu s. Đếm xem trong xâu s mỗi ký tự xuất hiện bao nhiêu lần (không phân biệt chữ in hay thường, đếm cả khoảng trắng )
s=input().lower()
dic={}
for i in s:
    if i in dic:
        dic[i]+=1
    elif i not in dic:
        dic[i]=1
for m,n in dic.items():
    print(f"{m}:{n}",end=" ")