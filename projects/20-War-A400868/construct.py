# Explicit never-ending deals for the loser-first War (A400868), n = 2^v * m, m odd >= 3.
# Registers: A's card at queue position i has register (i mod 2s); B's has (i mod 2s) XOR s, s = 2^v,
# at a time t = 0 (start of a B-run) with |A| = L0 = 2sc, |B| = s(m-2c). Card values increase with register weight.
# Deal: for m = 1 mod 4 (v >= 1), undo s/2 B-wins to reach |A| = |B| = n/2; otherwise start at the phase where
# the sizes are balanced.
import sys
from war import step
def popcount(x): return bin(x).count('1')
def family_state(n):
    v = 0
    while n % (2 ** (v + 1)) == 0: v += 1
    s = 2 ** v; m = n // s
    assert m % 2 == 1 and m >= 3
    if v == 0:
        L0 = (n + 1) // 2 if ((n + 1) // 2) % 2 == 0 else (n - 1) // 2
        c = L0 // 2
    elif m % 4 == 3: c = (m + 1) // 4
    else: c = (m - 1) // 4
    L0 = 2 * s * c
    regsA = [i % (2 * s) for i in range(L0)]
    regsB = [(i % (2 * s)) ^ s for i in range(n - L0)]
    # assign values: sort all (weight, tiebreak) and number 1..n
    items = [(popcount(r), 0, i) for i, r in enumerate(regsA)] + [(popcount(r), 1, i) for i, r in enumerate(regsB)]
    order = sorted(items)
    val = {}
    for rank, it in enumerate(order, 1): val[(it[1], it[2])] = rank
    A = tuple(val[(0, i)] for i in range(L0)); B = tuple(val[(1, i)] for i in range(n - L0))
    return A, B, s, m
def to_deal(A, B, n, s, m):
    if abs(len(A) - len(B)) <= 1: return A, B
    if s > 1 and m % 4 == 1:
        for _ in range(s // 2):          # undo a B-win: B ends with (x, y), x < y
            x, y = B[-2], B[-1]; assert x < y
            A = (x,) + A; B = (y,) + B[:-2]
        return A, B
    # otherwise play forward until balanced
    for _ in range(4 * n):
        if abs(len(A) - len(B)) <= 1: return A, B
        A, B = step(A, B)
    raise RuntimeError('no balanced state')
def never_ends(A, B, cap=10 ** 6):
    seen = set(); st = (A, B)
    for _ in range(cap):
        if not st[0] or not st[1]: return False
        if st in seen: return True
        seen.add(st); st = step(*st)
    raise RuntimeError('cap')
if __name__ == "__main__":
    for n in range(3, int(sys.argv[1]) + 1):
        if n & (n - 1) == 0: continue
        A, B, s, m = family_state(n)
        dA, dB = to_deal(A, B, n, s, m)
        ok = never_ends(dA, dB) and abs(len(dA) - len(dB)) <= 1 and sorted(dA + dB) == list(range(1, n + 1))
        print(n, 's', s, 'm', m, 'deal sizes', len(dA), len(dB), 'never ends:', ok, ('deal ' + str(dA) + ' | ' + str(dB)) if n <= 12 else '')
