#Viết chương trình tính chu vi và diện tích của tam giác, với đoạn nhập 3 cạnh là 1 thủ tục, đoạn tính chu vi là 1 hàm, đoạn tính diện tích là 1 hàm.
#Là chu vi và diện tích nằm trên cùng một dòng, cách nhau bởi dấu cách, chu vi làm tròn đến 1 chữ số thập phân, diện tích làm tròn đến 3 chữ số thập phân
import math
def chu_vi(a,b,c):
    return (a+b+c)
def dien_tich(a,b,c):
    p=chu_vi(a,b,c)/2
    s=math.sqrt(p*(p-a)*(p-b)*(p-c))
    return s

a,b,c=map(float,input().split())
print(f"{chu_vi(a,b,c):.1f} {dien_tich(a,b,c):.3f}")


