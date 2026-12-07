# D_h(A) = 4|A| + |A∩[0,h)| - #{w in 4A-A : w > -h}, max over A ⊆ [0,S] with 0 in A
import sys
from itertools import combinations
S=int(sys.argv[1]); H=int(sys.argv[2])
best=[(-99,None)]*(H+1)
def rec(A,i):
    if i>S:
        W=set(4*a-b for a in A for b in A)
        for h in range(H+1):
            D=4*len(A)+sum(1 for a in A if a<h)-sum(1 for w in W if w>-h)
            if D>best[h][0]: best[h]=(D,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for h in range(H+1): print(h,best[h])
