# delta(A,h) = 4|V| + |V∩[0,h)| - #{w in 4A-A, w>-h, w not in 4L-L},  L = A∩[0,(s-h)/4], V = A\L
import sys
from collections import defaultdict
S=int(sys.argv[1]); H=int(sys.argv[2])
best=defaultdict(lambda:(-999,None))
def rec(A,i):
    if i>S:
        s=A[-1]
        W=set(4*a-b for a in A for b in A)
        for h in range(H+1):
            L=[a for a in A if 4*a<=s-h]; V=[a for a in A if 4*a>s-h]
            WL=set(4*a-b for a in L for b in L)
            G=sum(1 for w in W if w>-h and w not in WL)
            d=4*len(V)+sum(v<h for v in V)-G
            k=(min(len(L),6),)
            if d>best[k][0]: best[k]=(d,h,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for k in sorted(best): print('|L|>=' if k[0]==6 else '|L|=',k[0],best[k])
