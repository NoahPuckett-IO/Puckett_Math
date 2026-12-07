# 7 | Q attempt: assume 7 does not divide Q. Condition 3 (gamma3=2) [and optionally pure 5-powers], stage 5, then p>=11.
from engine import *
import sys
def total(option, d5, dl, H=8000, P1=20000, DS=10):
    e = Engine(H=H, DSTAR=DS)
    e.mult(D_dist(3, 2.0, DS + 1), *D_moments(3, 2.0))
    c5 = 1 / (1 - d5)
    # stage 5 exact over D3 distribution
    D3 = D_dist(3, 2.0, 200)
    if option == 'A':
        L5 = c5 * sum(pr * max(d / 4 - d5, 0) for d, pr in D3.items()); g5 = c5
    else:
        L5 = c5 * sum(pr * max((d - 1) / 3 - d5, 0) for d, pr in D3.items()); g5 = c5 * 4 / 3
    e.mult(D_dist(5, g5, DS + 1), *D_moments(5, g5))
    S, S2, S3, T = run(e, [p for p in PR if p >= 11], dl, P1=P1)
    return L5, S, S2, S3, L5 + T
for opt in 'AB':
    for d5 in (0.0, 0.1, 0.2, 0.3):
        for dd in (0.25, 0.3, 0.35):
            r = total(opt, d5, lambda p, dd=dd: dd)
            print(opt, d5, dd, [round(x, 4) for x in r])
