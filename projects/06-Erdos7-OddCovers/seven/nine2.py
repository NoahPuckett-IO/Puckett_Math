from minmod2 import *
from nine import spec
import sys
def spec2(p, d):
    pure = {3: 1 / 6, 5: 1 / 20, 7: 1 / 42}.get(p, 1 / (p - 1))
    return cnd(p, d, pure)
order = (3, 5, 11, 7, 13); ds = [1 / 16, 0.05, 0.15, 0.15, 0.15]
print('plain init, plain rest', total2([spec(p, d) for p, d in zip(order, ds)], cond_rest=False))
print('plain init, cond rest ', total2([spec(p, d) for p, d in zip(order, ds)], cond_rest=True))
ds2 = [0.0, 0.05, 0.15, 0.15, 0.15]
print('cond init, cond rest  ', total2([spec2(p, d) for p, d in zip(order, ds2)], cond_rest=True, verbose=True))
