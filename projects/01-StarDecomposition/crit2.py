# Criterion 2: peel an ordered sub-multiset of parts as sinks (prefix sums s_1..s_{j-1} in S, s_0=0),
# then remaining parts (offset c=s_j) are oriented balanced: need remaining min degree >= 2*max(0,F-c).
# (c>=F: anything works.)  Remaining graph's min degree = (sum of remaining) - (largest remaining part).
import sys, json
from collections import Counter
from functools import lru_cache
k=int(sys.argv[1]); F=k*k-k
def inS(x): return x>=F or (x%k)<=(x//k)
def crit2(P):
    C=Counter(P)
    @lru_cache(None)
    def go(state, s):
        rem=[p for p,c in state for _ in range(c)]
        if not rem: return True
        if s>=F: return True
        mind=sum(rem)-max(rem)
        if mind>=2*(F-s) and (s==0 or inS(s)): return True  # balanced on remainder (remainder vertices offset s)
        if s>0 and not inS(s): return False
        for p,c in state:
            if c==0: continue
            st=dict(state); st[p]-=1
            if st[p]==0: del st[p]
            if go(tuple(sorted(st.items())), s+p): return True
        return False
    return go(tuple(sorted(C.items())),0)
L=json.load(open(f'left_k{k}.json'))
rest=[P for P in L if not crit2(tuple(P))]
print('k',k,'leftovers',len(L),'still uncovered',len(rest)); print(rest[:60])
json.dump(rest,open(f'left2_k{k}.json','w'))
