# OEIS A138265: Bala's generating function for primitive Fishburn matrices

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** Summation by parts turns Bala's series into the known one.

**Status:** proved by hand, 14 December 2026. a138265.py is only a sanity check (25 terms).

## Statement

A138265 counts upper triangular 0-1 matrices with n ones and no zero rows or columns. With y = 1/(1+x) and P_n = Π_{i=1}^{n} (1 − y^i), the entry's first g.f. is

  A(x) = Σ_{n≥0} P_n.

This is the established g.f. of the sequence: it is the primitive (x ↦ x/(1+x)) form of the Fishburn g.f. Σ Π (1 − (1−x)^i) of Zagier and of Bousquet-Mélou, Claesson, Dukes and Kitaev.

**Conjecture (P. Bala, Aug 21 2023).**

  A(x) = 1 + Σ_{n≥0} n · y^{n+1} · P_n.

## Proof

Each factor 1 − y^i = 1 − (1+x)^{−i} = i·x + O(x²) is divisible by x, so P_n = O(xⁿ). Every sum below therefore converges x-adically.

Since P_{n+1} = P_n·(1 − y^{n+1}), we have P_n − P_{n+1} = y^{n+1}·P_n. Summation by parts gives, for every M,

  Σ_{n=0}^{M} n·y^{n+1}·P_n = Σ_{n=0}^{M} n·(P_n − P_{n+1}) = Σ_{n=1}^{M} P_n − M·P_{M+1}.

The term M·P_{M+1} = O(x^{M+1}) tends to 0. Letting M → ∞ gives

  Σ_{n≥0} n·y^{n+1}·P_n = Σ_{n≥1} P_n = A(x) − 1. ∎

## Remark

The same summation by parts turns Σ c_n·(P_n − P_{n+1}) into Σ (c_n − c_{n−1})·P_n for any weights c_n. So Bala's weight n is exactly the one that recovers A(x) with unit weights.
