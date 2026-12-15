# Exact-rational version of caseB3.py (no floating point).
import sys
from fractions import Fraction as Fr
def inS(x,k): F=k*k-k; return x>=0 and (x>=F or (x%k)<=(x//k))
def ceil(q): return -((-q.numerator)//q.denominator)
def ok3(k,d1,n1,n2):
    beta=max(Fr(0),Fr(k+1)-Fr(d1-n2,4))
    if beta==0 and n1+Fr(d1-n2,2)>=k: return True
    for alpha in range(k,d1):
        if not inS(alpha,k): continue
        mu=max(1,ceil(max(beta*d1/alpha,beta*d1/(d1-alpha))))
        if mu<=n1 and n1-Fr(alpha*mu,d1)+Fr(d1-n2,2)>=k: return True
    return False
for k in range(4,int(sys.argv[1])+1):
    F=k*k-k; bad=0
    for d1 in range(k+2,4*k+4):
        for n1 in range(max(1,k*k-2*d1+1),F):
            for n2 in range(1,min(n1,d1,n1+2*d1-k*k)+1):
                if not ok3(k,d1,n1,n2): bad+=1
    print(k,bad,flush=True)
