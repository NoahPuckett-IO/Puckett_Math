# "bad" sets: every nonzero a has gain(a) = Pi(A,h) - Pi(A\{a},h) < 4 + [a<h].  Report sizes and examples.
import sys
S=int(sys.argv[1]); H=int(sys.argv[2])
def Pi(A,h):
    return len(set(w for w in (4*a-b for a in A for b in A) if w>-h))
from collections import defaultdict
stats=defaultdict(int); ex={}
def rec(A,i):
    if i>S:
        if len(A)<2: return
        for h in range(H+1):
            p=Pi(A,h)
            if all(p-Pi([x for x in A if x!=a],h) < 4+(a<h) for a in A if a):
                key=(h,len(A)); stats[key]+=1
                D=4*len(A)+sum(a<h for a in A)-p
                if key not in ex or D>ex[key][0]: ex[key]=(D,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for k in sorted(stats): print(k,stats[k],ex[k])
