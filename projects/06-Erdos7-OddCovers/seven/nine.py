# Least modulus exactly 9: class 0 mod 9 removed (nu_3 uniform on its complement, eta_3 = 9/8); excluded moduli 3,9,5,7.
from minmod import *
import itertools, time, sys
def spec(p, d):
    if p == 3: return std(3, d, (1, 2), eta=9 / 8)
    if p in (5, 7): return std(p, d, (1,))
    return std(p, d, ())
def run(order, ds, **kw):
    return total([spec(p, d) for p, d in zip(order, ds)], **kw)
if __name__ == '__main__':
    t = time.time()
    for order in [(3, 5, 7, 11, 13), (3, 5, 11, 7, 13), (5, 3, 7, 11, 13), (5, 7, 3, 11, 13)]:
        ds = [1 / 16 if p == 3 else (0.05 if p in (5,) else 0.15) for p in order]
        print(order, run(order, ds), round(time.time() - t, 1), flush=True)
