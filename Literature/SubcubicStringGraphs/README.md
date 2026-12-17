# Recognizing subcubic string graphs: partial, set aside

*Noah Puckett · 13 December 2026 · an open complexity question*

**In one sentence.** One special class, a cycle with long chords, is characterized; the general question is still open.

- **Open problem.** What is the complexity of recognizing string graphs of maximum degree 3?
  - Chudnovsky–Eppstein–Fischer, arXiv 2509.00278.
  - Mustață–Pergel, arXiv 2201.08498, Table 1.
  - Problem 6.1 (k = 2) of arXiv 2612.15782.
- **Proved.** [THEOREM_cycle_chords.md](THEOREM_cycle_chords.md): a cycle plus subdivided chords is a string graph iff a "non-adjacent crossing graph" H(G) is bipartite. That gives polynomial-time recognition for this class.
- **Partial.** [NOTES.md](NOTES.md) records a gadget/relation-menu study via contracted cubic kernels (kernel.py, deg2menu\*.py).
  - Every relation found up to h = 10 hyperedges is majority-closed. The h = 8 and h = 10 kernel lists were sampled under a time budget, so they are not exhaustive.
  - That suggests, without proving, that the gadget route cannot give NP-hardness ("Conjecture B").
  - Set aside before Conjecture B was proved.
