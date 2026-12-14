"""Exact finite certificates. Run with Python 3.10+ without -O."""
from math import prod
from itertools import combinations_with_replacement


def fixed_points():
    # sigma(n)/n < 35/8, while the leading digit cancels in the lower bound.
    assert 8*10**15 > 35*9**15
    smooth = {1: 1}
    for p in (2, 3, 5, 7):
        for n, s in list(smooth.items()):
            power = p
            while n*power <= 9**15:
                smooth[n*power] = s*((p*power-1)//(p-1))
                power *= p
    hits = sorted((n,s) for n,s in smooth.items() if prod(map(int,str(s))) == n)
    assert hits == [(1,1),(210,576)]
    print("A277216",len(smooth),hits)


def reverse(n,b):
    v = 0
    while n:
        n,r = divmod(n,b)
        v = v*b+r
    return v


def prefixes(b,depth):
    # Store both prefixes and their reversals, allowing leading zeros on reversal.
    states = [(a,c,a,c,a*c%b) for a,c in combinations_with_replacement(range(1,b),2)
              if (b-1)*a*c < (a*c%b)*b*b < (b-1)*(a+1)*(c+1)]
    M = b
    for i in range(1,depth+1):
        if i <= 6 or i == depth or not states:
            print(b,i,len(states),sorted(set(s[-1] for s in states)))
        for a,c,u,v,d in states:
            if i <= 32:
                assert u == reverse(a,b) and v == reverse(c,b)
            assert not (u == c and (b-1)*a*c == d*(M*M-1))
            if b == 10 and d == 6:
                # At half length both factors are entirely specified.
                assert 9*(a*M+v)*(c*M+u) != 6*(M**4-1)
                if a%b == c%b:
                    assert 9*(a*(M//b)+v//b)*(c*(M//b)+u//b) != 6*((M*M//b)**2-1)
        if not states or i == depth:
            return states
        new = []
        for a,c,u,v,d in states:
            target = d*(b*M)**2
            for x in range(b):
                A = b*a+x
                for y in range(b):
                    C = b*c+y
                    if A>C or not (b-1)*A*C < target < (b-1)*(A+1)*(C+1):
                        continue
                    U,V = u+x*M,v+y*M
                    if ((b-1)*U*V+d)%(b*M)==0:
                        new.append((A,C,U,V,d))
        states,M = new,M*b


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions are required")
    fixed_points()
    for base in (2,4,16):
        assert not prefixes(base,32)
    assert {s[-1] for s in prefixes(10,14)} == {6}
    assert prefixes(10,150)
