import random, sys, itertools
from collections import Counter
def Pi(A,h): return sum(1 for w in set(4*a-b for a in A for b in A) if w>-h)
def D(A,h): return 4*len(A)+sum(a<h for a in A)-Pi(A,h)
random.seed(int(sys.argv[1]))
def gen():
    t=random.random()
    if t<0.3:
        s=random.randint(30,250); n=random.randint(5,30); return [0]+random.sample(range(1,s+1),n)
    if t<0.55:
        m=random.randint(3,30); R=list(set(random.sample(range(4),random.randint(1,4))+[0]))
        A=[x for x in range(4*m) if x%4 in R]
        for _ in range(random.randint(0,5)):
            if len(A)>6: A.remove(random.choice(A[1:]))
        if random.random()<0.5: A=A+[A[-1]+random.randint(1,4*m)]
        return A
    if t<0.75:
        E=list(set(random.sample(range(4),random.randint(2,3))+[0])); k=random.randint(2,4)
        A=sorted(set(sum(e*4**i for i,e in enumerate(es)) for es in itertools.product(E,repeat=k)))
        return A
    # two-scale: dense bottom + sparse top or vice versa
    b=random.randint(2,15); g=random.randint(1,5)
    A=list(range(0,b*g,g)); s=random.randint(A[-1]+1,A[-1]*6+5)
    return A+sorted(random.sample(range(A[-1]+1,s+1),min(random.randint(1,8),s-A[-1])))
which=Counter(); bad=0
for it in range(int(sys.argv[2])):
    A=sorted(set(gen()))
    if A[0]!=0: A=[0]+A
    if len(A)<5: continue
    s=A[-1]; n=len(A)
    for h in set([0,1,random.randint(0,s+1),random.randint(0,s//4+1)]):
        d=D(A,h); found=None
        # try: remove max, then cut at (s-h)/4, then all
        cands=[n-1, sum(1 for a in A if 4*a<=s-h)]+list(range(1,n-1))
        for j in cands:
            if 1<=j<n and D(A[:j],h)>=d: found=j; break
        if found is None: bad+=1; print('IRRED',h,d,A)
        else:
            tag='max' if found==n-1 else ('quarter' if found==cands[1] else 'other')
            which[tag]+=1
print('bad',bad,dict(which))
