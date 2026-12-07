import sys
from math import comb
L=int(sys.argv[1])
from collections import Counter
def I_count(l):
    p=Counter()
    for a in range(l):
        for b in range(a+1,l): p[a^b]+=1
    return sum(v*(v-1)//2 for v in p.values())//3
I=[I_count(l) for l in range(L+1)]
H=[0]*(L+1)
arg=[0]*(L+1)
for l in range(2,L+1):
    best=-1
    for l1 in range(1,l//2+1):
        l0=l-l1
        cross=min((l0//2)*comb(l1,2),(l1//2)*comb(l0,2))
        v=H[l0]+H[l1]+cross
        if v>best: best=v;arg[l]=l1
    H[l]=best
bad=[(l,I[l],H[l],arg[l]) for l in range(L+1) if H[l]!=I[l]]
print('mismatches',bad[:12],'count',len(bad))
