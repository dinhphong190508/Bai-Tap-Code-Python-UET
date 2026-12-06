#Viết chương trình nhập vào 1 xâu. Đổi ký tự đầu từ thành chữ in hoa
'''n=input()
#n[0]=n[0].upper() báo lỗi vì không được sửa trực tiếp trên xâu kí tự
#phải ghép vào xâu cũ
n=n[0].upper() + n[1:]
print(n)'''





#kết hợp chỉ xoá khoảng trắng ở giữa ,và đổi chữ cái đầu tiên thành chữ in hoa
n=input()
i=0
while n[i] == " ":
    i+=1
j=len(n)-1
while n[j] == " ":
    j-=1
kq=""
for m in range(i,j+1):
    if n[m] != " ":
        kq+=n[m]
n_new=n[:i] + kq[0].upper() + kq[1:] + n[j+1:]
print(n_new)
