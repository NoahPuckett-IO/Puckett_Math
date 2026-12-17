# OEIS A053253: Bala's generating function for ω(q)

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** A telescoping argument turns Bala's series into Fine's series for ω(q).

**Status:** proved by hand, 14 December 2026. a053253.py is only a sanity check (to q^69).

## Statement

A053253 lists the coefficients of Ramanujan's third-order mock theta function

  ω(q) = Σ_{n≥0} q^{2n(n+1)} / (q; q²)²_{n+1},  where (q; q²)_m = (1−q)(1−q³)⋯(1−q^{2m−1}).

**Conjecture (P. Bala, Nov 18 2024).**

  ω(x) = (1/(1−x)) · ( 1 + Σ_{n≥0} x^{3n+1} / (x; x²)_{n+1} ).

## Known input

The entry also lists the g.f. (M. Somos, 2006)

  ω(x) = W(x) := Σ_{k≥0} x^k / (x; x²)_{k+1}.

This is Fine's classical identity for ω (N. J. Fine, *Basic Hypergeometric Series and Applications*, AMS 1988, §26). It is the only input we need.

## Proof

Write Q_m = (x; x²)_m. Since Q_{n+1} = Q_n·(1 − x^{2n+1}),

  1/Q_{n+1} − 1/Q_n = (1 − (1 − x^{2n+1}))/Q_{n+1} = x^{2n+1}/Q_{n+1}.

Multiply by xⁿ:

  x^{3n+1}/Q_{n+1} = xⁿ/Q_{n+1} − xⁿ/Q_n.

Sum over n ≥ 0. Every series involved converges x-adically, because xⁿ/Q_m = O(xⁿ). The first sum is W. For the second, the n = 0 term is 1/Q_0 = 1, and the terms n ≥ 1 are x·Σ_{m≥0} x^m/Q_{m+1} = x·W. Hence

  Σ_{n≥0} x^{3n+1}/Q_{n+1} = W − 1 − xW = (1−x)·W − 1.

Rearranging gives (1/(1−x))·(1 + Σ_{n≥0} x^{3n+1}/Q_{n+1}) = W = ω(x). ∎
