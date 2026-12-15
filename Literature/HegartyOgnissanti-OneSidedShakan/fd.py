# max D_h over sets meeting all 4 residue classes mod 4 (FD), A ⊆ [0,S], 0 in A
import sys
from collections import defaultdict
S=int(sys.argv[1]); H=int(sys.argv[2])
best=defaultdict(lambda:(-99,None))
def rec(A,i):
    if i>S:
        if len(set(a%4 for a in A))<4: return
        W=set(4*a-b for a in A for b in A)
        for h in range(H+1):
            D=4*len(A)+sum(a<h for a in A)-sum(w>-h for w in W)
            if D>best[h][0]: best[h]=(D,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for h in sorted(best): print(h,best[h])
