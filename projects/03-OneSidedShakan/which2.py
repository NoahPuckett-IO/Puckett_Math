import sys
from rules import isap, f
from collections import Counter
def Gok(A,i):
    a,ap=A[i-1],A[i]; g=ap-a; L=A[:i]; V=A[i:]; Vh=[x-ap for x in V]
    ng=sum(1 for x in A if x<4*g)
    return a<=3*g and f(L)+f(Vh)-ng<=8
def T1ok(A,i):
    n=len(A); a,ap=A[i-1],A[i]; g=ap-a; L=A[:i]; V=A[i:]
    low=[x for x in A if x<4*g]; ng=len(low); kg=len(set(x%4 for x in low))
    d1=(4-kg)*(len(V)-1)+4-ng
    return d1<=0 or f(L)+d1<=8
S=int(sys.argv[1]); c=Counter(); ex={}
def rec(A,i):
    if i>S:
        n=len(A)
        if n>=5 and not isap(A):
            top=T1ok(A,n-1) or Gok(A,n-1); bot=Gok(A,1)
            if not top and not bot:
                el=[j for j in range(1,n) if A[j-1]<=3*(A[j]-A[j-1])]
                gm=max(A[j]-A[j-1] for j in el); jm=[j for j in el if A[j]-A[j-1]==gm]
                tag=('Gmaxelig' if any(Gok(A,j) for j in jm) else
                     'GanyElig' if any(Gok(A,j) for j in el) else
                     'T1elig' if any(T1ok(A,j) for j in el) else
                     'T1any' if any(T1ok(A,j) for j in range(1,n)) else 'NONE')
                c[tag]+=1; ex.setdefault(tag,list(A))
        return
    rec(A,i+1); A.append(i); rec(A,i+1); A.pop()
rec([0],1); print(dict(c)); print(ex)
