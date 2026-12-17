# Bala's congruence conjectures, part II: solved, one refuted

*Noah Puckett · December 2026 · conjectures by Peter Bala in several OEIS entries*

**In one sentence.** Bala's period and Gauss-congruence conjectures hold for the Kashaev invariants and three more sequences, and fail for A276371 at k = 4.

This continues [../A000182-BalaTrigCongruences](../A000182-BalaTrigCongruences). The question is the same: does the sequence mod k eventually repeat with a period dividing φ(k), and do the shifted Gauss congruences hold?

**Results** ([THEOREM.md](THEOREM.md)):

- **Kashaev invariants of the (2m+1, 2) torus knots** ([A208679](https://oeis.org/A208679), [A208680](https://oeis.org/A208680), [A208681](https://oeis.org/A208681)). Both of Bala's conjectures hold for every m.
- **[A179929](https://oeis.org/A179929)** (Eulerian polynomials at −1/2), **[A000657](https://oeis.org/A000657)** (median Euler numbers) and **[A012780](https://oeis.org/A012780)** (arcsin(tan x)). The period conjecture holds.
- **[A276371](https://oeis.org/A276371)**. The conjecture is **false at k = 4**: a(n) ≡ (−1)^⌊n/2⌋ (mod 4), so mod 4 it has period 4, which does not divide φ(4) = 2. Proved true for odd k. Checked numerically for powers of 2 up to 2⁸ and for several mixed moduli.

**Prior work.**
- Kallat ([arXiv:2609.07238](https://arxiv.org/abs/2609.07238)) and trureturing PR #6811 cover e.g.f.s of the form G(e^{±x} − 1) with integer G. That settles A079144, A002050, A080253 and others, so they are not counted here. None of the sequences above is of that form.
- No proof of these conjectures was found (searched 14 Dec 2026).
- A126156 was refuted at modulus 4 on trureturing. The failure there is the same kind as A276371's.

**Status.** Not yet reviewed by anyone outside this repo. A000657 uses Kruchinin's formula recorded in the entry; I checked it against the data.

**Scripts.**
- check7.py: periods for every modulus up to 130.
- check7b.py: the mod-32 identity behind the A276371 counterexample, and the A012780 data.
- check7c.py: A276371 modulo powers of 2 and other moduli.
