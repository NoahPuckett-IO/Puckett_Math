# Light sanity checks for the A403235 analysis (the proof does not depend on these).
def fib(N):
    F = [0, 1]
    while len(F) < N: F.append(F[-1] + F[-2])
    return F
F = fib(3000); L = [2, 1]
while len(L) < 3000: L.append(L[-1] + L[-2])
def S(i, k): return sum(F[m] ** 2 for m in range(i, i + k))
bad = 0
for k in range(1, 60):
    for i in range(1, 60):
        s = S(i, k)
        if k % 2 == 0: bad += s != F[k] * F[2 * i + k - 1]
        else: bad += 5 * s != L[k] * L[2 * i + k - 1] + 2 * (-1) ** (i - 1)
print('identity failures:', bad)
def pisano(m):
    a, b, t = 0, 1, 0
    while True:
        a, b, t = b, (a + b) % m, t + 1
        if a == 0 and b == 1: return t
def member(k):
    P = pisano(k) if k > 1 else 1
    a, b = 0, 1                      # F_{i-1}, F_i at i = 1
    # S(i,k) = F_{i+k-1}F_{i+k} - F_{i-1}F_i (mod k); precompute F mod k over 2 periods + k
    Fm = [0, 1]
    for _ in range(P + k + 2): Fm.append((Fm[-1] + Fm[-2]) % k)
    return any((Fm[i + k - 1] * Fm[i + k] - Fm[i - 1] * Fm[i]) % k == 0 for i in range(1, P + 1))
data = [1,2,3,5,7,10,11,12,13,15,17,19,23,24,25,26,29,31,34,35,36,37,41,43,47,48,50,53,59,60,61,67,71,72,73,74,75,79,83,89,91,93,96,97,101,103,105,106,107,108,109,110,113,119,120,122,125,127,129,130,131,137]
print('matches OEIS data:', [k for k in range(1, 138) if member(k)] == data)
import sympy
ps = [p for p in sympy.primerange(3, 400) if p != 5]
print('p^2 members among p<400:', [p for p in ps if member(p * p)])
def lucas_mod(k, m):
    # L_k mod m by fast doubling on (F_k, F_{k+1})
    def fd(n):
        if n == 0: return (0, 1)
        a, b = fd(n >> 1)
        c = a * ((2 * b - a) % m) % m; d = (a * a + b * b) % m
        return (d, (c + d) % m) if n & 1 else (c, d)
    f, g = fd(k)
    return (2 * g - f) % m          # L_k = 2F_{k+1} - F_k
print('primes 3 <= p < 10^5, p != 5, with L_p == 1 mod p^2 (Wall-Sun-Sun):',
      [p for p in sympy.primerange(3, 10 ** 5) if p != 5 and lucas_mod(p, p * p) == 1])
