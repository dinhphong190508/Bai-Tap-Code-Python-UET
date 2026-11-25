#Viết chương trình tính tổng và tích 2 số nguyên a và b
#Một dòng có 2 số nguyên cách nhau bởi dấu cách theo thứ tự là a và b
#Tổng và tích nằm trên cùng một dòng, cách nhau bởi dấu cách.
a,b=map(int,input().split())
tong=a+b
tich=a*b
print(tong,tich)