# OEIS A357520: Gessel's conjecture is true

*Noah Puckett · 14 December 2026 · a conjecture by Ira Gessel*

**In one sentence.** Without the factor for L₀ = 2, the Lucas product has every coefficient in {−1, 0, 1}, so the full product stays within {−2, …, 2}.

- **Problem.** I. M. Gessel (Mar 2026) conjectured that every coefficient of Π_{k≥0}(1 − x^{L_k}) lies in {−2, …, 2}.
- **Result.** [THEOREM_A357520.md](THEOREM_A357520.md) proves the stronger statement that Π_{k≥1}(1 − x^{L_k}) has every coefficient in {−1, 0, 1}. This is a Lucas analogue of Robbins' Fibonacci theorem. Gessel's bound follows after multiplying by (1 − x²), and ±2 does occur.
  - **Reflection identity.** b(L_n + j) = (−1)^{n−1} b(L_{n−1} − 3 − j) − b(j), which comes from the anti-palindromic finite products.
  - **Sign rule.** b(j) and b(L_n − 3 − j) are equal up to the sign (−1)ⁿ whenever both are nonzero. This is proved by a two-step induction, so the two terms in the identity cancel whenever both are nonzero.
- **Check.** lucas.py checks the coefficient bound up to L₂₆ and that the finite products stay in {−1,0,1} for n ≤ 25. lucas2.py checks the sign rule for n ≤ 24.
