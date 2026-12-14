# OEIS A403338 (and A403129, A403197, A401816, A403337): **solved: divisibility by 144 proved, with the exact gcd (14 Dec 2026)**

- **Problem.** The A403338 entry records, as "Empirical", that every a(n) with n ≥ 1 is divisible by 144. Here a(n) are the coefficients of T₁₂(q)/(q;q)_∞, with T₂ᵣ(q) = Σₖ (−1)ᵏ (6k+1)²ʳ q^{k(3k+1)/2}. The sibling entries record divisibility by 48, 72, 96 and 24 for 2r = 4, 6, 8, 10.
- **Result.** [`THEOREM_A403338.md`](THEOREM_A403338.md) proves that the gcd of a_r(n) over n ≥ 1 is exactly 24·2^{v₂(r)}·3^{v₃(r)}. This covers all five entries at once.
  - **Key step.** T₂ᵣ ≡ (q;q)_∞ (mod M) holds iff (6k+1)²ʳ ≡ 1 (mod M) for every k.
  - The lifting-the-exponent lemma at 2 and 3 gives the power of each prime. The case k = −1 (25^r − 1) shows those powers are exact. Primes p ≥ 5 are excluded by taking 6k+1 ≡ 0 (mod p).
- **Check.** `tmoment.py` computes the gcd for r = 1..8 with n ≤ 400 and matches the formula and the OEIS data.
