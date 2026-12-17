# Problems attempted without a result

*Noah Puckett · November–December 2026*

**In one sentence.** Searches that found nothing, audits of other people's work, and problems set aside, listed so that nobody repeats them.

Problems I worked on without getting a result: searches that found nothing, audits of other people's work, and problems I set aside. Each folder holds the working notes and scripts. I list them so that nobody has to cover the same ground again.

| Folder | Problem | What happened |
|---|---|---|
| [Erdos7-OddCovers](Erdos7-OddCovers) | Erdős #7, odd covering systems | The Dai–Li–Li–Yi method falls short of the next cases: 7∣Q gives ≈1.19, least odd modulus ≤ 7 gives 1.10, least squarefree modulus ≤ 6 gives 1.10, and 25∣Q gives ≈1.54. The method needs a total below 1. These totals are floating-point exploration, recomputed on two machines. Posted as lefttosolve note 600815. |
| [Erdos1094-Audit](Erdos1094-Audit) | Erdős #1094 | Audited the 12,347-line Lean proof in lefttosolve PR #117860, without compiling it. Wrote an independent proof of the fixed-k bound. Found an error in Lemma 4.1 of arXiv:2609.25042v1. |
| [Erdos647-Search](Erdos647-Search) | Erdős #647 | No candidates in windows above 10²⁴, 10²⁵ and 10²⁶. A search like this can only find a counterexample, so this proves nothing. |
| [LonelyRunner-k13](LonelyRunner-k13) | Lonely runner, 14 runners | Independent re-check of Allikvere's 2026 proof. Stopped after 45 prime gates, at mass 256.4 of 328.2, because the result is already known. |
| [Sages-5R3E](Sages-5R3E) | Khovanova–Knop, Question 12 | CP-SAT reproduces the paper's answers for 2 and 4 symbols. For 3 symbols it returned UNKNOWN after 6 hours, so it is parked. |
| [Erdos686](Erdos686) | Erdős #686, all k (N = 4) | A bound uniform in k and a prime-matching lemma. Smoothness constraints alone cannot finish it, so it needs a new uniform Diophantine idea. |
| [OEIS-A067720](OEIS-A067720) | OEIS A067720 | Scanned to 10⁷; k = 8 is the only exception. It's a Lehmer-type problem with no structure to work with. |
| [IteratedHarmonic](IteratedHarmonic) | Iterated harmonic numbers (arXiv:2303.02832) | A 2-adic analysis of h₂ and h₃, but the valuation argument breaks down. |
| [EulerZigzagPreperiods](EulerZigzagPreperiods) | Euler zigzag preperiods (arXiv:2608.27058) | An exact p-adic criterion, which the paper already has. What's left is Wieferich-type. |
| [FibonacciSquaredWords](FibonacciSquaredWords) | Fibonacci-squared words (arXiv:2312.16052) | Already proved in the latest version of the paper. |
| [EvenQuads](EvenQuads) | EvenQuads maximum (arXiv:2310.09695) | Bounds that use only the size fail from ℓ = 5 on. |
| [ListAvoidingOrientations](ListAvoidingOrientations) | Akbari et al., Conjecture 2 (arXiv:2611.40501) | The gap is at odd-degree vertices with \|F\| = (d−1)/2. Holds on 136 small graphs; still open. |
| [RecamanWitnessDescent](RecamanWitnessDescent) | Recamán witness–descent conjecture W ≤ D (arXiv:2612.03291) | Reduced to: unwitnessed up-steps ≥ net rise. Six local charging rules fail, so it needs a non-local injection. |
| [ParitySeparatedPartitions](ParitySeparatedPartitions) | Conjecture 10.1 of arXiv:2611.38934 | Reduced to q^{ou}_{ed}(2N) ≤ p(N) for N ≥ 4. The halving map designed for this is not proved injective. |

## Not first

These are problems I proved and then found someone had proved first.

- Rivera, Conjecture 1.4 of arXiv:2611.38356: proved 8 Dec. Independent proofs by A. Curtis (Zenodo) and Á. Lidón Murcia (GitHub) had reached the author on 1 Dec.
- OEIS A401496: see [../OEIS/A401496-RiordanComplements](../OEIS/A401496-RiordanComplements). It was first proved, with Lean, in the-omega-institute/trureturing PR #29031 (17 Nov).
- OEIS A215066 (Bala, Oct 2026: totient periods and integrality of exp(Σ a(n)xⁿ/n)): both follow from Kallat's general G(eˣ − 1) theorem (arXiv:2609.07238, Sep 2026), since the e.g.f. is a series in eˣ − 1 with integer coefficients. Found 14 Dec before writing it up.
- OEIS A079144, A002050, A080253, A006531, A052895, A354242, A354253, A320352 (Bala period/Gauss conjectures): each e.g.f. is G(e^{±x} − 1) with integer G, so these are covered by Kallat's theorem (arXiv:2609.07238) and trureturing PR #6811.
- OEIS A401860 (Wang), A287548 and A347684/A347687 (Lean proofs on Left to Solve), A395454 (refuted as printed on Left to Solve): drafts by the second agent that turned out to be re-proofs. The folders are kept in OEIS/ with notes.
- OEIS A053871, A220018 and A055210: each was already proved before I wrote it up, so I dropped them.

Erdős #708 and #506, the Erdős prize problems, and a screen of about 500 open Erdős problems are logged in [../notes/](../notes/).
