# reproduce DLLY 5|Q: gamma_3 = 2 conditioning, primes p>=7 delta=3/10, H=1600, d*=10, P1=5000 -> 0.8364915559
from engine import *
e = Engine(H=1600)
e.mult(D_dist(3, 2.0, 11), *D_moments(3, 2.0))
print(run(e, [p for p in PR if p >= 7], lambda p: 0.3, P1=5000))
