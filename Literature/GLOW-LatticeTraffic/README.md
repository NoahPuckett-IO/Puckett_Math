# Maximal traffic on a grid with an obstruction: solved for n ≥ 496

*Noah Puckett · December 2026 · Conjecture 7.4 of arXiv:2609.01562*

**In one sentence.** For every n ≥ 496 the maximal traffic is attained at (1,1) and (n−1,n−1).

**Problem.** Gil, Liang, Odetola and Weiner, Conjecture 7.4 of [arXiv:2609.01562](https://arxiv.org/abs/2609.01562).

**Result.** For every n ≥ 496 the maximal traffic is attained at (1,1) and (n−1,n−1), i.e. ρ(n) < 1.

**Proof.** [PROOF.md](PROOF.md) and the paper [papers/lattice-traffic](../../papers/lattice-traffic). Wallis-type bounds settle n ≥ 1937, and exact integer arithmetic (exact.py) covers 496 ≤ n ≤ 1936. The same code reproduces the paper's 38 exceptions in 376 ≤ n ≤ 495.
