# random/adversarial search for delta(A,h) > 0 with |L| >= 3 (and record max delta for |L|=0,1,2)
import random, sys
def delta(A,h):
    s=max(A); L=[a for a in A if 4*a<=s-h]; V=[a for a in A if 4*a>s-h]
    W=set(4*a-b for a in A for b in A); WL=set(4*a-b for a in L for b in L)
    G=sum(1 for w in W if w>-h and w not in WL)
    return 4*len(V)+sum(v<h for v in V)-G, len(L)
random.seed(int(sys.argv[1])); worst={}
gens=[]
def g_uniform():
    s=random.randint(8,300); n=random.randint(3,40)
    return [0]+random.sample(range(1,s+1),min(n,s))
def g_cluster():   # V concentrated just above s/4, L arbitrary
    s=random.randint(20,400); t=s//4
    L=[0]+random.sample(range(1,t+1),random.randint(2,min(10,t)))
    w=random.randint(2,max(3,s//8)); V=random.sample(range(t+1,t+1+w),min(w,random.randint(1,6)))+[s]
    return L+V
def g_periodic():
    m=random.randint(4,60); R=random.sample(range(4),random.randint(1,4))
    if 0 not in R: R.append(0)
    A=[x for x in range(4*m) if x%4 in R]
    for _ in range(random.randint(0,6)):
        if len(A)>3: A.remove(random.choice(A[1:]))
    return A
def g_digits():
    E=random.sample(range(4),random.randint(2,3))
    if 0 not in E: E[0]=0
    t=random.randint(2,5); import itertools
    return sorted(set(sum(e*4**i for i,e in enumerate(es)) for es in itertools.product(E,repeat=t)))
G=[g_uniform,g_cluster,g_periodic,g_digits]
bad=0
for it in range(int(sys.argv[2])):
    A=sorted(set(random.choice(G)()));
    if A[0]!=0: A=[0]+A
    s=A[-1]
    for h in random.sample(range(0,s+2),min(4,s+2))+[0]:
        d,l=delta(A,h); k=min(l,3)
        if d>worst.get(k,(-10**9,))[0]: worst[k]=(d,h,A if len(A)<30 else len(A))
        if l>=3 and d>0:
            bad+=1; print('COUNTEREXAMPLE',h,A); 
print('bad',bad); 
for k in sorted(worst): print(k,worst[k])
