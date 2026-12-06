#Viết chương trình nhập vào 1 xâu s. Tìm ký tự xuất hiện nhiều lần nhất trong xâu
# (không phân biệt chữ in hay thường, không tính khoảng trắng, nếu có nhiều ký tự xuất
#hiện nhiều nhất thì lấy ký tự đầu tiên tính từ trái sang)
s=input().lower()
dic={}
for i in s:
    if i == " ":
        continue
    if i in dic:
        dic[i]+=1
    elif i not in dic:
        dic[i]=1
nhieu_nhat=max(dic.values())
for m,n in dic.items():
    if n==nhieu_nhat:
        print(f"{m}:{n}")
        break
    
