# Erdős #635 with t = 2 (OEIS A403639): lower bound and reductions proved

*Noah Puckett · 14 December 2026 · partial result; Claim A still open in general*

**In one sentence.** The conjectured value ⌈n/2⌉ + ⌈⌊log₂ n⌋/2⌉ is proved to be a lower bound, and the upper bound is reduced to one matching claim.

- **Problem.** A403639 (Manyama, 14 Dec 2026) conjectures that the largest S ⊆ [n] with no x < y in S, y − x ≥ 2, (y − x) | y has size ⌈n/2⌉ + ⌈⌊log₂ n⌋/2⌉. It is checked for n ≤ 10000. An exact answer is beyond the analytic methods (Tao, erdosproblems forum).
- **Proved.**
  - The lower bound: all odds, plus every other power of 2.
  - The reduction of the upper bound to **Claim A**: an independent set with no power of 2 has at most ⌈n/2⌉ elements.
  - Two equivalent forms of Claim A: a Hall form, and a sufficient private-neighbour form B′.
  - A sufficient clique-cover form, with the structure lemmas it needs: neighbourhoods, symmetric triangles, and scaling.
- **Evidence.**
  - α matches the formula for n ≤ 80.
  - B′ holds for n ≤ 500 (tested sizes).
  - A pair clique cover exists for every even n ≤ 160 and for n = 200, 300.
  - Fractional certificates exist up to n = 300.
- **Not done.** A hand proof of Claim A. Many natural rules fail, with explicit counterexamples.
- **Files.**
  - [NEXT_STEPS.md](NEXT_STEPS.md) is the self-contained hand-off: proofs, data, failed approaches, and suggested attacks.
  - scripts/ holds the CP-SAT and LP checks.
