#Viết chương trình nhập vào 1 mảng số nguyên có n phần tử. Nhập vào 1 số nguyên x.
#Tìm xem trong mảng có giá trị x hay không? Nếu có thì nó ở vị trí nào? (chỉ ra vị trí đầu
#tiên tìm thấy) vd: 2 3 1 4 1; x=1 có ở vị trí 2; x= 8 là không có.
n,x=map(int,input().split())
k=list(map(int,input().split()))
for index,i in enumerate(k):
    if x in k:
        print("Yes")
        print(index)
        break
else:
    print("No")
