# Partitions with parts separated by parity: open, in progress

*Noah Puckett · 7 December 2026 · on Conjecture 10.1 of arXiv:2611.38934*

**In one sentence.** The conjecture reduces to q(2N) ≤ p(N) for N ≥ 4, through a halving map whose injectivity is not yet proved.

Part of the 7 December session (../05-Cram-2026-12-07/STATUS.md, item 2). The problem was first looked at on
1 December.

- Conjecture: q^{eu}_{od}(n) > q^{ou}_{ed}(n) for even n > 6.
- gf.py computes q^{ou}_{ed}(n) from its generating function
  1/(q³;q²)_∞ + Σ_{j≥1} q^{2j}(−q²;q²)_{j−1}/(q^{2j+1};q²)_∞, along with p(n).
- Reduced to q^{ou}_{ed}(2N) ≤ p(N) for N ≥ 4. A halving map is designed, but its injectivity is not yet proved.
