# Sanity check for THEOREM_A033955: a(n) > prime(n) for 7 <= n, here up to p < 2*10^4,
# plus the five Nagura primes used in the proof for p >= 100.
from sympy import primerange, nextprime
ps = list(primerange(2, 20000))
bad = []
for i, p in enumerate(ps):
    s = sum(p % q for q in ps[:i])
    if i >= 6 and s <= p: bad.append(p)
print('counterexamples p<2e4, n>6:', bad)
def has_prime(lo, hi):  # open interval (lo, hi), lo/hi rational given as floats
    q = nextprime(int(lo))
    return q < hi
miss = [p for p in ps if p >= 100 and not all(has_prime(a*p, b*p) for a, b in ((1/4, 3/10), (1/3, 2/5), (2/5, 12/25), (1/2, 3/5), (3/5, 18/25)))]
print('p>=100 missing a Nagura prime:', miss)
