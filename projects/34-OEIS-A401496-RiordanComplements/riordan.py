# binary Riordan matrices of order m: entries R[r][c] = [t^r] g f^c (mod 2), 0<=c<=r<m
import sys, itertools
def mul(a, b, m):
    out = [0]*m
    for i, x in enumerate(a):
        if x:
            for j in range(m - i):
                if b[j]: out[i+j] ^= 1
    return out
def mat(g, f, m):
    cols = []
    col = g[:]
    for c in range(m):
        cols.append(tuple(col[c:]))
        col = mul(col, f, m)
    return tuple(cols)
def val(a):
    for i, x in enumerate(a):
        if x: return i
    return 10**9
for m in range(1, int(sys.argv[1]) + 1):
    allm = {}
    for gb in range(2**m):
        g = [(gb >> i) & 1 for i in range(m)]
        for fb in range(2**(m-1)):
            f = [0] + [(fb >> i) & 1 for i in range(m-1)]
            M = mat(g, f, m)
            if M not in allm: allm[M] = (g, f)
    L = tuple(tuple([1]*(m-c)) for c in range(m))
    good = []
    for M, (g, f) in allm.items():
        C = tuple(tuple(x ^ y for x, y in zip(a, b)) for a, b in zip(M, L))
        if C in allm: good.append((g, f))
    # tabulate by (a=v(g), b=v(f+t)) where f taken mod t^(m-a)
    tab = {}
    for g, f in good:
        a = val(g)
        if a >= m: key = ('zero',)
        else:
            ft = f[:]; 
            if m > 1: ft[1] ^= 1
            b = val(ft[:m-a])
            key = (a, min(b, m-a))
        tab[key] = tab.get(key, 0) + 1
    print('m', m, 'n', m+1, 'riordan', len(allm), 'selfcomp', len(good))
    print('   ', sorted(tab.items(), key=str))
