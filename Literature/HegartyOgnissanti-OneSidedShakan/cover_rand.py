import random, sys, itertools
from rules import rule as ok
random.seed(int(sys.argv[1])); fails=[]; N=int(sys.argv[2])
def gen():
    t=random.random()
    if t<0.25:
        s=random.randint(40,2000); n=random.randint(5,min(40,s)); return [0]+random.sample(range(1,s+1),n)
    if t<0.45:  # multi-scale APs
        A=[0]; x=0
        for _ in range(random.randint(2,4)):
            d=random.randint(1,9); m=random.randint(1,8); A+= [x+d*k for k in range(1,m+1)]; x=A[-1]
        return A
    if t<0.65:  # periodic with holes + tail
        m=random.randint(3,40); R=list(set(random.sample(range(4),random.randint(1,4))+[0]))
        A=[x for x in range(4*m) if x%4 in R]
        for _ in range(random.randint(0,6)):
            if len(A)>6: A.remove(random.choice(A[1:]))
        return A+[A[-1]+random.randint(1,9) for _ in range(random.randint(0,3))]
    if t<0.8:   # digit sets
        E=list(set(random.sample(range(4),random.randint(2,3))+[0])); k=random.randint(2,4)
        return sorted(set(sum(e*4**i for i,e in enumerate(es)) for es in itertools.product(E,repeat=k)))
    # sparse bottom + dense block(s)
    A=[0]+random.sample(range(1,30),random.randint(0,4)); base=random.randint(30,800)
    A+= [base+x for x in random.sample(range(60),random.randint(3,30))]
    if random.random()<0.5: A+= [A[-1]+random.randint(1,200)]
    return A
for it in range(N):
    A=sorted(set(gen()))
    if A[0]!=0: A=[0]+A
    if len(A)<5: continue
    if ok(A) is None: fails.append(A)
print('fails',len(fails)); print(fails[:8])
