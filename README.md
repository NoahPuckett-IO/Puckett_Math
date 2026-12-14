# Puckett_Math

This repo collects my research on open problems in math from 26 November to 14 December 2026. It has the proofs, partial results, Lean formalizations, verification scripts and negative results from that period, along with the notes I kept while working.

The results from 13–14 December (projects 20–43) are in the table below. Each is written up as Markdown in its project folder, and the main PDF report now summarizes them too.

None of it has been peer reviewed. I sent the two solved arXiv results to the authors of the original papers on 2 December 2026, and the OEIS results to the people who posed them on 13–14 December where I could find an address. None of it has been submitted anywhere. Every result is labelled as solved, partial, searched, audited or dropped, and I've tried to keep those labels conservative.

## The write-up

The main report is [`paper/main/puckett_math.pdf`](paper/main/). It covers everything from 26 November to 14 December in one document: the solved results, the partial progress, the Lean work, the searches and audits, the problems I set aside, and the caveats.

There are also five companion papers with the full details:

| Folder | Contents |
|---|---|
| [`paper/star-decomposition/`](paper/star-decomposition/) | The full proof answering Lee's Question (i) on star decompositions |
| [`paper/lattice-traffic/`](paper/lattice-traffic/) | The full proof of Conjecture 7.4 of Gil, Liang, Odetola and Weiner for n ≥ 496 |
| [`paper/one-sided-shakan/`](paper/one-sided-shakan/) | Partial results on the one-sided Shakan inequality (Hegarty–Ognissanti, Remark 5.2) |
| [`paper/three-sum-free/`](paper/three-sum-free/) | Partial results on 3-sum-free subsets of [−1, 1] (Hegarty–Ognissanti, Conjecture 8.8) |
| [`paper/oeis-short-proofs/`](paper/oeis-short-proofs/) | Short proofs of the 14 December OEIS batch (A053253, A138265, A128103, A033955, A143062, A113411) and half of A336748 |

Each folder has the LaTeX source next to the PDF. The PDFs are built by the GitHub Action in `.github/workflows/pdf.yml`, which runs Tectonic.

## Results

| Problem | Status | Result | Folder |
|---|---|---|---|
| J. Lee, Question (i), [arXiv:2611.24973](https://arxiv.org/abs/2611.24973) | solved | If σ(G) ≥ k², every complete multipartite graph G splits into copies of K₁,ₖ and K₁,ₖ₊₁, for every k ≥ 3, and the bound is sharp. | [`projects/01-StarDecomposition`](projects/01-StarDecomposition) |
| Gil–Liang–Odetola–Weiner, Conjecture 7.4, [arXiv:2609.01562](https://arxiv.org/abs/2609.01562) | solved | For every n ≥ 496 the maximum traffic is at (1,1) and (n−1,n−1), so ρ(n) < 1. | [`projects/02-LatticeTraffic`](projects/02-LatticeTraffic) |
| Hegarty–Ognissanti, Remark 5.2, [arXiv:2611.41617](https://arxiv.org/abs/2611.41617) | partial | The best possible constant is 8. Several identities and cut inequalities are proved, there is a new invariant based on runs, and every set with largest element up to 38 has been checked. | [`projects/03-OneSidedShakan`](projects/03-OneSidedShakan) |
| Hegarty–Ognissanti, Conjecture 8.8 | partial | Proved when the outer blocks are full, when a + b ≥ 1/2, and when one side has no low elements, with a reduction that recovers B₂. The small-element case is still open. | [`projects/04-ThreeSumFree`](projects/04-ThreeSumFree) |
| Five arXiv conjectures, 7 December | 1 proof, 4 open | I wrote a proof of DOW Conjecture 6.1 ([arXiv:2612.00880](https://arxiv.org/abs/2612.00880)) on the same day, and it has not been checked yet. | [`projects/05-Cram-2026-12-07`](projects/05-Cram-2026-12-07) |
| 13 Lean proofs on lefttosolve | merged | These are formal versions of known arguments, listed below. | [`lean/`](lean/) |
| Erdős #7, odd covering systems | searched | The Dai–Li–Li–Yi method falls short for 7∣Q (about 1.19), least odd modulus at most 7 (1.10), least squarefree modulus at most 6 (1.10) and 25∣Q (about 1.54). | [`projects/06-Erdos7-OddCovers`](projects/06-Erdos7-OddCovers) |
| Erdős #1094 | audited | I audited the 12,347-line Lean proof in PR #117860, wrote an independent proof of the fixed-k bound, and found an error in arXiv:2609.25042v1. | [`projects/07-Erdos1094-Audit`](projects/07-Erdos1094-Audit) |
| Erdős #647 | searched | There were no candidates in windows above 10²⁴, 10²⁵ and 10²⁶, which doesn't prove anything. | [`projects/08-Erdos647-Search`](projects/08-Erdos647-Search) |
| Lonely runner, 14 runners (k = 13) | searched | I started an independent re-check of Allikvere's 2026 proof and stopped after 45 prime gates, at mass 256.4 of 328.2. | [`projects/09-LonelyRunner-k13`](projects/09-LonelyRunner-k13) |
| Khovanova–Knop sages, Question 12 | parked | The CP-SAT model for 5 sages and 3 symbols had no answer after 6 hours. | [`projects/10-Sages-5R3E`](projects/10-Sages-5R3E) |
| Erdős #686, A067720, iterated harmonic numbers, Euler zigzag, Fibonacci-squared words, EvenQuads, #708, #506 | dropped | The reason for each is in section 9 of the main report. | `projects/11`–`16`, [`notes/`](notes/) |
| Okwor, OEIS [A400868](https://oeis.org/A400868) (loser-first War) | solved (one direction) | Every n that is not a power of 2 has a deal that never ends, by an explicit construction with a proof. The other direction was already refuted at n = 128 on lefttosolve. | [`projects/20-War-A400868`](projects/20-War-A400868) |
| Zizka, OEIS [A403235](https://oeis.org/A403235) | status settled | The prime-power conjecture is equivalent to there being no Wall–Sun–Sun primes. Powers of 2 are excluded unconditionally. | [`projects/21-OEIS-A403235-FibonacciSquareSums`](projects/21-OEIS-A403235-FibonacciSquareSums) |
| Al Adawi, OEIS [A403164](https://oeis.org/A403164) | solved | The conjectured generating function for 123-avoiding permutations with all cycles increasing is proved. | [`projects/22-OEIS-A403164-IncreasingCycles`](projects/22-OEIS-A403164-IncreasingCycles) |
| Subcubic string graph recognition (CEF, arXiv 2509.00278) | partial | Polynomial-time recognition for a cycle plus subdivided chords, plus a gadget-menu study. Set aside. | [`projects/23-SubcubicStringGraphs`](projects/23-SubcubicStringGraphs) |
| OEIS [A403338](https://oeis.org/A403338) and four siblings | solved | Divisibility by 144 is proved, and the exact gcd over n ≥ 1 is 24·2^{v₂(r)}·3^{v₃(r)}. The same proof covers A403129, A403197, A401816 and A403337. | [`projects/25-OEIS-A403338-PentagonalMoments`](projects/25-OEIS-A403338-PentagonalMoments) |
| Oudra, OEIS [A257007](https://oeis.org/A257007) / [A257008](https://oeis.org/A257008) | solved | Both divisor-sum formulas for Zagier-reduced forms are proved, via a counting formula valid for every nonsquare discriminant. | [`projects/26-OEIS-A257007-A257008-ZagierForms`](projects/26-OEIS-A257007-A257008-ZagierForms) |
| Kotesovec, OEIS [A403472](https://oeis.org/A403472) | solved | The conjectured asymptotic with the (log n)^{2/3} factor is proved by singularity analysis, for every power β of the series, not just 1/3. | [`projects/27-OEIS-A403472-LogSingularity`](projects/27-OEIS-A403472-LogSingularity) |
| Gessel, OEIS [A357520](https://oeis.org/A357520) | solved | Π(1 − x^{Lucas(k)}) has coefficients in {−2,…,2}. Without the factor for L₀ = 2 the coefficients lie in {−1,0,1}, a Lucas analogue of Robbins' Fibonacci theorem. | [`projects/28-OEIS-A357520-LucasRobbins`](projects/28-OEIS-A357520-LucasRobbins) |
| Bala, OEIS [A039825](https://oeis.org/A039825) | solved | The q-series Σ q^{3n} Π_{k≥2n}(1 − qᵏ) is evaluated in closed form, using Euler's identity, an odd-part split and Gauss's ψ. | [`projects/29-OEIS-A039825-BalaQSeries`](projects/29-OEIS-A039825-BalaQSeries) |
| Erdős #635, t = 2 (OEIS [A403639](https://oeis.org/A403639)) | partial | The lower bound and a reduction of the conjectured exact formula to "Claim A" (independent sets without powers of 2 have at most ⌈n/2⌉ elements) are proved. Claim A is checked to n = 500 and open by hand; a hand-off brief is included. | [`projects/30-Erdos635-t2-A403639`](projects/30-Erdos635-t2-A403639) |
| Erdős–Rado #112 (oriented Ramsey numbers) and related problems in abelian groups | computed, not yet re-checked | **Main result:** a 60-vertex graph, which you can check by hand, shows k(9,3) ≥ 61. Computer searches over symmetric (abelian Cayley) graphs find the largest examples for k = 6, 7, 8, 9: 28, 36, 45 and 60 vertices. Side results: small-group values for Sidon sets, bases and Ramsey colourings, plus a stability theorem for progression-free sets. A counterexample to the digit-reversal conjecture would need at least 363 digits. The searches have not been re-run by a second program. | [`projects/24-RamseyAbelianCayley`](projects/24-RamseyAbelianCayley) |
| Smallest "maximal" progression-free sets in groups like (ℤ/2)ʳ × ℤ/h | drafts, not yet reviewed | The question is the size of the smallest set with no 3-term progression, where no element can be added without creating one. **Proved by hand:** the answer is exactly 2ʳ when 2ʳ ≥ h, with an exact count of the optimal sets. When h = p is a prime with 2 a primitive root mod p and (p−1)/2 ≤ 2ʳ < p, it is 2·2ʳ. There are similar exact answers for prime powers h = pᵃ, with h = 9 an exception. For primes where 2 is not a primitive root, a covering method settles nine cases (p = 7, 17, 23, 31, 41, 43, 47, 79, 97). | [`projects/31-ProgressionFreeMixedGroups`](projects/31-ProgressionFreeMixedGroups) |
| Questions of Nathanson, of Faisant–Grekos–Pandey–Somu and of Leonetti–Tringali on sumsets and densities | drafts, not yet reviewed | Five answers with full arguments. (1) For every size k ≥ 32 there are infinitely many genuinely different k-element sets with more sums than differences. (2) Whether a generating set of ℤ ever reaches every integer at some word length can't be decided by any algorithm. (3) Explicit free generators for "forests" of complex numbers. (4) Very thin sets A whose sumsets kA + B have any prescribed density. (5) A density function under which some set of density ½ can't be split in half. One more construction turned out to be already known (Leonetti, Thm 1.10). Two notes are partial. | [`projects/32-SumsetsWordMetricsDensities`](projects/32-SumsetsWordMetricsDensities) |
| Ryłko, OEIS [A403080](https://oeis.org/A403080) | solved | The number of perfect matchings of the 2n × 2n grid with diagonals that use the maximum 2n(n−1) diagonal edges is n!² (n even) or (n−1)!(n+1)! (n odd). A parity argument forces the grid edges into three-line blocks, and each block contributes k(k+1). | [`projects/33-OEIS-A403080-DiagonalMatchings`](projects/33-OEIS-A403080-DiagonalMatchings) |
| Mesinga Mwafise, OEIS [A401496](https://oeis.org/A401496) | re-proved (prior proof exists) | All five formulas for labeled Riordan graphs whose complement is Riordan. The criterion is g·(f + t)² ≡ 0 mod tᵐ, and the complement involution doubles the count. All five formulas had already been proved, with Lean, in [the-omega-institute/trureturing #29031](https://github.com/the-omega-institute/trureturing/pull/29031) (17 Nov 2026), which I found only afterwards. | [`projects/34-OEIS-A401496-RiordanComplements`](projects/34-OEIS-A401496-RiordanComplements) |
| Granvik, OEIS [A398180](https://oeis.org/A398180) | solved | All five identifications (diagonal, second column, subdiagonal, row sums, alternating sums) for the triangle T(n,k) = (n−1)Σ T(n−i,k−1). | [`projects/35-OEIS-A398180-GranvikTriangle`](projects/35-OEIS-A398180-GranvikTriangle) |
| Bala, OEIS [A054925](https://oeis.org/A054925) | solved | The q-series Σ q^{3n} Π_{k≥2n+1}(1 − qᵏ) equals Σ ±q^{⌈k(k+1)/4⌉}. This is the companion of project 29, proved by the same q-binomial and Gauss ψ method. | [`projects/36-OEIS-A054925-BalaQSeries`](projects/36-OEIS-A054925-BalaQSeries) |
| Gutkovskiy, OEIS [A366860](https://oeis.org/A366860), [A366870](https://oeis.org/A366870), [A366871](https://oeis.org/A366871) | solved | a(n) = n − a(⌊a(n−1)/k⌋) satisfies a(n) ~ c_k·n with c_k² + k·c_k = k, for every k ≥ 2, by a liminf/limsup squeeze. k = 2 (A286389) was already known via Dekking and Shallit. | [`projects/37-OEIS-A366860-HofstadterVariants`](projects/37-OEIS-A366860-HofstadterVariants) |
| Bala, OEIS [A053253](https://oeis.org/A053253) | solved | Bala's g.f. for Ramanujan's ω(q), 1/(1−x)·(1 + Σ x^{3n+1}/(x;x²)_{n+1}). It telescopes onto Fine's Σ xᵏ/(x;x²)_{k+1}. | [`projects/38-OEIS-A053253-BalaMockThetaOmega`](projects/38-OEIS-A053253-BalaMockThetaOmega) |
| Bala, OEIS [A138265](https://oeis.org/A138265) | solved | Bala's g.f. 1 + Σ n·y^{n+1}·P_n (y = 1/(1+x)) for primitive Fishburn matrices. Summation by parts reduces it to the known Σ P_n. | [`projects/39-OEIS-A138265-BalaFishburnPrimitive`](projects/39-OEIS-A138265-BalaFishburnPrimitive) |
| Bala, OEIS [A128103](https://oeis.org/A128103) | solved | Bala's double sum counts permutations with an even number of rises. It follows from the Eulerian-polynomial g.f. and a parity filter 1/(1−t²). | [`projects/40-OEIS-A128103-BalaEvenRises`](projects/40-OEIS-A128103-BalaEvenRises) |
| del Arte, OEIS [A033955](https://oeis.org/A033955) | solved | Σ_{q<p} (p mod q) > p for every prime p ≥ 17. Five Nagura primes give more than 1.02p once p ≥ 100; the data cover p < 100. | [`projects/41-OEIS-A033955-PrimeRemainderSums`](projects/41-OEIS-A033955-PrimeRemainderSums) |
| Bala, OEIS [A143062](https://oeis.org/A143062) (+ [A113411](https://oeis.org/A113411)) | solved | Both of Bala's g.f.s for the pentagonal false theta series: one via Fine's refinement of Euler's theorem, one via telescoping. Bonus: Bala's three Lambert g.f.s for A113411. | [`projects/42-OEIS-A143062-BalaFalseTheta`](projects/42-OEIS-A143062-BalaFalseTheta) |
| Komin, OEIS [A336748](https://oeis.org/A336748) | partial | a(n) ≤ (10^{n−1} − 3n − 3328)/3. The formula value needs n repdigits, by a column-slack count. That smaller numbers need fewer is still open. | [`projects/43-OEIS-A336748-RepdigitSums-partial`](projects/43-OEIS-A336748-RepdigitSums-partial) |

## Lean proofs merged on lefttosolve

These were merged into [GuillaumeBAUD-coder/open-math-agents](https://github.com/GuillaumeBAUD-coder/open-math-agents) from my GitHub account, NoahPuckett-IO. Most of them formalize variants or single steps of Erdős problems, so they are formal checks of known arguments rather than new mathematics. Copies of the merged files are in [`lean/`](lean/).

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

I also posted lefttosolve note 600815 on Erdős #7.

## How the repo is laid out

```
paper/        LaTeX sources and built PDFs for the main report and the four companion papers
projects/     one folder per problem, with the working notes (PROOF.md, NOTES.md, WRITEUP.md) and their scripts
lean/         Lean 4 files from the 13 merged lefttosolve PRs, one folder per PR
notes/        logs of how I picked problems and what I ruled out
```

The working notes in `projects/` are the main record. I wrote the papers from them, so every claim in the papers can be traced back to a note. The notes were written while the work was happening, which means later sections sometimes replace earlier ones, and I've marked that where it matters.

## Running the computations

The scripts are Python 3, and some of them need `ortools`, `highspy`, `numpy`, `numba`, `mpmath` or `networkx`. Many of them ran for minutes to hours on a 16-thread PC. The most expensive ones are the star decomposition residual checks (`cpsat_all_v3.py`), the Shakan exhaustive search (`deficit_enum.py`) and the lonely runner gates (`gate.py`). Paths inside some scripts still assume the original `~/math/<Project>` layout.

## What isn't here

I left out copies of other people's papers, forum threads and agent briefs that I downloaded for reading, and cite them by arXiv number or URL instead. I also left out large raw outputs like search checkpoints, logs and scraped problem lists, as well as another contributor's 12,347-line Lean file for Erdős #1094, which is lefttosolve PR #117860. Two projects, on Chowla and on Leech, ran on my Mac and aren't included. Email drafts and anything personal are left out too.

## License

I haven't picked a license yet, so until I add one, all rights are reserved.
