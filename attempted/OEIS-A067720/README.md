# OEIS A067720 (totient coincidence) — **dropped**

Conjecture: φ(k² + 1) = k·φ(k + 1) implies k + 1 is prime, except k = 8.

- `scan.py`: scanned to 10⁷. k = 8 is the only exception; k | φ(k² + 1) holds for about 4.6% of k.
- Reformulated as ψ(k² + 1) = k(ψ(k + 1) − 1) + 1 with ψ(x) = x − φ(x).
- Why dropped: a Lehmer/Carmichael-type totient coincidence with no structural handle.
