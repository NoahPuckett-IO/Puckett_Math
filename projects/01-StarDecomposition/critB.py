# Criterion B (exact, constructive): pick part-uniform targets t_i in S (allowed set for vertices of part i),
# such that sum_i n_i t_i = |E|, then verify Hakimi's condition exactly for complete multipartite graphs:
# an orientation with outdegrees t exists iff sum t = |E| and for all X: sum_X t >= e(G[X]).
# For part-uniform targets, the worst X for a given profile (x_1..x_r vertices taken from each part) is determined by
# counts; e(G[X]) = (sum x)^2/2 - sum x_i^2/2 and sum_X t = sum x_i t_i.  We check all profiles 0<=x_i<=n_i.
# Also allow two target values per part (split parts) to reach the exact edge sum.
import sys, json, itertools
from functools import lru_cache
k=int(sys.argv[1]); F=k*k-k
def inS(x): return x>=0 and (x>=F or (x%k)<=(x//k))
def hakimi_ok(P, T):
    # P: part sizes; T: list per part of list of targets (len n_i), vertices in a part sorted by target ascending.
    # For each part, taking the x_i smallest-target vertices minimizes sum_X t for given counts.
    pref=[]
    for n,ts in zip(P,T):
        s=[0]
        for t in sorted(ts): s.append(s[-1]+t)
        pref.append(s)
    # DP over parts: need min over profiles of [sum_i pref_i(x_i) - e(x)] >= 0, e(x)=( (sum x)^2 - sum x^2 )/2
    # e depends on sum x and sum x^2 -> do DP over (sum x) keeping min of sum_i [pref_i(x_i) + x_i^2/2]
    N=sum(P); INF=10**18
    best={0:0.0}
    for i,n in enumerate(P):
        nb={}
        for s,v in best.items():
            for x in range(n+1):
                val=v+pref[i][x]+x*x/2
                if nb.get(s+x,INF)>val: nb[s+x]=val
        best=nb
    return all(v - s*s/2 >= -1e-9 for s,v in best.items())
def critB(P):
    N=sum(P); E=(N*N-sum(p*p for p in P))//2
    # candidate targets per part: S-values within [0,d_i]; try near-balanced choices
    opts=[]
    for p in P:
        d=N-p
        cand=[t for t in range(0,d+1) if inS(t)]
        cand.sort(key=lambda t: abs(t-d/2))
        opts.append(cand[:6])
    # search assignments: each part uses up to two adjacent target values a<=b with counts; keep it simple:
    # enumerate one value per part, then fix the sum by splitting one part between two values.
    r=len(P)
    for combo in itertools.product(*[o[:4] for o in opts]):
        tot=sum(p*t for p,t in zip(P,combo))
        diff=E-tot
        if diff==0:
            T=[[t]*p for p,t in zip(P,combo)]
            if hakimi_ok(P,T): return True
            continue
        # adjust: change some vertices of one part to another S-value
        for i,p in enumerate(P):
            for t2 in opts[i]:
                dt=t2-combo[i]
                if dt==0 or diff%dt: continue
                m=diff//dt
                if 0<m<=p:
                    T=[[t]*q for q,t in zip(P,combo)]
                    T[i]=[combo[i]]*(p-m)+[t2]*m
                    if hakimi_ok(P,T): return True
    return False
if __name__=='__main__':
    L=json.load(open(sys.argv[2]))
    rest=[P for P in L if not critB(tuple(P))]
    print('k',k,'input',len(L),'not covered by B',len(rest)); print(rest[:50])
    json.dump(rest,open(sys.argv[3],'w'))
