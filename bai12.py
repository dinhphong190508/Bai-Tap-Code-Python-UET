#code đơn giản
"""n=int(input())
dau2=n//10
cuoi2=n%100
print(f"{dau2:02d} {cuoi2:02d}")"""

#dùng chuỗi
n=input()
dau=n[:2] #lấy chuỗi từ vị trí 0 đến trước vị trí 2
cuoi=n[-2:] #lấy 2 vị trí từ cuối
print(dau,cuoi)
#[start:stop:step] ,   [x:] ;à lấy từ vị trí x đến hết chuỗi

