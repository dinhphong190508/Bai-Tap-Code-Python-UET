#Viết chương trình vẽ hình chữ nhật bằng dấu * sử dụng chương trình con
#IN hÌNH CHỮ NHẤT ĐẶC
def hcn_dac(dai,rong):
    for i in range(rong):
        print("*"*dai)


#in hình chữ nhật rỗng
def hcn_rong(dai,rong):
    for i in range(rong):
        if i==0 or i==rong-1:  #nếu ở dòng đầu và dòng cuối
            print("*"*dai)
        else:  #nếu ở giữa , không ở dòng đầu hay dòng cuối thì có in cả khoảng trống
            print("*" + " "*(dai-2) + "*")


dai,rong=map(int,input().split())
hcn_dac(dai,rong)
print()
hcn_rong(dai,rong)