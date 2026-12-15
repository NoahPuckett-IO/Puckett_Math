# All proved reduction rules for D_h(A) = 4|A| + |A∩[0,h)| - #{w in 4A-A : w > -h}, A ⊆ Z>=0, 0 in A.
# Induction hypothesis on smaller sets X (0 in X):  D(X) <= f(X),  f = 4 if X is an AP, else min(8, |X|+4).
# A rule "applies" to A if it certifies D(A) <= 8 (for |A| >= 5) uniformly in h.
# Cut notation: i in 1..n-1, L = A[:i] (prefix, a = max L), V = A[i:], a' = min V, g = a'-a,
#   Vhat = V - a', n_g = |A ∩ [0,4g)|, k_g = #residues mod 4 of A ∩ [0,4g).
def isap(X): return len(X) <= 2 or len(set(X[k+1]-X[k] for k in range(len(X)-1))) == 1
def f(X):
    # proved: AP of length 1 or >=4 has D = 4; AP of length 2 or 3 has D = 6 (all h)
    if isap(X): return 4 if (len(X)==1 or len(X)>=4) else 6
    return min(8, len(X)+4)

def classes(A):
    cl = {}
    for x in A: cl.setdefault(x % 4, []).append((x - x % 4)//4)
    return cl

def rule(A):
    n = len(A)
    if isap(A): return 'AP'
    cl = classes(A)
    # FD direct bound: D <= 4 + sum_j |A ∩ (0, m_j/4]|
    if len(cl) == 4:
        mins = [min(x for x in A if x % 4 == j) for j in range(4)]
        if 4 + sum(sum(1 for x in A if 0 < x and 4*x <= m) for m in mins) <= 8: return 'FD'
    for i in range(1, n):
        a, ap = A[i-1], A[i]; g = ap - a; L = A[:i]; V = A[i:]; Vh = [x - ap for x in V]
        low = [x for x in A if x < 4*g]; ng = len(low); kg = len(set(x % 4 for x in low))
        # T1 (no induction on V): delta <= (4-k_g)(|V|-1) + 4 - n_g ; D(A) <= D(L) + delta
        d1 = (4 - kg)*(len(V) - 1) + 4 - ng
        if d1 <= 0 or f(L) + d1 <= 8: return 'T1'
        # G (induction on V): a <= 3g: D(A) <= D(L) + D(Vh) - n_g ;  a > 3g: D(A) <= D(L) + D(Vh) + (a-3g) - |L|
        if a <= 3*g:
            if f(L) + f(Vh) - ng <= 8: return 'G'
            if i <= 4 and len(L) + 4 - ng <= 0: return 'Bot'      # D(A) <= D(Vh) + D(L) - n_g with D(L) <= |L|+4
        else:
            if f(L) + f(Vh) + (a - 3*g) - len(L) <= 8: return "G'"
        # chain-top (exact Cauchy-Davenport chain loss per class)
        tot = 0
        for j, B in cl.items():
            B = sorted(B); best = None
            for vi, v in enumerate(V):
                ks = [k for k, b in enumerate(B) if v - b >= a + 1]
                if ks:
                    loss = vi + (len(B) - 1 - max(ks)); best = loss if best is None else min(best, loss)
            if best is not None: tot += max(0, len(V) + len(B) - 1 - best)
        dc = 4*len(V) - tot
        if dc <= 0 or f(L) + dc <= 8: return 'chain'
    return None
