# OEIS A143062: Bala's two generating functions for the pentagonal false theta series

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** Fine's refinement of Euler's theorem gives the first formula, and telescoping gives the second.

**Status:** proved by hand, 14 December 2026. checks5.py is only a sanity check (to x^69).

## Statement

Let F(x) = Σ_{m≥0} a(m) x^m = Σ_{k≥0} x^{k(3k+1)/2}(1 − x^{2k+1}). Then a(m) = +1 if m = k(3k+1)/2, −1 if m = k(3k−1)/2 (k ≥ 1), and 0 otherwise.

**Conjecture 1 (P. Bala, Feb 4 2021).**

  F(x) = 1 + Σ_{n≥1} (−1)ⁿ x^{2n−1} / Π_{k=1}^{n} (1 + x^{2k−1}).

As printed, the sum starts at n = 0. That n = 0 term is the stray monomial x^{−1}, so we prove the statement with the sum over n ≥ 1, which is the version that matches the data.

**Conjecture 2 (P. Bala, Jan 19 2025).**

  F(x) = (1/(1+x)) · ( 2 − Σ_{n≥0} (−1)ⁿ x^{3n} / Π_{k=1}^{n} (1 + x^{2k}) ).

## Known inputs (both already recorded in the entry)

- **(F1) Fine's theorem.** a(m) = D_e(m) − D_o(m), where D_e(m) and D_o(m) count partitions of m into distinct parts with even and odd largest part respectively. The empty partition has largest part 0, which is even.
- **(F2) Fine's false theta g.f.** F(x) = T(x) := Σ_{n≥0} (−x)ⁿ / Π_{k=1}^{n} (1 + x^{2k}). The entry lists it as 1 − x/(1+x²) + x²/((1+x²)(1+x⁴)) − ….
- **(F3) Fine's refinement of Euler's theorem.** Fix m and k. The number of partitions of m into distinct parts with largest part k equals the number of partitions of m into odd parts λ with L(λ) + 2ℓ(λ) = 2k + 1. Here L is the largest part and ℓ is the number of parts. See N. J. Fine, *Basic Hypergeometric Series and Applications* (AMS 1988), and I. Pak, "Partition bijections, a survey", Ramanujan J. 12 (2006). checks5.py re-verifies this for m ≤ 25.

## Proof of Conjecture 1

Expand 1/(1 + x^{2k−1}) = Σ_{j≥0} (−1)^j x^{j(2k−1)}. Then x^{2n−1}/Π_{k≤n}(1 + x^{2k−1}) is the signed generating function of partitions λ into odd parts whose largest part is exactly 2n−1. The extra factor x^{2n−1} supplies one copy of that part. Each partition gets the sign (−1)^{ℓ(λ)−1}. Hence

  Σ_{n≥1} (−1)ⁿ x^{2n−1}/Π_{k≤n}(1 + x^{2k−1}) = Σ_{λ odd parts, λ ≠ ∅} (−1)^{(L(λ)+1)/2 + ℓ(λ) − 1} x^{|λ|}.

By (F3), the odd partitions of m with (L+1)/2 + ℓ − 1 = k are equinumerous with the distinct partitions of m with largest part k. So the coefficient of x^m (m ≥ 1) on the right is

  Σ_{μ distinct, |μ| = m} (−1)^{max μ} = D_e(m) − D_o(m) = a(m),

by (F1). Adding the constant term 1 = a(0) proves Conjecture 1. ∎

## Proof of Conjecture 2

Let E_n = 1/Π_{k=1}^{n}(1 + x^{2k}). Since E_{n−1} − E_n = x^{2n}·E_n,

  (−1)ⁿ x^{3n} E_n = (−x)ⁿ·(E_{n−1} − E_n)  for n ≥ 1.

Sum over n ≥ 1. Both pieces converge separately, because (−x)ⁿ → 0:

  Σ_{n≥1} (−x)ⁿ E_{n−1} − Σ_{n≥1} (−x)ⁿ E_n = −x·T − (T − 1).

Adding the n = 0 term 1 gives Σ_{n≥0} (−1)ⁿ x^{3n} E_n = 2 − (1+x)·T. Therefore

  (1/(1+x)) · (2 − Σ_{n≥0} (−1)ⁿ x^{3n} E_n) = T = F,

by (F2). ∎

## Bonus: A113411, Bala's three Lambert-series g.f.s (Jan 7 2021)

A113411(m) is the excess of divisors of 2m+1 that are ≡ 1, 3 (mod 8) over those that are ≡ 5, 7 (mod 8). That is, A113411(m) = Σ_{d | 2m+1} χ(d), with χ(d) = +1, +1, −1, −1 for d ≡ 1, 3, 5, 7 (mod 8). Bala conjectured three g.f.s for it. Each is a direct Lambert-series computation.

1. **Σ_{n≥0} (−1)^{n(n−1)/2} xⁿ/(1 − x^{2n+1}).** The monomial x^{n+j(2n+1)} has 2(n + j(2n+1)) + 1 = (2n+1)(2j+1). So the coefficient of x^m is Σ_{d=2n+1 | 2m+1} (−1)^{n(n−1)/2}, and (−1)^{n(n−1)/2} = χ(2n+1).
2. **Σ_{n∈ℤ} (−1)ⁿ x^{2n}/(1 − x^{4n+1}).**
   - For n ≥ 0 the exponents are 2N+1 = (4n+1)(2j+1), with sign (−1)ⁿ = χ(4n+1).
   - For n = −m ≤ −1, rewrite the term as −(−1)^m x^{2m−1}/(1 − x^{4m−1}). Its exponents are 2N+1 = (4m−1)(2j+1), with sign (−1)^{m+1} = χ(4m−1).
3. **Σ_{n∈ℤ} (−1)ⁿ x^{2n+1}/(1 − x^{4n+3}).**
   - For n ≥ 0 the divisors are d = 4n+3, with sign (−1)ⁿ = χ(d).
   - For n = −m ≤ −1, rewrite the term as (−1)^{m+1} x^{2m−2}/(1 − x^{4m−3}). The divisors are d = 4m−3, with sign (−1)^{m+1} = χ(d).

In each case every divisor d of 2N+1 occurs exactly once with sign χ(d). ∎
