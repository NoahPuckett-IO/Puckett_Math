# Kotesovec's asymptotic for A403472 is true

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** The series has a logarithmic singularity at 16/729 with coefficient 3/(4π), and singularity analysis gives the asymptotic.

**Sequence.** A403472 (Seiichi Manyama, Dec 09 2026) is the expansion of
f(x)^{1/3}, where

  f(x) = Σ_{k≥0} C(3k,k)² x^k.

**Conjecture (Vaclav Kotesovec, Dec 13 2026).**

  a(n) ~ 3^{6n − 2/3} / ( π^{1/3} · n · 2^{4n + 2/3} · (log n)^{2/3} ).

**Theorem.** The conjecture is true.

More generally, write c = 3/(4π). For every real β ≠ 0,

  [x^n] f(x)^β ~ β · c^β · (729/16)^n · (log n)^{β−1} / n.

At β = 1/3, the constant is (1/3)·(3/(4π))^{1/3} = 3^{−2/3} 2^{−2/3} π^{−1/3}. Also (729/16)^n = 3^{6n}/2^{4n}. Together these give exactly Kotesovec's formula.

## 1. The singularity

Write c_k = C(3k,k)², set ρ = 16/729, and put w = x/ρ.

From C(3k,k) = (27/4)^k (1/3)_k (2/3)_k / ((1/2)_k k!) we get

  f = ₄F₃( 1/3, 2/3, 1/3, 2/3 ; 1/2, 1/2, 1 ; w ).

The parameter excess is s = (1/2 + 1/2 + 1) − (1/3 + 2/3 + 1/3 + 2/3) = 0. Three standard facts follow.

**(a) Analytic continuation.** f satisfies the hypergeometric differential equation in w. Its only singular points are w = 0, 1, ∞. So f continues analytically to the slit plane ℂ \ [1, ∞). In particular, f is Δ-analytic at w = 1 in the sense of Flajolet–Sedgewick (FS), Def. VI.1.

**(b) Local form at w = 1.** The point w = 1 is a regular singular point with local exponents 0, 1, 2 and s = 0. These are all integers. By Frobenius theory (equivalently Nørlund; Bühring, *Proc. AMS* 114 (1992)), near w = 1

  f(w) = Σ_{j=0}^{J} φ_j(w) · L^j,  where L = log(1/(1−w)),

with each φ_j analytic in a disc around 1 and J ≤ 3. No fractional powers of (1−w) occur.

**(c) Identifying the terms.** Stirling gives c_k ρ^k = (3/(4π k)) (1 + O(1/k)). Write φ_j = φ_j(1) + (φ_j − φ_j(1)).

- Each piece (φ_j − φ_j(1)) L^j is O(|1−w| |L|^j). It is Δ-analytic, so by O-transfer its coefficients are O((log k)^j / k²).
- By FS Thm VI.2, [w^k] L^j = (j (log k)^{j−1}/k)(1 + o(1)) for j ≥ 1. Distinct j give distinct powers of log k.
- So the asymptotics a_k = c/k + O(1/k²) force φ_j(1) = 0 for j ≥ 2, and φ_1(1) = 3/(4π) = c.

This value also matches the Gauss-type constant Γ(1/2)²Γ(1)/(Γ(1/3)Γ(2/3))² = π/(2π/√3)² = 3/(4π).

Hence, as w → 1 in a Δ-domain,

  f = c L + C₀ + O(|1−w| · |L|^J),  with C₀ = φ_0(1).  (1)

## 2. f does not vanish on a Δ-domain

Put a_k = c_k ρ^k. Then

  a_{k+1}/a_k = [ 2(3k+2)(3k+1) / (9(k+1)(2k+1)) ]².

Compare the numerator and denominator inside the bracket: 2(9k²+9k+2) = 18k²+18k+4 < 18k²+27k+9 = 9(2k²+3k+1). So the ratio is < 1, and (a_k) decreases strictly. It is positive and tends to 0, since a_k ~ c/k.

This gives an Eneström–Kakeya argument. For |w| < 1,

  (1 − w) f = a_0 − Σ_{k≥1} δ_k w^k,  where δ_k = a_{k−1} − a_k > 0 and Σ δ_k = a_0 = 1.

The right side is continuous on the closed disc. On the closed disc, |Σ δ_k w^k| ≤ Σ δ_k = 1, and equality needs |w| = 1 and all w^k to share one argument, which forces w = 1. So f ≠ 0 on {|w| ≤ 1} \ {1}.

By (1), |f| → ∞ as w → 1 in a Δ-domain. By compactness, f has no zeros on some Δ-domain Δ₀ at 1.

So on Δ₀ (which is simply connected) the branch f^β with f^β(0) = 1 is analytic. It is the power series whose coefficients we want.

## 3. Singular expansion of f^β

By (1), on Δ₀ near 1,

  f^β = (cL)^β (1 + C₀/(cL) + O(|1−w|))^β
      = c^β L^β + β c^{β−1} C₀ L^{β−1} + O(L^{β−2}) + O(|1−w| · |L|^{β+J}).

The O-term is uniform in Δ₀ near 1, since 1/L → 0 there.

## 4. Transfer

Use FS Thm VI.2 (the case α = 0, where 1/Γ(0) = 0 kills the leading term). It gives exactly

  [w^n] L^γ = (γ (log n)^{γ−1} / n) (1 + O(1/log n)).

Use FS Thm VI.3 (O-transfer) for the remainders:

- [w^n] O(L^{β−2}) = O((log n)^{β−2}/n).
- [w^n] O(|1−w| · |L|^{β+J}) = O((log n)^{β+J}/n²).

Hence

  [w^n] f^β = β c^β (log n)^{β−1}/n · (1 + O(1/log n)).

Finally, [x^n] = ρ^{−n} [w^n] and ρ^{−n} = (729/16)^n. □

## 5. Numerical sanity check

Computed with 40-digit arithmetic up to n = 3000. The ratio a(n)/(Kotesovec's formula) is

| n | ratio |
|---|---|
| 100 | 0.628 |
| 300 | 0.673 |
| 1000 | 0.711 |
| 3000 | 0.739 |

This is the expected 1 + O(1/log n) convergence. A quadratic Richardson extrapolation in 1/log n gives about 0.97 at n = ∞.

The O(1/log n) correction is real and large here. The next terms of the asymptotic series follow from the same expansion in §3 if wanted.

The script is ~/math/batch3/a403472.py. The first terms printed by that script match the OEIS data: 1, 3, 66, 1947, 65043, 2328150, ...
