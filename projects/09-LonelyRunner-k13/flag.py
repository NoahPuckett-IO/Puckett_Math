from fractions import Fraction as F
import math
def bound(n, r):
    B=[F(0)]+[F(2*k,(n+1)*(n+1-k))**2 for k in range(1,n)]
    c=[B[i]-B[i-1] for i in range(1,n)]
    ratios=[c[i+1]/c[i] for i in range(len(c)-1)]
    K=math.prod(c)
    logA=-0.5*math.log(K)  # K is Fraction; math.log handles big ints? use num/den
    logA=-0.5*(math.log(K.numerator)-math.log(K.denominator))
    return n*(logA+math.log(r)-math.log(n)), float(min(ratios))
print(bound(13,0.505), bound(14,0.5))
for n in (15,16):
    b,mr=bound(n,0.5); L=math.log(math.lcm(*range(2,n+2)))
    print(n,b,mr,'lcm',L,'need',b-L)
