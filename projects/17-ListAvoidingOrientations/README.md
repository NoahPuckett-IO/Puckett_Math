# List-avoiding orientations (Conjecture 2 of Akbari et al.; see [arXiv:2611.40501](https://arxiv.org/abs/2611.40501)) — **open, in progress (7 Dec 2026)**

Part of the 7 December session (`../05-Cram-2026-12-07/STATUS.md`, item 5).

- Gap: odd-degree vertices with |F(v)| = (d(v) − 1)/2.
- `check.py`: for small graphs, compute every achievable out-degree vector and ask CP-SAT whether an adversary can
  choose lists of size ⌊(d(v) − 1)/2⌋ that hit all of them. The conjecture holds on the 136 small graphs tested.
- Needs a new Alon–Tarsi-type idea.
