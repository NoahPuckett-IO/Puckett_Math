import random, sys
from kernel import random_kernel, key_of
h=int(sys.argv[1]); N=int(sys.argv[2]); rng=random.Random(7); seen=set(); last=0
for i in range(N):
    r=random_kernel(h,rng)
    if r is None: continue
    k=key_of(r[0],r[1],h)
    if k not in seen: seen.add(k); last=i
print("h",h,"distinct kernels",len(seen),"last new at sample",last,"of",N)
