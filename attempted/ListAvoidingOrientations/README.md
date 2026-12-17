# List-avoiding orientations: open, in progress

*Noah Puckett · 7 December 2026 · on Conjecture 2 of Akbari et al. (arXiv:2611.40501)*

**In one sentence.** The remaining gap is odd-degree vertices with |F(v)| = (d(v) − 1)/2.

Part of the 7 December session (../05-Cram-2026-12-07/STATUS.md, item 5).

- Gap: odd-degree vertices with |F(v)| = (d(v) − 1)/2.
- check.py: for small graphs, compute every achievable out-degree vector and ask CP-SAT whether an adversary can
  choose lists of size ⌊(d(v) − 1)/2⌋ that hit all of them. The conjecture holds on the 136 small graphs tested.
- Needs a new Alon–Tarsi-type idea.
