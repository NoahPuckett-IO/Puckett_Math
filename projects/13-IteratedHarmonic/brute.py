from fractions import Fraction
from math import comb
import sys
N=int(sys.argv[1]); J=int(sys.argv[2])
hits=[]
for n in range(2,N+1):
    for j in range(1,J+1):
        s=Fraction(0)
        for k in range(1,n+1):
            s+=Fraction(comb(n-k+j-1,j-1),k)
        if s.denominator==1: hits.append((n,j,s))
print(hits[:50], len(hits))
