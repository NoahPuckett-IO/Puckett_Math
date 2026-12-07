# Recursive peeling decision procedure with offsets.
# Problem(P,c): complete multipartite K_P, every vertex has c extra out-edges; need outdeg+c in S for all vertices.
import sys, json, random, itertools
from functools import lru_cache
k=int(sys.argv[1]); F=k*k-k
def inS(x): return x>=0 and (x>=F or (x%k)<=(x//k))
def hakimi_min_ok(P, targets):
    # part-uniform targets possibly split: targets[i] = sorted list of per-vertex targets in part i
    INF=float('inf'); best={0:0.0}
    for n,ts in zip(P,targets):
        pref=[0]
        for t in ts: pref.append(pref[-1]+t)
        nb={}
        for s,v in best.items():
            for x in range(n+1):
                val=v+pref[x]+x*x/2
                if val<nb.get(s+x,INF): nb[s+x]=val
        best=nb
    return all(v-s*s/2>=-1e-9 for s,v in best.items())
def critB(P,c):
    M=sum(P); E=(M*M-sum(p*p for p in P))//2
    opts=[]
    for p in P:
        D=M-p
        cand=[t for t in range(0,D+1) if inS(t+c)]
        if not cand: return False
        cand.sort(key=lambda t: abs(t-D/2)); opts.append(cand[:3])
    r=len(P)
    sizes=sorted(set(P),reverse=True); idx={s:j for j,s in enumerate(sizes)}
    gopts=[opts[P.index(s)] for s in sizes]
    combos=(tuple(g[idx[p]] for p in P) for g in itertools.product(*gopts))
    for combo in combos:
        diff=E-sum(p*t for p,t in zip(P,combo))
        if diff==0:
            if hakimi_min_ok(P,[[t]*p for p,t in zip(P,combo)]): return True
            continue
        for sz in set(P):
            members=[i for i,p in enumerate(P) if p==sz]
            i0=members[0]
            for t2 in opts[i0]:
                dt=t2-combo[i0]
                if dt==0 or diff%dt: continue
                m=diff//dt
                if 0<m<=sz*len(members):
                    T=[[t]*q for q,t in zip(P,combo)]
                    # spread m changed vertices as evenly as possible over the parts of this size
                    q=len(members); base,extra=divmod(m,q)
                    for j,i in enumerate(members):
                        mm=base+(1 if j<extra else 0)
                        T[i]=sorted([combo[i]]*(sz-mm)+[t2]*mm)
                    if hakimi_min_ok(P,T): return True
    return False
@lru_cache(None)
def solve(P,c):
    if not P: return True
    if c>=F: return True
    if len(P)==1: return inS(c)
    M=sum(P)
    if critB(P,c): return True
    for i in sorted(set(range(len(P))), key=lambda i:-P[i]):
        p=P[i]; rest=P[:i]+P[i+1:]
        if inS(c) and solve(rest,c+p): return True          # part i as sinks
        if inS(c+M-p) and solve(rest,c): return True       # part i as sources
    return False
if __name__=='__main__':
    mode=sys.argv[2]
    if mode=='file':
        L=json.load(open(sys.argv[3])); bad=[P for P in L if not solve(tuple(sorted(P,reverse=True)),0)]
        print('k',k,len(L),'fail',len(bad),bad[:30])
def gen(k):
    F=k*k-k
    def parts(n,maxp):
        if n==0: yield (); return
        for p in range(min(n,maxp),0,-1):
            for rest in parts(n-p,p): yield (p,)+rest
    for n1 in range(1,F):
        for d1 in range(1,2*F):
            N=n1+d1
            for R in parts(d1,n1):
                P=(n1,)+R
                if 2*N-P[0]-P[1]<k*k: continue
                yield P
if __name__=='__main__' and sys.argv[2]=='all':
    import time
    t=time.time(); cnt=0; bad=[]
    for P in gen(k):
        cnt+=1
        if not solve(P,0): bad.append(P)
        if cnt%100000==0: print(cnt,len(bad),round(time.time()-t),flush=True)
    print('k',k,'total',cnt,'fail',len(bad)); json.dump(bad,open(f'recfail_k{k}.json','w')); print(bad[:50])
