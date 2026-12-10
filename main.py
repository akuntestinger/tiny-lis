import os;from bisect import*
f,=os.listdir('/input');a=map(int,open('/input/'+f).read().split());g=open('/output/'+f[:-2]+'out','w')
for _ in range(next(a)):
 s=[]
 for _ in range(next(a)):j=bisect_left(s,x:=next(a));s[j:j+1]=x, # least tail per length
 print(len(s),file=g)