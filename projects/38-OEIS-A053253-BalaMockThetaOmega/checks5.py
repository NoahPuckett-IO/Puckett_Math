from fractions import Fraction
from math import comb, factorial
from itertools import permutations
N = 70
def mul(a, b):
    c = [0]*N
    for i, ai in enumerate(a):
        if ai:
            for j in range(N - i): c[i+j] += ai*b[j]
    return c
def inv(a):
    b = [0]*N; b[0] = Fraction(1, 1)/a[0]
    for n in range(1, N): b[n] = -sum(a[k]*b[n-k] for k in range(1, n+1))/a[0]
    return b
def poly(d): v = [0]*N; [v.__setitem__(e, v[e]+c) for e, c in d.items() if e < N]; return v
def add(a, b, s=1): return [x + s*y for x, y in zip(a, b)]
# ---- partitions helpers
def parts(n, maxp=None):
    if maxp is None: maxp = n
    if n == 0: yield (); return
    for p in range(min(n, maxp), 0, -1):
        for rest in parts(n-p, p): yield (p,) + rest
# Fine refinement: distinct with largest k  <->  odd with L + 2*len = 2k+1
ok = True
for m in range(1, 26):
    from collections import Counter
    D = Counter(max(p) for p in parts(m) if len(set(p)) == len(p))
    O = Counter((max(p) + 2*len(p) - 1)//2 for p in parts(m) if all(x % 2 for x in p))
    ok &= (D == O)
print('Fine refinement m<=25:', ok)
# A143062 data
F = [0]*N
for k in range(-20, 21):
    e = k*(3*k+1)//2
    if 0 <= e < N: F[e] += (-1)**k if False else 0
F = [0]*N
for k in range(0, 20):
    for e, s in ((k*(3*k+1)//2, 1), ((k+1)*(3*k+2)//2, -1)):   # sum x^{k(3k+1)/2}(1 - x^{2k+1})
        if e < N: F[e] += s
# conj1 with n>=1
S = poly({0: 1}); P = poly({0: 1})
for n in range(1, N):
    P = mul(P, poly({0: 1, 2*n-1: 1}))
    S = add(S, mul(poly({2*n-1: (-1)**n}), inv(P)))
print('A143062 conj1 (n>=1):', S == F)
T = [0]*N; P = poly({0: 1})
for n in range(0, N):
    if n: P = mul(P, poly({0: 1, 2*n: 1}))
    T = add(T, mul(poly({n: (-1)**n}), inv(P)))
print('A143062 T = F (known g.f.):', T == F)
U = [0]*N; P = poly({0: 1})
for n in range(0, N//3 + 1):
    if n: P = mul(P, poly({0: 1, 2*n: 1}))
    U = add(U, mul(poly({3*n: (-1)**n}), inv(P)))
lhs = mul(add(poly({0: 2}), U, -1), inv(poly({0: 1, 1: 1})))
print('A143062 conj2:', lhs == F, ' telescoped form 2-(1+x)T:', U == add(poly({0: 2}), mul(poly({0: 1, 1: 1}), T), -1))
# A113411 three Lambert series
def chi(d): return {1: 1, 3: 1, 5: -1, 7: -1}[d % 8]
A = [sum(chi(d) for d in range(1, 2*m+2, 2) if (2*m+1) % d == 0) for m in range(N)]
L1 = [0]*N
for n in range(N):
    for j in range(N):
        e = n + j*(2*n+1)
        if e < N: L1[e] += (-1)**(n*(n-1)//2)
L2 = [0]*N
for n in range(-N, N):
    d = 4*n+1
    for j in range(N):
        e = 2*n + j*d if n >= 0 else (-2*n - 1) + j*(-d)  # n<0: -(-1)^m x^{2m-1}/(1-x^{4m-1})
        s = (-1)**n if n >= 0 else -(-1)**(-n)
        if 0 <= e < N: L2[e] += s
L3 = [0]*N
for n in range(-N, N):
    for j in range(N):
        if n >= 0: e, s = 2*n+1 + j*(4*n+3), (-1)**n
        else:
            m = -n; e, s = 2*m-2 + j*(4*m-3), (-1)**(m+1)
        if 0 <= e < N: L3[e] += s
print('A113411 three g.f.s:', L1 == A, L2 == A, L3 == A)
# A053253 omega(q) = sum q^{n^2+n}/(q;q^2)_{n+1}^2 ; Bala form
om = [0]*N; P = poly({0: 1})
for n in range(0, 10):
    P = mul(P, poly({0: 1, 2*n+1: -1}))
    om = add(om, mul(poly({n*n+n: 1}), mul(inv(P), inv(P))))
B = poly({0: 1}); P = poly({0: 1})
for n in range(0, N//3 + 1):
    P = mul(P, poly({0: 1, 2*n+1: -1}))
    B = add(B, mul(poly({3*n+1: 1}), inv(P)))
B = mul(B, inv(poly({0: 1, 1: -1})))
print('A053253 Bala g.f.:', B == om)
# A128103
def rises(p): return sum(p[i] < p[i+1] for i in range(len(p)-1))
for n in range(0, 9):
    a = sum(1 for p in permutations(range(n)) if rises(p) % 2 == 0)
    b = sum((-1)**(n+j)*comb(n, k-j)*j**n for k in range(n+1) for j in range(k+1))
    assert a == b, (n, a, b)
print('A128103 n<=8: ok')
