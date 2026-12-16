"""Direct integer lower bounds on good length, independent of the screening table."""
from fractions import Fraction
from math import isqrt

def primes(lo, hi):
    return [x for x in range(lo, hi) if all(x % y for y in range(2, isqrt(x)+1))]

def coverage(p, q, c, tail):
    M = p**(c+1)*q*q
    pieces = []
    for i in range(1,c+1):
        T = p**i
        high = min(M, 2*p*(M//T))
        low = 0 if i==c else 2*(M//T)
        for d in {v*p**j for j in range(i+1) for v in (1,q)}:
            S = q*q if d%q!=0 or (i==c and not tail) else min(q*q,p*T)
            if d>=S:
                continue
            step = M//d
            for j in range(1,high//step+1,2):
                left = max(low,j*step+M//S)
                right = min(high,(j+1)*step)
                if left<right:
                    pieces.append((left,right))
    for i in range(1,c+1):
        R=p**i
        for j in range(1,p):
            u=j*(M//R)
            unit=M//q
            # Value of M F_q at u/M. Here q and R are coprime and 0 < j < p.
            base=(u//(2*unit)*2+1)*unit
            if j%2==0:
                left=max(u,base+M//(q*q))
                right=min(u+M//R,base+unit)
                if base>u:
                    continue
            else:
                left=max((u+base+1)//2,base+M//(q*q),u-M//R if j>1 else u-M//(p*R))
                right=u
            if left<right:
                pieces.append((left,right))
    top=length=0
    for left,right in sorted(pieces):
        if right>top:
            length+=right-max(left,top)
            top=right
    return Fraction(length,M)

def audit():
    half = Fraction(1,2)
    pairs=labels=0
    least=None
    for p in primes(3,53):
        rows = []
        for q in primes(p+1,p*(200 if p<11 else 30)):
            c=1
            while True:
                value=coverage(p,q,c,True)
                if value>half:
                    rows.append((value,q,-c))
                    break
                value=coverage(p,q,c,False)
                if value<=half or p**c>=16*q:
                    raise ArithmeticError((p,q,c,value))
                rows.append((value,q,c))
                c+=1
        v,q,h=min(rows)
        count=len({r[1] for r in rows})
        pairs+=count
        labels+=len(rows)
        if least is None or v<least[0]:
            least=(v,p,q,h)
        print(p,count,len(rows),q,h,v)
    print("pairs, certificates, least (length,p,q,label):",pairs,labels,least)

if __name__=='__main__':
    audit()
