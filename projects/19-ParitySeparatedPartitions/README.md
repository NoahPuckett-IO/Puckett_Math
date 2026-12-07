# Partitions with parts separated by parity ([arXiv:2611.38934](https://arxiv.org/abs/2611.38934), Conjecture 10.1) — **open, in progress (7 Dec 2026)**

Part of the 7 December session (`../05-Cram-2026-12-07/STATUS.md`, item 2). The problem was first looked at on
1 December.

- Conjecture: q^{eu}_{od}(n) > q^{ou}_{ed}(n) for even n > 6.
- `gf.py` computes q^{ou}_{ed}(n) from its generating function
  1/(q³;q²)_∞ + Σ_{j≥1} q^{2j}(−q²;q²)_{j−1}/(q^{2j+1};q²)_∞, along with p(n).
- Reduced to q^{ou}_{ed}(2N) ≤ p(N) for N ≥ 4. A halving map is designed, but its injectivity is not yet proved.
