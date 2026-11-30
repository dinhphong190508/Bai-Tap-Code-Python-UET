'''while True:
    n=int(input())
    if n<=0 or n>150:
        print("nhập lại tuổi hợp lý !")
    else:
        break'''
#nếu muốn nhậP lỗi mà thoát luôn chưƠng trình
n=int(input())
if n<=0 or n>150:
    exit()
    
if n>0 and n<=11:
    print("Thieu nhi")
elif n<=25:
    print("Thieu nien")
elif n<=50:
    print("Trung niên")
else:
    print("Lao nien")

    
