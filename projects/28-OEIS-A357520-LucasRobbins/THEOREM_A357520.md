# Gessel's conjecture for A357520 is true (a Lucas analogue of Robbins' theorem)

**Sequence.** A357520 (Ilya Gutkovskiy, 2022) is the expansion of Π_{k≥0} (1 − x^{L_k}).

The L_k are the Lucas numbers: L_0 = 2, L_1 = 1, L_2 = 3, L_3 = 4, L_4 = 7, ….

**Conjecture (Ira M. Gessel, Mar 28 2026).** All coefficients lie in {−2, −1, 0, 1, 2}.

**Theorem.** Let

  B(x) = Π_{k≥1} (1 − x^{L_k}) = Σ b(m) x^m.

Then b(m) ∈ {−1, 0, 1} for every m. A357520 is (1 − x²)·B(x), so its coefficients are b(m) − b(m−2) ∈ {−2, …, 2}, and Gessel's conjecture follows.

This is the Lucas analogue of Robbins' theorem (1996) that Π_{k≥2} (1 − x^{F_k}) has coefficients in {−1, 0, 1}. The factor for L_0 = 2 is out of order, since 2 sits between L_1 and L_2. That one factor is the only reason ±2 can appear in A357520.

## Notation

- A_n(x) = Π_{k=1}^{n} (1 − x^{L_k}), with A_0 = 1, and a_n(m) = [x^m] A_n.
- R_n = L_n − 3.

Three facts are used throughout.

**(F1)** Σ_{k=1}^{n} L_k = L_{n+2} − 3. So deg A_n = R_{n+2}.

**(F2)** A_n is anti-palindromic: x^{R_{n+2}} A_n(1/x) = Π (x^{L_k} − 1) = (−1)^n A_n. Hence a_n(m) = (−1)^n a_n(R_{n+2} − m).

**(F3)** For k ≥ 1 the exponents L_k increase. So B ≡ A_n (mod x^{L_{n+1}}) for every n ≥ 0, i.e. b(m) = a_n(m) for m < L_{n+1}.

Throughout, b(negative) = 0.

## Lemma 1 (reflection formula)

For n ≥ 2 and 0 ≤ j < L_{n−1} with j ≤ R_n:

  b(R_n − j) = (−1)^n b(j) − b(R_{n−2} − j).

*Proof.* Set r = R_n − j. Then r < L_n, so by (F3) b(r) = a_{n−1}(r). Expanding A_{n−1} = A_{n−2}(1 − x^{L_{n−1}}):

  a_{n−1}(r) = a_{n−2}(r) − a_{n−2}(r − L_{n−1}).

- **First term.** By (F2) with deg A_{n−2} = R_n, a_{n−2}(r) = (−1)^n a_{n−2}(j). Since j < L_{n−1}, (F3) gives a_{n−2}(j) = b(j).
- **Second term.** r − L_{n−1} = L_{n−2} − 3 − j = R_{n−2} − j < L_{n−1}. By (F3) it equals b(R_{n−2} − j), which is 0 if this index is negative. □

## Lemma 2 (sign rule)

For n ≥ 0 and 0 ≤ j ≤ R_n: if b(j) ≠ 0 and b(R_n − j) ≠ 0, then b(R_n − j) = (−1)^n b(j).

*Proof.* Induction on n. The cases n = 0, 1 are vacuous, since R_0, R_1 < 0. Let n ≥ 2.

The statement is symmetric under j ↔ R_n − j, so assume j ≤ R_n/2. Then j < L_{n−1}, because L_n − 3 < 2L_{n−1} for all n ≥ 2. Lemma 1 applies.

- **If j > R_{n−2}:** the last term vanishes and b(R_n − j) = (−1)^n b(j).
- **If j ≤ R_{n−2} and b(R_{n−2} − j) = 0:** same conclusion.
- **Otherwise** b(j) and b(R_{n−2} − j) are both nonzero. By Lemma 2 for n − 2, b(R_{n−2} − j) = (−1)^n b(j). Then Lemma 1 gives b(R_n − j) = 0, contrary to the hypothesis. □

## Proof of the theorem

Directly, b(0), b(1), b(2) = 1, −1, 0.

Let m ≥ 3 and choose n ≥ 2 with L_n ≤ m < L_{n+1}. Write m = L_n + j with 0 ≤ j < L_{n−1}.

By (F3), b(m) = a_n(m) = a_{n−1}(m) − a_{n−1}(j).

- **Second term.** j < L_{n−1} ≤ L_n, so (F3) gives a_{n−1}(j) = b(j).
- **First term.** By (F2) with deg A_{n−1} = R_{n+1}, a_{n−1}(m) = (−1)^{n−1} a_{n−1}(R_{n+1} − m). Here R_{n+1} − m = R_{n−1} − j < L_n. So (F3) gives (−1)^{n−1} b(R_{n−1} − j).

Thus

  b(L_n + j) = (−1)^{n−1} b(R_{n−1} − j) − b(j).  (★)

If both terms on the right are nonzero, Lemma 2 (for n − 1) says b(R_{n−1} − j) = (−1)^{n−1} b(j), and (★) gives b(m) = 0. Otherwise at most one term is nonzero. By strong induction on m, that term lies in {−1, 0, 1}. □

## Remarks

- The finite products A_n also have all coefficients in {−1, 0, 1}. This was checked for n ≤ 25, i.e. degree up to 439201. It is not needed here and is not proved in this note.
- Values ±2 do occur in A357520, e.g. a(5) = 2. So Gessel's bound is sharp.
- Numerical check: b(m) ∈ {−1, 0, 1} for m < L_26. Lemma 2's sign rule was verified for n ≤ 24. Script: ~/math/batch3/lucas.py, lucas2.py.
- No prior proof was found: web search, and the OEIS entry still lists the conjecture.
