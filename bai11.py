s=int(input())
h=int(s//3600)
du1=s-h*3600
m=int(du1//60)
du2=int(du1-(m*60))
print(h,m,du2,sep=":")
