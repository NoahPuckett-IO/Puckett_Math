# Comparison principle: for all t, #{w in 4A-A : w>t} >= #{w in (4A-{0,1,2,3}) ∪ (-A) : w>t} - C.  Find max deficit.
import sys
from collections import defaultdict
S=int(sys.argv[1]); worst=defaultdict(lambda:(-99,None))
def rec(A,i):
    if i>S:
        W=set(4*a-b for a in A for b in A); R=set(4*a-j for a in A for j in range(4))|set(-b for b in A)
        s=A[-1]
        for t in range(-s-2,4*s+2):
            d=sum(1 for x in R if x>t)-sum(1 for x in W if x>t)
            k='t<=0' if t<=0 else 't>0'
            if d>worst[(k,min(len(A),6))][0]: worst[(k,min(len(A),6))]=(d,t,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for k in sorted(worst): print(k,worst[k])
