import math
def tau(m): return sum(1 for d in range(1, m + 1) if m % d == 0)
def zag(D):   # a>0, c>0, b>a+c, b^2-4ac=D
    cnt = 0; b = 1
    while True:
        b += 1
        if b * b <= D: continue
        if (b * b - D) % 4: 
            if b > D: break
            continue
        P = (b * b - D) // 4
        if b > D + 2: break
        for a in range(1, P + 1):
            if P % a == 0 and a + P // a < b: cnt += 1
    return cnt
def S(D):
    s = 0
    for b in range(-int(math.isqrt(D)), int(math.isqrt(D)) + 1):
        if b * b < D and (D - b * b) % 4 == 0: s += tau((D - b * b) // 4)
    return s
bad = []
for D in range(5, 400):
    if math.isqrt(D) ** 2 == D or D % 4 not in (0, 1): continue
    z, s = zag(D), S(D)
    if 2 * z != s: bad.append((D, z, s))
print('D values where 2*#Zagier != S:', bad[:15], len(bad))
