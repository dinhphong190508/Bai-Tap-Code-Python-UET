#Viết chương trình nhập vào 1 xâu s. Đếm xem trong xâu s có bao nhiêu ký tự khác nhau
s=input()
dic={}
for i in s:
    if i in dic:
        dic[i]+=1
    elif i not in dic:
        dic[i]=1
dem=0
for m in dic.keys():
    dem+=1
print(dem)

'''
gọn hơn dùng set
s=input()
print(len(set(s)))
'''