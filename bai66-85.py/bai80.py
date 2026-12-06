#Viết chương trình nhập vào 1 xâu s. Tìm vị trí đầu tiên mà ký tự x xuất hiện,không có in -1
s=input()
x=input()
for i in range(len(s)):
    if s[i:i+len(x)]==x:
        print(i)
        break
else:
    print("-1")