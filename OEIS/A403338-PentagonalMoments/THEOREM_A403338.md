# OEIS A403338: every a(n) with n ≥ 1 is divisible by 144

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** Every a(n) with n ≥ 1 is divisible by 144 because (6k+1)^{12} ≡ 1 modulo 144 for every k.

**Status:** proved by hand, 14 December 2026. A short computer check (below) is only a sanity check.

## The conjecture

A403338 is the expansion of

  T_12(q)/(q;q)_∞,  where T_12(q) = Σ_{k∈ℤ} (−1)^k (6k+1)^12 q^{k(3k+1)/2}.

The entry says (as "Empirical", checked for n ≤ 10000): a(n) is divisible by 144 for n ≥ 1.

The sibling entries A403129 (T_4), A403197 (T_6), A401816 (T_8) and A403337 (T_10) state divisibility by 48, 72, 96 and 24. All five come out of one argument.

## Theorem

Let r ≥ 1, and let a_r(n) be the coefficients of T_{2r}(q)/(q;q)_∞, where T_{2r}(q) = Σ_k (−1)^k (6k+1)^{2r} q^{k(3k+1)/2}. Then

  gcd{ a_r(n) : n ≥ 1 } = 24 · 2^{v_2(r)} · 3^{v_3(r)}.

For r = 6 this is 24 · 2 · 3 = 144. That proves the A403338 conjecture, and it also shows that 144 is the exact gcd. For r = 2, 3, 4, 5 the formula gives 48, 72, 96 and 24, matching the sibling entries.

## Proof

**Step 1: reduce to the coefficients of T.** By Euler's pentagonal number theorem,

  (q;q)_∞ = Σ_k (−1)^k q^{k(3k+1)/2},

and the exponents k(3k+1)/2 are distinct for distinct k ∈ ℤ. So

  T_{2r}(q) − (q;q)_∞ = Σ_k (−1)^k ((6k+1)^{2r} − 1) q^{k(3k+1)/2}.

Fix an integer M ≥ 1. Since (q;q)_∞ has constant term 1, it is invertible in ℤ[[q]]. So T/(q;q) ≡ 1 (mod M) holds exactly when T ≡ (q;q) (mod M). That happens exactly when M divides (6k+1)^{2r} − 1 for every k ∈ ℤ. Also a_r(0) = 1. Therefore

  gcd{ a_r(n) : n ≥ 1 } = gcd{ (6k+1)^{2r} − 1 : k ∈ ℤ } =: G_r.

**Step 2: 24 · 2^{v_2(r)} · 3^{v_3(r)} divides G_r.**
- First, (6k+1)^2 − 1 = 12k(3k+1), and k(3k+1) is always even. So x := (6k+1)^2 ≡ 1 (mod 24).
- Since x ≡ 1 (mod 4), the lifting-the-exponent lemma gives v_2(x^r − 1) = v_2(x − 1) + v_2(r) ≥ 3 + v_2(r).
- Since x ≡ 1 (mod 3), it also gives v_3(x^r − 1) = v_3(x − 1) + v_3(r) ≥ 1 + v_3(r).

**Step 3: nothing more divides G_r.**
- Take k = −1. Then (6k+1)^{2r} − 1 = 25^r − 1. Here v_2(25 − 1) = 3 and v_3(25 − 1) = 1, so by LTE, v_2(25^r − 1) = 3 + v_2(r) and v_3(25^r − 1) = 1 + v_3(r). So the powers of 2 and 3 in Step 2 are exact.
- Let p ≥ 5 be prime. Then 6 is invertible mod p, so some k has 6k + 1 ≡ 0 (mod p). For that k, (6k+1)^{2r} − 1 ≡ −1 (mod p). So p does not divide G_r. ∎

**Remark.** Step 1 also gives a direct description: a_r(n) ≡ 0 (mod M) for all n ≥ 1 exactly when (6k+1)^{2r} ≡ 1 (mod M) for all k. So the whole question is about which moduli make every (6k+1)^{2r} equal to 1.

## Sanity check (not part of the proof)

tmoment.py computes a_r(n) for n ≤ 400 and r = 1..8 from the pentagonal recurrence. Its output:

- The values a_6(1..4) = −244140624, −14085427824, −14329568448, −28414996272 agree with the OEIS data.
- The gcd over 1 ≤ n ≤ 400 equals 24·2^{v_2(r)}·3^{v_3(r)} for every r = 1..8, namely 24, 48, 72, 96, 24, 144, 24, 192.
