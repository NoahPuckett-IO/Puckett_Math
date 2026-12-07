# Independent: for given n and B on the antidiagonal, maximize f_B(A) over ALL grid points A (not endpoints).
from math import comb
import sys
n=int(sys.argv[1]); As=[int(x) for x in sys.argv[2].split(',')]
P=[[comb(x+y,x) for y in range(n+1)] for x in range(n+1)]   # paths (0,0)->(x,y)
def c(dx,dy): return P[dx][dy] if dx>=0 and dy>=0 else 0
for a in As:
    B=(a,n-a); best=-1; arg=[]
    cOB=c(*B); cBT=c(n-B[0],n-B[1])
    for x in range(n+1):
        for y in range(n+1):
            if (x,y) in ((0,0),(n,n)) or (x,y)==B: continue
            v=c(x,y)*c(n-x,n-y)
            if x<=B[0] and y<=B[1]: v-=c(x,y)*c(B[0]-x,B[1]-y)*cBT
            if x>=B[0] and y>=B[1]: v-=cOB*c(x-B[0],y-B[1])*c(n-x,n-y)
            if v>best: best,arg=v,[(x,y)]
            elif v==best: arg.append((x,y))
    print(n,'B=',B,'argmax',arg)
