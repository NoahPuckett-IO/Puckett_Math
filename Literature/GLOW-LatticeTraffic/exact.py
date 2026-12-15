# Exact check: R_n(a) < 1  <=>  (n-2a+1)*a*C(n,a)^2 < (n-1)*C(2n-2,n-1), for all 1<=a<n/2.
from math import comb
import sys
def rho_gt1(n):
    rhs=(n-1)*comb(2*n-2,n-1); c=1  # C(n,0)
    worst=None
    for a in range(1,(n+1)//2):
        c=c*(n-a+1)//a                # C(n,a)
        if 2*a>=n: break
        lhs=(n-2*a+1)*a*c*c
        if lhs>=rhs: return True,a
    return False,None
# brute-force cross-check of the formula on small grids
def paths(n,block):
    import functools
    @functools.lru_cache(None)
    def cnt(x0,y0,x1,y1):
        if x1<x0 or y1<y0: return 0
        return comb((x1-x0)+(y1-y0),x1-x0)
    return cnt
def fB(n,A,B):
    from math import comb
    def c(p,q):
        dx,dy=q[0]-p[0],q[1]-p[1]
        return comb(dx+dy,dx) if dx>=0 and dy>=0 else 0
    O,T=(0,0),(n,n)
    through_A=c(O,A)*c(A,T)
    through_AB=c(O,A)*c(A,B)*c(B,T)+c(O,B)*c(B,A)*c(A,T)
    return through_A-through_AB
ok=True
for n in range(5,40):
    for a in range(1,(n+1)//2):
        if 2*a>=n: continue
        B=(a,n-a)
        lhs=fB(n,(1,0),B)>fB(n,(1,1),B)
        R=(n-2*a+1)*a*comb(n,a)**2 > (n-1)*comb(2*n-2,n-1)
        if lhs!=R: ok=False; print('mismatch',n,a)
print('formula cross-check n<40:',ok)
print('n=495:',rho_gt1(495))
bad=[n for n in range(496,int(sys.argv[1])+1) if rho_gt1(n)[0]]
print('n in [496,%s] with rho>=1:'%sys.argv[1], bad)
anom=[n for n in range(376,496) if not rho_gt1(n)[0]]
print('exceptions in 376..495 (paper lists 38):',len(anom),anom[:6],'...')
