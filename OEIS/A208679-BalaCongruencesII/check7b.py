from fractions import Fraction
from math import factorial, gcd, comb
import json, subprocess

def phi(m): return sum(1 for t in range(1, m + 1) if gcd(t, m) == 1)
def eventual(seq, m, Pmax=130, smax=60):
    r = [x % m for x in seq]
    for P in range(1, Pmax):
        for s0 in range(0, smax):
            if all(r[i] == r[i + P] for i in range(s0, len(r) - P)):
                return P, s0
    return None, None

# E_n check for the A276371 mod-4 lemma: 4E_n = s1(n)(14-5^n) - s3(n)(5*3^n+8) == 0 mod 32 for n mod 8
s1 = lambda n: [1, 1, -1, -1][n % 4]
s3 = lambda n: [1, -1, -1, 1][n % 4]
print('mod-32 identity for n=0..63:', all((s1(n) * (14 - 5 ** n) - s3(n) * (5 * 3 ** n + 8)) % 32 == 0 for n in range(64)))
# direct check: Hurwitz coefficients of C + C^5 - 2C' divisible by 8, C = cos x + sin x
L = 40
C = [Fraction([1, 1, -1, -1][n % 4], factorial(n)) for n in range(L)]
def mul(a, b): return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(L)]
C2 = mul(C, C); C4 = mul(C2, C2); C5 = mul(C4, C)
E = [(C[n] + C5[n]) * factorial(n) - 2 * [1, -1, -1, 1][n % 4] for n in range(L - 1)]
print('C+C^5-2C\' coefficients divisible by 8:', all(e.denominator == 1 and int(e) % 8 == 0 for e in E))

# A012780: arcsin(tan x), odd powers
LL = 2 * 90
T = [Fraction(0)] * LL  # tan x ordinary coeffs
# tan via t' = 1 + t^2
for n in range(LL - 1):
    sq = sum(T[i] * T[n - i] for i in range(n + 1))
    T[n + 1] = ((1 if n == 0 else 0) + sq) / (n + 1)
# arcsin(u) = sum_{j} C(2j,j)/(4^j (2j+1)) u^{2j+1}
res = [Fraction(0)] * LL
powu = T[:]  # u^1
u2 = [sum(T[i] * T[n - i] for i in range(n + 1)) for n in range(LL)]
j = 0
while True:
    coef = Fraction(comb(2 * j, j), 4 ** j * (2 * j + 1))
    if all(x == 0 for x in powu[:LL]): break
    for n in range(LL): res[n] += coef * powu[n]
    powu = [sum(powu[i] * u2[n - i] for i in range(n + 1)) for n in range(LL)]
    j += 1
    if j > LL: break
A012780 = [res[2 * n + 1] * factorial(2 * n + 1) for n in range(LL // 2 - 1)]
assert all(x.denominator == 1 for x in A012780)
A012780 = [int(x) for x in A012780]
print('A012780:', A012780[:6])
bad = []
for m in range(2, 81):
    P, s0 = eventual(A012780, m, 60, 30)
    if P is None or phi(m) % P: bad.append((m, P, phi(m)))
print('A012780 period|phi m<=80:', not bad, bad[:8])
for m in (4, 8, 16, 32, 3, 9, 27):
    print('  A012780 mod', m, [x % m for x in A012780[:20]])
