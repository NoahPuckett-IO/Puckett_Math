"""Final-level treatment of persistent orbits.

k = 13: lift 1 -> 2 -> 14   (multipliers 2, 7)
k = 14: lift 1 -> 3 -> 15   (multipliers 3, 5), then the few-exception shift lemma (Allikvere Lemma 4.6,
        re-derived): for prime d | 15 with e = #{i : d does not divide w_i}, if 2 <= e and e * m_d < d where
        m_d = max # points of a d-point grid (spacing 1/d) in an open arc of length 2/(k+1), the whole residue
        class has the LR property (needs LRC(k-e)).
k = 15: lift 1 -> 2 -> 4 -> 8 -> 16 (already in the cascade) and the same lemma for d = 2 is vacuous.
"""
import sys, os, json, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lrc import lift_set


def m_d(d, k):
    # max number of points j/d (mod 1) inside an open arc of length 2/(k+1)
    # an open arc of length ell contains at most ceil(ell*d) points, and exactly that many can occur unless ell*d is an
    # integer, in which case at most ell*d points (open arc).
    ell_num, ell_den = 2 * d, (k + 1)        # ell*d = 2d/(k+1)
    if ell_num % ell_den == 0:
        return ell_num // ell_den
    return -(-ell_num // ell_den)


def near_gcd_ok(w, k, primes_d):
    for d in primes_d:
        e = sum(1 for x in w if x % d != 0)
        if 2 <= e and e * m_d(d, k) < d:
            return True, d, e
    return False, None, None


def try_route(k, p, rep, chain, cap):
    """Exact lifting along chain; returns sizes if the improper set becomes empty, None otherwise (or on cap)."""
    S, L = np.array(rep, dtype=np.int64).reshape(1, -1), 1
    sizes = []
    for c in chain:
        S, cnt = lift_set(S, L, c, p, k + 1, cap)
        if cnt > cap:
            return None
        L *= c
        sizes.append(int(cnt))
        if cnt == 0:
            return sizes
    return None


QUICK = {13: [[3, 2, 2], [5, 2, 2]], 14: [[2, 2, 3], [2, 2, 5]], 15: []}


def final_orbit(k, p, rep, maxkeep=2_000_000):
    tight = tuple(range(1, k + 1))
    if tuple(rep) != tight:
        for chain in QUICK.get(k, []):
            r = try_route(k, p, rep, chain, 20000)
            if r is not None:
                return dict(rep=list(rep), route=chain, sizes=r, improper=0, neargcd=0, unresolved=0)
    w = np.array(rep, dtype=np.int64).reshape(1, -1)
    if k == 13:
        chain = [2, 7]; dlist = [7, 2]
    elif k == 14:
        chain = [3, 5]; dlist = [3, 5]
    elif k == 15:
        chain = [2, 2, 2, 2]; dlist = [2]
    elif k == 7:
        chain = [2, 2, 2]; dlist = [2]
    else:
        raise ValueError(k)
    S, L = w, 1
    sizes = []
    for c in chain:
        S, cnt = lift_set(S, L, c, p, k + 1, maxkeep)
        if cnt > maxkeep:
            raise RuntimeError('overflow')
        L *= c
        sizes.append(int(cnt))
        if cnt == 0:
            return dict(rep=list(rep), sizes=sizes, improper=0, neargcd=0, unresolved=0)
    unresolved = []
    ng = 0
    for row in S:
        ok, d, e = near_gcd_ok([int(x) for x in row], k, dlist)
        if ok:
            ng += 1
        else:
            unresolved.append([int(x) for x in row])
    return dict(rep=list(rep), sizes=sizes, improper=int(S.shape[0]), neargcd=ng,
                unresolved=len(unresolved), unresolved_head=unresolved[:5])


if __name__ == '__main__':
    k = int(sys.argv[1]); p = int(sys.argv[2])
    rep = tuple(int(x) for x in sys.argv[3].split(','))
    print(json.dumps(final_orbit(k, p, rep)))
