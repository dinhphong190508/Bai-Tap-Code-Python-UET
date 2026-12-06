#Viết chương trình nhập vào 1 xâu s. Đếm xem trong xâu có bao nhiêu ký tự thường
s=input()
dem=0
for i in s:
    if ord(i)>=97 and ord(i)<=122:
        dem+=1
print(dem)