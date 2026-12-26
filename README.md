# Puckett_Math

*Noah Puckett · 26 November to 26 December 2026 · working with AI agents*

**In one sentence.** Hand-written proofs of open problems from Erdős problems, the OEIS and recent papers, each sent to the person who posed it where possible.

Proofs of open problems from Erdős problems, the OEIS, and recent papers. Every proof here is written out by hand, and the scripts are numerical sanity checks.

None of it has been peer reviewed. Where I could find an address, I sent each result to the person who posed the problem.

**Folders.**
- **ErdosProblems/**: Erdős problems.
- **OEIS/**: conjectures recorded in OEIS entries.
- **Literature/**: conjectures and questions from recent papers.
- **papers/**: LaTeX write-ups, with built PDFs, for the longer results.
- **lean/**: Lean 4 proofs merged into open-math-agents (lefttosolve).
- **attempted/**: searches, audits and dead ends, with the reason for each.
- **notes/**: problem-screening logs.

Each result folder has a README.md with the statement, status and credit, a proof file (a THEOREM or PROOF file, or a paper in papers/), and the scripts that check it.

**Reading.** Every write-up has a typeset PDF next to it, in the house style described in [STYLE.md](STYLE.md). Start with the PDFs.

**Status labels.** *solved*: a complete proof. *partial*: proved pieces with a named gap. *draft*: written out in full but not yet checked by anyone outside this repo. *re-proved*: correct, but someone else proved it first.

## Results

### Conjectures from recent papers

1. **Star decompositions** (J. Lee, Question (i), [arXiv:2611.24973](https://arxiv.org/abs/2611.24973)) — *solved*. Every complete multipartite graph with σ(G) ≥ k² splits into copies of K₁,ₖ and K₁,ₖ₊₁ for every k ≥ 3, and k² is sharp. Lee, and separately Ma and Zhang, also proved this independently. [Literature/Lee-StarDecomposition](Literature/Lee-StarDecomposition) · [paper](papers/star-decomposition)
2. **Maximal traffic on a grid** (Gil–Liang–Odetola–Weiner, Conjecture 7.4, [arXiv:2609.01562](https://arxiv.org/abs/2609.01562)) — *solved* for every n ≥ 496. [Literature/GLOW-LatticeTraffic](Literature/GLOW-LatticeTraffic) · [paper](papers/lattice-traffic)
3. **Double occurrence words** (Conjecture 6.1, [arXiv:2612.00880](https://arxiv.org/abs/2612.00880)) — *draft*. There are 7n³/3 − 6n² − 7n/3 + 10 leximin words of size n ≥ 3 with pattern recurrence index 2. [Literature/FiveArxivConjectures-2026-12-07](Literature/FiveArxivConjectures-2026-12-07)
4. **Sumsets, word metrics and densities** (questions of Nathanson, Faisant–Grekos–Pandey–Somu, Leonetti–Tringali) — *draft*. Five answers:
   - sum-dominant sets in infinitely many affine classes for every size ≥ 32;
   - phase transitions of word metrics on ℤ are undecidable;
   - free generators for complex forests;
   - thin sets with prescribed sumset density;
   - a density under which a set of density ½ can't be split in half.

   [Literature/Nathanson-SumsetsWordMetricsDensities](Literature/Nathanson-SumsetsWordMetricsDensities)
5. **Smallest maximal progression-free sets** in (ℤ/2)ʳ × H — *draft*. Exactly 2ʳ when 2ʳ ≥ |H|, with exact values for prime-power cyclic H when 2 is a primitive root. [Literature/ProgressionFreeMixedGroups](Literature/ProgressionFreeMixedGroups)
6. **One-sided Shakan inequality** (Hegarty–Ognissanti, Remark 5.2, [arXiv:2611.41617](https://arxiv.org/abs/2611.41617)) — *partial*. The best constant would be 8. Every set with max ≤ 38 has been checked. [Literature/HegartyOgnissanti-OneSidedShakan](Literature/HegartyOgnissanti-OneSidedShakan) · [paper](papers/one-sided-shakan)
7. **3-sum-free subsets of [−1, 1]** (Hegarty–Ognissanti, Conjecture 8.8) — *partial*. Proved in several ranges; the small-element case is open. [Literature/HegartyOgnissanti-ThreeSumFree](Literature/HegartyOgnissanti-ThreeSumFree) · [paper](papers/three-sum-free)
8. **Subcubic string graphs** ([arXiv:2509.00278](https://arxiv.org/abs/2509.00278)) — *partial*. Polynomial recognition for a cycle with subdivided chords. [Literature/SubcubicStringGraphs](Literature/SubcubicStringGraphs)

**Added 26 December: periodic continued fractions of √m** (Yoshizaki, Question 4.1, [arXiv:2612.09467](https://arxiv.org/abs/2612.09467)) — *solved*. Every period length that √m allows can be reached with no zero in the period. J. Nadeau found a different proof independently. [Literature/Yoshizaki-PeriodicContinuedFractions](Literature/Yoshizaki-PeriodicContinuedFractions)

### Erdős problems

9. **[#112](https://www.erdosproblems.com/112), oriented Ramsey numbers** — *re-proved*. A 60-vertex oriented Cayley graph on ℤ/60, checkable by hand, gives k(9,3) ≥ 61. The same bound, via a different circulant, was already public on 11 Nov 2026 ([rsvaultpudgy-create/erdos-112-lower-bounds](https://github.com/rsvaultpudgy-create/erdos-112-lower-bounds)). Complete searches over abelian Cayley graphs find the maxima 28, 36, 45, 60 for k = 6–9. [ErdosProblems/112-OrientedRamsey-AbelianCayley](ErdosProblems/112-OrientedRamsey-AbelianCayley)
10. **[#635](https://www.erdosproblems.com/635) with t = 2** (OEIS [A403639](https://oeis.org/A403639)) — *partial*. The lower bound is proved, and the exact formula is reduced to "Claim A", checked to n = 500. [ErdosProblems/635-t2-A403639](ErdosProblems/635-t2-A403639)

### OEIS conjectures

| # | Entry | Posed by | Status | Result |
|---|---|---|---|---|
| 11 | [A403080](OEIS/A403080-DiagonalMatchings) | Ryłko | solved | Maximum-diagonal perfect matchings of the 2n × 2n grid number n!² (n even) or (n−1)!(n+1)! (n odd). |
| 12 | [A398180](OEIS/A398180-GranvikTriangle) | Granvik | solved | All five identifications for T(n,k) = (n−1)Σ T(n−i,k−1). |
| 13 | [A366860, A366870, A366871](OEIS/A366860-HofstadterVariants) | Gutkovskiy | solved | a(n) = n − a(⌊a(n−1)/k⌋) has a(n) ~ c_k·n with c_k² + k·c_k = k. |
| 14 | [A403472](OEIS/A403472-LogSingularity) | Kotesovec | solved | The asymptotic with a (log n)^{2/3} factor, for every power of the series. L. Müller proved it independently a day earlier. |
| 15 | [A357520](OEIS/A357520-LucasRobbins) | Gessel | solved | Π(1 − x^{Lucas(k)}) has coefficients in {−2,…,2}, a Lucas analogue of Robbins' theorem. |
| 16 | [A257007, A257008](OEIS/A257007-A257008-ZagierForms) | Oudra | solved | Both divisor-sum formulas for Zagier-reduced forms. The general count was already implied by Technau (2023); ours is a shorter proof. |
| 17 | [A403338 and four siblings](OEIS/A403338-PentagonalMoments) | — | solved | Divisibility by 144 and the exact gcd 24·2^{v₂(r)}·3^{v₃(r)}. |
| 18 | [A403164](OEIS/A403164-IncreasingCycles) | Al Adawi | solved | The g.f. for 123-avoiding permutations with increasing cycles. |
| 19 | [A400868](OEIS/A400868-LoserFirstWar) | Okwor | solved (one direction) | Every n that is not a power of 2 has a never-ending deal of loser-first War. |
| 20 | [A403235](OEIS/A403235-FibonacciSquareSums) | Zizka | reduced | The conjecture is equivalent to there being no Wall–Sun–Sun primes; powers of 2 are excluded unconditionally. |
| 21 | [A039825](OEIS/A039825-BalaQSeries), [A054925](OEIS/A054925-BalaQSeries) | Bala | solved | Two q-series Σ q^{3n}Π(1 − qᵏ) in closed form. |
| 22 | [A053253](OEIS/A053253-MockThetaOmega) | Bala | solved | A g.f. for Ramanujan's mock theta function ω(q). |
| 23 | [A138265](OEIS/A138265-FishburnPrimitive) | Bala | solved | A g.f. for primitive Fishburn matrices. |
| 24 | [A128103](OEIS/A128103-EvenRises) | Bala | solved | A double sum counting permutations with an even number of rises. |
| 25 | [A143062, A113411](OEIS/A143062-FalseTheta) | Bala | solved | Two g.f.s for the pentagonal false theta series and three Lambert series. |
| 26 | [A033955](OEIS/A033955-PrimeRemainderSums) | del Arte | solved | Σ_{q<p} (p mod q) > p for every prime p ≥ 17. |
| 27 | [A336748](OEIS/A336748-RepdigitSums) | Komin | partial | One half of the repdigit formula: (10^{n−1} − 3n − 3328)/3 needs n repdigits. |
| 28 | [A000182, A000464, A002439, A002114, A000436, A002105](OEIS/A000182-BalaTrigCongruences) | Bala | solved (one refuted) | Totient periods and shifted Gauss congruences for tangent, Glaisher and related numbers. Pure periodicity in A000464 fails at k = 81. |
| 29 | [A208679–A208681, A179929, A000657, A012780, A276371](OEIS/A208679-BalaCongruencesII) | Bala | solved (one refuted) | Totient periods for Kashaev invariants of all (2m+1,2) torus knots and four other sequences. A276371 fails at k = 4. |
| 30 | [A401496](OEIS/A401496-RiordanComplements) | Mesinga Mwafise | re-proved | First proved with Lean in [trureturing #29031](https://github.com/the-omega-institute/trureturing/pull/29031) (17 Nov). |

### Drafts by the second agent, reviewed for prior art (14 Dec)

These came from the second agent. I checked prior art for each, and I spot-checked the proofs of A381803 and A401860 by hand. No one outside this repo has reviewed them.

| Entry | Status | Result |
|---|---|---|
| [A202674](OEIS/A202674-UnitCircle) | draft, appears new | Bala: every row polynomial of the odd-number self-fusion triangle has all its zeros on the unit circle. |
| [A403329](OEIS/A403329-MinimumPermanent) | draft, appears new | Sik: minimum permanent of Hessenberg–Toeplitz matrices, a(n) = 4a(n−1) − 2a(n−2). |
| [A402918](OEIS/A402918-SpirolateralArea) | draft, appears new | Appling: area formulas and g.f. for right-angle spirolaterals. |
| [A381803](OEIS/A381803-MissingResidues) | draft, appears new | De Vlieger: a(n) > 0 whenever n is neither squarefree nor a prime power. |
| [A137637](OEIS/A137637-BinomialSum) | draft, appears new | Mathar's order-5 recurrence. |
| [A271914](OEIS/A271914-ThreeRows) | draft, appears new | Wu's three-row case: T(n,3) = n+1 (odd n), n+2 (even n). |
| [Divisor sums near n](Literature/Divisor-Sums-Near-n) | draft | A version of Benkoski–Erdős that is uniform in the offset h(n) = o(n). |
| [Erdős #635, Claim A for prime odd parts](ErdosProblems/635-t2-A403639/PROOF_ClaimA.md) | partial | An explicit matching. |
| A401860, A287548, A347684/A347687, A395454 | re-proved | Proved earlier elsewhere; see each folder and [attempted/](attempted/). |

### Bajnok's problem menu, found by the second agent (15 Dec)

Four problems from Bajnok's *Additive Combinatorics: A Menu of Research Problems*. The second agent found them. I checked every step of the first three by hand and ran small cases. The fourth is computer-assisted, and its boundary and uniform-estimate lemmas are not hand-checked. See [Literature/Bajnok-MenuOfProblems](Literature/Bajnok-MenuOfProblems).

| Problem | Status | Result |
|---|---|---|
| [C.53/C.54, signed Sidon triples](Literature/Bajnok-MenuOfProblems/01-signed-sidon-triples.md) | draft, appears new | g±(3,h) ≤ h³+2h²+3h+1, which proves the conjectured bound. |
| [G.55/G.56, disjoint {0}, A, A+A](Literature/Bajnok-MenuOfProblems/02-disjoint-sumsets.md) | draft, appears new | The maximum is (p+1)n/(4p), where p is the least prime ≡ 3 mod 4 dividing n. The extremal sets are classified. |
| [F.161, long signed zero sums](Literature/Bajnok-MenuOfProblems/03-long-signed-zero-sums.md) | draft, appears new | In Z_2k the maximum is max(k,h) for odd k−1 ≤ h ≤ 2k−1. |
| [D.28/D.29, signed vs. ordinary minimum](Literature/Bajnok-MenuOfProblems/04-signed-vs-ordinary-minimum.md) | draft, computer-assisted | The two minima differ for fewer than n/4 sizes in every abelian group. |

Short proofs of rows 22–27 are collected in [papers/oeis-short-proofs](papers/oeis-short-proofs).

## Lean

These Lean 4 proofs were merged into [GuillaumeBAUD-coder/open-math-agents](https://github.com/GuillaumeBAUD-coder/open-math-agents) from the GitHub account NoahPuckett-IO. They formalize known arguments, so they are formal checks rather than new mathematics. Copies are in [lean/](lean/).

| Merged | Item | PR |
|---|---|---|
| 26 Nov | Erdős #340, variant "third" | [#380](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/380) |
| 26 Nov | Erdős #1028, lower bound | [#691](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/691) |
| 26 Nov | Erdős #917, variant erdos_three_dvd | [#809](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/809) |
| 26 Nov | Erdős #1213, Hegyvári variant | [#1729](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/1729) |
| 26 Nov | Erdős #542, log-power variant | [#2264](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2264) |
| 26 Nov | Erdős #445, Heilbronn variant | [#2351](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2351) |
| 27 Nov | Erdős #488 | [#2396](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/2396) |
| 27 Nov | Odd weird numbers, bound reduced to multiples of 9 or 15 | [#7453](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/7453) |
| 27 Nov | Statement of Hurt's Rule 81 divisor-sum conjecture (OEIS A266982) | [#7884](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/7884) |
| 27 Nov | Erdős #317, claim 2, step R1.H1 | [#8396](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8396) |
| 27 Nov | Erdős #727, k = 2, step R1.H1 | [#8687](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8687) |
| 27 Nov | Erdős #936, factorial + 1, step R1.H1 | [#8690](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8690) |
| 27 Nov | Erdős #936, factorial + 1, step R1.H2 | [#8692](https://github.com/GuillaumeBAUD-coder/open-math-agents/pull/8692) |

## Attempted

The searches, audits and set-aside problems, along with the cases where someone else got there first, are in [attempted/](attempted/).

## Checking the results

- **Scripts.** They are Python 3, run from the result's folder. A few use ortools, numpy, numba, mpmath, sympy or networkx. The expensive ones are the star-decomposition residual checks (cpsat_all_v3.py) and the Shakan enumeration (deficit_enum.py). Some scripts still assume the original ~/math/Project paths.
- **PDFs.** The PDFs in papers/ are built by the GitHub Action in .github/workflows/pdf.yml, which runs Tectonic.

## License

No license has been chosen yet, so all rights are reserved. The OEIS material is CC BY-SA 4.0, and the Erdős problems material comes from [erdosproblems.com](https://www.erdosproblems.com).
