"""Batch 7 numerics: exact sequences and eventual periods mod m."""
from math import comb, gcd, factorial
from fractions import Fraction
import sys
L = 240

def phi(m): return sum(1 for t in range(1, m + 1) if gcd(t, m) == 1)
def eventual(seq, m, Pmax=130, smax=60):
    r = [x % m for x in seq]
    for P in range(1, Pmax):
        for s0 in range(0, smax):
            if all(r[i] == r[i + P] for i in range(s0, len(r) - P)):
                return P, s0
    return None, None
def test(name, seq, M=range(2, 131)):
    bad, pre = [], {}
    for m in M:
        P, s0 = eventual(seq, m)
        if P is None or phi(m) % P: bad.append((m, P, phi(m)))
        else: pre[m] = s0
    print(f'{name}: period|phi for m in {M.start}..{M.stop-1}: {not bad}; bad={bad[:6]}; max pre-period={max(pre.values()) if pre else None}', flush=True)

# Kashaev (2m+1,2): sin(2x)/(2cos((2m+1)x)), odd powers
def kashaev(m, n_terms):
    c = 2 * m + 1
    NN = 2 * n_terms + 2
    f = [0] * NN
    for N in range(NN):
        s = ((-1) ** ((N - 1) // 2) * 2 ** (N - 1)) if N % 2 else 0
        for k in range(1, N // 2 + 1):
            s -= comb(N, 2 * k) * (-(c * c)) ** k * f[N - 2 * k]
        f[N] = s
    return [f[2 * n + 1] for n in range(n_terms)]
for m in (1, 2, 3, 4, 5):
    K = kashaev(m, L)
    print('Kashaev m=%d:' % m, K[:4])
    test('Kashaev m=%d' % m, K)

# A179929: e.g.f. 3/(1+2exp(-3x)); a(n) via f*(1+2e^{-3x}) = 3
f = [0] * L
for N in range(L):
    s = 3 if N == 0 else 0
    s -= 2 * sum(comb(N, j) * (-3) ** j * f[N - j] for j in range(1, N + 1))
    assert s % 3 == 0
    f[N] = s // 3
print('A179929:', f[:8]); test('A179929', f)

# A000657 via (-1)^n sum C(n,k) E(n+k), E = signed Euler numbers (sech)
E = [0] * (2 * L + 2)
for N in range(0, 2 * L + 2, 2):  # sech*cosh = 1: sum_k C(N,2k) E_{N-2k} = [N=0]
    E[N] = (1 if N == 0 else 0) - sum(comb(N, 2 * k) * E[N - 2 * k] for k in range(1, N // 2 + 1))
A657 = [(-1) ** n * sum(comb(n, k) * E[n + k] for k in range(n + 1)) for n in range(L)]
print('A000657:', A657[:8]); test('A000657', A657)
print('  v2(A000657(n)) n=1..20:', [ (x & -x).bit_length() - 1 for x in A657[1:21]])

# A276371: A' = A(1+A^4)/2, A(0)=1, e.g.f.  -> use exact Fractions on Taylor coefficients
LL = 140
A = [Fraction(0)] * LL; A[0] = Fraction(1)
def mulser(a, b, n):
    return sum(a[i] * b[n - i] for i in range(n + 1))
# work with ordinary coefficients t_n = a(n)/n!
P2 = [Fraction(0)] * LL; P4 = [Fraction(0)] * LL; P5 = [Fraction(0)] * LL
for n in range(LL - 1):
    P2[n] = mulser(A, A, n); P4[n] = mulser(P2, P2, n); P5[n] = mulser(P4, A, n)
    A[n + 1] = (A[n] + P5[n]) / 2 / (n + 1)
A276 = [int(A[n] * factorial(n)) for n in range(LL - 1)]
assert all(A[n] * factorial(n) == A276[n] for n in range(LL - 1))
print('A276371:', A276[:10])
test('A276371', A276, range(2, 41))
print('  A276371 mod 4:', [x % 4 for x in A276[:24]])
print('  A276371 mod 8:', [x % 8 for x in A276[:24]])
