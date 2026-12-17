# OEIS A403235: the prime-power conjecture is equivalent to "there are no Wall–Sun–Sun primes"

*Noah Puckett · 13 December 2026 · proved by hand*

**In one sentence.** For an odd prime p ≠ 5, the square p² lies in A403235 exactly when p is a Wall–Sun–Sun prime, so Zizka's conjecture is equivalent to there being no such primes.

**Sequence (C. O. Zizka, Dec 5 2026).** A403235 lists the k ≥ 1 for which some k consecutive Fibonacci numbers have a sum of squares divisible by k. Write

  S(i, k) = F_i² + F_{i+1}² + … + F_{i+k−1}²  (i ≥ 1).

S(i, k) mod k is periodic in i, so restricting i to one Pisano period, as the entry does, gives the same set.

**Conjecture (in the entry).** A403235 contains no prime power p^n with n ≥ 2 and p ≠ 5.

**Wall–Sun–Sun primes.** A prime p ≠ 2, 5 is a Wall–Sun–Sun (WSS) prime if p² | F_{p−e}, where e = (5/p) is the Legendre symbol.
- None is known.
- Searches have ruled out every p < 9.7·10^14 (Dorais–Klyve 2011), and PrimeGrid's search, completed in 2022, found none.
- The standard heuristic predicts infinitely many, about log log x of them up to x.

**Theorem.**
1. If k is even, then S(i, k) = F_k · F_{2i+k−1}.
2. If k is odd, then 5·S(i, k) = L_k · L_{2i+k−1} + 2(−1)^{i−1}, where L is the Lucas sequence.
3. If n ≥ 2, then 2^n ∉ A403235.
4. Let p be an odd prime with p ≠ 5, and let n ≥ 2. If p^n ∈ A403235, then p is a WSS prime.
5. Let p be an odd prime with p ≠ 5. Then p² ∈ A403235 if and only if p is a WSS prime.

**Corollary.** Zizka's conjecture is **equivalent** to the statement that no Wall–Sun–Sun prime exists. This is a well-known open problem, and the usual heuristic predicts the opposite. So the conjecture cannot be settled without settling the Wall–Sun–Sun question, and the heuristic says it is false.

What is unconditional:
- The conjecture holds for every p < 9.7·10^14.
- If it ever fails, its smallest failure is p² for a WSS prime p.

## Notation

Let α = (1+√5)/2 and β = (1−√5)/2, so αβ = −1. Then F_m = (α^m − β^m)/√5 and L_m = α^m + β^m.

Let R = ℤ[α]. It is a free ℤ-module with basis 1, α, so p^a R ∩ ℤ = p^a ℤ. Hence a congruence between integers modulo p^a R is the same as the congruence modulo p^a.

The polynomial x² − x − 1 has discriminant 5. So for p ≠ 5, R/pR is a reduced ring: it is 𝔽_p × 𝔽_p or 𝔽_{p²}.

## 1. Closed forms (parts 1 and 2)

**Telescoping.** By Binet's formula,

  F_m F_{m+1} = (α^{2m+1} + β^{2m+1} − (αβ)^m(α+β))/5 = (L_{2m+1} − (−1)^m)/5.

From F_m F_{m+1} − F_{m−1} F_m = F_m², summing over m gives S(i, k) = F_{i+k−1}F_{i+k} − F_{i−1}F_i. Therefore

  5S = L_{2i+2k−1} − L_{2i−1} − (−1)^{i+k−1} + (−1)^{i−1}.

**Two identities.** Binet's formula also gives

  L_{a+b} + (−1)^b L_{a−b} = L_a L_b,  L_{a+b} − (−1)^b L_{a−b} = 5F_a F_b.

Apply them with a = 2i+k−1 and b = k:

- **k even.** The two sign terms cancel. L_{2i+2k−1} − L_{2i−1} = 5F_k F_{2i+k−1}, so S = F_k F_{2i+k−1}.
- **k odd.** L_{2i+2k−1} − L_{2i−1} = L_k L_{2i+k−1}. The sign terms are −(−1)^i + (−1)^{i−1} = 2(−1)^{i−1}. ∎

## 2. Powers of 2 (part 3)

Take k = 2^n with n ≥ 2. By part 1, S = F_{2^n} F_{2i+2^n−1}.

The 2-adic valuation of F_m is:
- 0 if 3 ∤ m;
- 1 if m ≡ 3 (mod 6);
- v₂(m) + 2 if 6 | m.

Now 3 ∤ 2^n, so F_{2^n} is odd. The index 2i+2^n−1 is odd, so 6 does not divide it, and v₂(F_{2i+2^n−1}) ≤ 1. Hence v₂(S) ≤ 1 < n. ∎

## 3. Two congruence lemmas

**Lemma A (Gauss congruence).** For p ≠ 5 and n ≥ 1, L_{p^n} ≡ L_{p^{n−1}} (mod p^n). In particular:
- L_{p^n} ≡ L_p ≡ 1 (mod p);
- for n ≥ 2, L_{p^n} ≡ L_p (mod p²).

*Proof.*
- Frobenius x ↦ x^p is a ring endomorphism of R/pR. It fixes α and β (if e = 1) or swaps them (if e = −1). So α^p ≡ γ and β^p ≡ δ (mod pR), where {γ, δ} = {α, β}.
- If y ≡ z (mod p^m R), then y^p ≡ z^p (mod p^{m+1} R).
- Iterating, α^{p^n} = (α^p)^{p^{n−1}} ≡ γ^{p^{n−1}} (mod p^n R), and likewise for β.
- Adding: L_{p^n} ≡ γ^{p^{n−1}} + δ^{p^{n−1}} = L_{p^{n−1}}. For n = 1 this gives L_p ≡ L_1 = 1. ∎

**Lemma B (classical).** For p ≠ 2, 5: p is a WSS prime if and only if L_p ≡ 1 (mod p²).

*Proof.*
- From the proof of Lemma A, α^{p−e} ≡ ε (mod pR), where ε = 1 if e = 1 and ε = αβ = −1 if e = −1.
- Write α^{p−e} = ε(1 + pt) with t ∈ R. Since p − e is even, β^{p−e} = 1/α^{p−e} ≡ ε(1 − pt) (mod p²R).
- Then √5 · F_{p−e} ≡ 2εpt (mod p²). Since 2 and √5 are units mod p, p² | F_{p−e} if and only if t ≡ 0 (mod pR).
- Use α^{−1} = −β and β^{−1} = −α to compute L_p = α^{p−e}α^e + β^{p−e}β^e:
  - e = 1: L_p ≡ (1+pt)α + (1−pt)β = 1 + pt√5.
  - e = −1: L_p ≡ (1+pt)β + (1−pt)α = 1 − pt√5.
- In both cases, L_p ≡ 1 (mod p²) if and only if t ≡ 0 (mod pR). ∎

## 4. Odd prime powers (parts 4 and 5)

Let p ≠ 5 be an odd prime, k = p^n, and j = 2i + k − 1. Then j is even, and s := (−1)^i = ±1. By part 2, and because 5 is invertible mod p,

  p^n | S(i, k)  ⟺  L_k L_j ≡ 2s (mod p^n).   (†)

**Part 4 (necessity).** Assume (†) holds with n ≥ 2. Put x = α^j. Since j is even, β^j = α^{−j}, so L_j = x + x^{−1}.

- Reduce (†) mod p. Lemma A gives L_k ≡ 1, so x + x^{−1} ≡ 2s, i.e. (x − s)² = x² − 2sx + 1 ≡ 0 (mod pR).
- R/pR is reduced, so x ≡ s (mod pR). Write x = s(1 + pz).
- Then x + x^{−1} ≡ s(1 + pz) + s(1 − pz) = 2s (mod p²R).
- Reduce (†) mod p² and use Lemma A (L_k ≡ L_p mod p²): 2s · L_p ≡ 2s (mod p²). Since 2s is a unit, L_p ≡ 1 (mod p²).
- By Lemma B, p is a WSS prime. ∎

**Part 5 (sufficiency for n = 2).** Assume p is a WSS prime and k = p².

- By Lemmas A and B, L_k ≡ L_p ≡ 1 (mod p²). So (†) becomes L_j ≡ 2s (mod p²).
- Let P be the Pisano period of p². Since α^m = F_m α + F_{m−1}, we get α^P ≡ 1 (mod p²R). For j = 4tP this gives L_j ≡ 2.
- Now k = p² ≡ 1 (mod 8), so i = (j − k + 1)/2 is an even integer, and it is positive once t is large. Hence s = +1 and (†) holds.
- So p² ∈ A403235. ∎

**Proof of the Corollary.**
- Powers of 2 are excluded by part 3, so they never violate the conjecture.
- If there is no WSS prime, part 4 excludes every p^n with p odd, p ≠ 5 and n ≥ 2, so the conjecture holds.
- If a WSS prime p exists, part 5 puts p² in the sequence, so the conjecture fails. ∎

## Remarks

- **p = 5.** Here p = 5 ramifies in R, so the reducedness step in part 4 fails. This matches the entry's comment that every power of 5 is a term.
- **Primes.** Every prime is a term, also consistent with (†): for k = p, L_p ≡ 1 (mod p), so take j ≡ 0 modulo the Pisano period with the right sign.
- **Cubes and higher powers of a WSS prime.** Whether p^n ∈ A403235 for n ≥ 3 would need the finer behaviour of L_{p^n} mod p^n. The corollary does not depend on it.
- **Sanity check (not part of the proof).** fibsq.py checks the identities of parts 1 and 2 for k, i < 60. A direct membership test reproduces the OEIS data up to 137 exactly, and it finds no p² in the sequence for odd primes p < 400, p ≠ 5.
