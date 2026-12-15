# invariant test: Phi(B,h) = D_h(B) - runs of (4B-B) ∩ (-h, inf)   (runs = maximal blocks of consecutive integers)
import sys, itertools
from collections import defaultdict
def W(B): return sorted(set(4*a-b for a in B for b in B))
def D(B,h,w): return 4*len(B)+sum(x<h for x in B)-sum(1 for x in w if x>-h)
def runs(w,h):
    xs=[x for x in w if x>-h]; return sum(1 for i,x in enumerate(xs) if i==0 or xs[i-1]!=x-1)
S=int(sys.argv[1]); best=defaultdict(lambda:(-99,None))
def rec(B,i):
    if i>S:
        w=W(B)
        for h in (0,1,2,4,8,100):
            v=D(B,h,w)-runs(w,h); k=min(len(B),8)
            if v>best[k][0]: best[k]=(v,h,list(B))
        return
    rec(B,i+1); B.append(i); rec(B,i+1); B.pop()
rec([0],1)
for k in sorted(best): print('|B|',k if k<8 else '>=8','max D-runs',best[k])
