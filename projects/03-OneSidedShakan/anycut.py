# "irreducible" (A,h): no proper initial segment L (0 in L) with delta_L <= 0.  Exhaustive A ⊆ [0,S].
import sys
from collections import Counter
S=int(sys.argv[1]); H=int(sys.argv[2])
def Pi(A,h): return sum(1 for w in set(4*a-b for a in A for b in A) if w>-h)
cnt=Counter(); ex={}
def rec(A,i):
    if i>S:
        n=len(A)
        for h in range(H+1):
            P=Pi(A,h); D=4*n+sum(a<h for a in A)-P
            ok=False
            for j in range(1,n):
                L=A[:j]; DL=4*j+sum(a<h for a in L)-Pi(L,h)
                if D<=DL: ok=True; break
            if not ok:
                cnt[(n,D)]+=1; ex.setdefault((n,D),(h,list(A)))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1)
for k in sorted(cnt): print(k,cnt[k],ex[k])
