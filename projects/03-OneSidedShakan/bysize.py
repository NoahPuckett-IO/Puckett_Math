import sys
from collections import defaultdict
S=int(sys.argv[1]); H=int(sys.argv[2])
best=defaultdict(lambda:(-99,None))
def rec(A,i):
    if i>S:
        W=set(4*a-b for a in A for b in A); n=len(A)
        for h in range(H+1):
            D=4*n+sum(a<h for a in A)-sum(w>-h for w in W)
            if D>best[(n,h)][0]: best[(n,h)]=(D,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for n in range(1,S+2):
    print(n,[best[(n,h)][0] for h in range(H+1)], best[(n,0)][1])
