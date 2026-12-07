# Exact re-derivation of the flag-bound constants (Allikvere Thm 3.8, Lemma 3.6/3.7) and of the k=13 target.
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps=60
def consts(n, r_n):
    d=n-1
    B=[Fr(0)]+[Fr(2*r, (n+1)*(n+1-r))**2 for r in range(1,d+1)]
    c=[B[i]-B[i-1] for i in range(1,d+1)]
    ratios=[c[i+1]/c[i] for i in range(d-1)]
    K=1
    for x in c: K*=x
    A=1/mp.sqrt(mp.mpf(K.numerator)/K.denominator)
    bound=n*mp.log(A*mp.mpf(r_n.numerator)/r_n.denominator/n)
    return K,min(ratios),A,bound
lcm=360360
for n,r in ((13,Fr(101,200)),(14,Fr(1,2))):
    K,mr,A,b=consts(n,r)
    print(f'n={n}: min c ratio={mr} ({float(mr):.4f} > 4/3: {mr>Fr(4,3)})')
    print(f'   K={K}')
    print(f'   A={mp.nstr(A,20)}  log prod bound={mp.nstr(b,15)}  minus log lcm(2..{n+1})={mp.nstr(b-mp.log(lcm),15)}')
# Shape lemma n=13 (one coordinate 1, twelve equal t): H(t)=(1+2t+23t^2) q(t)^11 / t^(24/13), need H(t0) > (2600/101)^2
q=lambda t:1+2*t-t*t
cub=lambda t:276*t**3+21*t**2+8*t-1
lo,hi=Fr(849,10000),Fr(85,1000)
print('cubic sign change on [0.0849,0.0850]:',cub(lo)<0<cub(hi))
num=(1+2*lo+23*lo*lo)*q(lo)**11          # increasing factors at the left end
# denominator t^(24/13) at the right end; compare num^13 > (2600/101)^26 * hi^24
lhs=num**13; rhs=Fr(2600,101)**26*hi**24
print('H(t0) > (2600/101)^2 exactly:',lhs>rhs, ' H lower bound ~',float(num)/float(hi)**(24/13), ' target',float(Fr(2600,101)**2))
# n=14: H(t)=(1+2t+25t^2) q(t)^12 / t^(13/7) > 784 on [0.0782,0.0783]
cub14=lambda t:325*t**3+23*t**2+9*t-1
lo,hi=Fr(782,10000),Fr(783,10000)
print('n=14 cubic sign change:',cub14(lo)<0<cub14(hi))
num=(1+2*lo+25*lo*lo)*q(lo)**12
print('n=14 H(t0)>784 exactly:', num**7 > Fr(784)**7*hi**13, ' ~',float(num)/float(hi)**(13/7))
