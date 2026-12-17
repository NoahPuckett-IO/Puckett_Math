# OEIS A039825: Bala's q-series conjecture is true

*Noah Puckett · 14 December 2026 · a conjecture by Peter Bala (April 2025)*

**In one sentence.** The exponents of Bala's q-series are exactly ⌊(m²+m+8)/4⌋, with signs + − − + repeating.

- **Problem.** P. Bala (Apr 2025) conjectured that the exponents of Σ_{n≥1} q^{3n} Π_{k≥2n}(1 − qᵏ) = q³ − q⁵ − q⁷ + q⁹ + q¹² − … are the terms of A039825 from the second term on.
- **Result.** [THEOREM_A039825.md](THEOREM_A039825.md) proves the full identity Σ_{m≥2} ε_m q^{⌊(m²+m+8)/4⌋}, with signs + − − + of period 4.
  - Euler's sum Σ zᵐ(q^{m+1})_∞ = (q)_∞/(z)_∞ at z = q^{3/2}, keeping only the odd part.
  - Gauss's ψ(±p) with q = p².
- **Check.** bala.py verifies the identity coefficient by coefficient through q⁵⁰⁰.
