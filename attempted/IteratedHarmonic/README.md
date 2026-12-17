# Iterated harmonic numbers: dropped

*Noah Puckett · December 2026 · on arXiv:2303.02832*

**In one sentence.** The 2-adic argument for non-integrality breaks down for h₂ and h₃.

Question: are h_j(n) = Σ 1/(k·h₁(k)…h_{j−1}(k)) never integers for n ≥ 2?

- A first reading used the wrong definition (hyperharmonic binomial sums, which are known to take integer values).
- For h₂ the 2-adic argument fails, because h₂ is 2-integral. For h₃ the valuation drops through ties among
  pseudo-random 2-adic digits.
- brute.py: small-n check.
- Why dropped: the valuation argument breaks down, and no other tool reaches it.
