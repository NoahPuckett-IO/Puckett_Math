# OEIS A401496: labeled Riordan graphs whose complement is also Riordan

*Noah Puckett · 14 December 2026 · independent re-proof; first proved on 17 November 2026 elsewhere*

**In one sentence.** The complement of a binary Riordan matrix (g, f) is Riordan exactly when g·(f + t)² vanishes to the right order.

- **Problem.** A. Mesinga Mwafise (Oct 2026) conjectured five equivalent formulas for the number of labeled Riordan graphs whose complement, with the same labeling, is also Riordan. Among them are a(n) = 1 + Σ_{k<n} 2^{⌊3(k−1)/2⌋}, a(n) = 8a(n−2) − 4 and a rational g.f.
- **Result.** [THEOREM_A401496.md](THEOREM_A401496.md) gives an exact criterion: for g(0) = 0, the complement of the binary Riordan matrix (g, f) is Riordan iff g·(f + t)² ≡ 0 mod tᵐ.
  - Necessity comes from the identity K₁² + K₀K₂ = u·g·(f + t)² in characteristic 2.
  - Sufficiency comes from an explicit (h, φ).
  - The involution M ↦ L + M handles g(0) = 1 and doubles the count.
- **Check.** riordan.py enumerates all binary Riordan matrices for n ≤ 9. It reproduces the data and the criterion class by class.
- **Prior proof.** After this write-up was finished I found that all five formulas had already been proved, with a Lean formalization, in [the-omega-institute/trureturing PR #29031](https://github.com/the-omega-institute/trureturing/pull/29031), merged 17 Nov 2026. That proof was not recorded on the OEIS entry. The argument here is independent and short, but it is not a first proof.
