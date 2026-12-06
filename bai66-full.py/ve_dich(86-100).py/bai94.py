#Viết chương trình nhập vào 2 phân số. Thực hiện cộng trừ nhân chia 2 phân số đã
#nhập, nếu kết quả là phân số lớn hơn 1 thì hiển thị bằng hỗn số, ngược lại kết quả là phân số tối giản

#Gồm 2 dòng, mỗi dòng có 2 số cách nhau bởi dấu cách theo thứ tự là tử số và mẫu số
#Gồm 4 phân số theo thứ tự là kết quả +, -, *, /; nằm trên 4 dòng theo định dạng: tử/mẫu, nếu là hổn số thì in theo dạng: phần nguyên,tử/mẫu
#import math
#bài toán nhỏ 1 : tìm ước chung lớn nhất của a,b
def ucln(a,b):
    while b != 0:
        a,b=b,a%b
    return abs(a)

#bài toán nhỏ 2:rút gọn phân số
def rut_gon(tu,mau):
    u=ucln(tu,mau)
    return tu//u,mau//u

#bai taon nho 3:chuyển thành hỗn số
def hien_thi(tu,mau):
    tu,mau=rut_gon(tu,mau)
    if abs(tu)>mau:
        phan_nguyen = tu//mau
        tu_moi=tu%mau
        if tu_moi==0:
            return str(phan_nguyen)
        return f"{phan_nguyen},{tu}/{mau}"
    return f"{tu}/{mau}"

def cong(a,b,c,d):
    tu=a*d+b*c
    mau=b*d
    return hien_thi(tu,mau)
def tru(a,b,c,d):
    tu=a*d-b*c
    mau=b*d
    return hien_thi(tu,mau)
def nhan(a,b,c,d):
    tu=a*c
    mau=b*d
    return hien_thi(tu,mau)
def chia(a,b,c,d):
    tu=a*d
    mau=b*c
    return hien_thi(tu,mau)

tu1,mau1=map(int,input().split())
tu2,mau2=map(int,input().split())

print(cong(tu1,mau1,tu2,mau2))
print(tru(tu1,mau1,tu2,mau2))
print(nhan(tu1,mau1,tu2,mau2))
print(chia(tu1,mau1,tu2,mau2))
