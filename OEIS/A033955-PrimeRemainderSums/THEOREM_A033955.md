# OEIS A033955: a(n) > prime(n) for all n > 6

*Noah Puckett · 14 December 2026 · proved by hand*

**In one sentence.** Five primes from Nagura's theorem already make the remainder sum exceed 1.02p once p ≥ 100, and the data cover smaller p.

**Status:** proved by hand, 14 December 2026. The finite range p < 100 is read off the data (and rechecked by a033955.py).

## Statement

a(n) = Σ_{q prime, q < p} (p mod q), where p = prime(n).

**Conjecture (A. del Arte, Jul 27 2026).** a(n) > prime(n) for all n > 6. As a corollary, a(6) = 13 is the only case of equality.

D. Airinei (Dec 5 2026) proved a(n) ~ (1 − π²/12)·n²·log n. That settles all sufficiently large n, but not with an explicit bound. The argument below is explicit.

## Tool

**Nagura's theorem (J. Nagura, Proc. Japan Acad. 28 (1952) 177–181).** For every real y ≥ 25 there is a prime in the open interval (y, 6y/5).

## Theorem

For every prime p ≥ 17, Σ_{q<p} (p mod q) > p.

## Proof for p ≥ 100

Apply Nagura with y = p/4, p/3, 2p/5, p/2, 3p/5. Each y ≥ 25 because p ≥ 100. This gives primes

| prime | interval | ⌊p/q⌋ | p mod q |
|---|---|---|---|
| q₁ | (p/4, 3p/10) | 3 | p − 3q₁ > p/10 |
| q₂ | (p/3, 2p/5) | 2 | p − 2q₂ > p/5 |
| q₃ | (2p/5, 12p/25) | 2 | p − 2q₃ > p/25 |
| q₄ | (p/2, 3p/5) | 1 | p − q₄ > 2p/5 |
| q₅ | (3p/5, 18p/25) | 1 | p − q₅ > 7p/25 |

The quotient column holds because p/q lies in (10/3, 4), (5/2, 3), (25/12, 5/2), (5/3, 2) and (25/18, 5/3) respectively. The five intervals are pairwise disjoint, so q₁, …, q₅ are distinct primes below p. Every other remainder is ≥ 0. Hence

  a(n) > (1/10 + 1/5 + 1/25 + 2/5 + 7/25)·p = (51/50)·p > p.

## The range 17 ≤ p < 100 (7 ≤ n ≤ 25)

Directly from the data, a(7), …, a(25) = 18, 27, 29, 46, 56, 70, 74, 88, 98, 134, 147, 171, 200, 217, 252, 274, 309, 323, 348. These exceed the primes 17, 19, 23, …, 97 respectively. ∎

**Corollary.** a(n) = prime(n) only for n = 6. For n ≤ 5 the data give a(n) < prime(n).
