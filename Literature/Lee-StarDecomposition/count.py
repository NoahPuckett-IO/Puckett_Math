import sys
def parts(n, maxp):
    if n==0: yield (); return
    for p in range(min(n,maxp),0,-1):
        for rest in parts(n-p,p): yield (p,)+rest
for k in (4,5,6):
    F=k*k-k
    cnt=0
    for N in range(2, 3*k*k):
        for P in parts(N, F-1):
            if len(P)<2: continue
            sig=2*N-P[0]-P[1]
            if sig<k*k: continue
            if N-P[0]>=2*F: continue          # balanced orientation works
            cnt+=1
    print(k,cnt)
