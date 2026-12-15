"""A276371 modulo 2^e and odd moduli; residues computed mod 2^E via the ODE 2A' = A + A^5 on Hurwitz coefficients."""
from math import comb, gcd
def phi(m): return sum(1 for t in range(1, m + 1) if gcd(t, m) == 1)
L = 400
MOD = 2 ** 40 * 3 ** 12 * 5 ** 8 * 7 ** 6
# Hurwitz recurrences: A5 = A^5 via binomial convolutions; a(n+1) = (a(n) + A5(n))/2 exactly -> need exact ints; do exact
a = [1]; A2 = []; A4 = []; A5 = []
for n in range(L):
    A2.append(sum(comb(n, i) * a[i] * a[n - i] for i in range(n + 1)))
    A4.append(sum(comb(n, i) * A2[i] * A2[n - i] for i in range(n + 1)))
    A5.append(sum(comb(n, i) * A4[i] * a[n - i] for i in range(n + 1)))
    t = a[n] + A5[n]
    assert t % 2 == 0
    a.append(t // 2)
print('A276371 first terms:', a[:8])
def eventual(r, Pmax=300, smax=40):
    for P in range(1, Pmax):
        for s0 in range(smax):
            if all(r[i] == r[i + P] for i in range(s0, len(r) - P)):
                return P, s0
    return None, None
for e in range(1, 9):
    q = 2 ** e
    P, s0 = eventual([x % q for x in a])
    print(f'mod 2^{e}: period {P} (phi={phi(q)}), from n={s0}')
print('mod 4 equals (-1)^floor(n/2) for n<=400:', all(a[n] % 4 == (1 if (n // 2) % 2 == 0 else 3) for n in range(len(a))))
for q in (3, 9, 27, 5, 25, 7, 49, 11, 13, 12, 20, 24):
    P, s0 = eventual([x % q for x in a])
    print(f'mod {q}: period {P} (phi={phi(q)}) from n={s0}')
