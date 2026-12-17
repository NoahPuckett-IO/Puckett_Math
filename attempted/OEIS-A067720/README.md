# OEIS A067720, the totient coincidence: dropped

*Noah Puckett · December 2026 · attempted*

**In one sentence.** No exception beyond k = 8 up to 10⁷, but no proof was found.

Conjecture: φ(k² + 1) = k·φ(k + 1) implies k + 1 is prime, except k = 8.

- scan.py: scanned to 10⁷. k = 8 is the only exception; k | φ(k² + 1) holds for about 4.6% of k.
- Reformulated as ψ(k² + 1) = k(ψ(k + 1) − 1) + 1 with ψ(x) = x − φ(x).
- Why dropped: a Lehmer/Carmichael-type totient coincidence with no structural handle.
