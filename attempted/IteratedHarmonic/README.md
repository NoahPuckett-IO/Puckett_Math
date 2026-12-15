# Iterated harmonic numbers ([arXiv:2303.02832](https://arxiv.org/abs/2303.02832)) — **dropped**

Question: are h_j(n) = Σ 1/(k·h₁(k)…h_{j−1}(k)) never integers for n ≥ 2?

- A first reading used the wrong definition (hyperharmonic binomial sums, which are known to take integer values).
- For h₂ the 2-adic argument fails, because h₂ is 2-integral. For h₃ the valuation drops through ties among
  pseudo-random 2-adic digits.
- `brute.py`: small-n check.
- Why dropped: the valuation argument breaks down, and no other tool reaches it.
