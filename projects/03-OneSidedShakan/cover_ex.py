import sys
from collections import Counter
from rules import rule
S=int(sys.argv[1]); c=Counter(); bad=[]
def rec(A,i):
    if i>S:
        if len(A)>=5:
            r=rule(A); c[r]+=1
            if r is None: bad.append(list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1); print(dict(c)); print(bad[:10])
