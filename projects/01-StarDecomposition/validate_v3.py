# Validate the v3 Case-B construction: for graphs where ok3 holds, build the explicit targets from the proof
# and check realizability exactly by max-flow (orientation with prescribed out-degrees).
import sys, random, math
import networkx as nx
from caseB3 import inS
def parts_rand(n,maxp):
    out=[];
    while n>0:
        p=random.randint(1,min(n,maxp)); out.append(p); n-=p
    return sorted(out,reverse=True)
def realizable(P,t):
    verts=[(i,j) for i,p in enumerate(P) for j in range(p)]; idx={v:a for a,v in enumerate(verts)}
    G=nx.DiGraph(); E=0
    for a in range(len(verts)):
        for b in range(a+1,len(verts)):
            if verts[a][0]==verts[b][0]: continue
            e=('e',a,b); G.add_edge('s',e,capacity=1); G.add_edge(e,a,capacity=1); G.add_edge(e,b,capacity=1); E+=1
    for a in range(len(verts)): G.add_edge(a,'t',capacity=t[a])
    if sum(t)!=E: return False
    return nx.maximum_flow_value(G,'s','t')==E
def build(k,P):
    n1=P[0]; R=P[1:]; d1=sum(R); n2=R[0]
    beta=max(0.0,k+1-(d1-n2)/4)
    choice=None
    if beta==0 and n1+(d1-n2)/2>=k: choice=(0,0)
    else:
        for alpha in range(k,d1):
            if not inS(alpha,k): continue
            lo=max(beta*d1/alpha,beta*d1/(d1-alpha)); mu=max(1,math.ceil(lo-1e-12))
            if mu<=n1 and n1-alpha*mu/d1+(d1-n2)/2>=k: choice=(alpha,mu); break
    if choice is None: return None
    alpha,mu=choice; eta=alpha*mu/d1
    tV1=[alpha]*mu+[0]*(n1-mu)
    C=[];
    for p in R:
        for _ in range(p): C.append(n1-eta+(d1-p)/2)
    ell=[k*math.floor(c/k+1e-12) for c in C]
    assert all(l>=k for l in ell)
    E_R=(d1*d1-sum(p*p for p in R))//2; need=n1*d1+E_R-alpha*mu
    T=ell[:]; gap=need-sum(T); assert gap>=0, (gap,)
    i=0
    while gap>=k and i<len(T): T[i]+=k; gap-=k; i+=1
    j=0
    while gap>0: T[j]+=1; gap-=1; j+=1
    assert all(inS(x,k) for x in T) and all(abs(T[w]-C[w])<=k+1+1e-9 for w in range(len(T))), (T,C)
    return tV1+T
if __name__=="__main__":
    random.seed(int(sys.argv[2]) if len(sys.argv)>2 else 1); N=int(sys.argv[1]); fails=0; tested=0
    for _ in range(N):
        k=random.randint(4,9); d1=random.randint(k+2,4*k+3); F=k*k-k
        n1lo=max(1,k*k-2*d1+1)
        if n1lo>=F: continue
        n1=random.randint(n1lo,F-1); n2max=min(n1,n1+2*d1-k*k)
        if n2max<1: continue
        n2=random.randint(1,n2max); R=[n2]+parts_rand(d1-n2,n2); P=[n1]+R
        t=build(k,P)
        if t is None: continue
        tested+=1
        if not realizable(P,t): fails+=1; print('FAIL',k,P,t,flush=True)
    print('tested',tested,'fails',fails)
