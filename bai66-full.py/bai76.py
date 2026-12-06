#Viết chương trình nhập vào 1 xâu s1. Đếm xem xâu s2 xuất hiện trong xâu s1 bao nhiêu lần
'''s1=input()
s2=input()
dem=0
for i in s1:
    if i==s2:
        dem+=1
print(dem)'''
#chú ý phải kiểm tra xâu có độ dài bằng s2 ở trong s1

s1=input()
s2=input()
dem=0
for i in range(len(s1)):
    if s1[i:i+len(s2)]==s2:
        dem+=1
print(dem)