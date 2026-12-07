"""minmod + 'cond' mode: at prime p, reference = uniform on complement of the pure p-power classes.
eta_p = 1/(1 - sum_{allowed pure e} p^-e);  Z_p = eta_p * (X - 1)/(p-1) (+ further exclusions handled by caller);
gamma_p = eta_p * c_p.  Plain mode: Z_p = X/(p-1) - k, gamma = c."""
import numpy as np, math
from minmod import E, PR, D_moments, table_delta

def total2(initial, cond_rest=True, H=36000, P1=10 ** 5, delta_rest=table_delta, verbose=False, cond_from=0):
    e = E(H); parts = [0.0] * 4; done = set()
    for (p, d, sc, k, g) in initial:
        c = 1 / (1 - d)
        L = c * sc * e.Epos((k + d) / sc) + c * sc * e.M3 / H ** 2
        parts[0] += L; done.add(p); e.mult(p, g)
        if verbose: print('init', p, round(L, 6))
    for p in PR:
        if p in done or p < max(done): continue
        if p <= P1:
            d = delta_rest(p); c = 1 / (1 - d)
            if cond_rest and p >= cond_from:
                eta = (p - 1) / (p - 2); s = eta / (p - 1)
                parts[1] += c * s * e.Epos((s + d) / s); e.mult(p, eta * c)
            else:
                parts[1] += c / (p - 1) * e.Epos(d * (p - 1)); e.mult(p, c)
        else:
            d = 0.5; c = 2.0
            parts[2] += c * 4 * e.M3 / (27 * d * d * (p - 1) ** 3)
            m1, m3 = D_moments(p, c); e.M1 *= m1; e.M3 *= m3
    parts[3] = 32 * e.M3 / (27 * 2366 * 664578 ** 2)
    return parts, sum(parts)

def cnd(p, d, allowed_pure_sum, extra_k=0.0):
    """cond-mode initial prime: removes pure powers (allowed ones by conditioning, excluded ones simply absent)."""
    eta = 1 / (1 - allowed_pure_sum); s = eta / (p - 1)
    return (p, d, s, s + eta * extra_k, eta / (1 - d))
