# Bala's totient-period and Gauss-congruence conjectures for six trigonometric sequences

**Sequences.**

| Entry | e.g.f. (odd or even powers only) | Conjectures settled here |
|---|---|---|
| [A000182](https://oeis.org/A000182) tangent numbers | tan x | Bala's 1), 2), 3): all three proved, with exactly the stated exceptions |
| [A002105](https://oeis.org/A002105) reduced tangent numbers | A000182(n)/2^(n−1) | eventual period dividing φ(k): proved |
| [A000464](https://oeis.org/A000464) | sin x / cos 2x | 2) proved for every shift i ≥ 0. 1) is **false as stated** (fails for k = 81). Corrected form proved |
| [A002439](https://oeis.org/A002439) Glaisher's T | sin 2x / (2 cos 3x) | 1) and 2) proved |
| [A002114](https://oeis.org/A002114) Glaisher's H′ | 1/(2(2 cos x − 1)) | eventual period dividing φ(k): proved, with the Gauss congruences |
| [A000436](https://oeis.org/A000436) c(3,n) | cos x / cos 3x | eventual period dividing φ(k) proved. Bala's 2015 observation that exp(Σ a(n)xⁿ/n) has integer coefficients also proved |

Throughout, p is a prime, q = p^e, φ is Euler's function, and v₂ is the 2-adic valuation. A sequence (a(n)) satisfies the *Gauss congruences* if a(np^r) ≡ a(np^{r−1}) (mod p^r) for all p and all n, r ≥ 1. The *shifted* Gauss congruences for a are the Gauss congruences for a_i(n) = a(n+i). By a classical criterion (Dold; see e.g. Beukers–Houben–Straub, arXiv:1710.00423, §1), the Gauss congruences for (a(n))_{n≥1} are equivalent to exp(Σ_{n≥1} a(n)xⁿ/n) ∈ ℤ[[x]]. So every Gauss statement below also gives the integrality statements Bala attaches to these conjectures.

## 0. Tools

**Hurwitz series.** Let R be ℤ or ℤ_(p), the rationals with denominator prime to p. Let H_R be the set of series Σ c_N x^N/N! with every c_N ∈ R. H_R is a ring, since the product has coefficients Σ C(N,j) c_j d_{N−j}. It contains e^{sx} for every s ∈ ℤ.

**Lemma 1 (divided powers).** If h ∈ H_R and h(0) = 0, then h^k ∈ k!·H_R.

*Proof.* The coefficient of x^N/N! in h^k equals Σ over ordered k-tuples (B₁,…,B_k) of nonempty disjoint blocks with union {1,…,N} of Π h_{|B_i|}. Here h_m is the coefficient of x^m/m!. Permuting the blocks, this is k! times the sum over unordered set partitions into k blocks. ∎

In particular (e^{cx} − 1)^k ∈ k!·H_ℤ for every c ∈ ℤ, and (cosh x − 1)^k ∈ k!·H_ℤ.

**Lemma 2 (odd prime powers).** Let p be odd and q = p^e. If p ∤ s, then n ↦ s^{2n} (mod q) is purely periodic with period dividing φ(q)/2, because (ℤ/q)^× is cyclic of even order. If p | s, then s^M ≡ 0 (mod q) for M ≥ e. Also s^{m} ≡ s^{m'} (mod p^r) whenever m ≡ m' (mod φ(p^r)) and either p ∤ s, or p | s and m, m' ≥ r.

**Lemma 3 (binomials mod 2^t).** For j ≥ 1, N ≥ 0 and s ≥ t + ⌊log₂ j⌋, we have C(N + u·2^s, j) ≡ C(N, j) (mod 2^t) for every u ≥ 0.

*Proof.* It suffices to take u = 1. By Vandermonde, C(N+2^s, j) = Σ_{i=0}^{j} C(2^s, i) C(N, j−i). For 1 ≤ i ≤ j, v₂C(2^s, i) = s − v₂(i) ≥ s − ⌊log₂ j⌋ ≥ t. ∎

**Lemma 4 (2-adic size of tangent numbers).** Write T(n) = A000182(n), so tan x = Σ_{n≥1} T(n) x^{2n−1}/(2n−1)!. Then v₂ T(n) = 2n − 2 − v₂(n).

*Proof.* T(n) = 2^{2n}(2^{2n} − 1)|B_{2n}|/(2n), and v₂(B_{2n}) = −1 by von Staudt–Clausen. ∎

**Lemma 5 (CRT).** If a(n) mod p^e is eventually periodic with period dividing φ(p^e) for every prime power p^e ∥ k, then a(n) mod k is eventually periodic with period dividing lcm_p φ(p^e), which divides φ(k). The same holds for pure periodicity from a fixed starting index.

**Proposition R (odd-prime representation).** Let p be odd and q = p^e. Suppose
c(N) = N!·[x^N] P(x)·Σ_{k≥0} α_k (e^{cx} − 1)^k,
with P ∈ H_ℤ a ℤ-combination of exponentials e^{tx}, c ∈ ℤ, and α_k ∈ ℤ[1/2]. Then there are finitely many integers s and weights w_s ∈ ℤ_(p) such that
c(N) ≡ Σ_s w_s s^N (mod q)  for **all** N ≥ 0.  (★)

*Proof.* Choose K with p^e | K!. For k ≥ K, Lemma 1 gives P·α_k(e^{cx} − 1)^k ∈ p^e·H_{ℤ_(p)}, so those terms contribute 0 mod q to every coefficient. The remaining finite sum is a ℤ_(p)-combination of exponentials e^{sx}. ∎

**Corollary R.** Suppose a(n) = ε^n·c(2n+δ) with ε = ±1, δ ∈ {0,1}, and c as in (★). Then:

(a) a(n) mod q is periodic with period dividing φ(q) for n ≥ ⌈(e−δ)/2⌉. It is periodic from n = 0 if no s with p | s occurs in (★).

(b) For every i ≥ 0, a_i satisfies the Gauss congruences at p.

*Proof.* (a) For n ≥ ⌈(e−δ)/2⌉, the terms with p | s vanish, since 2n+δ ≥ e. Each remaining term is s^δ(s²)ⁿ, which is purely periodic with period dividing φ(q)/2. The factor εⁿ has period 2, and lcm(2, φ(q)/2) divides φ(q).

(b) Apply (★) with q = p^r. Put m = np^r + i and m' = np^{r−1} + i. Then m − m' = nφ(p^r) is even, so ε^m = ε^{m'}. The exponents 2m+δ and 2m'+δ differ by 2nφ(p^r), and 2m'+δ ≥ 2p^{r−1} ≥ r. So s^{2m+δ} ≡ s^{2m'+δ} by Lemma 2. ∎

## 1. Tangent numbers A000182 (and A002105)

Bala's conjectures, as recorded in A000182, are:
1) a(n) mod k is eventually periodic with period dividing φ(k).
2) The Gauss congruences hold except when p = 2, n = 1 and k ∈ {1, 2}.
3) For every i ≥ 1, a_i(n) = a(n+i) satisfies all the Gauss congruences.

**Theorem 1.** All three hold.

*Proof.* Let c(N) = N![x^N] tanh x, so T(n) = (−1)^{n−1} c(2n−1). Put y = e^{2x} − 1. Then tanh x = 1 − 2/(2+y) = −Σ_{k≥1} (−1)^k 2^{−k} y^k, which is of the form in Proposition R. So for odd p, Corollary R with ε = −1, δ = −1 gives the following.
- 1) at odd prime powers: periodic for n ≥ ⌈(e+1)/2⌉. The shift δ = −1 changes nothing in the argument, since 2n−1 ≥ e still kills the p | s terms.
- 2) and 3) at odd p: note 2m'−1 ≥ 2p^{r−1} − 1 ≥ r for p ≥ 3.

*p = 2.* By Lemma 4, v₂T(m) = 2m − 2 − v₂(m) ≥ 2m − 2 − log₂ m. This lower bound is increasing for m ≥ 1.
- *1) at 2^e:* T(n) ≡ 0 (mod 2^e) for all large n, so the period is 1.
- *2) and 3):* we need T(2^r n + i) ≡ T(2^{r−1}n + i) (mod 2^r). It suffices that both terms have v₂ ≥ r. The larger index has the larger lower bound, so look at m' = 2^{r−1}n + i.
  - If i ≥ 1, then m' ≥ 2^{r−1} + 1 and v₂ ≥ 2^r − log₂(2^{r−1}+1) ≥ 2^r − r ≥ r.
  - If i = 0 and n ≥ 2, then v₂T(m') = 2^r n − r − 1 − v₂(n) ≥ 2^{r+1} − r − 2 ≥ r.
  - If i = 0 and n = 1, then v₂T(2^{r−1}) = 2^r − r − 1 ≥ r exactly when r ≥ 3.
  - In the cases r = 1, 2, n = 1, the congruence fails: T(2) − T(1) = 1 and T(4) − T(2) = 270 ≡ 2 (mod 4).

Lemma 5 assembles 1). ∎

**Corollary 1 (A002105).** A002105(n) = T(n)/2^{n−1} mod k is eventually periodic with period dividing φ(k).
- At odd q, 2^{−(n−1)} is purely periodic with period dividing ord_q(2), which divides φ(q).
- At 2^e, v₂ = n − 1 − v₂(n) → ∞.

## 2. A000464 = sin x / cos 2x

Bala's conjectures:
1) (a(n))_{n≥1} mod k is **purely** periodic with period dividing φ(k).
2) For each i ≥ 0, a_i(n) = a(n+i) satisfies the Gauss congruences.

**Theorem 2.**
(a) Conjecture 2) holds.
(b) For every k, a(n) mod k is periodic with period dividing φ(k) from n ≥ max_p ⌈(e_p − 1)/2⌉, where p^{e_p} ∥ k ranges over the odd primes. Modulo 2^e it is purely periodic from n = 0.
(c) Hence 1) holds whenever no odd p has p⁴ | k.
(d) Conjecture 1) is false for k = 81: a(1) = 11 ≢ 65 ≡ a(1 + 54j) (mod 81) for every j ≥ 1, and φ(81) = 54. Pure periodicity from n = 1 also fails for k = 625. Modulo 3^e, 5^e and 7^e the computed pre-period is exactly ⌊e/2⌋.

*Proof.* Put x → ix. Then (−1)ⁿ a(n) = N![x^N] F with N = 2n+1, where F = sinh x / cosh 2x = e^x(e^{2x} − 1)/(e^{4x} + 1). With y = e^{4x} − 1, 1/(e^{4x}+1) = Σ_k (−1)^k 2^{−k−1} y^k. So Proposition R applies with ε = −1, δ = 1, giving (a), (b) and (c) at odd p. The bound ⌈(e−1)/2⌉ ≤ 1 when e ≤ 3.

*p = 2.* Since sec 2x = Σ E_{2m}(2x)^{2m}/(2m)!, where E_{2m} = A000364(m), multiplying by sin x gives
a(n) = Σ_{m=0}^{n} (−1)^{n−m} C(2n+1, 2m) 4^m E_{2m}.

*Periodicity mod 2^e.* Only m < e/2 matter mod 2^e. For 1 ≤ m < e/2, the term needs C(2n+1, 2m) mod 2^{e−2m}. By Lemma 3, replacing n by n + 2^{e−1} (so N → N + 2^e) changes nothing, because e ≥ (e − 2m) + ⌊log₂ 2m⌋. The m = 0 term is (−1)ⁿ, with period 2. So the period divides 2^{e−1} = φ(2^e), and periodicity holds from n = 0. For e = 1 every a(n) is odd.

*Gauss at 2.* Compare m = 2^r n + i with m' = 2^{r−1}n + i, reducing mod 2^r with terms m₀ < r/2 ≤ m'.
- The top arguments 2m+1 and 2m'+1 differ by 2^r n. For m₀ ≥ 1, s = r − 2m₀ + ⌊log₂ 2m₀⌋ ≤ r, so Lemma 3 applies to C(·, 2m₀).
- The signs agree for r ≥ 2. For r = 1 the sign is irrelevant mod 2.

(d) is a finite computation (`pure464.py`). ∎

## 3. Glaisher's T numbers A002439 = sin 2x / (2 cos 3x)

Bala's conjectures:
1) Eventual period dividing φ(k).
2) For each i ≥ 0, a_i satisfies the Gauss congruences.

**Theorem 3.** Both hold. Moreover a(n) mod 2^e and mod 3^e is purely periodic from n = 0.

*Proof.* After x → ix, (−1)ⁿ a(n) = N![x^N] G with N = 2n+1, where
G = sinh 2x / (2 cosh 3x) = (e^{5x} − e^{x}) / (2(e^{6x} + 1)).

*Odd p.* With y = e^{6x} − 1, 1/(2(e^{6x}+1)) = Σ_k (−1)^k 2^{−k−2} y^k. Proposition R applies, and every exponent in (★) has s ≡ ±1 (mod 6). So p = 3 never divides s, and periodicity mod 3^e starts at n = 0. Corollary R gives the rest.

*p = 2.* 2/(e^{6x}+1) = 1 − tanh 3x, so G = h·(1 − tanh 3x) with h = (e^{5x} − e^x)/4 ∈ H_ℤ, since h_M = (5^M − 1)/4. Then
c(N) = h_N − Σ_{l≥1} (−1)^{l−1} 3^{2l−1} T(l) C(N, 2l−1) h_{N−2l+1}.

*Periodicity mod 2^e.* The terms with v_l := v₂T(l) = 2l − 2 − v₂(l) ≥ e vanish, which leaves finitely many l.
- For each remaining l, Lemma 3 gives C(N, 2l−1) mod 2^{e−v_l} with period dividing 2^e in N, because ⌊log₂(2l−1)⌋ ≤ v_l for all l ≥ 1. The cases l = 1, 2 give equality; l ≥ 3 is clear.
- 5^M mod 2^{e+2} has period 2^e in M, so h_M mod 2^e has period dividing 2^e. This holds for all M ∈ ℤ, since 5 is a 2-adic unit.

So c(2n+1) mod 2^e has period dividing 2^{e−1} in n, and so does (−1)ⁿ for e ≥ 2. This gives 1) at 2, purely from n = 0.

*Gauss at 2.* For M = 2^r n + i and M' = 2^{r−1}n + i, the N's differ by 2^r n. The same three facts give equality term by term mod 2^r. The surviving l satisfy 2l − 1 ≤ 2M' + 1, so no term is present in one sum and missing in the other. The signs agree for r ≥ 2, and r = 1 is parity. ∎

## 4. Glaisher's H′ numbers A002114, and A000436

**Theorem 4.**
(a) A002114(n) mod k is eventually periodic with period dividing φ(k), and A002114 satisfies the Gauss congruences.
(b) A000436(n) mod k is eventually periodic with period dividing φ(k), A000436 satisfies the Gauss congruences, and exp(Σ_{n≥1} A000436(n)xⁿ/n) ∈ ℤ[[x]].

*Proof.* (a) Write a = A002114, so Σ_{n≥0} a(n) x^{2n}/(2n)! = 1/(2(2cos x − 1)), with a(0) = 1/2. With x → ix and u = 2(cosh x − 1) = (e^{x/2} − e^{−x/2})²,
(−1)ⁿ a(n) = ½ Σ_{k≥0} (−1)^k (2n)![x^{2n}] u^k = ½ Σ_k (−1)^k Σ_j (−1)^j C(2k, j)(k−j)^{2n}.
This is Bala's formula. For n ≥ 1 the k = 0 term vanishes, and so do the terms with k > n. By Lemma 1, (2n)![x^{2n}] u^k = 2^k μ_k(n) with μ_k(n) ∈ k!·ℤ.
- *Odd p.* The k-th term is ±2^{k−1}μ_k(n) ≡ 0 (mod p^e) once p^e | k!. The rest is a ℤ_(p)-combination of (−1)ⁿ s^{2n}, so Corollary R applies with δ = 0.
- *p = 2.* Multiply by 2. Then 2(−1)ⁿ a(n) = Σ_k (−1)^k 2^k μ_k(n), and the terms with k ≥ e+1 vanish mod 2^{e+1}. The rest is an integer combination of s^{2n}.
  - For odd s, (s²)ⁿ mod 2^{e+1} has period dividing 2^{e−1}. For even s, s^{2n} ≡ 0 once 2n ≥ e+1.
  - Hence 2a(n) mod 2^{e+1}, and so a(n) mod 2^e, is eventually periodic with period dividing 2^{e−1}, for e ≥ 2. For e = 1, a(n) is always odd.
- *Gauss at 2.* Use the same representation mod 2^{r+1} with m = 2^r n and m' = 2^{r−1}n. For odd s, s^{2^r n} ≡ 1 (mod 2^{r+2}). For even s, the exponent 2m' ≥ 2^r ≥ r+1 kills the term. The signs agree for r ≥ 2, and r = 1 is parity.

(b) Since cos 3x = cos x·(2cos 2x − 1), we have cos x / cos 3x = 1/(2cos 2x − 1). So A000436(n) = 2^{2n+1}·A002114(n) for n ≥ 1, as also stated in A002114.
- *Periodicity.* At 2^e the terms are eventually 0. At odd q, 2^{2n+1} is purely periodic with period dividing φ(q), so combine with (a) and Lemma 5.
- *Gauss.* At odd p, the termwise product of two Gauss sequences is Gauss: xy − x'y' = x(y − y') + y'(x − x'). Here 2·4ⁿ is Gauss. At p = 2, v₂(A000436(m)) ≥ 2m+1 ≥ r for m ≥ 2^{r−1}.
- *Integrality* follows by the Dold criterion. ∎

## Prior work

- **Classical background.** For p prime to the conductor, (a) at odd p is close to the Kummer congruences for generalized Euler/Bernoulli numbers, since all six sequences are values L(χ, −N) of Dirichlet L-functions. The proofs here are self-contained. They also cover what is not an off-the-shelf consequence: p = 2 and p = 3 (which divide the conductors), composite moduli, the shifted Gauss congruences, the exact A000182 exception set, and the failure of pure periodicity for A000464.
- **A. Kallat, arXiv:2609.07238.** Proves the analogous statements for every e.g.f. G(eᵗ − 1) with G ∈ ℤ[[y]]. These six e.g.f.s are not of that form: the coefficients lie in ℤ[1/2] and need a separate 2-adic argument.
- **the-omega-institute/trureturing PR #6811.** Proves the ℤ[[y]] period theorem in Lean.
- **P. Danesh (Cambridge Open Engage, Aug 2026).** Treats integer-weight Stirling transforms.
- **Searches.** No proof of any conjecture above was found in OEIS, on arXiv, or in trureturing issues and PRs (searched 14 Dec 2026). A126156, a related Bala conjecture, was refuted on trureturing at modulus 4.

## Checks

- `trig6.py`: computes all six sequences exactly to n ≈ 260.
  - Eventual periods divide φ(m) for every m ≤ 200. Moduli whose φ(m) exceeds the search cap of 120 were not decided by this script; the proof covers them.
  - Gauss congruences hold for p ≤ 13, p^r ≤ 200 and shifts 0–5. The only failures are A000182 at (p, n, r) = (2, 1, 1) and (2, 1, 2).
- `pure464.py`: pre-periods of A000464 and A002439 modulo 3^e, 5^e, 7^e, and the 81 counterexample.
