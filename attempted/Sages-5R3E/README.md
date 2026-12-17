# Sages and anonymous slips, Question 12: parked

*Noah Puckett · December 2026 · on Khovanova and Knop, arXiv:2610.33032*

**In one sentence.** A SAT model confirms the known cases, but the five-sage, three-symbol case was still undecided after two hours.

Source: T. Khovanova and A. Knop, "Sages and Their Anonymous Slips", [arXiv:2610.33032](https://arxiv.org/abs/2610.33032), Question 12.

- Model (paper §2): 5 named sages in a row; an end sage knows its end and sees one neighbour, an interior sage sees
  the ordered pair (L, R). A protocol is a deterministic symbol per local view; it succeeds if, for every local view,
  the 6 compatible seatings give pairwise distinct multisets. Known: 3 ≤ r_E(5) ≤ 4.
- sat5r.py: CP-SAT model (100 views × 3 symbols, 1,500 disequality pairs).
  - Validation: 5R2E is INFEASIBLE in 0.3 s (matches the paper); a 5R4E protocol is found in 68 s and passes an
    independent check (protocol_5R4E.json).
  - 5R3E: UNKNOWN after 2 h (6 workers).
- sat5r_v2.py (AllDifferent + precedence symmetry breaking): UNKNOWN after 4 h.
- Status: undecided; parked. Source: notes/problem-hunt-log.md.
