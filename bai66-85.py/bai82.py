#Viết chương trình nhập vào 1 xâu s. Đếm xem trong xâu có bao nhiêu ký tự in hoa
s=input()
dem=0
for i in s:
    if ord(i)>=65 and ord(i)<=90:  #A là 65 , Z là 90,
        dem+=1
print(dem)