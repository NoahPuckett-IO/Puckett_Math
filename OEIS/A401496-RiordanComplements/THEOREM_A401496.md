# OEIS A401496: labeled Riordan graphs whose complement is also Riordan

*Noah Puckett · 14 December 2026 · not a first proof*

**In one sentence.** A characteristic-2 identity gives an exact criterion, and all five conjectured formulas follow.

**Status:** all five conjectures in the entry are proved by hand, 14 December 2026. **Not a first proof:** they were already proved, with a Lean formalization, in the-omega-institute/trureturing PR #29031 (merged 17 Nov 2026), which I found afterwards. Brute force for n ≤ 9 is only a sanity check (riordan.py).

## Setup

**Riordan graph.** A labeled Riordan graph of order n has adjacency matrix A with

  A(i, j) = [t^(i−2)] g(t)·f(t)^(j−1)  (mod 2) for i > j,

where g and f are power series over GF(2) with f(0) = 0.

**Index shift.** Put m = n − 1, r = i − 2 and c = j − 1. Then the strictly lower triangle of A is the m × m lower-triangular matrix

  M(r, c) = [t^r] g·f^c,  0 ≤ c ≤ r < m.

This is the binary Riordan matrix (g, f) truncated to order m. Its column c is g·f^c mod t^m, read from row c down.

**Complement.** The graph complement flips every lower entry: M ↦ L + M (mod 2), where L is the all-ones lower-triangular matrix. Note that L = (u, t) with u = 1/(1−t), because [t^r] t^c/(1−t) = 1 for r ≥ c.

## Statement

**Theorem.** For n ≥ 2, with m = n − 1:

  a(n) = 2 + Σ_{j=1}^{m−1} 2^(⌊3j/2⌋) = 1 + Σ_{k=1}^{n−1} 2^(⌊3(k−1)/2⌋).

Also a(1) = 1.

All five conjectures of the entry follow:

- a(n+1) − a(n) = 2^⌊3(n−1)/2⌋.
- a(n) = A113836(n−1) + 1. Here A113836(n) = Σ_{i≤n} 2^(A001651(i)−1), and A001651(i) − 1 = ⌊3(i−1)/2⌋.
- a(n) = 8a(n−2) − 4. The increments d_k = 2^⌊3(k−1)/2⌋ satisfy d_{k+2} = 8d_k. Since 1 + d_1 + d_2 = 4, we get a(n) − 8a(n−2) = 4 − 8 = −4.
- a(2k) = (10·8^(k−1) + 4)/7 and a(2k+1) = (3·8^k + 4)/7. These come from the recurrence and a(2) = 2, a(3) = 4. The entry prints them as "108^(k−1)" and "38^k", which look like a lost multiplication sign.
- G.f. x(1−2x)(1+3x)/((1−x)(1−8x²)). This follows from the same recurrence.

## Lemma 1: which matrices are distinct

Let v(g) = a be the t-adic valuation of g.

If g ≢ 0 mod t^m, the matrix (g, f) of order m is determined by g mod t^m and f mod t^(m−a), and it determines them back.

*Proof.* Column 0 is g mod t^m. Column 1 is g·f mod t^m, and g·f ≡ g·f′ (mod t^m) iff f ≡ f′ (mod t^(m−a)). If f ≡ f′ (mod t^(m−a)), then g·f^c − g·f′^c = g·(f − f′)·(…) ≡ 0 (mod t^m) for every c. ∎

Counting with Lemma 1 recovers the known total (4^m + 2)/3: there is 1 zero matrix, plus Σ_{j=1}^m 4^(j−1) others.

## Lemma 2: a necessary condition

If L + M is Riordan, then g·(f + t)² ≡ 0 (mod t^m).

*Proof.* Let L + M = (h, φ), and write K_c = g·f^c + t^c·u for its columns. Then K_c ≡ h·φ^c (mod t^m).

From (hφ)² = h·(hφ²) we get K_1² ≡ K_0·K_2 (mod t^m). In characteristic 2:

  K_1² + K_0·K_2 = (gf + tu)² + (g + u)(gf² + t²u) = u·g·(f² + t²) = u·g·(f + t)².

Since u is a unit, the claim follows. ∎

## Lemma 3: sufficiency when g(0) = 0

If g(0) = 0 and g·(f + t)² ≡ 0 (mod t^m), then L + M is Riordan.

*Proof.* Put h = g + u. It is a unit, since h(0) = 1.

Write f = t + F and w = g·F/h, and set φ = t + w. Then φ(0) = 0, and w² = (g·F²)·g/h² ≡ 0 (mod t^m). So

  h·φ^c ≡ h·(t^c + c·t^(c−1)·w) = (g + u)·t^c + c·t^(c−1)·g·F.

On the other side,

  g·f^c + t^c·u = g·(t + F)^c + t^c·u ≡ g·t^c + c·t^(c−1)·g·F + t^c·u,

because every term g·F^i with i ≥ 2 is a multiple of g·F² ≡ 0. The two sides agree. ∎

## Proof of the theorem

**Case g(0) = 0.** This includes the zero matrix, whose complement L is Riordan.

By Lemmas 2 and 3, for 1 ≤ a = v(g) ≤ m − 1 the complement is Riordan iff a + 2b ≥ m, where b = v(f + t) is read mod t^(m−a). If v(f + t) ≥ m − a, the condition holds automatically.

By Lemma 1, put j = m − a ∈ [1, m−1]. Then:

- g mod t^m has 2^(j−1) choices.
- f mod t^j has f(0) = 0 and f + t ≡ 0 (mod t^⌈j/2⌉). That leaves exactly ⌊j/2⌋ free coefficients.

So this class has

  N₀ = 1 + Σ_{j=1}^{m−1} 2^(j−1+⌊j/2⌋)

matrices.

**Case g(0) = 1.** The map M ↦ L + M is an involution on matrices, and it preserves the property "both M and L + M are Riordan". It flips the (0,0) entry. So it is a bijection between this class and the class g(0) = 0, and this class also has N₀ matrices.

**Total.** a(n) = 2N₀ = 2 + Σ_{j=1}^{m−1} 2^⌊3j/2⌋. Reindexing with k = j + 1 gives the second form. ∎

Sanity check: riordan.py reproduces 2, 4, 12, 28, 92, 220, 732, 1756 for n = 2..9. It also confirms the valuation criterion a + 2b ≥ m class by class.
