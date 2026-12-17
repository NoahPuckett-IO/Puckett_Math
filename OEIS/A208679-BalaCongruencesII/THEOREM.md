# Bala's totient-period conjectures, part II: Kashaev invariants, A179929, A000657, A012780, A276371

*Noah Puckett · December 2026 · continues the proofs in A000182-BalaTrigCongruences*

**In one sentence.** The same Hurwitz-series method proves Bala's conjectures for Kashaev invariants, A179929, A000657 and A012780, and A276371 fails at k = 4.

This continues [../A000182-BalaTrigCongruences/THEOREM.md](../A000182-BalaTrigCongruences/THEOREM.md). Notation and Lemmas 1–5 come from there:
- **H_R:** the Hurwitz series ring.
- **Lemma 1:** divided powers, h^k ∈ k!·H_R.
- **Lemma 3:** C(N + u·2^s, j) ≡ C(N, j) (mod 2^t) when s ≥ t + ⌊log₂ j⌋.
- **Lemma 4:** v₂T(l) = 2l − 2 − v₂(l) for the tangent numbers T = A000182.
- **Lemma 5:** CRT.
- **Proposition R / Corollary R:** at an odd prime power q, a truncated series gives c(N) ≡ Σ_s w_s s^N (mod q) for all N.

| Entry | e.g.f. | Result |
|---|---|---|
| [A208679](https://oeis.org/A208679), [A208680](https://oeis.org/A208680), [A208681](https://oeis.org/A208681): Kashaev invariants of the (2m+1, 2) torus knots | sin 2x / (2 cos((2m+1)x)) | Bala's 1) (eventual period dividing φ(k)) and 2) (Gauss congruences for every shift) hold for **every** m ≥ 1 |
| [A179929](https://oeis.org/A179929) = 2ⁿ A(n, −1/2) | 3/(1 + 2e^{−3x}) | eventual period dividing φ(k): proved |
| [A000657](https://oeis.org/A000657) median Euler numbers | — | eventual period dividing φ(k): proved |
| [A012780](https://oeis.org/A012780) | arcsin(tan x) | eventual period dividing φ(k): proved |
| [A276371](https://oeis.org/A276371) | e^{x/2}(2 − e^{2x})^{−1/4} | **false for k = 4**: a(n) ≡ (−1)^⌊n/2⌋ (mod 4) has exact period 4 ∤ φ(4) = 2. True for every odd k |

## 1. Kashaev invariants of (2m+1, 2) torus knots

Let c = 2m+1 ≥ 3 and Σ_{n≥0} a(n) x^{2n+1}/(2n+1)! = sin 2x / (2 cos cx). The case m = 1 is A002439, already done.

**Theorem 1.** For every m ≥ 1:
(i) a(n) mod k is eventually periodic with period dividing φ(k). For odd q it is periodic for n ≥ ⌈(e−1)/2⌉. For q = 2^e, and for q = p^e with p | c, it is purely periodic from n = 0.
(ii) For every i ≥ 0, every prime p and all n, r ≥ 1: a(np^r + i) ≡ a(np^{r−1} + i) (mod p^r). So each exp(Σ a(n+i)xⁿ/n) has integer coefficients.

*Proof.* With x → ix, (−1)ⁿ a(n) = N![x^N] G with N = 2n+1 and
G = sinh 2x / (2 cosh cx) = (e^{(c+2)x} − e^{(c−2)x}) / (2(e^{2cx} + 1)).

*Odd p.* Put y = e^{2cx} − 1. Then 1/(2(e^{2cx}+1)) = Σ_k (−1)^k 2^{−k−2} y^k, and Proposition R gives (★). The exponents are s = c ± 2 + 2cj. If p | c, then s ≡ ±2 (mod p), so no s is divisible by p and periodicity starts at n = 0. Corollary R gives (i) at q and (ii) at p.

*p = 2.* 2/(e^{2cx}+1) = 1 − tanh cx, so G = h·(1 − tanh cx) with h = (e^{(c+2)x} − e^{(c−2)x})/4. Here h ∈ H_ℤ, because c+2 ≡ c−2 (mod 4) gives (c+2)^M ≡ (c−2)^M (mod 4). So
c(N) = h_N − Σ_{l≥1} (−1)^{l−1} c^{2l−1} T(l) C(N, 2l−1) h_{N−2l+1}.

Fix e. Only finitely many l have v₂T(l) < e (Lemma 4). For each such l, the following hold.
- C(N, 2l−1) mod 2^{e − v₂T(l)} has period dividing 2^e in N (Lemma 3), because ⌊log₂(2l−1)⌋ ≤ 2l − 2 − v₂(l).
- h_M mod 2^e has period dividing 2^e in M, for all M ∈ ℤ. This holds because u^M mod 2^{e+2} has period dividing 2^e for odd u, and (c±2) are 2-adic units.

So c(2n+1) mod 2^e is purely periodic with period dividing 2^{e−1}. The sign (−1)ⁿ has period 2, which divides 2^{e−1} for e ≥ 2. For e = 1: modulo 2 only l = 1 survives, and h_M = ((c−2+4)^M − (c−2)^M)/4 ≡ M(c−2)^{M−1} ≡ M (mod 2). So c(N) ≡ N − N(N−1) ≡ N ≡ 1 (mod 2) for odd N. Every a(n) is odd, and the period is 1.

The Gauss congruences at 2 follow from the same three periodicities applied to N = 2(2^r n + i) + 1 versus N' = 2(2^{r−1}n + i) + 1, which differ by 2^r n. Every surviving l has 2l − 1 ≤ N', and the signs agree for r ≥ 2 (r = 1 is parity). ∎

*Remark.* The odd-p part is the Kummer-type congruence for the character mod 4c in Bala's L-series formula. The p = 2 part, the case p | c, and the shifted Gauss congruences are the new content.

## 2. A179929: a(n) = 2ⁿ A(n, −1/2), with e.g.f. 3/(1 + 2e^{−3x})

**Theorem 2.** For every k, a(n) mod k is eventually periodic with period dividing φ(k). Modulo 3^e, a(n) ≡ 0 for all large n.

*Proof.* 3/(1 + 2e^{−3x}) = 3e^{3x}/(e^{3x} + 2) = e^{3x}/(1 + y/3) with y = e^{3x} − 1, so it equals Σ_k (−1)^k 3^{−k} e^{3x} y^k.

*p ≠ 3.* Here 3^{−k} ∈ ℤ_(p), and y^k ∈ k!H_ℤ by Lemma 1. Lemma 1 truncates the sum at k < K, which gives (★) with exponents s = 3(j+1), 0 ≤ j < K. If p ∤ s the term is purely periodic with period dividing φ(p^e). If p | s it vanishes for n ≥ e. So a(n) mod p^e is periodic with period dividing φ(p^e) for n ≥ e. This includes p = 2.

*p = 3.* Write u = 3x. Then n![x^n] e^{3x} y^k = 3ⁿ·n![uⁿ] e^u(e^u − 1)^k ∈ 3ⁿ k!·ℤ. The k-th term vanishes for k > n, and for k ≤ n it has
v₃ ≥ n − k + v₃(k!) = n − (k + s₃(k))/2 ≥ n/2 − log₃(n+1) − 1,
where s₃ is the base-3 digit sum. This tends to ∞, so a(n) ≡ 0 (mod 3^e) for large n. Lemma 5 finishes. ∎

## 3. A000657, the median Euler numbers

We use the formula a(n) = (−1)ⁿ Σ_{k=0}^{n} C(n,k) E_{n+k}, recorded in the entry (Kruchinin 2015). Here E_m = m![x^m] sech x are the signed Euler numbers. I checked this formula against all listed terms.

**Theorem 3.** a(n) mod k is eventually periodic with period dividing φ(k), and a(n) ≡ 0 (mod 2^e) for large n.

*Proof.* Let D = d/dx. For any Hurwitz series f, Σ_k C(n,k) f_{n+k} = [Dⁿ(1+D)ⁿ f]₀.

Write sech x = e^{−x} S with S = Σ_{k≥0} (−1)^k (z/2)^k and z = e^{−2x} − 1. Since D(1+D)(e^{−x}F) = e^{−x}(D−1)D F, we get
a(n) = (−1)ⁿ [(D(D−1))ⁿ S]₀ = Σ_{i=0}^{n} (−1)^i C(n,i) σ_{n+i}, where S = Σ σ_N x^N/N!.

*p = 2.* z/2 = Σ_{m≥1} (−1)^m 2^{m−1} x^m/m! is Hurwitz, and each block of size m carries 2^{m−1}. So the N-th coefficient of (z/2)^k is k!·2^{N−k}·(integer), with v₂ ≥ N − s₂(k) ≥ N − ⌊log₂ N⌋ − 1. Hence v₂σ_N ≥ N − ⌊log₂ N⌋ − 1 for N ≥ 1, and v₂ a(n) ≥ n − ⌊log₂ 2n⌋ − 1 → ∞.

*Odd p.* (z/2)^k ∈ k!·H_ℤ, so truncation gives σ_N ≡ Σ_s w_s s^N (mod p^e) for all N, with s ∈ −2ℕ. Then
a(n) ≡ Σ_s w_s (s(1 − s))ⁿ (mod p^e),
which is periodic for n ≥ e with period dividing φ(p^e). Lemma 5 finishes. ∎

## 4. A012780, arcsin(tan x)

**Theorem 4.** a(n) mod k is eventually periodic with period dividing φ(k). Modulo 2^e the period divides 2^{e−1}.

*Proof.* With x → ix, arcsin(tan ix) = i·arcsinh(tanh x). So (−1)ⁿ a(n) = (2n)![x^{2n}] g, where
g = (arcsinh tanh x)′ = 1/(cosh x·√(cosh 2x)) = e^{2x}·(1 − tanh x)·V, with V = (1 + y/2)^{−1/2} and y = e^{4x} − 1.

The factorization uses 1/cosh x = e^{x}(1 − tanh x) and 1/√(cosh 2x) = e^{x}(1 + y/2)^{−1/2}.

*Odd p.* Both (1 − tanh x) = Σ_k (−1)^k ((e^{2x}−1)/2)^k and V = Σ_k C(−1/2, k)(y/2)^k have coefficients in ℤ[1/2] times k!-divisible Hurwitz powers. Truncation gives g ≡ Σ w_s e^{sx} (mod p^e), and then a(n) ≡ (−1)ⁿ Σ w_s s^{2n}.

*p = 2.* We have y/2 = Σ 2^{2m−1} x^m/m!. So the N-th coefficient of (y/2)^k is k!·2^{2N−k} S(N,k), and with C(−1/2,k)·k! = (−1)^k (2k)!/(4^k k!) = (−1)^k (2k−1)!!/2^k,
V_N = Σ_{k≤N} (−1)^k 4^{N−k} (2k−1)!! S(N,k).
Modulo 2^e only t = N − k < e/2 survives. Each surviving term is (−1)^{N−t} 4^t (2N−2t−1)!! S(N, N−t). As N varies, it is periodic modulo 2^e with period dividing 2^e, for N ≥ t:
- The odd numbers in any block of 2^{e'} consecutive integers multiply to ±1 mod 2^{e'}, and to +1 for e' ≥ 3. So (2K−1)!! mod 2^{e'} has period dividing 2^{e'}.
- S(N, N−t) = Σ_j ⟨⟨t, j⟩⟩ C(N + t − 1 − j, 2t) (Gessel–Stanley). Each binomial has period dividing 2^{e−2t+⌊log₂ 2t⌋}, which is at most 2^e, modulo 2^{e−2t} (Lemma 3).

Now expand g_N = Σ_{i,j} C(N, i+j) C(i+j, i) 2^i τ_j V_{N−i−j}, where (1 − tanh x) = Σ τ_j x^j/j!. Here τ_0 = 1, τ_j = 0 for even j ≥ 2, and v₂τ_{2l−1} = v₂T(l). Only finitely many (i, j) survive mod 2^e. For each one, C(N, i+j)·2^i τ_j mod 2^e has period dividing 2^e in N, because i + v₂τ_j ≥ ⌊log₂(i+j)⌋ (Lemma 3 with Lemma 4). Hence g_N mod 2^e is eventually periodic in N with period dividing 2^e, so a(n) = ±g_{2n} has period dividing 2^{e−1} in n. ∎

## 5. A276371: the conjecture fails at k = 4

**Theorem 5.**
(a) a(n) ≡ (−1)^⌊n/2⌋ (mod 4) for all n ≥ 0. So modulo 4 the sequence is 1, 1, 3, 3, 1, 1, 3, 3, … with exact period 4, which does not divide φ(4) = 2. Bala's conjecture is false for k = 4.
(b) For every odd k, a(n) mod k is eventually periodic with period dividing φ(k).

*Proof of (a).* The e.g.f. A(x) = e^{x/2}(2 − e^{2x})^{−1/4} satisfies 2A′ = A + A⁵ with A(0) = 1. Let C = cos x + sin x, so C_n = (−1)^⌊n/2⌋. We show a(n) ≡ C_n (mod 4) by induction on n. The case n = 0 holds.

Suppose a(j) = C_j + 4r_j with r_j ∈ ℤ for every j ≤ n, and let R = Σ r_j x^j/j!. Coefficients up to n only involve indices up to n, and Hurwitz products of integer series are integral. So
[A⁵]_n ≡ [C⁵]_n + 20[C⁴R]_n (mod 16),
and comparing the n-th coefficients of 2A′ = A + A⁵ gives
2a(n+1) ≡ [C + C⁵]_n + 4[R(1 + 5C⁴)]_n (mod 16).

Since C² = 1 + sin 2x, we have C⁴ = 1 + 2 sin 2x + sin² 2x ≡ 1 (mod 2). Here sin² 2x = (1 − cos 4x)/2 has even integer Hurwitz coefficients. So 1 + 5C⁴ ≡ 0 (mod 2), and 2a(n+1) ≡ [C + C⁵]_n (mod 8).

Finally, [C + C⁵ − 2C′]_n ≡ 0 (mod 8) for all n. Write C = √2 sin θ with θ = x + π/4, and use sin⁵θ = (10 sin θ − 5 sin 3θ + sin 5θ)/16. This gives
4[C + C⁵ − 2C′]_n = σ₁(n)(14 − 5ⁿ) − σ₃(n)(5·3ⁿ + 8),
where σ₁(n) = (−1)^⌊n/2⌋ and σ₃(n) = σ₁(n+1). The right side depends on n mod 8 modulo 32, since 3ⁿ and 5ⁿ have period 8 mod 32, and it is 0 mod 32 for each of the 8 residues (check7b.py). Hence 2a(n+1) ≡ 2C_{n+1} (mod 8), that is, a(n+1) ≡ C_{n+1} (mod 4). ∎

*Proof of (b).* With y = e^{2x} − 1, (1 − y)^{−1/4} = Σ_k γ_k y^k, where γ_k k! = Π_{i=1}^{k} (4i−3)/4^k. For odd p, v_p(Π_{i≤k}(4i−3)) ≥ ⌊k/p⌋ → ∞, because 4i ≡ 3 (mod p) once in every p consecutive i. So truncation applies with e^{x/2} ∈ H_{ℤ_(p)}, and a(n) ≡ Σ_s w_s (s/2)ⁿ (mod p^e) with s ≡ 1 (mod 4). ∎

*Numerics (check7c.py, n ≤ 400).* Modulo 2^e for e = 3,…,8 the period is 4, 4, 8, 16, 32, 64, which divides φ(2^e). Moduli 12, 20 and 24 also behave. So k = 4 appears to be the only exception, but only k = 4 and the odd moduli are proved here.

## Prior work and what is not new

- **Covered by known results.** These are instances of e.g.f.s G(e^{±x} − 1) with G ∈ ℤ[[y]], so Kallat's theorem (arXiv:2609.07238) and trureturing PR #6811 already settle their period and Gauss conjectures:
  - A079144 (interval orders): F(q) = Σ q^{n+1}Π(1 − q^i)² at q = eᵗ.
  - A002050: (e^{2x} − e^x)/(2 − e^x).
  - A080253: e^x/(2 − e^{2x}).
  - A006531, A052895, A354242, A354253, A320352.

  They are listed in attempted/ and not counted here.
- **This batch.** None of the e.g.f.s above is of that form. No proof of any of these conjectures was found in the OEIS, on arXiv, or in trureturing (searched 14 Dec 2026). The odd-prime parts of §1 are close to classical Kummer congruences for Dirichlet L-values. A126156 (a related Bala conjecture) was refuted on trureturing at modulus 4, which is the same phenomenon as §5.
