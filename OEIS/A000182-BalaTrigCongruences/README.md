# Bala's congruence conjectures for tangent, Glaisher and related numbers: solved, one refuted

*Noah Puckett · December 2026 · conjectures in six OEIS entries by Peter Bala*

**In one sentence.** All of Bala's conjectures in these entries hold except one, which fails at k = 81.

Peter Bala recorded conjectures in six OEIS entries ([A000182](https://oeis.org/A000182), [A002105](https://oeis.org/A002105), [A000464](https://oeis.org/A000464), [A002439](https://oeis.org/A002439), [A002114](https://oeis.org/A002114), [A000436](https://oeis.org/A000436)): each sequence, reduced modulo k, is eventually periodic with period dividing φ(k), and several satisfy the (shifted) Gauss congruences a(np^r + i) ≡ a(np^(r−1) + i) (mod p^r).

**Results** ([THEOREM.md](THEOREM.md)):

- **Tangent numbers (A000182).** All three of Bala's conjectures hold. The Gauss congruences fail exactly at p = 2, n = 1, r ∈ {1, 2}, as he predicted. The period statement for A002105 follows.
- **A000464 (sin x / cos 2x).** The shifted Gauss congruences hold for every shift. The claimed *pure* periodicity of (a(n))ₙ≥₁ is false: modulo 81, a(1) = 11 never recurs. It holds whenever no odd p has p⁴ | k.
- **A002439, A002114, A000436.** Eventual period dividing φ(k) and the Gauss congruences hold. This includes Bala's 2015 integrality observation for A000436.

**Method.** At odd primes, a truncation lemma for Hurwitz series turns each sequence, mod p^e, into a finite combination of powers. At p = 2 there are separate arguments: the 2-adic size of tangent numbers, and binomial-coefficient periodicity.

**Prior work.** Kallat ([arXiv:2609.07238](https://arxiv.org/abs/2609.07238)) and trureturing PR #6811 handle e.g.f.s G(eˣ − 1) with integer G. These six have half-integer G, so they are not covered. The odd-prime part is close to the classical Kummer congruences. No proof of these conjectures was found (searched 14 Dec 2026).

**Status.** Not yet reviewed by anyone outside this repo.

**Scripts.**
- trig6.py checks every modulus up to 200 and the Gauss congruences.
- pure464.py finds the pre-periods and the counterexample at 81.
