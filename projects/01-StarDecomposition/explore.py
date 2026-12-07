# k fixed. Classify complete multipartite graphs (all parts <= F-1, F=k^2-k, sigma>=k^2, min degree < 2F)
# by a fast sufficient criterion: some ordering of parts whose prefix sums s_1..s_{r-1} all lie in S
# (S = {a k + b(k+1)}); prefix sums >= F are automatically fine.  Leftovers go to an exact CP-SAT check.
import sys, itertools
from functools import lru_cache
k=int(sys.argv[1]); F=k*k-k
def inS(x): return x>=F or (x%k)<= (x//k)
def parts(n, maxp):
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for rest in parts(n-p,p): yield (p,)+rest
def prefix_ok(P):
    # DFS over multiset of parts: choose next part so that running sum stays in S (until >=F)
    from collections import Counter
    C=Counter(P); total=sum(P)
    @lru_cache(None)
    def go(state, s):
        if s>=F: return True
        rem=dict(state)
        if sum(c for c in rem.values())==1: return True   # last part: its prefix isn't needed
        for p in list(rem):
            if rem[p]==0: continue
            ns=s+p
            if ns>=F or inS(ns):
                r2=dict(rem); r2[p]-=1
                if go(tuple(sorted(r2.items())), ns): return True
        return False
    return go(tuple(sorted(C.items())),0)
left=[]; tot=0
for N in range(2, 3*F+2):
    for P in parts(N, F-1):
        if len(P)<2: continue
        if 2*N-P[0]-P[1]<k*k: continue
        if N-P[0]>=2*F: continue
        tot+=1
        if not prefix_ok(P): left.append(P)
print('k',k,'cases',tot,'not covered by part-prefix ordering',len(left))
import json; json.dump(left,open(f'left_k{k}.json','w'))
print(left[:40])
