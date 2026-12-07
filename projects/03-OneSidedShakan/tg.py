# minimal rule set {T1, G} (+ AP) ; returns certifying cut or None
from rules import isap, f
def tg(A):
    n=len(A)
    if isap(A): return ('AP',)
    for i in range(1,n):
        a,ap=A[i-1],A[i]; g=ap-a; L=A[:i]; V=A[i:]; Vh=[x-ap for x in V]
        low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
        d1=(4-kg)*(len(V)-1)+4-ng
        if d1<=0 or f(L)+d1<=8: return ('T1',i)
        if a<=3*g and f(L)+f(Vh)-ng<=8: return ('G',i)
    return None
