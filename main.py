# Tiny LIS: shortest Python subsequence solver.
# Approach: patience sorting. `s` holds the smallest possible tail of an
# increasing subsequence of each length seen so far; for each new value x,
# bisect_left finds the first tail >= x and replaces it, so len(s) is the
# LIS length after every element. O(n log n) per case, O(n) memory.
import os
from bisect import*
f,=os.listdir('/input');a=map(int,open('/input/'+f).read().split());g=open('/output/'+f[:-2]+'out','w')
for _ in range(next(a)):
 s=[]
 for _ in range(next(a)):j=bisect_left(s,x:=next(a));s[j:j+1]=x,
 print(len(s),file=g)