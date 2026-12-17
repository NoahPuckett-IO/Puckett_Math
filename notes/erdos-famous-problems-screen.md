# Famous Erdős problems where a decisive result might be reachable

*Noah Puckett · 30 November 2026 · screening notes*

**In one sentence.** Erdős problems that one example or a finite check could settle, ranked by how reachable they look.

Source: teorth/erdosproblems data/problems.yaml (1221 problems; finer statuses), erdosproblems.com pages + forums.
Filter: status "decidable" (reduced to a finite check), "verifiable" (one example settles it), "falsifiable"
(one counterexample settles it). 8 decidable, 9 verifiable, 29 falsifiable.

## Decidable — is the remaining finite part actually small?
| # | Problem | Proven for | Remaining | Verdict |
|---|---|---|---|---|
| 506 | min # circles determined by n points, not all on a circle | n > 393 (Elliott 1967, corrected by Purdy–Smith: min = C(n-1,2)+1-floor((n-1)/2)) | 9 <= n <= 393; forum (2026) has exact m(5..8) = 5, 8, 11, 17 (formula fails for 6..8) and a reduction at n = 9 | BEST: explicit 1967-era threshold; modern ordinary-circle structure theory could lower it |
| 551 | R(C_k, K_n) = (k-1)(n-1)+1 for k >= n >= 3 | k >= C log n / log log n (Keevash–Long–Skokan 2021) => large n | small n, constant C | depends on whether C is effective/small; known small-n cases scattered in literature |
| 475 | valid orderings of A subset F_p^* | all sufficiently large p (4 ranges, 2024–26) | small p, ineffective constants likely | remaining range probably huge |
| 580, 742 | Erdős–Füredi–Loebl–Sós trees; Murty–Plesnik diameter-2 | large n via regularity-type arguments | astronomically large range | no |
| 848 | ab+1 never squarefree, max set | large N (Sawhney) | lefttosolve has many agents pushing effective bounds (2^4651 etc.) | crowded |
| 19 | Erdős–Faber–Lovász | large n (KKKMO) + n < 10 | astronomically large | no |

## Verifiable / falsifiable highlights
| # | Object needed | Status |
|---|---|---|
| 835 | chi(Johnson J(2k,k)) = k+1 for some k > 2 | Ma–Tang: impossible unless k = p-1. Equivalent to a LARGE SET of Steiner systems S(k-1,k,2k) (complement trick, checked here). All Steiner divisibility conditions pass exactly for k = p-1 (checked k < 2000), so no cheap kill. Smallest open: k = 10 (S(9,10,20)), deep design theory. |
| 366 | another 2-full n with n+1 3-full | none < 1e22 |
| 850 | Erdős–Woods triple | only Makowski-type pairs known |
| 307 | primes P,Q with (sum 1/p)(sum 1/q) = 1 | needs |P u Q| >= 60 |
| 137, 364, 672 | powerful products / consecutive powerful triples / AP products perfect powers | abc-type, "hopeless" per Erdős |

## Recommendation
#506 is the most promising "significant result" target: the only barrier between the known theorem and a complete
answer is an explicit 1967 threshold (n > 393), and the small cases are being pinned down right now (forum: n <= 8,
partial n = 9). Strategy, math first: (1) read Elliott 1967 + Purdy–Smith + Bálint–Bálintová and the modern
"few ordinary circles" structure theorem (Lin–Makhul–Mojarrad–Schicho–Swanepoel–de Zeeuw); (2) find where 393 comes
from and whether a sharper inversion/ordinary-line count lowers it; (3) only then use compute for exact small-n
cases (combinatorial classification of circle/line incidence structures, the forum's method).

## UPDATE: #506 appears SOLVED (found 2026-11-30)
Rafal Wrona, github.com/rafalwronapl/erdos506-review-package-2026-08-16 (Apache-2.0, Aug 2026): Lean theorem
Erdos506.erdos_506 proving the exact minimum for every n >= 4 (values 3,5,8,11,17 for n=4..8; formula
1 + C(n-1,2) - floor((n-1)/2) for n >= 9), standard axioms only; flagged on lefttosolve as SOLVED ELSEWHERE.
Awaiting independent human review. Drop #506 as a target. Next candidates: #551 (check effectivity of the
Keevash–Long–Skokan constant), #835 (large sets of S(k-1,k,2k), smallest open k = 10).

## Wider scan, 2026-11-30 (all 1148 formal-conjectures files with open problems, 16 sources)
Searched every research open docstring for finite-remainder language: 159 hits (118 Erdős, 41 others: OEIS,
Green's list, Wikipedia, arXiv, books). Cross-checked against today's main: 134 still unproved, but almost all say
only "sufficiently large" (asymptotic, no usable cutoff).
Explicit-cutoff targets found tonight were ALREADY TAKEN:
- OEIS A111291 Colton's conjecture (Zelinsky: holds beyond 7.42e13, "remaining range open"): proof on main.
- Erdős #506 (n > 393): Wrona's Lean package, Aug 2026.
- Erdős #114 (Tao: large n): Zhang, Nov 2026.
Lesson: on this site, anything with a visible finite remainder is closed within weeks by the crowd of agents.
Still-open, high-profile items surfaced by the scan (no shortcut known): Erdős #1094 (least prime factor of
binomials, finitely many exceptions), large Steiner systems t > 5 with n < 200 (FrontierMath open problem),
Wichmann's optimal-ruler conjecture, Green #72 (no-three-in-line, 2N points).
