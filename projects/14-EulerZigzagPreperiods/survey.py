from preperiod import s_of
import sys
def primes(n):
    return [q for q in range(3,n+1) if all(q%d for d in range(2,int(q**.5)+1))]
PM=int(sys.argv[1]); R=int(sys.argv[2])
worst=0
for p in primes(PM):
    dev=[]
    for r in range(1,R+1):
        s=s_of(p,r)
        if s!=r: dev.append((r,r-s))
    if dev: print(p,dev)
