'''n=input()
print(n.lower())'''

#không dùng hàm có sẵn , chuyển từ chữ hoa sang chữ thường
n=input()
kq=""
for c in n:
    if 'A' <= c <= 'Z':
        kq+= chr(ord(c)+32)
    else:
        kq+=c
print(kq)