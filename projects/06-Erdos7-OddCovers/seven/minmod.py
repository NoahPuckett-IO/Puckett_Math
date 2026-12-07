"""Float engine for DLLY Section 5 style bounds (least modulus of odd distinct coverings). Sanity tool.
Initial primes: list of (p, delta, s, k, gamma): Z_p = s*X - k ; L_p = c E(Z_p - delta)^+ ; next D_p uses gamma.
Rest: primes p > all initial, in increasing order, Z_p = X/(p-1), delta from Table 2 (A_p/(p-1)), 71/200 to 1e5, 1/2 after.
"""
import numpy as np, math, sys
sys.path.insert(0, '..')
from engine import PR, D_dist, D_moments
import repro_9divQ as r9

def table_delta(p):
    A = r9.A_of(p)
    if A is not None: return A / (p - 1)
    return 71 / 200 if p <= 10 ** 5 else 0.5

class E:
    def __init__(s, H=36000, DS=10):
        s.H, s.DS = H, DS; s.prob = np.zeros(H + 1); s.prob[1] = 1.0; s.M1 = s.M3 = 1.0
    def mult(s, q, g):
        H, DS = s.H, s.DS
        dist = {1: 1 - g / q}; dist.update({d: g * (q - 1) / q ** d for d in range(2, DS + 1)})
        new = np.zeros(H + 1); new[1] += 1 - sum(dist.values())
        for d, v in dist.items():
            idx = np.arange(1, H // d + 1); new[idx * d] += v * s.prob[idx]
        s.prob = new
        m1, m3 = D_moments(q, g); s.M1 *= m1; s.M3 *= m3
    def Epos(s, a):
        if a <= 1: return s.M1 - a   # X >= 1
        n = int(math.ceil(a)); t = np.arange(1, n); t = t[t < a]
        assert a <= s.H
        return s.M1 - a + float(np.sum((a - t) * s.prob[t]))

def total(initial, H=36000, P1=10 ** 5, delta_rest=table_delta, verbose=False):
    e = E(H)
    parts = [0.0, 0.0, 0.0, 0.0]
    done = set()
    for (p, d, sc, k, g) in initial:
        c = 1 / (1 - d)
        # E(sX - k - d)^+ = s E(X - (k+d)/s)^+ ; plus truncation error for X>H: c*s*E X^3/H^2
        L = c * sc * e.Epos((k + d) / sc) + c * sc * e.M3 / H ** 2
        parts[0] += L; done.add(p)
        if verbose: print('init', p, round(L, 6), 'EX', round(e.M1, 4))
        e.mult(p, g)
    for p in PR:
        if p in done or p < max(done): continue
        if p <= P1:
            d = delta_rest(p); c = 1 / (1 - d)
            parts[1] += c / (p - 1) * e.Epos(d * (p - 1)); e.mult(p, c)
        else:
            d = 0.5; c = 2.0
            parts[2] += c * 4 * e.M3 / (27 * d * d * (p - 1) ** 3)
            m1, m3 = D_moments(p, c); e.M1 *= m1; e.M3 *= m3
    parts[3] = 32 * e.M3 / (27 * 2366 * 664578 ** 2)
    return parts, sum(parts)

def std(p, d, excl=(), eta=1.0):
    """normal prime: Z = eta * sum_e p^-e (X - [p^e excluded]) ; gamma = eta*c"""
    s = eta / (p - 1); k = eta * sum(p ** -e for e in excl)
    return (p, d, s, k, eta / (1 - d))

if __name__ == '__main__':
    # Prop 5.1: moduli >= 15 : excluded 3,9 (p=3), 5, 7, 11, 13
    init = [std(3, 11 / 200, (1, 2)), std(5, 161 / 3200, (1,)), std(13, 311 / 3200, (1,)), std(7, 303 / 1600, (1,)), std(11, 333 / 1600, (1,))]
    print('Prop5.1', total(init), 'paper 0.37955 0.55549 0.00532 0.0000791 = 0.9404471')
    # Prop 5.2 q=11: excluded 3,9,5,7 and the special 11 (eta=11/10 at 11)
    init = [std(3, 11 / 200, (1, 2)), std(5, 1 / 20, (1,)), std(11, 77 / 640, (1,), eta=11 / 10), std(7, 19 / 100, (1,))]
    print('Prop5.2 q=11', total(init), 'paper 0.324201 0.663381 0.006095 0.0000906 = 0.9937682')
    init = [std(3, 11 / 200, (1, 2)), std(5, 161 / 3200, (1,)), std(13, 311 / 3200, (1,), eta=13 / 12), std(7, 303 / 1600, (1,)), std(11, 333 / 1600, (1,))]
    print('Prop5.2 q=13', total(init), 'paper 0.388466 0.567539 0.005510 0.0000819 = 0.9615969')
