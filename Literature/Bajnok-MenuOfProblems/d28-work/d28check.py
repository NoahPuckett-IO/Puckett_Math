"""Independent check of the D.28 reduction.
For order n and exponent E (worst case E = rad(n)), count m in 1..n such that
no minimizer s | n of f(s) = (2*ceil(s*m/n) - 1) * (n/s) is available,
where s is available iff s*m <= n*gcd(s,E)  (Bajnok-Matzke Thm 5 with d = n/s).
Claim: bad count < n/4 for every n."""
import sys, math
import numpy as np

def factor(n):
    f = {}; p = 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def divisors(n):
    ds = [1]
    for p, e in factor(n).items():
        ds = [d * p**k for d in ds for k in range(e + 1)]
    return sorted(ds)

def bad_count(n, E=None):
    if E is None:
        E = math.prod(factor(n).keys()) if n > 1 else 1
    m = np.arange(1, n + 1, dtype=np.int64)
    best = None; best_av = None
    for s in divisors(n):
        f = (2 * (-(-(s * m) // n)) - 1) * (n // s)
        av = s * m <= n * math.gcd(s, E)
        best = f if best is None else np.minimum(best, f)
        fa = np.where(av, f, np.iinfo(np.int64).max)
        best_av = fa if best_av is None else np.minimum(best_av, fa)
    return int(np.count_nonzero(best_av > best))

if __name__ == "__main__":
    mode = sys.argv[1]
    worst = (0, None)
    if mode == "all":
        N = int(sys.argv[2])
        for n in range(1, N + 1):
            b = bad_count(n)
            r = b / n
            if r > worst[0]: worst = (r, n)
            if 4 * b >= n: print("FAIL", n, b);
        print("all n <=", N, "worst ratio", worst)
    elif mode == "list":
        for tok in sys.argv[2:]:
            n = int(tok); b = bad_count(n)
            print(n, b, round(b / n, 5), "OK" if 4 * b < n else "FAIL")
