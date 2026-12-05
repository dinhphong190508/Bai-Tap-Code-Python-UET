#Viết chương trình đổi tất cả ký tự trong 1 chuỗi thành ký tự in hoa
'''n=input()
print(n.upper())'''

#'a' là 97
#'A' là 65
print(ord('a'))   #chuyển từ kí tự sang số dùng ord
print(chr(97))  #chuyển từ số sang kí tự dùng chr
#chuyển từ thường sang hoa thì trừ số đi 32
n=input()
kq=""
for i in n:
    if 'a' <= i <='z':
        kq+=chr(ord(i)-32)
    else:
        kq+=i
print(kq)
