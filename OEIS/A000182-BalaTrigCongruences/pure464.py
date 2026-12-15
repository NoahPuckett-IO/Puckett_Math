"""A000464 = sin x / cos 2x: test Bala's 'purely periodic from n>=1' claim modulo prime powers.
Also A002439 (sin 2x/(2cos 3x)) and A000182 for comparison. Residues computed mod q via Pascal rows."""
import sys

def seq_mod(q, L, c2, num):
    """f_N with sum_k c2^k C(N,2k) f_{N-2k} = num(N) (mod q), odd N up to 2L+1; return f_{2n+1}."""
    Nmax = 2 * L + 2
    f = [0] * (Nmax + 1)
    row = [1]
    for N in range(0, Nmax + 1):
        if N > 0:
            row = [1] + [(row[i] + row[i + 1]) % q for i in range(len(row) - 1)] + [1]
        if N % 2 == 1:
            v = num(N)
            pw = 1
            for k in range(1, N // 2 + 1):
                pw = pw * c2 % q
                v -= row[2 * k] * pw * f[N - 2 * k]
            f[N] = v % q
    return [f[2 * n + 1] for n in range(L)]

def report(name, c2, num, primes):
    for p in primes:
        for e in range(1, 8):
            q = p ** e
            P = (p - 1) * p ** (e - 1)
            L = 2 * P + 8
            if L > 1600: break
            r = seq_mod(q, L, c2, lambda N: num(N) % q)
            start = next(n for n in range(0, L - P) if all(r[m] == r[m + P] for m in range(n, L - P)))
            print(f'{name} mod {p}^{e}={q}: periodic (period phi) from n={start}', flush=True)

sgn = lambda N: (-1) ** ((N - 1) // 2)
report('A000464', -4, sgn, (3, 5, 7))
q = 81
r = seq_mod(q, 120, -4, lambda N: sgn(N) % q)
print('A000464 mod 81, n=1..12:', r[1:13], ' a(1+54)=', r[55], ' a(1+108)=', r[109], flush=True)
report('A002439', -9, lambda N: sgn(N) * 2 ** (N - 1), (5, 7))
