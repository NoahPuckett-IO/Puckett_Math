"""Build the expansion of PROOF.md for many (m, E, l) and check it exactly."""
from math import isqrt, sqrt
from functools import lru_cache
import sys
sys.setrecursionlimit(10000)

def mul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
def M(c): return [[c, 1], [1, 0]]
def inv(A):
    d = A[0][0]*A[1][1] - A[0][1]*A[1][0]
    assert d in (1, -1)
    return [[A[1][1]*d, -A[0][1]*d], [-A[1][0]*d, A[0][0]*d]]

def parents(p, q):              # Farey parents of p/q, q >= 2
    b = pow(p, -1, q); a = (p*b - 1)//q
    return (a, b), (p - a, q - b)

@lru_cache(None)
def geo(p, q):                  # a geodesic from infinity to p/q
    if q == 1: return ((1, 0), (p, 1))
    return min((geo(*z) for z in parents(p, q)), key=len) + ((p, q),)

def entries(path):              # partial quotients of a Farey path from infinity
    G, out = [[1, 0], [0, 1]], []
    for p, q in path[1:]:
        I = inv(G); n = I[0][0]*p + I[0][1]*q; d = I[1][0]*p + I[1][1]*q
        assert abs(d) == 1
        out.append(n*d); G = mul(G, M(n*d))
    return out, G

cases = 0
for m in range(2, 401):
    if isqrt(m)**2 == m: continue
    v = 1
    while True:                 # least solution of u^2 - m v^2 = +-1
        s = [n for n in (-1, 1) if isqrt(m*v*v + n)**2 == m*v*v + n]
        if s or v > 20000: break
        v += 1
    if not s: continue
    u = isqrt(m*v*v + s[0]); F = [[u, m*v], [v, u]]; E = F
    for _ in range(3):
        u, v = E[0][0], E[1][0]; norm = u*u - m*v*v
        g = list(geo(u, v)); r = len(g) - 1
        for l in range(r, r + 9):
            if (-1)**l != norm: continue
            if v == 1:
                c = [u] + [2*u]*l if l % 2 else [u - 1] + [1, 2*u - 2]*(l//2)
            else:
                k = g[1][0]; assert u > v and k >= 1
                path = [g[0]] + [(k + j, 1) for j in range(l - r, 0, -1)] + g[1:]
                c, G = entries(path); assert len(c) == l
                for sg in (1, -1):
                    X = mul(inv(G), mul([[sg*t for t in row] for row in E], M(c[0])))
                    if X[0][1:] == [1] and X[1] == [1, 0]: c.append(X[0][0]); break
                else: raise AssertionError((m, l))
            assert all(c[1:]), (m, l, c)
            P = [[1, 0], [0, 1]]
            for a in c[1:]: P = mul(P, M(a))
            Q = mul(mul(M(c[0]), P), inv(M(c[0])))
            assert Q[0][0] == Q[1][1] and Q[0][1] == m*Q[1][0] and Q[1][0]   # fixes sqrt(m)
            assert Q[0][0]*Q[1][0] > 0                                        # sqrt(m) attracts
            T = Q
            for _ in range(6): T = mul(T, Q)
            assert abs(T[0][0]/T[1][0] - sqrt(m)) < 1e-9*sqrt(m) + 1e-4
            cases += 1
        E = mul(E, F)
print("cases:", cases, "- all partial quotients nonzero, all values correct")
