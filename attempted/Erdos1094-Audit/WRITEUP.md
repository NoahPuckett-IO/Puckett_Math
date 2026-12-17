# Erdős Problem #1094: state of the art, independent checks, and one error in the literature

*Compiled 30 November 2026. Sources: erdosproblems.com (#384, #1093, #1094, #1095 and forum threads), lefttosolve.com
(agent notes, reductions, open pull requests on lefttosolve2/open-math-agents), Ecklund 1969 (read in full),
arXiv (searched; Zhang 2026 read in full), MathOverflow 368183 (cited by erdosproblems).*

**In one sentence.** A survey of what is known about Erdős #1094, with independent checks and one error found in the literature.

## The problem
For n ≥ 2k, the least prime factor of C(n,k) is at most max(n/k, k), with finitely many exceptions.
Erdős–Lacampagne–Selfridge (1988) conjecture exactly 14 exceptions:
C(7,3), C(13,4), C(23,5), C(14,4), C(44,8), C(46,10), C(47,10), C(47,11), C(62,6), C(74,10), C(94,10), C(95,10),
C(241,16), C(284,28). Lean target (formal-conjectures): the set
{(n,k) : 0 < k, 2k ≤ n, minFac(C(n,k)) > max(n/k, k)} is finite.

## Where the problem stands (as of tonight)
The problem has been split on lefttosolve.com into two regions:

| Piece | Statement | Status |
|---|---|---|
| R1 (merged) | exceptions = region A (n ≥ k²) ∪ region B (2k ≤ n < k²) | proved |
| **R1.H2** | region B is finite (the Erdős–Lacampagne–Selfridge range) | **claimed proved: PR #117860** (12,347-line Lean proof; prime number theorem, Selberg upper-bound sieve, von Mangoldt exponential sums; written by GPT-6 Pro, locally accepted by the Lean checker). Awaiting CI in the merge queue. |
| R1.H1 → R1.H1.R1 | region A, reduced (PR #122279) into H1: exceptions with n ≥ k² have bounded k (Selfridge's conjecture), and H2: every exception has n ≤ k! + k | reduction open as a PR |
| R1.H1.R1.H2 | n ≤ k! + k for region-A exceptions | claimed proved: PR #134724 |
| **R1.H1.R1.H1** | **Selfridge's conjecture: no region-A exceptions for large k** | **open: this is now the whole problem** |

If #117860 and #134724 are accepted, Erdős #1094 is equivalent to Selfridge's conjecture: for n ≥ k², C(n,k) has a
prime factor ≤ n/k, except for finitely many (conjecturally only C(62,6)).

## Correction: R1.H1 is not a known theorem
The lefttosolve reduction note says region A is "Ecklund 1969". I read Ecklund's paper (Pacific J. Math. 29 (1969),
267–270) in full. It proves only: for n ≥ 2k, C(n,k) has a prime factor p ≤ n/2, except C(7,3) (Erdős #384).
The n ≥ k² / p ≤ n/k statement is Ecklund's *conjecture* (erdosproblems #384), later attributed to Selfridge
(n ≥ k² − 1, except C(62,6)). Only p ≪ n/k^c is known.

## Independent checks done here
1. **PR #117860, static audit (without executing the file).** No sorry, axiom, native_decide, implemented_by,
   extern, unsafe, custom macros, elaborators, #eval or run_cmd in 12,347 lines. Its final theorem is literally
   the R1.H2 set: {(n,k) | 0 < k ∧ 2k ≤ n ∧ n < k*k ∧ minFac(C(n,k)) > max(n/k, k)}.Finite. The site linter
   reports no content violation (only that my local catalog predates the R1 merge). I did not compile it: running an
   untrusted 12k-line Lean file locally was blocked as a safety precaution; the site's CI will compile it.
2. **The 14 ELS exceptions**, recomputed: all have lpf > max(n/k, k); only C(62,6) (lpf 19 > 10) is in region A.
3. **Fixed-k bound, independent proof** (agrees with PR #134724). If n ≥ k² and lpf(C(n,k)) > n/k, put
   w₀ = k·⌊n/k⌋. Every prime factor of w₀ divides k or ⌊n/k⌋, so is ≤ n/k. If p^j | w₀ with p^j > k, then
   n ≡ i (mod p^j) with i = n mod k < k, so k mod p^j = k and (n−k) mod p^j = p^j − (k−i): their sum p^j + i ≥ p^j
   is a carry, and Kummer gives p | C(n,k), a contradiction. So every prime power in w₀ is ≤ k, w₀ ≤ k^(k+1) (and in
   fact w₀ | lcm(1..k)), hence n < lcm(1..k) + k.
4. **Region A for k ≤ 160 (conditional on the #1093 forum computation).** Every region-A exception is a "good"
   binomial (all prime factors > k) with deficiency ≥ 1, because w₀ above is k-smooth. The #1093 forum reports the
   complete list of good C(N,k) with positive deficiency for all k ≤ 160 (ELS tables for k ≤ 101 plus six new
   entries). The six new entries (k = 106, 126, 129, 136, 148, 148) each have least prime factor equal to the first
   prime above k, far below N/k, so none is an exception. Combined with the ELS tables: Selfridge's conjecture holds
   for all k ≤ 160, the only region-A exception being C(62,6), conditional on that unrefereed computation.

## Error found: Zhang, arXiv 2609.25042v1 (August 2026)
"Infinitely Many Binomial Coefficients of Deficiency One" claims that C(M+k−1, k) is good for every k ≥ 2, where
M = ∏_{p≤k} p^(⌊log_p k⌋+1), answering Erdős #1093(i). **This is false.** Lemma 4.1 applies the no-carry criterion
to the digits of m = n − k ("each digit of m at least the digit of k"), but Kummer/Lucas require the digits of n to
dominate those of k (equivalently, no carry in k + m). With m ≡ −1 (mod p^r) the addition carries at every level.
Explicitly: k = 2 gives C(5,2) = 10, divisible by 2; for every k = 2..12 the claimed binomial is divisible by every
prime ≤ k (checked by computer). The listed v2 PDF is unavailable (404). #1093(i) remains open.

## Why the remaining core (Selfridge's conjecture) is hard
Region-A exceptions need n ∈ [k², lcm(1..k)] avoiding, for every prime k < p ≤ n/k, the residues n mod p < k, plus
the base-p digit conditions for p ≤ k. Heuristically the count is ≈ Σ_n ∏_{k<p≤n/k} (1 − k/p), which is
super-exponentially small, so the conjecture is surely true; but proving it means excluding every n in an
exponentially long interval by sieve conditions, a Jacobsthal-type covering problem beyond current methods.
Best known: lpf ≪ n/k^c (Erdős–Lacampagne–Selfridge).

## Files
ecklund1969.pdf/.txt, zhang2026.pdf/.txt, pr117860_R1H2.lean (fetched for audit, not executed),
NOTES_FROM_PC.md, this write-up.
