"""My own reimplementation of the finite reduction in SignedSumsetDisagreement.md,
written from the text only, with exact fractions."""
from fractions import Fraction as Fr

def isprime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def test1(p, q):
    return Fr((p + 1) * (q - 1), 4 * p * q) > Fr(1, 2 * p) + Fr(p - 1, 2 * q * q) + Fr(q - 1, 2 * p * p)

def get_R(p, q):
    R = p
    while (q - 1) % (2 * R) == 0:
        R *= p
    return R

def get_g(p, q, R):
    g = Fr(0)
    for j in range(2, p, 2):
        u = Fr(j, R); v = (q * u) % 2
        if v >= 1 + Fr(1, q):
            g += min(2 - v, Fr(q, R))
    if g == 0:
        j = p - 2
        u = Fr(j, R); v = (q * u) % 2
        if v >= 1 + Fr(2, q):
            cap = Fr(q, p * R) if j == 1 else Fr(q, R)
            g += min((v - 1) / 2, cap)
    return g

def labels(p, q):
    if test1(p, q): return []
    R = get_R(p, q); g = get_g(p, q, R)
    B = 1
    while p ** B < 16 * q: B += 1
    out = []
    for b in range(1, B + 1):
        P = p ** b; r = Fr(q, P); L = Fr(b * (p - 1), 2 * q)
        if R <= P and g > L + r / 2:
            return out
        if b == B:
            out.append(-b); return out
        if r >= Fr(6, 5):
            ok = Fr(2, 3) * r - (r + 3) / q > L + r / 2
        else:
            ok = R <= P and g > L + r * (Fr(1, 8) + Fr(1, 2 * q))
        if not ok: out.append(b)
    return out

def zone_length(p, q, h):
    c = abs(h); total = Fr(0)
    for i in range(1, c + 1):
        T = p ** i
        hi = min(Fr(1), Fr(2 * p, T)); lo = Fr(0) if i == c else Fr(2, T)
        S = q * q if (i == h and h > 0) else min(q * q, p * T)
        ivs = []
        for j in range(0, i + 1):
            for d, w in ((p ** j, Fr(1, q * q)), (p ** j * q, Fr(1, S))):
                k = 1
                while Fr(k, d) < hi:
                    l = max(Fr(k, d) + w, lo); u = min(Fr(k + 1, d), hi)
                    if u > l: ivs.append((l, u))
                    k += 2
        ivs.sort(); e = lo
        for l, u in ivs:
            total += max(Fr(0), u - max(l, e)); e = max(e, u)
    return total

if __name__ == "__main__":
    pairs = [(p, q) for p in (3, 5, 7) for q in range(p + 1, 200 * p) if isprime(q)]
    pairs += [(p, q) for p in range(11, 48) if isprime(p) for q in range(p + 1, 30 * p) if isprime(q)]
    for p, q in pairs:
        ls = labels(p, q)
        if ls:
            res = []
            for h in ls:
                N = zone_length(p, q, h)
                res.append(f"{h}:{float(N):.5f}{'' if N > Fr(1,2) else ' FAIL'}")
            print(p, q, " ".join(res))
