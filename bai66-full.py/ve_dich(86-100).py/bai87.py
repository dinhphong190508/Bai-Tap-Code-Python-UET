#Viết chương trình con kiểm tra 1 số nguyên nhập từ bàn phím có chia hết cho 5 hay không?
def chia_het_5(n):
    if n%5==0:
        return "Yes"
    else:
        return "No"

n=int(input())
print(chia_het_5(n))