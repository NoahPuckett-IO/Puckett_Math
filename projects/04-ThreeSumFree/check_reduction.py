import json, sys
from fractions import Fraction as Fr
def check(ivs):
    ivs=[(Fr(a),Fr(b)) for a,b in ivs]
    sp=max((b for a,b in ivs if b>0),default=Fr(0)); sn=max((-a for a,b in ivs if a<0),default=Fr(0))
    if sn>sp: ivs=[(-b,-a) for a,b in ivs]; sp,sn=sn,sp
    ivs=[(a/sp,b/sp) for a,b in ivs]; s=sn/sp
    def side(sg):
        return sorted([(a,b) if sg>0 else (-b,-a) for a,b in ivs if (a>=0 if sg>0 else b<=0)])
    P,N=side(1),side(-1)
    if not P or not N: return None
    meas=lambda S,lo,hi: sum(max(Fr(0),min(b,hi)-max(a,lo)) for a,b in S)
    a,b=P[0][0],N[0][0]
    lP=(a+Fr(2,3))/3; lN=(b+2*s/3)/3
    rP=max(min(y,lP) for x,y in P if x<lP) if any(x<lP for x,y in P) else a
    rN=max(min(y,lN) for x,y in N if x<lN) if any(x<lN for x,y in N) else b
    UP=meas(P,lP,1); UN=meas(N,lN,s); BP=meas(P,a,lP); BN=meas(N,b,lN)
    lamP=meas(P,lP,max(lP,3*a+b)); lamN=meas(N,lN,max(lN,3*b+a))
    X2=meas(P,max(a,(1-rN)/3),lP); Y2=meas(N,max(b,(s-rP)/3),lN)
    E=(lamP+lamN)/4+Fr(3,4)*(X2+Y2)
    mu=UP+UN+BP+BN
    if not (3*a+rN<1 and 3*b+rP<s): return ('N/A (X1 or Y1 empty)', float(a), float(b), float(a+b))
    rhs=Fr(3,4)*(UP+UN)+(1+s)/4-(a+b)+E
    return float(mu),float(rhs),mu<=rhs,float(a),float(b),float(s),float(E),float(UP),float(UN)
for ivs in json.load(open(sys.argv[1])):
    print(check(ivs))
