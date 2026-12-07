"""Generic float engine for the DLLY scalar distortion sum (sanity tool, not a certificate).
X0: initial comparison variable given as a list of independent multipliers (dicts d->prob, untruncated with moments).
Stages: primes p >= p0 (skipping a set), each with delta_p, gamma_p = c_p; stage bound
   L_p <= c_p * E( w * X/(p-1) - delta_p )^+   (w = 1 normally)
Truncated table: values u <= H of the product with multipliers d <= DSTAR (others -> 1), see DLLY (18)-(21).
"""
import numpy as np, math

def primes_upto(n):
    s = np.ones(n + 1, dtype=bool); s[:2] = False
    for i in range(2, int(n ** 0.5) + 1):
        if s[i]: s[i * i::i] = False
    return [int(x) for x in np.nonzero(s)[0]]

PR = primes_upto(10 ** 7)

def D_dist(q, gamma, dmax=60):
    """P(D=d) for D=T+1, P(T>=e)=gamma/q^e."""
    out = {1: 1 - gamma / q}
    for d in range(2, dmax + 1): out[d] = gamma * (q - 1) / q ** d
    return out

def D_moments(q, gamma):
    return (1 + gamma / (q - 1), 1 + gamma * (7 * q * q - 2 * q + 1) / (q - 1) ** 3)

class Engine:
    def __init__(self, H=36000, DSTAR=10):
        self.H, self.DSTAR = H, DSTAR
        self.prob = np.zeros(H + 1); self.prob[1] = 1.0
        self.M1 = self.M3 = 1.0
    def mult(self, dist, m1, m3):
        H, DS = self.H, self.DSTAR
        new = np.zeros(H + 1)
        tail = 1.0 - sum(v for d, v in dist.items() if d <= DS)
        new[1] += tail  # whole mass of prob (sum may be <1 due to truncation) -- use 1 as upper bound
        for d, v in dist.items():
            if d > DS: continue
            idx = np.arange(1, H // d + 1)
            new[idx * d] += v * self.prob[idx]
        self.prob = new
        self.M1 *= m1; self.M3 *= m3
    def Epos(self, a):
        """upper bound for E(X - a)^+"""
        if a <= 0: return self.M1 - a
        assert a <= self.H
        t = np.arange(0, int(math.ceil(a)))
        t = t[t >= 1]
        return self.M1 - a + float(np.sum((a - t) * self.prob[t]))

def run(eng, primes, delta_of, P1=10 ** 5, tail_delta=None, verbose=False, skip=()):
    """sum of stage bounds over primes in 'primes' order (increasing), using table up to P1, then cubic bound."""
    S = 0.0; S2 = 0.0
    td = tail_delta
    last = None
    for p in primes:
        if p in skip: continue
        if p <= P1:
            d = delta_of(p); c = 1 / (1 - d)
            L = c / (p - 1) * eng.Epos(d * (p - 1))
            S += L
            eng.mult(D_dist(p, c, eng.DSTAR + 1), *D_moments(p, c))
        else:
            d = td if td is not None else delta_of(p); c = 1 / (1 - d)
            L = c * 4 * eng.M3 / (27 * d * d * (p - 1) ** 3)
            S2 += L
            eng.M1 *= D_moments(p, c)[0]; eng.M3 *= D_moments(p, c)[1]
        last = p
        if verbose and p < 60: print(p, round(L, 6))
    # tail beyond 1e7 (Lemma 2.10 shape), crude: C*M3/(b^2 l^2 (2l-beta+3)), beta=15,l=13
    d = td if td is not None else delta_of(PR[-1]); c = 1 / (1 - d)
    C = c * 4 / (27 * d * d)
    b = 664578
    S3 = C * eng.M3 / (b ** 2 * 13 ** 2 * 14)
    return S, S2, S3, S + S2 + S3
