# OEIS A054925 (⌈n(n−1)/4⌉): **solved: Bala's q-series conjecture proved (14 Dec 2026)**

- **Problem.** P. Bala (Apr 2025) conjectured that the exponents of Σ_{n≥0} q^{3n} Π_{k≥2n+1}(1 − qᵏ) = 1 − q − q² + q³ + q⁵ − … are the terms of A054925. This is the companion of A039825 (project 29).
- **Result.** [`THEOREM_A054925.md`](THEOREM_A054925.md) proves S = Σ_k ε_k q^{⌈k(k+1)/4⌉}, with signs + − − + of period 4. The argument uses the even part of the q-binomial theorem at z = q^{3/2} and Gauss's ψ(±p) with q = p².
- **Check.** `checks4.py` verifies the identity through q⁴⁰⁰.
