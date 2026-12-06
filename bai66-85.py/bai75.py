#Viết chương trình đảo ngược các ký tự từng từ trong câu vừa nhập. vd: tôi đi học -->iot id coh
n=list(map(str,input().split()))
kq=[]
for i in n:
    kq.append(i[::-1])
for m in kq:
    print(m,end=" ")
