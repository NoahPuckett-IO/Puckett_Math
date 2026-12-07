# test: D_h(A) <= max_j D_{h'_j}(Bhat_j), h'_j = ceil(3 mu_j + (3j+h)/4), for A with >=2 residue classes
import sys
from math import ceil
from collections import Counter
S=int(sys.argv[1]); H=int(sys.argv[2])
def D(A,h):
    W=set(4*a-b for a in A for b in A); return 4*len(A)+sum(a<h for a in A)-sum(w>-h for w in W)
viol=Counter(); ex={}
def rec(A,i):
    if i>S:
        cls={}
        for a in A: cls.setdefault(a%4,[]).append((a-a%4)//4)
        if len(cls)<2: return
        for h in range(H+1):
            dA=D(A,h); mx=-99
            for j,B in cls.items():
                mu=min(B); Bh=[b-mu for b in B]; hp=ceil(3*mu+(3*j+h)/4)
                mx=max(mx,D(Bh,hp))
            if dA>mx:
                k=(len(cls),dA-mx,len(A)); viol[k]+=1; ex.setdefault(k,(h,list(A)))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for k in sorted(viol): print('classes,excess,|A|',k,viol[k],ex[k])
