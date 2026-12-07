# Certify D(A) <= f(A)=min(8,|A|+4) for |A|>=5 from proved cut inequalities + hypothesis f on smaller sets:
#  (G)  a<3g : D(A) <= f(L) + f(V) - n_g
#  (G') a>=3g: D(A) <= f(L) + f(V) + (a-3g) - |L|
#  (T1)       D(A) <= f(L) + (4-k_g)(|V|-1) + 4 - n_g
import sys, random
from collections import Counter
f=lambda n: min(8,n+4)
def cert(A):
    n=len(A); target=f(n)
    for i in range(1,n):
        a,ap=A[i-1],A[i]; g=ap-a; Ls=i; Vs=n-i
        low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
        if a<3*g:
            if f(Ls)+f(Vs)-ng<=target: return 'G'
        else:
            if f(Ls)+f(Vs)+(a-3*g)-Ls<=target: return "G'"
        if f(Ls)+(4-kg)*(Vs-1)+4-ng<=target: return 'T1'
    return None
if sys.argv[1]=='ex':
    S=int(sys.argv[2]); c=Counter(); ex={}
    def rec(A,i):
        if i>S:
            if len(A)>=5:
                r=cert(A); c[r]+=1
                if r is None: ex.setdefault(len(A),[]).append(list(A))
            return
        rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
    rec([0],1); print(dict(c))
    for k in sorted(ex): print(k,len(ex[k]),ex[k][:4])
