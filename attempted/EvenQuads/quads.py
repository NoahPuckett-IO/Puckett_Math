from fractions import Fraction
import sys
L=int(sys.argv[1])
# I(l): number of 4-subsets of {0..l-1} with XOR 0
def I_count(l):
    # count via pair XOR multiplicities: quads = sum_x C(p(x),2)/3  (each quad has 3 pairings)
    from collections import Counter
    p=Counter()
    for a in range(l):
        for b in range(a+1,l): p[a^b]+=1
    return sum(v*(v-1)//2 for v in p.values())//3
I=[I_count(l) for l in range(L+1)]
H=[Fraction(0)]*(L+1)
for l in range(2,L+1):
    best=None
    for l1 in range(1,l//2+1):
        l0=l-l1
        v=H[l0]+H[l1]+Fraction(l0*l1*(l1-1),4)
        if best is None or v>best: best=v
    H[l]=best
bad=[(l,I[l],H[l]) for l in range(L+1) if H[l]!=I[l]]
print('first mismatches',bad[:10], 'count',len(bad))
