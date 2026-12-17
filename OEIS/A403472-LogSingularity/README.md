# OEIS A403472: Kotesovec's asymptotic is true

*Noah Puckett · 14 December 2026 · a conjecture by V. Kotesovec*

**In one sentence.** A logarithmic singularity of the hypergeometric series gives Kotesovec's asymptotic, and the same for every real power.

- **Problem.** V. Kotesovec (Dec 13 2026) conjectured a(n) ~ 3^{6n−2/3} / (π^{1/3} n 2^{4n+2/3} (log n)^{2/3}).
- **Result.** [THEOREM_A403472.md](THEOREM_A403472.md) proves it, and more generally [xⁿ] f^β ~ β (3/(4π))^β (729/16)ⁿ (log n)^{β−1}/n for every real β ≠ 0.
  - **Singularity.** f is a ₄F₃ with parameter excess 0, so it has a logarithmic singularity at x = 16/729 with coefficient 3/(4π).
  - **No zeros.** The scaled coefficients decrease, so an Eneström–Kakeya argument shows f has no zeros on a Δ-domain.
  - **Transfer.** Flajolet–Sedgewick transfer for log-powers (α = 0) finishes the proof.
- **Check.** a403472.py computes a(n) to n = 3000. The ratio to the formula is 0.63, 0.67, 0.71, 0.74 at n = 100, 300, 1000, 3000, which is the expected 1 + O(1/log n) convergence.
