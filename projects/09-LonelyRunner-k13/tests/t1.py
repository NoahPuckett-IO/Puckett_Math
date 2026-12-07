import sys, itertools, time
sys.path.insert(0, '.')
import numpy as np
from lrc import *

def brute_level1(k, p):
    n=(p-1)//2
    cov={s:{a for a in range(1,n+1) if (k+1)*fold(a*s,p)<p} for s in range(1,n+1)}
    full=set(range(1,n+1))
    res=set()
    for M in itertools.combinations_with_replacement(range(1,n+1),k):
        U=set().union(*[cov[s] for s in M])
        if U==full: res.add(canon_set(M,p))
    return res, cov

def from_covers(k,p,cov):
    n=(p-1)//2
    covers,nodes=all_minimal_covers(k,p)
    res=set()
    for C in covers:
        s=len(C)
        for ext in itertools.combinations_with_replacement(range(1,n+1),k-s):
            res.add(canon_set(tuple(C)+ext,p))
    return res, covers

for k,p in [(3,11),(3,13),(4,11),(4,13),(4,17),(4,19),(5,13),(5,17),(5,19),(5,23),(6,17),(6,19),(6,23),(7,19),(7,23)]:
    t=time.time()
    b,cov=brute_level1(k,p)
    f,covers=from_covers(k,p,cov)
    # minimal covers found exactly once?
    dup=len(covers)-len(set(covers))
    print(k,p,len(b),len(f),b==f,'dup',dup, round(time.time()-t,2))
