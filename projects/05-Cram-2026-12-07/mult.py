import sys
from collections import defaultdict, Counter
from dow import bundle, canon
n=int(sys.argv[1]); one={canon(bundle(n,'p')),canon(bundle(n,'n'))}
src=defaultdict(list)
for k in range(1,n):
    m=n-k
    for ys in (('p',) if m==1 else ('p','n')):
        Y=bundle(m,ys)
        for xs in (('p',) if k==1 else ('p','n')):
            X=[c+m for c in bundle(k,xs)]; X1,X2=X[:k],X[k:]
            for g1 in range(2*m+1):
                for g2 in range(g1,2*m+1):
                    w=canon(Y[:g1]+X1+Y[g1:g2]+X2+Y[g2:])
                    if w not in one: src[w].append((k,ys,xs,g1,g2))
raw=sum(len(v) for v in src.values()); print('n',n,'raw',raw,'distinct',len(src))
print('multiplicity histogram',Counter(len(v) for v in src.values()))
shown=Counter()
for w,v in src.items():
    if len(v)>1 and shown[len(v)]<6:
        shown[len(v)]+=1; print(len(v),''.join(chr(97+c) for c in w),v)
