"""Joint-comparison reduction (DLLY Lemmas 3.2-3.3, eq. (36)) for the squarefree recursion. Float estimate.
U <= U_sc - sum_k sum_s nu_k(s) Delta_k(Z_k(s)) min{B0_k(s), 1/c_k},
 Z_k(s) = eta_k (2^s - ex_k)/p_k,  Delta_k(z) = c_k - 1/(1-z) for z < delta_k else 0,
 B0_k(s) = (1/p_k)(F_{k+1}(s+1) - F_{k+1}(s)),  F = reference future bound (stages k+1..K2 only: a valid lower bound),
 nu: common subprobability kernel, M(0) = 1 - a_k, M(1) = kappa_k(Z_k(s))/p_k (state-dependent version)."""
import numpy as np, sys
from sqf import run, table1, P
def joint(delta_of, special=None, K2=20000, KRED=20000, S=48, statedep=True):
    special = special or {}
    pw = 2.0 ** np.arange(S + 2)
    ks = range(1, K2 + 1)
    p = np.array([P[k - 1] for k in ks]); d = np.array([delta_of(k, P[k - 1]) for k in ks])
    eta = np.array([special.get(k, 1.0) for k in ks]); c = 1 / (1 - d); a = eta * c / p
    ex = np.array([1.0 if k in (3, 4) else 0.0 for k in ks])
    A = ex + p * d / eta
    # L_k(s) = a_k (2^s - A_k)^+  (k>=3)
    def Lk(i, s_arr):
        if i < 2: return np.zeros_like(s_arr, dtype=float)
        return a[i] * np.maximum(pw[s_arr] - A[i], 0)
    sv = np.arange(S + 2)
    # backward: F[i] = future from stage i (0-based) given S = s before stage i
    F = np.zeros(S + 3)  # F_{K2+1} = 0
    Fs = [None] * (K2 + 1); Fs[K2] = F.copy()
    for i in range(K2 - 1, -1, -1):
        nf = np.zeros(S + 3)
        nf[:S + 2] = Lk(i, sv) + (1 - a[i]) * F[:S + 2] + a[i] * F[1:S + 3]
        nf[S + 2] = nf[S + 1] * 2  # crude cap (never reached)
        F = nf; Fs[i] = F
    # forward nu with common kernel; reductions
    nu = np.zeros(S + 2); nu[0] = 1.0; red = 0.0
    for i in range(min(KRED, K2)):
        z = eta[i] * (pw[:S + 2] - ex[i]) / p[i]
        small = z < d[i]
        kap = np.where(small, 1 / (1 - np.minimum(z, 0.999)), c[i]) * eta[i]  # density multiplier incl. eta
        if i >= 2 and eta[i] == 1.0:
            Delta = np.where(small, c[i] - 1 / (1 - np.minimum(z, 0.999)), 0.0)
            B0 = (Fs[i + 1][1:S + 3] - Fs[i + 1][:S + 2]) / p[i]
            red += float(np.sum(nu * Delta * np.minimum(B0, 1 / c[i])))
        m1 = (kap if statedep else np.ones(S + 2) * eta[i]) / p[i]
        nn = nu * (1 - a[i]); nn[1:] += (nu * m1)[:-1]; nu = nn
    return red, Fs[0][0]
if __name__ == '__main__':
    for name, sp in [('m>=10', {}), ('m=7', {4: 7 / 6})]:
        red, F0 = joint(table1, sp)
        full = run(table1, special=sp)[3]
        print(name, 'U_sc(full)=', round(full, 6), 'F0(K2)=', round(F0, 6), 'reduction=', round(red, 6), '=> bound', round(full - red, 6), flush=True)
